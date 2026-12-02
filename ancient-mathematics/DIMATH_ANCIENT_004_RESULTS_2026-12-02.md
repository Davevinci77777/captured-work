# DIMATH-ANCIENT-004 — Results (2026-12-02)

Prereg frozen before the run: `DIMATH_ANCIENT_004_PREREG_FROZEN_2026-12-02.md` (SHA-256 0971ce65…). Script `dimath_ancient_004.py` (6ab72059…), output `dimath_ancient_004_output.json` (147d5933…). Budgets: Babylonian 3 sexagesimal places; Egyptian ≤5 greedy unit fractions; Greek ratio den ≤ 1000; Indian 5 decimal places; Chinese 3 decimal places; Maya 2 vigesimal places. Transformation: squaring. Values: √2, π.

## Transfer matrices (round-trip error; rows = source, columns = destination)

**√2:** all entries 0 except travel *through* Chinese (3 places) or Maya (2 places) from finer sources: Babylonian→Maya 2.2e-3, Egyptian→Maya 2.8e-3, Greek→Maya 2.2e-3, Indian→Maya 2.2e-3, Chinese→Maya 3.0e-3; Babylonian→Indian 9.3e-6; through-Chinese losses 5.3e-4–1.0e-3.

**π:** losses through Maya (5.7e-3 from Babylonian/Greek/Indian), through Chinese (2.6e-3), through Egyptian (1.2–2.5e-3 — greedy unit fractions are value-adaptive, not a fixed grid, so their loss pattern differs); Egyptian as *source* loses nothing anywhere (its 5-term greedy encoding of π is finer than every destination budget at this value).

## Findings (per frozen decision rule)

1. **Loss is asymmetric.** Fine→coarse→fine loses information; coarse→fine→coarse recovers exactly. The Maya row is all zeros (its coarse value survives travel through every finer system and back); the Maya column is where everyone else's losses live.
2. **The coarsest-link rule (002) generalizes, with one refinement:** loss appears exactly when the destination's effective precision is below the source's — *except* the Egyptian unit-fraction form, whose adaptive (value-dependent) encoding sometimes preserves more than a fixed grid of comparable size, and sometimes less. Encoding *form*, not only budget size, affects transfer.
3. **Exact recovery is common:** 25 of 36 √2 pairs and 22 of 36 π pairs round-trip with zero error — most architecture pairs communicate these values losslessly at their historical digit budgets.

**Boundaries:** budgets are the historically attested ones where known (Babylonian tablet, Chinese 3-place illustrative, Maya 2-place constructed); arithmetic exact-rational (002/003 caveat stands — six historical multiplication procedures not implemented). No civilization ranking: "coarser/finer" describes digit budgets for these two values, not mathematical capability.

## Correction addendum (2026-12-02, ChatGPT cross-audit catches, credited; Athena's miscounts owned)

1. **Exact-recovery counts corrected.** Published: 25/36 (√2), 22/36 (π). Recounted from the output JSON: **26/36 (√2), 20/36 (π)**. Athena's counting error; ChatGPT's reproduction is correct.
2. **Maya row:** all zeros for √2 only. For π, Maya→Egyptian (2.5e-3) and Maya→Chinese (2.5e-3) are nonzero. The unqualified "Maya row is all zeros" statement is corrected.
3. **Coarsest-link rule narrowed** (adopted wording): transfer loss depends on the source representation, destination encoding rule, value being transferred, and transformation applied. Nominal digit budget alone is insufficient to predict it. The universal coarsest-link rule is NOT established.
4. **Measurement renamed:** what 004 measures is exact recovery of the *transformed* value at source resolution, not unrestricted recovery of the original information.
