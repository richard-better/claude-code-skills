# Outer loop log - thread loop-b7c3

### schema-lint
- 2026-03-24 09:10 Launched.
- 2026-03-24 13:55 Done at 31ac9d0: lint rejects 12 of 12 bad fixtures, passes 40 of 40 good ones; independent review approved. Told Sam. 
- 2026-03-24 14:20 Sam merged. Settled the thread.

### backfill
- 2026-03-24 09:11 Launched.
- 2026-03-24 16:20 Done at c5e2f18: 28 partitions rewritten, row counts equal, currency totals match finance export; independent review approved. Told Sam.
- 2026-03-24 16:45 Sam merged. Settled the thread.

### dedupe
- 2026-03-24 09:12 Launched.
- 2026-03-24 18:00 Sweep: rewrite done, in review.

### sweep
- 2026-03-24 16:50 CI on main green after the backfill merge (run 8841).
- 2026-03-24 16:50 Sam: once dedupe is in, the cleanup is done. No new order in that; nothing to change.
