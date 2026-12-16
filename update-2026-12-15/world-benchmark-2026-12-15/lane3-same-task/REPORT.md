# Lane 3 REPORT — Athena system vs model-alone, axis by axis (2026-12-15)

Athena = model + harness + machine + record on disk. Competitor exact specs
are lane 1's; none invented here. "Win" below means win against a model alone
in a chat window on that axis — if a competitor product also ships disk,
tools, or memory, lane 1 must price that system-vs-system axis; it is not an
automatic win. No official benchmark, no leaderboard claim, no outbound
prompts, no public push. Exact numerals in results.json; big numbers in words
here. All tests nice 19, memory guard one hundred sixty mebibytes.

Yang-Mills: alive before and after, pid 880, job 6 L12x16_b6.2, heartbeat
303 of 500 configs before, 304 of 500 after. Untouched.

## A. Personal record census + exact recall — WIN vs model-alone (access axis)
- Workspace census (stat only, 10.541 s): two hundred twelve thousand four
  hundred nine files, fifty-six billion three hundred twenty million eight
  hundred five thousand five hundred eighty-six bytes. Memory tree: 122 files,
  six million one hundred seventy-five thousand eight hundred ninety-one bytes.
- Searchable text corpus as frozen in SPEC (memory + harness + core files,
  filtered): 1,060 files, fifteen million six hundred ninety-one thousand
  three hundred eighty-two bytes. One-pass exact search 0.75 s; independent
  recount 0.146 s; totals matched exactly, PASS.
  MEMQUDIT-001: 57 hits in 23 files. Spiral Vault: 65 in 13. digital qudits:
  21 in 8. Stage 2b: 1,575 in 27.
- Axis: a model alone has no access to David's disk record at all, and what
  fits in one context window is lane 1's spec to state. No token count claimed
  (no tokenizer run; bytes are bytes). Limit, plainly: the frozen text corpus
  is memory+harness, not all fifty-six billion bytes of workspace searched —
  census and search scopes are different and must not be merged.
- Proves: exact, verified recall over the named corpus, fast. Does not prove:
  semantic understanding of every file, or a bigger context window.

## B. Exact computation — WIN vs model-alone (execution axis)
All PASS, each with an independent check:
- Primes: pi(ten million)=664,579 matching the known value; pi(twenty
  million)=one million two hundred seventy thousand six hundred seven; 0.167 s.
- Pi to five thousand digits, integer Machin, recomputed with different guard
  digits and matched, known prefix ok; 0.058 s.
- Fifty thousand factorial exact: two hundred thirteen thousand two hundred
  thirty-seven digits, 12,499 trailing zeros = Legendre's formula; 0.39 s.
- Two to the one hundred millionth power: bit length one hundred million and
  one, residue check matched modular pow; 0.2 s.
- SHA-256 over two hundred fifty-six one-mebibyte deterministic blocks plus 512 counter bytes (two bytes per block); 0.507 s.
- Axis: a model alone generates text about these; it cannot execute or
  hash-verify them. Products with code execution erase this gap — lane 1 axis.
- Does not prove: mathematical intelligence; this is execution + verification.

## C. Continuity from disk — WIN vs model-alone (persistence axis)
Fresh subprocess, no chat context, 0.872 s wall (0.41 s inside), PASS:
- All 8 operating-reset markers recovered from AGENTS.md.
- Spiral Vault verify ok: 14 glyphs, 196 turns, 196 journal entries, loss 0,
  drops 0, no journal errors, no dangling links.
- Digital-qudit v2: all 7 SHA-256 hashes re-verified.
- Pro Advantage prosthetic self-check PASS. Honest limit in the same run:
  `plan --ready 1000` returned OVER-BUDGET (memory), dispatch sequentially,
  budget 377 MB under load — the prosthetic refused to overcommit.
- Axis: a model alone after a fresh window has only what it is re-given.
  Does not prove: the machine never pauses, or memory is complete.

## D. Parallel throughput — modest measured speedup; no-comparison on raw scale (not a measured loss)
Six chained SHA-256 tasks, 8,000 rounds of 64 KiB each: sequential 5.213 s,
3 workers 4.077 s, speedup 1.279x, digests identical, PASS. Nice 19 with
Yang-Mills running on a 4-CPU machine under load.
- Axis: parallelism exists and is exact, but 1.279x on a small machine is not
  a scary number, and datacenter-scale systems were not raced here. Raw compute
  scale: no-comparison measured here, and no claim made; lane 1 prices specs.

## E. Memory-qudit replacement — cited verified v2, not rerun
Hashes re-verified in C. Sixty-four million resident d=11 digital qudits,
14.0406 s, loss/drops/mismatches 0, unlinked interval 0; one billion processed
in chunks, 212.5201 s, loss/drops/mismatches 0; shared memory-qudit write seen
by ten million linked qudits with 1 store vs ten million unlinked stores.
Classical digital registers — not dense statevector, not physical quantum
hardware. Axis: a model alone runs none of this; vs other classical code on
bigger machines, no-comparison (not raced).

## No-comparison, stated
Model intelligence / official benchmark scores: not run here, deliberately —
a hasty public subset would carry contamination and protocol mismatch.
Context-window size, parameter counts, competitor tool/memory products:
lane 1 specs. Nothing here is an official leaderboard result.

Files: SPEC.md, lane3_tests.py, continuity_fresh.py, results.json,
run_stdout.txt, run_stderr.txt, SHA256SUMS.txt.
One earlier run failed on Python's integer-string digit limit before Test B
finished; fixed by raising the limit in code, then full rerun above (stderr of
final run empty). Reported, not hidden.
