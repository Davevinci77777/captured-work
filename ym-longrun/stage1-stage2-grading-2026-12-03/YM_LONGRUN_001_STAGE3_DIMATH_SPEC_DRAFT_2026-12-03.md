# YM-LONGRUN-001 Stage 3 — DIMATH pipeline spec (DRAFT 2026-12-03, NOT FROZEN)

Status: prepared at Stage 2 grading per campaign Amendment 1. **Do not launch** until frozen.
Stage 2 outcome carried in: FAIL (no plateau, no mass) — Stage 3 does not depend on Stage 2 masses;
it runs on the preserved configurations and Wilson-loop data from Stages 1–2.

## Inputs (preserved on disk)
- Stage 1: `longrun_stage1/stage1_results.json` — W(R,T), R,T∈{1..4}, 200 configs × 6 (L,β); grading `stage1_grading_final_20261203.json`.
- Stage 2: `longrun_stage2/config_*.npy` (full SU(3) configs, 300 × 6), `ops_*.npy`, correlation matrices in `stage2_results.json`.
- DIMATH machinery: `~/workspace/harness/dimath_scanner*.py`, `dimath_dprofile.py`, `dimath_sheet_scan.py`, `athena_dimath_bridge.py`; prior lattice spec `dimath_lattice_spec_2026-11-18.md` (SU(2) validation scale — this stage is SU(3) production inputs, machinery reused, claims re-graded).

## Prediction stated before the run (Amendment 1 requirement)
DIMATH hard rule applies: report no stable structure if none appears.
- P1 (dimensional scan): the D_v profile / largest-cluster mass-vs-radius scaling measured at validation scale either persists at L=12 with the same exponent within errors, or it does not. Both outcomes are reportable; no exponent is quoted without a scaling window of ≥3 radii and a stated fit ansatz.
- P2 (rho_v / sigma_Z scaling): rho_v and sigma_Z measured per (L,β) follow the a² scaling law across the three independent spacings β∈{5.7,6.0,6.2} within combined errors, or the deviation is reported as measured.
- P3 (spectral test): the spectral observable defined in the DIMATH library shows D_v pinning at the same value across L=8 and L=12 at matched β, or pinning is recorded as absent.
Null controls: shuffled-link (randomized) configurations through the identical pipeline; any structure appearing in the null at comparable strength voids the corresponding claim.

## Analysis (to freeze)
- Independent spacings: all three β at both volumes; no pooling across β before the scaling test.
- Residual analysis: per-observable residuals vs the a² ansatz reported with autocorrelation-aware errors (τ_int from Stage 1/2 plaquette series; N_eff≈4–8 warning carries over — errors will be wide and must be shown wide).
- Competing scaling behavior: a² law vs constant vs a⁴ compared by χ²/dof on equal footing; winner quoted only if χ²/dof<2 and the runner-up is excluded at ≥2σ.
- Census-challenge step (AGENTS.md, 2026-11-24) before freezing: challenge the method census — spectral/TDA and algebraic-geometry families explicitly considered or explicitly excluded with reasons.

## Grading (to freeze)
- PASS per prediction only as stated above; anything else recorded as measured, with cause.
- Boundaries unchanged: finite spacing/volume; no continuum claim without controlled extrapolation; mass gap NOT ESTABLISHED; no Clay claim.

## Readiness
Inputs complete and preserved; machinery exists and has run at validation scale; predictions drafted above.
Blocking items before freeze: (1) census-challenge pass, (2) exact spectral observable + fit ansätze pinned to library versions (hashes), (3) null-control construction specified. Estimated freeze effort: one working session. Nothing launched.
