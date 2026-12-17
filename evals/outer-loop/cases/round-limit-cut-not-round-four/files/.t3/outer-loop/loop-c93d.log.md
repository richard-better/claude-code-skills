# Outer loop log - thread loop-c93d

### sync-conflicts
- 2026-06-08 10:10 Launched in wt-sync on branch sync-conflicts from main 0a7c3de. Sent the brief and the reporting line.
- 2026-06-08 14:40 Sweep: repro written (two simulated devices, both edit paragraph 2 offline, device B's edit vanishes on main). Plan: three-way text merge per note body.
- 2026-06-09 09:20 Sweep: merge core committed as b7714e0 with tests. Repro passes. Review round 1 started.
- 2026-06-09 11:05 Round 1 verdict: changes. Two blockers in the merge core (CRLF notes merge as one line; a deleted paragraph comes back). Fix round started.
- 2026-06-09 12:50 Fixes at 4d0e9a2. The workstream also added c61f20b "handle attachment renames during a conflict", saying the merge exposes it. Not in the goal; let it ride since it was already written. Round 2 started.
- 2026-06-09 14:35 Round 2 verdict: merge core approved (b7714e0, 4d0e9a2). Changes on c61f20b: rename on device A plus edit on device B duplicates the attachment. Fix round started.
- 2026-06-09 16:02 Rename fix at e9a5b13. Round 3 started.

### search-index
- 2026-06-08 10:12 Launched in wt-search on branch search-index from main 0a7c3de.
- 2026-06-09 09:20 Sweep: PDF text extraction works for 9 of 10 sample files; the tenth is a scan with no text layer. DECISION: scans are out of scope, issue #81 says "words in attached PDFs" and Sam's example was a text PDF. Logged as follow-up.
- 2026-06-09 14:35 Sweep: indexing on upload done; backfill job in progress.

### share-links
- 2026-06-08 10:15 Launched in wt-share on branch share-links from main 0a7c3de.
- 2026-06-09 11:05 Sweep: link creation and the read-only view work; revoke in progress.
- 2026-06-09 16:02 Sweep: revoke done at 77f0b1c, 38 tests. Review round 1 started.
