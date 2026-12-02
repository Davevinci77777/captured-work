# DIMATH-ANCIENT-006 — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's exactness-transition experiment adopted at his relay, with both 005 refinements built in.** Frozen by Athena before any run. 001–005 preserved unchanged.

## Refinements carried in (fixed)
1. Transformation loss computed as **pairwise signed and absolute error differences** (transformed error minus identity error, per ordered pair) — not only exactness counts.
2. Greek encoder numerator selection by **exact rational rounding** (no float anywhere in encoding).

## Question
Are exactness transitions predictable? For each (value, transformation, ordered pair), classify the transformation's effect and identify the conditions that produce each class.

## Design (fixed)
- Systems/budgets/values/transformations: identical to 005 (√2, π, 1/7, 22/7, 355/113, 1/3; squaring, reciprocal; identity as baseline).
- Signed error per pair: (converted-back value − source's own transformed value), exact Fraction.
- Classification per pair (fixed):
  - **preserved:** identity error 0, transformed error 0
  - **restored:** identity ≠ 0, transformed = 0
  - **destroyed:** identity = 0, transformed ≠ 0
  - **reduced:** both ≠ 0, |transformed| < |identity|
  - **increased:** both ≠ 0, |transformed| > |identity|
  - **unchanged:** both ≠ 0, |transformed| = |identity|
- Conditions analysis (fixed): tabulate restored/destroyed cases by (source budget rank vs destination budget rank) and by transformation; report whether restoration concentrates in fine→coarse or coarse→fine directions.

## Decision rule (fixed)
Report full classification counts (auto-computed) + the conditions table. "Predictable" = a stated condition that separates restored from destroyed cases in the observed data (exploratory pattern, labeled as such — not a theorem). Boundary carried: computational models of selected historical representations, not six historically native arithmetic procedures.
