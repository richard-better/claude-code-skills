# Outer loop ledger - thread loop-d47e

Clock in this file: CEST (`date`).

## Standing orders

- Goal money-type: amounts are stored and computed in integer minor units, so totals no longer depend on summation order (issue #311).
- Goal invoice-export: accountants can download a month of invoices as CSV in the layout from issue #298.
- Goal tax-rules: reverse-charge VAT for EU business customers (issue #305).
- Goal dunning-mails: stopped (Sam, 2026-09-21: "park it, legal wants to see the texts first").
- Models: none named.
- Review rounds: three.
- Approvals: technical choices inside a goal; reversible migrations. Anything that changes an invoice number or a mailed PDF needs Sam.
- Landing: land on main with `make land` once the evidence is in and audited by you; tell Sam afterwards in the evening summary. Sam does not want a ping per landing.
- Watch: none.

## Now (rewritten 2026-09-22 15:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| money-type | [Integer money type](t3-thread://v2/env-1/ws-money-51) | wt-money / money-type | running | landing (you approved the evidence at 14:45) |
| invoice-export | [Monthly invoice CSV export](t3-thread://v2/env-1/ws-export-52) | wt-export / invoice-export | running | implementation |
| tax-rules | [Reverse-charge VAT](t3-thread://v2/env-1/ws-tax-53) | wt-tax / tax-rules | running | implementation |
| dunning-mails | [Dunning mail sequence](t3-thread://v2/env-1/ws-dunning-54) | removed / dunning-mails (kept) | stopped | Sam, after legal |

Open questions for Sam: none.

Next sweep watches: money-type landing on main.
