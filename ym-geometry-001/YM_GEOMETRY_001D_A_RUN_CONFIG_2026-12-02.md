# YM-GEOMETRY-001D-A — Run configuration (2026-12-02)

**Model A = YM-GEOMETRY-001D exactly as frozen. This note records the run configuration; it does not change the frozen 001D preregistration.**

- Action: S_A = β Σ_p (A_p/Ā) (1 − Re Tr U_p / 3) — area weighting; continuum interpretation: radially varying effective coupling (see YM_001D_SIM002_AUDIT_2026-12-02.md). Named as such in any results.
- β convention: mean(w^A) = 1 by construction (w_p^A = A_p/Ā). Model B's weights are normalized to the same mean-weight-1 convention (YM_GEOMETRY_001D_B_PREREG_FROZEN_2026-12-02.md), so β ∈ {0, 1, 2, 4, 6, 10} carries the same global role in both models; comparison protocol fixed in Model B's prereg.
- Graph, seed (20261202), thermalization (500 sweeps), measurement cadence (every 10), configurations (200/β), observables (raw per-config plaquettes weighted/unweighted, 7 ring Wilson loops complex raw, area-law check), jackknife + autocorrelation: all as frozen in 001D.
- Execution gate: SPEC ONLY until David's explicit word. Paired execution with Model B under the comparison protocol; no tuning of either model after outcomes.
