#!/usr/bin/env python3
"""YM-LONGRUN-001 Stage 2 — Glueball spectrum runner.
Executes YM_LONGRUN_001_STAGE2_GLUEBALL_SPEC_FROZEN_2026-12-02.md exactly,
with Amendment 1: kernel v2 (ym_kernel_v2.py, polar reunitarization).
Ensemble: SU(3) Wilson, L in {8,12}, beta in {5.7,6.0,6.2}, hot start,
500 therm sweeps (eps adapted then frozen), meas every 10 sweeps,
300 configs per (L,beta). 8 spatial-rectangle operators (time dir = 3).
Analysis per spec: C_ij(t), GEVP t0=1 (t0=2 stability), m_eff, jackknife,
plateau rule (>=3 consecutive t, 1-sigma mutual consistency, const fit
chi2/dof<2); mass quoted only from a plateau, else NO PLATEAU (preserved).
Checkpointed per (L,beta); raw per-config operator values preserved (.npy).
Mass gap NOT ESTABLISHED; no continuum claim."""
import json, math, os, sys, time
import numpy as np
from numba import njit

sys.path.insert(0, os.path.expanduser("~/workspace/ym-sim"))
import ym_longrun_stage1 as M
from ym_kernel_v2 import proposal_R_v2

OPS = [(1,1),(1,2),(2,2),(1,3),(2,3),(3,3),(1,4),(2,4)]
PLANES = [(0,1),(0,2),(1,2)]  # spatial planes; time direction = 3
CKPT = os.path.expanduser("~/workspace/ym-sim/longrun_stage2")
STAGE1_GRADING = os.path.expanduser("~/workspace/ym-sim/longrun_stage1/stage1_grading_final_20261203.json")

@njit
def sweep_v2(U, plus, minus, beta, eps, state):
    NS = U.shape[1]
    S = np.empty((3,3), dtype=np.complex128); t1 = np.empty((3,3), dtype=np.complex128)
    t2 = np.empty((3,3), dtype=np.complex128); t3 = np.empty((3,3), dtype=np.complex128)
    R = np.empty((3,3), dtype=np.complex128); Un = np.empty((3,3), dtype=np.complex128)
    a = np.empty(8)
    acc = 0; att = 0
    for mu in range(4):
        for s in range(NS):
            M.staple(U, plus, minus, mu, s, S, t1, t2, t3)
            proposal_R_v2(state, eps, R, a); M.mm(R, U[mu, s], Un)
            M.mm(Un, S, t1); M.mm(U[mu, s], S, t2)
            dS = -beta/3.0 * ((t1[0,0]+t1[1,1]+t1[2,2]).real - (t2[0,0]+t2[1,1]+t2[2,2]).real)
            att += 1
            if dS <= 0.0 or M.uniform(state) < math.exp(-dS):
                for i in range(3):
                    for j in range(3): U[mu, s, i, j] = Un[i, j]
                acc += 1
    return acc, att

@njit
def rect_loop(U, plus, minus, s, mu, nu, R_, T_):
    Mx = np.empty((3,3), dtype=np.complex128); t1 = np.empty((3,3), dtype=np.complex128)
    fac = np.empty((3,3), dtype=np.complex128)
    for i in range(3):
        for j in range(3): Mx[i,j] = 1.0+0j if i==j else 0j
    x = s
    for _ in range(R_):
        M.mm(Mx, U[mu, x], t1)
        for i in range(3):
            for j in range(3): Mx[i,j] = t1[i,j]
        x = plus[mu, x]
    for _ in range(T_):
        M.mm(Mx, U[nu, x], t1)
        for i in range(3):
            for j in range(3): Mx[i,j] = t1[i,j]
        x = plus[nu, x]
    for _ in range(R_):
        xm = minus[mu, x]; M.dagger(U[mu, xm], fac); M.mm(Mx, fac, t1)
        for i in range(3):
            for j in range(3): Mx[i,j] = t1[i,j]
        x = xm
    for _ in range(T_):
        xm = minus[nu, x]; M.dagger(U[nu, xm], fac); M.mm(Mx, fac, t1)
        for i in range(3):
            for j in range(3): Mx[i,j] = t1[i,j]
        x = xm
    return (Mx[0,0]+Mx[1,1]+Mx[2,2]).real/3.0

@njit
def measure_ops(U, plus, minus, L, ops_out):
    # ops_out[t, i]: timeslice t = x3 (s % L), operator i; avg over spatial sites + 3 planes
    NS = U.shape[1]
    for t in range(L):
        for i in range(8): ops_out[t, i] = 0.0
    cnt = 0
    for s in range(NS):
        t = s % L
        for p in range(3):
            mu = p  # planes (0,1),(0,2),(1,2) encoded below
            nu = 1 if p == 0 else 2
            if p == 1: mu = 0
            if p == 2: mu = 1
            for i in range(8):
                R_ = 1 if i in (0,1,3,6) else (2 if i in (2,4,7) else 3)
                T_ = 1 if i == 0 else (2 if i in (1,2) else (3 if i in (3,4,5) else 4))
                ops_out[t, i] += rect_loop(U, plus, minus, s, mu, nu, R_, T_)
        cnt += 1
    nsp = NS // L
    for t in range(L):
        for i in range(8): ops_out[t, i] /= (nsp * 3)

def corr_matrix(ops):
    """ops: (ncfg, L, 8). Returns C[t] (8x8) for t=0..L//2, vacuum-subtracted,
    averaged over time translations (periodic)."""
    ncfg, L, no = ops.shape
    mean = ops.mean(axis=(0, 1))
    C = np.zeros((L // 2 + 1, no, no))
    for t in range(L // 2 + 1):
        acc = np.zeros((no, no))
        for t0 in range(L):
            acc += np.einsum('ni,nj->ij', ops[:, t0, :], ops[:, (t0 + t) % L, :]) / ncfg
        C[t] = acc / L - np.outer(mean, mean)
    return C, mean

def gevp_ground(Ct, C0):
    """Largest generalized eigenvalue of Ct v = lam C0 v via whitening.
    Returns (lam_max, n_kept) or (None, n_kept) if not solvable."""
    C0s = 0.5 * (C0 + C0.T); Cts = 0.5 * (Ct + Ct.T)
    w, V = np.linalg.eigh(C0s)
    keep = w > 1e-12 * max(w.max(), 1e-300)
    nk = int(keep.sum())
    if nk == 0: return None, 0
    Vk = V[:, keep]; wk = w[keep]
    W = Vk / np.sqrt(wk)
    A = W.T @ Cts @ W
    ev = np.linalg.eigvalsh(0.5 * (A + A.T))
    return float(ev.max()), nk

def analyze(ops, plaq):
    ncfg, L, no = ops.shape
    C, mean = corr_matrix(ops)
    out = {"op_means": [float(x) for x in mean],
           "C": [[[float(C[t,i,j]) for j in range(no)] for i in range(no)] for t in range(C.shape[0])]}
    for t0 in (1, 2):
        lams, kept = [], []
        for t in range(C.shape[0]):
            lam, nk = gevp_ground(C[t], C[t0])
            lams.append(lam); kept.append(nk)
        meff = []
        for t in range(len(lams) - 1):
            if lams[t] is not None and lams[t+1] is not None and lams[t] > 0 and lams[t+1] > 0:
                meff.append(float(math.log(lams[t] / lams[t+1])))
            else:
                meff.append(None)
        # jackknife m_eff (delete-one config)
        jk = [[ ] for _ in meff]
        for k in range(ncfg):
            Ck, _ = corr_matrix(np.delete(ops, k, axis=0))
            lk = [gevp_ground(Ck[t], Ck[t0])[0] for t in range(Ck.shape[0])]
            for t in range(len(meff)):
                if lk[t] is not None and lk[t+1] is not None and lk[t] > 0 and lk[t+1] > 0:
                    jk[t].append(float(math.log(lk[t] / lk[t+1])))
        meff_err = []
        for t in range(len(meff)):
            if meff[t] is not None and len(jk[t]) > 1:
                arr = np.array(jk[t]); m = meff[t]
                meff_err.append(float(math.sqrt((len(arr)-1) * np.sum((arr - m) ** 2))))
            else:
                meff_err.append(None)
        out[f"gevp_t0_{t0}"] = {"lambda_ground": lams, "basis_kept": kept,
                                "m_eff": meff, "m_eff_jackknife_se": meff_err}
    # Plateau rule on t0=1: >=3 consecutive t, each within 1 sigma of window mean,
    # constant-fit chi2/dof < 2 (jackknife sigmas, correlations ignored - noted).
    g = out["gevp_t0_1"]; me, se = g["m_eff"], g["m_eff_jackknife_se"]
    best = None
    T = len(me)
    for a in range(T):
        for b in range(a + 2, T):
            idx = list(range(a, b + 1))
            if any(me[i] is None or se[i] is None or se[i] <= 0 for i in idx): continue
            wts = np.array([1.0 / se[i]**2 for i in idx]); vals = np.array([me[i] for i in idx])
            mu = float(np.sum(wts * vals) / np.sum(wts))
            if any(abs(me[i] - mu) > se[i] for i in idx): continue
            chi2 = float(np.sum(((vals - mu) / np.array([se[i] for i in idx])) ** 2))
            dof = len(idx) - 1
            if dof > 0 and chi2 / dof < 2.0:
                cand = {"t_start": a, "t_end": b, "n_points": len(idx), "mass": mu,
                        "mass_se": float(1.0 / math.sqrt(np.sum(wts))), "chi2_dof": chi2 / dof}
                if best is None or cand["n_points"] > best["n_points"]:
                    best = cand
    out["plateau_t0_1"] = best if best is not None else "NO PLATEAU"
    # plaquette autocorrelation (Stage 1 discipline)
    x = np.asarray(plaq, float); n = len(x); xm = x - x.mean(); var = np.dot(xm, xm) / n
    rho1 = float(np.dot(xm[:-1], xm[1:]) / (n - 1) / var) if var > 0 else 0.0
    tau = 0.5; rho = [1.0]
    for t in range(1, min(n // 2, 100) + 1):
        r = float(np.dot(xm[:n-t], xm[t:]) / (n - t) / var) if var > 0 else 0.0
        rho.append(r)
        if r < 0: break
        tau += r
    out["plaquette"] = {"mean": float(x.mean()), "lag1": rho1, "tau_int_truncated": float(tau)}
    return out

def run_one(L, beta, seed=20261203, therm=500, nmeas_sweeps=3000, meas_every=10, ckpt_dir=None):
    plus, minus = M.build_tables(L)
    NS = L**4
    rng = np.random.default_rng(seed + L*100 + int(beta*10))
    U = np.array([[M.haar_su3(rng) for _ in range(NS)] for _ in range(4)])
    state = np.array([np.uint64(seed*2654435761 + L*97 + int(beta*10) + 1)], dtype=np.uint64)
    eps = 0.6
    for blk in range(therm // 10):
        acc = att = 0
        for _ in range(10):
            a, t = sweep_v2(U, plus, minus, beta, eps, state); acc += a; att += t
        rate = acc / att
        if beta > 0 and rate > 0:
            eps *= min(2.0, max(0.4, math.sqrt(rate / 0.5)))
    ncfg = nmeas_sweeps // meas_every
    ops = np.zeros((ncfg, L, 8)); plaq = np.zeros(ncfg)
    ops_out = np.zeros((L, 8)); wout = np.zeros((4, 4))
    acc = att = 0; nm = 0
    for sw in range(nmeas_sweeps):
        a, t = sweep_v2(U, plus, minus, beta, eps, state); acc += a; att += t
        if (sw + 1) % meas_every == 0:
            measure_ops(U, plus, minus, L, ops_out)
            ops[nm] = ops_out
            M.wilson_loops(U, plus, minus, wout)
            plaq[nm] = 1.0 - wout[0, 0]
            nm += 1
    res = {"L": L, "beta": beta, "kernel": "v2 (polar reunitarization)",
           "seed": seed, "therm_sweeps": therm, "meas_sweeps": nmeas_sweeps,
           "meas_every": meas_every, "eps_frozen": float(eps),
           "acceptance": float(acc / att), "n_configs": int(nm),
           "operators": [f"{r}x{t}" for r, t in OPS],
           "plaquette_series": [float(x) for x in plaq]}
    res["analysis"] = analyze(ops[:nm], plaq[:nm])
    if ckpt_dir:
        np.save(os.path.join(ckpt_dir, f"config_L{L}_b{beta}.npy"), U)
        np.save(os.path.join(ckpt_dir, f"ops_L{L}_b{beta}.npy"), ops[:nm])
    return res

def atomic_dump(obj, path):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)

def checkpoint_valid(ckpt, L, beta, ncfg_expect):
    try:
        cfg = np.load(os.path.join(ckpt, f"config_L{L}_b{beta}.npy"))
        ops = np.load(os.path.join(ckpt, f"ops_L{L}_b{beta}.npy"))
        return cfg.shape == (4, L**4, 3, 3) and ops.shape == (ncfg_expect, L, 8)
    except Exception:
        return False

if __name__ == "__main__":
    import fcntl
    os.makedirs(CKPT, exist_ok=True)
    test = len(sys.argv) > 1 and sys.argv[1] == "test"
    lockf = open(os.path.join(CKPT, "runner.lock"), "a+")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("another Stage 2 runner holds the lock; exiting (single-worker enforcement)", flush=True)
        sys.exit(0)
    outfile = os.path.join(CKPT, "stage2_results.json")
    results = {}
    if os.path.exists(outfile) and not test:
        results = json.load(open(outfile))
    if test:
        jobs = [(4, 6.0)]
        kw = dict(therm=20, nmeas_sweeps=100, meas_every=10)
        ncfg_expect = 10
    else:
        jobs = [(8, 5.7), (8, 6.0), (8, 6.2), (12, 5.7), (12, 6.0), (12, 6.2)]
        kw = dict(therm=500, nmeas_sweeps=3000, meas_every=10)
        ncfg_expect = 300
    for (L, beta) in jobs:
        key = f"L{L}_b{beta}"
        if not test and key in results:
            if checkpoint_valid(CKPT, L, beta, ncfg_expect):
                print(f"skip {key} (checkpointed + validated)", flush=True); continue
            print(f"WARNING {key}: result present but checkpoint missing/invalid; re-running", flush=True)
            del results[key]
        t0 = time.time()
        r = run_one(L, beta, ckpt_dir=None if test else CKPT, **kw)
        r["wall_seconds"] = time.time() - t0
        plat = r["analysis"]["plateau_t0_1"]
        ptxt = (f"m*a={plat['mass']:.4f}±{plat['mass_se']:.4f} t=[{plat['t_start']},{plat['t_end']}]"
                if isinstance(plat, dict) else "NO PLATEAU")
        print(f"{key}: plaq={r['analysis']['plaquette']['mean']:.4f} acc={r['acceptance']:.3f} "
              f"wall={r['wall_seconds']:.0f}s plateau: {ptxt}", flush=True)
        if test:
            json.dump(r, open(os.path.join(CKPT, "stage2_test_output.json"), "w"), indent=1)
            print("STAGE2 TEST DONE", flush=True)
        else:
            results[key] = r
            atomic_dump(results, outfile)
    if not test:
        print("STAGE2 DONE", flush=True)
