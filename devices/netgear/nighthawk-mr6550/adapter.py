"""Safe catalog adapter stub for NETGEAR Nighthawk M6 Pro MR6550; no hardware I/O."""
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
MODEL_ID = "nighthawk-mr6550"
BRAND = "NETGEAR"
MODEL = "Nighthawk M6 Pro MR6550"
HARDWARE_VERIFIED = False
class Adapter(RouterAdapter):
    key = MODEL_ID
    def info(self) -> AdapterInfo:
        return AdapterInfo(MODEL_ID, f"{BRAND} {MODEL}", "Catalog-only: exact hardware protocol and firmware are unverified.", "catalog-only", ())
    def connect(self, *args, **kwargs):
        raise NotImplementedError("No verified hardware driver exists. Use simulator mode only.")
