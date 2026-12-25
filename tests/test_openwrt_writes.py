import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.server import _protocol_plan, _protocol_commit


class OpenWrtWriteTests(unittest.TestCase):
    def make_adapter(self):
        from ahm_router_manager.adapters.openwrt_ubus import OpenWrtUbusAdapter
        return OpenWrtUbusAdapter("192.168.1.1", "ahm", "secret")

    def test_wifi_plan_masks_old_and_new_key(self):
        a = self.make_adapter()
        values = {"values": {"radio0": {".type": "wifi-iface", "ssid": "old", "key": "oldsecret", "encryption": "psk2"}}}
        with patch("ahm_router_manager.server.OpenWrtUbusAdapter", return_value=a):
            with patch.object(a, "login"):
                with patch.object(a, "get_uci_config", return_value=values):
                    p = _protocol_plan("openwrt", {"host":"192.168.1.1","port":443,"username":"ahm","password":"secret",
                        "verify_tls":True,"operation":"set_wifi","section":"radio0","ssid":"NewSSID","wifi_password":"newsecret123"})
        self.assertEqual(p["before"]["key"], "••••••••")
        self.assertEqual(p["after"]["key"], "••••••••")
        self.assertNotIn("oldsecret", str(p))
        self.assertNotIn("newsecret123", str(p))

    def test_wifi_rejects_non_wifi_section_and_open_network(self):
        a = self.make_adapter()
        with patch("ahm_router_manager.server.OpenWrtUbusAdapter", return_value=a):
            with patch.object(a, "login"):
                with patch.object(a, "get_uci_config", return_value={"values":{"lan":{".type":"interface"}}}):
                    with self.assertRaisesRegex(ValueError, "not an existing Wi-Fi"):
                        _protocol_plan("openwrt", {"host":"192.168.1.1","username":"u","password":"p","operation":"set_wifi","section":"lan","ssid":"SSID","wifi_password":"12345678"})
                with patch.object(a, "get_uci_config", return_value={"values":{"radio0":{".type":"wifi-iface","encryption":"none"}}}):
                    with self.assertRaisesRegex(ValueError, "WPA encryption"):
                        _protocol_plan("openwrt", {"host":"192.168.1.1","username":"u","password":"p","operation":"set_wifi","section":"radio0","ssid":"SSID","wifi_password":"12345678"})

    def test_dhcp_range_validation(self):
        a = self.make_adapter()
        with patch("ahm_router_manager.server.OpenWrtUbusAdapter", return_value=a):
            with patch.object(a, "login"):
                with patch.object(a, "get_uci_config", return_value={"values":{"lan":{".type":"dhcp","interface":"lan","start":"100","limit":"150","leasetime":"12h"}}}):
                    with self.assertRaisesRegex(ValueError, "inside host offsets"):
                        _protocol_plan("openwrt", {"host":"192.168.1.1","username":"u","password":"p","operation":"set_dhcp_range","section":"lan","start":120,"limit":150,"leasetime":"12h"})

    def test_wifi_commit_uses_rollback_and_confirms_only_after_readback(self):
        a = self.make_adapter()
        old = {"values":{"radio0":{".type":"wifi-iface","ssid":"old","key":"oldsecret","encryption":"psk2"}}}
        new = {"values":{"radio0":{".type":"wifi-iface","ssid":"NewSSID","key":"newsecret123","encryption":"psk2"}}}
        with patch("ahm_router_manager.server.OpenWrtUbusAdapter", return_value=a):
            with patch.object(a, "login"):
                with patch.object(a, "get_uci_config", side_effect=[old, old, new]):
                    with patch.object(a, "set_uci_config") as setter, patch.object(a, "apply_uci") as apply, patch.object(a, "confirm_uci") as confirm:
                        data={"host":"192.168.1.1","port":443,"username":"ahm","password":"secret","verify_tls":True,
                              "operation":"set_wifi","section":"radio0","ssid":"NewSSID","wifi_password":"newsecret123"}
                        preview=_protocol_plan("openwrt",data)
                        result=_protocol_commit("openwrt",{**data,"plan_token":preview["plan_token"],"confirm":True})
        self.assertTrue(result["ok"])
        setter.assert_called_once_with("wireless","radio0",{"ssid":"NewSSID","key":"newsecret123"})
        apply.assert_called_once_with(timeout=90,rollback=True)
        confirm.assert_called_once_with()
        self.assertNotIn("newsecret123",str(result))

if __name__ == "__main__":
    unittest.main()
