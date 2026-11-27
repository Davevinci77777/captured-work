# FORCES-005 — Warped-volume construction — DRAFT pre-registration (C13)

**Grade: DRAFT / NOT FROZEN / NOT RUN.** Staged exactly as held. Nothing was frozen, run, or edited.

## Source

- Inventory item **C13** in `~/workspace/copilot-chats/THEORY_INVENTORY_2026-11-26.md`.
- Draft as held: `forces005_warped_volume_prereg_DRAFT_2026-11-17.md` (copied byte-identical from `~/workspace/harness/forces005_warped_volume_prereg_DRAFT_2026-11-17.md`; original preserved).
- Prepared 2026-11-17 (evening PST). The draft states: "Status: DRAFT — NOT FROZEN, NOT RUN. Freezes only on David's word; nothing runs before that."

## What the draft proposes

A warped-volume variant of the four-forces bridge — the next construction after FORCES-003. FORCES-003 showed no single-scale placement can pass the joint gauge-plus-gravity bar: Placement B sits at unification scale (M_c = 8.55 × 10¹⁶ GeV, α₂⁻¹ = 46.94 vs α₃⁻¹ = 46.88) but its radii give M_D = 1.7 × 10⁻⁹ GeV — gravity collapses by twenty-six orders. The draft asks whether a warped (or large) volume direction can supply V_K while the gauge factors stay at B's scale, so the same geometry passes both sides.

Design as drafted (frozen inputs on freeze, not yet frozen):
- Geometry CP² × S² × S¹, Placement B radii (a, b, c) = (1, 0.4333, 0.3120), κ = (1/8, 2/3, 1); gauge radii FROZEN — the warp may change the volume, it may not re-fit a radius to rescue a coupling.
- Real κ (κ₁ = 1, κ₂ = 2/3, κ₃ = 1/8); the κ_i = 1 schematic stays retired.
- RS-001 warp (kr_c ≈ 11.55, warp ≈ 1.7 × 10⁻¹⁶) as a frozen input, NOT fitted to M_D.
- Gravity relation 1/G₄ ~ V_K/κ_D² with V_K recomputed including the warp factor; held-out measured anchors α⁻¹(M_Z) = (59.0, 29.57, 8.47), sin²θ_W(M_Z) = 0.23122.
- Method: recompute V_K and M_D under the warp; recompute gauge couplings (must come back unchanged; drift reported, not absorbed); compute first graviton KK mass m₁ against the RS Gate-5 bounds (ATLAS diboson to 4 TeV at k/M_Pl = 0.1; CMS dijet < 1.8 TeV).
- Proposed pass bars (David may tighten): gauge within 5% of (59.0, 29.57, 8.47); gravity M_D within a factor of 10 of M_c; collider m₁ above the applicable Gate-5 bound. PASS iff all three hold; any other outcome is a FAIL with the measured miss reported — no radius re-fit after the fact.
- Pre-registered outcome map A–D (all pass / gravity closes collider fails / gravity still fails / gauge drifts).
- Outputs on run: `forces005_warped_volume_run_2026-11-17.py` (to be written from this pre-reg, not before it) and `FORCES-005_WARPED_VOLUME_RUN_2026-11-17.md`.

Context held alongside: FORCES-003 FAILED at schematic level (M_c = 472 GeV vs >10 TeV bar); the hybrid-K lane pick is still pending (David's call).

## Code status

**No FORCES-005 code exists.** Verified 2026-11-26: a workspace-wide search for `*forces005*` returns only this draft `.md`; `~/workspace/harness/` contains FORCES-002/003/004 run scripts but no `forces005_warped_volume_run_2026-11-17.py`. This matches the inventory ("Code: none"). Because no draft code exists, no parse check (py_compile) was applicable and none was performed. Nothing was executed.

## What would be needed to run it

1. David's freeze decision (a spec decision; freezing is not done here).
2. David's hybrid-K lane pick, still pending.
3. After freezing: write the run script from the frozen pre-reg, then run and report against the three bars and the A–D outcome map, preserving failed placements as in 002/003.

Until then the draft stays a draft: no claim is made, no result exists.

## Files in this staging dir

- `forces005_warped_volume_prereg_DRAFT_2026-11-17.md` — draft as held (byte-identical copy).
- `README.md` — this file.
- `MANIFEST_SHA256.txt` — sha256sum of all files in this dir except the manifest, generated last.

Staging only. Not published.
