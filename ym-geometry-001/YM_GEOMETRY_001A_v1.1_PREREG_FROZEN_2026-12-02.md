# YM-GEOMETRY-001A v1.1 — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's stricter 001A specification adopted at his relay.** Supersedes v1.0 (`YM_GEOMETRY_001A_PREREG_FROZEN_2026-12-02.md`, preserved unchanged) for the governing record. v1.0's Graph-R used evenly-spaced spokes (invented coordinates under this spec) and Graph-M assumed spoke–ring connections; v1.1 removes both.

## Mandatory controls (from the adopted spec)
- No invented coordinates to fill gaps.
- The 3D render is not survey data.
- Uncertain/missing connections recorded as UNRESOLVED, never drawn.
- Present-day orientations recorded separately from reconstructed ancient orientations (this run: present-day only; ancient reconstruction NOT attempted).
- Input dataset, code, output hashed.
- SIM-001, SIM-002, and the mass-gap record untouched.

## Input dataset (fixed; provenance per datum)
Source: Aveni & Mizrachi 1998, J. Field Archaeology 25:475–496, via archive.org OCR text (extraction: OCR read; azimuths cross-checked against Polcaro & Polcaro 2009 where overlapping).
- Ring radii (Table 2): 70.6, 51.5, 32.4, 23.6, 19.1, 14.8, 9.7 m (unit multiples 15, 11, 7, 5, 4, 3, 2 of 4.70 m).
- Radial-wall adjusted azimuths (Table 1, sample): 57, 102.5, 126, 191.5, 231.5, 243.3, 268.5, 321 degrees. Total radial walls per paper: ~34–36; remaining azimuths UNMEASURED in our pull.
- Gate adjusted center azimuths (Table 1): NE Wall 1: 60°50′; SE Wall 1: 151°51′.
- Equinox-stone adjusted azimuths (Table 1): 83°17′, 90°51′, 107°51′.

## Construction rules (fixed)
- Vertex: exists at (ring radius × published radial azimuth) — a measured wall crossing a measured ring.
- Circumferential edge: between adjacent published azimuths on the same ring — ESTABLISHED (the ring wall itself is surveyed).
- Radial edge: between adjacent rings along a published azimuth — status UNRESOLVED per-wall (paper states radial walls connect circular walls generally; per-wall ring spans not in our pull).
- Face: ESTABLISHED only if all four bounding edges are established; otherwise candidate face, UNRESOLVED.
- Center: geometric center of curvature per paper (3–4 m south of tomb center); no edges to center established (cairn is a later addition).

## Exit criteria
Pass = another analyst, from the hashed inputs and this spec, reconstructs the identical graph with identical established/unresolved markings. Topology counts reported separately for established-only and established+candidate.
