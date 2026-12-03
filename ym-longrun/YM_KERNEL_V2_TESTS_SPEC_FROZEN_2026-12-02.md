# Kernel v2 tests — FROZEN 2026-12-02

**Why:** ChatGPT's independent audit (2026-12-02) showed the Stage 1 kernel's
Gram–Schmidt reunitarization is not dagger-equivariant: pointwise symmetry
R(−a) = R(a)† fails (median ‖diff‖_F = 0.22), so the implementation does not
inherit the exact exponential's analytic symmetry. Kernel v2 replaces
Gram–Schmidt with the **polar factor** U = R(R†R)^(−1/2) (dagger-equivariant:
polar(R†) = polar(R)†) and the first-column det fix with a **scalar phase**
conj(det)^(1/3) (conjugation-symmetric). Truncation (3rd-order series) is
already equivariant. Composition ⇒ pointwise equivariance ⇒ distributional
symmetry ρ(R) = ρ(R†) analytically, modulo floating-point error.

**Scope:** kernel v2 is a NEW sampling implementation. Stage 1 results stand
on kernel v1 + its frozen tests (distributional PASS). Kernel v2, if it
passes, is adopted for Stage 2 onward via spec amendment (Stage 2 not yet run).

## Tests (fixed)
- **T1 pointwise equivariance:** 100,000 Gaussian coefficient vectors at
  ε ∈ {0.6, 2.4}: max ‖R_v2(a)† − R_v2(−a)‖_F. Bar: < 1e-10.
- **T2 distributional symmetry:** 500,000 proposals at ε = 0.6, 24 test
  functions (same set as kernel v1 Test 1), E[f(R)] vs E[f(R†)], bar 5σ.
- **T3 residuals:** max ‖R†R − I‖ and |det R − 1| over the T1 samples. Bar < 1e-10.
- **T4 single-link equilibrium probe:** same shape as v1 Test 2 (S = 6I,
  β ∈ {2,6,10}, batch-means, 3σ bar), 200,000 steps.

Verdict: PASS iff all four pass. Failures preserved; no threshold changes.
