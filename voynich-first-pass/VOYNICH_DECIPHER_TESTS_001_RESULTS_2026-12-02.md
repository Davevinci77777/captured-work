# VOYNICH-DECIPHER-TESTS-001 — Results (2026-12-02)

Prereg frozen before the run: `VOYNICH_DECIPHER_TESTS_001_PREREG_FROZEN_2026-12-02.md` (SHA-256 74c460c3…). Script `decipher_tests.py`, raw output `decipher_tests_output.json`. **Deviation noted:** this run's parser yields 36,615 tokens vs the first pass's 36,393 (minor locus-handling difference); statistics are computed on this parse and the difference is recorded, not hidden.

## Results vs null controls

| Test | Voynich | Char-shuffle | Word-shuffle | Markov | Reading |
|---|---|---|---|---|---|
| Index of coincidence | **0.0763** | 0.0763 (same by construction) | — | 0.0762 | Far above random (~0.04) and above English plaintext (~0.066). **Not polyalphabetic.** Consistent with monoalphabetic substitution of natural language, or a skewed-frequency natural language. |
| Positional structure (top-3 share, first / last) | **0.54 / 0.72** | 0.33 / 0.32 | 0.54 / 0.72 | 0.32 / 0.32 | **Strong real positional asymmetry** — separates cleanly from order-destroying nulls. Language-like. |
| Adjacent word repetition | **0.79%** | 0.02% | 0.35% | 0.05% | >2× the word-shuffle null; above typical natural text (<0.5%). **Anomalous — generated/verbose-like.** |
| Hapax rate | **69.9%** | 94.6% | 69.9% | 81.3% | Above natural corpora (~40–55%), below nulls. Intermediate. |
| Kasiski periodicity | matches nulls | — | — | — | **No key-length signal.** Not a periodic polyalphabetic cipher. |
| Heaps' law beta | **0.72** | 0.96 | 0.70 | 0.87 | Vocabulary grows faster than natural text (~0.4–0.6), slower than nulls. Intermediate. |

## Classification (per the frozen decision rules)

- **Ruled out:** polyalphabetic cipher (IC too high, no periodicity); pure randomness; character-level Markov generation (positional structure and word statistics separate from the Markov null).
- **Consistent with:** (a) a natural language in an unknown script with unusual morphology/repetition habits, or (b) a verbose/constructed system with word-level structure (verbose cipher, constructed language, or a generative process operating on words, not characters).
- **Not established:** any decipherment, any language identification, any reading. Classification only, as frozen.

## Next tests that would sharpen this (not run — need their own frozen spec)
Word-order entropy and long-range mutual information; comparison against real reference corpora (Latin/Italian/German) for IC and positional profiles; Currier A vs B separately on every test above; label-vs-paragraph text separation.
