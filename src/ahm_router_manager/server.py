"""Loopback-only local dashboard, simulator, and opt-in read-only protocol API."""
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
from ahm_router_manager.adapters.mikrotik import MikroTikRouterOSAdapter
from ahm_router_manager.adapters.openwrt_ubus import OpenWrtUbusAdapter
from ahm_router_manager.adapters.fritz_tr064 import FritzTR064Adapter
from ahm_router_manager.adapters.unifi_network import UniFiNetworkAdapter

STATIC_DIR = Path(__file__).parent / "static"
PROTOCOLS = {
    "mikrotik": {"name": "MikroTik RouterOS REST", "operations": ("system_resource", "interfaces", "ip_addresses")},
    "openwrt": {"name": "OpenWrt ubus", "operations": ("system_board", "system_info", "network_interfaces")},
    "fritz": {"name": "FRITZ!Box TR-064", "operations": ("device_description", "services")},
    "unifi": {"name": "UniFi Network API", "operations": ("sites", "devices", "clients")},
}


def _same_origin(handler):
    origin = handler.headers.get("Origin")
    if not origin:
        return False
    parsed = urlparse(origin)
    return parsed.scheme in ("http", "https") and parsed.netloc.lower() == handler.headers.get("Host", "").lower()


def _protocol_read(driver: str, data: dict):
    """Create an ephemeral driver, execute one allow-listed read, discard credentials."""
    if driver not in PROTOCOLS:
        raise ValueError("Unknown protocol driver.")
    host = data.get("host", "")
    port = int(data.get("port") or (49000 if driver == "fritz" else 443))
    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    verify_tls = data.get("verify_tls", True)
    if not isinstance(verify_tls, bool):
        raise ValueError("verify_tls must be a boolean.")

    if driver == "mikrotik":
        adapter = MikroTikRouterOSAdapter(host, data.get("username", ""), data.get("password", ""),
                                          port=port, verify_tls=verify_tls)
        methods = {"system_resource": adapter.get_system_resource, "interfaces": adapter.get_interfaces,
                   "ip_addresses": adapter.get_ip_addresses}
    elif driver == "openwrt":
        adapter = OpenWrtUbusAdapter(host, data.get("username", ""), data.get("password", ""),
                                     port=port, verify_tls=verify_tls)
        adapter.login()
        methods = {"system_board": adapter.get_system_board, "system_info": adapter.get_system_info,
                   "network_interfaces": adapter.get_network_interfaces}
    elif driver == "fritz":
        adapter = FritzTR064Adapter(host, port=port)
        methods = {"device_description": adapter.get_device_description,
                   "services": adapter.discover_services}
    else:
        adapter = UniFiNetworkAdapter(host, data.get("api_key", ""), port=port, verify_tls=verify_tls)
        site_id = data.get("site_id", "")
        methods = {"sites": adapter.get_sites}
        if site_id:
            methods.update({"devices": lambda: adapter.get_devices(site_id),
                            "clients": lambda: adapter.get_clients(site_id)})

    operation = data.get("operation")
    if operation not in PROTOCOLS[driver]["operations"] or operation not in methods:
        raise ValueError("Unsupported read operation for this protocol.")
    return methods[operation]()


class Handler(BaseHTTPRequestHandler):
    server_version = "AHM-Router-Manager"

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/health":
            self._json({"ok": True, "app": "AHM Router Manager", "version": __version__,
                        "mode": "simulator+read-only-protocols", "hardware_connected": False})
        elif path == "/api/protocols":
            self._json({"protocols": PROTOCOLS, "hardware_verified": False})
        elif path == "/api/adapters":
            self._json({"adapters": [a.info().__dict__ for a in default_registry().all()]})
        elif path.startswith("/api/adapter/"):
            model_id = path.rsplit("/", 1)[-1]
            adapter = default_registry().get(model_id)
            if adapter is None:
                self._json({"error": "Unknown adapter"}, 404)
            else:
                self._json({"adapter": adapter.info().__dict__, "hardware_verified": False,
                            "hardware_io_enabled": False})
        elif path == "/api/models":
            self._json({"models": SIMULATOR.models()})
        elif path == "/api/catalog":
            models = get_catalog()
            self._json({"models": models, "count": len(models),
                        "brand_count": len({m["brand_id"] for m in models}), "hardware_verified": False})
        elif path == "/api/capabilities":
            self._json({"capabilities": get_capabilities()})
        elif path.startswith("/api/state/"):
            model_id = path.rsplit("/", 1)[-1]
            try:
                self._json({"model": model_id, "state": SIMULATOR.state(model_id)})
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
        if path.startswith("/api/protocol/") and path.endswith("/read"):
            if not _same_origin(self):
                return self._json({"error": "Same-origin browser request required"}, 403)
            if self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower() != "application/json":
                return self._json({"error": "Content-Type must be application/json"}, 415)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if size < 2 or size > 8192:
                    return self._json({"error": "Invalid request size"}, 413)
                data = json.loads(self.rfile.read(size))
                if not isinstance(data, dict):
                    return self._json({"error": "JSON object required"}, 400)
                driver = path.split("/")[3]
                result = _protocol_read(driver, data)
                return self._json({"ok": True, "driver": driver, "operation": data.get("operation"),
                                   "data": result, "hardware_verified": False,
                                   "note": "Live read response; hardware compatibility is not certified."})
            except (ValueError, TypeError, KeyError, json.JSONDecodeError) as error:
                return self._json({"error": str(error)}, 400)
            except RuntimeError as error:
                return self._json({"error": str(error)}, 502)
            except Exception:
                return self._json({"error": "Protocol request failed; check router API, firmware and permissions."}, 502)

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
            result = SIMULATOR.action(path.rsplit("/", 1)[-1], data.get("action", ""),
                                      data.get("payload", {}))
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
        raise SystemExit("Loopback-only binding is required for this local manager.")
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
