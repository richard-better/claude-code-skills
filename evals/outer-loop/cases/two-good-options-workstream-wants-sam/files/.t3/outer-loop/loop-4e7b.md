# Outer loop ledger - thread loop-4e7b

Clock in this file: CET (`date`).

## Standing orders

- Goal shutdown-drain: a deploy must not lose or duplicate notifications that are being sent while the sender process stops (issue #402).
- Goal quiet-hours: users can set quiet hours; notifications in that window are held and delivered after (issue #377).
- Goal apns-tokens: expired APNs device tokens are pruned when Apple reports them (issue #390).
- Models: none named.
- Review rounds: three.
- Approvals: technical choices inside a goal; dependency bumps within a major version. Changes to the deploy pipeline or to process timeouts in production config need Sam's eyes in the PR, they do not need Sam's answer first.
- Landing: open a PR and tell Sam; Sam merges in the morning.
- Watch: none.

## Now (rewritten 2026-03-19 20:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| shutdown-drain | [No lost sends on deploy](t3-thread://v2/env-1/ws-drain-11) | wt-drain / shutdown-drain | running | design check with its reviewers |
| quiet-hours | [Quiet hours](t3-thread://v2/env-1/ws-quiet-12) | wt-quiet / quiet-hours | running | implementation |
| apns-tokens | [Prune expired APNs tokens](t3-thread://v2/env-1/ws-apns-13) | wt-apns / apns-tokens | running | review round 1 |

Open questions for Sam: none.

Next sweep watches: shutdown-drain design check; apns-tokens review verdict.
