# DIMATH-ANCIENT-007 — Results (2026-12-02)

Prereg frozen before the run: `DIMATH_ANCIENT_007_PREREG_FROZEN_2026-12-02.md` (SHA-256 70d86553…). Script `dimath_ancient_007.py` (4ff1bc19…), output `dimath_ancient_007_output.json` (09c1942f…). Precision measured per value: ε_S(x) = |E_S(x) − x| (exact; signed bias preserved in the script's error chain). Δe and Δ|e| computed and saved per pair. 360 cases per transformation (10 values × 36 ordered pairs). 001–006 unchanged.

## Classification counts

| Class | Squaring | Reciprocal |
|---|---|---|
| Preserved | 217 | 222 |
| Restored | 23 | 22 |
| Destroyed | 23 | 18 |
| Reduced | 27 | 60 |
| Increased | 70 | 34 |
| Unchanged | 0 | 4 |

## Directionality under measured (value-specific) precision

- **Restored:** squaring 21/23 fine→coarse (91%), 2 coarse→fine; reciprocal 22/22 fine→coarse (100%).
- **Destroyed:** squaring 18/23 coarse→fine (78%); reciprocal 14/18 coarse→fine (78%).
- **Increased:** almost exclusively fine→coarse (69/70 squaring, 34/34 reciprocal).
- **Preserved:** dominated by coarse→fine (116–120) and equal-precision pairs (86).

## Verdict (per frozen decision rule)

**The 006 regularity survives removal of the ranking assumption — at the preregistered thresholds, but no longer as an absolute.** Restored cases fall ≥90% in measured fine→coarse (91% squaring, 100% reciprocal); destroyed cases fall ≥75% in measured coarse→fine (78% both). However, with measured precision, squaring produced **2 coarse→fine restorations** — restoration is a strong directional association, not an exclusive law. The mechanism statement that survives: *measured precision direction predicts exactness transitions with high but imperfect reliability across these ten values, six encoders, and two transformations.*

**Boundaries:** exact-rational transformation between encoding stages; six historically native arithmetic procedures not implemented; budgets as in 004–006. The ε table (per value, per system) is in the output JSON for independent checking.

## Audit addendum (2026-12-02, ChatGPT cross-audit, credited)

1. **Output-provenance defect (owned):** Δe and Δ|e| were computed in the script but never serialized into the output JSON. The calculations ran; the archival output does not preserve them. Preregistration requirement: partially implemented. 007's counts and classifications are unaffected.
2. **Precision table:** ε values were computed exactly as fractions but saved in 3-significant-digit scientific notation. Exact fractions should be retained in archival output (008 does so).
3. **Reference values:** √2, √3, π enter the script as finite rational approximations (30-digit / 20-digit); encoding errors are measured relative to those specified rationals, not to the mathematical irrationals directly. Documented here as the audit requires.
