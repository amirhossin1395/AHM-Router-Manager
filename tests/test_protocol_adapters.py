import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ahm_router_manager.adapters.http_transport import validate_router_host
from ahm_router_manager.adapters.mikrotik import MikroTikRouterOSAdapter
from ahm_router_manager.adapters.openwrt_ubus import OpenWrtUbusAdapter
from ahm_router_manager.adapters.fritz_tr064 import FritzTR064Adapter
from ahm_router_manager.adapters.unifi_network import UniFiNetworkAdapter


class ProtocolAdapterTests(unittest.TestCase):
    def test_public_ip_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_router_host("8.8.8.8")

    def test_private_ip_is_accepted(self):
        self.assertEqual(validate_router_host("192.168.1.1"), "192.168.1.1")

    def test_url_in_host_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_router_host("https://192.168.1.1")

    def test_mikrotik_adapter_is_read_only_surface(self):
        adapter = MikroTikRouterOSAdapter("192.168.88.1", "reader", "secret")
        with patch.object(adapter.http, "request", return_value={"uptime": "1h"}) as req:
            self.assertEqual(adapter.get_system_resource(), {"uptime": "1h"})
            self.assertEqual(req.call_args.args[0], "GET")
            self.assertEqual(req.call_args.args[1], "/rest/system/resource")

    def test_openwrt_requires_login_before_rpc(self):
        adapter = OpenWrtUbusAdapter("192.168.1.1", "reader", "secret")
        with self.assertRaises(RuntimeError):
            adapter.get_system_board()

    def test_fritz_adapter_uses_description_get(self):
        adapter = FritzTR064Adapter("192.168.178.1")
        with patch.object(adapter.http, "request", return_value="<root/>") as req:
            self.assertEqual(adapter.get_device_description(), {})
            self.assertEqual(req.call_args.args, ("GET", "/tr64desc.xml"))

    def test_unifi_rejects_path_injection(self):
        adapter = UniFiNetworkAdapter("192.168.1.1", "api-key")
        with self.assertRaises(ValueError):
            adapter.get_devices("../admin")


if __name__ == "__main__":
    unittest.main()
