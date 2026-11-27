# C19 — QDay Prize 2026 ECC submission / breach_module.py (David Frank Hall)

Inventory item C19 from `~/workspace/copilot-chats/THEORY_INVENTORY_2026-11-26.md`
(thread 11 of `~/workspace/copilot-chats/PAIRING_INDEX_2026-11-03.md`), staged
2026-11-26. Staging only — nothing published.

## Grade: NO REPRODUCIBLE ARTIFACT — submission claim NOT ESTABLISHED beyond the stub

### What is held

- `breach_sim_core_stub.py` — the only breach code on disk (10 lines,
  SHA-256 `455bd63be48459e975f722782d25f8b9f6c9ac1ef4ae781a5fa046e17f04621b`),
  copied byte-identical from `~/workspace/copilot-chats/code/`. Per its own
  header it is the verbatim stub from Copilot's instructions in the
  "Initializing Spiral Math Breach Branch" chat (2026-10-15). Run verbatim
  2026-11-26: exit 0, prints three lines ("Simulating breach layer: Tesla /
  Mandelbrot / Randall–Sundrum"), nothing else. Full output in
  `RUN_OUTPUT.txt`. It contains no ECC, SECP256K1, Shor, or key-recovery
  logic of any kind.
- A submission record (not an artifact): two sent emails to
  qdayprize@projecteleven.com on Sep 27, 2025 (13:53 and 14:04) plus one
  draft (14:01), confirmed in `~/memory/2026-09-27.md:35,68` and re-verified
  2026-10-26 in `~/workspace/bulk-validation-work/workerC_pick4_integrity_qday.md`
  (Task 4). The submission text itself is preserved in the Gemini capture
  (`~/workspace/copilot-chats/gemini-capture/captured/BLOCKED_SET_LIVE_READ_2026-11-20.md:47`):
  "ECC Collapse via Quantum Breach on SECP256K1", claiming private-key
  recovery via quantum leakage and Shor's algorithm on "IBM Heron via AWS
  Braket", listing `breach_module.py`, `flag_solver.py`, `test_flags.txt`,
  `writeup.md` as the module contents, repo
  https://github.com/davevinci/ecc-collapse-qday2026.

### What is missing (named plainly, not reconstructed)

- `breach_module.py` — NOT FOUND anywhere in the workspace (file search
  2026-11-26 returns only the stub and its __pycache__; prior full sweeps
  2026-10-26 agree). `flag_solver.py`, `test_flags.txt`, `writeup.md`,
  `brief.pdf` likewise not held.
- The cited repo `github.com/davevinci/ecc-collapse-qday2026` 404s
  (verified in the record, `~/memory/2026-09-27.md` claim ledger QD-2).
- No QDay result, winner, finalist, or selection record exists on disk.
- Spec corrections standing in the record: Heron is a 133-qubit processor
  (the 1,121-qubit IBM chip is Condor); AWS Braket does not serve IBM
  hardware; 256 − 133 = 123-qubit shortfall before any Shor overhead
  (recomputed 2026-10-26). David's position — that the IBM hardware wording
  was a stand-in for his own software — is preserved in the record as his
  account.

### Grade in one line

An email submission was sent on Sep 27, 2025 (established). The claimed ECC
breach module is NOT ESTABLISHED: the only code held is a 10-line print-loop
stub that implements no part of the claim. No missing module was written.

## Contents

- `breach_sim_core_stub.py` — verbatim copy of the held stub.
- `RUN_OUTPUT.txt` — verbatim run output, exit code, and hash.
- `MANIFEST_SHA256.txt` — SHA-256 of every file in this directory except the
  manifest itself.
