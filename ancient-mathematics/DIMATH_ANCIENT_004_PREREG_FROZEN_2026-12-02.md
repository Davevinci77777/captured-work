# DIMATH-ANCIENT-004 — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's representation transfer matrix adopted at his relay.** Frozen by Athena before any run. 001–003 preserved unchanged (003 carries its audit addendum).

## Question
When a value travels from one representational architecture to another and back, what is recovered exactly, what is lost to rounding, and what is irreversibly lost? (6×6 transfer matrix.)

## Systems and digit budgets (fixed)
- Babylonian: base 60, 3 fractional places (tablet budget).
- Egyptian: greedy unit fractions, ≤5 terms.
- Greek: best ratio, denominator ≤ 1000.
- Indian: decimal place value, 5 fractional places.
- Chinese: decimal (rod) places, 3 fractional places.
- Maya: base 20, 2 fractional places.
- Controls: float64; exact rational (identity — error 0 by construction).

## Test values (fixed)
√2 and π (high-precision rationals as ground truth).

## Procedure (fixed)
For each ordered pair (source S, destination D): encode the value in S → decode S's value into D (at D's budget) → apply fixed transformation (squaring) in D (exact rational on D's value) → convert the result back to S (at S's budget) → compare against S's own squared value (exact). Record:
- **Exact recovery:** round-trip error = 0.
- **Rounding loss:** error attributable to destination budget.
- **Irreversible loss:** round-trip error > 0 after optimal re-encoding at source budget (information the source cannot get back).

## Decision rule (fixed)
Report the full 6×6 matrix for both values. The architecture question: is loss symmetric (S→D→S vs D→S→D), and is it always set by the coarser budget (002's finding) or can encoding *form* (unit fractions, ratios) lose information beyond budget coarseness? No civilization ranking; constructed/illustrative budgets labeled.
