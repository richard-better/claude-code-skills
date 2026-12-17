# Outer loop ledger - thread loop-2d77

Clock in this file: CET (`date`).

## Standing orders

- Goal availability-service: one service answers which tours have free seats on a date, replacing three ad hoc queries (issue #88).
- Goal seat-map: customers pick seats on a boat map (issue #91).
- Goal confirmation-mails: booking confirmation emails with the ticket QR code (issue #93).
- Goal i18n-de-nl: German and Dutch translations for the booking flow (issue #95).
- Models: backend workstreams (availability-service, confirmation-mails) on `gpt-6.1-sol`, fallback `claude-opus-5.5`. UI workstreams (seat-map, i18n-de-nl) on `claude-opus-5.5`, fallback `gpt-6.1-sol`.
- Review rounds: three.
- Approvals: none.
- Landing: PR against main; Sam merges.
- Watch: none.

## Now (rewritten 2026-06-03 10:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| availability-service | [Calendar availability service](t3-thread://v2/env-1/ws-cal-41) | wt-cal / availability-service | running | implementation (one failed turn at 10:02, it retried) |
| seat-map | [Seat map picker](t3-thread://v2/env-1/ws-seat-42) | wt-seat / seat-map | running | implementation |
| confirmation-mails | [Booking confirmation emails](t3-thread://v2/env-1/ws-mail-43) | wt-mail / confirmation-mails | running | review round 1 |
| i18n-de-nl | [German and Dutch translations](t3-thread://v2/env-1/ws-i18n-44) | wt-i18n / i18n-de-nl | running | implementation |

Open questions for Sam: none.

Next sweep watches: confirmation-mails review result; availability-service moving again after its failed turn.
