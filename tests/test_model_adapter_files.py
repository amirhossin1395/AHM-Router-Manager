import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ahm_router_manager.core.catalog import get_catalog

class ModelAdapterFileTests(unittest.TestCase):
    def test_every_catalog_model_has_its_own_adapter_and_guide(self):
        models = get_catalog()
        self.assertEqual(len(models), 93)
        for model in models:
            adapter = ROOT / model["adapter"]
            guide = ROOT / model["guide"]
            self.assertTrue(adapter.is_file(), f"Missing adapter: {adapter}")
            self.assertTrue(guide.is_file(), f"Missing guide: {guide}")
            source = adapter.read_text(encoding="utf-8")
            compile(source, str(adapter), "exec")
            self.assertIn(f'MODEL_ID = "{model["id"]}"', source)
            self.assertIn("HARDWARE_VERIFIED = False", source)

if __name__ == "__main__":
    unittest.main()
