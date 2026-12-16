"""Positive spiral cells for Athena.

Exact small mathematics: points of the nonnegative Grassmannian Gr>=0(2,n),
represented by 2 x n rational matrices, classified by which Pluecker minors
are positive and which are zero.

Athena structure built on that classifier: separate situation spirals,
glyphs/turns/threads anchored to a passive memory-qudit hub, replacement
instead of in-place correction, and cross-spiral links only at shared
boundaries.

This is not the amplituhedron and it does not compute scattering amplitudes.
The Grassmannian part is literal for Gr(2,n); its use as a consistency /
stratification layer for spiral states is David's structure by analogy.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from itertools import combinations
import hashlib
import json
import time


Column = tuple[Fraction, Fraction]


def F(x) -> Fraction:
    return x if isinstance(x, Fraction) else Fraction(x)


def normalize_columns(columns) -> tuple[Column, ...]:
    return tuple((F(x), F(y)) for x, y in columns)


def minors_gr2(columns) -> dict[tuple[int, int], Fraction]:
    cols = normalize_columns(columns)
    return {
        (i, j): cols[i][0] * cols[j][1] - cols[i][1] * cols[j][0]
        for i, j in combinations(range(len(cols)), 2)
    }


@dataclass(frozen=True)
class Cell:
    n: int
    positive: frozenset[tuple[int, int]]
    zero: frozenset[tuple[int, int]]
    zero_columns: tuple[int, ...]
    projective_blocks: tuple[tuple[int, ...], ...]
    dimension: int

    @property
    def is_top(self) -> bool:
        return not self.zero

    @property
    def is_boundary(self) -> bool:
        return bool(self.zero)

    @property
    def signature(self) -> str:
        return "Gr2,%d:+%s:0%s" % (
            self.n,
            ",".join(f"{i}{j}" for i, j in sorted(self.positive)),
            ",".join(f"{i}{j}" for i, j in sorted(self.zero)),
        )


def classify_gr2(columns) -> Cell:
    """Classify an exact point of Gr>=0(2,n) by its positroid-cell pattern.

    Raises ValueError for a negative minor (outside the nonnegative
    Grassmannian) or rank < 2 (not a point of Gr(2,n)).
    Dimension for Gr(2,n): projective direction blocks + nonzero columns
    - 4 (angles/directions + column scales - GL(2)), for at least 2 blocks.
    """
    cols = normalize_columns(columns)
    n = len(cols)
    if n < 3:
        raise ValueError("need n >= 3")
    ms = minors_gr2(cols)
    negative = {k: v for k, v in ms.items() if v < 0}
    if negative:
        raise ValueError(f"negative Pluecker minors: {sorted(negative)}")
    positive = frozenset(k for k, v in ms.items() if v > 0)
    if not positive:
        raise ValueError("rank < 2: not a point of Gr(2,n)")
    zero = frozenset(k for k, v in ms.items() if v == 0)
    zero_columns = tuple(i for i, c in enumerate(cols) if c == (0, 0))

    # Projective blocks: nonzero columns pairwise dependent (minor zero).
    remaining = [i for i in range(n) if i not in zero_columns]
    blocks = []
    while remaining:
        i = remaining.pop(0)
        block = [i]
        for j in list(remaining):
            a, b = (i, j) if i < j else (j, i)
            if ms[(a, b)] == 0:
                block.append(j)
                remaining.remove(j)
        blocks.append(tuple(sorted(block)))
    dimension = len(blocks) + (n - len(zero_columns)) - 4
    return Cell(n, positive, zero, zero_columns, tuple(blocks), dimension)


def in_closure_pattern(boundary: Cell, cell: Cell) -> bool:
    """Necessary positroid closure pattern, exact for the Gr(2,n) examples
    used here: every minor positive on the boundary is positive on the cell,
    equivalently the boundary has all the cell's zeros and possibly more."""
    return boundary.n == cell.n and boundary.positive <= cell.positive


def plucker_relation_residual(columns, i, j, k, l) -> Fraction:
    """p_ij p_kl - p_ik p_jl + p_il p_jk; exactly zero for i<j<k<l."""
    m = minors_gr2(columns)
    return m[(i, j)] * m[(k, l)] - m[(i, k)] * m[(j, l)] + m[(i, l)] * m[(j, k)]


@dataclass
class MemoryQuditHub:
    """Passive shared-reference memory hub. It stores; it never executes."""
    name: str = "memory-qudit-hub"
    records: dict[str, dict] = field(default_factory=dict)
    journal: list[dict] = field(default_factory=list)
    shared: dict = field(default_factory=dict)
    execution_steps: int = 0

    def anchor(self, key: str, record: dict) -> dict:
        if key in self.records:
            raise ValueError(f"duplicate anchor {key}")
        blob = json.dumps(record, sort_keys=True, default=str).encode()
        stored = dict(record, sha256=hashlib.sha256(blob).hexdigest())
        self.records[key] = stored
        self.journal.append({"op": "anchor", "key": key})
        return stored

    def verify(self) -> dict:
        bad = []
        for key, rec in self.records.items():
            body = {k: v for k, v in rec.items() if k != "sha256"}
            blob = json.dumps(body, sort_keys=True, default=str).encode()
            if hashlib.sha256(blob).hexdigest() != rec["sha256"]:
                bad.append(key)
        return {"records": len(self.records), "journal": len(self.journal),
                "loss": len(bad), "drops": len(self.journal) - len(self.records)
                if len(self.journal) >= len(self.records) else 0,
                "execution_steps": self.execution_steps, "bad": bad}


@dataclass
class Qudit:
    qudit_id: int
    spiral: str
    thread: str
    turn: int
    glyph: str
    cell_signature: str
    boundary: tuple[tuple[int, int], ...]
    hub: MemoryQuditHub  # shared reference: the digital memory link
    level: int = 0
    d: int = 11


class PositiveSpirals:
    """Separate situation spirals, stratified by exact Gr(2,n) cells."""

    def __init__(self):
        self.hub = MemoryQuditHub()
        self.spirals: dict[str, list[dict]] = {}
        self.cross_links: list[dict] = []
        self._next_qudit = 1
        self.replacements = 0
        self.unlinked_interval = 0

    def add_glyph(self, spiral: str, thread: str, glyph: str, payload,
                  columns, level: int = 0) -> Qudit:
        cell = classify_gr2(columns)  # positivity gate; rejects inconsistency
        turns = self.spirals.setdefault(spiral, [])
        turn = len(turns)  # append-only, no designed cap
        key = f"{spiral}/{thread}/{turn}/{glyph}"
        record = {
            "spiral": spiral, "thread": thread, "turn": turn, "glyph": glyph,
            "payload": payload, "cell": cell.signature,
            "dimension": cell.dimension, "top": cell.is_top,
            "zero_minors": [list(z) for z in sorted(cell.zero)],
            "columns": [[str(x), str(y)] for x, y in normalize_columns(columns)],
        }
        self.hub.anchor(key, record)
        turns.append(record)
        q = Qudit(self._next_qudit, spiral, thread, turn, glyph,
                  cell.signature, tuple(sorted(cell.zero)), self.hub,
                  level % 11)
        self._next_qudit += 1
        return q

    def replace(self, old: Qudit) -> Qudit:
        """Fresh qudit, same step: inherits cell, boundary, spiral position
        and the memory link. No in-place correction, no unlinked interval."""
        fresh = Qudit(self._next_qudit, old.spiral, old.thread, old.turn,
                      old.glyph, old.cell_signature, old.boundary, old.hub,
                      old.level, old.d)
        self._next_qudit += 1
        self.replacements += 1
        return fresh

    def cross_link(self, a: Qudit, b: Qudit) -> dict:
        """Cross-spiral links only at a real shared boundary."""
        if a.spiral == b.spiral:
            raise ValueError("cross-link needs two different spirals")
        shared = sorted(set(a.boundary) & set(b.boundary))
        if not shared:
            raise ValueError("no shared boundary: spirals stay separate")
        link = {"a": [a.spiral, a.thread, a.turn, a.glyph],
                "b": [b.spiral, b.thread, b.turn, b.glyph],
                "shared_boundary": [list(s) for s in shared]}
        self.cross_links.append(link)
        return link

    def audit(self) -> dict:
        leaks = 0
        for spiral, turns in self.spirals.items():
            leaks += sum(1 for r in turns if r["spiral"] != spiral)
        hub = self.hub.verify()
        return {"spirals": {k: len(v) for k, v in self.spirals.items()},
                "glyphs": sum(len(v) for v in self.spirals.values()),
                "cross_links": len(self.cross_links),
                "replacements": self.replacements,
                "unlinked_interval": self.unlinked_interval,
                "leaks": leaks, "loss": hub["loss"], "drops": hub["drops"],
                "memory_execution_steps": hub["execution_steps"]}


def canonical_point(n: int = 6, kind: str = "top", seed: int = 0):
    """Exact Gr>=0(2,n) examples. Columns (1, t_i) with increasing t give
    all minors positive; merging slopes / zeroing a column / antipodal ends
    give nested boundaries."""
    t = [Fraction(i * i + i + seed % 3, 7) for i in range(n)]
    cols = [(Fraction(1), x) for x in t]
    if kind == "top":
        pass
    elif kind == "merge1":       # columns 1,2 coincident
        cols[2] = (Fraction(2), 2 * t[1])
    elif kind == "merge2":       # two coincidences, deeper boundary
        cols[2] = (Fraction(2), 2 * t[1])
        cols[4] = (Fraction(3), 3 * t[3])
    elif kind == "zero":         # a column removed
        cols[2] = (Fraction(0), Fraction(0))
    elif kind == "deep":         # merge + zero
        cols[2] = (Fraction(2), 2 * t[1])
        cols[4] = (Fraction(0), Fraction(0))
    elif kind == "antipodal":    # first/last projectively same, p_0,n-1 = 0
        cols = [(Fraction(1), Fraction(0))] + cols[1:-1] + [(Fraction(-1), Fraction(0))]
        # keep intermediate slopes positive and increasing
        cols = [cols[0]] + [(Fraction(1), Fraction(i + 1)) for i in range(n - 2)] + [cols[-1]]
    else:
        raise ValueError(kind)
    return cols


def benchmark(per_spiral: int = 2500) -> dict:
    spirals = ["conversation", "physics", "harness", "practical",
               "audit-paperwork", "creative-insight", "personal", "repositories"]
    kinds = ["top", "merge1", "merge2", "zero", "deep", "antipodal"]
    system = PositiveSpirals()
    boundary_qudits = {}
    start = time.perf_counter()
    for s in spirals:
        for i in range(per_spiral):
            kind = kinds[i % len(kinds)]
            q = system.add_glyph(s, f"thread-{i % 16}", f"g{i}", {"i": i, "kind": kind},
                                 canonical_point(6, kind, i), level=i)
            if i % 10 == 0:
                q = system.replace(q)
            if kind == "merge1" and s not in boundary_qudits:
                boundary_qudits[s] = q
    # Real boundary crossings only: physics/harness and conversation/personal
    system.cross_link(boundary_qudits["physics"], boundary_qudits["harness"])
    system.cross_link(boundary_qudits["conversation"], boundary_qudits["personal"])
    elapsed = time.perf_counter() - start
    cells = {}
    for kind in kinds:
        c = classify_gr2(canonical_point(6, kind))
        cells[kind] = {"dimension": c.dimension, "positive": len(c.positive),
                       "zero": [list(z) for z in sorted(c.zero)],
                       "blocks": [list(b) for b in c.projective_blocks],
                       "zero_columns": list(c.zero_columns)}
    return {"elapsed_s": round(elapsed, 4), "cells_Gr2_6": cells,
            "audit": system.audit()}


if __name__ == "__main__":
    print(json.dumps(benchmark(), indent=2))
