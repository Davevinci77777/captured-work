# YM-GEOMETRY-001E — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 — sector-loop follow-up adopted at his relay (ChatGPT's next question after the 001D symmetry gate cleared).** Frozen by Athena before any run. 001D preserved unchanged.

## Question
Do shorter sector Wilson loops reveal geometry-dependent behavior (area law, model separation) that the full 36-link ring observable could not resolve?

## Design (fixed)
- Graph, models (A area weighting / B inverse-area, mean-weight-1), seed 20261202, hot start, 500 thermalization sweeps with ε adaptation, measurement every 10 sweeps, 200 configs/β — identical to 001D. Proposal kernel: 001D's (symmetry established empirically, audit 28d629b).
- β ∈ {2, 4, 6, 10} (the range where plaquette separation appeared, plus 2 as the agreement control).
- **Sector loops:** annular sector from ring i to ring j (j > i) spanning k spokes: radial out at s, arc k steps on ring j, radial back at s+k, arc k steps back on ring i. Classes (i, j, k) with link count 2(j−i) + 2k ≤ 16: (i,i+1,k) k=1..4; (i,i+2,k) k=1..3; (i,i+3,k) k=1..2 — for all valid i. Averaged over all 36 starting spokes s per configuration.
- Sector area: A = (k·Δθ/2)(r_j² − r_i²), Δθ = 2π/36.
- Observables per config: per-class mean Re Tr/3 (real, averaged over s), plus plaquette means (weighted/unweighted, for continuity with 001D).
- Area-law check per β per model: fit −ln⟨W⟩ vs A over classes with ⟨W⟩ > 0.05 (above noise), report slope ± jackknife SE; classes at/below noise reported as such.

## Decision rule (fixed)
- Geometry-dependent behavior "revealed" iff: (a) ⟨W⟩ decreases measurably with sector area (slope > 0 at ≥3σ) in at least one model at β ∈ {4,6,10}, or (b) models A/B separate on sector loops at ≥3σ for matched classes at β ≥ 4.
- Otherwise: sector observable also null at these parameters — preserved as a null. Boundaries: 2D test geometry; no continuum/mass-gap claim.
