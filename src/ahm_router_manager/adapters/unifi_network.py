"""Read-only official UniFi Network integration API adapter. C-2026."""
from __future__ import annotations
import re
from typing import Any
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
from ahm_router_manager.adapters.http_transport import SafeHTTP


class UniFiNetworkAdapter(RouterAdapter):
    key = "unifi-network-api"

    def __init__(self, host: str, api_key: str, *, port: int = 443,
                 verify_tls: bool = True, timeout: float = 5.0):
        if not api_key:
            raise ValueError("UniFi API key is required.")
        self.http = SafeHTTP(host, port=port, https=True, timeout=timeout, verify_tls=verify_tls)
        self.headers = {"X-API-KEY": api_key}

    def info(self) -> AdapterInfo:
        return AdapterInfo(self.key, "UniFi Network Official API",
            "Official local integration API; read-only inventory endpoints only.",
            "protocol-implemented-unverified", ("sites", "devices", "clients"))

    def _get(self, path: str) -> Any:
        return self.http.request("GET", "/proxy/network/integration/v1/" + path,
                                 headers=self.headers)

    def get_sites(self) -> Any:
        return self._get("sites")

    @staticmethod
    def _validate_site_id(site_id: str):
        if not isinstance(site_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", site_id):
            raise ValueError("A valid UniFi site identifier is required.")

    def get_devices(self, site_id: str) -> Any:
        self._validate_site_id(site_id)
        return self._get(f"sites/{site_id}/devices")

    def get_clients(self, site_id: str) -> Any:
        self._validate_site_id(site_id)
        return self._get(f"sites/{site_id}/clients")

    def connect(self, *args, **kwargs):
        return self.get_sites()
