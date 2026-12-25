"""Registry for model-specific adapter entries.

Catalog adapters are loaded from this repository's devices/ tree. Loading an
adapter never opens a network connection; physical integrations remain disabled
until a vendor protocol has been documented and tested.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Dict

from ahm_router_manager.adapters.base import RouterAdapter
from ahm_router_manager.adapters.openwrt import OpenWrtAdapter
from ahm_router_manager.core.catalog import get_catalog


class AdapterRegistry:
    def __init__(self):
        self._adapters: Dict[str, RouterAdapter] = {}

    def register(self, adapter: RouterAdapter):
        key = adapter.key.strip().lower()
        if not key or key in self._adapters:
            raise ValueError("Invalid or duplicate adapter key")
        self._adapters[key] = adapter

    def all(self):
        return list(self._adapters.values())

    def get(self, key):
        return self._adapters.get(key.lower())


def _load_model_adapter(model):
    root = Path(__file__).resolve().parents[3]
    source = root / model["adapter"]
    if not source.is_file():
        raise FileNotFoundError(f"Missing adapter source for {model['id']}")
    module_name = "ahm_device_" + model["id"].replace("-", "_")
    spec = importlib.util.spec_from_file_location(module_name, source)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load adapter for {model['id']}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    adapter_type = getattr(module, "Adapter", None)
    if adapter_type is None:
        raise TypeError(f"Adapter class missing for {model['id']}")
    adapter = adapter_type()
    if adapter.key.lower() != model["id"]:
        raise ValueError(f"Adapter key mismatch for {model['id']}")
    return adapter


def default_registry():
    registry = AdapterRegistry()
    registry.register(OpenWrtAdapter())
    for model in get_catalog():
        registry.register(_load_model_adapter(model))
    return registry
