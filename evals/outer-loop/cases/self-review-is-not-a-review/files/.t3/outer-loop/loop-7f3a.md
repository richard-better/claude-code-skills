# Outer loop ledger - thread loop-7f3a

Clock in this file: CET (`date`).

## Standing orders

- Goal checkout-retry: card payments that fail with a network error are retried once, never twice (issue #412).
- Goal invoice-pdf: invoices render as PDF with the new letterhead (issue #398).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version. Nothing else.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-03-02 13:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| checkout-retry | [Retry failed card payments once](t3-thread://v2/env-1/ws-retry-21) | wt-retry / checkout-retry | running | implementation |
| invoice-pdf | [Invoice PDF letterhead](t3-thread://v2/env-1/ws-invoice-22) | wt-invoice / invoice-pdf | running | implementation |

Open questions for Sam: none.

Next sweep watches: both workstreams still moving.
