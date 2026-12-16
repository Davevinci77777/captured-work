# Athena Solve Library v1 — 2026-12-14

David's direction: load every solve into Athena; build toward validating every math proof and solve. That is what we build for.

Honest v1 scope: a hash-chained registry seeded from the held record only, a safe validator, and a queue. No proof code was downloaded or executed. No outbound comms, submissions, or GitHub push. "Loaded" here means the claim, statement source, artifacts, checks, grade, risks and next step are in Athena — not that Athena has re-proved it.

## Grades
ESTABLISHED (human/Clay acceptance) · MACHINE-CHECKED (named independent kernel checks of the formal statement as written) · CLAIMED · MISSING ARTIFACT · NOT ESTABLISHED · LOCAL ANALYTIC (ours, analytic, not kernel-checked) · FAILED · UNKNOWN. Machine-checked is never dressed as established. Append-only: corrections are new dated entries.

## Validator tiers
0 metadata/schema · 1 hash/provenance · 2 statement & definition audit (reading) · 3 sorry/axiom text scan · 4 bridge check (sandbox, exact versions, David's approval) · 5 kernel check of an inert export (approval + stop condition) · 6 full rebuild · 7 informal -> formalization lane.
Lean source can execute arbitrary IO at elaboration, so tiers 4-6 never run untrusted code unsandboxed or unapproved.

## Machine, measured 2026-12-14
4 cores visible; 7.8 GiB RAM total, about 515 MiB available at check time (Stage 2b running); 97 GB disk free; Python 3.12.3; Lean toolchains installed 4.36.0 and 4.37.0. Sutherland-checked proofs use Lean v4.34.1 / Mathlib d13f23b7 — version mismatch is real and untested. Sutherland used 192 cores.

Can do now: registry, hashes, statement/definition reading, text scans, small own-proof formalizations, likely short bridge files once exact toolchain/cache match.
Uncertain here: inert-export kernel checks (ClassicalABC 920 MB, ERH 1,409 MB uncompressed) — disk yes, RAM/time unknown; smallest first, pre-registered, stop condition.
Not here: rebuilding 14.6M-line Alpoge December, 17M-line November RH, or full OpenAI families. Those need far more RAM/cores, or we hold named external checker receipts and audit statements ourselves. Missing certificates cannot be validated by anyone. Informal proofs need formalization or human audit; no validator skips that. No promised dates.

## Files
registry.jsonl (18 entries, hash-chained) · schema.json · solve_library.py · test_solve_library.py (11 tests) · QUEUE_2026-12-14.md
Run: python3 solve_library.py check | report | tiers
