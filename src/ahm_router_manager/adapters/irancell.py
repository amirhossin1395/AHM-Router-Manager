"""Irancell model profiles; all capabilities are simulator-only until verified."""
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
class IrancellAdapter(RouterAdapter):
    def __init__(self, model_id, name):
        self.key=model_id
        self.name=name
    def info(self):
        return AdapterInfo(self.key,self.name,"Hardware-free simulator profile; physical protocol not verified.","simulated",("dashboard","status","wifi","guest_wifi","lan_dhcp","apn","network_mode","dns","firewall","clients","client_block","parental_controls","port_forwarding","sms_inbox","system","reboot","factory_reset","audit_log"))
