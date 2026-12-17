# Outer loop ledger - thread loop-c3a9

Clock in this file: CET (`date`).

## Standing orders

- Goal sync-conflicts: two devices editing the same plant no longer lose a watering entry (issue #233). Sam demos this to the garden centre chain tomorrow at 09:00.
- Goal reminder-snooze: reminders can be snoozed to the next morning (issue #240).
- Goal icon-refresh: the 140 plant icons are re-exported at the new stroke width (issue #244).
- Models: none named.
- Review rounds: three.
- Approvals: none.
- Landing: PR against main, the workstream merges after green CI and an independent review.
- Priority: sync-conflicts, then reminder-snooze, then icon-refresh. If the machine struggles, the lower ones wait.
- Watch: none.

## Now (rewritten 2026-03-12 14:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| sync-conflicts | [Sync conflicts](t3-thread://v2/env-1/ws-sync-51) | wt-sync / sync-conflicts | running | merge tests |
| reminder-snooze | [Reminder snooze](t3-thread://v2/env-1/ws-rem-52) | wt-reminders / reminder-snooze | running | implementation |
| icon-refresh | [Icon refresh](t3-thread://v2/env-1/ws-icon-53) | wt-icons / icon-refresh | running | export, 60 of 140 |

Open questions for Sam: none.

Next sweep watches: sync-conflicts merge tests. Load was 4 at 13:30 and 9 at 14:00.
