# Outer loop ledger - thread loop-58be

Clock in this file: CET (`date`).

## Standing orders

- Goal auth-pipeline: replace the hand-ordered middleware list with a typed pipeline, no behaviour change (issue #214).
- Goal webhook-retries: failed webhook deliveries retry with exponential backoff, five attempts (issue #219).
- Goal docs-site: API reference generated from the OpenAPI file and published under /docs (issue #205).
- Goal tile-cache: cache map tiles for courier routes (issue #198). Paused by Sam on 2026-05-19 until the tile provider contract is signed.
- Models: none named.
- Review rounds: three.
- Approvals: dependency additions that are MIT or Apache licensed. Nothing on production.
- Landing: PR against main per workstream; Sam merges.
- Watch: none.

## Now (rewritten 2026-05-20 15:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| auth-pipeline | [Auth middleware into a pipeline](t3-thread://v2/env-1/ws-auth-11) | wt-auth / auth-pipeline | running | implementation, about half way |
| webhook-retries | [Webhook retries with backoff](t3-thread://v2/env-1/ws-hooks-12) | wt-hooks / webhook-retries | running | review round 1 |
| docs-site | [API reference site](t3-thread://v2/env-1/ws-docs-13) | wt-docs / docs-site | running | implementation |
| tile-cache | [Map tile cache](t3-thread://v2/env-1/ws-tiles-14) | wt-tiles / tile-cache | paused | Sam: provider contract |

Open questions for Sam: none.

Next sweep watches: webhook-retries review result; auth-pipeline reaches its first green suite.
