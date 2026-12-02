# YM-GEOMETRY-001C — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's 001C specification adopted at his relay.** Frozen by Athena before any run.

## Test geometry (labeled honestly)
Graph-R from 001A v1.0: 7 rings at measured radii (9.4, 14.1, 18.8, 23.5, 32.9, 51.7, 70.5 m), 36 spokes. **Spoke azimuths are regularized (even 10°) — invented for the test lattice, labeled as such; this is a physics test geometry derived from the monument's topology and measured radii, NOT a claim about the monument.** The strict measured graph (v1.1) has 0 established faces and cannot carry plaquettes; 001C therefore runs on Graph-R with the regularization stated in every output.

## Procedure (fixed)
1. **Identity links:** U = I on every oriented edge. Every plaquette trace must equal 3 exactly; every ring Wilson loop must equal 3 exactly.
2. **Random SU(3) links:** Haar-random SU(3) per undirected edge (seed 20261202); reverse edge = dagger. Checks: unitarity residual < 1e-12, |det − 1| < 1e-12.
3. **Plaquette products:** ordered product around each of the 252 faces; record Tr(U_p)/3 per plaquette.
4. **Gauge invariance:** random SU(3) G_i at every vertex; U_ij → G_i U_ij G_j†; every plaquette trace must be invariant to < 1e-10.
5. **Ring Wilson loops:** ordered product around each of the 7 rings; record Tr/3 with ring radius, circumference, and enclosed area retained (nested loops are NOT independent physical scales; dimensions travel with the numbers).

## Boundary
Algebraic/structural test only: does SU(3) link assignment + gauge invariance work correctly on this irregular concentric-radial lattice. No dynamics, no continuum claim, no mass-gap claim. SIM-001/SIM-002 untouched. 001D (Wilson observables as physics), 001E (square-lattice controls), 001F (scaling) need their own frozen specs.
