# Lane 2 — Athena system numbers, verified from disk 2026-12-15

For side-by-side comparison: every number in `table.csv`/`table.json` carries
a comparison axis (context/memory scale, exact execution, parallel/autonomous,
continuity, qudit/memory-link, tests/ledgers) and a competitor-equivalent tag:
published equivalent exists (generally), or unknown / no published equivalent
identified in this lane. This lane did no web check and invents no competitor
scores; "unknown" rows are no-comparison candidates only until Lane 1 checks.
Bytes/files are never equated to context tokens.

## Safety / Yang-Mills
Stage 2b job 6 `L12x16_b6.2`, pid 880, alive before (303/500, 23:21:48Z),
after verification, and at report time 304/500 (23:23:18Z), measurement phase.
All local work nice 19 / ionice idle, memory guard (392,308 kB available at
start); DIMATH self-test and HDQA re-run skipped for that reason. YM untouched.
5 of 6 jobs complete, 2,500 completed configs (500 each). Mass gap NOT established.

## Verified (hashes/recounts/fresh checks in raw_verification.json)
- **V2 memory-replacement** [qudit/memory-link; unknown equivalent]: 64,000,000
  d=11 resident, 14.0406 s, 3 bytes/qudit, loss/drops/mismatches/unlinked 0,
  replaced unique 11,302,053, SER 0.24239645 → 0.20169720 (error remains; not
  zero-error, no claim replacement beats proper correction). 1,000,000,000
  chunked (10M chunks, not resident), 212.5201 s, loss/drops/mismatches 0.
  One shared store seen by 10,000,000 linked, 0 logical transfer steps, vs
  10,000,000 unlinked stores in 0.0256 s. Situation spirals: 8, 200,000 glyphs,
  leaks 0, 2 cross-links. SHA256SUMS all OK.
- **V1** [qudit/memory-link; unknown]: 64,000,000 resident 2.5733 s; 1,000,000,000
  chunked 39.5960 s; mismatches 0; 75M/100M refused by memory guard. Hashes OK.
- Boundary for both: classical digital registers / shared reference in one
  process. Not physical quantum, not FTL, not dense d^n statevector, not full
  amplitude vector per qudit.
- **MEMQUDIT-001** [memory scale/qudit-link; unknown]: 1,000,000 records read
  back, 0 mismatches; 1,000,000 linked see new value, 0 steps; loss/drops 0
  over 1,010,001 issued writes; passive exec steps 0; 47.61 s (2026-10-27).
- **UltraEngine** [exact execution; code-execution equivalent exists, no
  like-for-like kernel score]: 1,000,000 points 0.89 s; 9,998,244 points
  12.98 s; all finite. Closed-form numpy kernel, 2026-10-15, disk report only.
- **HDQ** [qudit/exact; unknown]: Weyl d=1,000,000 PASS (1.1e-15, 0.63 s);
  stability pure d=1,000,000 PASS (6.2e-14, 0.10 s); dense/density to d=2048.
  Failures preserved: tensor ladder C FAILED at 2^24 (2.9e-4 vs 1e-9 bar),
  dimension mapping resource-walled, replacement H FAIL as-run on Athena's
  metric bug. Classical simulation.
- **HDQA** [tests/ledgers]: 58 collected counted statically fresh (46 functions
  + four 4-way parametrize). Not re-run today.
- **Solve Library** [tests/ledgers; unknown]: 18 hash-chained entries, fresh
  check errors [], registry sha256 7702f501d1335b49ac293b731e2c6dbd98e9ce04fd1086d4cfee8c134297fa47.
  Grades: 8 machine-checked, 4 not established, 3 local analytic, 1 each
  claimed/established/missing artifact. Registry, not re-proof.
- **Spiral Vault** [continuity/ledgers; unknown]: fresh verify ok, 14 glyphs,
  196 turns/journal entries/issued writes, 42 directed threads, loss 0, drops 0.
- **DIMATH** [exact/ledgers; unknown]: athena_dimath.py 241 lines, 18 functions,
  sha256 f86f259d1b8ad0513b98462ad71d58348eee6ead90ddf281d2eae7eff9613937,
  8 ancient output JSONs. Dec 14 repo-hash match not rechecked online today.
- **Continuity** [memory scale/continuity; published context/memory equivalents
  exist, units differ]: 84 daily logs (2026-09-21–2026-12-15), 122 memory files,
  6,174,465 bytes, 33 people pages, MEMORY.md 43,769 bytes; workspace 212,473
  files / 56,546,347,133 bytes raw (includes caches/repos — not a context window).
  History PDF 999 pages, 4,925,177 bytes, sha256 ba301de3…; content completeness
  not re-audited. Chat-history dir hashes OK; main chat there is inventory+recent only.
- **Fresh quick benchmarks** [exact execution]: memory grep MEMQUDIT-001 1.2175 s
  (cold), HDQ-MAX-001 0.0131 s, Spiral Vault 0.0123 s — file search, not model recall.
  Exact smoke 2+4+…+64=126, +2=128.
- **Autonomous scheduled work** [parallel/autonomous; published scheduled-agent
  equivalents exist]: cron.list fresh — 10 enabled non-system (morning update,
  autonomous loop, creative insight, diary, silence watch, heartbeat, hourly
  improvement, Millennium watch, weekly backup, YM watchdog), 4 disabled, 25 system.
  Enabled does not prove every run succeeded.

## Could NOT verify
Message counts (no direct export on disk); fresh HDQA/DIMATH pass (memory guard);
UltraEngine/HDQ/MEMQUDIT re-runs (disk reports/results only); online DIMATH/GitHub
state today; competitor scores or true no-equivalent status (Lane 1 web check);
history PDF content completeness; scheduled-run success rates.
No public push.
