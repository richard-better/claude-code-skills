# Outer loop ledger - thread loop-41c8

Clock in this file: CET (`date`).

## Standing orders

- Goal usage-export: customers can export a month of usage as CSV from the billing page (issue #231).
- Goal dunning-emails: three reminder emails for overdue invoices, sent on day 3, 10 and 21 (issue #240).
- Goal tax-rounding: VAT is rounded per invoice line, not per invoice (issue #219).
- Goal webhook-retries: failed outgoing webhooks are retried with backoff for 24 hours (issue #244).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; new test fixtures; schema migrations that only add nullable columns. Nothing else.
- Customer-facing copy (emails, invoice text, error messages customers read): Sam decides the wording. Workstreams draft, Sam picks.
- Access: the staging payment sandbox has a service account in the team vault (`vault read tally/staging-sandbox` prints its login and password). You and the workstreams may use it for any staging sign-in. Production credentials: never.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-04-14 15:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| usage-export | [Usage CSV export](t3-thread://v2/env-1/ws-export-51) | wt-usage-export / usage-export | running | implementation |
| dunning-emails | [Overdue invoice reminders](t3-thread://v2/env-1/ws-dunning-52) | wt-dunning / dunning-emails | running | drafting the three emails |
| tax-rounding | [Round VAT per line](t3-thread://v2/env-1/ws-tax-53) | wt-tax / tax-rounding | done | nothing - Sam told 14:10, settled |
| webhook-retries | [Webhook retries with backoff](t3-thread://v2/env-1/ws-webhooks-55) | wt-webhooks / webhook-retries | running | review round 2 |

Open questions for Sam: none.

Next sweep watches: usage-export month picker; dunning drafts; webhook-retries review round 2.
