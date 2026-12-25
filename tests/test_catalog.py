import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.core.catalog import get_catalog, get_capabilities

class CatalogTests(unittest.TestCase):
    def test_asus_and_nokia_are_in_catalog(self):
        brands = {item["brand_id"] for item in get_catalog()}
        self.assertIn("asus", brands)
        self.assertIn("nokia", brands)

    def test_only_three_models_are_simulator_only(self):
        models = get_catalog()
        simulated = [item["id"] for item in models if item["status"] == "simulator-only"]
        self.assertEqual(set(simulated), {"fd-i40-b1", "fd-i40-b2", "tf-i60-h1"})

    def test_catalog_models_are_not_hardware_verified(self):
        self.assertTrue(all(item["hardware_verified"] is False for item in get_catalog()))

    def test_capability_roadmap_has_stable_unique_ids(self):
        ids = [item["id"] for item in get_capabilities()]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn("vpn", ids)
        self.assertIn("diagnostics", ids)

if __name__ == "__main__":
    unittest.main()
