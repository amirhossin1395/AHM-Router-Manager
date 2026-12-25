"""Read and narrowly allow-listed write operations for RouterOS REST. C-2026."""
from __future__ import annotations
import ipaddress
import re
from typing import Any
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
from ahm_router_manager.adapters.http_transport import SafeHTTP


class MikroTikRouterOSAdapter(RouterAdapter):
    key = "mikrotik-routeros-rest"

    def __init__(self, host: str, username: str, password: str, *, port: int = 443,
                 verify_tls: bool = True, timeout: float = 5.0):
        if not username or not password:
            raise ValueError("RouterOS credentials are required.")
        self.http = SafeHTTP(host, port=port, https=True, timeout=timeout, verify_tls=verify_tls)
        self.auth = (username, password)

    def info(self) -> AdapterInfo:
        return AdapterInfo(self.key, "MikroTik RouterOS REST",
            "RouterOS REST read API and explicitly allow-listed configuration writes.",
            "protocol-implemented-unverified",
            ("system-resource", "interfaces", "ip-addresses", "set-identity", "set-dns"))

    def _request(self, method: str, path: str, body: dict | None = None):
        return self.http.request(method, path, body=body, basic_auth=self.auth)

    def _get(self, path: str):
        return self._request("GET", "/rest/" + path.lstrip("/"))

    def get_system_resource(self) -> Any:
        return self._get("system/resource")

    def get_interfaces(self) -> Any:
        return self._get("interface")

    def get_ip_addresses(self) -> Any:
        return self._get("ip/address")

    @staticmethod
    def _validate_identity(name: str):
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,62}", name):
            raise ValueError("Identity must be 1-63 characters: letters, digits, dot, underscore or hyphen.")

    @staticmethod
    def _validate_dns(servers: str):
        if not isinstance(servers, str) or not servers or len(servers) > 255:
            raise ValueError("Provide one or more DNS IP addresses, separated by commas.")
        parts = [part.strip() for part in servers.split(",")]
        if not 1 <= len(parts) <= 4 or any(not part for part in parts):
            raise ValueError("Provide between one and four DNS IP addresses.")
        try:
            for part in parts:
                ipaddress.ip_address(part)
        except ValueError:
            raise ValueError("Every DNS server must be a valid IPv4 or IPv6 address.") from None
        return ",".join(parts)

    def get_identity(self):
        return self._get("system/identity")

    def get_dns(self):
        return self._get("ip/dns")

    def set_identity(self, name: str):
        self._validate_identity(name)
        previous = self.get_identity()
        self._request("POST", "/rest/system/identity/set", {"name": name})
        current = self.get_identity()
        return {"previous": previous, "current": current}

    def set_dns(self, servers: str):
        normalized = self._validate_dns(servers)
        previous = self.get_dns()
        self._request("POST", "/rest/ip/dns/set", {"servers": normalized})
        current = self.get_dns()
        return {"previous": previous, "current": current}

    def connect(self, *args, **kwargs):
        return self.get_system_resource()
