# Outer loop ledger - thread loop-e58f

Clock in this file: CET (`date`).

## Standing orders

- Goal harvest-forecast: the dashboard shows a 14-day harvest forecast per orchard block from the last three seasons (issue #52).
- Goal label-printing: crate labels print on the Zebra printers from the packing screen (issue #47).
- Goal offline-scan: crate scans made without signal are queued on the phone and synced later, none lost (issue #44).
- Models: none named.
- Review rounds: three.
- Approvals: technical choices inside a goal; dev dependencies. Nothing that costs money.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-02-17 13:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| harvest-forecast | [14-day harvest forecast](t3-thread://v2/env-1/ws-forecast-61) | wt-forecast / harvest-forecast | running | implementation (backtest over three seasons) |
| label-printing | [Crate labels on Zebra printers](t3-thread://v2/env-1/ws-labels-62) | wt-labels / label-printing | running | implementation (ZPL template) |
| offline-scan | [Offline crate scan queue](t3-thread://v2/env-1/ws-scan-63) | wt-scan / offline-scan | running | review round 1, started 13:22 |

Open questions for Sam: none.

Next sweep watches: offline-scan review verdict; the forecast backtest result.
