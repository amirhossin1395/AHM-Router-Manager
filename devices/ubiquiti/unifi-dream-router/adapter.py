"""Safe catalog adapter stub for Ubiquiti UniFi Dream Router (UDR); no hardware I/O."""
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
MODEL_ID = "unifi-dream-router"
BRAND = "Ubiquiti"
MODEL = "UniFi Dream Router (UDR)"
HARDWARE_VERIFIED = False
class Adapter(RouterAdapter):
    key = MODEL_ID
    def info(self) -> AdapterInfo:
        return AdapterInfo(MODEL_ID, f"{BRAND} {MODEL}", "Catalog-only: exact hardware protocol and firmware are unverified.", "catalog-only", ())
    def connect(self, *args, **kwargs):
        raise NotImplementedError("No verified hardware driver exists. Use simulator mode only.")
