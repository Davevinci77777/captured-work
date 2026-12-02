# VOYNICH-DECIPHER-TESTS-001 — Pre-registration (FROZEN 2026-12-02)

**Direction: David Frank Hall ("DaveVinci"), 2026-12-02 12:02 PST: "Yes run decipher tests we have enough to do that."**
Frozen by Athena before any run, per standing procedure. Corpus: RF1a-n.txt (SHA-256 a2efccf3…), parsed exactly as in FIRST_PASS_2026-12-02.md.

## Claim under test
The Voynich text's statistical structure is classifiable: language-like, cipher-like, or generated-like — measured against explicit null controls, not against intuition.

## Tests (all fixed in advance; no additions after seeing results)
1. **Index of coincidence** (characters, within words): monoalphabetic substitution preserves plaintext IC; polyalphabetic flattens toward random.
2. **Positional structure**: character distribution by position in word (first/middle/last) — natural languages show strong positional asymmetry.
3. **Adjacent word repetition rate**: fraction of adjacent identical word pairs. Natural text: rare (<0.5%). Generated/verbose systems: higher.
4. **Hapax rate**: fraction of types occurring once. Natural corpora of this size: ~40–55%.
5. **Kasiski periodicity**: repeated character n-grams (n=4) at regular spacings — polyalphabetic key-length signal.
6. **Heaps' law**: type growth V(n) ~ n^beta over the token stream; natural text beta ≈ 0.4–0.6.
7. **Null controls** (same statistics computed on): (a) character-shuffled Voynich (destroys order, keeps frequencies); (b) word-shuffled Voynich (destroys word order); (c) first-order Markov text generated from Voynich bigrams (same length).

## Decision rules (fixed)
- A test "separates" if the Voynich value falls outside the range spanned by its null controls in the language-like direction.
- No decipherment claim will be made from any outcome. Classification only.
- Failures and nulls preserved and reported. No re-running with altered parameters.

## Boundary
Statistics of one EVA transliteration. Word boundaries partly interpretive. Reference-language comparisons limited to null controls (no external corpus on disk).
