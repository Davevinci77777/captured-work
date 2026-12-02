# YM-GEOMETRY-001D proposal-symmetry audit — spec (FROZEN 2026-12-02)

**Direction: David Frank Hall, 2026-12-02:** the proposal-kernel concern goes at the front of the next audit. Classifications carried: c402db5 preserved; plaquette separation observed, equilibrium interpretation unresolved; ring-loop null for the chosen observable; **proposal symmetry NOT ESTABLISHED — audit required**; next gate: establish proposal symmetry or implement the correct Hastings ratio before interpreting any rerun. No threshold changes, no discarded nulls, no rewriting the original run.

## The question
001D's Metropolis proposal: U' = R·U, R = R12·R13·R23 (fixed-order product of three SU(2) subgroup rotations; each factor: angle θ~N(0,ε), phases uniform). Detailed balance with the plain Metropolis accept rule requires the proposal density to satisfy ρ(R) = ρ(R†). Each factor is dagger-invariant in law, but the fixed-order product's law vs the reversed-order product's law is not automatically equal. This audit tests it two ways.

## Test 1 — direct symmetry test of ρ (fixed)
Sample N = 2,000,000 proposals R at ε ∈ {0.15, 0.6, 2.4} (the run's ε range). For a battery of test functions f (all 18 real components of the 9 matrix entries, Re/Im Tr R, Re/Im Tr R², Re/Im Tr R³), compare E[f(R)] vs E[f(R†)] with Monte Carlo standard errors. Symmetry supported iff every difference is within 3 MC-SE. Any >5 MC-SE difference = asymmetry established at that ε.

## Test 2 — end-to-end detailed-balance probe (fixed)
Single link in a fixed external field: one plaquette, other three links frozen at identity, weight w=1, β ∈ {2, 6, 10}. Exact ⟨Re Tr U /3⟩ computed by Haar sampling + reweighting (2,000,000 samples). Kernel estimate: run the 001D Metropolis kernel (same proposal, ε adapted as in the run) for 200,000 steps after 10,000 thermalization, measure ⟨Re Tr U/3⟩ with batch-means SE. Detailed balance supported iff kernel and exact agree within 3 combined SE at all three β.

## Decision rule (fixed)
- Both tests pass → proposal symmetry ESTABLISHED (empirically, at tested ε); 001D equilibrium interpretation unblocked.
- Either fails → symmetry NOT ESTABLISHED stands; fix = manifestly symmetric proposal (Gaussian Hermitian exponential, or order-randomized subgroup product) under a new frozen spec; 001D preserved as-is, rerun is a new experiment.
