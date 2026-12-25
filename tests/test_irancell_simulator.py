import unittest
from ahm_router_manager.core.simulator import RouterSimulator

class IrancellSimulatorTests(unittest.TestCase):
    def setUp(self):
        self.sim=RouterSimulator()
    def test_all_catalog_models_have_profiles_and_three_dedicated_irancell_profiles(self):
        models=self.sim.models()
        self.assertGreaterEqual(len(models),30)
        dedicated={m["id"] for m in models if m["status"]=="simulated-dedicated"}
        self.assertEqual(dedicated,{"fd-i40-b1","fd-i40-b2","tf-i60-h1"})
    def test_each_model_has_independent_state(self):
        self.sim.action("fd-i40-b1","wifi.update",{"ssid":"Changed"})
        self.assertEqual(self.sim.state("fd-i40-b1")["wifi"]["ssid"],"Changed")
        self.assertNotEqual(self.sim.state("fd-i40-b2")["wifi"]["ssid"],"Changed")
    def test_wifi_update_is_simulated(self):
        result=self.sim.action("tf-i60-h1","wifi.update",{"ssid":"AHM-Test"})
        self.assertTrue(result["simulated"])
        self.assertFalse(result["hardware_contacted"])
        self.assertEqual(self.sim.state("tf-i60-h1")["wifi"]["ssid"],"AHM-Test")
    def test_invalid_channel_rejected(self):
        with self.assertRaises(ValueError):
            self.sim.action("fd-i40-b1","wifi.update",{"channel":0})
    def test_unknown_model_rejected(self):
        with self.assertRaises(KeyError):
            self.sim.state("unknown")
if __name__=="__main__": unittest.main()
