#!/usr/bin/env python3
"""Fresh process, no chat context: recover operating state from disk only."""
import json, subprocess, sys, hashlib, time
from pathlib import Path
H=Path.home(); out={}; t0=time.time()

agents=(H/"AGENTS.md").read_text()
markers=["Athena operating reset","Reads always","We use qudits",
         "memory qudits","Pro Advantage","separate situation spirals",
         "census-challenge","Creative insight"]
out["agents_markers"]={m:(m in agents) for m in markers}

def run(args, cwd=None):
    cp=subprocess.run(args,capture_output=True,text=True,timeout=180,cwd=cwd)
    return {"rc":cp.returncode,"stdout":cp.stdout[:4000],"stderr":cp.stderr[-800:]}

out["spiral_vault_verify"]=run([sys.executable,str(H/"workspace/harness/spiral-vault/spiral_vault.py"),"verify"])
out["prosthetic_self_check"]=run([sys.executable,str(H/"workspace/harness/prosthetic/prosthetic.py"),"self-check"])
out["prosthetic_plan_1000"]=run([sys.executable,str(H/"workspace/harness/prosthetic/prosthetic.py"),"plan","--ready","1000"])

v2=H/"workspace/harness/digital-qudits-2026-12-15-v2-memory-replacement"
checks={}
for line in (v2/"SHA256SUMS.txt").read_text().splitlines():
    if not line.strip(): continue
    want,name=line.split(None,1); name=name.strip().lstrip("*")
    got=hashlib.sha256((v2/name).read_bytes()).hexdigest()
    checks[name]=(got==want)
out["qudit_v2_hashes"]=checks
out["qudit_v2_results_lines"]=len((v2/"results.jsonl").read_text().splitlines())
out["ym_heartbeat"]=json.loads((H/"workspace/ym-sim/longrun_stage2b/heartbeat.json").read_text())
out["memory_files"]=sum(1 for p in (H/"memory").rglob("*.md"))
out["elapsed_s"]=round(time.time()-t0,3)
out["status"]="PASS" if (all(out["agents_markers"].values()) and all(checks.values())
    and out["spiral_vault_verify"]["rc"]==0) else "CHECK"
print(json.dumps(out))
