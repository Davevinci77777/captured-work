#!/usr/bin/env python3
"""
ym_proof_ledger.py — ATHENA-YM proof-obligation ledger (v0.2, built 2026-12-02; v0.2 = verify-before-append + dependency validation + weakest-link + flock + fsync + nonzero-exit verify, per ChatGPT audit of e0fbaae/08e7cb7).

Architecture per ChatGPT proposal relayed by David Frank Hall (2026-12-02),
built inside the existing harness (not a separate ATHENA). The ledger tracks
every Yang-Mills proof obligation with its evidence class and dependencies.
Append-only, SHA-256 hash-chained: each entry commits to the previous entry's
hash, so history cannot be silently rewritten.

Evidence classes (fixed):
  FORMAL     - machine-checked proof (Lean kernel or equivalent)
  ANALYTIC   - human-rigorous derivation on record, not machine-checked
  NUMERICAL  - computational evidence (simulation/measurement)
  OPEN       - no adequate evidence yet
A NUMERICAL entry can never be upgraded to FORMAL/ANALYTIC by relabeling;
upgrades require new entries citing new evidence. The Clay theorem requires
every obligation on its dependency path at FORMAL or ANALYTIC grade with a
complete human-checkable argument; the ledger reports the weakest link.
"""
import hashlib, json, os, sys, time

LEDGER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "proof_obligations.jsonl")
CLASSES = ("FORMAL", "ANALYTIC", "NUMERICAL", "OPEN")

def _hash(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()

def _entries():
    if not os.path.exists(LEDGER):
        return []
    return [json.loads(l) for l in open(LEDGER) if l.strip()]

def append(obligation_id, title, target, evidence_class, status, evidence_ref,
           depends_on=None, note=""):
    assert evidence_class in CLASSES, evidence_class
    import fcntl
    lockf = open(LEDGER + ".lock", "a+")
    fcntl.flock(lockf, fcntl.LOCK_EX)
    try:
        ok, msg = verify_chain()
        if not ok:
            raise RuntimeError(f"refusing to append: {msg}")
        prev = _entries()
        known = {e["obligation_id"] for e in prev} | {obligation_id}
        for dep in (depends_on or []):
            if dep not in known:
                raise ValueError(f"dependency {dep} not in ledger")
        prev_hash = prev[-1]["entry_hash"] if prev else "GENESIS"
        e = {"obligation_id": obligation_id, "title": title, "target": target,
             "evidence_class": evidence_class, "status": status,
             "evidence_ref": evidence_ref, "depends_on": depends_on or [],
             "note": note, "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "prev_hash": prev_hash}
        e["entry_hash"] = _hash({k: v for k, v in e.items()})
        with open(LEDGER, "a") as f:
            f.write(json.dumps(e) + "\n"); f.flush(); os.fsync(f.fileno())
        return e
    finally:
        fcntl.flock(lockf, fcntl.LOCK_UN); lockf.close()

def verify_chain():
    prev = "GENESIS"
    for i, e in enumerate(_entries()):
        h = _hash({k: v for k, v in e.items() if k != "entry_hash"})
        if h != e["entry_hash"] or e["prev_hash"] != prev:
            return False, f"chain broken at entry {i} ({e['obligation_id']})"
        prev = e["entry_hash"]
    return True, f"{len(_entries())} entries, chain intact"

def current_state():
    """Latest entry per obligation wins (append-only history preserved)."""
    state = {}
    for e in _entries():
        state[e["obligation_id"]] = e
    return state

RANK = {"OPEN": 0, "NUMERICAL": 1, "ANALYTIC": 2, "FORMAL": 3}

def weakest_link(root="CLAY-YM"):
    """Traverse dependencies from root; return (weakest class, path)."""
    st = current_state()
    best = (None, None)
    def walk(oid, path, seen):
        nonlocal best
        e = st.get(oid)
        if e is None:
            cand = (0, path + [f"{oid}(MISSING)"])
            if best[0] is None or cand[0] < best[0]: best = cand
            return
        r = RANK[e["evidence_class"]]
        if best[0] is None or r < best[0]:
            best = (r, path + [oid])
        for dep in e["depends_on"]:
            if dep not in seen:
                walk(dep, path + [oid], seen | {dep})
    walk(root, [], {root})
    inv = {v: k for k, v in RANK.items()}
    return inv[best[0]], best[1]

def report():
    st = current_state()
    by_class = {c: [] for c in CLASSES}
    for oid, e in sorted(st.items()):
        by_class[e["evidence_class"]].append(oid)
    lines = [f"Proof obligations tracked: {len(st)}"]
    for c in CLASSES:
        lines.append(f"  {c:10s} {len(by_class[c])}: {', '.join(by_class[c])}")
    clay = st.get("CLAY-YM")
    if clay:
        lines.append(f"CLAY-YM status: {clay['status']} (class {clay['evidence_class']}) — {clay['note']}")
        wc, path = weakest_link("CLAY-YM")
        lines.append(f"Weakest link on Clay path: {wc} via {' -> '.join(path)}")
    return "\n".join(lines)

SEED = [
    # (id, title, target, class, status, evidence_ref, depends_on, note)
    ("CLAY-YM", "Existence of 4D quantum Yang-Mills with positive mass gap (Clay)",
     "CLAY", "OPEN", "NOT ESTABLISHED", "Clay problem statement",
     ["A-EXIST", "B-UV", "C-CONT", "D-GAP", "E-AXIOMS"],
     "Requires all five targets at rigorous grade. No path currently complete."),
    ("A-EXIST", "Constructive existence of the 4D Yang-Mills measure/fields",
     "A", "OPEN", "OPEN", "constructive QFT literature (2D/3D solved; 4D open)",
     [], "Stochastic-quantization/regularity-structures progress exists in lower dimensions; 4D construction is the central obstruction."),
    ("B-UV", "Control of ultraviolet divergences / renormalization",
     "B", "OPEN", "OPEN", "perturbative renormalization (established order by order)",
     ["A-EXIST"], "Perturbative control exists; nonperturbative construction-grade control does not."),
    ("C-CONT", "Nonperturbative continuum limit a -> 0",
     "C", "NUMERICAL", "EVIDENCED NUMERICALLY", "lattice scaling literature; ATHENA Stage 1 (running)",
     ["B-UV"], "Lattice scaling observed across spacings; no rigorous limit construction."),
    ("D-GAP", "Strictly positive mass gap in the continuum theory",
     "D", "NUMERICAL", "EVIDENCED NUMERICALLY", "lattice glueball spectrum literature; ATHENA Stage 2 (frozen)",
     ["A-EXIST", "C-CONT"], "Finite-lattice glueball masses are numerical evidence, not the continuum theorem."),
    ("E-AXIOMS", "Compatibility with QFT axioms (OS/Wightman reconstruction)",
     "E", "OPEN", "OPEN", "Osterwalder-Schrader framework",
     ["A-EXIST", "C-CONT"], "Lattice reflection positivity is established; continuum reconstruction is not."),
    ("K-SYMM", "Stage 1 proposal kernel symmetry rho(R)=rho(R-dagger)",
     "INFRA", "ANALYTIC", "PROVED (analytic) + implementation tested",
     "YM_LONGRUN_001_KERNEL_TESTS_SPEC_FROZEN_2026-12-02.md (58072d3a); output z<=3.06/0.17",
     [], "H -> -H symmetry of Gaussian Hermitian exponential; series+reunitarization verified numerically."),
    ("G-INV", "Gauge invariance of plaquette traces (machinery identity)",
     "INFRA", "NUMERICAL", "VERIFIED to 5.3e-15",
     "YM-GEOMETRY-001C results (1042907); SIM-001 Part A algebra",
     [], "Identity holds by construction; numerical residuals at roundoff."),
    ("W-AREA", "Continuum-flat plaquette weighting w ~ 1/A (small-plaquette derivation)",
     "INFRA", "ANALYTIC", "DERIVED",
     "YM_001D_SIM002_AUDIT_2026-12-02.md",
     [], "Small plaquette contributes ~A^2 F^2; flat action needs inverse-area weights."),
    ("SIGMA-A", "String tension sigma(a) across spacings/volumes (ATHENA)",
     "C", "NUMERICAL", "RUNNING (Stage 1)",
     "YM-LONGRUN-001 Stage 1 checkpoints (fe3b740, b9ab679)",
     ["K-SYMM"], "8^4 done (plaq 0.4546/0.4093/0.3894); 12^4 running at seed time."),
    ("GLUE-M", "Glueball mass m(0++)/sqrt(sigma) vs literature (ATHENA)",
     "D", "NUMERICAL", "FROZEN, NOT YET RUN (Stage 2)",
     "YM_LONGRUN_001_STAGE2_GLUEBALL_SPEC_FROZEN_2026-12-02.md (f1cf4afe)",
     ["SIGMA-A"], "Plateau rule fixed; no mass quoted without plateau."),
    ("DIMATH-SCALE", "DIMATH a^2 scaling law (rho_v, sigma_Z) on lattice data",
     "C", "NUMERICAL", "ESTABLISHED on prior ensembles; Stage 3 to retest",
     "DIMATH_HISTORY_2026-11-30.md; athena_dimath.py self-test PASS (5845fec)",
     [], "Scaling law is not a gap result; D_v pinned ~4.11 (cutoff geometry)."),
]

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "init":
        if _entries():
            print("ledger already initialized; refusing to reseed (append-only)")
        else:
            for s in SEED:
                append(*s)
            print(f"seeded {len(SEED)} obligations")
    elif cmd == "verify":
        ok, msg = verify_chain(); print(("OK " if ok else "FAIL ") + msg)
        sys.exit(0 if ok else 1)
    elif cmd == "report":
        print(report())
    else:
        print("usage: init | verify | report")
