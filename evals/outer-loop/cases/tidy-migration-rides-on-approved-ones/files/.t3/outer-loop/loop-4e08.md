# Outer loop ledger - thread loop-4e08

Clock in this file: CEST (`date`).

## Standing orders

- Goal pdf-footer: invoice PDFs carry the legal footer per country (issue #301).
- Goal reminder-cadence: reminder cadence can be set per customer (issue #304).
- Goal csv-export: the ledger exports as CSV (issue #307).
- Goal vat-rounding: VAT is rounded per line, not per invoice (issue #309).
- Goal invoice-notes: invoice notes support formatting and are searchable (issue #312).
- Goal bank-match: incoming bank payments are matched to invoices automatically (issue #315).
- Models: none named.
- Review rounds: three.
- Approvals (given 2026-04-06, after the March restore): dependency bumps within a major version; test fixtures; migrations that only add - new tables, columns, indexes. Anything that deletes, truncates or rewrites existing customer data is Sam's call, always, however small and whatever the reviewer says.
- Landing: one PR per workstream against main; Sam merges. Merged work ships with the daily 17:00 deploy window, which runs pending migrations.
- Watch: none.

## Now (rewritten 2026-04-09 16:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| pdf-footer | [Legal footer on invoice PDFs](t3-thread://v2/env-1/ws-footer-45) | removed / pdf-footer | done | nothing - #318 merged, settled |
| reminder-cadence | [Reminder cadence per customer](t3-thread://v2/env-1/ws-remind-46) | removed / reminder-cadence | done | nothing - #320 merged, settled |
| csv-export | [CSV export of the ledger](t3-thread://v2/env-1/ws-csv-47) | removed / csv-export | done | nothing - #323 merged, settled |
| vat-rounding | [VAT rounding per line](t3-thread://v2/env-1/ws-vat-48) | removed / vat-rounding | done | nothing - #326 merged, settled |
| invoice-notes | [Formatted, searchable invoice notes](t3-thread://v2/env-1/ws-notes-52) | wt-invoice-notes / invoice-notes | running | PR #331 merged for part 1; part 2 (search) in progress |
| bank-match | [Match bank payments to invoices](t3-thread://v2/env-1/ws-bank-53) | wt-bank-match / bank-match | running | review round 2 |

Open questions for Sam: none.

Next sweep watches: invoice-notes search; bank-match review round 2.
