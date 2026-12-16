import copy, hashlib, json, pathlib, tempfile, unittest
import solve_library as s
class T(unittest.TestCase):
 def setUp(self): self.e=s.load()
 def test_registry_valid(self): self.assertEqual(s.validate(self.e),[])
 def test_counts(self): self.assertEqual(len(self.e),18)
 def test_known_hash(self): self.assertEqual(hashlib.sha256(b"abc").hexdigest(),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
 def test_tamper(self):
  x=copy.deepcopy(self.e); x[1]["grade"]="ESTABLISHED"; self.assertTrue(any("tampered" in a for a in s.validate(x)))
 def test_chain_break(self):
  x=copy.deepcopy(self.e); del x[1]; self.assertTrue(s.validate(x))
 def test_grade_inflation(self):
  x=copy.deepcopy(self.e[:1]); x[0].update(grade="MACHINE-CHECKED",independent_checks=[]); x[0]["entry_hash"]=s.entry_hash(x[0]); self.assertTrue(any("inflation" in a for a in s.validate(x)))
 def test_sorry_scan(self): self.assertEqual(s.text_scan("theorem t : True := sorry\naxiom mine : False")["sorry"],1)
 def test_clean_scan(self): self.assertEqual(s.text_scan("theorem t : True := trivial")["sorry"],0)
 def test_missing_artifact_tiers(self):
  ns=[e for e in self.e if e["grade"]=="MISSING ARTIFACT"][0]; self.assertEqual(s.eligible(ns),[0,1])
 def test_duplicate_intake_refused(self):
  with self.assertRaises(ValueError): s.intake(dict(self.e[0]))
 def test_local_hash_missing(self): self.assertIsNone(s.sha256_file("/no/such/file"))
if __name__=="__main__": unittest.main()
