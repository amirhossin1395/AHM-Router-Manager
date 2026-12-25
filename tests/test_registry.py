import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ahm_router_manager.core.registry import AdapterRegistry, default_registry
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter


class DummyAdapter(RouterAdapter):
    key = "dummy"

    def info(self):
        return AdapterInfo(self.key, "Dummy", "Test adapter", "test")


class RegistryTests(unittest.TestCase):
    def test_default_registry_contains_openwrt_scaffold(self):
        registry = default_registry()
        self.assertIsNotNone(registry.get("openwrt"))
        self.assertEqual(registry.get("openwrt").info().status, "planned")

    def test_register_and_lookup_case_insensitive(self):
        registry = AdapterRegistry()
        registry.register(DummyAdapter())
        self.assertIsNotNone(registry.get("DUMMY"))

    def test_duplicate_registration_rejected(self):
        registry = AdapterRegistry()
        registry.register(DummyAdapter())
        with self.assertRaises(ValueError):
            registry.register(DummyAdapter())


if __name__ == "__main__":
    unittest.main()
