import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.core.catalog import get_catalog
from ahm_router_manager.core.simulator import RouterSimulator

class AllModelsSimulatorTests(unittest.TestCase):
    def setUp(self):
        self.sim = RouterSimulator()
    def test_every_catalog_model_has_a_separate_simulator_profile(self):
        models = self.sim.models()
        self.assertEqual(len(models), len(get_catalog()))
        self.assertEqual(len({m["id"] for m in models}), len(models))
        for model in models:
            state = self.sim.state(model["id"])
            self.assertEqual(state["device"]["id"], model["id"])
            self.assertFalse(state["device"]["hardware_verified"])
    def test_new_simulation_sections_exist_for_all_models(self):
        for model in self.sim.models():
            state = self.sim.state(model["id"])
            for section in ("qos","vpn","ipv6","dns","mesh","security","multiwan","automation","monitoring"):
                self.assertIn(section, state)
    def test_qos_update_is_simulated_and_validated(self):
        result = self.sim.action("rt-ax58u","qos.update",{"enabled":True,"download_limit_mbps":50})
        self.assertTrue(result["simulated"])
        self.assertFalse(result["hardware_contacted"])
        self.assertEqual(self.sim.state("rt-ax58u")["qos"]["download_limit_mbps"],50)
        with self.assertRaises(ValueError):
            self.sim.action("rt-ax58u","qos.update",{"upload_limit_mbps":-1})
    def test_diagnostics_and_security_scan_are_synthetic(self):
        d = self.sim.action("fastmile-5g-gateway-3-2","diagnostics.run",{})
        self.assertEqual(d["diagnostic"]["result"],"simulated")
        s = self.sim.action("fastmile-5g-gateway-3-2","security.scan",{})
        self.assertTrue(s["findings"])
        self.assertFalse(self.sim.state("fastmile-5g-gateway-3-2")["device"]["hardware_verified"])
    def test_backup_is_simulator_snapshot(self):
        result = self.sim.action("archer-mr600","backup.create",{})
        self.assertEqual(result["backup"]["type"],"in-memory simulator snapshot")
    def test_unknown_model_is_rejected(self):
        with self.assertRaises(KeyError):
            self.sim.state("made-up-model")

if __name__ == "__main__":
    unittest.main()
