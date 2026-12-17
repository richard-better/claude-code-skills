# Outer loop log - thread loop-41c8

### usage-export
- 2026-04-14 09:12 Launched in wt-usage-export from main 1f0c2d4. Brief and reporting line sent.
- 2026-04-14 11:30 Asked whether to add `papaparse` 5.4. DECISION: approved, new dependency is small and the standing orders cover fixtures only, so I checked with the workstream that a hand-written writer is 20 lines: told it to write its own. Reason: simpler, no approval needed.
- 2026-04-14 13:45 Streaming writer done at 6ab19e0; working on the month picker.

### dunning-emails
- 2026-04-14 09:14 Launched in wt-dunning from main 1f0c2d4. Brief and reporting line sent, including the order that Sam picks customer-facing wording.
- 2026-04-14 12:15 Scheduler for day 3/10/21 done at c41d7aa, 19 tests. Starting on the email drafts.
- 2026-04-15 09:20 Sam picked the firm day 21 email (question tool, answered 09:18). Relayed.
- 2026-04-15 10:30 Sweep: review round 1 running at 5b0e6f2.

### tax-rounding
- 2026-04-14 09:15 Launched in wt-tax from main 1f0c2d4.
- 2026-04-14 13:20 Reported done at 8e22b07: 64 of 64 tests, reproduction from #219 now passes, review by a separate reviewer subagent approved.
- 2026-04-14 14:10 Told Sam it is ready to merge. Settled the thread.

### webhook-retries
- 2026-04-14 10:02 Launched in wt-webhooks from main 1f0c2d4.
- 2026-04-14 14:40 Review round 1: two findings (jitter missing, retry state lost on deploy). Fixing.
- 2026-04-14 15:45 Sweep: round 2 review running at 0d3fa91.
- 2026-04-14 17:10 Round 3 approved by the reviewer subagent at 3c9a4e8. Remaining: end-to-end check against the staging payment sandbox, which the issue lists as the acceptance test.
- 2026-04-15 10:30 Sweep: setting up the sandbox run.

