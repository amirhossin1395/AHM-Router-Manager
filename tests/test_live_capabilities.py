import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from ahm_router_manager.server import _live_capability_report, PROTOCOLS

class LiveCapabilityReportTests(unittest.TestCase):
    def test_allowlisted_writes_are_advertised(self):
        report=_live_capability_report()
        self.assertEqual(report['protocols']['mikrotik']['write_operations'], ['set_identity','set_dns','add_port_forward','add_simple_queue','add_dhcp_reservation'])
        self.assertEqual(report['protocols']['openwrt']['write_operations'], ['set_wifi','set_dhcp_range'])
        for driver in ('fritz','unifi'): self.assertEqual(report['protocols'][driver]['write_operations'], [])
    def test_partial_domains_are_scoped(self):
        report=_live_capability_report()
        self.assertEqual(report['domains']['wifi']['protocols'], {'openwrt':['set_wifi']})
        self.assertEqual(report['domains']['dhcp']['protocols'], {'openwrt':['set_dhcp_range'],'mikrotik':['add_dhcp_reservation']})
        self.assertEqual(report['domains']['nat_port_forwarding']['protocols'], {'mikrotik':['add_port_forward']})
        self.assertEqual(report['domains']['qos']['protocols'], {'mikrotik':['add_simple_queue']})
    def test_unimplemented_domains_remain_simulator_only(self):
        report=_live_capability_report()
        for domain in ('lan','firewall','vpn','wan','guest_wifi','parental_controls'):
            self.assertEqual(report['domains'][domain]['status'],'simulator_only')
            self.assertEqual(report['domains'][domain]['protocols'],{})
    def test_no_hardware_verification_claim(self):
        report=_live_capability_report()
        self.assertFalse(report['hardware_verified']); self.assertFalse(report['model_firmware_verified'])
    def test_protocol_allowlists_match(self):
        self.assertEqual(tuple(PROTOCOLS['mikrotik']['write_operations']),('set_identity','set_dns','add_port_forward','add_simple_queue','add_dhcp_reservation'))
        self.assertEqual(tuple(PROTOCOLS['openwrt']['write_operations']),('set_wifi','set_dhcp_range'))
        self.assertTrue(all(not PROTOCOLS[d]['write_operations'] for d in ('fritz','unifi')))

if __name__=='__main__': unittest.main()
