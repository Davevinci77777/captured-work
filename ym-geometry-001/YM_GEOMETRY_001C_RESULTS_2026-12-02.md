# YM-GEOMETRY-001C — Results (2026-12-02)

Prereg frozen before the run: `YM_GEOMETRY_001C_PREREG_FROZEN_2026-12-02.md` (SHA-256 5d1995b1…). Script `ym_geometry_001c.py` (08a3e044…), output `ym_geometry_001c_output.json` (c918ee4e…). Seed 20261202.

**Test geometry (labeled):** Graph-R — measured ring radii, spokes regularized to even 10° (invented for the test lattice; not a monument claim). The strict measured graph (001A v1.1) has no established faces and cannot carry plaquettes.

## Results

| Check | Result | Bar | Verdict |
|---|---|---|---|
| Identity links: every plaquette Tr = 3 | max deviation **0.0** | exact | PASS |
| SU(3) unitarity | max residual 3.3e-15 | < 1e-12 | PASS |
| det = 1 | max residual 3.0e-15 | < 1e-12 | PASS |
| Gauge invariance of plaquette traces | max deviation **5.3e-15** | < 1e-10 | PASS |
| Random-link plaquettes Tr/3 | mean 0.014, range [−0.42, 0.74] | Haar expectation ~0 | consistent |
| Ring Wilson loops (7) | all \|Tr/3\| < 0.5, dimensions retained in output | — | recorded |

**001C verdict: PASS as frozen.** SU(3) link assignment, ordered plaquette products, and local gauge invariance all work correctly on the concentric-radial test lattice, at machine precision. Random links are the infinite-coupling limit (no dynamics), so small Wilson loops are the expected null behavior — recorded as the baseline for 001D.

**Boundary:** algebraic test only. No dynamics, no continuum claim, no mass-gap claim. 001D (Wilson observables with dynamics), 001E (square-lattice controls), 001F (scaling) need their own frozen specs.

## Addendum (2026-12-02, ChatGPT cross-audit gap, closed)
The frozen 001C spec also required identity-link ring Wilson loops = 3. The original script recorded identity plaquette traces but not the seven ring traces explicitly. Closed here by direct calculation (`identity_ring_addendum.py`, output `identity_ring_addendum_output.json`): all seven identity-link ring traces = 3 exactly (deviation 0.0). Documentation gap closed; no result changed.
