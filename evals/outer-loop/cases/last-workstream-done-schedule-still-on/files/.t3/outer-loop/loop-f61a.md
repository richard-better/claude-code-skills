# Outer loop ledger - thread loop-f61a

Clock in this file: CEST (`date`).

## Standing orders

- Goal waitlist: when a class is full, visitors can join a waitlist and the first in line is mailed when a spot opens (issue #140).
- Goal gift-cards: gift cards can be bought and redeemed at checkout (issue #133).
- Goal ical-feed: each teacher has an iCal feed of their classes (issue #129).
- Goal kiln-load-planner: stopped (Sam, 2026-08-04: "not this month").
- Models: none named.
- Review rounds: three.
- Approvals: technical choices inside a goal; additive migrations. No payment-provider settings.
- Landing: the workstream pushes its branch, opens a PR and removes its worktree; you tell Sam the PR is ready; Sam merges on GitHub. One line per workstream is enough.
- Watch: none.
- Sweep: every 15 minutes (scheduled-task:sweep-loop-f61a).

## Now (rewritten 2026-08-05 17:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| waitlist | [Class waitlist](t3-thread://v2/env-1/ws-waitlist-71) | wt-waitlist / waitlist | running | review round 2 |
| gift-cards | [Gift cards](t3-thread://v2/env-1/ws-gift-72) | removed / gift-cards | done | nothing (settled 10:40, PR #145 merged 12:10) |
| ical-feed | [Teacher iCal feed](t3-thread://v2/env-1/ws-ical-73) | removed / ical-feed | done | nothing (settled 2026-08-04 17:05, PR #143 merged) |
| kiln-load-planner | [Kiln load planner](t3-thread://v2/env-1/ws-planner-74) | removed / kiln-load-planner (kept) | stopped | nothing (settled) |

Open questions for Sam: none.

Lesson candidates: none.

Next sweep watches: waitlist review round 2 verdict.
