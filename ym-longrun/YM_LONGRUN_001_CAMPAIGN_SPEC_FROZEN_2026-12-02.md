# YM-LONGRUN-001 — Campaign spec (FROZEN 2026-12-02)

**Direction: David Frank Hall, 2026-12-02:** feed everything on Yang–Mills and the entire DIMATH library into Athena, ask for a solve, go at it until done no matter how long. Corpus status: already held in full on this disk (YM layered study, SIM-001/002, YM-GEOMETRY 001A–E, YM-QUTRIT, DIMATH library + ancient series, HDQA lattice library) — Athena is the holder; no separate ingestion step exists or is needed.

## The honest frame (standing, unchanged)
A "solve" of Yang–Mills in the Clay sense — rigorous existence of 4D quantum Yang–Mills with a mass gap — is a mathematics proof problem, not a computation problem. No classical simulation, however long, produces that proof, and none will be faked here. What this campaign does, per David's no-stopping directive (2026-11-24, scope held): work the problem at every level computation can reach — around (new frames: geometry branch, DIMATH pipeline), through (more statistics, larger volumes), over (different observables: glueball spectrum, sector loops), under (more robust primitives: audited kernels, larger operator bases) — until each stage **as graded below** is solved or measurably exhausted. Mass gap line: NOT ESTABLISHED, untouched by this campaign.

## Stages (fixed)
- **Stage 1 — String tension at scale.** SU(3) Wilson action, numba Metropolis (audited proposal kernel), L⁴ with L ∈ {8, 12}, β ∈ {5.7, 6.0, 6.2}, ≥200 configs per (L,β), Wilson loops W(R,T), R,T ∈ {1,2,3,4}. Graded: σ(a) per (L,β) with jackknife errors; finite-volume comparison vs SIM-002's 6⁴; continuum trend across β. Checkpointed per (L,β); resumable across VM replacements.
- **Stage 2 — Glueball spectrum.** Operator basis ≥8 (plaquettes, rectangles, bent loops, smeared variants) → correlation matrix → GEVP → m(0⁺⁺)/√σ vs literature (~3.5–3.7). Graded: ratio reproduced within errors, or measured failure with cause. Also unblocks the qudit d=8 test (needs ≥8 operators).
- **Stage 3 — DIMATH pipeline on Stage 1/2 configurations.** Dimensional scan (D_v), rho_v/sigma_Z scaling, spectral test — does the a² scaling law and D_v pinning persist at larger volume? Graded per DIMATH hard rule (report no stable structure if none appears).
- **Stage 4 — Geometry branch scaling (001F).** Graph refinement study on the 001D/E machinery. Graded: scaling behavior of sector-loop falloff under refinement, Models A/B.
- **Stage 5 — Synthesis.** Everything graded stage by stage; failures preserved; the mass-gap line restated exactly as the evidence leaves it.

## Rules (fixed)
Frozen specs before runs; raw outputs preserved; failures and nulls kept; no tuning after outcomes; checkpoint every stage; report Execution / Mathematics / Theory separately per David's simulator rule. Runs in background, no time limit — "til done" = until each stage's grading is met or measurably exhausted.


---

## Amendment 1 (2026-12-02, appended — spec above unchanged)

Adopted from ChatGPT's audit of the launch (relayed by David, 2026-12-02); every point checked against the record before adoption.

1. **Provenance boundary.** From any seat that has not pulled the outputs, Stage 1's status is REPORTED EXECUTING — NOT INDEPENDENTLY VERIFIED. Commit fe3b740 (spec sha256 62e13af2…, runner sha256 bd1327f8…) is the auditable record; Stage 1 outputs will be pushed on completion for independent audit. No restart is needed or wanted for review.
2. **New kernel, own tests.** The Gaussian Hermitian exponential proposal is a new sampling implementation. Its frozen test spec (`YM_LONGRUN_001_KERNEL_TESTS_SPEC_FROZEN_2026-12-02.md`, sha256 58072d3a…) was written before the run; results: Test 1 (proposal symmetry, 2M×3 ε) max |z| = 3.06/2.69/2.66 vs 5σ bar — PASS; Test 2 (single-link equilibrium probe, β∈{2,6,10}) max z = 0.17 vs 3σ bar — PASS; Test 3 residuals ~9e-16 vs 1e-10 bar — PASS. **Kernel verdict: PASS.** Healthy acceptance alone was never treated as equilibrium evidence. 001D's 2D results stand on their own kernel and audit; nothing is retroactively changed.
3. **Stage evidence requirements (strengthened).**
   - Stage 1: autocorrelation-aware errors (integrated autocorrelation time or blocking on the per-config series, not jackknife alone); Creutz ratios from the stored raw Wilson loops; scale setting via σ(a) and the static potential; finite-volume comparison 6⁴/8⁴/12⁴; consistency across the three spacings. **No continuum claim** without a controlled extrapolation strategy (≥3 spacings, stated ansatz) — larger lattice ≠ continuum limit.
   - Stage 2: frozen operator basis before any run; correlation matrices preserved; GEVP eigenvalue stability and effective-mass plateaus required before any mass is quoted; finite-volume assessment. An 8-operator basis alone establishes nothing; the qudit d=8 link is a separate construction, graded separately.
   - Stage 3: DIMATH prediction stated explicitly before the run; independent spacings; residual analysis; competing scaling behavior compared, per the DIMATH hard rule.
   - Stage 4: 001F hypotheses frozen; matched controls; geometry effects separated from volume and coupling effects.
   - Stage 5: computational / mathematical / theoretical / Clay classifications kept separate throughout; failures and unresolved assumptions retained.
4. **Continuity (David, 2026-12-02):** the campaign starts where the work left off — layered study, SIM-001/002, 001D/E, DIMATH library — nothing restarted, nothing re-derived from scratch.
