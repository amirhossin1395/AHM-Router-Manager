"""Safe catalog adapter stub for Buffalo WSR-3200AX4S; no physical hardware I/O."""
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter

MODEL_ID = "wsr-3200ax4s"
BRAND = "Buffalo"
MODEL = "WSR-3200AX4S"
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
