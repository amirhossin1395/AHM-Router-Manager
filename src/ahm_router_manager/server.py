"""Loopback-only local dashboard and simulator API."""
from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from ahm_router_manager import __version__
from ahm_router_manager.core.catalog import get_catalog, get_capabilities
from ahm_router_manager.core.registry import default_registry
from ahm_router_manager.core.simulator import SIMULATOR

STATIC_DIR = Path(__file__).parent / "static"


class Handler(BaseHTTPRequestHandler):
    server_version = "AHM-Router-Manager"

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/health":
            self._json({"ok": True, "app": "AHM Router Manager", "version": __version__, "mode": "generic-simulator+catalog", "hardware_connected": False})
        elif path == "/api/adapters":
            self._json({"adapters": [a.info().__dict__ for a in default_registry().all()]})
        elif path.startswith("/api/adapter/"):
            model_id = path.rsplit("/", 1)[-1]
            adapter = default_registry().get(model_id)
            if adapter is None:
                self._json({"error": "Unknown adapter"}, 404)
            else:
                self._json({"adapter": adapter.info().__dict__, "hardware_verified": False, "hardware_io_enabled": False})
        elif path == "/api/models":
            self._json({"models": SIMULATOR.models()})
        elif path == "/api/catalog":
            models = get_catalog()
            self._json({"models": models, "count": len(models), "brand_count": len({m["brand_id"] for m in models}), "hardware_verified": False})
        elif path == "/api/capabilities":
            self._json({"capabilities": get_capabilities()})
        elif path.startswith("/api/state/"):
            try:
                self._json({"model": path.rsplit("/", 1)[-1], "state": SIMULATOR.state(path.rsplit("/", 1)[-1])})
            except KeyError:
                self._json({"error": "Unknown model"}, 404)
        elif path in ("/", "/index.html"):
            self._file("index.html", "text/html; charset=utf-8")
        elif path == "/styles.css":
            self._file("styles.css", "text/css; charset=utf-8")
        elif path == "/app.js":
            self._file("app.js", "text/javascript; charset=utf-8")
        elif path == "/catalog.js":
            self._file("catalog.js", "text/javascript; charset=utf-8")
        else:
            self._json({"error": "Not found"}, 404)

    def do_POST(self):
        path = urlparse(self.path).path
        if not path.startswith("/api/action/"):
            return self._json({"error": "Not found"}, 404)
        if self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower() != "application/json":
            return self._json({"error": "Content-Type must be application/json"}, 415)
        origin = self.headers.get("Origin")
        if origin:
            parsed = urlparse(origin)
            if parsed.netloc.lower() != self.headers.get("Host", "").lower() or parsed.scheme not in ("http", "https"):
                return self._json({"error": "Origin rejected"}, 403)
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size < 1 or size > 32768:
                return self._json({"error": "Invalid request size"}, 413)
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict) or not isinstance(data.get("payload", {}), dict):
                return self._json({"error": "Invalid JSON request shape"}, 400)
            result = SIMULATOR.action(path.rsplit("/", 1)[-1], data.get("action", ""), data.get("payload", {}))
            self._json(result)
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
            self._json({"error": str(error)}, 400)

    def _json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        self.wfile.write(body)

    def _file(self, name, content_type):
        body = (STATIC_DIR / name).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("[AHM] " + fmt % args)


def main():
    host = os.environ.get("AHM_HOST", "127.0.0.1")
    port = int(os.environ.get("AHM_PORT", "8080"))
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise SystemExit("Loopback-only binding is required for this simulator milestone.")
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"AHM Router Manager {__version__} at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
