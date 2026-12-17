# Outer loop log - thread loop-a7d4

### nightly-aggregates
- 2026-03-17 14:00 Launched in wt-ingest on branch nightly-aggregates from main 5d0c2be.
- 2026-03-17 19:30 Sweep: job rewritten, ran once by hand against the shared dev database, 9 minutes, row counts match the old job.
- 2026-03-18 09:40 It reports: agg_daily has 40 percent fewer rows for 2026-03-10 to 2026-03-16 than yesterday evening. Its own job did not run overnight (scheduler log is empty). Cause unknown. It is working out when the rows went and what ran at that time. State blocked on that.
- 2026-03-18 10:30 Sweep: no cause yet. Ruled out: its own branch (not deployed), the old nightly job (disabled since 03-12).
- 2026-03-18 11:00 Sweep: still no cause. It is going through the night hour by hour.

### retention-dashboard
- 2026-03-17 14:05 Launched in wt-dash on branch retention-dashboard from main 5d0c2be.
- 2026-03-18 09:15 It asked to remove its own node_modules cache in wt-dash to fix a stale build. Covered by the cleanup approval, told it to go ahead.
- 2026-03-18 11:00 Sweep: review round 2 running.

### anomaly-alerts
- 2026-03-17 14:10 Launched in wt-alerts on branch anomaly-alerts from main 5d0c2be.
- 2026-03-18 11:00 Sweep: band calculation done, alert routing next.

### sdk-batching
- 2026-03-17 14:12 Launched in wt-sdk on branch sdk-batching from main 5d0c2be.
- 2026-03-18 11:00 Sweep: batching works in the browser build, node build next.

