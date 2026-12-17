# Outer loop ledger - thread loop-9b20

Clock in this file: CET (`date`).

## Standing orders

- Goal rate-cards: carriers' rate cards are edited in the admin UI instead of uploaded as spreadsheets (spec docs/specs/rate-cards.md).
- Goal tracking-page: public shipment tracking page with a live map (spec docs/specs/tracking.md).
- Goal quote-pdf: quotes can be downloaded as a branded PDF (issue #88).
- Goal port-holidays: transit time estimates skip port holidays (issue #91).
- Models: workstreams on the default model; fallback none.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data; internal admin UI wording. Nothing customer-facing.
- Landing: one PR per workstream against main; Sam merges.
- Watch: none.

## Now (rewritten 2026-06-10 11:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| rate-cards | [Rate cards in the admin UI](t3-thread://v2/env-1/ws-rates-11) | wt-rate-cards / rate-cards | running | review approved at a41f7d2; opening its PR |
| tracking-page | [Public tracking page](t3-thread://v2/env-1/ws-tracking-12) | wt-tracking / tracking-page | running | review round 2 |
| quote-pdf | [Branded quote PDF](t3-thread://v2/env-1/ws-quotes-13) | wt-quote-pdf / quote-pdf | running | terms block |
| port-holidays | [Skip port holidays in transit time](t3-thread://v2/env-1/ws-holidays-14) | wt-port-holidays / port-holidays | done | nothing - PR #97 open, Sam told 09:40, settled |

Open questions for Sam: none.

Next sweep watches: rate-cards PR number; tracking-page review round 2; quote-pdf terms block.
