import sys, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from ahm_router_manager.adapters.openwrt_ubus import OpenWrtUbusAdapter
from ahm_router_manager.server import _protocol_plan, _protocol_commit

class OpenWrtExtendedWritesTests(unittest.TestCase):
 def adapter(self): return OpenWrtUbusAdapter('192.168.1.1','ahm','secret')
 def common(self,op,**kw): return {'host':'192.168.1.1','port':443,'username':'ahm','password':'secret','verify_tls':True,'operation':op,**kw}
 def test_firewall_block_plan_and_commit(self):
  a=self.adapter(); fw={'values':{'lan':{'.type':'zone','name':'lan'},'wan':{'.type':'zone','name':'wan'}}}
  after={'name':'AHM block camera','src':'lan','src_ip':'192.168.1.50','dest':'wan','family':'ipv4','target':'REJECT'}
  after_cfg={'values':{'lan':{'.type':'zone','name':'lan'},'wan':{'.type':'zone','name':'wan'},'ahm_block_camera':{'.type':'rule',**after}}}
  with patch('ahm_router_manager.server.OpenWrtUbusAdapter',return_value=a):
   with patch.object(a,'login'):
    with patch.object(a,'get_uci_config',side_effect=[fw,fw,after_cfg]):
     with patch.object(a,'add_uci_section') as add, patch.object(a,'apply_uci') as apply, patch.object(a,'confirm_uci') as confirm:
      data=self.common('add_firewall_block',name='camera',source_ip='192.168.1.50')
      p=_protocol_plan('openwrt',data); result=_protocol_commit('openwrt',{**data,'plan_token':p['plan_token'],'confirm':True})
  self.assertTrue(result['ok']); add.assert_called_once_with('firewall','rule','ahm_block_camera',after)
  apply.assert_called_once_with(timeout=90,rollback=True); confirm.assert_called_once_with()
 def test_port_forward_rejects_duplicate_external_port(self):
  a=self.adapter(); fw={'values':{'lan':{'.type':'zone','name':'lan'},'wan':{'.type':'zone','name':'wan'},'old':{'.type':'redirect','src':'wan','src_dport':'8443','proto':'tcp'}}}
  with patch('ahm_router_manager.server.OpenWrtUbusAdapter',return_value=a):
   with patch.object(a,'login'):
    with patch.object(a,'get_uci_config',return_value=fw):
     data=self.common('add_port_forward',name='web',protocol='tcp',external_port=8443,internal_ip='192.168.1.20',internal_port=443)
     with self.assertRaisesRegex(ValueError,'already uses this external port'): _protocol_plan('openwrt',data)
 def test_dhcp_reservation_plan_and_commit(self):
  a=self.adapter(); empty={'values':{}}; after={'values':{'ahm_host_printer':{'.type':'host','name':'printer','mac':'AA:BB:CC:DD:EE:FF','ip':'192.168.1.80'}}}
  with patch('ahm_router_manager.server.OpenWrtUbusAdapter',return_value=a):
   with patch.object(a,'login'):
    with patch.object(a,'get_uci_config',side_effect=[empty,empty,empty,empty,after]):
     with patch.object(a,'add_uci_section') as add, patch.object(a,'apply_uci'), patch.object(a,'confirm_uci'):
      data=self.common('add_dhcp_reservation',name='printer',mac_address='AA:BB:CC:DD:EE:FF',address='192.168.1.80')
      p=_protocol_plan('openwrt',data); result=_protocol_commit('openwrt',{**data,'plan_token':p['plan_token'],'confirm':True})
  self.assertTrue(result['ok']); add.assert_called_once_with('dhcp','host','ahm_host_printer',{'name':'printer','mac':'AA:BB:CC:DD:EE:FF','ip':'192.168.1.80'})
 def test_dhcp_reservation_rejects_existing_static_conflict(self):
  a=self.adapter(); cfg={'values':{'existing':{'.type':'host','mac':'AA:BB:CC:DD:EE:FF','ip':'192.168.1.80'}}}
  with patch('ahm_router_manager.server.OpenWrtUbusAdapter',return_value=a):
   with patch.object(a,'login'):
    with patch.object(a,'get_uci_config',return_value=cfg):
     data=self.common('add_dhcp_reservation',name='printer',mac_address='AA:BB:CC:DD:EE:FF',address='192.168.1.80')
     with self.assertRaisesRegex(ValueError,'already uses this MAC address'): _protocol_plan('openwrt',data)
 def test_uci_add_section_uses_fixed_method_and_typed_payload(self):
  a=self.adapter()
  with patch.object(a,'_rpc',return_value={'section':'ahm_block_camera'}) as rpc:
   a.add_uci_section('firewall','rule','ahm_block_camera',{'src':'lan','target':'REJECT'})
   rpc.assert_called_once_with('uci','add',{'config':'firewall','type':'rule','name':'ahm_block_camera','values':{'src':'lan','target':'REJECT'}})
 def test_uci_add_section_rejects_unapproved_package(self):
  a=self.adapter()
  with patch.object(a,'_rpc') as rpc:
   with self.assertRaisesRegex(ValueError,'not allowed'):
    a.add_uci_section('system','command','ahm_x',{'command':'reboot'})
   rpc.assert_not_called()
 def test_uci_add_section_rejects_unapproved_option(self):
  a=self.adapter()
  with patch.object(a,'_rpc') as rpc:
   with self.assertRaisesRegex(ValueError,'outside the write allow-list'):
    a.add_uci_section('firewall','rule','ahm_x',{'src':'lan','target':'REJECT','extra_option':'unsafe'})
   rpc.assert_not_called()
 def test_uci_add_section_rejects_mismatched_package_and_type(self):
  a=self.adapter()
  with patch.object(a,'_rpc') as rpc:
   with self.assertRaisesRegex(ValueError,'not allowed'):
    a.add_uci_section('dhcp','redirect','ahm_x',{'name':'x'})
   rpc.assert_not_called()
if __name__=='__main__': unittest.main()
