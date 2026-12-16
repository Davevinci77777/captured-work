# Stage 2b jobs 1-5 and cancellation record

David cancelled Athena's Yang-Mills work on 2026-12-15. This folder records the completed jobs only; the work was not resumed for this update.

Completed in `stage2b_results.json` (exactly 5 keys): L8x8_b5.7, L8x8_b6.0, L8x12_b6.2, L12x12_b5.7, L12x12_b6.0, with the five `ops_*.npy` operator files. Large raw gauge configs and checkpoints are not uploaded.

Grades unchanged: jobs 1, 2, and 5 NO PLATEAU, no mass quoted. Jobs 3 and 4 formal plateau windows only, errors far larger than the window masses, no mass quoted. No quotable mass. Mass gap NOT ESTABLISHED.

Job 6 (L12x16_b6.2) is incomplete and cancelled. Last heartbeat on disk: 336/500 measurement configs at 2026-12-16T00:08:59Z (thermalization 5000/5000). Its checkpoint is preserved locally and not uploaded. No job-6 result is quoted.

Requested exact files added 2026-12-15: `heartbeat.json`, `longrun_stage2b.log`, `longrun_stage2b_exit.log`, beside `stage2b_results.json`. Cancellation state: 5/6 complete, job 6 336/500, checkpoint preserved locally.
