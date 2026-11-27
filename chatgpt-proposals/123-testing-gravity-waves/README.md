# 123 — "Testing Gravity Waves" (actually IFG-004R6 audit chain)

## Extracted material
TITLE NOTE: no gravity-waves content — entirely the IFG-004 audit chain (R6), distinct from 122. Target: universal linear angular bound E_graph(h,K,m) ≤ C(K,β)·h·δ_K(θ_h). R6 BLOCKED at every stage: ε_domain blank/inherited; C(K,β) candidate not derived; ray count N_K = 4Σφ(k) counts Farey/square, not disk; average gap δ̄_K = π²/(3K²) is not a maximum gap; residual bound O(Kh) has no δ_K factor (O(Kh) ⇏ O(hδ_K)); Farey-wedge Step-4 bridge inequality invalid as δ_K→0. Track 1 reproduction claim (K=4, m=(√5−1)/2, β=0.35, h=0.0125): D=1.53093124, E=8.688215e-04, "Normalized Error Measure" 4673.8912 — formula [PARTIAL], metric unreconciled. Heavy [PARTIAL] marks throughout (page drops most formulas).

## Run (2026-11-26)
Recomputed here (`check_123_recompute.py`): primitive points in K=4 disk = 32 (not 24) ✓; first-quadrant strict 7 / incl. axes 9 (Ex.3's 6 = Σφ, the Farey count) ✓; angularly-adjacent primitive pairs have |det|=1 at K=4,5,8,12,20,40 with ZERO exceptions (empirically robust, still unproven in the record) ✓; δ₄ = 0.03442824465 vs pasted 0.03442841 (7th-decimal discrepancy) ✓; E/(hδ)=2.0188, E/(hδ²)=58.639, E/(hδ)²=4691.12 — none equals 4673.8912 ✓. Track 1 D/E values DO NOT REPRODUCE under the stated construction (2026-11-03 Dijkstra run, `PRIOR_RUN_2026-11-03.txt`: D=1.52461008, E=1.939520e-03 both stencil variants) — VERIFIED_REPRODUCIBLE not adopted; caveat: Dijkstra details [PARTIAL], an unstated variant cannot be excluded.

## Grade
R6 / Track 2 BLOCKED (specification-integrity blocker). O(h·δ_K) bound NOT ESTABLISHED; O(Kh) residual bound is the strongest derived result. Track 1 PASS graded REPORTED-ONLY (numbers not reproduced). Discrete-to-continuum theorem OPEN. (No gravity-wave claim exists in this conversation to grade.)

## Files in this subdir
`SOURCE_CAPTURE.md`, `check_123_recompute.py`, `RUN_check_2026-11-26.txt`, `PRIOR_RUN_2026-11-03.txt`.

## Provenance
- Source: `~/workspace/copilot-chats/chatgpt-capture/captured/123-testing-gravity-waves.md` (copied here verbatim as `SOURCE_CAPTURE.md`; original unmodified).
- The capture file is a header + fidelity receipt + content summary; **verbatim transcription is PENDING** — the full conversation text is held in the capture task record, not in this file. Everything below grades what the filed capture actually contains.
- Extracted/run/graded 2026-11-26 (inventory group C15, part 1). Staging only — nothing published.
