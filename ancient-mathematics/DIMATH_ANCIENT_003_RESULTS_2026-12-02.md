# DIMATH-ANCIENT-003 — Results (2026-12-02)

Prereg frozen before the run: `DIMATH_ANCIENT_003_PREREG_FROZEN_2026-12-02.md` (SHA-256 d7ab9006…). Script `dimath_ancient_003.py` (f4bda552…), output `dimath_ancient_003_output.json` (f6487f54…). Method caveat carried from 002: representation-native values, exact-rational arithmetic; six historical multiplication procedures NOT claimed.

## Rational relationships — exact transfer in all six

| Relationship | Result |
|---|---|
| Pythagorean 3²+4²=5² | Exact in all six |
| Triangle area ½·7·5 = 17.5 | Exact in all six (17;30 sexagesimal, 17+½ Egyptian, 17.10 vigesimal) |
| Volume scaling (2→8, ×3 side → ×27) | Exact in all six |
| Similarity 3-4-5 → 6-8-10 | Ratios exact in all six |

## Circle relationship (d = 9) — transfer bounded by each system's π

| System | π used | π error | C error | A error | Grade |
|---|---|---|---|---|---|
| Babylonian | 3.125 | 1.7e-2 | 1.5e-1 | 3.4e-1 | Historical (3;7,30) |
| Egyptian | 3.16049 | 1.9e-2 | 1.7e-1 | 3.8e-1 | Historical (Rhind rule) |
| Greek | 3.14286 | 1.3e-3 | 1.1e-2 | 2.6e-2 | Historical (Archimedes) |
| Indian | 3.0883 | 5.3e-2 | 4.8e-1 | 1.1 | Historical approx (Sulba) |
| Chinese | 3.14159 | 2.7e-6 | 2.4e-5 | 5.4e-5 | Historical (Liu Hui) |
| Maya | 3.1425 | 9.1e-4 | 8.2e-3 | 1.8e-2 | Constructed |

C and A errors are exactly π-error × 9 and × 20.25 — pure propagation of the stored constant's precision, no additional loss from the operations.

## Verdict (per frozen rule)

**The discriminating prediction holds:** rational relationships transfer *exactly* in all six architectures; irrational relationships (√2 in 002, π here) transfer *approximately*, with error set entirely by the precision of the constant each system stores. The family of relationships is invariant; only the constants' written precision varies. Liu Hui's π is the most precise historical constant in this set; the Sulba circle-squaring value the least — both recorded as found, no ranking implied beyond the numbers.

**Boundaries:** Maya π is constructed (no artifact); Indian π is the circle-squaring implication, not a stated constant; native multiplication procedures remain unimplemented (002 addendum stands).

## Audit addendum (2026-12-02, ChatGPT cross-audit, credited)

1. **Implementation boundary (carried from 002):** 003 establishes the mathematical predictions under exact-rational computation. The script checks the identities with common Python integer/Fraction operations — it does not independently execute them in six separate numeral-system implementations. The underlying mathematics is unaffected; the experimental claim is graded accordingly.
2. **Liu Hui attribution note:** the value 3.14159 is attributed to Liu Hui in some accounts; the Mathematical Association of America describes Liu Hui's result as 3.14024 and distinguishes Zu Chongzhi's later, more precise bounds (355/113). The attribution is documented here rather than treated as settled; the number used in 003 (3.14159) stands as recorded.
3. **Indian π:** correctly treated as an approximation inferred from Baudhayana's circle-squaring construction, not a historical decimal value of π.
