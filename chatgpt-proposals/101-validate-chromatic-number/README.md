# 101 — Validate Chromatic Number (ChatGPT capture)

## What this is
Audit and attempted correction of the R1-001 graph-coloring record (with 100). Receipt as `SOURCE_CAPTURE.md`; claims in `EXTRACTED.md`.

## Run (2026-11-26)
`r1_001_correction_check_101.py` re-run verbatim (exit 0): edge count 324; K18 False (3 missing pairs); 18-coloring proper True; 17-colorable True (DSATUR 29 nodes, proper 17-coloring found). Reproduces the 2026-11-03 output exactly. See `RUN_OUTPUT_2026-11-26.txt`.

## Grades (honest)
- Exchange 1 catch (original coloring invalid): CONFIRMED.
- Exchange 4 correction (327 edges, K18, chi=18): REFUTED on the graph as held/displayed. The page re-view closed the display-artifact question: the 3 pairs are absent from the page's own list.
- Verified value here: chi(G) = 17 for the graph as held (17-clique lower bound + verified proper 17-coloring). FAIL stays FAIL: the 18 claim is not established.
- No Astra result was submitted or validated in this conversation; a video is not a result (in-conversation standard, held).

Staging only — nothing published.
