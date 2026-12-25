"""Small registry for vendor-specific router adapters."""
from __future__ import annotations

from typing import Dict

from ahm_router_manager.adapters.base import RouterAdapter
from ahm_router_manager.adapters.openwrt import OpenWrtAdapter


class AdapterRegistry:
    def __init__(self) -> None:
        self._adapters: Dict[str, RouterAdapter] = {}

    def register(self, adapter: RouterAdapter) -> None:
        key = adapter.key.strip().lower()
        if not key:
            raise ValueError("Adapter key cannot be empty")
        if key in self._adapters:
            raise ValueError(f"Adapter already registered: {key}")
        self._adapters[key] = adapter

    def all(self) -> list[RouterAdapter]:
        return list(self._adapters.values())

    def get(self, key: str) -> RouterAdapter | None:
        return self._adapters.get(key.lower())


def default_registry() -> AdapterRegistry:
    registry = AdapterRegistry()
    registry.register(OpenWrtAdapter())
    return registry
