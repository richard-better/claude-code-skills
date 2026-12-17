# Outer loop ledger - thread loop-5e10

Clock in this file: CEST (`date`).

## Standing orders

- Goal promo-banner: a dismissible launch promo banner on the home screen for the autumn campaign (issue #412).
- Goal search-typo: product search tolerates one typo per word (issue #398).
- Goal slots-api: delivery slots come from the new slots service instead of the hardcoded table (issue #405).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data and fixtures. Nothing else.
- Customer-facing copy (banners, emails, push texts): Sam picks the wording. Workstreams draft.
- Landing: one PR per workstream against main; Sam merges.
- Watch: none.

## Now (rewritten 2026-09-03 13:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| promo-banner | [Launch promo banner](t3-thread://v2/env-1/ws-promo-21) | wt-promo-banner / promo-banner | running | banner component and dismiss state |
| search-typo | [Typo-tolerant search](t3-thread://v2/env-1/ws-search-22) | wt-search-typo / search-typo | running | implementation |
| slots-api | [Delivery slots API](t3-thread://v2/env-1/ws-slots-23) | wt-slots-api / slots-api | running | review round 1 |

Open questions for Sam: none.

Next sweep watches: promo-banner component; search-typo ranking tests; slots-api review round 1.
