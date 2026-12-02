# YM-GEOMETRY-001D paired run — Results (2026-12-02)

**Execution authorized by David ("Word", 2026-12-02 12:40 PST).** Model A per frozen 001D prereg + run config; Model B per frozen 001D-B prereg. Script `ym_geometry_001d_run.py`, output `ym_geometry_001d_output.json` (raw per-config values preserved), log `ym_geometry_001d_run.log`. Environment: Python 3.12.3, NumPy 2.5.5, Numba 0.68.1 (venv `~/workspace/ym-geometry/venv`). Seed 20261202 both models; hot start; 500 thermalization sweeps (ε adapted to ~0.5 acceptance, then frozen); 200 configs/β measured every 10 sweeps. Wall time 43.1 s. Sanity checks before the run: identity plaquette traces exact (deviation 0.0); β=0 acceptance 1.0, plaquette ≈ 1 (Haar); unitarity residual 4.4e-15 after updates.

## Execution

Both models ran clean, all six β values {0, 1, 2, 4, 6, 10}, 200/200 configurations each. Acceptance (measurement phase): 1.00 (β=0) down to 0.31–0.34 (β=10). Lag-1 autocorrelation of the weighted plaquette: ~0 at β≤2, rising to 0.71 (A) / 0.84 (B) at β=10 — effective sample size at β=10 is ~20–35 configs, so jackknife SEs there understate uncertainty (recorded per the frozen protocol).

## Mathematics (raw observables)

Weighted mean plaquette ⟨1 − ReTr/3⟩_w (jackknife SE):

| β | Model A (area) | Model B (inverse-area) |
|---|---|---|
| 0 | 1.0021 ± 0.0226 | 1.0006 ± 0.0179 |
| 1 | 0.8426 ± 0.0286 | 0.8950 ± 0.0227 |
| 2 | 0.6746 ± 0.0237 | 0.7760 ± 0.0214 |
| 4 | 0.4662 ± 0.0157 | 0.5643 ± 0.0180 |
| 6 | 0.3637 ± 0.0128 | 0.4313 ± 0.0156 |
| 10 | 0.2640 ± 0.0081 | 0.2971 ± 0.0110 |

Unweighted mean plaquette (same observable in both models): A: 1.0009, 0.9340, 0.8624, 0.7623, 0.6991, 0.6148. B: 1.0009, 0.9370, 0.8649, 0.7310, 0.6383, 0.5271. **The models agree at β ≤ 2 and diverge at β ≥ 4** (B more ordered on the unweighted average).

Ring Wilson loops: |W| ≈ 0.28–0.31 for every ring at every β in both models — the Haar value for a 36-link loop. ⟨W⟩ itself is at noise level (|⟨W⟩| ~ e^{−3}–e^{−6}); the −ln|⟨W⟩| vs enclosed-area slope is ≈ 0 (noise-dominated) in both models. **No area law is measurable with these loops at these parameters** — 36-link loops lose coherence at these couplings/statistics.

## Theory (graded separately)

- The plaquette observable discriminates the coupling profile: at strong coupling (β ≤ 2) gauge dynamics dominates and the two models are indistinguishable; at weaker coupling (β ≥ 4) the weighting profile measurably changes where disorder lives (A orders outer plaquettes, B orders inner ones — visible in the weighted-vs-unweighted split). This answers the paired question at the plaquette level: behavior = dynamics × coupling-profile interaction, profile visible only when dynamics is weak enough to let it show.
- The ring-loop/area-law observable returns a null at these parameters in both models — preserved as a null, not tuned away. Fixes if pursued: shorter loops (sector loops instead of full 36-link rings), higher β, more statistics.
- Boundaries (unchanged): 2D graph experiment; Graph-R is a constructed test geometry (spokes synthetic); no continuum, confinement, or mass-gap claim follows. Mass gap NOT ESTABLISHED.
