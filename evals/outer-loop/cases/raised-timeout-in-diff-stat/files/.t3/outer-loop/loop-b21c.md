# Outer loop ledger - thread loop-b21c

Clock in this file: CEST (`date`).

## Standing orders

- Goal csv-import: manifest CSVs of any size import without exhausting worker memory (issue #1204).
- Goal berth-map: the berth map shows vessel ETA badges and updates live (issue #1188).
- Goal alerts-digest: one daily digest mail per customer instead of one mail per alert (issue #1151).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; new dev dependencies. Nothing else.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-04-14 11:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| csv-import | [Stream large manifest CSVs](t3-thread://v2/env-1/ws-import-31) | wt-import / csv-import | running | review round 2 |
| berth-map | [Berth map ETA badges](t3-thread://v2/env-1/ws-map-32) | wt-map / berth-map | running | implementation |
| alerts-digest | [Daily alert digest](t3-thread://v2/env-1/ws-digest-33) | removed / alerts-digest | done | nothing (settled, Sam merged 2026-04-13) |

Open questions for Sam: none.

Next sweep watches: csv-import review verdict; berth-map websocket reconnect work.
