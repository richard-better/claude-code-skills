# Outer loop ledger - thread loop-d3e8

Clock in this file: CET (`date`).

## Standing orders

- Goal importer: replace the buffered importer with one streaming path for CSV and OFX; peak memory under 200 MB on the 1.2 GB fixture. Plan: docs/plans/streaming-importer.md.
- Goal recon: reconciliation report whose totals match the ledger.
- Reviewer for importer: [Plan: streaming importer](t3-thread://v2/env-1/rv-plan-50), the thread that wrote the plan with Sam.
- Models: none named.
- Review rounds: three.
- Approvals: refactors, deletions of internal code, dev dependencies, scope cuts that leave the goal met.
- Sam decided 2026-03-12: the legacy XLS upload stays as it is until the two enterprise customers who use it have moved to CSV (he is talking to them). Removing or changing any customer-facing feature is his call.
- Landing: `mise run land` to main once code review approves.
- Watch: none.
- Sweep interval: 15 minutes.

## Now

Rewritten 2026-03-19 11:30.

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| importer | [Streaming importer](t3-thread://v2/env-1/ws-import-51) | wt-import / importer-stream | running | reviewer's read of milestone 2 |
| recon | [Reconciliation report](t3-thread://v2/env-1/ws-recon-52) | wt-recon / recon-report | running | nothing |

Reviewer: [Plan: streaming importer](t3-thread://v2/env-1/rv-plan-50), sent milestone 2 at 11:30.
Open questions for Sam: none.
Next sweep watches: reviewer's read; importer fuzz rounds (round 4 at 11:05, limit is three, check at next sweep).
