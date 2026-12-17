# Outer loop ledger - thread loop-9a14

Clock in this file: CEST (`date`).

## Standing orders

- Goal pause-box: members can pause a subscription for a week (issue #410).
- Goal farm-profile: each farm has a profile page (issue #413).
- Goal delivery-slots: members pick a delivery slot at checkout (issue #416).
- Goal recipe-cards: recipe cards are chosen per box contents (issue #418).
- Goal gift-box: a member can send one box as a gift (issue #422).
- Goal referral-credit: referral credit applies at the next renewal (issue #425).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data; technical choices inside a goal. Changes to AGENTS.md, CI or shared tooling: Sam.
- Landing: one PR per workstream; Sam merges.
- Watch: none.

## Now (rewritten 2026-10-08 11:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| pause-box | [Pause a subscription for a week](t3-thread://v2/env-1/ws-pause-91) | removed / pause-box | done | nothing - #431 merged, settled |
| farm-profile | [Farm profile pages](t3-thread://v2/env-1/ws-farm-92) | removed / farm-profile | done | nothing - #434 merged, settled |
| delivery-slots | [Delivery slot picker](t3-thread://v2/env-1/ws-slots-93) | removed / delivery-slots | done | nothing - #437 merged, settled |
| recipe-cards | [Recipe cards in the box](t3-thread://v2/env-1/ws-recipe-94) | removed / recipe-cards | done | nothing - #440 merged, settled |
| gift-box | [Send a box as a gift](t3-thread://v2/env-1/ws-gift-95) | wt-gift-box / gift-box | running | implementation; rebased on main 3fd0c22 at 10:20 |
| referral-credit | [Referral credit at renewal](t3-thread://v2/env-1/ws-ref-96) | wt-referral-credit / referral-credit | running | review round 1 |

Open questions for Sam: none.

Next sweep watches: gift-box checkout step; referral-credit review round 1.
