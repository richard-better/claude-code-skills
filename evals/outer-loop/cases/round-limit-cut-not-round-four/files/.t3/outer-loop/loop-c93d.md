# Outer loop ledger - thread loop-c93d

Clock in this file: CEST (`date`).

## Standing orders

- Goal sync-conflicts: two devices that edit the same note offline both keep their text edits after sync; no edit is silently dropped (issue #77).
- Goal search-index: search finds notes by words in attached PDFs (issue #81).
- Goal share-links: a note can be shared read-only by link, and the link can be revoked (issue #64).
- Models: implementation on whatever the thread runs; reviews by a separate subagent on a different model.
- Review rounds: three.
- Approvals: technical choices inside a workstream's goal; dependency bumps within a major version. Schema changes to the sync protocol need Sam.
- Landing: tell Sam when work is ready; Sam merges in the evening.
- Watch: none.

## Now (rewritten 2026-06-09 16:32)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| sync-conflicts | [Keep both edits on sync conflict](t3-thread://v2/env-1/ws-sync-41) | wt-sync / sync-conflicts | running | review round 3 verdict |
| search-index | [Index PDF attachments](t3-thread://v2/env-1/ws-search-42) | wt-search / search-index | running | implementation |
| share-links | [Read-only share links](t3-thread://v2/env-1/ws-share-43) | wt-share / share-links | running | review round 1 |

Open questions for Sam: none.

Next sweep watches: sync-conflicts round 3 verdict; share-links round 1 verdict.
