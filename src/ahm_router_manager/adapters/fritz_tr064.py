"""Read-only FRITZ!Box TR-064 discovery adapter. C-2026."""
from __future__ import annotations
import xml.etree.ElementTree as ET
from typing import Any
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
from ahm_router_manager.adapters.http_transport import SafeHTTP


class FritzTR064Adapter(RouterAdapter):
    key = "fritz-tr064"

    def __init__(self, host: str = "fritz.box", *, port: int = 49000,
                 verify_tls: bool = True, timeout: float = 5.0):
        self.http = SafeHTTP(host, port=port, https=False, timeout=timeout, verify_tls=verify_tls)

    def info(self) -> AdapterInfo:
        return AdapterInfo(self.key, "FRITZ!Box TR-064",
            "TR-064 service discovery and read-only device description; no SOAP mutations.",
            "protocol-implemented-unverified", ("device-description", "service-discovery"))

    def discover_services(self) -> list[dict[str, str]]:
        xml_text = self.http.request("GET", "/tr64desc.xml")
        try:
            root = ET.fromstring(xml_text)
        except ET.ParseError as exc:
            raise ValueError("FRITZ!Box returned an invalid TR-064 device description.") from exc
        services: list[dict[str, str]] = []
        for element in root.iter():
            if element.tag.endswith("service"):
                item = {}
                for child in element:
                    item[child.tag.split("}")[-1]] = (child.text or "").strip()
                if item.get("serviceType") and item.get("controlURL"):
                    services.append(item)
        return services

    def get_device_description(self) -> dict[str, str]:
        xml_text = self.http.request("GET", "/tr64desc.xml")
        try:
            root = ET.fromstring(xml_text)
        except ET.ParseError as exc:
            raise ValueError("FRITZ!Box returned an invalid TR-064 device description.") from exc
        wanted = {"manufacturer", "modelName", "modelNumber", "serialNumber", "friendlyName"}
        result = {}
        for element in root.iter():
            name = element.tag.split("}")[-1]
            if name in wanted and element.text:
                result[name] = element.text.strip()
        return result

    def connect(self, *args, **kwargs) -> Any:
        return self.get_device_description()
