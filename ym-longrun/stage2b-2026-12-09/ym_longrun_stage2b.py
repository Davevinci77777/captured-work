#!/usr/bin/env python3
"""YM-LONGRUN-001 Stage 2b runner.
Executes YM_LONGRUN_001_STAGE2B_GLUEBALL_SPEC_FROZEN_2026-12-09.md.
SU(3) Wilson, kernel v2, hot start, 5000 therm sweeps (eps adapted first
500 only), measure every 100 sweeps, 500 configs/job, 12 operators
(4 shapes x APE levels 0/5/15, alpha=0.5), blocked jackknife with the
correct variance formula, plateau windows t>=1 only.
Per-config atomic checkpoints + heartbeat; resume continues the
interrupted job. Mass gap NOT ESTABLISHED; no continuum claim."""
import json, math, os, sys, time
import numpy as np

sys.path.insert(0, os.path.expanduser("~/workspace/ym-sim"))
import ym_longrun_stage1 as M
import ym_longrun_stage2 as S2
from numba import njit

SHAPES = [(1, 1), (1, 2), (2, 2), (2, 3)]
APE_LEVELS = [0, 5, 15]
APE_ALPHA = 0.5
CKPT = os.path.expanduser("~/workspace/ym-sim/longrun_stage2b")
JOBS = [((8, 8, 8, 8), 5.7), ((8, 8, 8, 8), 6.0), ((8, 8, 8, 12), 6.2),
        ((12, 12, 12, 12), 5.7), ((12, 12, 12, 12), 6.0), ((12, 12, 12, 16), 6.2)]


def build_tables_dims(dims):
    NS = int(np.prod(dims))
    plus = np.zeros((4, NS), dtype=np.int64)
    minus = np.zeros((4, NS), dtype=np.int64)
    def idx(x):
        return ((x[0] * dims[1] + x[1]) * dims[2] + x[2]) * dims[3] + x[3]
    for x0 in range(dims[0]):
        for x1 in range(dims[1]):
            for x2 in range(dims[2]):
                for x3 in range(dims[3]):
                    x = [x0, x1, x2, x3]; s = idx(x)
                    for mu in range(4):
                        xp = list(x); xp[mu] = (xp[mu] + 1) % dims[mu]; plus[mu, s] = idx(xp)
                        xm = list(x); xm[mu] = (xm[mu] - 1) % dims[mu]; minus[mu, s] = idx(xm)
    return plus, minus


def _dag(A):
    return np.conj(np.transpose(A, (0, 2, 1)))


def ape_step(U, plus, minus, alpha=APE_ALPHA):
    """One APE spatial smearing step, all spatial links simultaneously."""
    out = U.copy()
    for mu in range(3):
        S = np.zeros_like(U[mu])
        for nu in range(3):
            if nu == mu:
                continue
            smu, snu = plus[mu], plus[nu]
            smn = minus[nu]; smumn = plus[mu, smn]
            S += U[nu, smu] @ _dag(U[mu, snu]) @ _dag(U[nu])
            S += _dag(U[nu, smumn]) @ _dag(U[mu, smn]) @ U[nu, smn]
        # S as summed above transforms as the inverse link (action staple,
        # Tr(U*S) = plaquettes); APE needs staples transforming as the link.
        A = (1.0 - alpha) * U[mu] + (alpha / 4.0) * _dag(S)
        u, _, vt = np.linalg.svd(A)
        P = u @ vt
        det = np.linalg.det(P)
        P = P * np.exp(-1j * np.angle(det) / 3.0)[:, None, None]
        out[mu] = P
    return out


def ape_levels(U, plus, minus):
    levels = {0: U}
    cur = U
    for step in range(1, max(APE_LEVELS) + 1):
        cur = ape_step(cur, plus, minus)
        if step in APE_LEVELS:
            levels[step] = cur
    return [levels[k] for k in APE_LEVELS]


@njit
def measure_shapes(U, plus, minus, T, ops_out):
    NS = U.shape[1]
    for t in range(T):
        for i in range(4):
            ops_out[t, i] = 0.0
    for s in range(NS):
        t = s % T
        for p in range(3):
            mu = 0; nu = 1
            if p == 1:
                mu = 0; nu = 2
            if p == 2:
                mu = 1; nu = 2
            for i in range(4):
                R_ = 1 if i in (0, 1) else 2
                T_ = 1 if i == 0 else (2 if i in (1, 2) else 3)
                ops_out[t, i] += S2.rect_loop(U, plus, minus, s, mu, nu, R_, T_)
    nsp = NS // T
    for t in range(T):
        for i in range(4):
            ops_out[t, i] /= (nsp * 3)


def measure_ops12(U, plus, minus, T):
    out = np.zeros((T, 12))
    for li, Ul in enumerate(ape_levels(U, plus, minus)):
        block = np.zeros((T, 4))
        measure_shapes(Ul, plus, minus, T, block)
        out[:, li * 4:(li + 1) * 4] = block
    return out


def corr_matrix(ops):
    ncfg, T, no = ops.shape
    mean = ops.mean(axis=(0, 1))
    C = np.zeros((T // 2 + 1, no, no))
    for t in range(T // 2 + 1):
        acc = np.zeros((no, no))
        for t0 in range(T):
            acc += np.einsum('ni,nj->ij', ops[:, t0, :], ops[:, (t0 + t) % T, :]) / ncfg
        C[t] = acc / T - np.outer(mean, mean)
    return C, mean


def gevp_ground(Ct, C0):
    C0s = 0.5 * (C0 + C0.T); Cts = 0.5 * (Ct + Ct.T)
    w, V = np.linalg.eigh(C0s)
    keep = w > 1e-10 * max(w.max(), 1e-300)
    nk = int(keep.sum())
    cond = float(w.max() / w[keep].min()) if nk else None
    if nk == 0:
        return None, 0, cond
    W = V[:, keep] / np.sqrt(w[keep])
    A = W.T @ Cts @ W
    ev = np.linalg.eigvalsh(0.5 * (A + A.T))
    return float(ev.max()), nk, cond


def tau_int(x):
    x = np.asarray(x, float); n = len(x); xm = x - x.mean()
    var = np.dot(xm, xm) / n
    if var <= 0:
        return 0.5, 0.0
    rho1 = float(np.dot(xm[:-1], xm[1:]) / (n - 1) / var)
    tau = 0.5
    for t in range(1, min(n // 2, 100) + 1):
        r = float(np.dot(xm[:n - t], xm[t:]) / (n - t) / var)
        if r < 0:
            break
        tau += r
    return float(tau), rho1


def jackknife_se(theta_blocks):
    """Delete-block jackknife SE, correct variance formula.
    Unit-tested against the known-answer sample-mean SE in test mode."""
    arr = np.array([v for v in theta_blocks if v is not None], float)
    nb = len(arr)
    if nb < 2:
        return None
    return float(math.sqrt(((nb - 1) / nb) * np.sum((arr - arr.mean()) ** 2)))


def analyze(ops, plaq):
    ncfg, T, no = ops.shape
    tau, rho1 = tau_int(plaq)
    block = max(1, int(math.ceil(tau)))
    blocks = [list(range(i, min(i + block, ncfg))) for i in range(0, ncfg, block)]
    C, mean = corr_matrix(ops)
    out = {"op_means": [float(x) for x in mean],
           "C": [[[float(C[t, i, j]) for j in range(no)] for i in range(no)]
                 for t in range(C.shape[0])],
           "tau_int_configs": tau, "block_size": block, "n_blocks": len(blocks),
           "n_eff": float(ncfg / (2.0 * tau)) if tau > 0 else None}
    for t0 in (1, 2):
        lams, kept, conds = [], [], []
        for t in range(C.shape[0]):
            lam, nk, cond = gevp_ground(C[t], C[t0])
            lams.append(lam); kept.append(nk); conds.append(cond)
        meff = [float(math.log(lams[t] / lams[t + 1]))
                if (lams[t] is not None and lams[t + 1] is not None
                    and lams[t] > 0 and lams[t + 1] > 0) else None
                for t in range(len(lams) - 1)]
        jk = [[] for _ in meff]
        for blk in blocks:
            keep_idx = np.array([i for i in range(ncfg) if i not in set(blk)])
            Ck, _ = corr_matrix(ops[keep_idx])
            lk = [gevp_ground(Ck[t], Ck[t0])[0] for t in range(Ck.shape[0])]
            for t in range(len(meff)):
                jk[t].append(float(math.log(lk[t] / lk[t + 1]))
                             if (lk[t] is not None and lk[t + 1] is not None
                                 and lk[t] > 0 and lk[t + 1] > 0) else None)
        meff_err = [jackknife_se(jk[t]) if meff[t] is not None else None
                    for t in range(len(meff))]
        out[f"gevp_t0_{t0}"] = {"lambda_ground": lams, "basis_kept": kept,
                                "condition_number": conds, "m_eff": meff,
                                "m_eff_blocked_jackknife_se": meff_err}
    g = out["gevp_t0_1"]; me, se = g["m_eff"], g["m_eff_blocked_jackknife_se"]
    best = None
    for a in range(1, len(me)):          # Fix 4: windows start t>=1
        for b in range(a + 2, len(me)):
            idx = list(range(a, b + 1))
            if any(me[i] is None or se[i] is None or se[i] <= 0 for i in idx):
                continue
            wts = np.array([1.0 / se[i] ** 2 for i in idx])
            vals = np.array([me[i] for i in idx])
            mu = float(np.sum(wts * vals) / np.sum(wts))
            if mu <= 0:
                continue
            if any(abs(me[i] - mu) > se[i] for i in idx):
                continue
            chi2 = float(np.sum(((vals - mu) / np.array([se[i] for i in idx])) ** 2))
            if chi2 / (len(idx) - 1) < 2.0:
                cand = {"t_start": a, "t_end": b, "n_points": len(idx), "mass": mu,
                        "mass_se": float(1.0 / math.sqrt(np.sum(wts))),
                        "chi2_dof": chi2 / (len(idx) - 1)}
                if best is None or cand["n_points"] > best["n_points"]:
                    best = cand
    out["plateau_t0_1"] = best if best is not None else "NO PLATEAU"
    out["plaquette"] = {"mean": float(np.mean(plaq)), "lag1": rho1,
                        "tau_int_truncated": tau}
    return out


def atomic_json(obj, path):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)


def save_ckpt(path, **kw):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        np.savez(f, **kw); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)


def heartbeat(ckpt_dir, key, phase, nm, ncfg, therm_done, therm):
    atomic_json({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                 "job": key, "phase": phase, "configs_done": int(nm),
                 "configs_total": int(ncfg), "therm_done": int(therm_done),
                 "therm_total": int(therm), "pid": os.getpid()},
                os.path.join(ckpt_dir, "heartbeat.json"))


def run_one(dims, beta, seed=20261209, therm=5000, meas_every=100, ncfg=500,
            ckpt_dir=CKPT, stop_after_configs=None):
    Ls, T = dims[0], dims[3]
    key = f"L{Ls}x{T}_b{beta}"
    plus, minus = build_tables_dims(dims)
    NS = int(np.prod(dims))
    ckpt_path = os.path.join(ckpt_dir, f"ckpt_{key}.npz")
    if os.path.exists(ckpt_path):
        z = np.load(ckpt_path)
        U, ops, plaq = z["U"], z["ops"], z["plaq"]
        therm_plaq = list(z["therm_plaq"])
        nm, therm_done = int(z["nm"]), int(z["therm_done"])
        eps, state = float(z["eps"]), z["state"].copy()
        acc, att = int(z["acc"]), int(z["att"])
        assert U.shape == (4, NS, 3, 3) and ops.shape == (ncfg, T, 12), "ckpt shape mismatch"
        print(f"{key}: resume therm_done={therm_done}/{therm} configs={nm}/{ncfg}", flush=True)
    else:
        rng = np.random.default_rng(seed + Ls * 1000 + T * 10 + int(beta * 10))
        U = np.array([[M.haar_su3(rng) for _ in range(NS)] for _ in range(4)])
        state = np.array([np.uint64(seed * 2654435761 + Ls * 97 + T * 13
                                     + int(beta * 10) + 1)], dtype=np.uint64)
        eps, nm, therm_done, acc, att = 0.6, 0, 0, 0, 0
        ops = np.zeros((ncfg, T, 12)); plaq = np.zeros(ncfg); therm_plaq = []

    def checkpoint(phase):
        save_ckpt(ckpt_path, U=U, ops=ops, plaq=plaq,
                  therm_plaq=np.array(therm_plaq), nm=nm, therm_done=therm_done,
                  eps=eps, state=state, acc=acc, att=att)
        heartbeat(ckpt_dir, key, phase, nm, ncfg, therm_done, therm)

    wout = np.zeros((4, 4))
    while therm_done < therm:
        blk = min(100, therm - therm_done)
        a_blk = t_blk = 0
        for _ in range(blk):
            a, t = S2.sweep_v2(U, plus, minus, beta, eps, state)
            a_blk += a; t_blk += t
        therm_done += blk
        if therm_done <= 500:  # adapt eps only during first 500 sweeps
            rate = a_blk / t_blk
            if beta > 0 and rate > 0:
                eps *= min(2.0, max(0.4, math.sqrt(rate / 0.5)))
        M.wilson_loops(U, plus, minus, wout)
        therm_plaq.append(float(1.0 - wout[0, 0]))
        checkpoint("thermalization")
    while nm < ncfg:
        for _ in range(meas_every):
            a, t = S2.sweep_v2(U, plus, minus, beta, eps, state)
            acc += a; att += t
        ops[nm] = measure_ops12(U, plus, minus, T)
        M.wilson_loops(U, plus, minus, wout)
        plaq[nm] = 1.0 - wout[0, 0]
        nm += 1
        checkpoint("measurement")
        if nm % 25 == 0 or nm == ncfg:
            print(f"{key}: config {nm}/{ncfg} plaq={plaq[nm-1]:.4f}", flush=True)
        if stop_after_configs is not None and nm >= stop_after_configs:
            return None
    res = {"dims": list(dims), "L_spatial": Ls, "T": T, "beta": beta,
           "kernel": "v2 (polar reunitarization)", "seed": seed,
           "therm_sweeps": therm, "meas_every": meas_every,
           "eps_frozen": float(eps), "acceptance": float(acc / att) if att else None,
           "n_configs": int(nm),
           "operators": [f"{r}x{t}_ape{lv}" for lv in APE_LEVELS for (r, t) in SHAPES],
           "ape_alpha": APE_ALPHA, "ape_levels": APE_LEVELS,
           "therm_plaquette_series": therm_plaq,
           "plaquette_series": [float(x) for x in plaq]}
    res["analysis"] = analyze(ops, plaq)
    np.save(os.path.join(ckpt_dir, f"config_{key}.npy"), U)
    np.save(os.path.join(ckpt_dir, f"ops_{key}.npy"), ops)
    heartbeat(ckpt_dir, key, "job_complete", nm, ncfg, therm_done, therm)
    return res


def jackknife_unit_test():
    rng = np.random.default_rng(0)
    x = rng.normal(5, 2, 300); n = len(x)
    jk = [np.delete(x, i).mean() for i in range(n)]
    se = jackknife_se(jk)
    exact = x.std(ddof=1) / math.sqrt(n)
    assert abs(se - exact) < 1e-9, (se, exact)
    print(f"jackknife unit test PASS se={se:.6f} exact={exact:.6f}", flush=True)


if __name__ == "__main__":
    import fcntl
    test = len(sys.argv) > 1 and sys.argv[1] == "test"
    ckpt_dir = CKPT + "_test" if test else CKPT
    os.makedirs(ckpt_dir, exist_ok=True)
    lockf = open(os.path.join(ckpt_dir, "runner.lock"), "a+")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("another Stage 2b runner holds the lock; exiting", flush=True)
        sys.exit(0)
    if test:
        jackknife_unit_test()
        # APE gauge-covariance known-answer test: pure gauge -> all ops = 1
        dims_t = (4, 4, 4, 6); plus_t, minus_t = build_tables_dims(dims_t)
        NS_t = int(np.prod(dims_t)); rng_t = np.random.default_rng(1)
        g_t = np.array([M.haar_su3(rng_t) for _ in range(NS_t)])
        Ug = np.zeros((4, NS_t, 3, 3), complex)
        for mu in range(4):
            Ug[mu] = g_t @ np.conj(np.transpose(g_t[plus_t[mu]], (0, 2, 1)))
        ops_t = measure_ops12(Ug, plus_t, minus_t, 6)
        assert np.abs(ops_t - 1.0).max() < 1e-9, ops_t[0]
        print("APE pure-gauge test PASS (all 12 ops = 1)", flush=True)
        # resume probe: stop after 4 configs, then resume to completion
        r = run_one((4, 4, 4, 6), 6.0, therm=200, meas_every=10, ncfg=10,
                    ckpt_dir=ckpt_dir, stop_after_configs=4)
        assert r is None
        r = run_one((4, 4, 4, 6), 6.0, therm=200, meas_every=10, ncfg=10,
                    ckpt_dir=ckpt_dir)
        atomic_json(r, os.path.join(ckpt_dir, "stage2b_test_output.json"))
        print(f"test plaq={r['analysis']['plaquette']['mean']:.4f} "
              f"plateau={r['analysis']['plateau_t0_1']}", flush=True)
        print("STAGE2B TEST DONE", flush=True)
        sys.exit(0)
    outfile = os.path.join(ckpt_dir, "stage2b_results.json")
    results = json.load(open(outfile)) if os.path.exists(outfile) else {}
    for dims, beta in JOBS:
        key = f"L{dims[0]}x{dims[3]}_b{beta}"
        if key in results:
            print(f"skip {key} (complete in results)", flush=True)
            continue
        t0 = time.time()
        r = run_one(dims, beta, ckpt_dir=ckpt_dir)
        r["wall_seconds"] = time.time() - t0
        plat = r["analysis"]["plateau_t0_1"]
        ptxt = (f"m*a={plat['mass']:.4f}+/-{plat['mass_se']:.4f} t=[{plat['t_start']},{plat['t_end']}]"
                if isinstance(plat, dict) else "NO PLATEAU")
        print(f"{key}: plaq={r['analysis']['plaquette']['mean']:.4f} "
              f"N_eff={r['analysis']['n_eff']:.1f} wall={r['wall_seconds']:.0f}s {ptxt}",
              flush=True)
        results[key] = r
        atomic_json(results, outfile)
    heartbeat(ckpt_dir, "all", "campaign_complete", 500, 500, 5000, 5000)
    print("STAGE2B DONE", flush=True)
