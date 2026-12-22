#!/usr/bin/env python3
"""Exercise the cross-built x86_64 curl with local protocol servers."""
import asyncio
import gzip
import http.server
import json
from pathlib import Path
import socket
import socketserver
import ssl
import struct
import subprocess
import sys
import tempfile
import threading

from h2.config import H2Configuration
from h2.connection import H2Connection
from h2.events import RequestReceived, DataReceived
from aioquic.asyncio import QuicConnectionProtocol, serve
from aioquic.h3.connection import H3Connection, H3_ALPN
from aioquic.h3.events import HeadersReceived
from aioquic.quic.configuration import QuicConfiguration
from aioquic.quic.events import ProtocolNegotiated

sdk, http3, report = Path(sys.argv[1]), sys.argv[2] == "1", Path(sys.argv[3])
if not sys.platform.startswith("linux"):
    raise SystemExit("Runtime tests require Linux x86_64")
def one(paths):
    paths = list(paths)
    if len(paths) != 1:
        raise SystemExit(f"Expected one path, found {paths}")
    return paths[0]

binary = one(sdk.glob("build_dir/target-*/curl-*/ipkg-install/usr/bin/curl"))
loader = one(sdk.glob("staging_dir/toolchain-*/lib/ld-musl-x86_64.so.1"))
target = one(sdk.glob("staging_dir/target-*/usr/lib"))
paths = [binary.parent.parent / "lib", target, target.parent.parent / "lib", loader.parent]
command = [str(loader), "--library-path", ":".join(map(str, paths)), str(binary),
           "--noproxy", "*", "--silent", "--show-error", "--fail", "--max-time", "15"]
results = []

def run(name, args, expected):
    result = subprocess.run(command + args, capture_output=True, text=True, timeout=25)
    if result.returncode or expected not in result.stdout:
        raise SystemExit(f"{name} failed: {result.returncode} {result.stdout} {result.stderr}")
    results.append(name)
    return result.stdout

class HTTP(http.server.BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass
    def do_GET(self):
        data = b"hello-http"
        compressed = self.path == "/gzip"
        if compressed:
            data = gzip.compress(data)
        self.send_response(200)
        if compressed:
            self.send_header("Content-Encoding", "gzip")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_POST(self):
        query = self.rfile.read(int(self.headers["Content-Length"]))
        end = 12
        while query[end]:
            end += 1 + query[end]
        end += 1
        qtype = struct.unpack("!H", query[end:end + 2])[0]
        question = query[12:end + 4]
        answer = b""
        if qtype == 1:
            answer = b"\xc0\x0c" + struct.pack("!HHIH", 1, 1, 60, 4) + socket.inet_aton("127.0.0.1")
        response = query[:2] + struct.pack("!HHHHH", 0x8180, 1, int(bool(answer)), 0, 0) + question + answer
        self.send_response(200)
        self.send_header("Content-Type", "application/dns-message")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

class H2(socketserver.BaseRequestHandler):
    def handle(self):
        connection = H2Connection(config=H2Configuration(client_side=False))
        connection.initiate_connection()
        self.request.sendall(connection.data_to_send())
        while True:
            data = self.request.recv(65536)
            if not data:
                return
            for event in connection.receive_data(data):
                if isinstance(event, RequestReceived):
                    connection.send_headers(event.stream_id, [(":status", "200"), ("content-length", "8")])
                    connection.send_data(event.stream_id, b"hello-h2", end_stream=True)
                elif isinstance(event, DataReceived):
                    connection.acknowledge_received_data(event.flow_controlled_length, event.stream_id)
            self.request.sendall(connection.data_to_send())

class TLSH2(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True
    def get_request(self):
        sock, addr = super().get_request()
        return self.context.wrap_socket(sock, server_side=True), addr

class H3(QuicConnectionProtocol):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.http = None
    def quic_event_received(self, event):
        if isinstance(event, ProtocolNegotiated):
            self.http = H3Connection(self._quic)
        if self.http:
            for item in self.http.handle_event(event):
                if isinstance(item, HeadersReceived):
                    self.http.send_headers(item.stream_id, [(b":status", b"200")])
                    self.http.send_data(item.stream_id, b"hello-h3", end_stream=True)
                    self.transmit()

def start(server):
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_address[1]

with tempfile.TemporaryDirectory() as temp:
    cert, key = Path(temp) / "cert.pem", Path(temp) / "key.pem"
    subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1",
                    "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost,IP:127.0.0.1",
                    "-keyout", str(key), "-out", str(cert)], check=True, capture_output=True)
    plain = http.server.ThreadingHTTPServer(("127.0.0.1", 0), HTTP)
    plain_port = start(plain)
    tls = http.server.ThreadingHTTPServer(("127.0.0.1", 0), HTTP)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(cert, key)
    tls.socket = context.wrap_socket(tls.socket, server_side=True)
    tls_port = start(tls)
    h2 = TLSH2(("127.0.0.1", 0), H2)
    h2.context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    h2.context.load_cert_chain(cert, key)
    h2.context.set_alpn_protocols(["h2"])
    h2_port = start(h2)
    try:
        version = run("version", ["--version"], "HTTP2")
        for feature in ("SSL", "IPv6", "libssh2", "zstd", "HTTPS", "SFTP", "WS"):
            if feature.lower() not in version.lower():
                raise SystemExit(f"Feature {feature} missing: {version}")
        if ("HTTP3" in version) != http3:
            raise SystemExit(f"Unexpected HTTP/3 support: {version}")
        run("HTTP/1.1", [f"http://127.0.0.1:{plain_port}/"], "hello-http")
        run("gzip", ["--compressed", f"http://127.0.0.1:{plain_port}/gzip"], "hello-http")
        for tls_version in ("1.2", "1.3"):
            run("TLS " + tls_version, ["--cacert", str(cert), "--tlsv" + tls_version,
                "--tls-max", tls_version, f"https://localhost:{tls_port}/"], "hello-http")
        run("HTTP/2", ["--http2", "--cacert", str(cert), "--write-out", " %{http_version}",
            f"https://localhost:{h2_port}/"], "hello-h2 2")
        run("DoH", ["--doh-insecure", "--doh-url", f"https://localhost:{tls_port}/dns-query",
            f"http://example.test:{plain_port}/"], "hello-http")
        if http3:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
                sock.bind(("127.0.0.1", 0))
                port = sock.getsockname()[1]
            loop = asyncio.new_event_loop()
            config = QuicConfiguration(is_client=False, alpn_protocols=H3_ALPN)
            config.load_cert_chain(str(cert), str(key))
            server = loop.run_until_complete(serve("127.0.0.1", port, configuration=config, create_protocol=H3))
            threading.Thread(target=loop.run_forever, daemon=True).start()
            try:
                run("HTTP/3", ["--http3-only", "--cacert", str(cert), "--write-out", " %{http_version}",
                    f"https://localhost:{port}/"], "hello-h3 3")
            finally:
                loop.call_soon_threadsafe(server.close)
                loop.call_soon_threadsafe(loop.stop)
    finally:
        for server in (plain, tls, h2):
            server.shutdown()
            server.server_close()
(report / "runtime-report.json").write_text(json.dumps({"passed": results, "version": version}, indent=2) + "\n")
print("Runtime tests passed:", ", ".join(results))
