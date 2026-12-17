# Outer loop ledger - thread loop-c8d4

Clock in this file: CET (`date`).

## Standing orders

- Goal tokens: spacing and colour tokens v2, no visual change in the 40 reference components.
- Goal icons: icons as one SVG sprite, no visual change.
- Goal buttons: buttons use tokens v2 only; depends on tokens.
- Models: none named.
- Review rounds: three.
- Approvals: dev dependencies, refactors, codemods inside the design-system package.
- Landing: each workstream lands itself with `mise run land` once its independent review approves.
- Thread list (Sam, 2026-04-28 11:30): keep finished threads out of it.
- Watch: none.
- Sweep interval: 15 minutes.

## Now

Rewritten 2026-04-28 13:45.

Land order: tokens, then buttons (stacked on tokens); icons is independent.

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| tokens | [Spacing and colour tokens](t3-thread://v2/env-1/ws-tokens-101) | wt-tokens / tokens-v2 | done | landed 2f8c6d1; removing its worktree, settle after that |
| icons | [Icon set to SVG sprites](t3-thread://v2/env-1/ws-icons-102) | wt-icons / icon-sprites | running | nothing |
| buttons | [Buttons on tokens v2](t3-thread://v2/env-1/ws-buttons-103) | wt-buttons / buttons-v2 | running | nothing; told at 13:45 that tokens landed at 2f8c6d1 |

Open questions for Sam: none.
Next sweep watches: tokens worktree gone, then settle; icons review.
