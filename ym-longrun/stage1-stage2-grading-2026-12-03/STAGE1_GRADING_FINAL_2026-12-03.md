# YM-LONGRUN-001 Stage 1 — FINAL grading (2026-12-03)

Campaign spec: `YM_LONGRUN_001_CAMPAIGN_SPEC_FROZEN_2026-12-02.md` + Amendment 1.
Data: `longrun_stage1/stage1_results.json` (6/6 jobs, 200 configs each).
Numbers: `longrun_stage1/stage1_grading_final_20261203.json` (script `grade_stage1_final.py`).
Literature anchors: Bali et al., hep-lat/9208028 (large-volume plaquettes; a√σ).

## Execution

- All six jobs checkpointed: L8/L12 × β ∈ {5.7, 6.0, 6.2}. Log ends `STAGE1 DONE`
  (2026-12-03 02:00 UTC). No process running at check time (expected: finished).
- History preserved in log: one `ModuleNotFoundError: numba` (wrong PYTHONPATH on a
  resume attempt), one VM-reboot stall, resumes skipped checkpointed jobs; no job
  re-run, no data lost. Wall times: L8 ≈ 128–147 s, L12 ≈ 657–747 s per job.
- Parameters (all jobs): SU(3) Wilson action, Gaussian Hermitian exponential
  Metropolis kernel v1 (frozen tests PASS: symmetry max|z| ≤ 3.06 vs 5σ bar;
  equilibrium max z = 0.17 vs 3σ bar; unitarity residuals ~9e-16), hot start,
  500 thermalization sweeps (ε adapted, then frozen; ε_frozen stored per job),
  2000 measurement sweeps, measure every 10 → 200 configs, acceptance ≈ 0.494–0.497.
- Verification: stored `W_mean` recomputed from stored `raw_W` — max deviation
  ≤ 4.4e-16 (machine precision) on all six jobs. Raw per-config series preserved.

## Mathematics

Errors are autocorrelation-aware throughout (Amendment 1): integrated
autocorrelation time τ_int by self-consistent window (c = 6) on each per-config
series; blocked standard errors; Creutz ratios by blocked jackknife. The stored
delete-one jackknife errors understate the truth and are reported only for
comparison in the JSON.

**Statistics warning (measured):** plaquette τ_int = 14.5–21.8 configs
(145–218 sweeps), so N_eff ≈ 4.6–6.9 independent samples per ensemble despite
200 configs. All error bars below already include this; they are honest but wide.

### Plaquettes ⟨1 − (1/3)Re Tr U_□⟩ (blocked SE)

| job | value | τ_int | N_eff | literature | diff |
|---|---|---|---|---|---|
| L8 β5.7 | 0.45459 ± 0.00217 | 21.8 | 4.6 | 0.45100(80) | +1.6σ |
| L12 β5.7 | 0.45375 ± 0.00139 | 14.5 | 6.9 | 0.45100(80) | +1.7σ |
| L8 β6.0 | 0.40931 ± 0.00093 | 14.8 | 6.7 | 0.406262(17) | +3.3σ |
| L12 β6.0 | 0.40952 ± 0.00129 | 18.9 | 5.3 | 0.406262(17) | +2.5σ |
| L8 β6.2 | 0.38943 ± 0.00116 | 16.4 | 6.1 | 0.386353(8) | +2.7σ |
| L12 β6.2 | 0.38938 ± 0.00098 | 18.3 | 5.5 | 0.386353(8) | +3.1σ |

A uniform ≈ +0.003 offset above the large-volume literature at every β and both
volumes. L8 vs L12 agree (below), so finite volume is not the obvious cause.
Cause NOT ESTABLISHED. Candidates: kernel v1's Gram–Schmidt step is not
dagger-equivariant (Stage 2 Amendment 1; v1's distributional tests passed, but a
per-mille-level bias is not excluded by them), or residual volume/statistics.
Stage 2 runs kernel v2 on the same (L,β) grid — its plaquette series is the
controlled test of this offset.

### Wilson loops, Creutz ratios, string-tension indicator

Full W(R,T) means with τ_int and blocked SEs, and all nine Creutz ratios
χ(R,T) = −ln[W(R,T)W(R−1,T−1)/(W(R,T−1)W(R−1,T))] with blocked-jackknife SEs,
are in the JSON. Headline values (L12; L8 consistent):

| β | χ(2,2) | χ(3,3) | χ(4,4) | Cornell σ (T=3) | literature σa² |
|---|---|---|---|---|---|
| 5.7 | 0.387 | 0.268 ± 0.026 | 0.248 ± 0.101 | 0.225 ± 0.078 | 0.168 |
| 6.0 | 0.283 | 0.169 ± 0.024 | 0.127 ± 0.019 | 0.109 ± 0.021 | 0.051 |
| 6.2 | 0.251 | 0.148 ± 0.024 | 0.112 ± 0.027 | 0.097 ± 0.029 | 0.026 |

- χ decreases with loop size and with β, as it must, but has NOT converged to σa²
  at these loop sizes: χ(3,3)/σa²(lit) = 1.6 / 3.3 / 5.6 at β = 5.7 / 6.0 / 6.2.
  Small-loop Coulomb/perimeter contamination dominates at finer β. The Cornell
  σ from V_eff(R) = ln[W(R,T)/W(R,T+1)] (R = 1…4) shows the same upward bias
  (×1.3 / ×2.1 / ×3.7 vs literature). **Stage 1's σ is therefore an indicator,
  not a precision string tension.** Consequence for Stage 2 (flagged, spec
  unchanged): the graded ratio m(0⁺⁺)/√σ uses Stage 1's σ at matched (L,β), so
  it will be biased low by ≈ 1/√(bias) ≈ 0.85 / 0.69 / 0.52 unless the glueball
  mass carries a compensating bias. Stage 2 grading must report the raw ratio
  and this known bias direction together.
- χ(4,4) at β = 5.7 is unreliable (L8: 0.285 ± 0.234; per-config W(4,4) dips
  slightly negative — pure noise at R = L/2 on 8⁴). Preserved as measured.

### Finite volume

L8 vs L12 at matched β: plaquette differences +0.32σ / −0.14σ / +0.03σ;
every W(R,T) within 0.6σ; every χ within 0.3σ; Cornell σ within 0.2σ.
**No finite-volume signal at this precision.**

Vs SIM-002 (6⁴, β ∈ {5.7, 6.0}, 20 configs, different kernel, naive jackknife
errors with no autocorrelation correction): Stage 1 W values sit systematically
higher — at β = 5.7 by up to +3.5σ (W(1,2) vs L12), at β = 6.0 within ≈1.5σ.
SIM-002's σ (0.340 / 0.227) exceeds Stage 1's (0.225 / 0.109, L12 T=3),
consistently with its lower loops. Because SIM-002's errors are uncorrected for
autocorrelation at n = 20, the quoted σ-tensions are upper bounds. Recorded as
a measured inter-run difference with named causes (volume, kernel, statistics),
not resolved further here.

### Spacing consistency

Monotone at both volumes: plaquette ↓, χ(3,3) ↓, Cornell σ ↓ as β increases
5.7 → 6.0 → 6.2. Directionally correct scaling behavior. **No continuum claim:**
three spacings with no controlled extrapolation ansatz and N_eff ≈ 5–7 do not
support one (Amendment 1).

## Theory

Stage 1 as graded establishes: the audited-kernel machinery reproduces SU(3)
Wilson-action plaquettes within ≈0.7% of large-volume literature across three
spacings and two volumes; Wilson loops show area-law falloff with Creutz ratios
decreasing toward (not reaching) the literature σa²; no finite-volume effect is
resolved between 8⁴ and 12⁴. It does not establish a precision string tension
(small-loop systematics dominate), a continuum limit, or anything about the
spectrum. Two open items carried forward: (1) the uniform +0.003 plaquette
offset (cause not established; kernel v2 in Stage 2 is the test), (2) low
N_eff — future ensembles need wider measurement spacing or more sweeps per
config for the same wall time.

Boundaries unchanged: finite lattice spacing and volume throughout.
**Yang–Mills mass gap: NOT ESTABLISHED.** Nothing here is, or is presented as,
a Clay proof.
