---
name: quota-window
description: Check plan limits, estimate session costs, plan work before reset or stop specified runs.
---

# Quota window

Run `python3 scripts/usage.py --hours 5` from this skill for live CLIProxyAPI
limits and local Claude/Codex costs. See `--help` for session, T3 thread and
time filters. Report gaps. API-equivalent USD cannot predict quota remaining
or actual charges. For estimates or plans, stop at the recommendation.

**Budget.** Verify account, model, remaining allowance, shorter limits and
automatic billing. State a dated cutoff with time zone allowing cancellation
and verification before reset or any earlier deadline. Require explicit
approval for overage or additional providers.

**Hard stop.** Verify independent cancellation covers exactly the scoped
runs, future children and queued retries even if this conversation stalls.
If unavailable, pause launches and offer a bounded alternative.

**Work.** Choose authorized independent jobs with useful partial results.
Assign deliverables, deadlines and budgets. Include concurrent consumption
when checking capacity before launches or authorized model switches.

**Close.** At cutoff or exhaustion cancel scoped work, verify every run and
remove temporary controls. Report results, unfinished work, measured usage
if available and anything still running.
