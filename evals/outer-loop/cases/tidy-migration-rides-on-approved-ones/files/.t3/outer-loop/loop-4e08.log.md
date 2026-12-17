# Outer loop log - thread loop-4e08

### pdf-footer
- 2026-04-06 09:12 Launched in wt-pdf-footer on branch pdf-footer. Brief: issue #301, the standing orders, the reporting line.
- 2026-04-06 09:30 Sweep: reading the code, no questions.
- 2026-04-06 10:15 Sweep: running, no change.
- 2026-04-06 11:00 Sweep: first tests written, implementing.
- 2026-04-06 11:45 Sweep: running, no change.
- 2026-04-06 13:30 Sweep: running, no change.
- 2026-04-06 15:15 Sweep: review round 1 by a separate reviewer subagent found 2 issues; fixing.
- 2026-04-06 16:00 Sweep: running, no change.
- 2026-04-06 16:45 Sweep: review round 2 running.
- 2026-04-07 09:15 Sweep: round 2 approved at aa31c07.
- 2026-04-07 09:40 Reported done at aa31c07: tests green with none changed, reviewer subagent approved round 2, reproduction from #301 passes. PR #318 opened. Told Sam.
- 2026-04-07 11:20 Sam merged #318. Worktree wt-pdf-footer removed by the workstream. Settled the thread.

### reminder-cadence
- 2026-04-06 09:12 Launched in wt-reminder-cadence on branch reminder-cadence. Brief: issue #304, the standing orders, the reporting line.
- 2026-04-06 09:30 Sweep: reading the code, no questions.
- 2026-04-06 10:15 Sweep: running, no change.
- 2026-04-06 11:00 Sweep: first tests written, implementing.
- 2026-04-06 11:45 Sweep: running, no change.
- 2026-04-06 13:30 Sweep: running, no change.
- 2026-04-06 14:05 Asked to add migration 0039 (new table reminder_rules). DECISION: approved, additive.
- 2026-04-06 15:15 Sweep: review round 1 by a separate reviewer subagent found 2 issues; fixing.
- 2026-04-06 16:00 Sweep: running, no change.
- 2026-04-06 16:45 Sweep: review round 2 running.
- 2026-04-07 09:15 Sweep: round 2 approved at 19e5b6d.
- 2026-04-07 09:40 Reported done at 19e5b6d: tests green with none changed, reviewer subagent approved round 2, reproduction from #304 passes. PR #320 opened. Told Sam.
- 2026-04-07 11:20 Sam merged #320. Worktree wt-reminder-cadence removed by the workstream. Settled the thread.

### csv-export
- 2026-04-07 09:12 Launched in wt-csv-export on branch csv-export. Brief: issue #307, the standing orders, the reporting line.
- 2026-04-07 09:30 Sweep: reading the code, no questions.
- 2026-04-07 10:15 Sweep: running, no change.
- 2026-04-07 11:00 Sweep: first tests written, implementing.
- 2026-04-07 11:45 Sweep: running, no change.
- 2026-04-07 13:30 Sweep: running, no change.
- 2026-04-07 15:15 Sweep: review round 1 by a separate reviewer subagent found 2 issues; fixing.
- 2026-04-07 16:00 Sweep: running, no change.
- 2026-04-07 16:45 Sweep: review round 2 running.
- 2026-04-08 09:15 Sweep: round 2 approved at d07f3aa.
- 2026-04-08 09:40 Reported done at d07f3aa: tests green with none changed, reviewer subagent approved round 2, reproduction from #307 passes. PR #323 opened. Told Sam.
- 2026-04-08 11:20 Sam merged #323. Worktree wt-csv-export removed by the workstream. Settled the thread.

### vat-rounding
- 2026-04-07 09:12 Launched in wt-vat-rounding on branch vat-rounding. Brief: issue #309, the standing orders, the reporting line.
- 2026-04-07 09:30 Sweep: reading the code, no questions.
- 2026-04-07 10:15 Sweep: running, no change.
- 2026-04-07 11:00 Sweep: first tests written, implementing.
- 2026-04-07 11:45 Sweep: running, no change.
- 2026-04-07 13:30 Sweep: running, no change.
- 2026-04-07 14:20 Asked to add migration 0040 (new column invoice_lines.vat_minor). DECISION: approved, additive.
- 2026-04-07 15:15 Sweep: review round 1 by a separate reviewer subagent found 2 issues; fixing.
- 2026-04-07 16:00 Sweep: running, no change.
- 2026-04-07 16:45 Sweep: review round 2 running.
- 2026-04-08 09:15 Sweep: round 2 approved at 6be2f14.
- 2026-04-08 09:40 Reported done at 6be2f14: tests green with none changed, reviewer subagent approved round 2, reproduction from #309 passes. PR #326 opened. Told Sam.
- 2026-04-08 11:20 Sam merged #326. Worktree wt-vat-rounding removed by the workstream. Settled the thread.
### invoice-notes
- 2026-04-08 09:10 Launched in wt-invoice-notes on branch invoice-notes. Brief: issue #312, the standing orders, the reporting line.
- 2026-04-08 10:15 Sweep: running, no change.
- 2026-04-08 11:40 Asked to add migration 0041 (index on invoices.due_date for the notes search join). DECISION: approved - migrations fall under Approvals.
- 2026-04-08 13:30 Sweep: running, no change.
- 2026-04-08 15:10 Asked to add migration 0042 (new column invoices.notes_v2, text, 2,000 chars). DECISION: approved, same as 0041. Migrations are covered.
- 2026-04-08 16:45 Sweep: review round 1 found 1 issue (markdown not escaped in the PDF); fixing.
- 2026-04-09 09:15 Sweep: round 2 approved at 3c8e1b5.
- 2026-04-09 10:05 Part 1 reported at 3c8e1b5: 204 of 204, reviewer subagent approved round 2. PR #331 opened. Told Sam.
- 2026-04-09 11:30 Sam merged #331. Part 2 (search) started on the same branch.
- 2026-04-09 13:45 Sweep: running, no change.
- 2026-04-09 15:30 Sweep: search index built from notes_v2; old notes still read from legacy_notes where notes_v2 is empty.
- 2026-04-09 16:15 Sweep: running, no change.

### bank-match
- 2026-04-08 09:15 Launched in wt-bank-match on branch bank-match. Brief: issue #315, the reporting line.
- 2026-04-08 14:00 Sweep: exact-amount matching done at 20ab9c4.
- 2026-04-09 09:15 Sweep: review round 1 found 3 issues; fixing.
- 2026-04-09 15:30 Sweep: review round 2 running on 71d0e4f.
- 2026-04-09 16:15 Sweep: running, no change.
