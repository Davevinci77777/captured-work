# HRC epsilon-approximate balance predicate sweep v0.1 — DRAFT pre-registration

**Status: DRAFT — NOT FROZEN, NOT RUN.** Prepared 2026-11-17 (evening PST) from the
consolidated HRC manuscript v1.0. Freezes only on David's word; nothing runs before that.

## What this tests

The HRC Consolidated Manuscript v1.0 (§2, §9 open item 1) defines an
ε-approximate balance predicate, `|G_n − C| ≤ ε`, as a **separate, untested
predicate** from the exact-balance predicate Layer-1 swept. Layer-1 (2026-10-08)
found only exact doubling passes the exact predicate, and 5% multiplicative noise
on doubling destroys it (CV 3.78). Its report's next option A is exactly this sweep:
define and sweep the approximate-balance predicate.

## Frozen design (on freeze)

- **Families:** the same 16 as Layer-1 (`hrc_layer1_config.json`): geom_r2_x0_1,
  geom_r2_x0_2, geom_r3, geom_r1.5, geom_phi, geom_e, geom_rm2, fibonacci,
  arithmetic, factorial, primes, squares, cubes, triangular, catalan,
  noisy_doubling_5pct. Same `N = 40` terms, tested range `n = 5..38`
  (transient 5, as Layer-1).
- **Operators:** `r_n = x_{n+1}/x_n`, `A_n = Σx_k`, `G_n = x_{n+1} − A_n`,
  `Γ_n = G_n/x_{n+1}` — identical to Layer-1.
- **Centre C (frozen rule, not fitted):** per family, `C = median(G_n)` over the
  tested range. No per-family hand-picked C; the median is the robust centre
  stated here before execution.
- **Tolerance (scale-relative, frozen grid):** `ε = f · median|G_n|`,
  `f ∈ {0.001, 0.01, 0.05, 0.10, 0.25}`. Results are reported at **every** f —
  no picking the f that looks best after seeing the numbers.
  **Primary bar: f = 0.01**, matching Layer-1's `epsilon_cv = 0.01` scale.
- **Predicate:** a family PASSES at f iff `max_n |G_n − C| ≤ f · median|G_n|`
  over n in [5, 38].
- **Seed:** 20261117 (new; distinct from Layer-1's 20261008). Same seed governs
  the noisy-doubling draw and all shuffles.
- **Null:** 200 order-shuffles per family per f, same predicate; report the
  null pass rate at each f.
- **Positive controls:** geom_r2_x0_1 and geom_r2_x0_2 must PASS at every f
  (their G_n deviation is exactly 0). If a control fails, the run is void,
  not a finding.

## Arithmetic — the CORE RULE, honoured by construction

Raw `G_n` is a catastrophic cancellation at large n on non-exact data
(manuscript §4: a ratio error of 1e-7 already drives G_39 to ≈ 55,000).
So:

- Exact families (geometric with rational r, Fibonacci, arithmetic, factorial,
  primes, squares, cubes, triangular, Catalan) are computed in **exact rational
  arithmetic** (Python `fractions`), not float64.
- Irrational families (geom_phi, geom_e) and noisy_doubling_5pct use float64
  and are labelled as such; the noisy family is the deliberate stress case and
  its G_n is reported with the cancellation caveat attached, plus the Γ_n
  diagnostic alongside (diagnostic only — **not** a pass criterion).
- **Γ_n is not a substitute predicate here, and the draft says why:**
  under exact balance G_n is constant while x_{n+1} grows, so Γ_n decays
  (for doubling, Γ_n = x_0 / x_{n+1}); a Γ-based tolerance would fail the
  positive controls. The ε-predicate lives on G_n by definition.

## Pre-registered outcome map

- **A — only exact doubling passes at f ≤ 0.10:** the approximate predicate
  adds nothing over the exact one; balance stays an exact-doubling detector.
- **B — noisy doubling passes at some f ≤ 0.10:** tolerance rescues noise;
  report the smallest passing f as the measured noise tolerance.
- **C — any non-doubling family passes at the primary bar f = 0.01:**
  the predicate is non-specific at that tolerance; report as a false-positive
  risk, not a discovery.
- **D — shuffle null pass rate > 5% at any f:** that f's bar is too loose;
  the null rate is the verdict, not an excuse to re-pick f.

## Outputs (on run)

- Run script `hrc_epsilon_sweep.py` (written from this pre-reg, not before it),
  results `hrc_epsilon_results.json`, report `hrc_epsilon_report.md`.
- Report table: per family, per f: PASS/NO, max deviation / median|G|, null
  pass rate. Plus the control check and the outcome-map letter (A–D).

## What this does not do

It does not touch the exact-balance grades, the HRC-RS / Fluids / Silencer
verdicts, or any attachment. It answers one open item (§9.1) and nothing else.
Cost on run: seconds, same as Layer-1 (0.1 s compute).
