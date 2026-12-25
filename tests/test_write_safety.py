import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from ahm_router_manager.core.write_safety import issue,consume,record,events

class WriteSafetyTests(unittest.TestCase):
 def test_token_single_use_and_exact_binding(self):
  token=issue("mikrotik","192.168.88.1",443,"set_identity",{"name":"edge"},{"name":"old"})
  plan=consume(token,"mikrotik","192.168.88.1",443,"set_identity",{"name":"edge"})
  self.assertEqual(plan["before"],{"name":"old"})
  with self.assertRaises(ValueError):
   consume(token,"mikrotik","192.168.88.1",443,"set_identity",{"name":"edge"})
 def test_payload_mismatch_invalidates_token(self):
  token=issue("mikrotik","192.168.88.1",443,"set_dns",{"servers":"1.1.1.1"},{})
  with self.assertRaises(ValueError):
   consume(token,"mikrotik","192.168.88.1",443,"set_dns",{"servers":"8.8.8.8"})
  with self.assertRaises(ValueError):
   consume(token,"mikrotik","192.168.88.1",443,"set_dns",{"servers":"1.1.1.1"})
 def test_audit_has_no_secret_fields(self):
  record("mikrotik","set_dns","192.168.88.1","success")
  self.assertEqual(set(events()[-1]),{"time","driver","operation","target","outcome"})

if __name__=="__main__": unittest.main()
