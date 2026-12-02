# DIMATH-ANCIENT-002 — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's native-representation experiment adopted at his relay.** Frozen by Athena before any run. DIMATH-ANCIENT-001 preserved unchanged as a first numerical consistency experiment; 002 tests the stronger claim through the representations themselves.

## Question
Do six different computational architectures preserve the relationship d² = 2 (a=b=1) through their *own* operations — native encoding, native squaring, independent decoding — and what information is lost converting between them?

## Native representations (fixed)
- **Babylonian:** sexagesimal digits [1,24,51,10] (YBC 7289), scaled integer N/60³. Squaring = integer N² (digit-wise sexagesimal multiplication, exact).
- **Egyptian:** unit-fraction sum 1 + 1/3 + 1/13 + 1/253 + 1/218201 as exact rationals (value-exact; the historical doubling *procedure* is reconstructed, the arithmetic value is exact — stated, not hidden).
- **Greek:** ratio 99/70 as exact rational.
- **Indian:** Sulba series 1 + 1/3 + 1/12 − 1/408 as exact rational.
- **Chinese:** decimal digits 1.414 = 1414/1000 (rod-numeral places).
- **Maya:** vigesimal digits [1,8,5] base 20, scaled integer 565/20².
- **Controls:** exact rational arithmetic throughout; float64; symbolic √2.

## Measurements (fixed)
1. **Native recoverability:** |d_native² − 2| with the squaring done on the native scaled integer / exact rational — no float anywhere in the chain.
2. **Encode→decode round trip:** true √2 (as high-precision rational) encoded into each system at its digit budget (Babylonian 4 sexagesimal places incl. units; Maya 3 vigesimal places; Chinese 4 decimal places; Greek: best ratio with denominator ≤ 100; Egyptian: greedy unit fractions, ≤5 terms; Indian: Sulba form fixed) → decoded → error. This is the representation's actual information loss.
3. **Cross-system conversion:** Babylonian value → Maya encoding (3 places) → back to Babylonian (4 places) → error vs original Babylonian value.
4. **Exactness:** is 2 exactly representable in each system (yes/no); is d² computed natively exactly equal to the rational square of the represented d (must be yes by construction — a check on the implementation).

## Decision rule (fixed)
The relationship is preserved natively in a system if native recoverability error is fully accounted for by the representation error of d (i.e., |d²−2| ≈ 2√2·|d−√2| to within 1% — error propagation, not a magic threshold). No civilization ranking; grades travel with numbers.
