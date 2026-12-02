# DIMATH-ANCIENT-007 — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's value-dependent precision test adopted at his relay.** Frozen by Athena before any run. 001–006 preserved unchanged.

## Question
Does the direction of *measured* precision difference predict exactness restoration or destruction, independently of 006's manually assigned ranking?

## Operational precision (fixed)
ε_S(x) = |E_S(x) − x| — each encoder's actual encoding error for the specific value, computed exactly. Signed encoding bias (E_S(x) − x) preserved separately. Direction per (value, ordered pair): fine→coarse if ε_source < ε_dest; coarse→fine if ε_source > ε_dest; equal if ε_source = ε_dest.

## Design (fixed)
- Systems/budgets/encoders: identical to 006 (Greek encoder exact-rational).
- Values (fixed): √2, π, 1/7, 22/7, 355/113, 1/3 (006 set) **plus** √3, 1/49, 1000/999, 17/19 — chosen to challenge the fixed ordering (values where Egyptian greedy vs Greek ratio relative precision can flip).
- Transformations: squaring, reciprocal (identity as baseline).
- Per (value, transformation, ordered pair): signed errors e_I, e_T; **Δe = e_T − e_I and Δ|e| = |e_T| − |e_I| calculated and saved** (006's missing refinement, now implemented); classification as in 006 (preserved/restored/destroyed/reduced/increased/unchanged); direction from measured ε.

## Decision rule (fixed)
The 006 regularity "survives removal of the ranking assumption" if restored cases fall exclusively (or ≥90%) in measured fine→coarse and destroyed cases fall predominantly (≥75%) in measured coarse→fine, across all ten values. Otherwise the regularity is reported as rank-dependent. Boundaries carried: exact-rational transformation between encoding stages; six native arithmetic procedures not implemented.
