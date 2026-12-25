"""Dedicated simulator profile entry for Irancell FD-i40 B2; no physical driver."""
from ahm_router_manager.adapters.irancell import IrancellAdapter
MODEL_ID = "fd-i40-b2"
BRAND = "Irancell"
MODEL = "FD-i40 B2"
HARDWARE_VERIFIED = False
class Adapter(IrancellAdapter):
    def __init__(self):
        super().__init__(MODEL_ID, f"{BRAND} {MODEL}")
