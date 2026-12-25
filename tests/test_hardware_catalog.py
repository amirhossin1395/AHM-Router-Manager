import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.core.catalog import get_catalog
from ahm_router_manager.core.hardware import get_hardware_profile


class HardwareCatalogTests(unittest.TestCase):
    def test_catalog_has_93_models_and_hardware_metadata(self):
        models = get_catalog()
        self.assertEqual(len(models), 93)
        self.assertTrue(all("hardware" in model for model in models))

    def test_researched_profiles_have_sources_and_are_not_device_verified(self):
        for model_id in ("rt-ax58u", "rt-ax86u", "rt-ax88u", "rb941-2nd",
                         "ax3000t", "gl-mt6000", "gl-axt1800", "mr70x",
                         "unifi-dream-router", "edgerouter-x", "mr7350", "nighthawk-mr6550",
                         "rt6600ax", "wrx560", "rt2600ac", "hopper-kn-3811",
                         "hero-4g-plus-kn-2311", "vigor-2865", "vigor-2927",
                         "vigor-2765", "fritzbox-7590-ax", "fastmile-5g-gateway-3-2", "tl-mr6400", "mr80x", "rax50",
                         "mx4200", "udm-se", "archer-mr600", "gl-mt3000", "mr7500", "dwr-953", "mf286c", "n6", "wxr-6000ax12s", "nr5103e", "archer-mr200", "dwr-920", "rb2011uias", "mc801a", "rx9-pro", "rv160", "wifi-beacon-g6", "orbi-rbk752", "rv340", "rv345", "fritzbox-6690-cable", "eero-pro-6e", "eero-max-7", "eero-6-plus", "titan-kn-1811", "wsr-5400ax6s", "x5000r"):
            profile = get_hardware_profile(model_id)
            self.assertTrue(profile["manufacturer_specs_found"])
            self.assertTrue(profile["source_url"].startswith("https://"))
            self.assertFalse(profile["hardware_verified"])

    def test_unknown_models_are_explicitly_unknown(self):
        profile = get_hardware_profile("fd-i40-b1")
        self.assertEqual(profile["status"], "not_researched")
        self.assertEqual(profile["specs"], {})
        self.assertFalse(profile["hardware_verified"])


if __name__ == "__main__":
    unittest.main()
