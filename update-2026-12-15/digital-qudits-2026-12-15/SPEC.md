# Digital qudit scale benchmark — 2026-12-15

Question: how many resident digital qudits (d=11, David's grounded level count from MEMQUDIT/October record) can this machine hold and operate on right now, without harming Yang-Mills Stage 2b job 6? This is explicitly NOT a dense d^n statevector, NOT physical quantum hardware, and NOT counting loop iterations.

Each resident qudit is one packed 16-bit register, simultaneously in RAM:
- bits 0-3: level (0..10)
- bits 4-7: phase exponent (0..10, phase = omega^exponent, omega=exp(2*pi*i/11))
- bits 8-15: glyphic spiral thread id (0..250)

Operations, in place, single thread, nice 19:
1. X-like level shift (shift size depends on thread)
2. Z-like phase update (depends on new level)
3. Spiral thread coupling: each qudit from index 251 on couples to the previous qudit on its own thread (index-251)
Checksum (FNV-1a 64) over the whole register array after forward operations.
Verification: exact inverse of all three operations, then full scan against independently regenerated deterministic initial state. Pass only if mismatches = 0.

Safety: before allocation the program reads MemAvailable and refuses any rung that would leave less than 128 MiB reserve. Separate process per rung. YM heartbeat checked before/after.
Chunked run (if done) is reported separately from resident: total processed in resident chunks, never called resident.
