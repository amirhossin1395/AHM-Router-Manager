"""Safe catalog adapter stub for Apple AirPort Extreme A1521; no hardware I/O."""
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
MODEL_ID = "airport-extreme-a1521"
BRAND = "Apple"
MODEL = "AirPort Extreme A1521"
HARDWARE_VERIFIED = False
class Adapter(RouterAdapter):
    key = MODEL_ID
    def info(self) -> AdapterInfo:
        return AdapterInfo(MODEL_ID, f"{BRAND} {MODEL}", "Catalog-only: exact hardware protocol and firmware are unverified.", "catalog-only", ())
    def connect(self, *args, **kwargs):
        raise NotImplementedError("No verified hardware driver exists. Use simulator mode only.")
