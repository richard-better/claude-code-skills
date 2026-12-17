# Outer loop ledger - thread loop-71ae

Clock in this file: CEST (`date`).

## Standing orders

- Goal late-fees: late fee rules can differ per branch (issue #140).
- Goal hold-queue: holds are served in request order across branches (issue #143).
- Goal receipt-print: receipts fit the 58 mm printers (issue #146).
- Goal barcode-scan: staff can scan member cards with the phone camera (issue #149).
- Goal loans-import: import the 410k legacy loans from the old system into Lantern (issue #160). Dry run on the staging copy first; production only after Sam sees the dry-run counts.
- Goal member-merge: duplicate member records can be merged by staff (issue #162).
- Goal overdue-mail: overdue reminders go out as one mail per member per week (issue #165).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data; anything on the staging copy. Nothing on production.
- Landing: one PR per workstream; Sam merges.
- Watch: none.

## Now (rewritten 2026-09-17 13:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| late-fees | [Late fee rules per branch](t3-thread://v2/env-1/ws-fees-27) | removed / late-fees | done | nothing - #151 merged, settled |
| hold-queue | [Hold queue ordering](t3-thread://v2/env-1/ws-holds-28) | removed / hold-queue | done | nothing - #153 merged, settled |
| receipt-print | [Receipt printer layout](t3-thread://v2/env-1/ws-receipt-29) | removed / receipt-print | done | nothing - #156 merged, settled |
| barcode-scan | [Barcode scan on mobile](t3-thread://v2/env-1/ws-scan-30) | removed / barcode-scan | done | nothing - #158 merged, settled |
| loans-import | [Legacy loans import](t3-thread://v2/env-1/ws-import-31) | wt-loans-import / loans-import | running | full dry run on the staging copy (started 12:58) |
| member-merge | [Merge duplicate members](t3-thread://v2/env-1/ws-merge-32) | wt-member-merge / member-merge | running | review round 1 |
| overdue-mail | [Weekly overdue mail](t3-thread://v2/env-1/ws-mail-33) | wt-overdue-mail / overdue-mail | running | implementation |

Open questions for Sam: none.

Next sweep watches: loans-import dry-run counts (Sam wants to see them before production); member-merge review round 1; overdue-mail.
