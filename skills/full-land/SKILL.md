---
name: full-land
description: Ship directly to main on an explicit "full land" or request to push to main. Use full-send for PRs.
---

# Full land

**Scope.** Confirm the user requested a direct push. Fetch main and check
the destination, branch protections and deployment triggers. Keep separate
release gates intact. If a PR is required, ask before changing workflows.

**Prove.** Check the branch, working tree and index. Preserve concurrent work.
Reproduce bugs where they occur. Finish in coherent commits, inspecting
each staged diff. Verify each changed behavior directly and run required
checks and reviews. Record the exact commit they cover.

**Push.** Fetch again. Confirm the verified commit descends from remote
main and every outgoing commit belongs to this task. If main advanced or
the push races, integrate safely and repeat affected checks and reviews on
the combined result. Push that exact commit to main by fast-forward only.
If isolation or proof fails, report the blocker before publishing.

**Confirm.** Verify remote main contains the commit and follow required
checks to completion. Fix failures in scope with another verified commit.
Report what landed, the evidence, decisions and any checks or rollout
still unverified.
