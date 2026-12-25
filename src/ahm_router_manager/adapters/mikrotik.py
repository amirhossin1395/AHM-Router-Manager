"""Read-only RouterOS REST adapter. C-2026."""
from __future__ import annotations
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
            "Documented RouterOS REST interface; read-only methods only.",
            "protocol-implemented-unverified", ("system-resource", "interfaces", "ip-addresses"))

    def _get(self, path: str):
        return self.http.request("GET", "/rest/" + path.lstrip("/"), basic_auth=self.auth)

    def get_system_resource(self) -> Any:
        return self._get("system/resource")

    def get_interfaces(self) -> Any:
        return self._get("interface")

    def get_ip_addresses(self) -> Any:
        return self._get("ip/address")

    def connect(self, *args, **kwargs):
        """Compatibility alias: verifies access using a read-only resource request."""
        return self.get_system_resource()
