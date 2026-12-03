# YM-LONGRUN-001 Stage 2 — Glueball spectrum spec (FROZEN 2026-12-02)

**Campaign:** YM-LONGRUN-001 (spec sha256 62e13af2…, Amendment 1 adopted). Stage 2 frozen while Stage 1 runs, so it launches with no idle gap (David, 2026-12-02: verification supports the solve, never blocks it; timeline tight). Kernel: Gaussian Hermitian exponential proposal, tests PASS (spec sha256 58072d3a…).

## Ensemble (fixed)
SU(3) Wilson action, numba Metropolis (Stage 1 machinery). L ∈ {8, 12}, β ∈ {5.7, 6.0, 6.2}, hot start, 500 thermalization sweeps (ε adapted, then frozen), measurement every 10 sweeps, **300 configs per (L,β)**. Checkpointed per (L,β); raw per-config operator values preserved.

## Operator basis — 0⁺⁺ channel (fixed, 8 operators)
Spatial Wilson loops at each timeslice, summed over all spatial sites and averaged over the 3 spatial planes (A1⁺ projection by plane-averaging + real part), vacuum-subtracted in the correlator:
1. 1×1, 2. 1×2, 3. 2×2, 4. 1×3, 5. 2×3, 6. 3×3, 7. 1×4, 8. 2×4 (rectangles, lattice units).

## Analysis (fixed)
- Correlation matrix C_ij(t) = ⟨O_i(t)O_j(0)⟩ − ⟨O_i⟩⟨O_j⟩, t = 0…L/2.
- GEVP: C(t)v = λ(t,t0)C(t0)v, t0 = 1 (t0 = 2 recorded as stability check).
- Effective masses m_eff(t) = ln(λ(t)/λ(t+1)) for the ground state.
- **Plateau rule (fixed):** a plateau is ≥3 consecutive t where m_eff values are mutually consistent within 1σ (jackknife) AND a constant fit gives χ²/dof < 2. Mass quoted only from a plateau; otherwise the result is recorded as NO PLATEAU (a FAIL, preserved — same discipline as the r3 pilot).
- Errors: jackknife over configs; autocorrelation of the plaquette series reported alongside (Stage 1 discipline).
- Finite-volume: L=8 vs L=12 at matched β.

## Grading (fixed)
- Primary: m(0⁺⁺)·a per (L,β) from plateaus; ratio m(0⁺⁺)/√σ using Stage 1's σ at the same (L,β) — literature ≈ 3.5–3.7. PASS = ratio reproduced within combined errors at ≥2 of 3 β values on L=12. Anything else recorded as measured, with cause.
- The qudit d=8 construction is a **separate** experiment (YM-QUTRIT-001 lineage); this stage supplies a ≥8-operator correlator basis but does not by itself establish any qudit claim.
- Boundaries unchanged: finite lattice spacing and volume; no continuum or mass-gap claim. Mass gap NOT ESTABLISHED.

## Amendment 1 (2026-12-02, appended before any Stage 2 run — spec above unchanged)
Kernel: Stage 2 uses **kernel v2** (polar reunitarization + scalar det phase; `ym_kernel_v2.py`, tests PASS per YM_KERNEL_V2_TESTS_SPEC_FROZEN_2026-12-02.md) in place of "Stage 1 machinery" kernel v1. Reason: ChatGPT's audit showed v1's Gram–Schmidt step is not dagger-equivariant (pointwise symmetry fails); v2 is equivariant by construction (verified 5.7e-16). Stage 1 results remain on v1 with their frozen distributional tests; no Stage 1 outcome is changed. All other Stage 2 parameters unchanged.
