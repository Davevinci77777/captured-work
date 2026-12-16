#!/usr/bin/env python3
"""Athena Solve Library v1. Registry + safe text-only validator tiers.
Never downloads, never executes proof code. Lean/kernel tiers are plans
that require explicit approval, exact versions, and a sandbox."""
import argparse, hashlib, json, pathlib, re, sys
from collections import Counter
ROOT=pathlib.Path(__file__).resolve().parent
GRADES={"ESTABLISHED","MACHINE-CHECKED","CLAIMED","MISSING ARTIFACT","NOT ESTABLISHED","LOCAL ANALYTIC","FAILED","UNKNOWN"}
REQUIRED=["id","problem","claim","claimant","date","grade","statement_source","artifacts","hashes","formal_system","axioms","independent_checks","local_check_status","faithfulness_risk","next_validator_step","size_compute","record_source","loaded","history","prev_hash","entry_hash"]
TIERS={0:"metadata/schema",1:"hash/provenance",2:"statement & definition audit (reading)",3:"sorry/axiom text scan",4:"bridge check (sandbox, exact versions, approval)",5:"kernel check of inert export (approval, stop condition)",6:"full rebuild (large compute)",7:"informal -> formalization lane"}
STANDARD_AXIOMS={"propext","Classical.choice","Quot.sound"}
def entry_hash(e):
 d={k:v for k,v in e.items() if k!="entry_hash"}; return hashlib.sha256(json.dumps(d,sort_keys=True).encode()).hexdigest()
def load(p=ROOT/"registry.jsonl"):
 return [json.loads(x) for x in pathlib.Path(p).read_text().splitlines() if x.strip()]
def validate(entries):
 errs=[]; prev="GENESIS"; ids=set()
 for i,e in enumerate(entries):
  for k in REQUIRED:
   if k not in e: errs.append(f"{i}: missing {k}")
  if e.get("id") in ids: errs.append(f"{i}: duplicate id")
  ids.add(e.get("id"))
  if e.get("grade") not in GRADES: errs.append(f"{i}: bad grade {e.get('grade')}")
  if e.get("prev_hash")!=prev: errs.append(f"{i}: chain break")
  if e.get("entry_hash")!=entry_hash(e): errs.append(f"{i}: tampered/hash mismatch {e.get('id')}")
  prev=e.get("entry_hash")
  if e.get("grade")=="MACHINE-CHECKED" and not e.get("independent_checks"): errs.append(f"{i}: grade inflation, no independent check")
  if e.get("grade")=="ESTABLISHED" and not e.get("independent_checks"): errs.append(f"{i}: established without acceptance record")
  if e.get("grade")=="MISSING ARTIFACT" and "certificate" not in json.dumps(e).lower() and "missing" not in json.dumps(e).lower(): errs.append(f"{i}: missing-artifact unexplained")
 return errs
def sha256_file(p):
 p=pathlib.Path(p).expanduser()
 return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
def text_scan(text):
 """Tier 3, text only: flags sorry/admit/axiom declarations. Not a proof check."""
 return {"sorry":len(re.findall(r'\bsorry\b',text)),"admit":len(re.findall(r'\badmit\b',text)),
 "axiom_decls":re.findall(r'^\s*axiom\s+(\S+)',text,re.M),
 "nonstandard_axioms":sorted(set(re.findall(r'#print axioms.*',text)))}
def eligible(e):
 if e["grade"]=="MISSING ARTIFACT": return [0,1]
 if e["grade"]=="NOT ESTABLISHED": return [0,7]
 if e["grade"]=="LOCAL ANALYTIC": return [0,1,2,7]
 return [0,1,2,3,4,5,6]
def intake(new, path=ROOT/"registry.jsonl"):
 entries=load(path) if pathlib.Path(path).exists() else []
 if any(e["id"]==new["id"] for e in entries): raise ValueError("duplicate id; append a dated correction entry with a new id instead")
 new=dict(new); new["prev_hash"]=entries[-1]["entry_hash"] if entries else "GENESIS"; new["entry_hash"]=entry_hash(new)
 errs=validate(entries+[new])
 if errs: raise ValueError("; ".join(errs))
 with open(path,"a") as f: f.write(json.dumps(new,sort_keys=True)+"\n")
 return new
def report(entries):
 c=Counter(e["grade"] for e in entries)
 return {"entries":len(entries),"by_grade":dict(sorted(c.items())),"errors":validate(entries),
 "queue":[{"id":e["id"],"grade":e["grade"],"next":e["next_validator_step"],"tiers":eligible(e)} for e in entries]}
if __name__=="__main__":
 a=argparse.ArgumentParser(); a.add_argument("cmd",choices=["check","report","tiers","scan"]); a.add_argument("path",nargs="?"); x=a.parse_args()
 if x.cmd=="tiers": print(json.dumps(TIERS,indent=2))
 elif x.cmd=="scan": print(json.dumps(text_scan(pathlib.Path(x.path).read_text()),indent=2))
 else:
  r=report(load()); print(json.dumps(r if x.cmd=="report" else {k:r[k] for k in ("entries","by_grade","errors")},indent=2)); sys.exit(1 if r["errors"] else 0)
