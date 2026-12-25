import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ahm_router_manager.adapters.openwrt_ubus import OpenWrtUbusAdapter, _ubus_payload
from ahm_router_manager.adapters.http_transport import validate_router_host

class ProtocolHardeningTests(unittest.TestCase):
    def test_openwrt_success_response_is_unwrapped(self):
        response=[{"jsonrpc":"2.0","id":1,"result":[0,{"ubus_rpc_session":"abc123"}]}]
        self.assertEqual(_ubus_payload(response),{"ubus_rpc_session":"abc123"})
    def test_openwrt_nonzero_status_rejected(self):
        with self.assertRaises(RuntimeError): _ubus_payload([{"result":[6,{}]}])
    def test_openwrt_login_stores_session(self):
        adapter=OpenWrtUbusAdapter("192.168.1.1","user","pass")
        with patch.object(adapter.http,"request",return_value=[{"result":[0,{"ubus_rpc_session":"token"}]}]): adapter.login()
        self.assertEqual(adapter.session_id,"token")
    def test_public_ip_rejected(self):
        with self.assertRaises(ValueError): validate_router_host("8.8.8.8")
    def test_private_ip_accepted(self):
        self.assertEqual(validate_router_host("192.168.1.1"),"192.168.1.1")
if __name__=="__main__": unittest.main()
