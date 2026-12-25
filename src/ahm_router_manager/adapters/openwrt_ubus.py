"""Read-only OpenWrt ubus JSON-RPC adapter. C-2026."""
from __future__ import annotations
from typing import Any
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
from ahm_router_manager.adapters.http_transport import SafeHTTP


def _ubus_payload(response: Any) -> Any:
    try:
        envelope = response[0]
        result = envelope["result"]
        if not isinstance(result, list) or len(result) != 2:
            raise ValueError
        code, payload = result
        if code != 0:
            raise RuntimeError("OpenWrt ubus returned a non-zero status.")
        return payload
    except (TypeError, KeyError, IndexError):
        raise RuntimeError("OpenWrt returned an unexpected ubus response.") from None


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
        return _ubus_payload(self.http.request("POST", "/ubus", body=payload))

    def login(self) -> None:
        payload = {"jsonrpc": "2.0", "id": self._request_id, "method": "call",
                   "params": ["00000000000000000000000000000000", "session", "login",
                              {"username": self.username, "password": self.password}]}
        self._request_id += 1
        result = _ubus_payload(self.http.request("POST", "/ubus", body=payload))
        session = result.get("ubus_rpc_session") if isinstance(result, dict) else None
        if not isinstance(session, str) or not session:
            raise RuntimeError("OpenWrt authentication failed or returned an unexpected response.")
        self.session_id = session

    def get_system_board(self) -> Any:
        return self._rpc("system", "board", {})

    def get_system_info(self) -> Any:
        return self._rpc("system", "info", {})

    def get_network_interfaces(self) -> Any:
        return self._rpc("network.interface", "dump", {})

    def connect(self, *args, **kwargs):
        self.login()
        return self.get_system_board()
