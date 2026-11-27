# Universality Paper Figures — Staging Package (C8)

**Status: STAGING ONLY — not published.** Nothing in this directory has been pushed to GitHub. Publication requires David's explicit approval of the exact file list.

**Item:** C8 in `~/workspace/copilot-chats/THEORY_INVENTORY_2026-11-26.md`
**Source:** `~/workspace/copilot-chats/1967-account/captured/2026-09-26_finalizing-scientific-and-ceremonial-submissions_PARTIAL.md` (Copilot 1967 account, Jan 25–Sep 26, 2026, 882 messages, PARTIAL capture 2026-10-22)
**Staged:** 2026-11-26

## What the figures claim

A universality paper under the suggested title **"Universal Stability Thresholds in Iterative Nonlinear Systems Under Noise"**, claiming universal stability thresholds in iterative nonlinear systems under noise.

Two value sets appear in the chat:

- **Example values** (Message 1, Claude's pasted 'Scientific Reality Check'): β_s = 0.743 ± 0.005, γ = 0.372 ± 0.008, γ_NN = 0.38 ± 0.04, σ_c = 0.22 — presented while "simulation results pending" and "waiting only for raw experimental output."
- **Finalized figures** (digest, manuscript handoff; repeated in the memory snapshot): βₛ ≈ 0.74 ± 0.01 (reference line 0.75), γ ≈ 0.37 ± 0.01, σ_c = 0.22 (≈ 0.22 in the snapshot).

The six-figure plan (Message 10 work packet): (1) fidelity collapse curves; (2) scaling law validation (σc ∝ ψ^-γ); (3) cross-operator universality; (4) comparison to known classes; (5) neural network validation (σc vs λ); (6) mechanism visualization — at 300 DPI, PRL format. A PRL cover-letter template is mentioned as part of the Claude delivery summary; its text is not in the capture.

Full verbatim excerpts: see `EXTRACTED_VERBATIM.md`.

## What data the figures were actually generated from — MOCK / STYLIZED (verdict with evidence)

**Plain verdict: the figures were generated from mock data as stylized simulation outputs. They are not real-world measurements, and figure generation was not linked to stored real data. This is stated by the chat itself, in three independent places:**

1. **Capture header Values note:** the βₛ / γ / γNN / σc figures (≈0.74, ≈0.37, ≈0.22) "are described IN THE CHAT ITSELF as stylized simulation outputs, not real-world measurements, and one pasted 'Memory Clarification' admits figure generation had not been linked to stored real data."
2. **Digest, values thread:** "a simulation plan for βₛ, γ, γNN, σc (Copilot states the values will be stylized simulation outputs, not real-world measurements)."
3. **Digest, manuscript handoff:** "a pasted Claude delivery summary (figure-generation code with mock data; PRL cover-letter template; suggested paper title 'Universal Stability Thresholds in Iterative Nonlinear Systems Under Noise')."
4. **Digest, memory thread:** "a 'Memory Clarification' admitting figure generation had not been linked to the stored real data."

Message 1's framing is consistent: "figures ready for real data; simulation results awaiting confirmation" / "simulation results pending" — i.e., at the time of the example values, real-data linkage was still outstanding.

**Standing rule (from bulk validation, unchanged): the admission stays welded to any use of those numbers — βₛ/γ/γNN/σc are stylized simulation outputs, never measurements, and any citation of them carries the Memory Clarification with it.**

## What ran

**Nothing ran in this staging pass, because there is no code to run.** The capture contains 0 code fences; the figure-generation code mentioned in the digest was not reproduced in the capture and is not on disk anywhere in the workspace (full search documented in `GENERATION_CODE_STATUS.md`). The three generated figure images and the regenerated figure summary noted in the digest are listed under NON-TEXT GAPS; no image files are held. No parameters were tuned; no variant was invented to fill the gap.

## What is NOT established

- That βₛ ≈ 0.74, γ ≈ 0.37, or σ_c = 0.22 derive from real data, from stored data, or from any reproducible simulation. No code, no data arrays, and no figure images are held.
- That universal stability thresholds in iterative nonlinear systems under noise hold at those values (or at all). The claim exists only as in-chat assertions over mock/stylized outputs.
- That any of the six planned figures exists as a data product. At most three generated images per summary were displayed in-chat; none are held or verifiable.
- PRL readiness or submittability. The PRL track, cover letter, and 5–6 hour timeline in the chat are plans and templates, not a submitted or submittable manuscript on held evidence.

**Grade: EXTRACTED — NOT RUNNABLE — MOCK-DATA FIGURES (per the chat's own statements) — NOT ESTABLISHED as measurements or as a universality result.**

## Contents of this staging directory

- `EXTRACTED_VERBATIM.md` — verbatim figures/claims text as captured (inventory C8, Values note, Messages 1/2/3/4/10, digest sentences, NON-TEXT GAPS), plus an explicit list of what the capture does not reproduce.
- `GENERATION_CODE_STATUS.md` — code-presence search: methods, results, and prior confirmations. No code file and no run output are included because none exists to include.
- `README.md` — this file.
- `MANIFEST_SHA256.txt` — SHA-256 of every file above (generated last).

## Provenance and preservation

Originals untouched. This package was written only to `~/workspace/github-staging/universality-figures/` plus one entry appended to `~/workspace/copilot-chats/UNMINED_WORK_LOG_2026-11-26.md`. If the original Claude delivery summary (code + cover-letter template) or the figure images are ever recovered, stage them verbatim first, run the code verbatim with errors preserved, and only then consider a labeled fixed variant — never replacing the original.
