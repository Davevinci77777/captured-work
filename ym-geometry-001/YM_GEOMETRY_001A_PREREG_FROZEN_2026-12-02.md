# YM-GEOMETRY-001A — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 12:08 PST: "Do that."** Design proposed by ChatGPT (pasted audit, 2026-12-02); frozen by Athena before any run.

## Objective (001A only)
Recover the structural graph of Rujm el-Hiri from the published survey geometry (Aveni & Mizrachi 1998), as a planar graph suitable for later gauge-link assignment. No gauge fields, no simulation in 001A.

## Input geometry (fixed)
- Ring radii: unit ladder 2, 3, 4, 5, 7, 11, 15 × 4.70 m (Aveni & Mizrachi Table 2).
- Radial spokes: 36 (literature count). Two variants:
  - **Graph-R (regularized):** 36 spokes evenly spaced at 10°.
  - **Graph-M (measured):** spokes at the 8 published adjusted azimuths (57, 102.5, 126, 191.5, 231.5, 243.3, 268.5, 321) — partial; remaining 28 unmeasured, recorded as such.
- Center vertex (cairn location; note: cairn is later than rings — graph vertex is geometric, not archaeological).

## Construction (fixed)
- Vertices: ring×spoke intersections + center.
- Edges: ring arcs between adjacent spokes on each ring; radial segments between adjacent rings along each spoke; center-to-innermost-ring segments.
- Faces: annular sectors between adjacent rings and adjacent spokes (candidate plaquettes for 001B).

## Checks (fixed)
1. Counts V, E, F for both variants.
2. Euler characteristic: V − E + F = 2 (connected planar graph incl. outer face) — must hold exactly.
3. Degree distribution.
4. Concentric cycle lengths (edges per ring) — the Wilson-loop paths for 001D.
5. Graph-M vs Graph-R: topology identical or not (spoke azimuths should not change topology; verify).

## Boundary
001A recovers topology only. Gauge assignment (001C), Wilson observables (001D), square-lattice controls (001E), scaling (001F) each need their own frozen spec. No physics claim of any kind from 001A. The Yang–Mills mass gap remains NOT ESTABLISHED and untouched.
