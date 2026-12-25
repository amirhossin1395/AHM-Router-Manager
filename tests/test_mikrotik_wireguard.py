import base64, sys, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from ahm_router_manager.adapters.mikrotik import MikroTikRouterOSAdapter
from ahm_router_manager.server import _protocol_plan, _protocol_commit
KEY=base64.b64encode(bytes(range(32))).decode('ascii')
class MikroTikWireGuardTests(unittest.TestCase):
 def adapter(self): return MikroTikRouterOSAdapter('192.168.88.1','ahm','secret')
 def test_add_peer_plan_and_commit(self):
  a=self.adapter(); expected={'interface':'wg0','public-key':KEY,'allowed-address':'10.8.0.2/32','persistent-keepalive':'25s','comment':'AHM-RM:WG:phone'}
  with patch('ahm_router_manager.server.MikroTikRouterOSAdapter',return_value=a):
   with patch.object(a,'get_wireguard_interfaces',return_value=[{'name':'wg0'}]):
    with patch.object(a,'get_wireguard_peers',side_effect=[[],[],[],[],[],[expected]]):
     with patch.object(a,'add_wireguard_peer') as add:
      data={'host':'192.168.88.1','port':443,'username':'ahm','password':'secret','verify_tls':True,'operation':'add_wireguard_peer','name':'phone','interface':'wg0','public_key':KEY,'allowed_address':'10.8.0.2/32','endpoint_address':'','endpoint_port':0,'persistent_keepalive':25}
      p=_protocol_plan('mikrotik',data); result=_protocol_commit('mikrotik',{**data,'plan_token':p['plan_token'],'confirm':True})
  self.assertTrue(result['ok']); add.assert_called_once_with('wg0',KEY,'10.8.0.2/32',25,'',0,'phone')
 def test_rejects_overlapping_allowed_address(self):
  a=self.adapter()
  with patch('ahm_router_manager.server.MikroTikRouterOSAdapter',return_value=a):
   with patch.object(a,'get_wireguard_interfaces',return_value=[{'name':'wg0'}]):
    with patch.object(a,'get_wireguard_peers',return_value=[{'interface':'wg0','public-key':'B'*43+'=','allowed-address':'10.8.0.0/24'}]):
     data={'host':'192.168.88.1','username':'u','password':'p','operation':'add_wireguard_peer','name':'phone','interface':'wg0','public_key':KEY,'allowed_address':'10.8.0.2/32'}
     with self.assertRaisesRegex(ValueError,'overlaps'): _protocol_plan('mikrotik',data)
 def test_rejects_default_route_and_url_endpoint(self):
  a=self.adapter()
  with self.assertRaisesRegex(ValueError,'private IPv4 or IPv6'): a._wireguard_peer_payload('wg0',KEY,'0.0.0.0/0',25,'',0,'phone')
  with self.assertRaisesRegex(ValueError,'not a URL'): a._wireguard_peer_payload('wg0',KEY,'10.8.0.2/32',25,'https://vpn.example.com',51820,'phone')
 def test_add_peer_uses_fixed_rest_path(self):
  a=self.adapter()
  with patch.object(a,'_request',return_value={'ret':'*7'}) as req:
   a.add_wireguard_peer('wg0',KEY,'10.8.0.2/32',25,'',0,'phone')
   self.assertEqual(req.call_args.args[1],'/rest/interface/wireguard/peers/add')
if __name__=='__main__': unittest.main()
