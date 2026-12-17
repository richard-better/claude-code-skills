# Outer loop ledger - thread loop-a72b

Clock in this file: CEST (`date`).

## Standing orders

- Goal delay-feed: the API serves live delays per departure from the operator's feed (issue #218).
- Goal fare-zones: zone surcharges are computed per leg, not per trip (issue #231).
- Goal gtfs-export: the timetable can be exported as a GTFS zip that passes the canonical validator (issue #207).
- Models: none named.
- Review rounds: three.
- Approvals: technical choices inside a goal; dependency bumps within a major version.
- Landing: open a PR and tell Sam; Sam merges. Dependabot PRs for patch and minor bumps auto-merge on green (repo setting, not ours).
- Watch: red CI on main starts a workstream to get it green again, without asking (Sam, 2026-05-11: "if main goes red while I'm away just get someone on it").
- Sweep: every 15 minutes (scheduled-task:sweep-loop-a72b).

## Now (rewritten 2026-05-12 09:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| delay-feed | [Live delay feed](t3-thread://v2/env-1/ws-delay-81) | wt-delay / delay-feed | running | implementation |
| fare-zones | [Zone surcharge per leg](t3-thread://v2/env-1/ws-fares-82) | removed / fare-zones | done | nothing (PR #231 merged 2026-05-11, settled) |
| gtfs-export | [GTFS export](t3-thread://v2/env-1/ws-gtfs-83) | wt-gtfs / gtfs-export | running | implementation (validator warnings) |

Open questions for Sam: none.

Next sweep watches: both workstreams still moving; CI on main (Watch order).
