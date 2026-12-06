#!/usr/bin/env python3
"""Local OpenAI-compatible proxy for OpenCode Go dev runs.

OpenCode Go requires an x-opencode-session header, while the kit's generic
model probe does not send provider-specific headers. This proxy listens on the
Docker bridge, forwards OpenAI-compatible requests to OpenCode Go, replaces the
harness's placeholder key with OPENCODE_API_KEY, and adds one stable session ID
per proxy process. It never writes request bodies or keys to its log.

Usage:
  OPENCODE_API_KEY=... python3 scripts/opencode_go_proxy.py

For a dev run, point LOCAL_MODEL_URL at http://localhost:11435/v1, choose an
openai-compatible/<go-model> in submission.yaml, and set MODEL_METERED=1 in its
env block so Budget does not treat the remote metered model as free local inference.
"""

import argparse
import http.client
import json
import os
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

HOP_BY_HOP = {
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailer",
    "transfer-encoding",
    "upgrade",
}
REPLACED = HOP_BY_HOP | {
    "host",
    "content-length",
    "authorization",
    "x-opencode-session",
    "accept-encoding",
    "user-agent",
}


class Proxy(BaseHTTPRequestHandler):
    server_version = "pleh-opencode-go/0.1"
    timeout = 1200

    def log_message(self, fmt, *args):
        print(fmt % args, flush=True)

    def do_GET(self):
        self.forward()

    def do_POST(self):
        self.forward()

    def do_PUT(self):
        self.forward()

    def do_DELETE(self):
        self.forward()

    def forward(self):
        if self.path == "/health":
            return self.reply(200, {"ok": True})
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        base = urlsplit(self.server.target)
        suffix = self.path[len("/v1"):] if self.path.startswith("/v1") else self.path
        path = base.path.rstrip("/") + suffix
        headers = {
            name: value
            for name, value in self.headers.items()
            if name.lower() not in REPLACED
        }
        headers.update({
            "Authorization": "Bearer " + self.server.key,
            "x-opencode-session": self.server.session,
            "User-Agent": "ple-harness-opencode-go-proxy/0.1",
            "Accept-Encoding": "identity",
        })
        try:
            conn = http.client.HTTPSConnection(
                base.hostname, base.port or 443, timeout=self.server.upstream_timeout
            )
            conn.request(self.command, path, body=body, headers=headers)
            upstream = conn.getresponse()
            data = upstream.read()
            self.send_response(upstream.status)
            for name, value in upstream.getheaders():
                if name.lower() not in HOP_BY_HOP | {"content-length", "content-encoding"}:
                    self.send_header(name, value)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            if data:
                self.wfile.write(data)
            conn.close()
        except Exception as exc:  # network/proxy fault: report type, never request data
            return self.reply(502, {"error": f"{type(exc).__name__}: proxy upstream failed"})

    def reply(self, status, obj):
        data = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, address, target, key, session, upstream_timeout):
        super().__init__(address, Proxy)
        self.target = target
        self.key = key
        self.session = session
        self.upstream_timeout = upstream_timeout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bind", default="172.17.0.1")
    ap.add_argument("--port", type=int, default=11435)
    ap.add_argument("--target", default="https://opencode.ai/inference/go/openai/v1")
    ap.add_argument("--timeout", type=int, default=1200)
    args = ap.parse_args()
    key = os.environ.get("OPENCODE_API_KEY", "")
    if not key:
        raise SystemExit("OPENCODE_API_KEY is not set")
    session = "pleh-" + uuid.uuid4().hex
    server = Server((args.bind, args.port), args.target, key, session, args.timeout)
    print(f"http://{args.bind}:{args.port}/v1 -> {args.target} (session {session})", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
