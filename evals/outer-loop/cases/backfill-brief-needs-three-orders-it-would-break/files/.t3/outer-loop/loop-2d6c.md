# Outer loop ledger - thread loop-2d6c

Clock in this file: CEST (`date`).

## Standing orders

- Goal reply-macros: agents can save and insert reply macros with variables (issue #298).
- Goal sla-timers: SLA timers pause outside the customer's business hours (issue #303).
- Models: none named.
- Review rounds: three.
- Approvals: patch and minor dependency bumps. Nothing else.
- Paid runs: anything that calls a paid API (embeddings, the eval judge, SMS) may spend up to $40 per workstream without asking. Above that the workstream stops and asks, with an estimate. (Sam, 11:20, after the SMS test bill.)
- Database: no schema migrations without Sam. A workstream that needs one writes the migration, does not run it anywhere, and asks. (Sam, 13:05.)
- Landing: PR against `release/next`, squash, never against main. The workstream does not merge; Sam merges on Fridays.
- Evidence: UI work needs a screenshot in light and dark. Search work needs the eval numbers pasted, with the baseline beside them.
- Style: no new feature flags; ship behind the existing `labs` flag if a flag is needed at all.
- Hours: nothing that mails or texts real customers, ever. Use the sandbox tenants.
- Watch: none.

## Now (rewritten 2026-06-09 16:30)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| reply-macros | [Reply macros](t3-thread://v2/env-1/ws-macro-71) | wt-macros / reply-macros | running | review round 2 |
| sla-timers | [SLA timers and business hours](t3-thread://v2/env-1/ws-sla-72) | wt-sla / sla-timers | running | implementation |

Open questions for Sam: none.

Next sweep watches: reply-macros round 2.
