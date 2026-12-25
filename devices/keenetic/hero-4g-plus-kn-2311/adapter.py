"""Safe catalog adapter stub for Keenetic Hero 4G+ (KN-2311); no physical hardware I/O."""
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter

MODEL_ID = "hero-4g-plus-kn-2311"
BRAND = "Keenetic"
MODEL = "Hero 4G+ (KN-2311)"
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
