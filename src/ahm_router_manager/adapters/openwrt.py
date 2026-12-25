"""OpenWrt adapter scaffold.

This module deliberately performs no network requests and makes no configuration
changes. A future implementation must use documented, authenticated interfaces.
"""
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter


class OpenWrtAdapter(RouterAdapter):
    key = "openwrt"

    def info(self) -> AdapterInfo:
        return AdapterInfo(
            key=self.key,
            name="OpenWrt",
            description="Integration scaffold; authenticated API support is not implemented yet.",
            status="planned",
            capabilities=(),
        )
