import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.adapters.mikrotik import MikroTikRouterOSAdapter
from ahm_router_manager.server import _protocol_write


class RouterOSWriteTests(unittest.TestCase):
    def make_adapter(self):
        return MikroTikRouterOSAdapter("192.168.1.1", "ahm", "secret")

    def test_identity_validation(self):
        a = self.make_adapter()
        for value in ("", "bad name", "../evil", "x" * 64):
            with self.assertRaises(ValueError):
                a._validate_identity(value)
        a._validate_identity("AHM-Router_01")

    def test_dns_validation(self):
        a = self.make_adapter()
        self.assertEqual(a._validate_dns("1.1.1.1, 2606:4700:4700::1111"),
                         "1.1.1.1,2606:4700:4700::1111")
        for value in ("", "example.com", "1.1.1.1,,8.8.8.8", "1.1.1.1," * 5):
            with self.assertRaises(ValueError):
                a._validate_dns(value)

    def test_write_requires_confirmation(self):
        with self.assertRaisesRegex(ValueError, "confirmation"):
            _protocol_write("mikrotik", {"operation": "set_identity", "confirm": False})

    def test_other_protocol_write_is_not_faked(self):
        with self.assertRaisesRegex(ValueError, "not yet implemented"):
            _protocol_write("unifi", {"operation": "set_wifi", "confirm": True})

    def test_identity_write_reads_before_and_after(self):
        a = self.make_adapter()
        with patch("ahm_router_manager.server.MikroTikRouterOSAdapter", return_value=a):
            with patch.object(a, "get_identity", side_effect=[{"name":"old"},{"name":"new"}]):
                with patch.object(a, "_request", return_value=[] ) as req:
                    result = _protocol_write("mikrotik", {
                        "operation":"set_identity","confirm":True,"host":"192.168.1.1",
                        "username":"ahm","password":"secret","verify_tls":True,"name":"new"})
        self.assertEqual(result["result"]["previous"], {"name":"old"})
        self.assertEqual(result["result"]["current"], {"name":"new"})
        req.assert_called_once_with("POST", "/rest/system/identity/set", {"name":"new"})


if __name__ == "__main__":
    unittest.main()
