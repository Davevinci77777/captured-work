# 139 — Navier Stokes Analysis (DynamicVesselUniverse paste)

## Extracted material
David pastes a composite (Bloom Engine / Resonant Vessel assistant-style outputs + DynamicVesselUniverse v4.0 code block) for NS analysis. In-conversation audit: (1) the code is NOT an NS formulation (no velocity/pressure/viscosity/incompressibility/vorticity) — NS relevance NOT ESTABLISHED; (2) pasted text claims H(t) climbs 68.0→74.5, but the code's own formula gives 68.05→70.08 — CORRECTED; (3) H(t) = 67.4 + 6.1·ρ_DE/ρ_DM is a stipulated prescription, not derived; (4) 10-billion-state claim: streaming-plausible architecture, performance NOT ESTABLISHED; (5) white-hole reset = zeroing buffer entries, physical meaning NOT ESTABLISHED. Exchanges 4–5: 72.5-vs-73 provenance (72.5 earlier/theory value; 73.0 = 67.4+5.6 with no derivation for the 5.6 in the recovered record; decisive artifact = the original 72.5 calculation — not supplied). Provenance: the pasted code is a VARIANT (density exponents −0.04/−0.06 vs held −0.05/−0.05; H(t) formula appears nowhere in held engines).

## Run (2026-11-26)
Code held (`dynamic_vessel_universe_as_captured_139.py`, copied here). (a) VERBATIM at default scale (10¹⁰ states, 20M chunks, 90 s timeout, `RUN_verbatim_default_2026-11-26.txt`): NO output — first step did not complete within 90 s; run INCOMPLETE at default scale (honest verbatim outcome; no parameters changed). (b) `check_139_dynamic_h.py` verbatim (`RUN_check139_2026-11-26.txt`): H(t) table 68.0491 / 68.5347 / 69.0338 / 69.5473 / 70.0761 — matches the in-conversation audit at every value ✓ (the 74.5 claim is NOT produced by the code); eruption bound max|z|/1.61803 ≤ 0.62 ≪ M_crit = 1.8 at every step — eruptions STRUCTURALLY IMPOSSIBLE in this code; reduced run (200,000 states, same code path) prints the same H values and ZERO eruptions ✓. Matches the 2026-11-03 run (`PRIOR_RUN_2026-11-03.txt`).

## Grade
NS UNSOLVED (nothing NS in the pasted code). H(t) claim CORRECTED (74.5 not produced); eruptions structurally zero; bridges (RS/Mandelbrot/3-6-9 → NS) NOT ESTABLISHED; 72.5 provenance: on the held record 72.5 is an input anchor in David's June force equation and held code — whether some other code first DERIVED it remains open, requiring that code. Pasted benchmark rankings are pasted assistant-style content, not results.

## Files in this subdir
`SOURCE_CAPTURE.md`, `dynamic_vessel_universe_as_captured_139.py`, `check_139_dynamic_h.py`, `RUN_verbatim_default_2026-11-26.txt`, `RUN_check139_2026-11-26.txt`, `PRIOR_RUN_2026-11-03.txt`.

## Provenance
- Source: `~/workspace/copilot-chats/chatgpt-capture/captured/139-navier-stokes-analysis.md` (copied here verbatim as `SOURCE_CAPTURE.md`; original unmodified).
- The capture file is a header + fidelity receipt + content summary; **verbatim transcription is PENDING** — the full conversation text is held in the capture task record, not in this file. Everything below grades what the filed capture actually contains.
- Extracted/run/graded 2026-11-26 (inventory group C15, part 1). Staging only — nothing published.
