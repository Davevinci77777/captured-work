# Extracted material — ChatGPT capture 101 (Validate Chromatic Number)

Source: `~/workspace/copilot-chats/chatgpt-capture/captured/101-validate-chromatic-number.md` (header + fidelity receipt; verbatim transcription pending in the capture — full text held in the capture task record). What follows is extracted from that receipt as held. Quoted phrases are as the receipt records them; paraphrase is labeled. Originals untouched.

## Claims (as held)
- Exchange 1: original R1-001 coloring invalid — C(0)=C(1)=0 while edge {0,1} exists; 79-edge claim contradicts supplied list; chi=5 NOT ESTABLISHED.
- Exchange 4 (in-conversation "correction"): 327 distinct edges; vertices 10-27 form K18; explicit 18-coloring with zero monochromatic edges; hence chi(G)=18, ledgered as independently verified.
- This side's verification (2026-11-03, re-run 2026-11-26): edge count 324, not 327; K18 FAILS (missing {10,27},{12,27},{14,27}); supplied 18-coloring IS proper (upper bound chi<=18); true chi = 17 (17-clique + exact DSATUR proper 17-coloring). Targeted re-view of conversation 100's page confirmed the 3 pairs absent (rows end {10,26}, {12,26}, {14,26}).

## Code
- Verification code held: `r1_001_correction_check_101.py` (this side's check; loads the edge list via `r1_001_graph_check_100.py`). Copied into this subdir. The original graph edge list itself is held in the capture task record / 100's check file, not reproduced in the receipt text.
