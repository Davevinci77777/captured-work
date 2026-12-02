# DIMATH-ANCIENT-002 — Results (2026-12-02)

Prereg frozen before the run: `DIMATH_ANCIENT_002_PREREG_FROZEN_2026-12-02.md` (SHA-256 a5138ddb…). Script `dimath_ancient_002.py` (71dc75c7…), output `dimath_ancient_002_output.json` (a3436136…). All arithmetic exact rational (Python `Fraction`) on native scaled-integer/digit representations — no float in any chain. DIMATH-ANCIENT-001 preserved unchanged as the first numerical consistency experiment.

## Native recoverability (squaring done in-system)

| System | Native d | Representation error | Native \|d²−2\| (exact) | Error-propagation ratio | Preserved? |
|---|---|---|---|---|---|
| Babylonian | 305470/60³ | 6.0e-7 | 1.7e-6 | 1.0000 | YES |
| Egyptian | unit fractions [1,3,13,253,218201] | 1.6e-11 | 4.6e-11 | 1.0000 | YES |
| Greek | 99/70 | 7.2e-5 | 2.0e-4 | 1.0000 | YES |
| Indian | 1+1/3+1/12−1/408 | 2.1e-6 | 6.0e-6 | 1.0000 | YES |
| Chinese | 1414/1000 | 2.1e-4 | 6.0e-4 | 0.9999 | YES |
| Maya | digits [1,8,5] base 20 | 1.7e-3 | 4.8e-3 | 0.9994 | YES |

**Verdict (per frozen rule): the relationship is preserved natively in all six architectures.** In every system the recoverability error is exactly the error propagation of the representation error (ratio 1.0) — no additional loss from the squaring operation itself, in any architecture. The architectures differ only in how finely they can *write* d, not in whether d²=2 survives their arithmetic.

## Encode → decode round trips (representation information loss)

- Babylonian (3 sexagesimal places): encoding true √2 reproduces the tablet's digits **[1, 24, 51, 10] exactly** — YBC 7289's value is the correctly-rounded encoding at its digit budget.
- Maya (2 vigesimal places): optimal encoding is [1,8,6] = 1.415 (error 7.9e-4) — better than the [1,8,5] used in 001, which was not the optimal rounding (noted honestly; 001's figure stands as recorded).
- Chinese (3 decimal places): 1.414 (2.1e-4). Greek (denominator ≤ 100): 140/99 (7.2e-5). Egyptian (5 greedy terms): 1.6e-11 — modern algorithm, not historical precision.

## Cross-system conversion

Babylonian → Maya (2 places) → Babylonian (3 places): round-trip error **7.9e-4** vs the original Babylonian value. Information loss in conversion is dominated by the coarsest representation in the chain — the Babylonian value's 6-digit precision cannot survive a 2-place vigesimal bottleneck, and no arithmetic in either system adds further loss.

## Exactness

2 is exactly representable in all six systems; d is exactly representable in none (irrational) — the relationship d²=2 is exact everywhere, its solution is approximate everywhere. That asymmetry is itself representation-independent.

**Boundaries:** Egyptian procedure value-exact but algorithm reconstructed (doubling); Maya/Chinese values constructed/illustrative; historical artifacts: Babylonian, Indian. No shared-knowledge claim.

## Audit reconciliation addendum (2026-12-02, ChatGPT cross-audit, credited)

1. **Native representation ≠ native arithmetic.** 002 demonstrates exact-rational recoverability of values originating from six representations; it does not implement six historically distinct multiplication procedures (e.g., no separate sexagesimal digit-by-digit multiplier). Status corrected: exact rational recoverability demonstrated; six independent native arithmetic implementations NOT established.
2. **Error-propagation ratio ≈ 1 is largely a mathematical identity** (|d²−2| = |d−√2|(d+√2)); the ratios are numerically consistent but do not independently prove zero additional arithmetic error.
3. **Preregistration reconciliations:** (a) Maya conversion used 2 fractional vigesimal places in the script (spec text said 3-place in one section) — script is the record. (b) Greek native representation 99/70 vs encode/decode output 140/99 are different approximations; both valid, now distinguished.
