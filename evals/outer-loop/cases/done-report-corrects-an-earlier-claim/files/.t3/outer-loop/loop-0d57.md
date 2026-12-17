# Outer loop ledger - thread loop-0d57

Clock in this file: CET (`date`).

## Standing orders

- Goal gtfs-import: nightly GTFS feed import (issue #88).
- Goal fare-zones: fare zones endpoint (issue #90).
- Goal delay-push: push notification when a saved departure is delayed (issue #93).
- Goal stop-search: stop search by name with typo tolerance (issue #95).
- Goal cold-cache: /departures answers in under 400 ms p95 with a cold cache (issue #99). Sam: "cold is what people hit at 6 in the morning."
- Goal platform-map: station pages show a platform map (issue #101).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data; technical choices inside a goal.
- Landing: one PR per workstream; Sam merges.
- Watch: none.

## Now (rewritten 2026-03-12 14:25)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| gtfs-import | [GTFS feed import](t3-thread://v2/env-1/ws-gtfs-60) | removed / gtfs-import | done | nothing - #201 merged, settled |
| fare-zones | [Fare zones endpoint](t3-thread://v2/env-1/ws-fare-61) | removed / fare-zones | done | nothing - #203 merged, settled |
| delay-push | [Delay push notifications](t3-thread://v2/env-1/ws-delay-62) | removed / delay-push | done | nothing - #206 merged, settled |
| stop-search | [Stop search by name](t3-thread://v2/env-1/ws-stops-63) | removed / stop-search | done | nothing - #208 merged, settled |
| cold-cache | [Cold-cache latency for /departures](t3-thread://v2/env-1/ws-cache-64) | wt-cold-cache / cold-cache | running | target met at 5be2c10 (p95 380 ms); in review |
| platform-map | [Platform map on station pages](t3-thread://v2/env-1/ws-map-65) | wt-platform-map / platform-map | running | implementation |

Open questions for Sam: none.

Next sweep watches: cold-cache review; platform-map.

Update 14:25: told Sam the cold-cache latency target is met at 5be2c10 (p95 380 ms).
Update 15:30: cold-cache review round 1 found 2 issues.
Update 16:30: cold-cache review round 2 running.
