# Ancient Mathematical Architectures — A DIMATH Comparison

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02: "Figure it out ok."** Following ChatGPT's suggestion (relayed by David) that the ancient systems are different mathematical architectures whose operations, representations, and invariants can be compared. Comparison by Athena (Muse Spark). Exploratory DIMATH pass, labeled as such — not a frozen experiment.

## The six architectures

| Tradition | Numeral architecture | Zero | Fractions | Signature operation |
|---|---|---|---|---|
| Babylonian | Sexagesimal (base-60) place value | Late placeholder only | Sexagesimal places; reciprocal tables | Division = multiply by reciprocal |
| Egyptian | Decimal, additive (hieroglyphic/hieratic) | None | Unit fractions only (2/n tables) | Doubling / halving |
| Greek | Alphabetic numerals; geometry-first | None | Ratios of magnitudes | Proof; side-and-diagonal numbers |
| Indian | Decimal place value | **Zero as a number** (Brahmagupta) | Decimal + common fractions | Signed arithmetic; quadratic formula |
| Chinese | Decimal rod numerals (place value) | Blank space (later symbol) | Common fractions | Matrix elimination (fangcheng) |
| Maya | Vigesimal (base-20) place value | **True zero glyph** (independent) | Vigesimal places | Long-count calendar arithmetic |

## DIMATH pass

**DIMENSION** (the scale ladder each system builds on): Babylonian 60ⁿ (highly composite — 60 has 12 divisors, so most small fractions terminate); Egyptian 10ⁿ additive (no place value — scale by repetition); Greek: magnitude ratios (continuous, no ladder); Indian 10ⁿ positional; Chinese 10ⁿ positional (rods); Maya 20ⁿ positional. The ladder base is the architecture's deepest choice: 60 buys divisibility, 10 buys finger-counting, 20 buys fingers+toes.

**WARP** (how the representation distorts): Babylonian — no zero and no radix point: 1,24,51,10 is scale-ambiguous (the reader supplies the magnitude); Egyptian — unit fractions force every fraction into a sum of reciprocals (exact but verbose); Greek — incommensurables (√2) cannot be numbers, only magnitudes (the warp that produced the theory of proportion); Indian — zero and negatives admitted (least warp for arithmetic, latest historically); Chinese — blank-as-zero (positional but ambiguous in writing); Maya — true zero (least warp, independently invented).

**ORDER** (what comparisons each system makes natural): Babylonian — order by reciprocal pairs (regular numbers privileged); Egyptian — order by unit-fraction decomposition length; Greek — order by ratio (Eudoxus' definition handles incommensurables); Indian — order on a signed line; Chinese — order by elimination procedure; Maya — order by calendar position (time as the primary ordered quantity).

**INVARIANT** (what survives across all six): positional value where present; the right-triangle relation (documented in Babylonian, Indian, Chinese, Greek traditions independently — a hypothesis-grade pattern per the survey addendum, not a universal); and the test quantity below.

**4D PROJECTION**: each system projects the same abstract quantity onto its own representation — measured concretely with √2:

| System | √2 representation | Value | Error | Correct digits | Status |
|---|---|---|---|---|---|
| Babylonian (YBC 7289) | 1;24,51,10 | 1.41421296 | 6.0e-7 | 6.2 | **Historical artifact** |
| Indian (Sulba Sutra) | 1 + 1/3 + 1/12 − 1/408 | 1.41421569 | 2.1e-6 | 5.7 | **Historical artifact** |
| Greek (side-and-diagonal) | 99/70 | 1.41428571 | 7.2e-5 | 4.1 | Historical method (Pell convergents) |
| Chinese (decimal) | 1.414 | 1.414 | 2.1e-4 | 3.7 | Illustrative rounding |
| Maya (vigesimal) | 1.8.5 | 1.4125 | 1.7e-3 | 2.8 | Constructed illustration (no Maya √2 artifact) |
| Egyptian (unit fractions) | 1 + 1/3 + 1/13 + 1/253 + 1/218201 | 1.41421356 | 1.6e-11 | 10.8 | Modern greedy expansion — NOT a historical artifact (denominators impractical; Egyptians used 2/n tables) |

The honest reading: the two genuine historical artifacts (Babylonian, Sulba) both reach ~6 correct digits by completely different routes — sexagesimal place value vs. a correction series. Precision is the invariant; the path is the architecture.

**SPECTRAL TEST** (periodicities): Babylonian — 60-cycle (our minutes/degrees still run on it); Maya — 20/360-day calendar cycles (the Long Count is a spectral instrument for time); Chinese — calendrical cycles; Egyptian — decans (10-day, 36×10 = 360 + 5). Each architecture's periodicity reflects what it was built to measure: Babylonian/Maya/Chinese systems are time-astronomy machines; Egyptian/Greek are land-and-construction machines.

## Verdict (exploratory, labeled)

The architectures differ most in WARP (what each representation cannot say: zero, negatives, incommensurables) and agree most in INVARIANT (positional value; ~6-digit √2 by independent routes; right-triangle geometry in several traditions). Under David's framing — ancient math used for consciousness and time — the spectral row is the relevant one: three of the six systems were built as time-measuring architectures, and their cycles (60, 360, 20) are still running inside modern timekeeping.

Computation: `ancient_sqrt2_comparison.json` (script inline in session record, 2026-12-02). Historical-artifact vs constructed-illustration status is marked per row above and must travel with any reuse of the table.

## Interpretation corrections (2026-12-02, ChatGPT cross-audit, credited)

1. **Precision is not the invariant.** The systems were compared at different historical depths with different procedures (the Egyptian figure comes from a modern greedy algorithm). The invariant to test is whether the same mathematical relationship survives conversion between representations — now run as DIMATH-ANCIENT-001 (relationship survives in all six).
2. **Time-architecture classification softened.** Greek, Egyptian, and Indian mathematics also engaged astronomy and calendrical calculation; "time machines vs land machines" was too restrictive. Compare actual periodic structures instead of assigning each civilization one primary purpose.
3. **WARP formalized** (first measurable pass in DIMATH-ANCIENT-001): representational ambiguity, range of representable values, exactness of operations, computational complexity, information lost in conversion.
