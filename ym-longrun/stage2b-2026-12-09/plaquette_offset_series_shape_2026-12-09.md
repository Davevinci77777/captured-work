# Plaquette offset — preserved-series shape check (2026-12-09)

Zero-cost arithmetic on preserved per-config series only. Nothing run, nothing
frozen, Stage 1/Stage 2 grading untouched, mass gap NOT ESTABLISHED.
Motivated by Creative Insight Practice session #10 candidates F200 (series
shape / CUSUM family) and F196/F208 (additive-vs-proportional classification).

Inputs:
- Stage 1: /home/hatch/workspace/ym-sim/longrun_stage1/stage1_results.json
  (plaquette per config = 1 - raw_W[config][0][0]; 200 configs/ensemble)
- Stage 2: /home/hatch/workspace/ym-sim/longrun_stage2/stage2_results.json
  (plaquette_series; 300 configs/ensemble)
- Literature anchors (Bali et al., hep-lat/9208028 Table 4, as in grading):
  beta 5.7 -> 0.45100, 6.0 -> 0.406262, 6.2 -> 0.386353

## Quarter-by-quarter difference from literature (all 12 ensembles)

Stage 1 (Q1/Q2/Q3/Q4 diffs):
- L8  b5.7: +0.01295 / +0.00298 / -0.00071 / -0.00086  (full diff +0.00359)
- L8  b6.0: +0.00686 / +0.00272 / +0.00131 / +0.00128  (full diff +0.00304)
- L8  b6.2: +0.00740 / +0.00322 / +0.00148 / +0.00020  (full diff +0.00308)
- L12 b5.7: +0.00855 / +0.00135 / +0.00040 / +0.00071  (full diff +0.00275)
- L12 b6.0: +0.00829 / +0.00273 / +0.00161 / +0.00042  (full diff +0.00326)
- L12 b6.2: +0.00698 / +0.00265 / +0.00125 / +0.00122  (full diff +0.00302)

Stage 2 (Q1/Q2/Q3/Q4 diffs):
- L8  b5.7: +0.00984 / +0.00193 / -0.00023 / +0.00001  (full diff +0.00289)
- L8  b6.0: +0.00688 / +0.00250 / +0.00176 / -0.00019  (full diff +0.00274)
- L8  b6.2: +0.00540 / +0.00040 / +0.00118 / -0.00043  (full diff +0.00164)
- L12 b5.7: +0.00913 / +0.00241 / +0.00090 / +0.00043  (full diff +0.00322)
- L12 b6.0: +0.00719 / +0.00231 / +0.00105 / +0.00132  (full diff +0.00297)
- L12 b6.2: +0.00646 / +0.00165 / +0.00052 / +0.00057  (full diff +0.00230)

First-50 minus last-50 mean: +0.0056 to +0.0138 in every ensemble (12/12).
Last-100-config difference from literature: -0.00078 to +0.00129 (vs full-series
+0.00164 to +0.00359).

## Reading

The offset is not carried uniformly through the runs. It is concentrated at
the start of every measurement series and decays toward the literature value.
That is the signature of a hot-start thermalization transient still decaying
inside the measurement window (500 thermalization sweeps, measurements every
10 sweeps, tau_int ~20-36 configs), not of an additive measurement/action
bias — a constant bias would still read ~+0.003 in the fourth quarter, and
it does not in any of the 12 ensembles. Pure per-ensemble statistics would
not produce the same descending shape 12 times out of 12.

Caveats, plainly: quarters within an ensemble are autocorrelated, so this is
a shape classification, not an independent significance test; the slicing is
post-hoc; Q4 still sits slightly positive in most ensembles, so equilibrium
by run-end is suggested, not established. The discriminating confirmations
remain session #10's F206 (cold-start bracket) and/or a longer-thermalization
cell — each needs its own frozen spec and David's word.

## Consequence for the Stage 2b draft

The draft's five fixes (measure every 100 sweeps, 500 configs, smeared
operators, blocked errors, plateau windows excluding t=0, beta 6.2 on
12^3x16) do not include a thermalization/equilibration fix. Wider measurement
spacing dilutes the transient's share but does not remove it. Before any
freeze, the draft wants a sixth item: thermalization long compared with the
measured tau (or an explicit equilibration gate / transient discard rule
stated in the spec), so the glueball measurement is not taken on a still-
descending ensemble. Draft only — nothing frozen, nothing launched, David's
call stands.
