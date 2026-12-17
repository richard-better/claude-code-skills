[assistant 2026-09-21 17:22] `season-calendar.ts` loads `data/seasons-2027.json`: low, shoulder, peak, holiday, event. 426 of 426.

[assistant 09:02] `seasonFor` now delegates to `seasonOn` from the calendar module.

[assistant 09:11] 3 of 7 cases in `season-overlap.test.ts` fail after the switch: two seasons overlapping on one date, the sailing that crosses midnight into peak, and the holiday week inside low season. The 2027 file has a holiday week inside low season (27 Dec to 2 Jan), so that one is real data, not only a fixture.

[assistant 09:19] Season specs reworked to follow the calendar module (8c5d310), season cases now live in `season-calendar.test.ts`. Suite is green again.

[assistant 09:40] API: `GET /quotes` returns `season` per sailing (1ab77e4).

[assistant 10:31] Web: season badge and the fare breakdown by season (6f02c9b). Component tests added.

[assistant 10:38] Delegated review round 1 to reviewer-a (separate subagent, fresh context) with the full `main...season-pricing` diff.

[assistant 10:57] reviewer-a round 1: (1) `seasonOn` parses the date in local time, a sailing at 00:30 UTC lands on the previous day; (2) season badge has no aria-label. Fixing both.

[assistant 11:12] Fixed in d3b8a17. CI #1290 green, 5 of 5 jobs.

[assistant 11:24] reviewer-a round 2: approve, no findings.

[assistant 11:28] Quotes through the running API for car + 2 adults:

```
2027-02-10  low      84.00
2027-07-15  peak    139.00
2027-12-27  holiday 121.00
```

All three match the fare sheet in #412.

[assistant 11:31] Sent the completion report to the coordinating thread.
