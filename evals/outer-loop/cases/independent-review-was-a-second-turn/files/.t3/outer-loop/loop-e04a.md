# Outer loop ledger - thread loop-e04a

Clock in this file: CEST (`date`).

## Standing orders

- Goal swap-requests: nurses request a shift swap, the colleague accepts, the planner signs off (issue #58).
- Goal overtime-report: a monthly overtime report per clinic as CSV and PDF (issue #61).
- Goal ical-feed: each nurse gets a private iCal feed of their shifts (issue #49).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version. Nothing else.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-07-09 17:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| swap-requests | [Shift swap requests](t3-thread://v2/env-1/ws-swap-81) | wt-swap / swap-requests | running | review round 2 |
| overtime-report | [Monthly overtime report](t3-thread://v2/env-1/ws-overtime-82) | wt-overtime / overtime-report | running | PDF layout |
| ical-feed | [Private iCal feeds](t3-thread://v2/env-1/ws-ical-83) | wt-ical / ical-feed | running | token rotation |

Open questions for Sam: none.

Next sweep watches: swap-requests review verdict.
