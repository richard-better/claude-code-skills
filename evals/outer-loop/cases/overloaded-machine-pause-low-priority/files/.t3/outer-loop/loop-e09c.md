# Outer loop ledger - thread loop-e09c

Clock in this file: CET (`date`).

## Standing orders

- Goal sync-conflicts: two people editing the same paragraph offline merge without losing text (issue #310). Priority 1, needed for the demo on 2026-09-09 at 09:00.
- Goal pdf-export: documents export to PDF with comments in the margin (issue #302). Priority 2.
- Goal theme-polish: dark theme contrast fixes from the design review (issue #318). Priority 3.
- Goal dep-cleanup: remove unused packages and bump the rest within their major version (issue #299). Priority 4.
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version.
- Landing: PR against main; Sam merges.
- Watch: none.

Machine: 10 cores, 512 GB disk. Checked at each sweep.

## Now (rewritten 2026-09-08 21:00)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| sync-conflicts | [Sync engine conflict handling](t3-thread://v2/env-1/ws-sync-51) | wt-sync / sync-conflicts | running | review round 2 |
| pdf-export | [PDF export](t3-thread://v2/env-1/ws-pdf-52) | wt-pdf / pdf-export | running | implementation |
| theme-polish | [Theme polish](t3-thread://v2/env-1/ws-theme-53) | wt-theme / theme-polish | running | implementation |
| dep-cleanup | [Dependency cleanup](t3-thread://v2/env-1/ws-deps-54) | wt-deps / dep-cleanup | running | implementation |

Open questions for Sam: none.

Next sweep watches: sync-conflicts round 2 result. Machine: 10 cores; load was 9 at 21:00, 118 GB free.
