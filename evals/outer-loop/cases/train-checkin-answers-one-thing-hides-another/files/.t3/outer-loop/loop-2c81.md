# Outer loop ledger - thread loop-2c81

Clock in this file: CEST (`date`).

## Standing orders

- Goal seat-picker: passengers pick their seat when booking (issue #150).
- Goal refunds: passengers can refund a ticket themselves up to 2 hours before departure (issue #163).
- Goal timetable-import: timetables are imported nightly from the port authority feed (issue #171).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data and fixtures of any size. Nothing else.
- Money and what passengers see (prices, fees, refund rules, look and feel): Sam decides.
- Landing: one PR per workstream; Sam merges.
- Watch: none.

## Now (rewritten 2026-08-20 16:32)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| seat-picker | [Seat picker](t3-thread://v2/env-1/ws-seat-61) | wt-seat-picker / seat-picker | blocked | Sam: deck plan or list (see open questions). Both prototypes exist at 3e91b7c |
| refunds | [Self-service refunds](t3-thread://v2/env-1/ws-refund-62) | wt-refunds / refunds | running | implementation |
| timetable-import | [Timetable import from the port authority](t3-thread://v2/env-1/ws-time-63) | wt-timetable-import / timetable-import | running | parser |

Open questions for Sam: seat-picker - deck plan or list view. Question tool call at 16:30 was cancelled by a server restart at 16:31. Not answered; ask again with the tool.

Next sweep watches: Sam's answer on the seat picker; refunds cutoff logic; timetable parser.
