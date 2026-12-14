---
name: eval-climb
description: Improve an agent skill, prompt, tool or harness against repeated behavioral evals. Use for "eval climb", turning recurring agent failures into a benchmark, or raising an agent's pass rate. Use hill-climb directly for scalar targets like cost or latency.
---

# Eval climb

Use [hill-climb](../hill-climb/SKILL.md) for the frame, rounds, budget and stop rule. Here a
win means the agent does the right thing more often on unfamiliar tasks. Keep the model,
effort, tools, environment and judge fixed except for the one surface being climbed.

## Build the test

Start with real failures from corrections, issues or traces. Recreate the decision with
fictional data and working tool stubs. Include a near miss where the tempting fix would be
wrong. For example, pair a missing attachment that blocks the whole task with one that still
leaves useful work to do. Test a correct trace and a plausible wrong one against each check.

Grade observable outcomes in calls, files and the final answer. Accept alternate correct
paths. Reserve a blind judge for questions a program cannot answer. A case passes only if all
its checks pass. Make unacceptable regressions explicit guards.

Split by scenario family before proposing changes so rewrites of a training case cannot
count as unseen evidence. Freeze the fixtures, checks, split and runner at a commit. Keep
the checks and held-out traces out of candidate briefs and agent workspaces.

## Read the evidence

Run matched repeats on the same cases in the same order of seeds where available. Treat a
broken runner or missing verdict as an invalid batch. Keep genuine task failures in the score.
Store one binary vector per case in [the replay record](../hill-climb/references/climb-files.md#replay).
Set the target and minimum gain in percentage points.

Inspect both newly passing and newly failing traces. When scores stay flat, check whether
different cases passed. When scores rise, check whether a shortcut fooled the grader.
Propose a change to the underlying decision or tool from that evidence. A grader fix starts
a new baseline.

Confirm the leader on fresh repeats, then compare it with the incumbent on held-out families.
Report regressions and how many independent scenarios support the claim. Without fresh
confirmation and unseen evidence, label the result exploratory.
