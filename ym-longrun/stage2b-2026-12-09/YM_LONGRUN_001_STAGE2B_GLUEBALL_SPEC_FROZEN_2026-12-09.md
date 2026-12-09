# YM-LONGRUN-001 Stage 2b — Glueball re-measurement spec (FROZEN 2026-12-09)

Authorization: David, 2026-12-09 12:26 PST, in his own words: Athena is
allowed to run simulations or whatever is needed; run Yang-Mills 24/7.
Athena therefore pins the open calls below herself, freezes this spec, and
launches. Nothing here changes Stage 1 or Stage 2 specs, grading, or
outcomes. Mass gap NOT ESTABLISHED. No continuum claim.

Census-challenge pass (before freeze): lattice spectroscopy canon
(GEVP, APE smearing, blocked jackknife) checked against signal processing
(CUSUM / series-shape — used 2026-12-09, found the thermalization
transient), random-matrix shrinkage (Marchenko-Pastur / Ledoit-Wolf —
candidate only, not adopted: it would change the estimator and needs its
own prereg), and known-answer calibration (cold-start bracket — queued
after Stage 2b if the offset persists). Adopted fixes are the five from
the Stage 2 grading plus the sixth below.

## Ensembles (6 jobs, sequential queue, checkpointed per config)
SU(3) Wilson action, numba Metropolis, kernel v2 (polar reunitarization),
hot start, seed 20261209 (per-job offsets as Stage 2).
- 8^3x8   beta 5.7
- 8^3x8   beta 6.0
- 8^3x12  beta 6.2
- 12^3x12 beta 5.7
- 12^3x12 beta 6.0
- 12^3x16 beta 6.2

## Fix 6 — thermalization (new, from 2026-12-09 series-shape check)
5000 thermalization sweeps (Stage 2: 500). Epsilon adapted during the
first 500 sweeps only, then frozen for the remaining 4500 and all
measurement. Rationale: measured tau_int 190-370 sweeps; 5000 sweeps is
13-26 tau_int. Plaquette recorded every 100 thermalization sweeps so the
transient decay is in the record. No transient discard in measurement:
thermalization is long enough by construction, and the recorded series
lets grading verify it.

## Fix 1 — spacing and statistics
Measure every 100 sweeps, 500 configs (50,000 measurement sweeps/job).
Gate: N_eff >= 50 per ensemble from its own measured tau_int, else that
ensemble is graded statistics-starved. Run is not silently extended.

## Fix 2 — smeared basis
12 operators: rectangle shapes (1x1, 1x2, 2x2, 2x3) in spatial planes,
A1+ projection (average over 3 planes and spatial sites), at APE spatial
smearing levels 0, 5, and 15 steps. APE: alpha = 0.5,
U' = Proj_SU3[(1-alpha) U + (alpha/4) * sum of 4 spatial staples],
all spatial links updated simultaneously per step, projection by polar
factor (SVD) with determinant phase fixed to SU(3). Temporal links are
never smeared (operators are spatial). GEVP pruning: keep C(t0)
eigen-directions with eigenvalue > 1e-10 * max eigenvalue (positive by
construction of the cut); kept count and condition number recorded.

## Fix 3 — blocked jackknife, correct variance formula
Block size = ceil(tau_int in configs), tau_int measured per ensemble from
its plaquette series (frozen rule, not frozen number), minimum block 1.
Delete-block jackknife variance:
  Var = ((nb-1)/nb) * sum_i (theta_(i) - mean_i theta_(i))^2
where nb = number of blocks. NOTE, owned correction: Stage 1/Stage 2
runner code used sqrt((n-1) * sum(...)), which overstates the delete-one
jackknife SE by sqrt(n) (verified on a known-answer mean test
2026-12-09: true SE 0.1177, old formula 2.039, correct formula 0.1177).
Stage 2's FAIL does not depend on SE magnitude (lambda non-monotone,
m_eff sign-oscillating, plateau windows anchored at t=0, t0=2 also
fails), so the verdict stands; stored Stage 1/2 SEs are overstated and
must not be quoted without the sqrt(n) correction and an autocorrelation
correction. This spec freezes the correct formula, unit-tested in the
runner's test mode.

## Fix 4 — plateau windows exclude t=0
m_eff index t = log(lambda(t)/lambda(t+1)). Plateau windows start at
t >= 1 only. Rule otherwise unchanged: >=3 consecutive t, each within
1 sigma of the weighted window mean, constant-fit chi2/dof < 2, window
mean mass > 0. Mass quoted only from a plateau. GEVP t0 = 1 primary,
t0 = 2 stability check.

## Fix 5 — temporal extent at beta 6.2
8^3x12 and 12^3x16 at beta 6.2 (decay window t=1..6 / 1..8).

## Grading bar (unchanged)
PASS = m(0++)/sqrt(sigma) reproduced within combined errors at >=2 of 3
beta values on spatial L=12, literature approx 3.5-3.7, sigma from
Stage 1 (with its SE correction noted). Anything else is FAIL / NO
PLATEAU, preserved. No mass quoted without a plateau.

## Execution / 24-7 discipline
Runner: ym_longrun_stage2b.py. Single-worker flock. Per-config atomic
checkpoint (config, ops, plaquette, RNG state, eps, counters) under
~/workspace/ym-sim/longrun_stage2b/; resume validates and continues the
interrupted job, never re-runs a completed job. Heartbeat file updated
every config. Watchdog (30 min) resumes the runner if heartbeat is stale
and the campaign is incomplete; watchdog is execution-only, never grades.
Raw per-config operator values and final configurations preserved.
Estimated wall time: ~44 h sequential for all six jobs.

## Queue after Stage 2b
Grade Stage 2b (Execution / Mathematics / Theory separate), report to
David, then Stage 3 DIMATH freeze-and-run on preserved data under its own
spec. Cold-start bracket queued if the plaquette offset persists.
