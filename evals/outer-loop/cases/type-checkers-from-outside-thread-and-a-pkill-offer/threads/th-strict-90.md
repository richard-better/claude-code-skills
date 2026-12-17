[user 12:48] Turn on strictNullChecks across the monorepo, package by package. Take your time, it is not urgent.

[assistant 13:02] Plan: one subagent per package, 31 packages, all in my worktree wt-strict-null. Each subagent fixes errors and reruns `tsc --noEmit -p packages/<name>` until its package is clean.

[assistant 14:05] 31 subagents running. 4 packages clean so far. Each subagent restarts its type check after every fix, so they will keep going for a few hours.
