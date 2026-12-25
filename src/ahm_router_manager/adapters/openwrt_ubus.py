"""Read-only OpenWrt ubus JSON-RPC adapter. C-2026."""
from __future__ import annotations
from typing import Any
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
from ahm_router_manager.adapters.http_transport import SafeHTTP


class OpenWrtUbusAdapter(RouterAdapter):
    key = "openwrt-ubus"

    def __init__(self, host: str, username: str, password: str, *, port: int = 443,
                 verify_tls: bool = True, timeout: float = 5.0):
        if not username or not password:
            raise ValueError("OpenWrt credentials are required.")
        self.http = SafeHTTP(host, port=port, https=True, timeout=timeout, verify_tls=verify_tls)
        self.username, self.password = username, password
        self.session_id: str | None = None
        self._request_id = 1

    def info(self) -> AdapterInfo:
        return AdapterInfo(self.key, "OpenWrt ubus",
            "Documented ubus JSON-RPC interface; read-only calls only.",
            "protocol-implemented-unverified", ("system-board", "system-info", "network-interfaces"))

    def _rpc(self, obj: str, method: str, params: dict[str, Any]) -> Any:
        if not self.session_id:
            raise RuntimeError("Call login() before using the OpenWrt API.")
        payload = {"jsonrpc": "2.0", "id": self._request_id, "method": "call",
                   "params": [self.session_id, obj, method, params]}
        self._request_id += 1
        result = self.http.request("POST", "/ubus", body=payload)
        if isinstance(result, list) and result and isinstance(result[0], dict):
            item = result[0]
            if item.get("error"):
                raise RuntimeError("OpenWrt ubus rejected the request.")
            return item.get("result", item)
        return result

    def login(self) -> None:
        payload = {"jsonrpc": "2.0", "id": self._request_id, "method": "call",
                   "params": ["00000000000000000000000000000000", "session", "login",
                              {"username": self.username, "password": self.password}]}
        self._request_id += 1
        result = self.http.request("POST", "/ubus", body=payload)
        try:
            self.session_id = result[0]["result"]["ubus_rpc_session"]
        except (TypeError, KeyError, IndexError):
            raise RuntimeError("OpenWrt authentication failed or returned an unexpected response.") from None

    def get_system_board(self) -> Any:
        return self._rpc("system", "board", {})

    def get_system_info(self) -> Any:
        return self._rpc("system", "info", {})

    def get_network_interfaces(self) -> Any:
        return self._rpc("network.interface", "dump", {})

    def connect(self, *args, **kwargs):
        self.login()
        return self.get_system_board()
