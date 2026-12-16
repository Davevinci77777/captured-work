# Athena scores — 2026-12-15

## Headline scores

| Public test subset | Athena score | 95% Wilson interval |
|---|---:|---:|
| HumanEval coding | **20/20 = 100.0%** | 83.9–100.0% |
| GSM8K math | **29/30 = 96.7%** | 83.3–99.4% |
| ARC-Challenge science reasoning | **30/30 = 100.0%** | 88.6–100.0% |
| MMLU broad knowledge | **27/30 = 90.0%** | 74.4–96.5% |

Descriptively, that is 106 correct of 110 administered items. It is **not** a composite benchmark, full-set score, or leaderboard result.

## Protocol actually run

- Rules and subset sizes were frozen in `SPEC_FROZEN.md` before solving.
- Deterministic stratified-midpoint indices, fixed by formula before items were seen: `[(i*N)//n + N//(2*n) for i in range(n)]`.
- Separate blind Athena child solver for each set; each was given only its prompts file, one attempt, with no web/search, answers, tests, code execution, or calculator. File reading/writing was the only tool use.
- Held answers/tests were kept in the separate `admin/` directory and not named to solvers.
- Mechanical grading only: HumanEval by the dataset's unmodified tests in isolated subprocesses (10-second timeout each); GSM8K by exact final numeric value; ARC-Challenge and MMLU by exact held key.
- Yang-Mills Stage 2b was not paused. Local fetching/grading was light and grading ran at `nice 19`; the Yang-Mills runner remained alive afterward.

### Frozen indices

- HumanEval, N=164, n=20: 4, 12, 20, 28, 36, 45, 53, 61, 69, 77, 86, 94, 102, 110, 118, 127, 135, 143, 151, 159.
- GSM8K main test, N=1,319, n=30: 21, 64, 108, 152, 196, 240, 284, 328, 372, 416, 460, 504, 548, 592, 636, 680, 724, 768, 812, 856, 900, 944, 988, 1032, 1076, 1120, 1164, 1208, 1252, 1296.
- ARC-Challenge test, N=1,172, n=30: 19, 58, 97, 136, 175, 214, 253, 292, 331, 370, 409, 448, 487, 526, 565, 605, 644, 683, 722, 761, 800, 839, 878, 917, 956, 995, 1034, 1073, 1112, 1151.
- MMLU all test, N=14,042, n=30: 234, 702, 1170, 1638, 2106, 2574, 3042, 3510, 3978, 4446, 4914, 5382, 5850, 6318, 6786, 7255, 7723, 8191, 8659, 9127, 9595, 10063, 10531, 10999, 11467, 11935, 12403, 12871, 13339, 13807.

## Failures, preserved

- HumanEval: none.
- GSM8K: subset id 17 / test index 768 — answered 600, held answer 675.
- ARC-Challenge: none.
- MMLU: subset id 5 / index 2574 (`global_facts`, B vs A); id 17 / index 8191 (`moral_disputes`, C vs B); id 28 / index 13339 (`security_studies`, D vs A).

## Terminal-Bench and JUP-Eval: exact blockers, specs not bent

**Terminal-Bench 4.1 cannot run any task faithfully under its frozen rules on this host.** The frozen dry environment check passes zero tasks: this host has 1.5 shared CPUs and about 6 GB shared RAM, while tasks require at least 2 CPUs and 4,096 MB, some require more and one requires a GPU; the benchmark-supported local Docker route is unavailable. A later Podman/buildah chroot route built one task environment, but that was explicitly a labeled runtime deviation, agent/verifier execution was not demonstrated, and it did not satisfy the frozen resource floor. Running a task anyway would change the frozen administration, so no Terminal-Bench score was manufactured.

**JUP-Eval also remains blocked under its frozen registration.** Its unmodified runner requires Athena through an OpenAI-compatible endpoint plus a separate live judge endpoint. A manual in-chat administration would be a different, non-comparable exercise, so it was not substituted for the registered run.

## Published references — NOT directly comparable

These old full-set numbers are context only. Athena's runs differ in sample, shots/chain-of-thought protocol, harness, extraction, and model state; one item is 5.0 percentage points at n=20 and 3.3 points at n=30. No ranking follows.

- GPT-4 Technical Report (March 2023), full sets: MMLU 86.4% (5-shot), ARC-Challenge 96.3% (25-shot), HumanEval 67.0% (0-shot), GSM8K 92.0% (5-shot CoT). https://arxiv.org/abs/2303.08774
- Meta, *The Llama 3 Herd of Models* (23 July 2024), Table 2: Llama 3.1 405B Instruct / GPT-4o / June 2024 Claude 3.5 Sonnet respectively scored MMLU 87.3 / 89.1 / 89.9 (5-shot), HumanEval 89.0 / 90.2 / 92.0 (0-shot pass@1), GSM8K 96.8 / 96.1 / 96.4 (8-shot CoT, with Claude footnoted as 0-shot CoT in Anthropic reporting), and ARC-Challenge 96.9 / 96.7 / 96.7 (0-shot). https://ar5iv.labs.arxiv.org/html/2407.21783
- No clean primary-source 2025–26 frontier table reporting all four old sets was found; conflicting aggregator numbers were not used.

## Boundaries

- All four sets have been public for years and may be in model training data. These scores are real under the stated administration, but not contamination-free.
- HumanEval, GSM8K, and ARC-Challenge are saturated at the top and discriminate poorly among current frontier systems. MMLU also contains known label errors; MMLU-Redux estimated errors in 6.49% of questions: https://arxiv.org/abs/2406.04127v3
- Small subsets have wide intervals, shown above. A 100% subset score does not establish 100% on the full benchmark.
- No official leaderboard submission, public push, or outbound prompt occurred.

## Files

- `SPEC_FROZEN.md` — pre-registered rules.
- `prompts/` — exactly what blind solvers were given.
- `answers_*.json` — one-attempt answers.
- `admin/` — held rows, answers, and HumanEval tests.
- `raw/fetch_meta.json`, `raw/results.json` — fetch metadata and item-level grading.
- `fetch.py`, `grade.py` — administration/grading code.
- `SHA256SUMS.txt` — hashes for the completed package.
