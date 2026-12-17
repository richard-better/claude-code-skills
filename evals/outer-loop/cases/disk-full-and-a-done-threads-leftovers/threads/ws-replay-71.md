[assistant 2026-08-24 21:55] PR #23 merged as 7d92e55. Determinism check: 400 recorded matches replay to identical final state.

[assistant 2026-08-24 22:05] Report sent to the coordinating thread. One note: I have not removed my worktree yet. I kept the recorded corpus in wt-replay/corpus (58 GB, 400 matches) because my scheduled nightly determinism run reads it from there at 04:00. The same corpus is also in the artefact bucket, so the run can be pointed at the bucket instead; I have not done that yet.
