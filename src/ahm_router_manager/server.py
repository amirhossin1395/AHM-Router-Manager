"""Dependency-free local dashboard server."""
from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from ahm_router_manager import __version__
from ahm_router_manager.core.registry import default_registry

STATIC_DIR = Path(__file__).parent / "static"


class Handler(BaseHTTPRequestHandler):
    server_version = "AHM-Router-Manager"

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/api/health":
            self._json({"ok": True, "app": "AHM Router Manager", "version": __version__})
        elif path == "/api/adapters":
            adapters = [a.info().__dict__ for a in default_registry().all()]
            self._json({"adapters": adapters})
        elif path in ("/", "/index.html"):
            self._file("index.html", "text/html; charset=utf-8")
        elif path == "/styles.css":
            self._file("styles.css", "text/css; charset=utf-8")
        elif path == "/app.js":
            self._file("app.js", "text/javascript; charset=utf-8")
        else:
            self._json({"error": "Not found"}, status=404)

    def _json(self, data: dict, status: int = 200) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _file(self, name: str, content_type: str) -> None:
        body = (STATIC_DIR / name).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt: str, *args: object) -> None:
        print("[AHM] " + fmt % args)


def main() -> None:
    host = os.environ.get("AHM_HOST", "127.0.0.1")
    port = int(os.environ.get("AHM_PORT", "8080"))
    if host not in ("127.0.0.1", "localhost", "0.0.0.0", "::1"):
        raise SystemExit("For safety, bind only to localhost or 0.0.0.0 on a trusted LAN.")
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"AHM Router Manager {__version__} running at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping AHM Router Manager...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
