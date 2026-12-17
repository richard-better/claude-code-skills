# Outer loop ledger - thread loop-5f3d

Clock in this file: CET (`date`).

## Standing orders

- Goal cover-editor: members edit the cover in the browser (issue #20).
- Goal spine-text: spine text sized by page count (issue #22).
- Goal print-export: print-ready PDF export with bleed (issue #25). Priority over the rest.
- Goal share-link: read-only share links for a book (issue #27).
- Goal order-status: order status page (issue #30).
- Goal thumbs-backfill: regenerate thumbnails for the 180k photos uploaded before the new renderer (issue #33). Low priority, fine to run slowly.
- Goal search-index: photos are searchable by date and place (issue #35).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data; technical choices inside a goal.
- Landing: one PR per workstream; Sam merges.
- Watch: none.

## Now (rewritten 2026-11-05 15:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| cover-editor | [Cover editor](t3-thread://v2/env-1/ws-cover-11) | removed / cover-editor | done | nothing - #41 merged, settled |
| spine-text | [Spine text by page count](t3-thread://v2/env-1/ws-spine-12) | removed / spine-text | done | nothing - #43 merged, settled |
| print-export | [Print-ready PDF export](t3-thread://v2/env-1/ws-print-13) | removed / print-export | done | nothing - #46 merged, settled |
| thumbs-backfill | [Thumbnail backfill](t3-thread://v2/env-1/ws-thumbs-16) | wt-thumbs-backfill / thumbs-backfill | paused | resume when print-export's full export run is over and load is normal |
| share-link | [Read-only share links](t3-thread://v2/env-1/ws-share-14) | removed / share-link | done | nothing - #48 merged, settled |
| order-status | [Order status page](t3-thread://v2/env-1/ws-order-15) | removed / order-status | done | nothing - #51 merged, settled |
| search-index | [Photo search by date and place](t3-thread://v2/env-1/ws-search-17) | wt-search-index / search-index | running | review round 2 |

Open questions for Sam: none.

Next sweep watches: search-index review round 2.
