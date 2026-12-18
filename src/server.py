import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from calculator import add


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self._send_json(200, {"status": "ok"})
        elif parsed.path == "/version":
            self._send_json(200, {"version": os.environ.get("APP_VERSION", "unknown")})
        elif parsed.path == "/add":
            query = parse_qs(parsed.query)
            try:
                a = int(query["a"][0])
                b = int(query["b"][0])
            except (KeyError, ValueError, IndexError):
                self._send_json(400, {"error": "invalid numbers"})
                return
            self._send_json(200, {"result": add(a, b)})
        else:
            self._send_json(404, {"error": "not found"})

    def log_message(self, fmt, *args):
        pass


def run(port=8080):
    server = HTTPServer(("0.0.0.0", port), Handler)
    server.serve_forever()


if __name__ == "__main__":
    run(int(os.environ.get("PORT", "8080")))
