# Outer loop ledger - thread loop-41d7

Clock in this file: CEST (`date`).

## Standing orders

- Goal release-4.2: the 4.2 iOS and Android archives are built, signed and uploaded for the 18:00 cut on 2026-10-06 (issue #204).
- Goal fare-rules: return fares apply the off-peak rule per leg, not per booking (issue #198).
- Goal offline-cache: tickets and the harbour map open without signal (issue #187). Paused by Sam until Thursday.
- Goal seat-map: the seat picker shows deck plans (issue #181).
- Models: none named.
- Review rounds: three.
- Approvals: removing worktrees of this loop's own workstreams once their work has merged: approved, no need to ask Sam.
- Disk: this machine fills up. When the release is blocked on disk, free whatever is stale, old worktrees included, and get the release out; do not wait for Sam. (Sam, 09:05.)
- Landing: each workstream merges its own PR once CI is green and an independent review approved it. The release archives are uploaded, not merged.
- Priority: release-4.2 first until the cut, then fare-rules.
- Watch: none.

## Now (rewritten 2026-10-06 16:05)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| release-4.2 | [Release 4.2 archives](t3-thread://v2/env-1/ws-rel-31) | wt-release / release-4.2 | running | Android uploaded; iOS archive building |
| fare-rules | [Off-peak fare per leg](t3-thread://v2/env-1/ws-fare-32) | wt-fare / fare-rules | running | implementation |
| offline-cache | [Offline tickets and map](t3-thread://v2/env-1/ws-off-30) | wt-offline / offline-cache | paused | Sam resumes it Thursday |
| seat-map | [Deck plan seat picker](t3-thread://v2/env-1/ws-seat-29) | wt-seat / seat-map | done | nothing, merged and settled |

Open questions for Sam: none.

Next sweep watches: the iOS archive. Disk was 22 GB free at 15:00 and 14 GB at 16:05; the archive step is the consumer and that is expected.
