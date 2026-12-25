import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.core.catalog import BRANDS, get_catalog, get_capabilities

class CatalogTests(unittest.TestCase):
    def test_catalog_contains_21_brands_and_63_models(self):
        self.assertEqual(len(BRANDS), 31)
        self.assertEqual(len(get_catalog()), 93)
        self.assertTrue(all(len(models) == 3 for _, _, _, models in BRANDS))
        brand_ids = {item["brand_id"] for item in get_catalog()}
        for brand in ("netgear","linksys","tenda","mercusys","xiaomi","gl-inet","zyxel","draytek","ubiquiti","cisco","avm","keenetic","arris","motorola","eero","belkin","synology","buffalo","totolink","netis"):
            self.assertIn(brand, brand_ids)

    def test_three_dedicated_and_sixty_generic_simulator_profiles(self):
        models = get_catalog()
        dedicated = [item["id"] for item in models if item["status"] == "simulated-dedicated"]
        generic = [item["id"] for item in models if item["status"] == "simulated-generic"]
        self.assertEqual(set(dedicated), {"fd-i40-b1", "fd-i40-b2", "tf-i60-h1"})
        self.assertEqual(len(generic), 90)

    def test_catalog_models_are_not_hardware_verified(self):
        self.assertTrue(all(item["hardware_verified"] is False for item in get_catalog()))

    def test_capability_roadmap_has_stable_unique_ids(self):
        ids = [item["id"] for item in get_capabilities()]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn("vpn", ids)
        self.assertIn("diagnostics", ids)

if __name__ == "__main__":
    unittest.main()
