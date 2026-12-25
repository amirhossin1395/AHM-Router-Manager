"""Loopback-only local dashboard, simulator, and opt-in read-only protocol API. C-2026."""
from __future__ import annotations

import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from ahm_router_manager import __version__
from ahm_router_manager.core.catalog import get_catalog, get_capabilities
from ahm_router_manager.core.hardware import get_hardware_profile, all_hardware_profiles
from ahm_router_manager.core.registry import default_registry
from ahm_router_manager.core.simulator import SIMULATOR
from ahm_router_manager.adapters.mikrotik import MikroTikRouterOSAdapter
from ahm_router_manager.adapters.openwrt_ubus import OpenWrtUbusAdapter
from ahm_router_manager.adapters.fritz_tr064 import FritzTR064Adapter
from ahm_router_manager.adapters.unifi_network import UniFiNetworkAdapter

STATIC_DIR = Path(__file__).parent / "static"
MAX_PROTOCOL_BODY = 8192
MAX_ACTION_BODY = 32768
MODEL_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,100}$")
PROTOCOLS = {
    "mikrotik": {"name": "MikroTik RouterOS REST",
                 "operations": ("system_resource", "interfaces", "ip_addresses"),
                 "write_operations": ("set_identity", "set_dns")},
    "openwrt": {"name": "OpenWrt ubus",
                "operations": ("system_board", "system_info", "network_interfaces"),
                "write_operations": ()},
    "fritz": {"name": "FRITZ!Box TR-064",
              "operations": ("device_description", "services"),
              "write_operations": ()},
    "unifi": {"name": "UniFi Network API",
              "operations": ("sites", "devices", "clients"),
              "write_operations": ()},
}

# Truthful, protocol-level feature map. This is not a model compatibility claim.
LIVE_CAPABILITY_DOMAINS = {
    "identity": {"status": "partial", "protocols": {"mikrotik": ["set_identity"]}},
    "dns": {"status": "partial", "protocols": {"mikrotik": ["set_dns"]}},
    "wifi": {"status": "simulator_only", "protocols": {}},
    "guest_wifi": {"status": "simulator_only", "protocols": {}},
    "lan": {"status": "simulator_only", "protocols": {}},
    "wan": {"status": "simulator_only", "protocols": {}},
    "dhcp": {"status": "simulator_only", "protocols": {}},
    "cellular_apn": {"status": "simulator_only", "protocols": {}},
    "ipv6": {"status": "simulator_only", "protocols": {}},
    "firewall": {"status": "simulator_only", "protocols": {}},
    "nat_port_forwarding": {"status": "simulator_only", "protocols": {}},
    "client_access": {"status": "simulator_only", "protocols": {}},
    "parental_controls": {"status": "simulator_only", "protocols": {}},
    "qos": {"status": "simulator_only", "protocols": {}},
    "vpn": {"status": "simulator_only", "protocols": {}},
    "mesh": {"status": "simulator_only", "protocols": {}},
    "backup_restore": {"status": "not_implemented", "protocols": {}},
    "firmware_update": {"status": "not_implemented", "protocols": {}},
    "reboot_factory_reset": {"status": "not_implemented", "protocols": {}},
}


def _live_capability_report():
    """Return explicit live-vs-simulator status without implying device certification."""
    return {
        "hardware_verified": False,
        "model_firmware_verified": False,
        "protocols": {
            key: {
                "name": value["name"],
                "read_operations": list(value["operations"]),
                "write_operations": list(value["write_operations"]),
                "write_status": "partial" if value["write_operations"] else "not_implemented",
            }
            for key, value in PROTOCOLS.items()
        },
        "domains": LIVE_CAPABILITY_DOMAINS,
        "status_definitions": {
            "partial": "Only the listed live operations are implemented; all other operations remain unavailable.",
            "simulator_only": "The dashboard may simulate this domain but sends no physical-router changes.",
            "not_implemented": "Neither a live write nor a supported simulator-to-device bridge is implemented.",
        },
    }


def _same_origin(handler):
    """Require a browser Origin matching this loopback server's Host header."""
    origin = handler.headers.get("Origin")
    host = handler.headers.get("Host", "")
    if not origin or not host:
        return False
    try:
        parsed = urlparse(origin)
        target = urlparse("//" + host)
        allowed_hosts = {"127.0.0.1", "localhost", "::1"}
        return (
            parsed.scheme in ("http", "https")
            and parsed.netloc.lower() == host.lower()
            and parsed.hostname in allowed_hosts
            and target.hostname in allowed_hosts
            and parsed.username is None
            and parsed.password is None
            and not parsed.path
            and not parsed.params
            and not parsed.query
            and not parsed.fragment
        )
    except ValueError:
        return False


def _read_json_body(headers, stream, limit: int):
    """Read one bounded JSON object; reject ambiguous framing and non-JSON bodies."""
    if headers.get("Content-Type", "").split(";", 1)[0].strip().lower() != "application/json":
        raise TypeError("Content-Type must be application/json.")
    if headers.get("Transfer-Encoding"):
        raise ValueError("Transfer-Encoding is not supported.")
    lengths = headers.get_all("Content-Length", [])
    if len(lengths) != 1 or not lengths[0].isdigit():
        raise ValueError("A single valid Content-Length header is required.")
    size = int(lengths[0])
    if size < 2 or size > limit:
        raise OverflowError("Invalid request size.")
    raw = stream.read(size)
    if len(raw) != size:
        raise ValueError("Incomplete request body.")
    try:
        data = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("Request body must contain valid UTF-8 JSON.") from None
    if not isinstance(data, dict):
        raise ValueError("A JSON object is required.")
    return data


def _protocol_plan(driver: str, data: dict):
    if driver != "mikrotik":
        raise ValueError("Live write preview is not implemented for this protocol.")
    host, user, password = data.get("host",""), data.get("username",""), data.get("password","")
    if not all(isinstance(x,str) for x in (host,user,password)) or not user or not password:
        raise ValueError("Router host and credentials are required.")
    port = int(data.get("port") or 443)
    if not 1 <= port <= 65535 or data.get("verify_tls", True) is not True:
        raise ValueError("Verified HTTPS and a valid port are mandatory.")
    op = data.get("operation")
    adapter = MikroTikRouterOSAdapter(host,user,password,port=port,verify_tls=True)
    if op == "set_identity":
        value=data.get("name"); adapter._validate_identity(value)
        payload={"name":value}; before=adapter.get_identity(); after={"name":value}
    elif op == "set_dns":
        value=adapter._validate_dns(data.get("servers"))
        payload={"servers":value}; before=adapter.get_dns(); after={"servers":value}
    else:
        raise ValueError("Unsupported RouterOS operation.")
    from ahm_router_manager.core.write_safety import issue
    token=issue(driver,host,port,op,payload,before)
    return {"ok":True,"plan_token":token,"expires_in_seconds":90,
            "target":host,"operation":op,"before":before,"after":after,
            "warning":"Model and firmware are not physically certified. Keep an independent backup."}


def _protocol_commit(driver: str, data: dict):
    if data.get("confirm") is not True:
        raise ValueError("Explicit confirmation is required before committing a preview.")
    if driver != "mikrotik":
        raise ValueError("Live write commit is not implemented for this protocol.")
    host,user,password=data.get("host",""),data.get("username",""),data.get("password","")
    if not all(isinstance(x,str) for x in (host,user,password)) or not user or not password:
        raise ValueError("Router host and credentials are required.")
    port=int(data.get("port") or 443)
    if not 1 <= port <= 65535 or data.get("verify_tls",True) is not True:
        raise ValueError("Verified HTTPS and a valid port are mandatory.")
    op=data.get("operation")
    adapter=MikroTikRouterOSAdapter(host,user,password,port=port,verify_tls=True)
    if op=="set_identity":
        payload={"name":data.get("name")}; adapter._validate_identity(payload["name"])
        getter=adapter.get_identity; setter=lambda:adapter.set_identity(payload["name"])
    elif op=="set_dns":
        payload={"servers":adapter._validate_dns(data.get("servers"))}
        getter=adapter.get_dns; setter=lambda:adapter.set_dns(payload["servers"])
    else:
        raise ValueError("Unsupported RouterOS operation.")
    from ahm_router_manager.core.write_safety import consume, record
    plan=consume(data.get("plan_token",""),driver,host,port,op,payload)
    if getter() != plan["before"]:
        record(driver,op,host,"rejected-stale-state")
        raise ValueError("Router state changed since preview. No change was sent; preview again.")
    try:
        result=setter()
    except Exception:
        record(driver,op,host,"failed")
        raise
    record(driver,op,host,"applied-and-read-back")
    return {"ok":True,"driver":driver,"operation":op,"result":result,
            "hardware_verified":False,"note":"Read-back succeeded; model/firmware remain unverified."}


def _protocol_write(driver: str, data: dict):
    raise ValueError("Direct writes are disabled. Use /plan then /commit.")
def _protocol_read(driver: str, data: dict):
    if driver not in PROTOCOLS:
        raise ValueError("Unknown protocol driver.")
    operation = data.get("operation")
    if operation not in PROTOCOLS[driver]["operations"]:
        raise ValueError("Unsupported read operation for this protocol.")
    host = data.get("host", "")
    if not isinstance(host, str) or len(host) > 253:
        raise ValueError("A valid local router host is required.")
    try:
        port = int(data.get("port") or (49000 if driver == "fritz" else 443))
    except (TypeError, ValueError):
        raise ValueError("Port must be an integer.") from None
    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    verify_tls = data.get("verify_tls", True)
    if not isinstance(verify_tls, bool):
        raise ValueError("verify_tls must be a boolean.")

    username, password, api_key = data.get("username", ""), data.get("password", ""), data.get("api_key", "")
    for name, value in (("username", username), ("password", password), ("api_key", api_key)):
        if not isinstance(value, str) or len(value) > 1024:
            raise ValueError(f"{name} must be a string no longer than 1024 characters.")

    if driver == "mikrotik":
        adapter = MikroTikRouterOSAdapter(host, username, password, port=port, verify_tls=verify_tls)
        methods = {"system_resource": adapter.get_system_resource, "interfaces": adapter.get_interfaces,
                   "ip_addresses": adapter.get_ip_addresses}
    elif driver == "openwrt":
        adapter = OpenWrtUbusAdapter(host, username, password, port=port, verify_tls=verify_tls)
        adapter.login()
        methods = {"system_board": adapter.get_system_board, "system_info": adapter.get_system_info,
                   "network_interfaces": adapter.get_network_interfaces}
    elif driver == "fritz":
        adapter = FritzTR064Adapter(host, port=port)
        methods = {"device_description": adapter.get_device_description,
                   "services": adapter.discover_services}
    else:
        adapter = UniFiNetworkAdapter(host, api_key, port=port, verify_tls=verify_tls)
        site_id = data.get("site_id", "")
        if not isinstance(site_id, str) or len(site_id) > 128:
            raise ValueError("site_id must be a string no longer than 128 characters.")
        methods = {"sites": adapter.get_sites}
        if site_id:
            methods.update({"devices": lambda: adapter.get_devices(site_id),
                            "clients": lambda: adapter.get_clients(site_id)})
    if operation not in methods:
        raise ValueError("Required site identifier is missing.")
    return methods[operation]()


class Handler(BaseHTTPRequestHandler):
    server_version = "AHM-Router-Manager"
    sys_version = ""

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/audit":
            from ahm_router_manager.core.write_safety import events
            self._json({"events":events(),"secrets_recorded":False})
        elif path == "/api/health":
            self._json({"ok": True, "app": "AHM Router Manager", "version": __version__,
                        "mode": "simulator+limited-live-writes", "hardware_connected": False})
        elif path == "/api/protocols":
            self._json({"protocols": PROTOCOLS, "hardware_verified": False, "model_firmware_verified": False})
        elif path == "/api/live-capabilities":
            self._json(_live_capability_report())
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
            researched = sum(1 for m in models if m["hardware"]["manufacturer_specs_found"])
            self._json({"models": models, "count": len(models),
                        "brand_count": len({m["brand_id"] for m in models}),
                        "hardware_profiles_researched": researched, "hardware_verified": False})
        elif path == "/api/hardware":
            models = get_catalog()
            profiles = all_hardware_profiles([m["id"] for m in models])
            self._json({"profiles": profiles, "count": len(profiles),
                        "manufacturer_specs_found": sum(1 for p in profiles if p["manufacturer_specs_found"]),
                        "hardware_verified": False})
        elif path.startswith("/api/hardware/"):
            model_id = path.rsplit("/", 1)[-1]
            if not MODEL_ID_RE.fullmatch(model_id) or model_id not in {m["id"] for m in get_catalog()}:
                self._json({"error": "Unknown model"}, 404)
            else:
                self._json({"hardware": get_hardware_profile(model_id)})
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
        if not _same_origin(self):
            return self._json({"error": "Same-origin loopback browser request required."}, 403)

        if path.startswith("/api/protocol/") and (path.endswith("/plan") or path.endswith("/commit")):
            try:
                data = _read_json_body(self.headers, self.rfile, MAX_PROTOCOL_BODY)
                parts = path.strip("/").split("/")
                if len(parts) != 4 or parts[:2] != ["api", "protocol"]:
                    return self._json({"error":"Invalid protocol route."},404)
                driver, stage = parts[2], parts[3]
                if stage == "plan":
                    result = _protocol_plan(driver, data)
                else:
                    if data.get("confirm") is not True:
                        return self._json({"error":"Explicit confirmation is required."},400)
                    result = _protocol_commit(driver, data)
                return self._json(result)
            except (TypeError, ValueError, KeyError) as error:
                return self._json({"error":str(error)},400)
            except Exception:
                return self._json({"error":"Router operation failed. Sensitive details were not logged."},502)

        if path.startswith("/api/protocol/") and path.endswith("/write"):
            try:
                data = _read_json_body(self.headers, self.rfile, MAX_PROTOCOL_BODY)
                parts = path.strip("/").split("/")
                if len(parts) != 4 or parts[0:2] != ["api", "protocol"] or parts[3] != "write":
                    return self._json({"error": "Invalid protocol route."}, 404)
                result = _protocol_write(parts[2], data)
                return self._json(result)
            except TypeError as error:
                return self._json({"error": str(error)}, 415)
            except OverflowError as error:
                return self._json({"error": str(error)}, 413)
            except (ValueError, KeyError) as error:
                return self._json({"error": str(error)}, 400)
            except RuntimeError as error:
                return self._json({"error": str(error)}, 502)
            except Exception:
                return self._json({"error": "Router configuration write failed; verify API permissions and firmware."}, 502)

        if path.startswith("/api/protocol/") and path.endswith("/read"):
            try:
                data = _read_json_body(self.headers, self.rfile, MAX_PROTOCOL_BODY)
                parts = path.strip("/").split("/")
                if len(parts) != 4 or parts[0:2] != ["api", "protocol"] or parts[3] != "read":
                    return self._json({"error": "Invalid protocol route."}, 404)
                driver = parts[2]
                result = _protocol_read(driver, data)
                return self._json({"ok": True, "driver": driver, "operation": data.get("operation"),
                                   "data": result, "hardware_verified": False,
                                   "note": "Live read response; hardware compatibility is not certified."})
            except TypeError as error:
                return self._json({"error": str(error)}, 415)
            except OverflowError as error:
                return self._json({"error": str(error)}, 413)
            except (ValueError, KeyError) as error:
                return self._json({"error": str(error)}, 400)
            except RuntimeError as error:
                return self._json({"error": str(error)}, 502)
            except Exception:
                return self._json({"error": "Protocol request failed; check router API, firmware and permissions."}, 502)

        if not path.startswith("/api/action/"):
            return self._json({"error": "Not found."}, 404)
        model_id = path[len("/api/action/"):]
        if not MODEL_ID_RE.fullmatch(model_id):
            return self._json({"error": "Invalid model identifier."}, 400)
        try:
            data = _read_json_body(self.headers, self.rfile, MAX_ACTION_BODY)
            if not isinstance(data.get("payload", {}), dict):
                return self._json({"error": "Action payload must be a JSON object."}, 400)
            result = SIMULATOR.action(model_id, data.get("action", ""), data.get("payload", {}))
            self._json(result)
        except TypeError as error:
            self._json({"error": str(error)}, 415)
        except OverflowError as error:
            self._json({"error": str(error)}, 413)
        except (ValueError, KeyError) as error:
            self._json({"error": str(error)}, 400)

    def _security_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; "
                         "object-src 'none'; base-uri 'none'; frame-ancestors 'none'")

    def _json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self._security_headers()
        self.end_headers()
        self.wfile.write(body)

    def _file(self, name, content_type):
        body = (STATIC_DIR / name).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self._security_headers()
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        # Never log request bodies, authorization headers, or query parameters.
        print("[AHM] " + fmt % args)


def main():
    host = os.environ.get("AHM_HOST", "127.0.0.1")
    try:
        port = int(os.environ.get("AHM_PORT", "8080"))
    except ValueError:
        raise SystemExit("AHM_PORT must be an integer.") from None
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise SystemExit("Loopback-only binding is required for this local manager.")
    if not 0 <= port <= 65535:
        raise SystemExit("AHM_PORT must be between 0 and 65535.")
    server = ThreadingHTTPServer((host, port), Handler)
    server.daemon_threads = True
    print(f"AHM Router Manager {__version__} at http://{host}:{server.server_port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
