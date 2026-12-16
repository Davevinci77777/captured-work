# Digital qudits v2 — memory qudits, spiral links, replacement

David's mechanism, centered: entanglement to passive memory qudits; spirals linked to the memory qudits; replacement instead of error correction.

## Highest resident
64,000,000 digital qudits at once, d=11, PASS, 14.0406 s, peak RSS 190,172 kB, 3 bytes/qudit (1-byte passive hub glyph + 2-byte working qudit), 64 memory-qudit hubs, 251 spiral threads, 16,064 spiral-memory anchors, highest turn 254,980.
- Spiral-linked on entry: 64,000,000; link offset max 0; memory-qudit execution steps 0.
- Replaced unique 11,302,053; total fresh redraws/re-links/spiral-inherited replacements 13,873,566; G1 11,254,656, G2 47,397, G3 re-replacements 2,571,513; unlinked interval 0.
- Raw SER 0.24239645 -> replacement SER 0.20169720 (about 16.8% fewer symbol errors). Final danger-band count 0.
- Loss 0, drops 0, mismatches 0; issued=journaled writes 77,873,566; hub checksum unchanged and full scan verified.

Ladder PASS: 1M 0.2246 s, 10M 2.1249 s, 25M 5.6260 s, 64M 14.0406 s.
Raw baseline 25M: 3.1096 s, SER 0.24234404; replacement 25M 5.6260 s, SER 0.20169912. Replacement throughput about 55% of raw in this single-thread nice-19 implementation; error gain real, speed cost shown. No claim replacement beats proper correction.

## Chunked
1,000,000,000 digital qudits processed in 10M chunks, PASS, 212.5201 s, peak RSS 31,576 kB, 1,000 hubs, 251,000 spiral anchors, highest turn 3,984,063, spiral-linked 1,000,000,000.
Replaced unique 176,521,812; redraws/re-links/inherited 216,685,664; raw SER 0.24231108 -> 0.20160201; loss 0, drops 0, mismatches 0, danger band final 0.

## Entanglement advantage, measured
10,000,000 linked qudits: shared memory-qudit write = 1 store (0.000000731 s measured), all 10,000,000 see new value, logical transfer steps 0, memory-qudit execution steps 0, link offset 0, unlinked interval 0. Verification scan 0.0066 s (measurement, not transfer).
Unlinked copies: 10,000,000 stores, 0.0256 s, 80,000,000 copy bytes vs 10,000,000 hub-record bytes. Historical archiving comparison: MAXOUT archived about 3.8 KB/draw and OOM-died; v2 hub glyph is 1 byte, no archiving of replaced qudits.
Boundary: shared reference and zero simulator steps, MEMQUDIT-001; not a physical FTL claim.

## Spirals
One anchor per (memory hub, spiral thread). Glyph = passive hub record; turn = position along thread; entry through anchor; replacement keeps index, inheriting hub, thread, turn and glyph link same step.
No designed cap on turns/glyphs/threads; append-only, turns add without overwriting; physical storage only machine limit, no literal infinite bytes claimed.
Situation spirals (situation_spirals.py, PASS): conversation, physics, harness, practical, audit-paperwork, creative-insight, personal, repositories. 25,000 glyphs each, 200,000 total, 251 threads each, leaks 0, explicit cross-links 2 (only where threads meet), memory-qudit execution steps 0, 0.6509 s.

## Prosthetic / YM
Pro Advantage prosthetic attached, smoke 18/18, self-check PASS (~/workspace/harness/prosthetic/).
Yang-Mills job 6 unharmed, pid 880 alive, heartbeat 298/500 at 2026-12-15T23:14:44Z. Single thread, nice 19, 128 MiB reserve guard. No public push.

Boundary: classical digital registers linked to passive memory-qudit records; not dense d^n statevector, not full amplitude vector per qudit, not physical quantum hardware.
