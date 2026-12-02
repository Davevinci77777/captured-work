# DIMATH-ANCIENT-005 — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's controlled transfer-mechanism test adopted at his relay.** Frozen by Athena before any run. 001–004 preserved unchanged (004 carries its correction addendum).

## Question
Separate **encoding loss** (value → destination representation → back, no transformation) from **transformation loss** (additional loss introduced by applying a transformation in the destination). Which losses belong to the representation, and which to the operation?

## Design (fixed)
- Systems and budgets: identical to 004 (Babylonian 60/3 places; Egyptian ≤5 greedy unit fractions; Greek ratio den ≤1000; Indian 10/5 places; Chinese 10/3 places; Maya 20/2 places).
- Values (fixed): √2, π, 1/7, 22/7, 355/113, 1/3. (Rationals with different denominator structures + two irrationals.)
- Transformations (fixed): **identity** (encode→decode→back only), **squaring**, **reciprocal**.
- Procedure per (value, transformation, ordered pair S→D): encode in S; decode into D; apply transformation in D (exact rational); convert back to S budget; compare with S's own transformed value at S budget. All comparisons exact rational before any float display.
- **Encoding loss** = identity-transformation round-trip error. **Transformation loss** = (squaring/reciprocal error) − (identity error), reported per pair.
- All matrix counts computed automatically from the output JSON by the script itself (004's manual-count failure mode closed by construction).

## Decision rule (fixed)
Report full matrices per value × transformation. Questions answered from the matrices: (1) Is encoding loss zero whenever destination budget ≥ source budget in effective precision? (2) Does any transformation introduce loss beyond encoding loss, and in which architectures? (3) Does the Egyptian adaptive encoding beat fixed grids on values with small denominators (1/7, 1/3)? No civilization ranking; budgets labeled as in 004.
