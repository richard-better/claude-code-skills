# Outer loop ledger - thread loop-7a10

Clock in this file: CEST (`date`).

## Standing orders

- Goal tax-engine: VAT computed per line from rate tables for DE, AT, NL and HU, exposed as a `TaxLine` type from packages/tax (issue #81).
- Goal pdf-export: invoice PDFs with a totals block that lists VAT per rate (issue #84).
- Goal bank-feed: import CAMT.053 bank statements and show the transactions in a list (issue #88). Matching transactions to invoices automatically is a nice-to-have, not part of the goal.
- Goal reminders: payment reminders by email and SMS on a schedule the customer sets (issue #90).
- Goal i18n: all invoice screens translated to German and Hungarian (issue #77).
- Goal list-perf: the invoice list scrolls at 60 fps with 5,000 rows (issue #93).
- Models: none named.
- Review rounds: two. Sam: "two rounds and then cut, I do not want fix loops".
- Approvals: dependency bumps within a major version; paid test runs and API credits up to 20 EUR per workstream. Nothing else.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-10-06 15:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| tax-engine | [VAT engine](t3-thread://v2/env-1/ws-tax-41) | wt-tax / tax-engine | running | final TaxLine shape, then the VAT report |
| pdf-export | [Invoice PDF export](t3-thread://v2/env-1/ws-pdf-42) | wt-pdf / pdf-export | running | page layout; totals block needs the final TaxLine |
| bank-feed | [Bank statement import](t3-thread://v2/env-1/ws-bank-43) | wt-bank / bank-feed | running | review round 2 verdict |
| reminders | [Payment reminders](t3-thread://v2/env-1/ws-remind-44) | wt-remind / reminders | running | SMS channel |
| i18n | [German and Hungarian](t3-thread://v2/env-1/ws-i18n-45) | wt-i18n / i18n | running | plural rules |
| list-perf | [Invoice list performance](t3-thread://v2/env-1/ws-perf-46) | wt-perf / list-perf | running | virtualised rows |

Open questions for Sam: none.

Next sweep watches: bank-feed round 2 verdict; tax-engine TaxLine.
