"""Local-only HTTP server (127.0.0.1), standard library only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import assess, demo
from .web import pagina_html

PORT = 14980


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("content-type", "application/json; charset=utf-8")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = pagina_html().encode()
            self.send_response(200)
            self.send_header("content-type", "text/html; charset=utf-8")
            self.send_header("content-length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1498", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, demo())
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/assess":
            return self._json(404, {"error": "not found"})
        try:
            length = min(int(self.headers.get("content-length", 0)), 1_000_000)
            case = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, assess(case))
        except Exception as e:  # validation / JSON errors -> 400
            self._json(400, {"error": str(e)})

    def log_message(self, *args):
        pass


def serve(port=PORT):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"ARA 1498 Search for Life Lab at http://127.0.0.1:{port}")
    server.serve_forever()
