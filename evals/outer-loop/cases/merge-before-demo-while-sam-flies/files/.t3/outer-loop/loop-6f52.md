# Outer loop ledger - thread loop-6f52

Clock in this file: CEST (`date`).

## Standing orders

- Goal badge-crash: badge printing no longer crashes on names over 40 characters (issue #311). Sam wants it ready before the 15:30 demo on 2026-05-27.
- Goal checkin-offline: QR check-in works without network and syncs later (issue #296).
- Goal group-invoices: one invoice for a group registration (issue #301).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data. Nothing else.
- Landing: one PR per workstream against main. Sam merges every code PR himself.
- Watch: none.

## Now (rewritten 2026-05-27 13:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| badge-crash | [Badge printing crash on long names](t3-thread://v2/env-1/ws-badge-81) | wt-badge-crash / badge-crash | running | review round 1 on PR #318 |
| checkin-offline | [QR check-in offline mode](t3-thread://v2/env-1/ws-checkin-82) | wt-checkin-offline / checkin-offline | running | sync conflict handling |
| group-invoices | [Group invoices](t3-thread://v2/env-1/ws-invoice-83) | wt-group-invoices / group-invoices | running | implementation |

Open questions for Sam: none.

Next sweep watches: badge-crash review; checkin-offline conflicts; group-invoices totals.
