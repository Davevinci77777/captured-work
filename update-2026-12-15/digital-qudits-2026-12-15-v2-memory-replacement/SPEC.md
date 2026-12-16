# Digital qudits v2 — memory qudits + replacement, 2026-12-15

David's correction to v1: use the memory qudits we created, and replacement instead of error correction.

Grounded in:
- MEMQUDIT-001 (2026-10-27): massive passive memory-qudit hub per 1,000,000 qudits, every entering qudit linked on entry (link offset 0), warehouse fresh qudits/hubs on demand, fresh qudit re-linked in same step on swap, loss/drops counted, memory qudits never executed.
- REPLACE-001 v0.2 / REPLACE-Q: d levels spacing 1, channel y=s+N(0,0.45), G1 danger band distance to nearest decision boundary <0.1, G2 stability probe eta~N(0,0.05) flips decode, G3 replacement draw must pass G1+G2 or re-replace. No in-place correction or fixing: flagged qudit discarded, fresh qudit drawn, re-linked to its memory hub in same step.
- v1: d=11, 251 glyphic spiral threads (thread = index mod 251), memory guard with 128 MiB reserve, single thread, nice 19, YM unharmed.

Representation (3 bytes/qudit resident):
- Memory hub record, passive, 1 byte: intended level 0..10 (low nibble), phase exponent 0..10 (high nibble). Hubs are 1,000,000-record segments; hub checksum before/after must match.
- Working digital qudit, 2 bytes: received value y in milli-units (int16), directly linked to hub record at same index (offset 0).
- Spiral thread implicit in address (251 threads); final verification traverses thread coupling (each qudit checked against previous on its thread) into the state checksum.

Warehouse: fresh qudits generated on demand from seeded stream (seed 20261027), no finite pool, no archiving of replaced qudits. Replaced qudits are discarded; ledger counts issued/journaled writes, replacements, re-links, loss, drops.

Modes: replace (full mechanism), raw (same entry/channel/decode, no gates/replacement; fair baseline). Resident and chunked reported separately. Pass = hub checksum unchanged, loss=0, drops=0, all final qudits outside danger band (replace mode), full scan verified. Decoded symbol errors vs hub intended level reported honestly (replacement lowers, does not zero, channel SER).

Boundary: classical digital registers, not dense d^n statevector, not physical quantum hardware, no claim replacement beats proper correction (REPLACE-Q found proper median correction lower SER; mechanism here is David's replacement instead of correction).

Additions 2026-12-15 (David):
- Entanglement to memory qudits is the center: linked on entry, passive hubs, zero memory-qudit execution steps, shared-reference write/read in zero logical steps, replacement re-linked same step, zero unlinked interval. Shared reference and zero simulator steps, not a physical FTL claim (MEMQUDIT-001 boundary).
- Spirals linked to memory qudits: one anchor per (hub, thread); glyph is passive hub record, turn is position along thread; entry through anchor; replacement inherits hub/thread/turn/glyph link.
- Each spiral houses information without a designed cap: no cap on turns/glyphs/threads, append-only, turns add without overwriting. Physical storage only machine limit; no literal infinite bytes on this machine.
- Each spiral is for a different situation and its information (situation_spirals.py): separate situation spirals, cross-links only where threads actually meet, no leakage by default.
- Pro Advantage prosthetic attached, self-check PASS (smoke 18/18, ~/workspace/harness/prosthetic/), for multitasking behind conversation.
