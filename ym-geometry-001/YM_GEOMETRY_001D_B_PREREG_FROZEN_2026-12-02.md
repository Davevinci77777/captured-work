# YM-GEOMETRY-001D-B — Pre-registration (FROZEN 2026-12-02, SPEC ONLY — execution on David's word)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — paired-model design adopted at his relay (ChatGPT recommendation).** Model A = YM-GEOMETRY-001D exactly as frozen (area weighting, radially varying coupling). This document freezes **Model B** (inverse-area weighting, continuum-flat) as a separate model. Neither model is a correction of the other. No tuning after outcomes.

## Model B action (fixed)
S_B = β Σ_p w_p^B (1 − Re Tr U_p / 3), with w_p^B = (1/A_p) / mean_q(1/A_q).
- The normalization makes mean(w^B) = 1, matching Model A's mean(w^A) = 1 (w_p^A = A_p/Ā). β therefore carries the same global role in both models; the models differ only in the *profile* of weights (area-growing vs area-shrinking). This resolves the β-comparability condition: identical β values are comparable only under this shared mean-weight-1 convention, which is documented here and in Model A's run configuration.
- Small-plaquette basis: 1 − ReTr U_p/3 ∝ A_p²F², so w ∝ 1/A_p recovers the flat continuum Riemann sum Σ A_p F² → ∫F² (see YM_001D_SIM002_AUDIT_2026-12-02.md).

## Everything else identical to Model A (001D frozen spec, fixed)
- Graph: Graph-R (001C; 36 even spokes, measured unit-ladder radii; labeled regularized test geometry, spokes synthetic).
- β ∈ {0, 1, 2, 4, 6, 10}; Metropolis single-link; hot start; seed 20261202; 500 thermalization sweeps; measurement every 10 sweeps; 200 configurations per β.
- Observables: mean plaquette (weighted and unweighted, raw per-configuration), 7 ring Wilson loops (complex, raw), area-law check −ln⟨W⟩ vs area; jackknife SEs + autocorrelation.
- Haar sampling method, path definitions, coupling convention: as in 001D.

## Comparison protocol (fixed)
1. Each model's raw observables and uncertainties reported separately first.
2. Comparison uses both raw observables and mean-weight-normalized results (the normalization above); no post-hoc rescaling.
3. Question: does observed behavior arise from gauge dynamics, from the geometry-dependent coupling profile, or from their interaction?
4. Neither model earns a continuum or four-dimensional Yang–Mills claim from this 2D graph experiment alone. Mass gap NOT ESTABLISHED, untouched.

## Execution gate
SPEC ONLY. Execution requires David's explicit word. Model A's run configuration (no change to the frozen 001D preregistration) is recorded in YM_GEOMETRY_001D_A_RUN_CONFIG_2026-12-02.md.
