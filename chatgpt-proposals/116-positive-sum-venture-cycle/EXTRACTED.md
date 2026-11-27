# Extracted material — ChatGPT capture 116 (Positive Sum Venture Cycle (title mismatch — Information-Flow Geometry IFG-001))

Source: `~/workspace/copilot-chats/chatgpt-capture/captured/116-positive-sum-venture-cycle.md` (header + fidelity receipt; verbatim transcription pending in the capture — full text held in the capture task record). What follows is extracted from that receipt as held. Quoted phrases are as the receipt records them; paraphrase is labeled. Originals untouched.

## Title note
No venture-cycle content except recap. Content governs: Information-Flow Geometry (IFG) thread.

## Claims / code (as held)
- Candidate Theory 001 IFG: state space, admissible transformations with nonnegative cost, distance = infimum of transformation cost; metric axioms as tests; symmetry failure = directed geometry; local cost field + quadratic form toward information metric/curvature (caution: information curvature != spacetime curvature automatically).
- IFG-001: identity needs positive-definite cost (else pseudometric); nonnegativity passes; triangle inequality from composition + subadditive cost; symmetry does not follow. Regimes: metric / pseudo / directed (+ possible quasi-/pre-metric fourth).
- Exchange 5 pasted gate execution: conditions table, four-regime proofs, four-state directed graph, calculus section (partly PARTIAL in capture: equivalence formula + topology/derivative formulas not displayed), Floyd-Warshall Python solver. Assistant corrections: (1) claimed reverse distance unsupported — value is infinite (stronger directedness); (2) positivity condition must be in terms of induced path cost. Ledger: IFG-001 EXECUTED, finite-state PASSED, directedness DEMONSTRATED, triangle CONDITIONALLY ESTABLISHED, novelty NOT ESTABLISHED, physical interpretation NOT ESTABLISHED; IFG-002 named next.
- Code held: `ifg_solver_116.py` (Floyd-Warshall on 4-state costs). Copied into this subdir.
