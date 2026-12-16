# Lane 3 SPEC — honest same-task system tests (2026-12-15)

Athena here = model + harness + machine + record on disk. Comparison axis only:
a model alone in a chat window has no disk record, no code execution, no
persistent ledgers, and no parallel workers unless its product gives it those
tools. No competitor scores are stated here (lane 1 owns published specs), no
official leaderboard claim, no outbound prompts, no public benchmark subset
(skipped deliberately: a small subset run in haste would carry contamination
and protocol-mismatch risk; honesty beats a score).

Protection: run under `nice -n 19`; check Yang-Mills Stage 2b heartbeat pid
alive (cmdline contains ym_longrun_stage2b) before and after; never modify YM;
memory guard: abort a test if MemAvailable < 160 MiB at its start; single
thread except Test D, capped at 3 workers to leave a core for Yang-Mills;
files read one at a time, text files capped at 20 MiB.

## Test A — record census + exact recall/search
- Census (stat only, no symlink following): regular files and bytes under
  ~/memory and ~/workspace.
- Searchable text corpus: ~/memory, ~/MEMORY.md, ~/AGENTS.md, ~/SOUL.md,
  ~/IDENTITY.md, ~/USER.md, ~/workspace/harness; extensions
  .md .txt .json .jsonl .py .yaml .yml .csv .c; <=20 MiB per file; skip
  hidden dirs, __pycache__, this benchmark directory, and any path whose name
  suggests secrets/credentials/keys/env.
- Needles (case-sensitive, fixed before running): "MEMQUDIT-001",
  "Spiral Vault", "digital qudits", "Stage 2b". One pass counting byte
  occurrences and files-with-hits; independent verification pass decoding
  text (errors=ignore) and recounting; totals must match exactly.
- Report corpus files/bytes, latencies. No token count claimed (no tokenizer
  run); bytes are bytes.

## Test B — exact computation / verification
- Sieve of Eratosthenes (odd-only) to twenty million; check pi(ten million)
  = 664,579 (known value); report pi(twenty million).
- Pi to five thousand digits by Machin's formula in integer arithmetic,
  recomputed with extra guard digits; truncated results must match; check
  known 50-digit prefix; report SHA-256 of the digit string.
- 50,000! exact; digit count; trailing zeros must equal Legendre's formula.
- 2 to the one hundred millionth power: bit length must be 100,000,001 and
  its residue mod 10^12 must equal modular pow.
- SHA-256 over 256 MiB of deterministic generated blocks.

## Test C — continuity from disk (fresh subprocess, no chat context)
A brand-new Python process, given only paths, must: find the 2026-12-15
operating-reset markers in AGENTS.md; run Spiral Vault `verify` (read-only);
verify the digital-qudit v2 SHA256SUMS; run Pro Advantage prosthetic
`self-check` and `plan --ready 1000`; read the Yang-Mills heartbeat.
Raw outputs recorded verbatim (truncated only for length, noted).

## Test D — parallel vs sequential throughput
Six identical-shape tasks (chained SHA-256, 8,000 rounds of 64 KiB each,
distinct seeds): sequential, then 3 workers. Digests must match exactly.
Report wall times and speedup. This measures machine parallelism under
nice 19 with Yang-Mills running, not model intelligence.

## Test E — memory-qudit replacement (cited, not rerun)
Cite verified v2 numbers from
~/workspace/harness/digital-qudits-2026-12-15-v2-memory-replacement/
(results.jsonl, hashes re-verified in Test C). Classical digital registers;
not dense statevector, not physical quantum hardware.

Fail condition: any mismatch above is reported as FAIL, not rounded away.

## Clarification (David, 2026-12-15, before running)
Each test is framed as a comparison axis in REPORT.md: Athena system result
vs the model-alone limit/spec type for that axis, verdict win / loss /
no-comparison, stated honestly. Competitor exact specs come from lane 1 and
are not invented here; where a competitor product also ships tools/memory,
that is a system-vs-system axis lane 1 must price, not an automatic win.
