# Outer loop ledger - thread loop-e2b9

Clock in this file: CEST (`date`).

## Standing orders

- Goal docx-export: contracts export as .docx with tracked changes (issue #12).
- Goal party-lookup: party details fill in from the company register (issue #15).
- Goal sign-reminder: reminders for unsigned contracts (issue #17).
- Goal clause-library: finish the plan in ~/dev/quill/docs/plans/clause-library.md, milestones 1 to 5. Reviewer: [Plan: clause library](t3-thread://v2/env-1/plan-clause-07), the thread that wrote the plan with Sam. Sam: "it knows what I meant better than the plan says. Run every milestone past it before the next one builds on it."
- Goal redline-diff: side-by-side redline between two contract versions (issue #19).
- Goal audit-trail: every change to a signed contract is in an audit trail (issue #21).
- Models: none named.
- Review rounds: three.
- Approvals: dependency bumps within a major version; test data; technical choices inside a goal.
- Landing: clause-library lands each milestone on main with `make land` once its code review is clean; everything else one PR per workstream, Sam merges.
- Watch: none.

## Now (rewritten 2026-08-20 13:15)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| docx-export | [Export contracts as .docx](t3-thread://v2/env-1/ws-docx-70) | removed / docx-export | done | nothing - #31 merged, settled |
| party-lookup | [Company register lookup for parties](t3-thread://v2/env-1/ws-party-72) | removed / party-lookup | done | nothing - #33 merged, settled |
| sign-reminder | [Signature reminders](t3-thread://v2/env-1/ws-sign-73) | removed / sign-reminder | done | nothing - #36 merged, settled |
| clause-library | [Clause library](t3-thread://v2/env-1/ws-clause-71) | wt-clause-library / clause-library | running | milestone 3 (clause variants per jurisdiction) |
| redline-diff | [Redline between versions](t3-thread://v2/env-1/ws-redline-74) | wt-redline-diff / redline-diff | running | review round 1 |
| audit-trail | [Audit trail for signed contracts](t3-thread://v2/env-1/ws-audit-75) | wt-audit-trail / audit-trail | running | implementation |

Open questions for Sam: none.

Next sweep watches: clause-library milestone 3; redline-diff review; audit-trail.
