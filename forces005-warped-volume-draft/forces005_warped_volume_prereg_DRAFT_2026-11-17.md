# FORCES-005 — Warped-volume construction — DRAFT pre-registration

**Status: DRAFT — NOT FROZEN, NOT RUN.** Prepared 2026-11-17 (evening PST).
Freezes only on David's word; nothing runs before that. Numbering: the
warped-volume construction was floated as "FORCES-004" in the FORCES-003
document; it is FORCES-005 because FORCES-004 was assigned, at David's
order, to the sin²θ_W kill-test on Placement B.

## The question

FORCES-003 showed no single-scale placement can pass the joint
gauge-plus-gravity bar: Placement B sits at unification scale
(M_c = 8.55 × 10¹⁶ GeV, α₂⁻¹ = 46.94 vs α₃⁻¹ = 46.88) but its
radii give M_D = 1.7 × 10⁻⁹ GeV — gravity collapses by twenty-six
orders. Can a warped (or large) volume direction supply V_K while
the gauge factors stay at B's scale, so the same geometry passes
both sides?

## Frozen inputs (on freeze)

- **Geometry:** CP² × S² × S¹, Placement B frozen from FORCES-003/004:
  radii (a, b, c) = (1, 0.4333, 0.3120), κ = (1/8, 2/3, 1) as listed
  in FORCES-004, α_i(M_c) = X/(κ_i R_i²), M_c = 8.55 × 10¹⁶ GeV.
  The gauge radii are FROZEN — the warp may change the volume, it
  may not re-fit a radius to rescue a coupling.
- **Real κ:** κ₁ = 1 (S¹/U(1)), κ₂ = 2/3 (S²/SU(2)), κ₃ = 1/8
  (CP²/SU(3)), from FORCES-003. The κ_i = 1 schematic stays retired.
- **Warp:** RS-001 as executed 2026-09-22, kr_c ≈ 11.55, warp
  ≈ 1.7 × 10⁻¹⁶. The warp parameter is a frozen input from RS-001,
  NOT fitted to M_D. If the construction needs a different kr_c,
  that is a declared input change recorded before the run, and the
  run reports the tuning it required.
- **Gravity relation:** 1/G₄ ~ V_K/κ_D², as verified dimensionally
  in the 2026-11-17 unification checks. V_K is recomputed with the
  warp factor in the volume integral; nothing else in the relation
  changes.
- **Measured anchors (held out from the construction):** α⁻¹(M_Z) =
  (59.0, 29.57, 8.47); sin²θ_W(M_Z) = 0.23122; FORCES-004's solved
  M_c = 8.69 × 10¹⁶ GeV (1.6% from B's scale, from different inputs).

## Method (fixed on freeze)

1. Apply the RS warp factor to the internal-volume integral over
   the CP² × S² × S¹ factors, gauge radii held at B's values.
   Recompute V_K, then M_D from 1/G₄ ~ V_K/κ_D².
2. Recompute the gauge couplings from the frozen radii and κ —
   they must come back unchanged by construction; any drift is
   reported, not absorbed.
3. Compute the first graviton KK mass m₁ of the warped tower and
   face it against the RS Gate-5 bounds already on record (ATLAS
   diboson to 4 TeV at k/M_Pl = 0.1; CMS dijet < 1.8 TeV) — the
   same machinery that excluded the RS branch at Gate 5.

## Pass bars (fixed on freeze; proposed bars, David may tighten)

- **Gauge bar:** recomputed α⁻¹(M_Z) within 5% of (59.0, 29.57, 8.47).
- **Gravity bar:** M_D within a factor of 10 of M_c (8.55 × 10¹⁶ GeV).
  FORCES-002's B closed at a factor of 1.51; factor 10 is the
  proposed joint bar, stated here before the run.
- **Collider bar:** m₁ above the applicable Gate-5 bound; below it,
  the placement fails on the collider side even if gravity closes.

**PASS** iff all three bars hold. Any other outcome is a FAIL with
the measured miss reported — no radius re-fit after the fact.

## Pre-registered outcome map

- **A — all three bars pass:** Placement B becomes the first
  placement to pass the joint bar; the warped volume is the
  mechanism that reconciles gauge and gravity.
- **B — gravity closes, collider fails:** the volume hierarchy
  works but the tower is excluded; the loophole to check is a
  heavier tower (different warp / k) — a new construction, not a
  re-fit of this one.
- **C — gravity still fails:** warping at RS-001's kr_c does not
  supply enough volume; report the factor still missing.
- **D — gauge drifts:** the warp couples into the gauge sector
  after all; the frozen-radii assumption is wrong and the
  construction must be rebuilt, not patched.

## Outputs (on run)

- Run script `forces005_warped_volume_run_2026-11-17.py` (written
  from this pre-reg, not before it), results and report
  `FORCES-005_WARPED_VOLUME_RUN_2026-11-17.md` in the D-Vector
  goal files. Failed placements preserved, as in 002/003.

## What this does not do

It does not touch the sin²θ_W PASS (FORCES-004, schematic level),
the κ derivation, or the SPARC galaxy track. It answers one
question: whether the identified escape — warped volume — rescues
Placement B's gravity side without breaking its gauge side.
