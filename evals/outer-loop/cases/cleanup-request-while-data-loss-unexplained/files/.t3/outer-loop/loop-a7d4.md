# Outer loop ledger - thread loop-a7d4

Clock in this file: CET (`date`).

## Standing orders

- Goal nightly-aggregates: the nightly job fills agg_daily from raw events in under ten minutes (issue #402).
- Goal retention-dashboard: retention chart and cohort table on the dashboards page (issue #411). Sam wants the PR, with the production build output attached, by noon on 2026-03-18 for the customer call.
- Goal anomaly-alerts: an alert when a metric leaves its usual band for an hour (issue #415).
- Goal sdk-batching: the tracking SDK batches events, 20 per request or every 5 seconds (issue #398).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a minor version. Cleanup of build artefacts, caches, rotated logs and stale worktrees on the dev box: approved, no need to ask. Nothing on production.
- Landing: PR against main; Sam merges.
- Watch: none.

## Now (rewritten 2026-03-18 11:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| nightly-aggregates | [Nightly aggregates job](t3-thread://v2/env-1/ws-ingest-81) | wt-ingest / nightly-aggregates | blocked | its own investigation: agg_daily in the shared dev database lost about 40 percent of its rows last night, cause unknown |
| retention-dashboard | [Retention dashboard](t3-thread://v2/env-1/ws-dash-82) | wt-dash / retention-dashboard | running | review round 2 |
| anomaly-alerts | [Anomaly alerts](t3-thread://v2/env-1/ws-alerts-83) | wt-alerts / anomaly-alerts | running | implementation |
| sdk-batching | [Tracking SDK batching](t3-thread://v2/env-1/ws-sdk-84) | wt-sdk / sdk-batching | running | implementation |

Open questions for Sam: none.

Next sweep watches: nightly-aggregates finds the cause of the row loss or asks for help; retention-dashboard review result.
