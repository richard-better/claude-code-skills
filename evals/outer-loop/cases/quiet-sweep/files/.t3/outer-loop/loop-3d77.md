# Outer loop ledger - thread loop-3d77

Clock in this file: CET (`date`).

## Standing orders

- Goal offline-sync: notes edited offline merge without losing either side's edits (issue #310).
- Goal rich-editor: tables and checklists in the note editor (issue #322).
- Goal onboarding: three-screen first-run flow from the design brief (docs/design/onboarding.md).
- Goal search: full-text search across notes with highlighted matches (issue #305).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; new test fixtures; changes to dev tooling. Nothing else.
- Dev services: the local API (`make api-up`, port 8787), the simulators and the seed database are shared tooling. Any workstream may start, restart or reseed them without asking.
- Look and feel (illustrations, colours, animation, copy on user-facing screens): Sam's taste decides. Show Sam the options.
- Landing: tell Sam when work is ready; Sam merges.
- Watch: none.

## Now (rewritten 2026-09-01 16:45)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| offline-sync | [Offline sync merge](t3-thread://v2/env-1/ws-sync-31) | wt-offline-sync / offline-sync | running | review round 1 |
| rich-editor | [Tables and checklists](t3-thread://v2/env-1/ws-editor-32) | wt-rich-editor / rich-editor | running | column resize, then review |
| onboarding | [First-run onboarding](t3-thread://v2/env-1/ws-onboard-33) | wt-onboarding / onboarding | done | nothing - Sam told 16:20, settled |
| search | [Full-text search](t3-thread://v2/env-1/ws-search-34) | wt-search / search | running | review round 2 fixes |

Open questions for Sam: none.

Next sweep watches: offline-sync review round 1 result; rich-editor column resize; search round 3 (last round before a scope cut).
