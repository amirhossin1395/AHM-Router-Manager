"""Dedicated simulator profile entry for Irancell TF-i60 H1; no physical driver."""
from ahm_router_manager.adapters.irancell import IrancellAdapter
MODEL_ID = "tf-i60-h1"
BRAND = "Irancell"
MODEL = "TF-i60 H1"
HARDWARE_VERIFIED = False
class Adapter(IrancellAdapter):
    def __init__(self):
        super().__init__(MODEL_ID, f"{BRAND} {MODEL}")
