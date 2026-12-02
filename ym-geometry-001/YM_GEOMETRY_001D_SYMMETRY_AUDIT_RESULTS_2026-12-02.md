# YM-GEOMETRY-001D proposal-symmetry audit — Results (2026-12-02)

Spec frozen before the run: `YM_GEOMETRY_001D_SYMMETRY_AUDIT_SPEC_FROZEN_2026-12-02.md` (SHA-256 1af4d99c…). Script `ym_geometry_001d_symmetry_audit.py`; outputs `ym_geometry_001d_symmetry_audit_output.json` + `ym_geometry_001d_symmetry_audit_test2_batchmeans.json`. 001D run (c402db5) unchanged.

## Test 1 — direct symmetry of ρ (2,000,000 proposals per ε)

Max |z| over 24 test functions (E[f(R)] vs E[f(R†)]): ε=0.15 → 2.46; ε=0.6 → 2.61; ε=2.4 → 2.91. Across 72 comparisons this is consistent with statistical noise (expected max ≈ 2.9); no function exceeds the 5σ asymmetry bar. **Pass.**

## Test 2 — end-to-end detailed-balance probe (single link, exact by Haar reweighting)

| β | Exact ⟨ReTr/3⟩ | Kernel ⟨ReTr/3⟩ (batch-means SE) | z |
|---|---|---|---|
| 2 | 0.12837 ± 0.00026 | 0.13004 ± 0.00139 | 1.18 |
| 6 | 0.42173 ± 0.00063 | 0.41869 ± 0.00497 | 0.61 |
| 10 | 0.61737 ± 0.00108 | 0.61968 ± 0.00837 | 0.27 |

All within the frozen 3σ bar. **Pass.** (First pass used a naive SE — z=3.55 at β=6 — preserved in the first output JSON; superseded by the batch-means SE the frozen spec required. The kernel chain's autocorrelation is substantial, which is exactly why the spec mandated batch means.)

## Verdict (per frozen decision rule)

**Proposal symmetry ESTABLISHED — empirically, at the tested ε values and test sensitivity.** Both tests pass. The 001D equilibrium interpretation is unblocked: the plain Metropolis accept rule with this proposal satisfies detailed balance to within measurement precision. This is an empirical establishment, not a mathematical proof of ρ(R) = ρ(R†); the analytic question (fixed-order vs reversed-order subgroup-product laws) remains open as mathematics, but no asymmetry is detectable at 2×10⁶-sample sensitivity, and the end-to-end probe reproduces exact equilibrium averages.

Classifications updated: proposal symmetry — ESTABLISHED (empirical); 001D plaquette separation — equilibrium interpretation now admissible; ring-loop null — stands for the chosen observable. No rerun needed on sampling grounds; no Hastings correction required.
