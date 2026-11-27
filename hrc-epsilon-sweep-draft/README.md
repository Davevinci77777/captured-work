# HRC ε-predicate sweep — DRAFT pre-registration (C14)

**Grade: DRAFT / NOT RUN.** Staged exactly as held. Nothing was frozen, run, or edited. Standing note honored: do not push.

## Source

- Inventory item **C14** in `~/workspace/copilot-chats/THEORY_INVENTORY_2026-11-26.md` ("draft exists per the HRC record (A4); not run").
- Draft as held: `hrc_epsilon_prereg.md` (copied byte-identical from `~/workspace/hrc/hrc_epsilon_prereg.md`; original preserved). Located by search: `~/workspace/goals/hrc-calculation-type-development/` holds only the consolidated manuscript; the ε-predicate draft lives in `~/workspace/hrc/`.
- Prepared 2026-11-17 (evening PST) from the consolidated HRC manuscript v1.0. The draft states: "Status: DRAFT — NOT FROZEN, NOT RUN. Freezes only on David's word; nothing runs before that."

## HRC core (context)

HRC is a calculation-type: **scale → accumulate → relationship → YES/NO predicate + diagnostic trace**. Definitions: r_n = x_{n+1}/x_n, A_n = Σx_k, G_n = x_{n+1} − A_n, Γ_n = G_n/x_{n+1}. Core theorem (verified in the consolidated manuscript §3): for a geometric sequence, G_n is constant in n **if and only if r = 2**, in which case G_n = x_0 for all n. The exact-balance predicate (Layer-1, 2026-10-08) was swept: only exact doubling passes; 5% multiplicative noise on doubling destroys it (CV 3.78).

## What the draft proposes

A sweep of the **ε-approximate balance predicate** `|G_n − C| ≤ ε` — defined in the HRC Consolidated Manuscript v1.0 (§2, §9 open item 1) as a separate, untested predicate from the exact-balance predicate Layer-1 swept. This is Layer-1's own next option A: define and sweep the approximate-balance predicate.

Design as drafted (frozen design on freeze, not yet frozen):
- Same 16 families as Layer-1 (`hrc_layer1_config.json`), N = 40 terms, tested range n = 5..38.
- Centre C per family = median(G_n) over the tested range (frozen rule, not fitted).
- Tolerance ε = f · median|G_n|, f ∈ {0.001, 0.01, 0.05, 0.10, 0.25}; results reported at every f. **Primary bar: f = 0.01**, matching Layer-1's epsilon_cv = 0.01 scale.
- Predicate: a family PASSES at f iff max_n |G_n − C| ≤ f · median|G_n| over n in [5, 38].
- Seed 20261117 (distinct from Layer-1's 20261008); null = 200 order-shuffles per family per f; positive controls geom_r2_x0_1 and geom_r2_x0_2 must PASS at every f or the run is void.
- Arithmetic honours the CORE RULE: exact families in exact rational arithmetic (Python fractions), irrational/noisy families in float64 labelled as such; Γ_n is diagnostic only, not a pass criterion (under exact balance Γ_n decays, so a Γ-based tolerance would fail the positive controls).
- Pre-registered outcome map A–D (only exact doubling passes / noisy doubling passes / non-doubling passes at f = 0.01 / null pass rate > 5%).
- Outputs on run: `hrc_epsilon_sweep.py` (to be written from this pre-reg, not before it), `hrc_epsilon_results.json`, `hrc_epsilon_report.md`. Cost on run: seconds (Layer-1 took 0.1 s compute).

## Code status

**No sweep code exists.** Verified 2026-11-26: a workspace-wide search for `*hrc_epsilon*` returns only this draft `.md`; `~/workspace/hrc/` contains the Layer-1/RS/Silencer/Fluids sweeps but no `hrc_epsilon_sweep.py`, no results, no report. This matches the inventory ("Code: draft only"). Because no draft code exists, no parse check (py_compile) was applicable and none was performed. The sweep was NOT run.

## What would be needed to run it

1. David's word to freeze and run (standing note: do not push — the draft stays held until then).
2. After freezing: write `hrc_epsilon_sweep.py` from the frozen pre-reg, run it, and report the per-family/per-f table with null pass rates, the control check, and the outcome-map letter (A–D).

Until then the ε-predicate stays defined-but-unswept: no result exists and no grade beyond DRAFT is claimed.

## Files in this staging dir

- `hrc_epsilon_prereg.md` — draft as held (byte-identical copy).
- `README.md` — this file.
- `MANIFEST_SHA256.txt` — sha256sum of all files in this dir except the manifest, generated last.

Staging only. Not published.
