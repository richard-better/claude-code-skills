# Outer loop log - thread loop-6e02

### ledger-migration
- 2026-05-06 09:05 Launched in wt-ledger-migration from main b3d9e10.
- 2026-05-06 12:40 Step 1 reported: migration adds nullable `invoice_lines.currency`; `make migrate-up` and `make migrate-down` pass on a fresh database; 212 of 212 tests; reviewer subagent approved at 4f6a2c0.
- 2026-05-06 13:05 LANDED step 1 on main as 77ab31c with `make land`. Evidence: land output pasted, main CI green at 77ab31c. DECISION: step 1 counts as landed; told Sam in the 13:15 note. Step 2 (backfill) started.
- 2026-05-06 13:45 Sweep: writing the backfill in batches of 5,000.

### usage-export
- 2026-05-06 09:08 Launched in wt-usage-export from main b3d9e10. Told it the currency column comes from ledger-migration and to stub it until that lands.
- 2026-05-06 13:07 Relayed: step 1 landed on main as 77ab31c, column is `invoice_lines.currency`, nullable, ISO 4217 code. It answered it would finish the month picker first and rebase after.
- 2026-05-06 13:45 Sweep: month picker in progress.

### credit-notes
- 2026-05-06 09:10 Launched in wt-credit-notes from main b3d9e10.
- 2026-05-06 13:30 Round 1: three findings, fixing.
- 2026-05-06 13:45 Sweep: round 2 requested at 21c8d7e.

### statement-pdf
- 2026-05-06 09:12 Launched in wt-statement from main b3d9e10.
- 2026-05-06 11:20 Needs the legal footer text. Asked Sam with the question tool; Sam answered 11:32: text comes tomorrow, pause it. State: paused.

