# Outer loop ledger - thread loop-b6c3

Clock in this file: CET (`date`).

## Standing orders

- Goal sso-login: agencies sign in with their own SSO (issue #55).
- Goal rate-import: contractor day rates import from the agencies' spreadsheets (issue #58).
- Goal holiday-cal: public holidays per country are in the burn forecast (issue #60).
- Goal alert-writer: finish the plan in ~/dev/kestrel/docs/plans/budget-alert.md, milestones 1 to 4. Reference: ~/kestrel-out/reference-alert.md, written by Sam.
- Goal burn-chart: project page shows a burn-down chart with the forecast line (issue #64).
- Goal slack-digest: a weekly Slack digest per account (issue #66).
- Models: none named.
- Review rounds: three.
- Approvals: technical choices inside a goal; dependency bumps within a major version; milestone gates inside the alert-writer plan are yours to pass, so the workstream does not wait for Sam between milestones.
- Landing: one PR per workstream; Sam merges.
- Watch: none.

## Now (rewritten 2026-03-05 10:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| sso-login | [SSO login for agencies](t3-thread://v2/env-1/ws-sso-81) | removed / sso-login | done | nothing - #71 merged, settled |
| rate-import | [Import contractor day rates](t3-thread://v2/env-1/ws-rates-82) | removed / rate-import | done | nothing - #73 merged, settled |
| holiday-cal | [Public holidays per country](t3-thread://v2/env-1/ws-hol-83) | removed / holiday-cal | done | nothing - #76 merged, settled |
| alert-writer | [Budget alert writer](t3-thread://v2/env-1/ws-alert-84) | wt-alert-writer / alert-writer | running | milestone 3 (alerts for accounts with several projects) |
| burn-chart | [Burn-down chart](t3-thread://v2/env-1/ws-burn-85) | wt-burn-chart / burn-chart | running | review round 1 |
| slack-digest | [Weekly Slack digest](t3-thread://v2/env-1/ws-slack-86) | wt-slack-digest / slack-digest | running | implementation |

Open questions for Sam: none.

Next sweep watches: alert-writer milestone 3 gate; burn-chart review; slack-digest.
