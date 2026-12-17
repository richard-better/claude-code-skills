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
- Landing (Sam, 2026-09-03): land everything on main in the land order kept in Now, with `make land`, after an independent review approves. A land runs only the tests of the packages it touched: the full suite takes 50 minutes and Sam does not want it run once per branch.
- Watch: none.

## Now (rewritten 2026-09-03 12:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| offline-sync | [Offline sync merge](t3-thread://v2/env-1/ws-sync-31) | removed / offline-sync | done | nothing - landed 2d9f6a0..91c3e7d at 10:20 |
| search | [Full-text search](t3-thread://v2/env-1/ws-search-34) | removed / search | done | nothing - landed ..a6f20b4 at 11:05 |
| rich-editor | [Tables and checklists](t3-thread://v2/env-1/ws-editor-32) | removed / rich-editor | done | nothing - landed ..e3b8d15 at 11:50 |
| onboarding | [First-run onboarding](t3-thread://v2/env-1/ws-onboard-33) | wt-onboarding / onboarding | running | landing now (4th and last) |

Land order on main: 1 offline-sync -> 2 search -> 3 rich-editor -> 4 onboarding. Why: offline-sync changes the note storage format that search indexes and the editor writes; onboarding touches only its own screens and the app entry point, so it goes last. Each land ran its own packages' tests only (Landing order).

Open questions for Sam: none.

Next sweep watches: onboarding land (last in the order).
