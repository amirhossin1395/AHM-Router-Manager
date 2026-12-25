"""OpenWrt ubus JSON-RPC adapter with bounded UCI writes. C-2026."""
from __future__ import annotations
from typing import Any
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
from ahm_router_manager.adapters.http_transport import SafeHTTP

_UCI_WRITE_FIELDS = {
    "wireless": frozenset({"ssid", "key"}),
    "dhcp": frozenset({"start", "limit", "leasetime"}),
}
# UCI section creation is deliberately narrower than generic ubus UCI access.
# Keep these protocol/type/option combinations in sync with server-side plans.
_UCI_ADD_SECTION_FIELDS = {
    ("firewall", "rule"): frozenset({"name", "src", "src_ip", "dest", "family", "target"}),
    ("firewall", "redirect"): frozenset({"name", "src", "src_dport", "dest", "dest_ip", "dest_port", "proto", "family"}),
    ("dhcp", "host"): frozenset({"name", "mac", "ip"}),
}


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
    except (TypeError, KeyError, IndexError, ValueError):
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
            "Documented ubus reads and allow-listed UCI writes for existing Wi-Fi/DHCP settings and named firewall, redirect and host sections; exact device/firmware compatibility remains unverified.",
            "protocol-implemented-unverified", ("system-board", "system-info", "network-interfaces", "set-wifi", "set-dhcp-range", "add-firewall-block", "add-port-forward", "add-dhcp-reservation"))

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

    @staticmethod
    def _validate_uci_name(value: str, label: str) -> str:
        import re
        if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_]{1,32}", value):
            raise ValueError(f"Invalid OpenWrt {label}.")
        return value

    def get_uci_config(self, config: str) -> Any:
        config = self._validate_uci_name(config, "UCI config name")
        return self._rpc("uci", "get", {"config": config})

    def set_uci_config(self, config: str, section: str, values: dict[str, str]) -> Any:
        config = self._validate_uci_name(config, "UCI config name")
        section = self._validate_uci_name(section, "UCI section")
        if config not in _UCI_WRITE_FIELDS:
            raise ValueError("OpenWrt UCI writes are limited to wireless and DHCP settings.")
        if not isinstance(values, dict) or not values or any(
            not isinstance(k, str) or not k.isidentifier() or not isinstance(v, str)
            for k, v in values.items()
        ):
            raise ValueError("Invalid OpenWrt UCI values.")
        if not set(values).issubset(_UCI_WRITE_FIELDS[config]):
            raise ValueError("OpenWrt UCI option is outside the write allow-list.")
        return self._rpc("uci", "set", {"config": config, "section": section, "values": values})

    def add_uci_section(self, config: str, section_type: str, section: str, values: dict[str, str]) -> Any:
        config = self._validate_uci_name(config, "UCI config name")
        section = self._validate_uci_name(section, "UCI section")
        section_type = self._validate_uci_name(section_type, "UCI section type")
        allowed_fields = _UCI_ADD_SECTION_FIELDS.get((config, section_type))
        if allowed_fields is None:
            raise ValueError("OpenWrt UCI section creation is not allowed for this package and section type.")
        if not isinstance(values, dict) or not values or any(
            not isinstance(k, str) or not k.isidentifier() or not isinstance(v, str)
            for k, v in values.items()
        ):
            raise ValueError("Invalid OpenWrt UCI section values.")
        if not set(values).issubset(allowed_fields):
            raise ValueError("OpenWrt UCI section option is outside the write allow-list.")
        return self._rpc("uci", "add", {"config": config, "type": section_type,
                                        "name": section, "values": values})

    def apply_uci(self, timeout: int = 90, rollback: bool = True) -> Any:
        if not isinstance(timeout, int) or not 30 <= timeout <= 180 or rollback is not True:
            raise ValueError("OpenWrt changes require rollback-enabled apply between 30 and 180 seconds.")
        return self._rpc("uci", "apply", {"timeout": timeout, "rollback": True})

    def confirm_uci(self) -> Any:
        return self._rpc("uci", "confirm", {})

    def get_system_board(self) -> Any:
        return self._rpc("system", "board", {})

    def get_system_info(self) -> Any:
        return self._rpc("system", "info", {})

    def get_network_interfaces(self) -> Any:
        return self._rpc("network.interface", "dump", {})

    def connect(self, *args, **kwargs):
        self.login()
        return self.get_system_board()
