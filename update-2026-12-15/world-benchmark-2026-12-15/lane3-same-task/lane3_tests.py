#!/usr/bin/env python3
import os, sys, json, time, hashlib, math, re, subprocess
from pathlib import Path
from multiprocessing import Pool

HOME = Path.home()
OUT = HOME/"workspace/harness/world-benchmark-2026-12-15/lane3-same-task"
R = {}
sys.set_int_max_str_digits(1000000)

def mem_avail():
    for l in open("/proc/meminfo"):
        if l.startswith("MemAvailable:"): return int(l.split()[1])*1024
def guard(name):
    a = mem_avail()
    if a < 160*1024*1024: raise RuntimeError(f"memory guard: {name} avail={a}")
    return a
def ym():
    hb = json.loads((HOME/"workspace/ym-sim/longrun_stage2b/heartbeat.json").read_text())
    pid = hb["pid"]; alive=False; cmd=""
    try:
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().replace(b"\0",b" ").decode(errors="ignore")
        alive = "ym_longrun_stage2b" in cmd
    except Exception: pass
    return {"heartbeat": hb, "pid_alive_ym": alive, "cmdline": cmd.strip()}

# ---- Test A
def census(root):
    n=b=0; errs=0
    for dp, dns, fns in os.walk(root, followlinks=False):
        for f in fns:
            p=os.path.join(dp,f)
            try:
                if os.path.islink(p): continue
                st=os.stat(p); n+=1; b+=st.st_size
            except OSError: errs+=1
    return {"files":n,"bytes":b,"stat_errors":errs}

SENS = re.compile(r"(secret|credential|\.env|password|id_rsa|id_ed25519|\.pem$|\.key$|token)", re.I)
EXTS = {".md",".txt",".json",".jsonl",".py",".yaml",".yml",".csv",".c"}
def text_files():
    files=[]
    roots=[HOME/"memory", HOME/"workspace/harness"]
    singles=[HOME/x for x in ("MEMORY.md","AGENTS.md","SOUL.md","IDENTITY.md","USER.md")]
    for p in singles:
        if p.is_file(): files.append(p)
    for root in roots:
        for dp,dns,fns in os.walk(root, followlinks=False):
            dns[:] = [d for d in dns if not d.startswith(".") and d!="__pycache__"
                      and "world-benchmark-2026-12-15" not in d]
            for f in fns:
                p=Path(dp)/f
                if p.suffix.lower() not in EXTS or SENS.search(str(p)) or p.is_symlink(): continue
                try:
                    if p.stat().st_size <= 20*1024*1024: files.append(p)
                except OSError: pass
    return sorted(set(files))

def test_a():
    guard("A"); t0=time.time()
    cen={"memory":census(HOME/"memory"), "workspace":census(HOME/"workspace")}
    t_census=time.time()-t0
    files=text_files()
    needles=["MEMQUDIT-001","Spiral Vault","digital qudits","Stage 2b"]
    nb=[n.encode() for n in needles]
    occ={n:0 for n in needles}; fw={n:0 for n in needles}; total=0; skipped=0
    t0=time.time()
    for p in files:
        try: data=p.read_bytes()
        except OSError: skipped+=1; continue
        total+=len(data)
        for n,b in zip(needles,nb):
            c=data.count(b); occ[n]+=c; fw[n]+= (1 if c else 0)
    t_search=time.time()-t0
    occ2={n:0 for n in needles}; t0=time.time()
    for p in files:
        try: s=p.read_bytes().decode(errors="ignore")
        except OSError: continue
        for n in needles: occ2[n]+=s.count(n)
    t_verify=time.time()-t0
    return {"census":cen,"census_s":round(t_census,3),
      "text_corpus_files":len(files),"text_corpus_bytes":total,"skipped_unreadable":skipped,
      "occurrences":occ,"files_with_hits":fw,"search_s":round(t_search,3),
      "verify_occurrences":occ2,"verify_s":round(t_verify,3),
      "match": occ==occ2, "status":"PASS" if occ==occ2 else "FAIL"}

# ---- Test B
def arctan_inv(x, scale):
    # arctan(1/x)*scale, integer series
    x2=x*x; term=scale//x; total=term; n=1; sign=-1
    while True:
        term//=x2; n+=2; add=term//n
        if add==0 and term==0: break
        total += sign*add; sign=-sign
        if term==0: break
    return total
def pi_digits(digits, guard_d):
    scale=10**(digits+guard_d)
    pi=16*arctan_inv(5,scale)-4*arctan_inv(239,scale)
    s=str(pi//(10**guard_d))
    return s  # '3' + digits decimals (may be digits+1 chars)
def test_b():
    guard("B"); out={}
    t0=time.time(); N=20_000_000
    sieve=bytearray(b"\x01")*((N//2)); sieve[0]=0
    for i in range(3,int(N**0.5)+1,2):
        if sieve[i//2]:
            step=i; start=i*i//2
            sieve[start::step]=b"\x00"*(((len(sieve)-1-start)//step)+1)
    pi20=1+sum(sieve); pi10=1+sum(sieve[:5_000_000])
    out["primes"]={"pi_10m":pi10,"pi_10m_known":664579,"pi_20m":pi20,
                   "s":round(time.time()-t0,3),"status":"PASS" if pi10==664579 else "FAIL"}
    del sieve
    t0=time.time(); s1=pi_digits(5000,20); s2=pi_digits(5000,60)
    known="314159265358979323846264338327950288419716939937510"
    out["pi"]={"digits":5000,"len":len(s1),"guard_match":s1==s2,
      "prefix_ok":s1.startswith(known),"sha256":hashlib.sha256(s1.encode()).hexdigest(),
      "s":round(time.time()-t0,3),
      "status":"PASS" if s1==s2 and s1.startswith(known) else "FAIL"}
    t0=time.time(); sys.set_int_max_str_digits(1000000)
    f=str(math.factorial(50000)); tz=len(f)-len(f.rstrip("0"))
    leg=sum(50000//(5**k) for k in range(1,10) if 5**k<=50000)
    out["factorial_50000"]={"digits":len(f),"trailing_zeros":tz,"legendre":leg,
      "sha256":hashlib.sha256(f.encode()).hexdigest(),"s":round(time.time()-t0,3),
      "status":"PASS" if tz==leg else "FAIL"}
    del f
    t0=time.time(); x=1<<100_000_000
    out["two_pow_100m"]={"bit_length":x.bit_length(),
      "mod_1e12_match": (x%10**12)==pow(2,100_000_000,10**12),
      "mod_1e12": x%10**12, "s":round(time.time()-t0,3),
      "status":"PASS" if x.bit_length()==100_000_001 and (x%10**12)==pow(2,100_000_000,10**12) else "FAIL"}
    del x
    t0=time.time(); h=hashlib.sha256(); block=bytes(range(256))*4096  # 1 MiB
    for i in range(256): h.update(block); h.update(i.to_bytes(2,"little"))
    out["sha256_256mib"]={"digest":h.hexdigest(),"s":round(time.time()-t0,3),"status":"PASS"}
    out["status"]="PASS" if all(v["status"]=="PASS" for v in out.values()) else "FAIL"
    return out

# ---- Test D
def work(seed):
    os.nice(0)  # already nice 19 from parent; no-op safeguard
    h=hashlib.sha256(f"seed-{seed}".encode()).digest()
    block=(h*2048)[:65536]
    for i in range(8000):
        h=hashlib.sha256(block+h).digest()
    return h.hex()
def test_d():
    guard("D")
    t0=time.time(); seq=[work(i) for i in range(6)]; ts=time.time()-t0
    t0=time.time()
    with Pool(3) as p: par=p.map(work, range(6))
    tp=time.time()-t0
    return {"tasks":6,"workers":3,"rounds_each":8000,"block_bytes":65536,
      "sequential_s":round(ts,3),"parallel_s":round(tp,3),
      "speedup":round(ts/tp,3) if tp else None,"digests_match":seq==par,
      "digests":seq,"status":"PASS" if seq==par else "FAIL"}

if __name__=="__main__":
    R["ym_before"]=ym(); R["mem_available_before"]=mem_avail()
    R["test_a"]=test_a(); print("A",R["test_a"]["status"],flush=True)
    R["test_b"]=test_b(); print("B",R["test_b"]["status"],flush=True)
    # Test C in a fresh subprocess
    guard("C"); t0=time.time()
    cp=subprocess.run([sys.executable,"-I",str(OUT/"continuity_fresh.py")],
                      capture_output=True,text=True,timeout=300)
    R["test_c"]={"returncode":cp.returncode,"s":round(time.time()-t0,3),
                 "stdout_json": json.loads(cp.stdout) if cp.returncode==0 else cp.stdout[-3000:],
                 "stderr_tail": cp.stderr[-1000:]}
    print("C rc",cp.returncode,flush=True)
    R["test_d"]=test_d(); print("D",R["test_d"]["status"],flush=True)
    R["ym_after"]=ym(); R["mem_available_after"]=mem_avail()
    (OUT/"results.json").write_text(json.dumps(R,indent=1))
    print(json.dumps(R,indent=1))
