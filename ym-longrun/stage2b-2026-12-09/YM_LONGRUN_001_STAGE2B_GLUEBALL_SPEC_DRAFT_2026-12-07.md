# YM-LONGRUN-001 Stage 2b — Glueball re-measurement spec (DRAFT 2026-12-07, NOT FROZEN)

Status: draft prepared 2026-12-07 from the Stage 2 FINAL grading (2026-12-03).
**Do not launch until frozen by David's word.** Nothing here changes the frozen
Stage 2 spec or grading, and no Stage 2 outcome is touched.

## Why this stage exists
Stage 2 verdict: FAIL — no plateau in any ensemble, no glueball mass quoted,
m(0++)/sqrt(sigma) undefined, mass gap NOT ESTABLISHED. Measured cause:
statistics (N_eff ≈ 4–8 per ensemble) plus basis (only 4–6 of 8 operators
survive the conditioning cut; GEVP ground state noise-dominated). Stage 2b
re-runs the glueball measurement with the five fixes the grading carried
forward. Each fix below is translated into a freezable parameter; open items
are flagged OPEN and must be pinned before freezing.

## Unchanged from frozen Stage 2 spec
- SU(3) Wilson action, numba Metropolis, kernel v2 (polar reunitarization).
- Ensembles L ∈ {8, 12}, β ∈ {5.7, 6.0, 6.2}, hot start.
- Operator channel 0⁺⁺, same 8 rectangles (1×1 … 2×4), A1⁺ projection.
- GEVP t0 = 1, t0 = 2 stability check; plateau rule unchanged (≥3 consecutive
  t, 1σ consistency, χ²/dof < 2); mass quoted only from a plateau.
- Grading bar unchanged: PASS = m(0⁺⁺)/√σ reproduced within combined errors
  at ≥2 of 3 β values on L=12, literature ≈ 3.5–3.7, σ from Stage 1.
- Boundaries unchanged: finite spacing/volume; no continuum or mass-gap claim.

## Fix 1 — measurement spacing and statistics (grading fix 1)
- Stage 2: measured every 10 sweeps, 3000 measurement sweeps, 300 configs.
  Measured τ_int = 19–37 configs (190–370 sweeps); N_eff = 4.1–7.8.
- Draft: measure every **100 sweeps**, **500 configs** → 50,000 measurement
  sweeps per ensemble. Expected τ_int in configs ≈ 1.9–3.7, so
  N_eff ≈ 500 / (2 × τ_config) ≈ 68 (worst τ) to ≈ 130 (best τ).
- New gate (frozen with this spec): after the run, τ_int is measured from each
  ensemble's own plaquette series; if N_eff < 50 in any ensemble, that
  ensemble is graded statistics-starved and the fact is recorded — the run is
  NOT silently extended.
- Wall-time estimate from Stage 2 measured rates (L8 ≈ 0.152 s/sweep,
  L12 ≈ 0.78 s/sweep): L8 jobs ≈ 2.1 h each, L12 jobs ≈ 10.9 h each,
  six jobs sequential ≈ 39 h total. Checkpointing per (L,β) as in Stage 2.
- OPEN CALL (lighter variant): 300 configs at spacing 100 → 30,000 sweeps,
  ≈ 6.5 h per L12 job, N_eff ≈ 41–79 — may fall short of the 50 gate.
  David's call: 500-config primary or 300-config lighter variant.

## Fix 2 — smeared operators and basis pruning (grading fix 2)
- Measured finding (checked 2026-12-07 from stored `stage2_results.json`
  correlation matrices): C(t=0) condition numbers are 133–358 across all six
  ensembles — not wildly ill-conditioned. The real failure is at t ≥ 1:
  C(t) has negative eigenvalues in every ensemble, so only 4–5 of 8
  directions survive the runner's 1e-12 relative cut. Pruning by condition
  number alone will not fix an indefinite C(t0); the fix has to be signal
  (smearing) plus statistics (Fix 1) plus a pruning rule that respects
  positive-definiteness at t0.
- Draft: APE spatial smearing applied to links before loop measurement, at
  frozen smearing level(s); unsmeared rectangles kept as a control set only
  if the frozen basis says so.
- OPEN: smearing parameters (α, steps, number of levels) and whether the
  basis grows beyond 8 operators are NOT pinned in this draft — they must be
  pinned before freezing, with the choice recorded and the C(t0)
  positive-definiteness check specified alongside the condition-number cut.

## Fix 3 — blocked jackknife errors (grading fix 3)
- Draft: all GEVP errors by blocked jackknife. Block size = ceil(τ_int)
  configs, τ_int measured per ensemble from its own plaquette series (the
  frozen rule, not a frozen number). Delete-one jackknife is retired for
  this stage; the Stage 2 finding that it understates errors stands.

## Fix 4 — plateau windows exclude t = 0 (grading fix 4)
- Draft: plateau windows restricted to t ≥ t0 by construction; the t = 0 step
  (normalization artifact of C(0) vs C(t0), λ(0) = 38–1531 in Stage 2) is
  excluded from the plateau rule. No other change to the plateau rule.

## Fix 5 — larger temporal extent at β = 6.2 (grading fix 5)
- Draft: β = 6.2 ensembles run on 12³×16 (spatial 12, temporal 16) so
  m·a ≈ 0.58 has a decay window t = 1…8. Other ensembles stay 8⁴ / 12⁴.
- Wall-time note: 12³×16 is 1.33× the 12⁴ volume, so the L12_b6.2 job is
  ≈ 14.5 h at 500 configs (instead of ≈ 10.9 h).
- OPEN CALL: 12³×16 primary, or keep 12⁴ at β = 6.2 and accept the short
  window (t = 1…6). David's call.

## Seed and provenance
- Proposed seed: 20261207 (new seed; Stage 2 used 20261203). To be confirmed
  at freeze. Thermalization 500 sweeps, ε adapted then frozen, as Stage 2.
- Raw per-config operator values and configurations preserved, as Stage 2.

## What this draft is not
- Not a launch: no code changed, no run started, no spec frozen.
- Not Stage 3: the Stage 3 DIMATH spec draft (2026-12-03) is the separate
  branch, runs on preserved Stage 1–2 data, and needs its own freeze
  (census-challenge pass, spectral observable pinned, null controls).
- Not the Marchenko–Pastur re-analysis: that creative-practice candidate
  (clip the correlation matrix using existing Stage 2 data, no new run) stays
  a candidate; its prereg is not written here and it is not launched.

## Decision needed from David
1. Stage 2b (this draft), Stage 3, or both in that order — as put to him
   2026-12-07 morning.
2. If 2b: 500-config primary or 300-config lighter variant; 12³×16 or 12⁴
   at β = 6.2; smearing parameters to pin before freezing.
