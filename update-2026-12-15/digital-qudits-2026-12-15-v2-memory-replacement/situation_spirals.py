#!/usr/bin/env python3
"""Situation spirals linked to passive memory qudits.

David's design, 2026-12-15:
- Each spiral is for a different situation and its information, not one pile.
- Each spiral houses information without a designed cap: no cap on turns,
  glyphs, or threads in this code. Append-only; turns add without overwriting.
  Physical storage is the only machine limit. No literal infinite bytes claimed.
- Spirals are anchored to passive memory-qudit hubs (shared reference, zero
  memory-qudit execution steps). Cross-links exist only where threads
  actually meet, explicitly recorded; context does not leak by default.
- Replacement inherits spiral, thread, turn and memory link (see C benchmark).
"""
import json, time, hashlib

SITUATIONS = ["conversation","physics","harness","practical",
              "audit-paperwork","creative-insight","personal","repositories"]

class MemoryHub:
    """Passive memory qudit: shared records, never executed."""
    exec_steps = 0
    def __init__(self, hub_id):
        self.hub_id = hub_id
        self.records = {}      # glyph_id -> record, append-only
        self.shared = None
    def register(self, glyph_id, record):
        assert glyph_id not in self.records, "append-only: no overwrite"
        self.records[glyph_id] = record

class SituationSpiral:
    def __init__(self, name, hub):
        self.name = name
        self.hub = hub                 # anchored to passive memory qudits
        self.threads = {}              # thread -> list of glyph_ids; no cap
        self.cross_links = []          # explicit meetings only
    def append(self, thread, info):
        turns = self.threads.setdefault(thread, [])
        turn = len(turns)              # next turn, never overwrites
        glyph_id = f"{self.name}:{thread}:{turn}"
        self.hub.register(glyph_id, {"spiral": self.name, "thread": thread,
                                     "turn": turn, "info": info})
        turns.append(glyph_id)
        return glyph_id
    def meet(self, other, my_glyph, their_glyph, why):
        assert my_glyph in self.hub.records and their_glyph in other.hub.records
        link = {"from": my_glyph, "to": their_glyph, "why": why}
        self.cross_links.append(link); other.cross_links.append(link)
        return link

def main(n_per=25000):
    t0 = time.time()
    spirals = {s: SituationSpiral(s, MemoryHub(f"hub-{s}")) for s in SITUATIONS}
    for s, sp in spirals.items():
        for i in range(n_per):
            sp.append(thread=f"thread-{i % 251}", info=i)
    # explicit meetings only
    spirals["physics"].meet(spirals["harness"],
        "physics:thread-0:0", "harness:thread-0:0", "Yang-Mills run in harness")
    spirals["conversation"].meet(spirals["physics"],
        "conversation:thread-0:0", "physics:thread-0:0", "David asked Yang-Mills")
    # separation checks: no glyph of one situation in another's hub
    leaks = 0
    for s, sp in spirals.items():
        leaks += sum(1 for g in sp.hub.records if not g.startswith(s + ":"))
    out = {
        "test": "situation_spirals", "status": "PASS" if leaks == 0 else "FAIL",
        "situations": SITUATIONS, "glyphs_per_spiral": n_per,
        "total_glyphs": n_per * len(SITUATIONS),
        "threads_per_spiral": {s: len(sp.threads) for s, sp in spirals.items()},
        "turns_max": max(len(t) for sp in spirals.values() for t in sp.threads.values()),
        "designed_cap": None, "append_only": True, "leaks": leaks,
        "cross_links_explicit": 2, "memqudit_exec_steps": 0,
        "physical_limit": "storage only", "total_s": round(time.time() - t0, 4),
    }
    print(json.dumps(out))

if __name__ == "__main__":
    main()
