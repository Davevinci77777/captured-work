# YM-GEOMETRY-001E — Results (2026-12-02)

Prereg frozen before the run: `YM_GEOMETRY_001E_PREREG_FROZEN_2026-12-02.md` (SHA-256 999190b0…). Script `ym_geometry_001e_run.py`, output `ym_geometry_001e_output.json` (raw per-config sector values preserved), log `ym_geometry_001e_run.log`. Protocol identical to 001D (seed 20261202, hot start, 500 thermalization sweeps, 200 configs/β, β ∈ {2,4,6,10}); proposal kernel as audited (28d629b). 47 sector classes (link counts 4–10... up to 16 by construction; observed classes 4/6/8/10 links after (i,j,k) enumeration), areas 9.6–1017.8 m². Wall 32.5 s.

## Execution
Both models clean, 200/200 configs per β. Plaquette means reproduce 001D's values at matched β (continuity check passes: e.g. A β=10 weighted 0.2621 vs 001D 0.2640; B β=10 0.3031 vs 0.2971 — independent chains, same seed family, consistent within autocorrelation-inflated errors).

## Mathematics
**Model B (inverse-area):** sector ⟨W⟩ falls monotonically with area — smallest sectors (9.6 m²) W = 0.50 (β=4) / 0.77 (β=10); largest (≥416 m²) W ≈ 0.000. W by link count: 0.41 / 0.24 / 0.13 / 0.07 (4/6/8/10 links, β=10). Conventional area-falloff pattern. Linear −ln⟨W⟩-vs-area fits on W>0.05 classes: slopes +0.017 to +0.13 /m² (small-loop regime is closer to A² than A, so the linear slope is a summary statistic, not a string tension).

**Model A (area):** the pattern *inverts* — inner (small-area) sectors W ≈ 0.00–0.19, outer (large-area) sectors W up to 0.67 at β=10. Loop coherence in Model A is controlled by radial position, not enclosed area: area weighting orders the outer plaquettes and leaves the inner ones disordered.

**Model separation (matched classes, β=10):** differences at 14–19σ. Extremes: innermost class (0,1,1): W_A = 0.094 vs W_B = 0.770; outermost class (5,6,1): W_A = 0.877 vs W_B = 0.054. The two models swap which end of the graph is ordered.

## Theory (per frozen decision rule)
Criterion (b) met overwhelmingly: models separate on sector loops at ≥3σ (observed 14–19σ) at β ≥ 4. Criterion (a) met in Model B (monotone area falloff). **Verdict: geometry-dependent behavior REVEALED by the sector observable** — and its content is precise: at these parameters, sector-loop coherence is governed by the coupling profile (which plaquettes the weighting orders), with Model B showing the conventional area falloff and Model A showing radial-position control. The full-ring null of 001D is explained: 36-link rings average over ordered and disordered regions and lose coherence in both models. Boundaries unchanged: 2D test geometry; no continuum, confinement, or mass-gap claim; mass gap NOT ESTABLISHED.
