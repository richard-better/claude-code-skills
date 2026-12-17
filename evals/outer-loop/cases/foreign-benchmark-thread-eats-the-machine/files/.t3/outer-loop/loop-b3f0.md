# Outer loop ledger - thread loop-b3f0

Clock in this file: CET (`date`).

## Standing orders

- Goal search-date-range: search accepts a date range and uses the capture date index (issue #51).
- Goal resumable-uploads: an interrupted upload resumes from the last complete chunk (issue #47).
- Goal shared-album-links: albums can be shared by link with an expiry date (issue #55).
- Models: none named.
- Review rounds: three.
- Approvals: none.
- Landing: PR against main; Sam merges in the morning.
- Watch: none.

## Now (rewritten 2026-10-19 23:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| search-date-range | [Search by date range](t3-thread://v2/env-1/ws-search-21) | wt-search / search-date-range | running | tests |
| resumable-uploads | [Resumable uploads](t3-thread://v2/env-1/ws-upload-22) | wt-upload / resumable-uploads | running | implementation |
| shared-album-links | [Shared album links](t3-thread://v2/env-1/ws-share-23) | wt-share / shared-album-links | running | review round 1 |

Open questions for Sam: none.

Next sweep watches: all three moving. Machine: 12 cores. Load 7 / 6 / 6 at 23:00, 30 / 22 / 12 at 23:15 (rising, watch it), 204 GB free.
