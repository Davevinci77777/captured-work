# Digital qudits — result, 2026-12-15

## Highest verified resident number
**64,000,000 digital qudits resident at once**, d=11, PASS, 0 mismatches.
- Total 2.5733 s (init 0.5625, operations+checksum 0.7298, inverse+full verification 1.2810)
- Register array 128,000,000 bytes (2 bytes/qudit); peak RSS 126,676 kB
- Checksum b5948dd4ae3e8d95

Ladder (all PASS, 0 mismatches): 1M 0.0321 s; 10M 0.4112 s; 25M 0.9782 s; 50M 2.0989 s; 64M 2.5733 s.
75M and 100M were REFUSED by the memory guard (would have left less than 128 MiB reserve while Yang-Mills job 6 runs) — refused for safety, not failed.

## Chunked, separate number
**1,000,000,000 digital qudits processed and fully verified** in resident chunks of 10,000,000. PASS, 0 mismatches, 39.5960 s total, peak RSS 21,232 kB. This is processed, not resident at once.

## What each qudit held and did
One packed 16-bit register: level 0-10, phase exponent 0-10, glyphic spiral thread id 0-250. Every qudit got an X-like level shift (thread-dependent), a Z-like phase update, and spiral coupling to the previous qudit on its own thread. Whole array checksummed, then all operations exactly inverted and every register compared with its regenerated initial state.

## Safety
Single thread, nice 19, 128 MiB reserve guard, separate process per rung. Yang-Mills Stage 2b job 6 (pid 880) alive before, during, and after; heartbeat 290/500, RSS intact.

## Honest boundary
These are classical digital registers: a level plus phase exponent plus thread, not a full amplitude vector per qudit, not a dense d^n entangled statevector, and not physical quantum hardware. Today's resident ceiling was set by free RAM on a busy small machine plus the safety reserve, not by the design: at 2 bytes each, every free gigabyte holds about five hundred million resident. No public push.
