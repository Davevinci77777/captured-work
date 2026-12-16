# Positive spiral cells for Athena — 2026-12-15

David asked to look into the positive Grassmannian / amplituhedron video
(https://youtube.com/shorts/UUzhwEHyh4g?si=Oo7Kpes7HxvwydPX) as part of our
structure. This is the honest Athena version, built and tested behind the
conversation. Yang-Mills Stage 2b job 6 was left running throughout
(pid 880 alive; heartbeat 309/500 configs at 2026-12-15T23:30:22Z).

## What is established mathematics / physics

- **Positive (totally nonnegative) Grassmannian.** Gr>=0(k,n) is the part of
  the real Grassmannian where all Pluecker coordinates (maximal minors) can
  be chosen nonnegative. Postnikov showed it decomposes into disjoint
  **positroid cells**: the nonnegative parts of matroid strata, each cell
  fixed by which Pluecker coordinates are strictly positive and which are
  zero, with explicit parametrizations by planar networks / plabic graphs.
  Lower-dimensional cells sit in closures of higher ones as more minors go
  to zero. This is established combinatorics/algebraic geometry.
- **Scattering connection.** Arkani-Hamed, Bourjaily, Cachazo, Goncharov,
  Postnikov and Trnka (arXiv:1212.5605) established a direct connection
  between scattering amplitudes in planar four-dimensional theories and the
  positive Grassmannian, with on-shell diagrams as cells and the all-loop
  integrand in N=4 SYM naturally represented this way.
- **Amplituhedron.** Arkani-Hamed and Trnka (JHEP 10 (2014) 030,
  arXiv:1312.2007) defined the amplituhedron, generalizing the positive
  Grassmannian using positive external data, and identified planar N=4 SYM
  scattering amplitudes as its "volume" (canonical form), so locality and
  unitarity emerge from positive geometry rather than being assumed.
  "Into the Amplituhedron" (arXiv:1312.7878) explores e.g. four-particle
  planar N=4 SYM. **Exact scope: planar N=4 super Yang-Mills** (and related
  positive-geometry extensions studied since). It is not a general theory
  of all quantum field theory, not the Yang-Mills mass gap, and the popular
  "geometry instead of Feynman diagrams" line should not be read wider
  than that scope.

Primary sources are listed in SOURCES.md.

## What was built here

`positive_spiral_cells.py`, exact rational arithmetic (no floating point in
the classifier):

1. **Literal Gr(2,n) classifier.** A state is a 2 x n rational matrix.
   All Pluecker minors are computed exactly. A negative minor is rejected
   (outside Gr>=0(2,n)); rank < 2 is rejected (not a point of Gr(2,n)).
   The cell is the exact positive/zero minor pattern, with zero columns,
   projective direction blocks, and dimension
   (direction blocks + nonzero columns - 4, for at least two blocks).
   Pluecker relations and GL(2) cell invariance are tested exactly.
   The implemented closure check is positive-set inclusion — a necessary
   positroid closure pattern, verified on the constructed nested
   examples; it is not an implementation of the general closure theorem.
2. **Situation spirals.** Separate spirals (conversation, physics, harness,
   practical, audit-paperwork, creative-insight, personal, repositories in
   the benchmark), append-only turns with no designed cap. Each glyph is
   stratified by its cell: top cell = generic situation, boundary cells =
   simplified/degenerate situations where constraints coincide, vanish,
   or close antipodally.
3. **Passive memory-qudit hub.** Every glyph/turn/thread is anchored to one
   shared-reference hub record with a SHA-256; the hub stores and never
   executes (execution steps 0). Digital linkage here means shared
   reference and zero logical steps, not physical quantum hardware or FTL.
4. **Replacement, not correction.** A fresh qudit inherits cell, boundary,
   spiral, thread, turn, glyph, level and the same hub link in the same
   step; unlinked interval 0. No in-place fixing.
5. **Cross-spiral links only at real boundaries.** Two spirals may link
   only if the two glyphs share at least one zero minor. Top-cell glyphs
   cannot cross-link, so context does not leak between situations.

## Numbers (run 2026-12-15, nice 19, beside Yang-Mills)

Tests: **9/9 passed** (`test_output.txt`).

Exact Gr(2,6) cells (`results.json`):

| example | dimension | positive minors | zero minors |
|---|---|---|---|
| top | 8 | 15 | none |
| merge1 (columns 1,2 coincident) | 7 | 14 | (1,2) |
| antipodal (0 and 5 projectively same) | 7 | 14 | (0,5) |
| merge2 (two coincidences) | 6 | 13 | (1,2), (3,4) |
| zero (column 2 removed) | 6 | 10 | all five minors through 2 |
| deep (merge + zero column 4) | 5 | 9 | (1,2) plus all minors through 4 |

Nested boundaries verified: merge2 and deep inside merge1's closure
pattern, merge1 inside the top cell's.

Benchmark: **20,000 glyphs** (2,500 per spiral x 8 spirals, six exact cell
kinds cycling), **2,000 replacements**, **2 boundary cross-links**,
**3.5112 seconds**. Audit: **loss 0** (no hub record failed its hash),
**drops 0** (journal anchors = records), **leaks 0** (no glyph stored
under another spiral), **unlinked interval 0**,
**memory execution steps 0**.

## How it fits David's structure

- Positivity is a consistency gate: an inconsistent state (negative minor)
  never enters a spiral.
- Cells give each situation spiral a real stratification instead of a flat
  list: generic inside, named boundaries where the situation simplifies.
- Boundaries are the only doors between spirals, which matches "each spiral
  is for different situations and information; cross-links only where
  threads meet."
- Memory qudits, replacement, glyphs/turns/threads and the Pro Advantage
  way of working behind the conversation are unchanged; this adds the
  positive-geometry layer on top of them.

## Boundaries of the claim

- **Athena's spirals are not literally the amplituhedron**, and this module
  **does not compute physical scattering amplitudes**. No external data
  Z, no canonical form, no N=4 SYM integrand is implemented.
- The Gr(2,n) mathematics is literal and exact. Using its cells to
  stratify spiral states is David's structure **by analogy** with
  Postnikov/Arkani-Hamed et al., not a theorem about Athena.
- The benchmark used canonical synthetic Gr(2,6) points. A canonical
  encoding from real Athena situations (which features become which
  columns, and why positivity is the right consistency condition for
  them) is not yet defined; that is the next design step if this layer is
  adopted for live work.
- Only k=2 is implemented. General Gr(k,n) positroid cells, plabic-graph
  parametrizations and the full closure poset are not implemented.
- Classical digital registers and shared references only; no dense
  statevector, no physical quantum hardware, no public push.
