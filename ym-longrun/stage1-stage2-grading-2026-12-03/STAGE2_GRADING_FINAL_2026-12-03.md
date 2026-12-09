# YM-LONGRUN-001 Stage 2 — FINAL grading (2026-12-03)

Campaign spec: `YM_LONGRUN_001_CAMPAIGN_SPEC_FROZEN_2026-12-02.md` + Amendment 1.
Stage 2 spec: `YM_LONGRUN_001_STAGE2_GLUEBALL_SPEC_FROZEN_2026-12-02.md` + kernel-v2 amendment.
Data: `longrun_stage2/stage2_results.json` (6/6 jobs, 300 configs each; mtime 2026-12-03 08:26:58Z).
Grading numbers: `longrun_stage2/stage2_grading_check_20261203.json` (independent recomputation from stored GEVP output).
Runner exit: `longrun_stage2_exit.log` last line `PYTHON EXIT code=0` at 2026-12-03T08:26:59Z (clean).

## Execution

- All six jobs complete: L8/L12 × β ∈ {5.7, 6.0, 6.2}; log ends `STAGE2 DONE`. No process running at check time (expected: finished cleanly, exit code 0).
- History preserved: check-6 run killed by VM reboot (~07:29Z) while computing L12_b6.2; resumed run (wrapper PID 2935 / python PID 2938) skipped the 5 checkpointed keys and finished L12_b6.2. No job re-run, no data lost. Wall times: L8 ≈ 456–468 s, L12 ≈ 2342–2358 s per job.
- Parameters (all jobs): SU(3) Wilson action, kernel v2 (polar reunitarization), hot start, 500 thermalization sweeps (ε adapted, then frozen; ε_frozen stored per job), 3000 measurement sweeps, measure every 10 → 300 configs, acceptance 0.491–0.496. Raw per-config operator values preserved (`ops_*.npy`), configurations preserved (`config_*.npy`), full correlation matrices stored in the results JSON.
- Operator basis as frozen: 8 spatial Wilson-loop rectangles (1×1 … 2×4), plane-averaged, A1⁺ projection.

## Mathematics

**Verdict: NO PLATEAU at any (L,β) — Stage 2 FAILS its frozen grading bar. No mass is quoted.**

The runner's stored `plateau_t0_1` entries (mass 0.38±12.3, −0.48±28.3, 0.49±167.2, 0.56±33.5, 0.08±12.6, 0.87±5.0) do NOT survive strict grading, for four independent reasons, each sufficient alone:

1. **No exponential decay is resolved.** The GEVP ground eigenvalue λ(t) for t ≥ t0=1 is not monotone decreasing in any ensemble (e.g. L12_b6.2: 1.00, 33.5, 5.3, 19.7, 1.7, 46.0). A glueball correlator must decay as exp(−m·t); λ rising above 1 and oscillating means the signal is noise-dominated at every t.
2. **Effective masses carry no significance.** For t ≥ 1, m_eff oscillates in sign in every ensemble and |m_eff|/SE < 0.1 everywhere (jackknife SEs 6.6–476 against values ≤ 3.5). The plateau rule's 1σ-consistency and χ²/dof < 2 tests pass vacuously because the errors are enormous — consistency with everything is evidence of nothing.
3. **Every runner plateau window includes t=0.** m_eff(0) = ln(λ(0)/λ(1)) with λ(0) = 38–1531 is a normalization artifact of C(0) vs C(t0), not a decay step. Windows [0,3] and [0,5] anchored on it are not plateaus in the spec's sense. Excluding t=0 leaves no window of ≥3 mutually consistent, physically sensible points.
4. **t0=2 stability check also fails.** λ(t) at t0=2 is likewise non-monotone with sign-oscillating m_eff in all six ensembles. There is no t0 at which a ground-state decay appears.

Consequently the graded ratio m(0⁺⁺)/√σ is **undefined** (no numerator exists). For the record only, had the runner masses been taken at face value against Stage 1's Cornell σ (T=3), the raw ratios would be 0.80 / −1.46 / 1.56 (L12) and 1.10 / 0.24 / 2.88 (L8) — scattered around zero with errors 6–345× the values, against literature ≈3.5–3.7. They are reported here solely to show why they must not be quoted. Stage 1's known σ high-bias (ratio biased low by ≈0.85/0.69/0.52 at β=5.7/6.0/6.2) is moot: there is no mass for it to bias.

**Measured cause (statistics + basis, not execution):**
- Autocorrelation: plaquette τ_int (truncated) = 19–37 configs (190–370 sweeps) at measurement spacing 10 sweeps → N_eff ≈ 4.1–7.8 independent samples per ensemble despite 300 configs. The runner's delete-one jackknife ignores autocorrelation, so even the huge stored SEs are understated.
- Basis conditioning: only 4–6 of 8 eigenvalues of C(t0) survive the runner's 1e-12 relative cut — the eight unsmeared rectangles are near-collinear, C(t0) is ill-conditioned, and the GEVP ground state is dominated by the noisiest direction. No smearing was in the frozen spec; that is a spec-level cause, recorded as such.
- Scale: expected m·a from literature σ is ≈1.48 / 0.81 / 0.58 at β=5.7/6.0/6.2 — at L=8, T/2=4 leaves almost no decay window; the fine-β ensembles are the hardest, and they fail hardest (L12_b6.2 SEs ≈ 350–475).

**Plaquette offset test (Stage 1 open item 1 — answered):** Stage 2's kernel-v2 plaquettes (0.4539/0.4090/0.3880 at L8; 0.4542/0.4092/0.3886 at L12) agree with Stage 1's kernel-v1 values within ≈0.0014 and remain ≈+0.003 above large-volume literature at every β. The Stage 1 offset is therefore **not** explained by kernel v1's Gram–Schmidt non-equivariance. Cause remains NOT ESTABLISHED; candidates narrow to statistics (N_eff≈5–7 in both stages) or a shared finite-volume/thermalization effect. Recorded as measured.

**Finite volume:** no L8-vs-L12 comparison of masses is possible (no masses). Plaquettes agree between volumes within ≈0.0007 at matched β, consistent with Stage 1's no-signal finding.

## Theory

Stage 2 as graded establishes: the frozen 8-operator unsmeared basis at 300 configs (N_eff≈4–8) does not resolve the 0⁺⁺ glueball correlator decay on 8⁴ or 12⁴ at β∈{5.7,6.0,6.2} — a measured failure with named causes (autocorrelation-starved statistics, ill-conditioned unsmeared basis), preserved per spec discipline, same as the r3 pilot. It establishes nothing about the glueball spectrum, the qudit d=8 construction (separate experiment, untouched), or the continuum. The kernel-v2 plaquette series does retire one Stage 1 hypothesis (v1 kernel bias as offset cause).

**Fixes carried forward (each needs a frozen amendment before any re-run — none launched here):**
1. Measurement spacing ≳ τ_int: measure every 50–100 sweeps, or equivalently many more sweeps per config; target N_eff ≥ 50.
2. Smeared operators (APE/HYP spatial smearing at 2–3 levels) replacing/augmenting raw rectangles; basis pruning by condition number with the cut frozen in advance.
3. Blocked jackknife (block size from measured τ_int) for all GEVP errors, per Amendment 1.
4. Plateau windows restricted to t ≥ t0 by construction; t=0 step excluded from the rule.
5. At β=6.2, larger temporal extent (L=12 minimum, preferably 16) so m·a≈0.6 has a decay window.

Boundaries unchanged: finite lattice spacing and volume throughout.
**Yang–Mills mass gap: NOT ESTABLISHED.** Nothing here is, or is presented as, a Clay proof.
