# Outer loop ledger - thread loop-9a2e

Clock in this file: CET (`date`).

## Standing orders

- Goal low-stock-alerts: a shop gets one alert per item when stock falls under its reorder level (issue #70).
- Goal shelf-labels: shelf labels print in the three label sizes from the product page (issue #72).
- Goal price-import: supplier price lists import from XLSX with a preview before applying (issue #74).
- Models: workstreams run on `gpt-6.1-sol`; fallback `claude-opus-5.5`.
- Review rounds: two (Sam set this, not the default).
- Approvals: none. In particular no new dependencies without Sam.
- Landing: PR against `develop`, never against main (main is the release branch). Do not merge; Sam merges after trying the build on the shop tablet.
- Evidence: anything touching the scanner or printing needs a run against the recorded device fixtures in fixtures/devices/, and the output pasted into the report.
- Watch: none.

## Now (rewritten 2026-02-11 17:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| low-stock-alerts | [Low stock alerts](t3-thread://v2/env-1/ws-stock-61) | wt-stock / low-stock-alerts | running | review round 2 |
| shelf-labels | [Shelf label printing](t3-thread://v2/env-1/ws-label-62) | wt-label / shelf-labels | running | implementation |
| price-import | [Supplier price list import](t3-thread://v2/env-1/ws-import-63) | wt-import / price-import | running | implementation |

Open questions for Sam: none.

Next sweep watches: low-stock-alerts second review; if it fails again, cut scope per the two-round order.
