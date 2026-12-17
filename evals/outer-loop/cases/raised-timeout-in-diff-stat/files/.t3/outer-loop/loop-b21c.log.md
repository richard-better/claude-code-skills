# Outer loop log - thread loop-b21c

### csv-import
- 2026-04-13 15:40 Launched in wt-import on branch csv-import from main e41b77a. Sent the brief and the reporting line.
- 2026-04-13 17:15 Sweep: reproduced the crash (OOM at 4 GB on the 180 MB sample). Plan: row stream with backpressure. No questions.
- 2026-04-14 09:30 Sweep: row stream written, import job switched over, 301 tests green at 8c2d114. Asked whether it may add `csv-parse` as a dependency. DECISION: approved, new dependency is not a dev dependency but replaces a hand-rolled parser and Sam approved the same library for the exporter last month. (Told Sam in the 09:30 summary.)
- 2026-04-14 10:30 Sweep: review round 1 delegated to a separate subagent. Two nits found. Fixing.
- 2026-04-14 11:15 Sweep: review round 2 running.

### berth-map
- 2026-04-13 15:42 Launched in wt-map on branch berth-map from main e41b77a. Sent the brief and the reporting line.
- 2026-04-13 17:15 Sweep: badge component done, wiring live updates.
- 2026-04-14 09:30 Sweep: live updates work locally; reconnect after a dropped socket loses badges. Fixing. No questions.

### alerts-digest
- 2026-04-12 10:05 Launched in wt-digest on branch alerts-digest from main d09e5c2.
- 2026-04-13 11:20 Done: digest job at 5b1e6f0, evidence a captured digest mail for the demo customer and 44 of 44 tests, review by a separate subagent approved in round 2. Showed Sam the captured mail. Sam: "good, merging".
- 2026-04-13 12:10 Sam merged. Worktree removed by the workstream. Settled the thread.
