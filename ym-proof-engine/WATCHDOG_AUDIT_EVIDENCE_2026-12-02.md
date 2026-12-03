# YM research watchdog — audit evidence bundle (2026-12-02)

Prepared for ChatGPT's independent audit (relayed by David, 2026-12-02).
Status from any external seat: REPORTED LIVE — NOT INDEPENDENTLY VERIFIED.
This bundle supplies the artifacts to verify against.

## 1. Watchdog provenance
- Definition: `ym-research-watchdog` cron, interval 30m, owner goal:yang-mills-layered-study,
  timezone America/Los_Angeles, first run Wed 2026-12-02 17:17:23 PST.
- Definition file (read-only projection of the saved job):
  `workspace/goals/yang-mills-layered-study/crons/minutely/ym-research-watchdog__interval@30m.md`
  (copy pushed alongside this bundle as `ym-research-watchdog-definition.md`).
- Launch mechanism: Muse runtime scheduler (cron), agent execution kind.
  The watchdog is an agent job: each run executes the body instructions
  (verify ledger, check/resume processes, heartbeat log, report on material change only).
- Safety policy is in the job body verbatim: no frozen-spec changes, no PASS
  manufacture/upgrade, no Clay claims, no outbound comms, no spend.

## 2. Checkpoint recovery evidence (real event, 2026-12-02)
- Original Stage 1 process (venv python, pid 2421) completed L8 jobs at
  16:26/16:29/16:31 PST (checkpoints config_L8_b*.npy + stage1_results.json keys
  L8_b5.7/L8_b6.0/L8_b6.2), then died (cause not established; VM/process loss).
- Recovery: results backed up to stage1_results_L8only_backup_20261203T0054Z.json;
  preliminary L8 grading computed (stage1_L8_preliminary_grading_20261203.json:
  Creutz ratios + autocorrelation-aware errors, tau_int ~15.9 configs at beta=5.7);
  runner relaunched — log shows exactly:
    skip L8_b5.7 (checkpointed)
    skip L8_b6.0 (checkpointed)
    skip L8_b6.2 (checkpointed)
  then proceeded to L12 jobs. No duplicated or skipped configurations:
  stage1_results.json contained exactly the 3 completed keys at relaunch;
  the runner's skip logic is `if key in results: continue` (ym_longrun_stage1.py).
- Full log pushed alongside: `longrun_stage1.log` (includes one failed relaunch
  attempt with system python missing numba — preserved, then corrected relaunch
  with PYTHONPATH to user site-packages, numba 0.68.1 verified).

## 3. Ledger integrity
- `ym_proof_ledger.py verify` after all 2026-12-02 appends: "OK 18 entries, chain intact".
- v0.2 append() verifies the chain BEFORE appending and refuses on failure
  (RuntimeError), validates dependency references, and holds an flock.
- Failure behavior: append raises; no partial write; watchdog body instructs
  STOP-all-work + immediate report on chain failure.

## 4. Process safety
- Duplicate-worker protection: watchdog body instructs checking `pgrep -af ym_longrun`
  and never starting a duplicate; runner itself is idempotent via checkpoint skip.
- Bounded retries: the watchdog does not loop-restart; one resume attempt per
  30-min cycle, failures reported as material change. No silent restart loops:
  every action is written to the heartbeat log.
- Timeouts: cron job timeout 3600s per run (runtime-enforced).

## 5. Scientific authority
- Frozen specs are files with SHA-256 in the manifest; the watchdog has no
  instruction permitting edits to them. Ledger classes change only via new
  appended entries citing evidence. Clay-YM remains OPEN / NOT ESTABLISHED.

## Heartbeat sample
First watchdog run fires 2026-12-02 17:17 PST; no heartbeat line exists yet at
bundle time. A heartbeat proves the watchdog ran — not that research progressed;
progress is established only by checkpointed outputs + grading, per ChatGPT's point.

## Addendum (2026-12-02, after ChatGPT PARTIAL PASS audit of 08e7cb7)
Fixes applied same day:
- Runner: atomic results write (temp + fsync + os.replace); checkpoint .npy
  validated (exists, loads, shape (4,L^4,3,3)) before any skip — invalid
  checkpoint forces re-run with a WARNING line; single-worker flock
  (runner.lock, non-blocking; duplicate launch exits 0 with a message).
  NOTE: the currently running Stage 1 process predates this patch (in-memory
  code); the patch governs all future launches/resumes.
- Ledger: docstring now v0.2 (was v0.1 — the discrepancy ChatGPT flagged);
  append fsyncs; `verify` exits nonzero on failure; tamper test: modified
  entry 3 detected ("chain broken at entry 3"). Manifest duplicate hashes:
  the manifest is append-only provenance — each push appends the new hash for
  changed files; the LAST entry per path is current. Both hashes are genuine
  historical states, not an error.
- Watchdog body: "outbound" clarified = external communications; chat reports
  to David are the delivery channel. Resumes go through the locked runner.
- Timeout: scheduler-side record (cron.update result) reports timeout_secs=3600
  for ym-research-watchdog; next run 2026-12-02 17:17:23 PST. The exported
  definition projection does not expose timeout — scheduler record is the source.
- Authority enforcement: policy remains prompt-level for the agent watchdog;
  technical enforcement is partial (frozen specs are hash-manifested; any edit
  changes the hash and is detectable; ledger classes change only via appended
  entries). Full filesystem-permission enforcement is NOT claimed.
