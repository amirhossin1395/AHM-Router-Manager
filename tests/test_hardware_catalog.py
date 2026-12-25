import ast
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ahm_router_manager.core.catalog import get_catalog
from ahm_router_manager.core.hardware import HARDWARE_PROFILES, get_hardware_profile


class HardwareCatalogTests(unittest.TestCase):
    def test_catalog_has_93_models_and_hardware_metadata(self):
        models = get_catalog()
        self.assertEqual(len(models), 93)
        self.assertTrue(all("hardware" in model for model in models))

    def test_every_researched_profile_has_source_and_is_not_device_verified(self):
        self.assertGreater(len(HARDWARE_PROFILES), 0)
        for model_id in HARDWARE_PROFILES:
            with self.subTest(model_id=model_id):
                profile = get_hardware_profile(model_id)
                self.assertTrue(profile["manufacturer_specs_found"])
                self.assertIn(profile["status"], ("manufacturer_specs_found", "operator_specs_found"))
                self.assertIn(profile["source_type"], ("manufacturer", "operator"))
                self.assertEqual(profile["manufacturer_specs_found"], profile["source_type"] == "manufacturer")
                self.assertTrue(profile["source_url"].startswith("https://"))
                self.assertTrue(profile["source_name"])
                self.assertFalse(profile["hardware_verified"])

    def test_catalog_models_without_profiles_remain_explicitly_unknown(self):
        catalog_ids = {model["id"] for model in get_catalog()}
        self.assertTrue(set(HARDWARE_PROFILES).issubset(catalog_ids))
        unknown_ids = catalog_ids - set(HARDWARE_PROFILES)
        self.assertEqual(len(catalog_ids), len(HARDWARE_PROFILES) + len(unknown_ids))
        for model_id in unknown_ids:
            with self.subTest(model_id=model_id):
                profile = get_hardware_profile(model_id)
                self.assertEqual(profile["status"], "not_researched")
                self.assertEqual(profile["specs"], {})
                self.assertFalse(profile["hardware_verified"])

    def test_hardware_profile_dictionary_has_no_duplicate_model_ids(self):
        source_path = Path(__file__).resolve().parents[1] / "src/ahm_router_manager/core/hardware.py"
        module = ast.parse(source_path.read_text(encoding="utf-8"))
        assignment = next(
            node for node in module.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "HARDWARE_PROFILES"
                    for target in node.targets)
        )
        keys = [key.value for key in assignment.value.keys
                if isinstance(key, ast.Constant) and isinstance(key.value, str)]
        self.assertEqual(len(keys), len(set(keys)))

    def test_unknown_external_model_is_explicitly_unknown(self):
        profile = get_hardware_profile("not-in-catalog")
        self.assertEqual(profile["status"], "not_researched")
        self.assertEqual(profile["specs"], {})
        self.assertFalse(profile["hardware_verified"])


if __name__ == "__main__":
    unittest.main()
