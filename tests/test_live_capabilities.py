import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from ahm_router_manager.server import _live_capability_report, PROTOCOLS
class LiveCapabilityReportTests(unittest.TestCase):
 def test_allowlisted_writes(self):
  r=_live_capability_report()
  self.assertEqual(r['protocols']['mikrotik']['write_operations'],['set_identity','set_dns','add_port_forward','add_firewall_block','add_simple_queue','add_dhcp_reservation','add_wireguard_peer'])
  self.assertEqual(r['protocols']['openwrt']['write_operations'],['set_wifi','set_dhcp_range','add_firewall_block','add_port_forward','add_dhcp_reservation'])
  for d in ('fritz','unifi'): self.assertEqual(r['protocols'][d]['write_operations'],[])
 def test_partial_domains_are_scoped(self):
  r=_live_capability_report()
  self.assertEqual(r['domains']['wifi']['protocols'],{'openwrt':['set_wifi']})
  self.assertEqual(r['domains']['dhcp']['protocols'],{'openwrt':['set_dhcp_range','add_dhcp_reservation'],'mikrotik':['add_dhcp_reservation']})
  self.assertEqual(r['domains']['nat_port_forwarding']['protocols'],{'mikrotik':['add_port_forward'],'openwrt':['add_port_forward']})
  self.assertEqual(r['domains']['firewall']['protocols'],{'mikrotik':['add_firewall_block'],'openwrt':['add_firewall_block']})
  self.assertEqual(r['domains']['qos']['protocols'],{'mikrotik':['add_simple_queue']})
  self.assertEqual(r['domains']['vpn']['protocols'],{'mikrotik':['add_wireguard_peer']})
 def test_unimplemented_domains_stay_simulator_only(self):
  r=_live_capability_report()
  for d in ('lan','wan','cellular_apn','ipv6','guest_wifi','parental_controls','mesh'):
   self.assertEqual(r['domains'][d]['status'],'simulator_only'); self.assertEqual(r['domains'][d]['protocols'],{})
 def test_hardware_never_claimed_verified(self):
  r=_live_capability_report(); self.assertFalse(r['hardware_verified']); self.assertFalse(r['model_firmware_verified'])
 def test_protocol_allowlists_match(self):
  self.assertEqual(tuple(PROTOCOLS['mikrotik']['write_operations']),('set_identity','set_dns','add_port_forward','add_firewall_block','add_simple_queue','add_dhcp_reservation','add_wireguard_peer'))
  self.assertEqual(tuple(PROTOCOLS['openwrt']['write_operations']),('set_wifi','set_dhcp_range','add_firewall_block','add_port_forward','add_dhcp_reservation'))
if __name__=='__main__': unittest.main()
