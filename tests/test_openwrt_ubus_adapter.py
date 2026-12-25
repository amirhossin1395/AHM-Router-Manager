import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ahm_router_manager.adapters.openwrt_ubus import (
    OpenWrtUbusAdapter,
    _ubus_payload,
)


class OpenWrtUbusAdapterTests(unittest.TestCase):
    def make_adapter(self):
        return OpenWrtUbusAdapter("192.168.1.1", "ahm", "secret")

    def test_ubus_payload_extracts_success_response(self):
        self.assertEqual(_ubus_payload([{"result": [0, {"board_name": "test"}]}]),
                         {"board_name": "test"})

    def test_ubus_payload_rejects_nonzero_status_without_echoing_payload(self):
        with self.assertRaisesRegex(RuntimeError, "non-zero status"):
            _ubus_payload([{"result": [6, {"secret": "never echo"}]}])

    def test_ubus_payload_rejects_malformed_envelope(self):
        with self.assertRaisesRegex(RuntimeError, "unexpected ubus response"):
            _ubus_payload([{"result": [0]}])

    def test_rpc_requires_login(self):
        adapter = self.make_adapter()
        with self.assertRaisesRegex(RuntimeError, "Call login"):
            adapter.get_system_board()

    def test_login_stores_session_id_and_uses_bootstrap_session(self):
        adapter = self.make_adapter()
        response = [{"result": [0, {"ubus_rpc_session": "session-token"}]}]
        with patch.object(adapter.http, "request", return_value=response) as request:
            adapter.login()
        self.assertEqual(adapter.session_id, "session-token")
        args, kwargs = request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "/ubus")
        self.assertEqual(kwargs["body"]["params"][0], "0" * 32)
        self.assertEqual(kwargs["body"]["params"][1:3], ["session", "login"])

    def test_uci_set_validates_names_and_values_before_network(self):
        adapter = self.make_adapter()
        adapter.session_id = "session"
        with patch.object(adapter.http, "request") as request:
            with self.assertRaises(ValueError):
                adapter.set_uci_config("../wireless", "radio0", {"ssid": "safe"})
            with self.assertRaises(ValueError):
                adapter.set_uci_config("wireless", "radio0;uci", {"ssid": "safe"})
            with self.assertRaises(ValueError):
                adapter.set_uci_config("wireless", "radio0", {"ssid": object()})
            with self.assertRaisesRegex(ValueError, "limited to wireless and DHCP"):
                adapter.set_uci_config("network", "lan", {"ipaddr": "192.168.1.2"})
            with self.assertRaisesRegex(ValueError, "outside the write allow-list"):
                adapter.set_uci_config("wireless", "radio0", {"ssid": "safe", "hidden": "1"})
            request.assert_not_called()

    def test_uci_set_sends_only_validated_structured_values(self):
        adapter = self.make_adapter()
        adapter.session_id = "session"
        response = [{"result": [0, {"section": "radio0"}]}]
        with patch.object(adapter.http, "request", return_value=response) as request:
            result = adapter.set_uci_config("wireless", "radio0", {"ssid": "AHM-Test"})
        self.assertEqual(result, {"section": "radio0"})
        body = request.call_args.kwargs["body"]
        self.assertEqual(body["params"][1:], [
            "uci", "set", {"config": "wireless", "section": "radio0",
                           "values": {"ssid": "AHM-Test"}}
        ])

    def test_apply_requires_rollback_and_bounded_timeout(self):
        adapter = self.make_adapter()
        adapter.session_id = "session"
        with patch.object(adapter, "_rpc", return_value={}) as rpc:
            for timeout in (29, 181, True, 90.5):
                with self.subTest(timeout=timeout):
                    with self.assertRaises(ValueError):
                        adapter.apply_uci(timeout=timeout, rollback=True)
            with self.assertRaises(ValueError):
                adapter.apply_uci(timeout=90, rollback=False)
            rpc.assert_not_called()
            adapter.apply_uci(timeout=90, rollback=True)
            rpc.assert_called_once_with("uci", "apply", {"timeout": 90, "rollback": True})

    def test_adapter_metadata_does_not_claim_hardware_verification(self):
        info = self.make_adapter().info()
        self.assertEqual(info.status, "protocol-implemented-unverified")
        self.assertIn("set-wifi", info.capabilities)
        self.assertIn("set-dhcp-range", info.capabilities)


if __name__ == "__main__":
    unittest.main()
