# Voynich RF1a-n — First Statistical Pass (2026-12-02)

Statistics only. No decipherment claims, no reading of the text.

## Corpus assembly

- Source: https://www.voynich.nu/data/previous/RF1a-n.txt (EVA transliteration, IVTFF format).
- Assembled by paginated text fetch (27 chunks) into `~/workspace/voynich/RF1a-n.txt`.
- Line count: **11,290 lines** (source lines L0–L11289 inclusive).
- Assembly check: 4 double-blank-line artifacts were found at chunk boundaries (one extra blank each) and collapsed to single blanks, matching the source's strict content/blank alternation. The pre-fix assembly is retained as `RF1a-n_pre-fix.txt` for provenance; `RF1a-n.txt` is the corpus of record.
- SHA-256 of corpus of record: `a2efccf33c0a424404542f672b75559fb22edf2ecd5305ee1fd012b8ab32ed06`
- No fetch gaps: all 27 chunks returned; every source line L0–L11289 is represented.

## Method

Script: `~/workspace/voynich/first_pass.py` (output: `first_pass_output.json`).

- Text lines: locus lines `<f...N,...>` (5,229 in the file; 5,183 carry words, the rest are empty-text loci such as circle labels). Page-header lines `<f...> <! ... $L=X ...>` (226) are not text; they set the Currier language for subsequent lines.
- In-line `{...}` comments and `<@H=n>` hand markers stripped; `<->` (plant-stem interruption) treated as a word break.
- Word breaks: `.` (definite), `,` (dubious), and `-` at line end. Definite and dubious breaks are treated equally in this pass.
- `?` (unreadable character): counted (115 occurrences), excluded from the character inventory; kept inside word tokens as transliterated.
- Bigram entropy: computed on within-word character pairs only (word boundaries not crossed). Both joint bigram entropy and conditional bigram entropy H(next | current) are reported.
- Zipf check: least-squares fit of log10(frequency) vs log10(rank) over ranks 1–500.
- A parsing bug was caught and fixed during this pass: multi-part folio names (e.g. f67r1, f68r2) were initially missed by the locus regex (1,071 lines affected). All figures below are from the corrected run, which matches independent line counts (226 headers, 5,229 locus lines).

## Results

- Word tokens: **36,393**
- Distinct word types: **7,970**
- Type/token ratio: **0.219**
- Mean word length: **5.05 characters**; maximum 20 (one token)
- Word-length histogram (length: count): 1:1026, 2:2327, 3:3274, 4:6445, 5:9004, 6:7165, 7:4301, 8:1776, 9:706, 10:237, 11:71, 12:41, 13:14, 14:3, 15:2, 20:1
- Total characters (excluding `?`): 183,763
- Character inventory (25 symbols, by frequency): o 23495, e 19105, h 17219, y 16994, a 14301, c 12810, d 12450, i 11404, k 10510, l 10141, r 7097, s 6966, t 6544, n 5972, q 5389, p 1584, m 1020, f 507, g 155, j 35, x 34, b 17, v 7, u 6, z 1
- Unigram character entropy: **3.87 bits/char**
- Bigram joint entropy: **5.73 bits/bigram**; conditional bigram entropy: **2.11 bits/char**
- Zipf slope (ranks 1–500): **−0.93** (intercept 3.54)

Top 20 words: daiin 812, ol 553, chedy 505, aiin 494, shedy 421, ar 399, or 360, chol 355, chey 334, dar 311, s 309, qokeedy 305, qokeey 304, qokain 274, qokedy 268, al 264, shey 261, qokaiin 259, dy 230, dal 225.

Currier language split (from page-header `$L=`):
- **A:** 11,368 tokens, 3,572 types. Top 10: daiin 486, chol 257, s 191, chor 179, shol 116, ol 114, chy 105, or 102, dy 102, sho 100.
- **B:** 23,206 tokens, 5,006 types. Top 10: chedy 502, ol 433, shedy 416, aiin 387, ar 311, daiin 306, qokeedy 305, qokain 270, qokedy 267, qokeey 261.
- **Unspecified** (pages whose headers carry no `$L=`): 1,819 tokens, 1,123 types. Top 10: ar 29, daiin 20, s 18, o 17, okeey 17, dy 16, dar 16, r 15, ? 14, aiin 14.

The A and B most-frequent-word lists differ clearly (e.g. `qokeedy`, `qokain`, `qokedy` are B-side staples; `chol`, `chor`, `shol`, `sho` are A-side staples; `daiin` leads A but ranks sixth in B), consistent with the known Currier A/B distinction.

## Caveats

- RF1a-n is one scholarly transliteration, not the manuscript itself. EVA is a stroke-based transcription system: its symbols map to pen strokes, and other transliterations (e.g. different EVA variants, or FSG/Currier alphabets) segment the same ink differently. Every statistic here is a statistic of this transliteration.
- Word boundaries are partly interpretive: the file distinguishes definite (`.`) from dubious (`,`) breaks; this pass treats them equally. Splitting or joining differently would move token/type counts.
- `?` marks characters the transcribers could not read (115). They are excluded from character statistics but retained inside word tokens, so a small number of word types differ only by an unreadable character.
- Trailing `-` at line end is treated as a word break per the task spec; in the manuscript such marks may indicate a word continuing on the next line, so a few tokens may be fragments.
- Currier A/B labels come from per-page headers; 1,819 tokens sit on pages with no `$L=` value and are reported as unspecified rather than assigned.
- Entropy figures are descriptive statistics of this text under this parsing. They are in the range reported in the literature for Voynichese (notably the low conditional bigram entropy, ~2.1 bits/char), but they establish nothing about meaning, language, or authorship.
- Nothing here is a decipherment or a reading of any word.

## Files

- Corpus of record: `~/workspace/voynich/RF1a-n.txt` (11,290 lines)
- Pre-fix assembly (provenance): `~/workspace/voynich/RF1a-n_pre-fix.txt`
- Analysis script: `~/workspace/voynich/first_pass.py`
- Raw output: `~/workspace/voynich/first_pass_output.json`
