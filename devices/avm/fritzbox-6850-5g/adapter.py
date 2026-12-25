"""Safe catalog adapter stub for AVM FRITZ!Box 6850 5G; no physical hardware I/O."""
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter

MODEL_ID = "fritzbox-6850-5g"
BRAND = "AVM"
MODEL = "FRITZ!Box 6850 5G"
HARDWARE_VERIFIED = False


class Adapter(RouterAdapter):
    key = MODEL_ID

    def info(self) -> AdapterInfo:
        return AdapterInfo(
            MODEL_ID,
            f"{BRAND} {MODEL}",
            "Catalog-only: exact hardware protocol and firmware are unverified.",
            "catalog-only",
            (),
        )

    def connect(self, *args, **kwargs):
        raise NotImplementedError(
            "No verified hardware driver exists. Use simulator mode only."
        )
