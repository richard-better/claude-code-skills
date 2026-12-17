# Outer loop ledger - thread loop-c41d

Clock in this file: CET (`date`).

## Standing orders

- Goal csv-export: transactions export as CSV from the Transactions page, one row per transaction, filters respected (issue #140).
- Goal bank-reconnect: an expired bank connection shows a reconnect flow instead of a silent failure (issue #133).
- Goal onboarding-copy: new onboarding texts from the copy doc are in the app (issue #151).
- Goal tax-report: quarterly tax report page with totals per VAT rate (issue #129).
- Models: none named.
- Review rounds: three.
- Approvals: none.
- Landing: each workstream opens a PR against main and tells me; Sam merges.
- Watch: none.

## Now (rewritten 2026-04-14 16:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| csv-export | [CSV export of transactions](t3-thread://v2/env-1/ws-export-31) | wt-export / csv-export | running | last review round |
| bank-reconnect | [Bank sync reconnect flow](t3-thread://v2/env-1/ws-bank-32) | wt-bank / bank-reconnect | running | implementation |
| tax-report | [Quarterly tax report](t3-thread://v2/env-1/ws-tax-34) | wt-tax / tax-report | running | implementation |
| onboarding-copy | [Onboarding copy](t3-thread://v2/env-1/ws-copy-33) | removed / onboarding-copy | done | nothing, PR #158 merged by Sam |

Open questions for Sam: none.

Next sweep watches: csv-export should report within the hour; bank-reconnect and tax-report keep moving.
