---
name: full-land
description: Finish, prove and push the task directly to main when the user explicitly says "full land" or requests direct landing on main. Use full-send for a PR.
---

# Full land

An explicit direct landing request authorizes an ordinary push of this work to
main. Respect repository protections and separate release or deployment gates.
Check what a push triggers before acting.

Fetch the destination. Inspect the branch, working tree, index and every outgoing
commit. Work on main where allowed. If on another branch, establish the permitted
integration path first. Never publish unrelated local commits or disturb another
person's work. If a PR is required, explain the constraint and ask before switching workflows.

Finish the change in coherent commits. Reproduce the problem and show the fix
where it occurs. Run the repo checks and required reviews against the actual
candidate. Inspect each staged diff. Name a concrete blocker if proof is missing.

Fetch again. If main advanced, integrate safely, inspect the combined result
and renew affected proof and review. Push only the verified commit to main
with a normal fast-forward push. On a race, reassess from the new tip.
Never force, bypass checks or overwrite a concurrent change.

Confirm remote main contains that commit. Follow required post-push checks
through completion. If one fails, distinguish what already landed from what
remains broken and fix in scope with another verified commit. Report the
commit, evidence, decisions and any unverified rollout separately.
