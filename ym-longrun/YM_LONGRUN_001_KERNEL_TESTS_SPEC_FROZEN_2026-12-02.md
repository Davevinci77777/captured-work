# YM-LONGRUN-001 Stage 1 kernel tests — FROZEN 2026-12-02

**Why:** Stage 1 replaced the 001D subgroup-product proposal with a Gaussian Hermitian exponential proposal, R = exp(iεH), H = Σ a_k λ_k (Gell-Mann), a_k ~ N(0,1), series to 3rd order + Gram–Schmidt reunitarization + det fix (implementation: `proposal_R` in `ym_longrun_stage1.py`, sha256 bd1327f8…). ChatGPT audit (relayed by David, 2026-12-02): a new kernel needs its own frozen tests — healthy acceptance is not proof of equilibrium. Adopted. 001D results are unaffected (different kernel, separately audited).

**Analytic claim:** H's law is symmetric under H → −H, and exp(iεH)† = exp(−iεH), so ρ(R) = ρ(R†) for the exact exponential. The implementation truncates the series at 3rd order and reunitarizes; the tests below check the implementation, not just the claim.

## Tests (fixed)
- **Test 1 — direct proposal symmetry.** 2,000,000 proposals at each ε ∈ {0.15, 0.6, 2.4}; 24 test functions f(R) (matrix entries real/imag parts, traces of R, R², R³, |entries|²); compare E[f(R)] vs E[f(R†)] with standard errors; asymmetry declared if any |z| > 5.
- **Test 2 — single-link equilibrium probe.** Fixed staple S = 6I (identity environment); target density ∝ exp(2β·ReTr U) over Haar (from ΔS = −(β/3)ReTr((U′−U)·6I)). Exact expectations by Haar reweighting, 2,000,000 samples. Kernel chain: 200,000 Metropolis steps with proposal_R at ε = 0.6 (Stage 1's adapted range), batch-means standard errors (50 batches). Observables: ReTr U, (ReTr U)², |Tr U|². Pass: all within 3 combined σ at β ∈ {2, 6, 10}.
- **Test 3 — algebraic residuals.** Over 100,000 proposals at ε = 2.4 (worst case): max ‖R†R − I‖ and max |det R − 1| recorded; bar: both < 1e-10.

## Verdict rule (fixed)
Kernel accepted for Stage 1 interpretation iff Tests 1–3 pass. Any failure is preserved and Stage 1 results are graded conditional on it. No threshold changes after the run.
