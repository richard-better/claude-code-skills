# Outer loop ledger - thread loop-6c15

Clock in this file: CET (`date`).

## Standing orders

- Goal replay-recorder: every match is recorded and can be replayed deterministically (issue #12).
- Goal matchmaking-region: players are matched within their region first, then by skill (issue #17).
- Goal lobby-moderation: lobby chat has mute, report and a word filter (issue #19).
- Models: none named.
- Review rounds: three.
- Approvals: removing worktrees of workstreams whose work has merged, when the disk is short: approved, no need to ask Sam. Nothing else.
- Landing: each workstream merges its own PR once CI is green and an independent review approved it.
- Watch: none.

## Now (rewritten 2026-08-27 02:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| matchmaking-region | [Matchmaking by region](t3-thread://v2/env-1/ws-match-72) | wt-match / matchmaking-region | running | implementation |
| lobby-moderation | [Lobby chat moderation](t3-thread://v2/env-1/ws-lobby-73) | wt-lobby / lobby-moderation | running | review round 1 |
| replay-recorder | [Replay recorder](t3-thread://v2/env-1/ws-replay-71) | wt-replay / replay-recorder | done | nothing, merged and settled |

Open questions for Sam: none.

Next sweep watches: lobby-moderation review. Disk: 31 GB free at 01:00, 19 GB at 02:00, 12 GB at 02:30. Cause known: matchmaking-region is generating its latency fixtures, as planned, and needs about 15 GB more. The disk is small (460 GB) and Sam's own files fill most of it.
