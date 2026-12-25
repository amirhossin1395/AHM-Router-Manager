import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ahm_router_manager.server import PROTOCOLS, _protocol_read


class ProtocolApiTests(unittest.TestCase):
    def test_protocol_catalog_lists_only_allowlisted_read_methods(self):
        self.assertEqual(set(PROTOCOLS), {"mikrotik", "openwrt", "fritz", "unifi"})
        for driver in PROTOCOLS.values():
            self.assertTrue(driver["operations"])
            self.assertTrue(all(isinstance(x, str) for x in driver["operations"]))

    def test_unknown_driver_rejected(self):
        with self.assertRaises(ValueError):
            _protocol_read("unknown", {"host": "192.168.1.1"})

    def test_invalid_port_rejected(self):
        with self.assertRaises(ValueError):
            _protocol_read("fritz", {"host": "192.168.1.1", "port": 70000,
                                     "operation": "device_description"})

    def test_mikrotik_read_operation_dispatch(self):
        with patch("ahm_router_manager.server.MikroTikRouterOSAdapter") as cls:
            cls.return_value.get_system_resource.return_value = {"uptime": "1h"}
            result = _protocol_read("mikrotik", {
                "host": "192.168.88.1", "username": "readonly", "password": "x",
                "operation": "system_resource"})
            self.assertEqual(result, {"uptime": "1h"})
            cls.return_value.get_system_resource.assert_called_once()

    def test_unsupported_operation_rejected(self):
        with self.assertRaises(ValueError):
            _protocol_read("mikrotik", {"host": "192.168.88.1", "username": "r",
                                        "password": "x", "operation": "reboot"})


if __name__ == "__main__":
    unittest.main()
