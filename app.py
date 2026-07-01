from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json


class MathHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        routes = {
            "/add": ("addition", lambda a, b: a + b),
            "/subtract": ("subtraction", lambda a, b: a - b),
            "/multiply": ("multiplication", lambda a, b: a * b),
        }

        if parsed.path not in routes:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Not found"}).encode())
            return

        if "a" not in params or "b" not in params:
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Missing parameters a and b"}).encode())
            return

        a = float(params["a"][0])
        b = float(params["b"][0])
        operation, func = routes[parsed.path]

        result = {
            "a": a,
            "b": b,
            "operation": operation,
            "result": func(a, b),
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(result).encode())


if __name__ == "__main__":
    server = HTTPServer(("localhost", 5000), MathHandler)
    print("Server running on http://localhost:5000")
    server.serve_forever()