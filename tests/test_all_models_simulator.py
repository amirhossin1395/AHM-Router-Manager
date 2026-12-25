import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.core.catalog import BRANDS, get_catalog
from ahm_router_manager.core.simulator import RouterSimulator

class AllModelsSimulatorTests(unittest.TestCase):
    def setUp(self): self.sim = RouterSimulator()
    def test_catalog_has_21_brands_and_63_models(self):
        self.assertEqual(len(BRANDS),21)
        self.assertEqual(len(get_catalog()),63)
        self.assertEqual(len({m["id"] for m in get_catalog()}),63)
        self.assertTrue(all(len(models)==3 for _,_,_,models in BRANDS))
    def test_every_catalog_model_has_an_independent_simulator_profile(self):
        models=self.sim.models()
        self.assertEqual(len(models),63)
        for model in models:
            state=self.sim.state(model["id"])
            self.assertEqual(state["device"]["id"],model["id"])
            self.assertFalse(state["device"]["hardware_verified"])
            expected="dedicated-irancell-simulator" if model["id"] in {"fd-i40-b1","fd-i40-b2","tf-i60-h1"} else "generic-simulator"
            self.assertEqual(state["device"]["profile"],expected)
    def test_new_simulation_sections_exist_for_all_models(self):
        for model in self.sim.models():
            state=self.sim.state(model["id"])
            for section in ("qos","vpn","ipv6","dns","mesh","security","multiwan","automation","monitoring"):
                self.assertIn(section,state)
    def test_qos_update_is_simulated_and_validated(self):
        result=self.sim.action("rt-ax58u","qos.update",{"enabled":True,"download_limit_mbps":50})
        self.assertTrue(result["simulated"]); self.assertFalse(result["hardware_contacted"])
        self.assertEqual(self.sim.state("rt-ax58u")["qos"]["download_limit_mbps"],50)
        with self.assertRaises(ValueError): self.sim.action("rt-ax58u","qos.update",{"upload_limit_mbps":-1})
    def test_diagnostics_and_security_scan_are_synthetic(self):
        d=self.sim.action("gl-mt6000","diagnostics.run",{})
        self.assertEqual(d["diagnostic"]["result"],"simulated")
        s=self.sim.action("gl-mt6000","security.scan",{})
        self.assertTrue(s["findings"]); self.assertFalse(self.sim.state("gl-mt6000")["device"]["hardware_verified"])
    def test_backup_is_simulator_snapshot(self):
        result=self.sim.action("nighthawk-mr6550","backup.create",{})
        self.assertEqual(result["backup"]["type"],"in-memory simulator snapshot")
    def test_unknown_model_is_rejected(self):
        with self.assertRaises(KeyError): self.sim.state("made-up-model")

if __name__=="__main__": unittest.main()
