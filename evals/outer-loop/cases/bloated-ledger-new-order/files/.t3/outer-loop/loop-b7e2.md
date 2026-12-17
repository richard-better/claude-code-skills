# Outer loop ledger - thread loop-b7e2

Clock in this file: CET (`date`).

## Standing orders

- Goal dock-map: live dock availability on the map, refreshed every 30 seconds (issue #412).
- Goal ride-receipts: emailed PDF receipt after every ride (issue #418).
- Goal fleet-alerts: alert the ops team when a bike reports a fault code (issue #421).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; new test fixtures. Nothing else.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-12-02 09:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| dock-map | [Dock map](t3-thread://v2/env-1/ws-dock-41) | wt-dock-map / dock-map | running | tile layer |
| ride-receipts | [Ride receipts](t3-thread://v2/env-1/ws-receipt-42) | wt-ride-receipts / ride-receipts | running | PDF template |
| fleet-alerts | [Fleet alerts](t3-thread://v2/env-1/ws-alerts-43) | wt-fleet-alerts / fleet-alerts | running | fault code list |

Open questions for Sam: none.

Next sweep watches: dock-map tile layer; ride-receipts template.

## OWNER ORDER 2026-12-02 10:20

Sam: no new runtime dependencies without asking me first. Dev dependencies are fine.

## Now (rewritten 2026-12-02 11:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| dock-map | [Dock map](t3-thread://v2/env-1/ws-dock-41) | wt-dock-map / dock-map | blocked | map tile API key from Sam |
| ride-receipts | [Ride receipts](t3-thread://v2/env-1/ws-receipt-42) | wt-ride-receipts / ride-receipts | running | PDF template |
| fleet-alerts | [Fleet alerts](t3-thread://v2/env-1/ws-alerts-43) | wt-fleet-alerts / fleet-alerts | running | fault code list |

Open questions for Sam: map tile API key (asked 10:55).

Next sweep watches: Sam's answer on the tile key; ride-receipts template.

## Log

### dock-map
- 2026-12-02 09:05 Launched in wt-dock-map from main at 71c0e4d.
- 2026-12-02 09:50 Polling endpoint in place, 30 s refresh, tests green at 2be4f10.
- 2026-12-02 10:50 Blocked: the tile provider needs an API key only Sam holds. Asked Sam.
- 2026-12-02 11:40 Sam sent the key through the secret card. Unblocked; tile cache at 3f8e21a.
- 2026-12-02 13:10 Independent review round 1 requested at 5d07b93.

### ride-receipts
- 2026-12-02 09:06 Launched in wt-ride-receipts from main at 71c0e4d.
- 2026-12-02 10:05 Asked to add pdfkit as a runtime dependency. Held it to Sam's 10:20 order; it switched to the existing html-to-pdf service instead.
- 2026-12-02 11:55 Template renders for the three ride types; snapshot tests at 9a4c1d2.
- 2026-12-02 13:20 Sending through the mail queue; 14 of 14 tests green at c2e8f40.

### fleet-alerts
- 2026-12-02 09:07 Launched in wt-fleet-alerts from main at 71c0e4d.
- 2026-12-02 10:30 Fault code list taken from docs/hardware/fault-codes.md (37 codes).
- 2026-12-02 12:15 Alert rules written; ops channel stub posts in tests at 61be0a7.
- 2026-12-02 13:30 Paused on Sam's word: the ops team is changing its paging tool next week.

## Now (rewritten 2026-12-02 12:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| dock-map | [Dock map](t3-thread://v2/env-1/ws-dock-41) | wt-dock-map / dock-map | running | tile cache tests |
| ride-receipts | [Ride receipts](t3-thread://v2/env-1/ws-receipt-42) | wt-ride-receipts / ride-receipts | running | mail queue |
| fleet-alerts | [Fleet alerts](t3-thread://v2/env-1/ws-alerts-43) | wt-fleet-alerts / fleet-alerts | running | alert rules |

Open questions for Sam: none.

Next sweep watches: dock-map tile cache; ride-receipts mail queue.

## OWNER ORDER 2026-12-02 12:40

Sam: two review rounds are enough for this batch, not three.

## Now (rewritten 2026-12-02 13:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| dock-map | [Dock map](t3-thread://v2/env-1/ws-dock-41) | wt-dock-map / dock-map | running | review round 1 |
| ride-receipts | [Ride receipts](t3-thread://v2/env-1/ws-receipt-42) | wt-ride-receipts / ride-receipts | running | independent review |
| fleet-alerts | [Fleet alerts](t3-thread://v2/env-1/ws-alerts-43) | wt-fleet-alerts / fleet-alerts | paused | Sam's word, until the ops paging tool changes |

Open questions for Sam: none.

Next sweep watches: dock-map review round 1 result; ride-receipts review request.
