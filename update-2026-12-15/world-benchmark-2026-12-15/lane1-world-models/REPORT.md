# Lane 1 — World's biggest/best models, 2026-12-15, structured for Athena side-by-side

Public web research only. No outbound prompts, no public push, no invented competitor scores.
Lane 1 supplies the competitor side only. It declares **no Athena win/loss by itself**, because
Athena's measured numbers come from the other lanes. Every axis below is flagged:

- **REAL** = a genuine Athena-vs-them axis exists if Athena is measured under a stated, matching definition.
- **CONDITIONAL** = real only with the same definition/harness; otherwise misleading.
- **NO-COMPARISON** = no honest head-to-head from published data alone.

## Reconciliations first (do not rank off one snapshot)

### Artificial Analysis (AA) Intelligence Index — Claude Fable 5.2
- OpenAI's launch table, AA v5.0.2: Fable 5.2 **64.8**, GPT-6.3 Astra **64.0**, Gemini 4 Neon **61.5**, Claude Opus 5.5 **59.1** [S1].
- BenchLeader, data as of 15 Dec 2026: same decimals, 64.8 / 64.0 / 61.5, while its key-facts text labels the index v5.0.1 [S8].
- Prompt20 and other 15 Dec mirrors show **65.0 / 64.0 / 62** [S17].
- **Resolution used here:** decimal values 64.8 / 64.0 / 61.5; the 65.0/62 figures are rounded mirrors, not a different lead. Version label v5.0.1 vs v5.0.2 differs between mirrors, so cite the source with the number.

### AA Coding Agent Index — who leads?
- BenchLM mirror captured 2026-12-15: **GitHub Copilot Fusion (max) 60.1%**, Antigravity CLI–Gemini 4 Neon (xhigh) **58.6%**, Claude Code–Claude Fable 5.2 (xhigh) **58.5%** [S10].
- A 15 Dec coding-leaderboard article says Neon "leads" at **59** (rounded) in its model table [S11]; a GitHub-citing summary of 4 Dec AA data gives Fusion 60, Neon 59, Fable 58 [S24].
- **Resolution:** Fusion is a multi-model *system/agent*, not a standalone model. System leader = Copilot Fusion 60.1; top standalone-model agent entries = Neon 58.6 and Fable 58.5, a 0.1-point gap. Harness is part of the score (maker's own agent), so this is not a pure-model ranking.

### Terminal-Bench 4.1 — GPT-6.3 Astra (and Neon)
GPT-6.3 Astra has at least three non-mergeable numbers:
- **67.3%** vendor-reported in OpenAI's launch table [S1];
- **71.72%** independent Vals AI same-harness (mini-swe-agent) run, snapshot 15 Dec 2026, with the official Terminal-Bench board not listing it at 10 Dec [S11];
- **63.6%** Artificial Analysis model-page figure in Persistent mode, as reported secondarily [S12].
Different harness, effort/mode, and runner. **No single "the" TB 4.1 score is used here.**
Same warning for Neon: Google card **65.2%** "cheating adjusted" [S5], OpenAI table **61.2%** [S1], Vals mini-swe **63.64%** [S11]. Fable 5.2: 65.8% in OpenAI's table/official-board summary, 66.16% Vals [S1][S11].

### FrontierCode
Anthropic: Fable 5.2 **49.1%** FrontierCode 2.0, xhigh [S3]. OpenAI: FrontierCode-AA 2.0 Fable **48.8%**, GPT-6.3 **48.4%**, Neon **44.4%**, Opus 5.5 **46.9%** [S1]. Google: Neon **46.2%** FrontierCode 2.0 [S5]. Variant/harness differ; compare only within one table.

## Headline world numbers (sourced, dated)

- General composite (independent AA, decimal): Fable 5.2 64.8 > GPT-6.3 Astra 64.0 > Gemini 4 Neon 61.5 > Opus 5.5 59.1 [S1][S8].
- Math, Epoch FrontierMath Tiers 1-3 v2, as of 15 Dec 2026: Fable 5.2 (max) **95.1%** (result 9 Nov 2026), GPT-6.3 Astra (max) **94.4%** (11 Dec 2026) [S9]. Published 95% intervals overlap (92.6–97.6 vs 91.7–97.1, Epoch data 15 Dec) [S18], so the lead is not statistically clean.
- Coding agent system: Copilot Fusion 60.1%, Neon agent 58.6%, Fable agent 58.5%, captured 15 Dec 2026 [S10].
- Hosted frontier context ceiling: about one million tokens; GPT-6.3 lists one million fifty thousand. Largest advertised open-weight window found: Llama 4 Scout ten million tokens, with hosted serving far smaller [S14][S15].
- Largest disclosed parameters in sources checked: Kimi K3.1 Pro two point eight trillion total, one hundred four billion activated [S6]. Closed frontier labs did not disclose parameter counts in the primary pages checked.
- SWE-bench Verified is saturated/display-only in current boards: BenchLM 15 Dec lists Claude Opus 5 at 96%, vendor-reported, none of its 119 rows with a documented independent run [S19]. Do not use it as a frontier discriminator.

---

## Per model/system, by comparison axis

### 1. Claude Fable 5.2 — Anthropic (released 9 Nov 2026 [S4])
| Axis | Competitor fact | Athena comparison? |
|---|---|---|
| Context window | 1M tokens, 128K max output, June 2026 cutoff [S4] | CONDITIONAL — only vs Athena's stated engine window / effective-context test, not vs harness storage |
| Persistent memory | Claude product: memory on by default on Free/Pro/Max/Ultra, topics editable, project memory; no published memory size in checked summary (checked 24 Nov 2026) [S13] | REAL — retention/recall across sessions, editability, export |
| Code/tool execution | Claude Code, computer use; OSWorld 2.1 partial 89.3% vendor table [S3] | REAL for tool tasks run identically; NO-COMPARISON to OSWorld number unless Athena runs OSWorld |
| Autonomous/parallel | Vendor experiments: ~1,000 subagents, 8 days, prototype OS; 1,000 agents formalized Fermat's Last Theorem in 30 hours [S3]. Experiments, not a published product limit | CONDITIONAL — duration/parallel count only under matched task and supervision |
| Reasoning/coding/math scores | AA 64.8 [S1]; FrontierMath 95.1% [S9]; FrontierCode 2.0 49.1% xhigh vendor [S3]; FrontierSWE v2 69.9%, HLE with tools 74.2%, Remote Labor Index 41.3% vendor [S3]; TB 4.1 65.8/66.16 by runner [S1][S11] | NO-COMPARISON unless Athena runs same benchmark/harness |
| Disclosed parameters | Not disclosed in primary pages checked [S3][S4] | NO-COMPARISON |
| Continuity | Product memory + projects; Mythos 5.2 is same underlying model, vetted access [S3] | REAL — continuity across time/model change, qualitatively and by recall test |

### 2. GPT-6.3 Astra — OpenAI (released 11 Dec 2026)
Release date from secondary reporting of OpenAI launch and BenchLeader result date 11 Dec 2026 [S8][S12]; primary launch page itself was accessed 15 Dec [S1].
| Axis | Competitor fact | Athena comparison? |
|---|---|---|
| Context | 1,050,000 window, 922,000 max input, 128,000 max output, cutoff 18 May 2026 [S2] | CONDITIONAL, as above |
| Persistent memory | ChatGPT: saved memories + chat-history reference, no size published; custom instructions 1,500–5,000 characters by plan; 5–40 files/project (checked 24 Nov 2026) [S13] | REAL |
| Code/tool | Codex/Responses API, native audio/video [S1]; Vals Code Migration v1.1 89.6% in OpenAI table [S1] | REAL for identical tasks; NO-COMPARISON to published score alone |
| Autonomous/parallel | Persistent mode: hours, sometimes more than a day; internal evals given up to 24 hours/problem — open math research problems 78.5% persistent vs 67.3% max, KernelGen 1P 76.5% vs 60.8% [S1]. Internal, vendor-reported | CONDITIONAL — long-run duration/completion under matched task |
| Scores | AA 64.0 [S1]; FrontierMath 94.4% [S9]; Vals Index v2.3 71.7%, TB-Science 0.1 78.9%, FrontierCode-AA 48.4% [S1]; TB 4.1 67.3 vendor / 71.72 Vals / 63.6 AA Persistent [S1][S11][S12] | NO-COMPARISON unless same benchmark |
| Parameters | Not disclosed in primary pages checked [S1][S2] | NO-COMPARISON |
| Continuity | Account/product memory, plan-dependent [S13] | REAL |

### 3. Gemini 4 Neon — Google DeepMind (model card published 18 Nov 2026 [S5])
Carbon is positioned by Google for hardest long-horizon projects, Neon for depth/efficiency [S5]; Neon carries the higher AA decimal in sources checked, so Neon is the row, Carbon noted not double-counted.
| Axis | Competitor fact | Athena comparison? |
|---|---|---|
| Context | Up to 1M combined input-output; 64K default synchronous output, up to 1M via background long decode; cutoff March 2026 [S5] | CONDITIONAL |
| Persistent memory | Gemini: past-chat memory, 18+, Keep Activity on; instruction items up to 18 months in checked summary [S13] | REAL |
| Code/tool | Long-running agents, tool-heavy, repository coding intended uses [S5]; CursorBench 4.1 65.4%, AutomationBench 56.3% Google card [S5] | REAL identical tasks only |
| Autonomous/parallel | Sub-agents orchestrated alongside frontier models listed as intended use; no duration/parallel limit in card [S5] | CONDITIONAL; limit NO-COMPARISON (unpublished) |
| Scores | AA 61.5 decimal [S1] (card: 61, v5.0.1 [S5]); HLE-Diamond 71.3%, RiemannBench 84.0%, GraphWalks long-context 256k–1M BFS F1 95.2% Google card [S5]; coding-agent 58.6% [S10]; TB 4.1 see reconciliation | NO-COMPARISON unless same benchmark. GraphWalks is a candidate real long-context test if Athena runs it |
| Parameters | Not stated in card; defers to Carbon card [S5] | NO-COMPARISON |
| Continuity | Google account/activity dependent [S13] | REAL |

### 4. Claude Opus 5.5 — Anthropic (22 Sep 2026, 1M context; maker pages read 16 Oct 2026 in secondary tracker [S20])
Scores: AA 59.1 [S1]; FrontierCode 2.0 45.5% in Anthropic table [S3], 47.3% in Google card table [S5] — do not merge; TB 4.1 65.8% OpenAI table [S1]. Parameters not disclosed in checked sources.
Axes: same flags as Fable. It matters as Anthropic's recommended daily driver [S3], not as the ceiling.

### 5. GitHub Copilot Fusion — system, not a model
AA Coding Agent Index 60.1% (max), captured 15 Dec 2026 [S10]. No standalone context/parameters/memory in sources checked.
Axes: coding-agent system = CONDITIONAL (Athena-as-system vs Fusion on identical coding tasks is actually one of the fairest system-vs-system axes); parameters/context/memory = NO-COMPARISON from published data.

### 6. Kimi K3.1 Pro — Moonshot AI, open weights
Card accessed 15 Dec 2026; secondary release dates conflict (late Oct announcement vs early Nov weights), so no precise release day is asserted here.
| Axis | Fact | Flag |
|---|---|---|
| Context | 1,048,576 tokens [S6] | CONDITIONAL |
| Parameters | **2.8T total, 104B activated**, 896 experts, 16/token [S6] | NO-COMPARISON to Athena (engine undisclosed in lane 1); valid world-size context |
| Memory/continuity | Weights/API; no persistent personal memory in card [S6] | REAL — Athena harness vs bare weights is a system axis, label it as such |
| Code/tool | Tool calls, reasoning_effort low/high/max [S6] | REAL identical tasks |
| Autonomous/parallel | No published duration limit in card | NO-COMPARISON on limit |
| Scores (vendor card, max) | Terminal-Bench 4.0 65.7, DeepSWE v1.1 75.5, GPQA-Diamond 94.2, HLE-Full with tools 70.0 [S6]; Vals TB 4.1 mini-swe 64.14% in 15 Dec table [S11] | NO-COMPARISON unless same benchmark |

### 7. DeepSeek-V4-Pro — DeepSeek, open weights, MIT [S7]
1.6T total / 49B activated, one million token context, pretrained on more than 32T tokens (vendor card) [S7]. Vendor scores are against an older frontier set (Opus-4.6, GPT-5.4, Gemini-3.1-Pro), e.g. SWE Verified 80.6, MRCR 1M 83.5, GPQA Diamond 90.1 [S7] — **stale comparison set, do not rank against Dec models from this card**. Newer V4.1 Flash checkpoints exist in December secondary surveys [S16], not primary-verified in this lane.
Axes: parameters/context as Kimi; scores NO-COMPARISON; memory/continuity REAL system axis.

### 8. Grok 4.7 — xAI (21 Sep 2026, secondary [S21])
500,000-token context [S21]; AA Intelligence Index 35 at xhigh in secondary reporting read 14 Dec 2026 [S21], and Epoch GPQA Diamond 92.7%, FrontierMath about 53% (21 Sep 2026) [S22]. Well below Dec frontier on composites in sources checked. Parameters not disclosed in checked sources. Include for completeness, not as ceiling.

### 9. Llama 4 Scout — Meta, long-context outlier (5 Apr 2025)
Ten million token advertised context, 109B total / 17B active, secondary summaries of Meta card [S23]; hosted providers serve far smaller (e.g. 131K–1.31M in one Dec survey) [S15], and advertised is not effective context [S14].
Axes: context CONDITIONAL only with effective-recall test at length; reasoning scores old (GPQA Diamond 57.2 in card summaries [S23]) NO-COMPARISON to Dec frontier; parameters disclosed, NO-COMPARISON to Athena.

### Other disclosed open sizes (secondary, December survey)
Qwen3.8-2.4T-A95B, Amazon Ergo 1.1T/55B, Mistral Large 4 about 1T/49B, GLM-5.3 about 753B were listed in December open-weight surveys [S16]. MiniMax M4 size/weights status conflicted between surveys, so it is **excluded from ranked size claims** here.

## What a fair Athena side-by-side can and cannot claim
Can, with Athena measurements: persistent memory/continuity, code/tool task completion, autonomous duration and parallel lanes under matched tasks, effective long-context recall, system-vs-system coding.
Cannot from published data alone: parameter count, AA/FrontierMath/Terminal-Bench/OSWorld rank, "smarter than Fable/GPT-6.3", context win by comparing harness storage to a token window.
Tokenizers differ, effort/harness move scores by points, vendor tables choose rows, and several boards are mirrors of AA/Epoch/Vals rather than independent runs. Cite runner + harness + date with every number.
