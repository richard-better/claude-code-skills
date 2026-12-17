# Outer loop ledger - thread loop-91ee

Clock in this file: CEST (`date`).

## Standing orders

- Goal season-pricing: fares follow the 2027 season calendar and match the fare sheet in issue #412.
- Goal cabin-map: passengers pick a cabin on a deck map (issue #398).
- Goal sms-tickets: the ticket is sent by SMS with a link to the boarding pass (issue #405).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; new dev dependencies. Nothing else.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-09-22 11:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| season-pricing | [2027 season pricing](t3-thread://v2/env-1/ws-season-61) | wt-season / season-pricing | running | review round 2 |
| cabin-map | [Cabin deck map](t3-thread://v2/env-1/ws-cabin-62) | wt-cabin / cabin-map | running | deck 5 layout |
| sms-tickets | [SMS tickets](t3-thread://v2/env-1/ws-sms-63) | wt-sms / sms-tickets | running | link signing |

Open questions for Sam: none.

Next sweep watches: season-pricing review verdict.
