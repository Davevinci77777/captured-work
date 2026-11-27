# Extracted material — ChatGPT capture 061 (Spectral Prediction Method)

Source: `~/workspace/copilot-chats/chatgpt-capture/captured/061-spectral-prediction-method.md` (header + fidelity receipt; verbatim transcription pending in the capture — full text held in the capture task record). What follows is extracted from that receipt as held. Quoted phrases are as the receipt records them; paraphrase is labeled. Originals untouched.

## Theory / method claims (as held in the receipt)
- Language standard fixed in-conversation: "impossible within a stated formalism" / "excluded by the current derivation" / "not yet demonstrated"; an IMPOSSIBLE label must name the exact assumption or theorem producing the obstruction. Generalized Robin = natural BC from the stated variational principle; pure Neumann/Dirichlet excluded for this nonzero-mixing setup, not proven impossible in any formulation.
- Operating rule recorded: ask whether the complete system admits the branch and whether it survives every independent consistency test, not how unlikely it looked beforehand (prior improbability is not impossibility).

## Equations / code
- Pasted Python function `evaluate_effective_tensor` computing rho_eff, p_eff, w_eff, c_s^2 for lowest mode (n=1) with assumed profile phi_1 = e^{2ky} cos(alpha_1 k y); inputs alpha_1 = 0.4987, lambda_DQ = 0.12, gamma_Q = 0.05, k = 1e18, y_c = 3.6e-17.
- Code file held verbatim: `evaluate_effective_tensor_as_captured_061.py` (copied into this subdir from `chatgpt-capture/code/`).
- Analytic points recorded: coupling terms negligible vs kinetic term (~1e-36); warp cancels exactly (e^{-4ky} phi_1^2 = cos^2(alpha_1 k y)); integral reduces to integral_0^36 cos^2(0.4987 x) dx with x = k y.
- Correct sequence named: derive BCs -> solve coupled eigenproblem -> alpha_1^derived -> profiles -> T_munu^eff -> w_eff; only then compare alpha_1^derived vs 0.4987.
