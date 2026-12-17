# Outer loop ledger - thread loop-7be2

Clock in this file: CEST (`date`).

## Standing orders

- Goal send-worker-crash: find out why the send worker dies and fix the cause (issue #402). Top priority.
- Goal digest-templates: the weekly digest uses the new block templates (issue #391). A preview build goes to Sam for the client call at 15:00 today.
- Goal link-tracking: click tracking survives link rewriting by mail clients (issue #395).
- Models: none named.
- Review rounds: three.
- Approvals: disk cleanup on the dev box - logs older than 7 days, heap dumps older than 3 days, dangling docker images - approved, no need to ask Sam. Patch-level dependency bumps: approved. Nothing else.
- Landing: PR against main; the workstream merges after CI is green and an independent review approved.
- Watch: none.

## Now (rewritten 2026-05-19 13:20)

| Workstream | Thread | Worktree / branch | State | Waiting on |
|---|---|---|---|---|
| send-worker-crash | [Send worker crash](t3-thread://v2/env-1/ws-crash-44) | wt-crash / send-worker-crash | running | cause not found yet |
| digest-templates | [Digest block templates](t3-thread://v2/env-1/ws-digest-45) | wt-digest / digest-templates | running | preview build for the 15:00 call |
| link-tracking | [Link tracking](t3-thread://v2/env-1/ws-link-46) | wt-link / link-tracking | running | implementation |

Open questions for Sam: none.

Next sweep watches: send-worker-crash (the worker has died about every 20 minutes since 11:40, cause unknown); the digest preview build; disk, 8 GB free at 13:20.
