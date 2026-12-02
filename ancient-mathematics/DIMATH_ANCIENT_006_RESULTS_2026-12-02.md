# DIMATH-ANCIENT-006 — Results (2026-12-02)

Prereg frozen before the run: `DIMATH_ANCIENT_006_PREREG_FROZEN_2026-12-02.md` (SHA-256 16220bd7…). Script `dimath_ancient_006.py` (b4c7acc2…), output `dimath_ancient_006_output.json` (a2a420c0…). Both 005 refinements built in: pairwise signed/absolute error differences; Greek encoder fully exact-rational (no float in encoding). 216 cases per transformation (6 values × 36 ordered pairs).

## Classification counts

| Class | Squaring | Reciprocal |
|---|---|---|
| Preserved (exact → exact) | 124 | 130 |
| Restored (inexact → exact) | 16 | 13 |
| Destroyed (exact → inexact) | 17 | 11 |
| Reduced (error shrinks) | 19 | 45 |
| Increased (error grows) | 40 | 17 |
| Unchanged | 0 | 0 |

## Conditions (the predictable part)

- **Restoration occurs ONLY in fine→coarse travel** — 16/16 (squaring) and 13/13 (reciprocal). Never coarse→fine, never same-system. Mechanism: the transformation, computed in the coarse destination, lands on a value the fine source grid represents exactly, cancelling the encoding error at source resolution.
- **Destruction concentrates in coarse→fine travel** — 15/17 (squaring), 7/11 (reciprocal). The coarse source's value survives identity travel exactly, but the transformation in the fine destination moves it off the source's re-encoding grid.
- **Error increase concentrates fine→coarse** (33/40 squaring, 17/17 reciprocal) — the coarse bottleneck amplifies under transformation.
- **Preservation dominates coarse→fine** (68–76 cases) — coarse values are exactly representable in finer systems, so most travel is lossless until a transformation intervenes.

**Verdict (exploratory pattern, labeled):** exactness transitions are directional and condition-dependent — restoration requires a finer source than destination; destruction requires the reverse. "Predictable" in the preregistered sense: travel direction relative to effective precision separates restored from destroyed cases in this dataset without exception. This is an observed regularity of these six computational models at these budgets, not a theorem about historical arithmetic.

**Boundaries (carried):** computational models of selected historical representations; six historically native multiplication procedures not implemented; exact recovery = recovery of the transformed value at source resolution.
