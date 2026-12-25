import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from ahm_router_manager.adapters.mikrotik import MikroTikRouterOSAdapter
from ahm_router_manager.server import _protocol_plan, _protocol_commit

class MikroTikExtraWriteTests(unittest.TestCase):
    def adapter(self): return MikroTikRouterOSAdapter('192.168.88.1','ahm','secret')
    def test_port_forward_plan_and_commit(self):
        a=self.adapter()
        expected={'chain':'dstnat','action':'dst-nat','protocol':'tcp','dst-port':'8443','in-interface-list':'WAN','to-addresses':'192.168.88.10','to-ports':'443','comment':'AHM-RM:PF:web'}
        with patch('ahm_router_manager.server.MikroTikRouterOSAdapter',return_value=a):
            with patch.object(a,'get_nat_rules',side_effect=[[],[],[],[expected]]):
                with patch.object(a,'add_port_forward') as add:
                    data={'host':'192.168.88.1','port':443,'username':'ahm','password':'secret','verify_tls':True,'operation':'add_port_forward','name':'web','protocol':'tcp','external_port':8443,'internal_ip':'192.168.88.10','internal_port':443}
                    p=_protocol_plan('mikrotik',data)
                    result=_protocol_commit('mikrotik',{**data,'plan_token':p['plan_token'],'confirm':True})
        self.assertTrue(result['ok'])
        add.assert_called_once_with(name='web',protocol='tcp',external_port=8443,internal_ip='192.168.88.10',internal_port=443)
    def test_queue_plan_rejects_public_ip(self):
        a=self.adapter()
        with patch('ahm_router_manager.server.MikroTikRouterOSAdapter',return_value=a):
            with patch.object(a,'get_simple_queues',return_value=[]):
                data={'host':'192.168.88.1','username':'u','password':'p','operation':'add_simple_queue','name':'kid','target_ip':'8.8.8.8','upload_mbps':5,'download_mbps':10}
                with self.assertRaisesRegex(ValueError,'private unicast'): _protocol_plan('mikrotik',data)
    def test_dhcp_reservation_rejects_existing_address_or_mac(self):
        a=self.adapter()
        with patch('ahm_router_manager.server.MikroTikRouterOSAdapter',return_value=a):
            with patch.object(a,'get_dhcp_leases',return_value=[{'address':'192.168.88.20','mac-address':'AA:BB:CC:DD:EE:FF'}]):
                data={'host':'192.168.88.1','username':'u','password':'p','operation':'add_dhcp_reservation','name':'printer','mac_address':'AA:BB:CC:DD:EE:FF','address':'192.168.88.20','server':'dhcp1'}
                with self.assertRaisesRegex(ValueError,'already uses'): _protocol_plan('mikrotik',data)
    def test_add_methods_use_fixed_allowlisted_paths(self):
        a=self.adapter()
        with patch.object(a,'_request',return_value={'ret':'*1'}) as req:
            a.add_port_forward('web','tcp',8443,'192.168.88.10',443)
            self.assertEqual(req.call_args.args[1],'/rest/ip/firewall/nat/add')
        with patch.object(a,'_request',return_value={'ret':'*2'}) as req:
            a.add_simple_queue('kid','192.168.88.20',5,20)
            self.assertEqual(req.call_args.args[1],'/rest/queue/simple/add')
        with patch.object(a,'_request',return_value={'ret':'*3'}) as req:
            a.add_dhcp_reservation('printer','aa:bb:cc:dd:ee:ff','192.168.88.30','dhcp1')
            self.assertEqual(req.call_args.args[1],'/rest/ip/dhcp-server/lease/add')

if __name__=='__main__': unittest.main()
