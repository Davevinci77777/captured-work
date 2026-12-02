# DIMATH-ANCIENT-008 — Results (2026-12-02)

Prereg frozen before the run: `DIMATH_ANCIENT_008_PREREG_FROZEN_2026-12-02.md` (SHA-256 29f1bae2…). Script `dimath_ancient_008.py` (8c976637…), output `dimath_ancient_008_output.json` (eb4f2df6…) — exact fractions serialized for ε, e_I, e_T, Δe, Δ|e| per pair (007's provenance defect closed). Held-out values: √5, √7 (30-digit rational approximations), 1/11, 13/17, 100/99, 7/13, 1/81, 999/1000, 5/6, 123/100. Predictions computed from ε-direction + identity exactness before transformed outcomes. 360 cases per transformation. 001–007 unchanged.

## Confusion matrices (predicted | observed)

**Squaring:** destroyed-risk → destroyed 8, preserved 106; restored-possible → restored 13, increased 62, reduced 18, unchanged 2; neither → destroyed 6, restored 4, preserved 141.
**Reciprocal:** destroyed-risk → destroyed 14, preserved 100; restored-possible → restored 13, increased 48, reduced 28, unchanged 6; neither → destroyed 7, preserved 140, increased 2, reduced 2.

## Verdict (per frozen decision rule)

- Restored in predicted-restored-possible: squaring **13/17 (76%) — below the 85% bar**; reciprocal **13/13 (100%) — passes**.
- Destroyed in predicted-destroyed-risk: squaring **8/14 (57%) — below the 70% bar**; reciprocal **14/21 (67%) — below the bar**.
- False-positive rates are high: destroyed-risk fired 114/114 times with only 8/14 actual destructions; restored-possible fired 95/95 times with 13 restorations each.

**Conclusion: the directional association does NOT generalize as a reliable predictor at the preregistered thresholds on held-out values.** Direction remains informative — restorations still concentrate in fine→coarse travel (76–100%), and no restoration occurred in coarse→fine — but the simple directional rule over-predicts massively and misses a substantial minority of destructions. The 007 association stands as an exploratory finding on its dataset; predictive status is NOT established. Exceptions are listed individually in the output JSON.

**Boundaries:** exact-rational transformation between encoding stages; six historically native arithmetic procedures not implemented; budgets as in 004–007.

## Correction addendum (2026-12-02, ChatGPT cross-audit, credited; verified from the output JSON)

1. **"No restoration occurred coarse→fine" is INCORRECT for squaring (Athena's error, owned).** Of 17 squaring restorations, 13 were fine→coarse and **4 were coarse→fine**: √7 Egyptian→Babylonian, √7 Egyptian→Greek, 1/11 Babylonian→Indian, 1/81 Chinese→Maya. Reciprocal: all 13 restorations fine→coarse. The preregistered failure stands; the directional association is present but not exclusive, even in held-out data.
2. **False-positive terminology:** the figures are counts, not rates. Destroyed-risk fired 114 times per transformation (squaring: 8 true positives, 106 false positives; reciprocal: 14 TP, 100 FP). Restored-possible fired 95 times per transformation (13 TP, 82 FP each).
3. **Dependence caution (adopted):** the 360 ordered pairs per transformation are not independent observations — pairs share ten values and six encoders and include reverse and self-pairs. Future generalization studies should account for that dependence.
