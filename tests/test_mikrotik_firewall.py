import sys, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from ahm_router_manager.adapters.mikrotik import MikroTikRouterOSAdapter
from ahm_router_manager.server import _protocol_plan, _protocol_commit
class MikroTikFirewallWriteTests(unittest.TestCase):
 def adapter(self): return MikroTikRouterOSAdapter('192.168.88.1','ahm','secret')
 def test_block_client_plan_and_commit(self):
  a=self.adapter(); anchor={'chain':'forward','action':'fasttrack-connection','.id':'*A'}
  expected={'chain':'forward','action':'drop','src-address':'192.168.88.50','out-interface-list':'WAN','comment':'AHM-RM:FW:camera'}
  with patch('ahm_router_manager.server.MikroTikRouterOSAdapter',return_value=a):
   with patch.object(a,'get_filter_rules',side_effect=[[anchor],[],[anchor],[],[],[expected]]):
    with patch.object(a,'add_firewall_block') as add:
     data={'host':'192.168.88.1','port':443,'username':'ahm','password':'secret','verify_tls':True,'operation':'add_firewall_block','name':'camera','source_ip':'192.168.88.50'}
     p=_protocol_plan('mikrotik',data); result=_protocol_commit('mikrotik',{**data,'plan_token':p['plan_token'],'confirm':True})
  self.assertTrue(result['ok']); add.assert_called_once_with(name='camera',source_ip='192.168.88.50',anchor_id='*A')
 def test_refuses_to_guess_firewall_order_without_fasttrack_anchor(self):
  a=self.adapter()
  with patch('ahm_router_manager.server.MikroTikRouterOSAdapter',return_value=a):
   with patch.object(a,'get_filter_rules',return_value=[]):
    data={'host':'192.168.88.1','username':'u','password':'p','operation':'add_firewall_block','name':'camera','source_ip':'192.168.88.50'}
    with self.assertRaisesRegex(ValueError,'FastTrack anchor'): _protocol_plan('mikrotik',data)
 def test_adapter_uses_fixed_firewall_filter_path_and_order_anchor(self):
  a=self.adapter()
  with patch.object(a,'_request',return_value={'ret':'*9'}) as req:
   a.add_firewall_block('camera','192.168.88.50','*A')
   self.assertEqual(req.call_args.args[1],'/rest/ip/firewall/filter/add')
   self.assertEqual(req.call_args.args[2]['place-before'],'*A')
if __name__=='__main__': unittest.main()
