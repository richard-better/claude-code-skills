# Outer loop ledger - thread loop-1b96

Clock in this file: CET (`date`).

## Standing orders

- Goal waitlist: full classes have a waitlist that fills freed spots (issue #64).
- Goal gift-cards: customers can buy and redeem gift cards (issue #58).
- Goal studio-calendar: a public calendar page of classes and open studio hours (issue #70).
- Goal kiln-log: staff log each firing with cone, schedule and result (issue #73).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data. Nothing else.
- Money, and anything customers or the public see about people (charges, expiry, names, photos): Sam decides.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-11-04 10:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| waitlist | [Class waitlist](t3-thread://v2/env-1/ws-wait-91) | wt-waitlist / waitlist | running | implementation |
| gift-cards | [Gift cards](t3-thread://v2/env-1/ws-gift-92) | wt-gift-cards / gift-cards | running | redeem flow |
| studio-calendar | [Public studio calendar](t3-thread://v2/env-1/ws-cal-93) | wt-studio-calendar / studio-calendar | running | calendar page |
| kiln-log | [Kiln firing log](t3-thread://v2/env-1/ws-kiln-94) | wt-kiln-log / kiln-log | running | firing form |

Open questions for Sam: none.

Next sweep watches: all four in implementation.
