# YM-GEOMETRY-001D — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — ChatGPT's 001D call adopted at his relay.** Frozen by Athena before any execution. **Specification only at freeze; execution on David's word.**

## Question
Does nontrivial coupling produce systematic Wilson-loop behavior on the Graph-R concentric-radial lattice, under a geometrically-weighted Wilson action? (001E will run the matched square-lattice control; 001F tests robustness.)

## Action (fixed)
S = β · Σ_p w_p · (1 − Re Tr U_p / 3), summed over the 252 plaquettes of Graph-R.
- Geometric weights: w_p = A_p / Ā, where A_p is the plaquette's geometric area and Ā the mean plaquette area. Annular sectors: A = (Δθ/2)(r_out² − r_in²), Δθ = 2π/36. Inner triangles: A = ½ r_0² sin Δθ. On a uniform lattice all w_p = 1 and this reduces to the standard Wilson action — the weighting is the only geometric input, stated explicitly so Graph-R vs square-lattice differences cannot be smuggled in through the convention.
- Coupling convention: β as above; β = 0 is the random-link (infinite-coupling) baseline from 001C.

## Coupling scan (fixed in advance)
β ∈ {0, 1, 2, 4, 6, 10}. No values added or dropped after seeing results.

## Sampling (fixed)
- Metropolis single-link updates (SU(3) proposal via small random rotation, tuned acceptance recorded).
- Hot start (Haar-random links, seed 20261202).
- Thermalization: 500 sweeps. Measurement: every 10 sweeps, 200 configurations per β.
- Uncertainty: jackknife standard errors over configurations; integrated autocorrelation time of the mean plaquette reported per β.

## Observables (fixed)
- Mean plaquette (weighted and unweighted), per configuration, raw values retained.
- Seven ring Wilson loops: complex Tr/3 per configuration, raw values retained; radii/circumferences/areas travel with the numbers.
- Area-law check: −ln⟨W⟩ vs enclosed area across the seven rings (2D Yang–Mills is expected to show area-law behavior; this tests the implementation on this geometry, nothing more).

## Reproducibility
Exact action, geometry, code, raw per-configuration output, environment (Python/NumPy versions), SHA-256 manifest — all preserved and pushed before any interpretation.

## Boundary (unchanged)
Two-dimensional lattice gauge model on a derived, regularized test geometry. A successful area-law result here is a 2D result; it does not establish 4D confinement or the Yang–Mills mass gap (NOT ESTABLISHED). Graph-M (measured) still has no established faces. SIM-001/SIM-002 untouched.
