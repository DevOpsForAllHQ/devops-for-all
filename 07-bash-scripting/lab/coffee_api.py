#!/usr/bin/env python3
"""Tiny demo JSON API for the scripting videos (lab infrastructure, not taught).

    python3 coffee_api.py            listens on 127.0.0.1:8080 only

  GET  /health        200  {"status":"ok","service":"coffee-api","version":"1.4.2"}
  GET  /api/status    200  site status with three services (one of them is down)
  GET  /api/broken    500  {"error":"database unavailable"}       (always fails, on purpose)
  POST /api/notify    201  {"received":true,"text":"<text>"}      body must be JSON with a "text" string
                      400  {"error":"invalid JSON"} / {"error":"missing text"}
  anything else       404  {"error":"not found"}

Answers are fixed (no clock, no counters), compact JSON, one line, newline at the end.
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

STATUS = {"status": "degraded", "services": [
    {"name": "web", "state": "up"}, {"name": "orders", "state": "up"}, {"name": "mail", "state": "down"}]}
HEALTH = {"status": "ok", "service": "coffee-api", "version": "1.4.2"}


class Handler(BaseHTTPRequestHandler):
    server_version = "coffee-api/1.4.2"
    sys_version = ""

    def send(self, code, obj):
        body = (json.dumps(obj, separators=(",", ":")) + "\n").encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.send(200, HEALTH)
        elif self.path == "/api/status":
            self.send(200, STATUS)
        elif self.path == "/api/broken":
            self.send(500, {"error": "database unavailable"})
        else:
            self.send(404, {"error": "not found"})

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if self.path != "/api/notify":
            return self.send(404, {"error": "not found"})
        try:
            data = json.loads(raw.decode("utf-8"))
        except ValueError:
            return self.send(400, {"error": "invalid JSON"})
        if not isinstance(data, dict) or not isinstance(data.get("text"), str):
            return self.send(400, {"error": "missing text"})
        self.send(201, {"received": True, "text": data["text"]})

    def log_message(self, fmt, *args):   # quiet: nothing on the terminal
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
