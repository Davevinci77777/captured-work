# Stage 2b launch record — 2026-12-09

Authorization: David Frank Hall, 2026-12-09 12:26 PST, in his own words:
Athena is allowed to run simulations or whatever is needed; run
Yang-Mills 24/7. Morning Athena updates requested 12:30 PST (daily
~09:17 America/Los_Angeles, first Thu 2026-12-10).

Status at commit time: Stage 2b LAUNCHED 2026-12-09T20:29:25Z.
First job L8x8_b5.7 in thermalization, heartbeat verified
(therm_done=300/5000 at 20:30:06Z, per-config checkpoints under
longrun_stage2b/ on the research machine, not in this repo).
Estimated ~44 h sequential for all six jobs. Watchdog (30 min) resumes
the runner from per-config checkpoints if it dies; watchdog is
execution-only, never grades.

Contents:
- YM_LONGRUN_001_STAGE2B_GLUEBALL_SPEC_FROZEN_2026-12-09.md — frozen
  spec: 6 ensembles (8^3x8, 8^3x8, 8^3x12, 12^3x12, 12^3x12, 12^3x16;
  beta 5.7/6.0/6.2), 5000 therm sweeps, measure every 100 sweeps,
  500 configs, 12 operators (4 shapes x APE levels 0/5/15, alpha=0.5),
  blocked jackknife, plateau windows t>=1, N_eff>=50 gate.
- YM_LONGRUN_001_STAGE2B_GLUEBALL_SPEC_DRAFT_2026-12-07.md — the draft
  it froze from, preserved.
- ym_longrun_stage2b.py — runner. Test mode passes: jackknife
  known-answer unit test, APE pure-gauge test (all 12 ops = 1),
  checkpoint resume probe (stop at 4 configs, resume to 10).
- run_stage2b_wrapped.sh — instrumented launcher (exit code/signal/RSS).
- plaquette_offset_series_shape_2026-12-09.md — zero-cost arithmetic on
  preserved Stage 1+2 series: the +0.003 offset is concentrated at the
  start of every run and decays (Q1 +0.0054..+0.0130, Q4
  -0.00086..+0.00132, 12/12 ensembles), consistent with a hot-start
  thermalization transient; suggested, not established. This motivated
  Fix 6 (5000-sweep thermalization).

Owned correction recorded in the frozen spec: Stage 1/2 runner jackknife
SE formula overstated SEs by sqrt(n) (known-answer test: true 0.1177,
old formula 2.039). Stage 2 FAIL stands on lambda shape, sign
oscillation, t=0-anchored windows, and t0=2 failure — not SE magnitude.
Stored Stage 1/2 SEs must not be quoted without correction.

Stage 2 evidence (raw results JSON with correlation matrices, grading,
runner, log) is in ../stage1-stage2-grading-2026-12-03/ in this commit.
Mass gap NOT ESTABLISHED. No mass quoted without a plateau.
