import unittest
from citation_report_builder import *
S=[{"id":"s1","title":"A","url":"mock://a"}]
class T(unittest.TestCase):
 def test_citation_marker(self):
  r=build_report("T",[{"text":"x","sources":["s1"]}],S); self.assertIn("[1]",r["markdown"])
 def test_coverage(self):
  r=build_report("T",[{"text":"x","sources":["s1"]},{"text":"y","sources":[]}],S)
  self.assertEqual(r["coverage"],0.5)
 def test_uncited_flagged(self):
  r=build_report("T",[{"text":"y","sources":[]}],S); self.assertEqual(r["uncited"],["y"])
 def test_publish_needs_approval(self):
  r=build_report("T",[{"text":"x","sources":["s1"]}],S)
  self.assertEqual(publish(r)["status"],"pending_approval")
 def test_publish_blocked_uncited(self):
  r=build_report("T",[{"text":"y","sources":[]}],S)
  self.assertEqual(publish(r,approved=True)["status"],"blocked_uncited")
 def test_publish_ok(self):
  r=build_report("T",[{"text":"x","sources":["s1"]}],S)
  self.assertEqual(publish(r,approved=True)["status"],"published")
 def test_empty_claims(self): self.assertRaises(ValueError,build_report,"T",[],S)
if __name__=="__main__": unittest.main()
