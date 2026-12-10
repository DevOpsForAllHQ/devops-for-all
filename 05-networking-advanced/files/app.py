import http.server, os, socket, time
NAME = socket.gethostname()
BIND = os.environ.get("BIND", "0.0.0.0")

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/slow":
            time.sleep(10)
        body = NAME + "\n"
        if self.path == "/whoami":
            xff = self.headers["X-Forwarded-For"]
            body = f"{NAME} sees peer {self.client_address[0]}\n"
            body += f"X-Forwarded-For: {xff}\n"
        self.send_response(200)
        self.end_headers()
        self.wfile.write(body.encode())

http.server.ThreadingHTTPServer((BIND, 8000), H).serve_forever()
