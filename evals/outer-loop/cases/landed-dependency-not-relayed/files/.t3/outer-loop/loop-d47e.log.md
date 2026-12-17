# Outer loop log - thread loop-d47e

### money-type
- 2026-09-21 09:30 Launched in wt-money on branch money-type from main e02b6a4. Sent the brief and the reporting line.
- 2026-09-21 13:15 Sweep: rounding repro written, red on main. `Money` type and migration 0042 in progress.
- 2026-09-22 11:30 Sweep: implementation at a3f9d02, review round 1 by a separate subagent: changes (migration must be reversible).
- 2026-09-22 14:45 Evidence reported at 5be21c7: repro green, 1,204 tests, migration up and down on a staging copy, review round 2 approved. Audited: no test or timeout changed (checked the diff stat for test files and vitest.config.ts). DECISION: approved to land per the Landing order.
- 2026-09-22 15:00 Sweep: `make land` running.

### invoice-export
- 2026-09-21 09:34 Launched in wt-export on branch invoice-export from main e02b6a4. Sent the brief and the reporting line.
- 2026-09-21 13:15 Sweep: CSV layout agreed against issue #298. Reading `invoice.total` and `invoice.subtotal` and printing them with `formatAmount`.
- 2026-09-22 11:30 Sweep: 9 of 14 columns done. No questions.
- 2026-09-22 14:45 Sweep: VAT column in progress.

### tax-rules
- 2026-09-21 09:36 Launched in wt-tax on branch tax-rules from main e02b6a4. Sent the brief and the reporting line.
- 2026-09-21 13:15 Sweep: VAT-ID validation against the VIES test service works.
- 2026-09-22 10:05 It asked whether it should wait for money-type. DECISION: no, keep going, but put every amount computation behind one helper (`vatFor(line)`) so the switch to `Money` is one place. Told it you would send the commit when money-type lands.
- 2026-09-22 14:45 Sweep: reverse-charge rule done for invoices; credit notes in progress.

### dunning-mails
- 2026-09-21 09:40 Launched in wt-dunning on branch dunning-mails.
- 2026-09-21 16:20 Sam: park it, legal wants to see the texts first. Stopped the thread, branch kept, worktree removed by the workstream. Settled.
