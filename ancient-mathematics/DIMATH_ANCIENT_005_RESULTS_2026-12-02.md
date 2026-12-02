# DIMATH-ANCIENT-005 — Results (2026-12-02)

Prereg frozen before the run: `DIMATH_ANCIENT_005_PREREG_FROZEN_2026-12-02.md` (SHA-256 1f502cf5…). Script `dimath_ancient_005.py` (a7066244…), output `dimath_ancient_005_output.json` (f9cc25dd…). All counts auto-computed from the output by the script (004's manual-count failure closed by construction). All comparisons exact rational before float display.

## Exact-recovery counts (of 36 ordered pairs; auto-computed)

| Value | Identity (encoding only) | Squaring | Reciprocal |
|---|---|---|---|
| √2 | 22 | 26 | 25 |
| π | 22 | 20 | 23 |
| 1/7 | 25 | 26 | 24 |
| 22/7 | 24 | 21 | 26 |
| 355/113 | 22 | 20 | 23 |
| 1/3 | 26 | 27 | 22 |

## Findings (per frozen questions)

1. **Encoding alone loses information:** even with no transformation, 10–14 of 36 pairs fail exact round-trip, depending on the value. Representation transfer is lossy before any operation is applied.
2. **Transformation loss is not additive — transformations can restore exactness.** Squaring has *more* exact pairs than identity for √2 (26 vs 22), 1/7 (26 vs 25), and 1/3 (27 vs 26): squaring moves some values onto points the source budget represents exactly, cancelling encoding error at source resolution. For π, 22/7, 355/113 squaring destroys exactness instead (20–21 vs 22–24). Reciprocal is mixed (22–26). There is no universal "transformation adds loss" rule — the effect is value- and transformation-dependent, confirming 004's narrowed finding.
3. **Value structure matters as much as budget:** 1/3 (small denominator) transfers best under identity/squaring (26–27) but worst under reciprocal (22) — because 1/(1/3)=3 is exact, while the *encoded* 1/3 in coarse systems reciprocates to values off their grids. Rational values are not automatically safe; only their exact representations are.

**Boundaries:** budgets and caveats as in 004 (representation-native values, exact-rational arithmetic; six historical multiplication procedures not implemented). "Exact recovery" here = exact recovery of the transformed value at source resolution (004's renamed measurement).
