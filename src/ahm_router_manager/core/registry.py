"""Registry for model-specific router adapters."""
from typing import Dict
from ahm_router_manager.adapters.base import RouterAdapter
from ahm_router_manager.adapters.openwrt import OpenWrtAdapter
from ahm_router_manager.adapters.irancell import IrancellAdapter
class AdapterRegistry:
    def __init__(self): self._adapters: Dict[str,RouterAdapter]={}
    def register(self,adapter):
        key=adapter.key.strip().lower()
        if not key or key in self._adapters: raise ValueError("Invalid or duplicate adapter key")
        self._adapters[key]=adapter
    def all(self): return list(self._adapters.values())
    def get(self,key): return self._adapters.get(key.lower())
def default_registry():
    r=AdapterRegistry(); r.register(OpenWrtAdapter())
    for mid,name in [("fd-i40-b1","Irancell FD-i40 B1"),("fd-i40-b2","Irancell FD-i40 B2"),("tf-i60-h1","Irancell TF-i60 H1")]:
        r.register(IrancellAdapter(mid,name))
    return r
