import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.server import LIVE_CAPABILITY_DOMAINS, PROTOCOLS, _live_capability_report


class LiveCapabilityReportTests(unittest.TestCase):
    def test_only_allowlisted_writes_are_advertised(self):
        report = _live_capability_report()
        self.assertEqual(report["protocols"]["mikrotik"]["write_operations"], ["set_identity", "set_dns"])
        self.assertEqual(report["protocols"]["openwrt"]["write_operations"], ["set_wifi", "set_dhcp_range"])
        for driver in ("fritz", "unifi"):
            self.assertEqual(report["protocols"][driver]["write_operations"], [])

    def test_partial_domains_are_explicit_and_scoped(self):
        report = _live_capability_report()
        self.assertEqual(report["domains"]["wifi"]["status"], "partial")
        self.assertEqual(report["domains"]["wifi"]["protocols"], {"openwrt": ["set_wifi"]})
        self.assertEqual(report["domains"]["dhcp"]["status"], "partial")
        self.assertEqual(report["domains"]["dhcp"]["protocols"], {"openwrt": ["set_dhcp_range"]})

    def test_unimplemented_domains_are_not_claimed_live(self):
        report = _live_capability_report()
        for domain in ("lan", "firewall", "vpn", "qos", "nat_port_forwarding", "wan"):
            self.assertEqual(report["domains"][domain]["status"], "simulator_only")
            self.assertEqual(report["domains"][domain]["protocols"], {})

    def test_report_never_claims_hardware_verification(self):
        report = _live_capability_report()
        self.assertFalse(report["hardware_verified"])
        self.assertFalse(report["model_firmware_verified"])

    def test_protocol_write_lists_match_actual_allowlist(self):
        self.assertEqual(tuple(PROTOCOLS["mikrotik"]["write_operations"]), ("set_identity", "set_dns"))
        self.assertEqual(tuple(PROTOCOLS["openwrt"]["write_operations"]), ("set_wifi", "set_dhcp_range"))
        self.assertTrue(all(not PROTOCOLS[d]["write_operations"] for d in ("fritz", "unifi")))


if __name__ == "__main__":
    unittest.main()
