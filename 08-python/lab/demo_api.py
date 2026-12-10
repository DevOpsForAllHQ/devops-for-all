#!/usr/bin/env python3
"""Demo API of the Python video. Lab infrastructure: never shown, never taught.

    python3 demo_api.py [port]        (default 8080, listens on 127.0.0.1 only)

  GET  /status              200  {"service": "shop", "status": "ok", "version": "1.4.2"}
  GET  /servers[?region=X]  200  a list of server objects (optionally filtered by region)
  GET  /orders              500  {"error": "database unavailable"}
  GET  /slow                200  after 5 seconds (for the timeout demo)
  GET  /flaky               503, 503, 200, then again 503, 503, 200 ...   (for the retry demo)
  POST /deploys             201  {"id": N, ...the JSON that was sent}
                            401  without the header  Authorization: Bearer demo-token-12345
                            400  when the body is not a JSON object
  anything else             404  {"error": "not found"}
The token is a fake demo value. Nothing here talks to the network.
"""
import json
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

TOKEN = "demo-token-12345"
SERVERS = [
    {"name": "web-1", "region": "eu", "status": "ok"},
    {"name": "web-2", "region": "us", "status": "ok"},
    {"name": "db-1", "region": "eu", "status": "ok"},
    {"name": "cache-1", "region": "us", "status": "degraded"},
]
STATE = {"flaky": 0, "deploys": 0}


class Handler(BaseHTTPRequestHandler):
    server_version = "coffee-api/1.4.2"
    sys_version = ""
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):   # quiet
        pass

    def send(self, code, obj):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/status":
            self.send(200, {"service": "shop", "status": "ok", "version": "1.4.2"})
        elif url.path == "/servers":
            region = parse_qs(url.query).get("region", [None])[0]
            self.send(200, [s for s in SERVERS if region in (None, s["region"])])
        elif url.path == "/orders":
            self.send(500, {"error": "database unavailable"})
        elif url.path == "/slow":
            time.sleep(5)
            self.send(200, {"status": "ok", "waited": 5})
        elif url.path == "/flaky":
            STATE["flaky"] += 1
            if STATE["flaky"] % 3 == 0:
                self.send(200, {"status": "ok"})
            else:
                self.send(503, {"error": "try again"})
        else:
            self.send(404, {"error": "not found"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length)
        if urlparse(self.path).path != "/deploys":
            return self.send(404, {"error": "not found"})
        if self.headers.get("Authorization") != "Bearer " + TOKEN:
            return self.send(401, {"error": "invalid token"})
        try:
            data = json.loads(raw.decode("utf-8"))
            assert isinstance(data, dict)
        except Exception:
            return self.send(400, {"error": "send a JSON object"})
        STATE["deploys"] += 1
        self.send(201, dict({"id": STATE["deploys"]}, **data))


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    ThreadingHTTPServer.daemon_threads = True
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
