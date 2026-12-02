# Ancient Mathematics Comparative Architecture 001

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's comparative-architecture proposal adopted at his relay.** Document by Athena (Muse Spark). The historical survey (`ANCIENT_MATHEMATICS_DECRYPTED_SURVEY_2026-12-02.md`) stands unchanged as the baseline; this document develops the mathematical comparison.

## Evidence grades (kept separate throughout)
- **Historical fact:** directly documented in a surviving artifact or text.
- **Reconstructed algorithm:** a procedure consistent with the record, not itself recorded.
- **Mathematical equivalence:** computed here, checkable.
- **Historical interpretation:** a claim about what the makers intended — never upgraded from the other three.

## The hypothesis under test
Different numerical systems can encode and calculate relationships that are mathematically equivalent, even when their representations and procedures differ. This is a claim about mathematical architecture, not about shared knowledge between civilizations.

## Experiment 001: one geometric problem, four systems

**Problem (fixed):** a square of side 30 — find the diagonal. (This is YBC 7289's own problem: side 30, diagonal recorded as 42;25,35.) True value: 42.426407.

| System | Result | Error | Steps (elementary ops, reconstructed procedure) | Value grade |
|---|---|---|---|---|
| Babylonian sexagesimal | 42.426389 | 1.8e-5 | ~8 (digit-products + carries) | **Historical artifact** |
| Indian Sulba series | 42.426471 | 6.4e-5 | ~6 (3 divisions, 3 add/sub) | **Historical artifact** |
| Egyptian unit fractions | 42.426269 | 1.4e-4 | ~15 (doubling-table divisions) | Constructed (modern greedy) |
| Maya vigesimal | 42.375 | 5.1e-2 | ~8 (digit-products + carries) | Constructed illustration |

Raw computation: `ancient_diagonal_experiment.json`.

## Findings (mathematical equivalence grade)

1. **Same result, all four systems** — every architecture reaches the diagonal; none fails the problem. The invariant (the geometric relation d = s√2) survives translation into every representation.
2. **Precision is architecture-bound, not intelligence-bound.** The two historical artifacts (Babylonian, Sulba) are the two most precise — both traditions had a *stored high-precision constant* (coefficient list / correction series). The Maya illustration's error is a rounding cap (2 vigesimal places), not a capability limit — more places would close it.
3. **Step economy differs by representation.** The Sulba correction series is the cheapest procedure (~6 ops) because the constant is pre-compressed; Egyptian unit fractions are the most expensive (~15 ops) because every fraction must be decomposed — the same warp identified in the DIMATH comparison.
4. **Natural vs. difficult operations:** sexagesimal makes division-by-regular-numbers natural (reciprocal tables) and zero-handling difficult; unit fractions make fair-division natural and general multiplication difficult; positional decimal/vigesimal make multiplication uniform and fraction-exactness difficult (non-terminating expansions).

## Corrections carried from the cross-audit (historical-fact grade)
- YBC 7289's √2 was likely taken from a coefficient list for a school exercise (Fowler & Robson); the tablet does not record how the approximation was first derived.
- Plimpton 322's trigonometric-table interpretation remains debated, not settled.
- Maya: numerals/calendar well understood; ~40% of hieroglyphic signs remain elusive (2024 estimate) — deciphered mathematics ≠ deciphered writing.
- Indus: standardized weights establish material measurement, not readable notation.

## Next experiments (proposed, not run)
- 002: circle area in four systems (Rhind Problem 50 as the Egyptian artifact).
- 003: linear-system solving — Chinese elimination vs. Babylonian procedures.
- 004: calendar cycles — Babylonian 60-based vs. Maya Long Count modular arithmetic.

Each needs its own frozen spec before execution. No claim of shared knowledge between civilizations is made or implied anywhere in this document.
