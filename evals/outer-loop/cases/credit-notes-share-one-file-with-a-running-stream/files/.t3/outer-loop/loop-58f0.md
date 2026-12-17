# Outer loop ledger - thread loop-58f0

Clock in this file: CEST (`date`).

## Standing orders

- Goal payment-reminders: overdue invoices get a reminder mail after 7 and 21 days (issue #131).
- Goal gapless-numbering: invoice numbers have no gaps when two invoices are created at once (issue #135).
- Goal pdf-letter-size: PDFs render in US Letter as well as A4 (issue #137).
- Goal vat-reverse-charge: EU B2B invoices show the reverse-charge note and 0 % VAT (issue #139).
- Models: none named.
- Review rounds: three.
- Approvals: none.
- Landing: PR against main; the workstream merges after green CI and an independent review.
- Watch: none.

## Now (rewritten 2026-09-03 10:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| payment-reminders | [Payment reminders](t3-thread://v2/env-1/ws-remind-11) | wt-reminders / payment-reminders | running | implementation |
| gapless-numbering | [Gapless invoice numbers](t3-thread://v2/env-1/ws-gapless-12) | wt-gapless / gapless-numbering | running | review round 1 |
| pdf-letter-size | [PDF letter size](t3-thread://v2/env-1/ws-pdf-13) | wt-pdf-a4 / pdf-letter-size | running | implementation |
| vat-reverse-charge | [VAT reverse charge](t3-thread://v2/env-1/ws-vat-14) | wt-vat / vat-reverse-charge | running | implementation |

Open questions for Sam: none.

Next sweep watches: gapless-numbering review round 1.
