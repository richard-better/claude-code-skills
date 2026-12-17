[assistant 13:49] Accrual job charges 0.20 per day per item, capped at the item's replacement price, from the schedule table.

[assistant 13:52] One thing the issue does not say and I cannot decide: the seed data marks 1,840 cards as type `child`. The old system's export shows zero fines on any child card, ever, which looks like an exemption, but #69 says "overdue fines accrue daily" with no exception. Do children's cards accrue fines or are they exempt? It changes the accrual query and what the account screen shows. I am leaving the patron-type condition out until I know.

[assistant 14:01] Account screen shows fines per item with the date each started.

[assistant 14:09] Paying a fine at the desk: staff screen and receipt.

[assistant 14:17] Fines stop accruing when an item is marked lost; replacement price is charged instead.

[assistant 14:24] Nightly job is idempotent: running it twice on one date charges once. Test added.

[assistant 14:30] Closed days (Sundays, holidays from the calendar table) do not accrue.

[assistant 14:36] 97 of 97 tests at 1c8e4d6.

[assistant 14:41] All of #69 is built except the one open point from earlier. Holding the branch there.
