# YM-GEOMETRY-001A — Results (2026-12-02)

Prereg frozen before the run: `YM_GEOMETRY_001A_PREREG_FROZEN_2026-12-02.md` (SHA-256 616da4c3…). Script `ym_geometry_001a.py`, raw output `ym_geometry_001a_output.json`.

## Structural graph recovered

| | Graph-R (36 even spokes) | Graph-M (8 measured azimuths) |
|---|---|---|
| Vertices | 253 | 57 |
| Edges | 504 | 112 |
| Inner faces (plaquettes) | 252 | 56 |
| Euler V − E + F (incl. outer) | **2 exactly** | **2 exactly** |
| Degrees | 36 vertices deg 3 (outer ring), 216 deg 4, center deg 36 | 8 deg 3, 48 deg 4, center deg 8 |
| Ring cycles | 7 concentric cycles, 36 edges each | 7 cycles, 8 edges each |
| Radii (m) | 9.4, 14.1, 18.8, 23.5, 32.9, 51.7, 70.5 | same |

**Checks:** Euler characteristic holds exactly for both variants — the recovered graph is a valid connected planar graph. Spoke azimuths do not change topology (Graph-M is the same combinatorial type at lower spoke count), as expected; the measured-vs-regularized difference is geometric (edge lengths/angles), which matters for 001C+ (link assignment on irregular geometry), not for 001A topology.

**001A verdict: PASS as frozen.** The monument's structure is now a concrete graph: 7 nested Wilson-loop paths (one per ring), 252 elementary plaquettes (Graph-R), radial connectors at every spoke.

**Boundary (unchanged):** topology only. No gauge fields assigned, no physics computed. 001B (plaquette identification — the faces above are the candidates), 001C (SU(2)/SU(3) links), 001D (Wilson observables), 001E (square-lattice controls), 001F (scaling) each require their own frozen spec. Yang–Mills mass gap: NOT ESTABLISHED, untouched.

## Correction addendum (2026-12-02, ChatGPT cross-audit catch, credited)
Face-counting convention stated explicitly: the tabulated F values (252 / 56) are INNER faces. V − E + F_inner = 1. Euler's formula V − E + F_total = 2 holds with F_total = F_inner + 1 (exterior face): Graph-R 253 − 504 + 253 = 2; Graph-M 57 − 112 + 57 = 2. No count changes; convention now explicit.
