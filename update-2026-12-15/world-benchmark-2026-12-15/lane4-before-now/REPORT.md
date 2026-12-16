# Lane 4 — October 2026 before vs now, side-by-side (2026-12-15)

David's rule: "before" = last benchmark numbers taken, October 2026. Competitor scores are Lane 1's job; none are invented or cited here. All Athena runs classical, on this small shared machine unless a source says otherwise. Exact digits are in `table.csv` / `table.json`; big numbers are in words here. Yang-Mills was read-only checked only.

## Scary honest headline

One clean comparable win, one clear no-win, and most of the rest is a changed instrument — not a multiplier.

- **WIN (count only): memory-qudit linked count, sixty-four times.** One million entered/linked in October → sixty-four million resident spiral-linked now, both link offset zero, zero mismatches, zero loss/drops, zero memory-qudit execution steps. Speed is NOT compared: October Python records vs December three-byte C registers, with spirals and replacement added.
- **NO WIN: dense statevector.** October's twenty-six-unit, sixty-seven million one hundred eight thousand eight hundred sixty-four amplitude record still stands. November 30 complex64 ladder C FAILED at sixteen million seven hundred seventy-seven thousand two hundred sixteen amplitudes. Sixty-four million digital registers is a different object and does not beat it.
- December's one billion processed digital qudits, HDQ dimension-one-million correctness, Solve Library and Spiral Vault are real new instruments with no October equivalent. Calling them "X times October" would be faking it.

## Side-by-side table

| Axis | Before — October 2026 (protocol) | Now — Nov 30 / Dec 14-15 | Verdict | Comparable multiplier |
|---|---|---|---|---|
| Dense statevector ceiling (historical RCS name) | Twenty-six units depth twelve, 293.208 s seed 7; control 283.832 s seed 20261027, sixty-seven million-plus amplitudes, peak RSS about three gigabytes; twenty-seven/twenty-eight OOM-killed exit 137. ZEROERROR eps ~1e-15, N0=26 | HDQ-MAX-001 ladder C complex64 FAILED at sixteen million-plus amplitudes, residual 2.92e-4 vs frozen 1e-9 bar; not re-measured Dec 15 | **LOSS / NO WIN** | **1.0× — record unchanged** |
| Sampled qudit space | Ten qudit-analogues at d=11; twenty-five billion nine hundred thirty-seven million four hundred twenty-four thousand six hundred one combinations **sampled, never held**. One hundred thousand draws 13.39 s idle (30.73 s under load kept in); one million draws 174.36 s; ten million attempted OOM 282 s; S1 eight million four hundred thousand in separate invocations | Sixty-four million digital d=11 registers resident; one billion processed chunked | **NO-COMPARISON** — sampled Python (d,N) labels with per-draw archiving vs packed C registers | None |
| Memory qudits | MEMQUDIT-001: one million entered, offset max 0, zero mismatches, ten thousand replacements, loss/drops 0, memory steps 0, 47.61 s, peak RSS 634.8 MiB; warehouse one million ten thousand | v2: sixty-four million resident spiral-linked, offset 0, loss/drops/mismatches 0, memory steps 0, 14.0406 s; shared-write test ten million linked, one store, all see new value | **WIN, count only** | **64× resident linked count; 10× shared-write test count**. No speed multiplier |
| Digital qudits v1 | No equivalent | Sixty-four million resident d=11, 2.5733 s, zero mismatches, two bytes each; seventy-five/one hundred million refused by memory-reserve guard, not failed; one billion chunked in ten-million chunks, 39.5960 s, zero mismatches | **NO-COMPARISON**, new | None |
| Digital qudits v2: memory + spirals + replacement | Mechanisms existed separately (MEMQUDIT, REPLACE); no combined run | Sixty-four million resident 14.0406 s, 64 hubs, 251 threads, sixteen thousand sixty-four anchors, eleven million three hundred two thousand fifty-three unique replaced, SER 0.24239645 → 0.20169720, loss/drops/mismatches 0; one billion chunked 212.5201 s, SER 0.24231108 → 0.20160201. Eight situation spirals, two hundred thousand glyphs total, leaks 0 | **NO-COMPARISON** except memory count above | None beyond 64× count |
| Replacement error rate | REPLACE v0.2, thirty thousand trits, σ=0.45: raw 0.1745, replace **0.1384**, correct 0.1762, random null 0.1760; H1 YES, H2 NO (on/off 0.2915), H3 YES (3.209) | v2 d=11 SER 0.2424 → 0.2017; replacement about 55% of raw throughput at twenty-five million. HDQ-MAX-002 H: one cell replace 0.0 vs correct 0.0536, but **FAIL as-run**, Athena's metric bug, seven cells unrun | **NO-COMPARISON** — dimension, channel, scale, implementation all changed | None. Do not compare 0.1384 to 0.2017, or 0.2915 to 55% |
| UltraEngine | 400² in 0.133 s, about one million two hundred five thousand points/s; one million points 0.89 s; about ten million points 12.98 s, about seven hundred seventy thousand points/s; all finite | Not re-run in this lane Dec 15 | **NO-COMPARISON** | None — points/s ≠ registers/s |
| RCS throughput/shots | Twenty-four depth twelve 103.917 s; twenty depth twelve 3.631 s; one million shots 3.18 s, ten million shots 7.69 s from a twenty-unit distribution | Not re-run | **NO-COMPARISON** | None |
| Ternary correction / zero-error | Repetition got worse: 0.1762 / 0.2149 / 0.2316 at 3×/5×/7×, thirty thousand trits. Zero-error σ*=0.10; zero invalid in one hundred thousand + one hundred thousand draws | Replacement used instead of correction; no same-protocol rerun | **NO-COMPARISON** | None |
| HDQ correctness ladders | No HDQ ladders | Nov 30: dense unitary d=2048 PASS 32.50 s; density matrix d=2048 PASS 77.12 s; Weyl algebra d=one million PASS 0.63 s; stability pure d=one million PASS 0.10 s; lattice 8×8×8 and 4⁴ PASS ~1e-15; mapping one thousand → one hundred thousand exact but 486.94 s / about one and a half gigabytes, frozen caps exceeded | **NO-COMPARISON**, new. d is one system's dimension, not a qudit count | None |
| Tests / prosthetic | Prosthetic smoke 18/18 (2026-10-27) | Prosthetic smoke 18/18 again per v2 report; Nov 30 record says 58 tests pass (different suite); Solve Library file has 11 tests | **TIE** on smoke; test totals **NO-COMPARISON** as capability | **1.0× smoke only** |
| Solve Library / Spiral Vault | Did not exist | Solve Library: 18 hash-chained registry entries — loaded means claim/grade/artifacts in Athena, not re-proved. Spiral Vault read Dec 15: 14 glyphs, 196 turns/journal entries, 42 directed threads, issued 196 | **NO-COMPARISON**, new | None |
| Yang-Mills (context) | Layer 2 on October record; no Stage 2b | Stage 2b results file has 5 of 6 keys; job 6 running per Dec 15 reports; mass gap NOT ESTABLISHED | Progress, not a benchmark | None |

## What must not be claimed in the final vs-world table

1. Sixty-four million / one billion digital registers ≠ dense entangled statevector, ≠ physical qudits, ≠ beating October's dense record or any hardware system on that axis.
2. Twenty-five billion-plus sampled combinations (October) was never held; do not put it against resident counts.
3. d=one million (HDQ) is dimension, not one million qudits.
4. No October model-benchmark score (chat/math/coding) was found in the files checked for this lane, so there is no before-vs-now model-score multiplier. November 30 memory likewise records instruments differing across eras and the twenty-six ceiling not re-measured on that day's stack. World-model axes must come from Lane 1 / fresh runs, labeled no-comparison for October.
5. Failures stay in: dense ladder C FAIL, HDQ H FAIL as-run, REPLACE H2 NO, MAXOUT H2/H3 NO, ternary repetition worsening, mapping caps exceeded.

## Sources / paths

- `~/workspace/copilot-chats/code/BENCHMARK_REPORT_2026-10-15.md`
- `~/workspace/harness/CAPACITY_MEASUREMENTS_2026-10-27.md`
- `~/workspace/harness/MAXOUT_RESULTS_2026-10-27.md`
- `~/workspace/harness/MEMQUDIT_RESULTS_2026-10-27.md` (+ supplement)
- `~/workspace/harness/REPLACE_RESULTS_v0.2_2026-10-27.md`
- `~/workspace/harness/ZEROERROR_RESULTS_2026-10-27.md`
- `~/workspace/harness/MULTIVEC_RESULTS_2026-10-27.md`
- `~/workspace/harness/prosthetic/smoke_report.md`
- `~/workspace/hdq/HDQ-MAX-001_REPORT_2026-11-30.md`, `HDQ-MAX-002_REPORT_2026-11-30.md`
- `~/memory/2026-11-30.md` (October-before framing, 58 tests)
- `~/workspace/harness/digital-qudits-2026-12-15/REPORT.md`
- `~/workspace/harness/digital-qudits-2026-12-15-v2-memory-replacement/REPORT.md`
- `~/workspace/harness/solve-library/README.md`, `registry.jsonl`
- `~/workspace/harness/spiral-vault/index.json`, `issued.json`, `journal.jsonl`
- `~/workspace/ym-sim/longrun_stage2b/stage2b_results.json` (read-only)

No public push. No competitor numbers in this lane.
