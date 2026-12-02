# DIMATH-ANCIENT-001 — Results (2026-12-02)

Prereg frozen before the run: `DIMATH_ANCIENT_001_PREREG_FROZEN_2026-12-02.md` (SHA-256 0e56f3d1…). Script `dimath_ancient_001.py` (e2176fad…), output `dimath_ancient_001_output.json` (02b1732d…).

## Cross-representation invariance: d² = a² + b², a = b = 1

| System | Representation error | Recoverability \|d²−2\| | Relationship survives | Grade |
|---|---|---|---|---|
| Babylonian sexagesimal | 6.0e-7 | 1.7e-6 | YES | Historical artifact |
| Egyptian unit fractions | 1.6e-11 | 4.6e-11 | YES | Constructed (modern greedy) |
| Greek side-and-diagonal | 7.2e-5 | 2.0e-4 | YES | Historical method |
| Indian Sulba | 2.1e-6 | 6.0e-6 | YES | Historical artifact |
| Chinese decimal | 2.1e-4 | 6.0e-4 | YES | Illustrative |
| Maya vigesimal | 1.7e-3 | 4.8e-3 | YES | Constructed |
| Control: float64 | 0 | 4.4e-16 | YES | Control |
| Control: exact symbolic | 0 | 0 | YES | Control |

## Verdict (per the frozen decision rule)

**The relationship survives in all six architectures.** In every system, squaring the represented diagonal recovers 2 to within representation rounding — the geometric relation is invariant under conversion between representations, even though the representations differ in precision by orders of magnitude. Precision is a property of the representation; the relationship is the invariant. (This adopts ChatGPT's correction: the invariant under test is relationship survival, not decimal accuracy.)

**WARP, formalized (first measurable pass):** representational ambiguity — Babylonian 1;24,51,10 admits multiple magnitudes (no radix point); exactness — d²=2 is exactly representable in all six systems, d itself in none (irrational); conversion loss — round-trip errors ≤ 4.3e-11 at 10-decimal conversion, i.e., conversion loss is negligible next to representation error in every system. Operation counts and range metrics remain for a follow-up spec.

**Boundaries:** no civilization ranking; the Egyptian precision figure is a modern algorithm's, not an ancient result; historical-artifact status: Babylonian and Indian only, Greek = historical method. No shared-knowledge claim.
