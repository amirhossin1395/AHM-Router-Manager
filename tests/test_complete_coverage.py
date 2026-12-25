import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ahm_router_manager.core.catalog import get_catalog
from ahm_router_manager.core.registry import default_registry
from ahm_router_manager.core.simulator import RouterSimulator


class CompleteCoverageTests(unittest.TestCase):
    def setUp(self):
        self.sim = RouterSimulator()

    def test_every_model_adapter_is_loaded(self):
        registry = default_registry()
        self.assertEqual(len(registry.all()), 94)  # 93 models + OpenWrt scaffold
        for model in get_catalog():
            adapter = registry.get(model["id"])
            self.assertIsNotNone(adapter)
            self.assertEqual(adapter.info().key, model["id"])
            self.assertFalse(getattr(adapter, "HARDWARE_VERIFIED", False))

    def test_invalid_updates_are_transactional(self):
        before = self.sim.state("rt-ax58u")["wifi"]
        with self.assertRaises(ValueError):
            self.sim.action("rt-ax58u", "wifi.update", {"ssid": "", "channel": 999})
        self.assertEqual(self.sim.state("rt-ax58u")["wifi"], before)

    def test_boolean_fields_reject_strings(self):
        with self.assertRaises(ValueError):
            self.sim.action("rt-ax58u", "wifi.update", {"enabled": "false"})

    def test_ip_addresses_are_validated(self):
        with self.assertRaises(ValueError):
            self.sim.action("rt-ax58u", "dns.update", {"primary": "not-an-ip"})

    def test_client_rename_and_sms_read(self):
        self.sim.action("rt-ax58u", "client.rename", {"client_id": "c1", "name": "My Phone"})
        self.assertEqual(self.sim.state("rt-ax58u")["clients"][0]["name"], "My Phone")
        self.sim.action("rt-ax58u", "sms.read", {"id": "s1"})
        self.assertTrue(self.sim.state("rt-ax58u")["sms"][0]["read"])

    def test_port_forward_rejects_bad_ip_and_port(self):
        with self.assertRaises(ValueError):
            self.sim.action("rt-ax58u", "port.add", {"name": "Bad", "external_port": 80, "internal_port": 80, "internal_ip": "bad"})
        self.assertEqual(self.sim.state("rt-ax58u")["port_forwards"], [])


if __name__ == "__main__":
    unittest.main()
