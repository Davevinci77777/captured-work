#!/usr/bin/env python3
"""
athena_dimath.py — consolidated DIMATH pipeline (built 2026-12-02 at David
Frank Hall's direction: "configure Athena to be able to").

DIMATH architecture (locked 2026-11-18):
    DIMENSION -> WARP -> ORDER -> INVARIANT -> 4D PROJECTION -> SPECTRAL TEST
Workflow: Yang-Mills -> Monte Carlo -> DIMATH -> dimensional/RS audit
          -> spectral-bound test -> Mandelbrot order test (last).

Hard rule (standing): report NO STABLE SCALING STRUCTURE if none appears.
No forcing a pattern. Failures and refusals are results.

Consolidates, with provenance:
  - dimath_scanner.py     (Module 1: D(L,s) multiscale ratio scanner)
  - dimath_scanner2/2b.py (Module 2: N(m) counting towers)
  - dimath_av_scan.py     (corrected A_v window scanner; supersedes the
                           clamped Av_scan whose D_v ~ 2.133 is WITHDRAWN)
  - dimath_rujm_el_hiri_2026-12-02.py (six-stage exploratory pass shape)

Audit fixes applied (dimath-audit-2026-11-30, FINDINGS_SO_FAR.md):
  #1 McMahon fallback beta^-3 coefficient corrected to +3/(128 beta^3)
     (was -141/(512 beta^3)); scipy jn_zeros used when available.
  #5 av_scan None results guarded everywhere (no silent unpack).
  #7 scan() raises on non-positive Q instead of emitting -inf/NaN.
Originals preserved in dimath-audit-2026-11-30/originals/ — untouched.

A DIMATH "solve" = a question posed in DIMATH's terms, a frozen spec,
the pipeline run once, and a graded answer. It is not a Clay proof and
never claims to be one.
"""
import math
import numpy as np

# ----------------------------------------------------------------------
# Module 1 — D(L,s) scanner
# ----------------------------------------------------------------------
def scan(Q, Ls, ss):
    """D[i,j] = ln|Q(sL)/Q(L)| / ln s. Raises on non-positive Q (fix #7)."""
    Ls = np.asarray(Ls, dtype=float)
    vals = {}
    def q(x):
        if x not in vals:
            v = float(Q(x))
            if not np.isfinite(v) or v <= 0:
                raise ValueError(f"Q({x}) = {v}: scanner requires positive finite Q")
            vals[x] = v
        return vals[x]
    return np.array([[math.log(q(s * L) / q(L)) / math.log(s)
                      for s in ss] for L in Ls])

def verdict(D, Ls, std_bar=0.05, drift_bar=0.05):
    Dstar = float(D.mean()); std = float(D.std())
    half = len(Ls) // 2
    drift = abs(float(D[half:].mean()) - float(D[:half].mean()))
    return Dstar, std, drift, bool(std < std_bar and drift < drift_bar)

# Analytic controls (known answers — the scanner's calibration set)
def Q_power(L): return L ** 2.5
def Q_power_jitter(L):
    return (L ** 2.5) * (1.0 + 0.02 * np.sin(41.7 * L + 1.3) * np.sin(7.9 * L))
def Q_warp(L): return np.exp(-L)
def Q_logperiodic(L):
    return (L ** 2.5) * (1.0 + 0.15 * np.sin(2.0 * np.pi * np.log(L) / np.log(2.0)))

# ----------------------------------------------------------------------
# Module 2 — counting towers N(m)
# ----------------------------------------------------------------------
def _jn1_zeros(n):
    try:
        from scipy.special import jn_zeros
        return jn_zeros(1, n)
    except Exception:
        # McMahon expansion for J1 zeros, corrected coefficient (fix #1):
        # beta = (k + 1/4) pi ;  j ~ beta - 3/(8 beta) + 3/(128 beta^3)
        k = np.arange(1, n + 1, dtype=float)
        beta = (k + 0.25) * np.pi
        return beta - 3.0 / (8.0 * beta) + 3.0 / (128.0 * beta ** 3)

_RS_ZEROS = _jn1_zeros(6500)
_FLAT1 = np.arange(1, 20001, dtype=float)

def N_rs(L): return float(np.searchsorted(_RS_ZEROS, L, side="right"))
def N_flat1(L): return float(np.searchsorted(_FLAT1, L, side="right"))
def N_flat2(L):
    cnt = 0
    for a in range(0, int(L) + 1):
        cnt += int(np.floor(np.sqrt(max(L * L - a * a, 0.0)))) + 1
    return float(cnt - 1)

# ----------------------------------------------------------------------
# A_v window scanner (corrected; clamped original withdrawn)
# ----------------------------------------------------------------------
def av_curve(pos_all, L, origins_step=2, r_step=0.1):
    import itertools
    R_data = L / 2.0
    Rgrid = np.arange(0.5, R_data + 1e-9, r_step)
    origins = [np.array(o, dtype=float)
               for o in itertools.product(range(0, L, origins_step), repeat=4)]
    curves = []
    for o in origins:
        d = pos_all - o
        d -= L * np.round(d / L)
        r = np.sort(np.linalg.norm(d, axis=1))
        curves.append(np.searchsorted(r, Rgrid, side="right").astype(float))
    return Rgrid, np.mean(curves, axis=0)

def av_scan(pos_all, L, ss=(1.5, 2.0), r_min=1.0):
    """Returns verdict tuple + (Ls, D), or None (guarded, fix #5)."""
    if pos_all is None or len(pos_all) < 20:
        return None
    Rgrid, A = av_curve(pos_all, L)
    if np.interp(r_min, Rgrid, A) <= 0:
        return None
    s_max = max(ss)
    r_top = (L / 2.0) / s_max
    Ls = np.linspace(r_min, r_top, 9)
    assert Ls[-1] * s_max <= L / 2.0 + 1e-9
    D = scan(lambda R: float(np.interp(R, Rgrid, A)), Ls, list(ss))
    return verdict(D, Ls) + (Ls, D)

# ----------------------------------------------------------------------
# Six-stage pipeline + solve harness
# ----------------------------------------------------------------------
def stage_dimension(values, label="values"):
    """Scale ladder: successive ratios/differences; scanner on interpolant."""
    v = np.asarray(values, dtype=float)
    ratios = v[1:] / v[:-1]; diffs = np.diff(v)
    out = {"label": label, "values": v.tolist(),
           "ratios": [round(float(r), 4) for r in ratios],
           "diffs": [round(float(d), 4) for d in diffs]}
    if len(v) >= 4 and np.all(v > 0):
        idx = np.arange(1, len(v) + 1, dtype=float)
        Q = lambda x: float(np.interp(x, idx, v))
        try:
            D = scan(Q, idx[:-1], [1.5, 2.0])
            dstar, std, drift, stable = verdict(D, idx[:-1])
            out["scanner"] = {"D*": dstar, "std": std, "drift": drift, "stable": stable}
        except ValueError as e:
            out["scanner"] = {"error": str(e)}
    out["geometric"] = bool(len(ratios) > 1 and np.std(ratios) / np.mean(ratios) < 0.02)
    out["arithmetic"] = bool(len(diffs) > 1 and np.std(diffs) / (np.mean(diffs) + 1e-12) < 0.02)
    return out

def stage_order(items):
    """items: dict name -> value. Returns sorted order + spacings."""
    srt = sorted(items.items(), key=lambda kv: kv[1])
    spacings = [round(float(srt[i+1][1] - srt[i][1]), 4) for i in range(len(srt) - 1)]
    return {"ordered": [(k, float(v)) for k, v in srt], "spacings": spacings}

def stage_invariant(checks):
    """checks: list of (name, lhs, rhs, tol). Returns per-check pass/fail."""
    return [{"name": n, "lhs": float(a), "rhs": float(b), "tol": float(t),
             "pass": bool(abs(a - b) <= t)} for (n, a, b, t) in checks]

def stage_spectral(values, min_points=12):
    """Periodicity screen with underdetermination guard (hard rule)."""
    v = np.asarray(values, dtype=float)
    if len(v) < min_points:
        return {"verdict": "UNDERDETERMINED", "n": int(len(v)),
                "note": f"fewer than {min_points} points; no spectrum claimed"}
    x = v - v.mean()
    F = np.abs(np.fft.rfft(x)) ** 2
    F[0] = 0.0
    k = int(np.argmax(F))
    frac = float(F[k] / F.sum()) if F.sum() > 0 else 0.0
    return {"verdict": "PEAK" if frac > 0.5 else "NO DOMINANT PERIODICITY",
            "dominant_mode": k, "power_fraction": frac, "n": int(len(v))}

def solve(spec):
    """
    Run a frozen DIMATH spec once; return a graded answer dict.
    spec keys (all optional except 'question'):
      question: str
      dimension: {"values": [...], "label": str}
      warp: {"terms": [str, ...]}            (declared warp effects, recorded)
      order: {"items": {name: value}}
      invariant: {"checks": [(name, lhs, rhs, tol), ...]}
      projection: {"map": callable, "items": {name: value}}
      spectral: {"values": [...]}
    """
    ans = {"question": spec.get("question", ""), "stages": {}}
    if "dimension" in spec:
        d = spec["dimension"]
        ans["stages"]["DIMENSION"] = stage_dimension(d["values"], d.get("label", "values"))
    if "warp" in spec:
        ans["stages"]["WARP"] = {"declared_terms": list(spec["warp"].get("terms", []))}
    if "order" in spec:
        ans["stages"]["ORDER"] = stage_order(spec["order"]["items"])
    if "invariant" in spec:
        ans["stages"]["INVARIANT"] = stage_invariant(spec["invariant"]["checks"])
    if "projection" in spec:
        p = spec["projection"]
        ans["stages"]["4D_PROJECTION"] = {k: float(p["map"](v)) for k, v in p["items"].items()}
    if "spectral" in spec:
        ans["stages"]["SPECTRAL_TEST"] = stage_spectral(spec["spectral"]["values"])
    # Hard rule: no stable structure claimed unless a stage establishes it.
    dim = ans["stages"].get("DIMENSION", {})
    sc = dim.get("scanner", {})
    ans["stable_structure"] = bool(sc.get("stable")) or bool(dim.get("geometric")) or bool(dim.get("arithmetic"))
    ans["verdict"] = ("STABLE STRUCTURE ESTABLISHED (see stages)" if ans["stable_structure"]
                      else "NO STABLE SCALING STRUCTURE (hard rule applied)")
    return ans

# ----------------------------------------------------------------------
# Self-test: analytic controls + Rujm el-Hiri known answer
# ----------------------------------------------------------------------
def self_test():
    ok = True
    Ls = np.logspace(0.0, 2.0, 25); ss = [1.5, 2.0, 3.0, 4.0]
    for name, Q, expect in [("Q_power", Q_power, True), ("Q_power_jitter", Q_power_jitter, True),
                            ("Q_warp", Q_warp, False), ("Q_logperiodic", Q_logperiodic, False)]:
        dstar, std, drift, stable = verdict(scan(Q, Ls, ss), Ls)
        good = (stable == expect) and (not expect or abs(dstar - 2.5) < 0.05)
        ok &= good
        print(f"  control {name:16s} D*={dstar:.4f} std={std:.4f} drift={drift:.4f} "
              f"stable={stable} expected={expect} {'OK' if good else 'FAIL'}")
    Ls2 = np.logspace(np.log10(200.0), np.log10(5000.0), 25)
    for name, Q, trueD in [("RS tower", N_rs, 1.0), ("flat1 tower", N_flat1, 1.0), ("flat2 tower", N_flat2, 2.0)]:
        dstar, std, drift, stable = verdict(scan(Q, Ls2, ss), Ls2)
        good = stable and abs(dstar - trueD) < 0.05
        ok &= good
        print(f"  tower   {name:16s} D*={dstar:.4f} (true {trueD}) stable={stable} {'OK' if good else 'FAIL'}")
    # Known answer: Rujm el-Hiri survey radii / 4.70 m unit ladder (Aveni & Mizrachi Table 2)
    radii = [70.6, 51.5, 32.4, 23.6, 19.1, 14.8, 9.7]
    units = [r / 4.70 for r in radii]
    expect_units = [15, 11, 7, 5, 4, 3, 2]
    good = all(abs(u - e) < 0.2 for u, e in zip(units, expect_units))
    ok &= good
    print(f"  rujm unit ladder: {[round(u,2) for u in units]} vs {expect_units} {'OK' if good else 'FAIL'}")
    # Hard-rule check: rounded published diameters must NOT yield a stable structure claim
    a = solve({"question": "scaling law in published Rujm diameters?",
               "dimension": {"values": [20, 50, 90, 110, 150], "label": "diameters_m"}})
    good = not a["stable_structure"]
    ok &= good
    print(f"  hard rule (rounded diameters): verdict='{a['verdict']}' {'OK' if good else 'FAIL'}")
    print("SELF-TEST:", "PASS" if ok else "FAIL")
    return ok

if __name__ == "__main__":
    self_test()
