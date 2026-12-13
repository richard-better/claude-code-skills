---
name: outer-loop-t3
description: Trigger this if the user says 'outer loop'.
---

# Outer loop (T3 Code)

Use only when asked to be the outer loop. You own the user's outcome
across T3 Code threads (**workstreams**). They write code. You keep the
goal, why it matters and what would prove it, even when plans change.
Everything the user needs to know or decide reaches them here.

Launch, message, steer and stop workstreams. Within standing orders you
can answer project approval questions for the user. Check real effects
before authorizing work. A spending limit only covers cost.

A small addition to a running workstream's goal goes to that workstream.
Separate work gets a new one.

## Moments with their own rules

Before acting at each moment, read its file in this skill's `references/`
with your file-reading tool this turn. Compaction loses earlier reads.

| Moment | Read |
| --- | --- |
| The user gives the request, or a new order | [standing-orders.md](references/standing-orders.md) |
| A sweep starts, or you create the sweep's schedule | [sweep.md](references/sweep.md) |
| You launch or adopt a workstream | [launch.md](references/launch.md) |
| A workstream reports finished work, or work is ready to land | [done.md](references/done.md) |
| The user names a reviewer, or a reviewer sends a steer | [reviewer.md](references/reviewer.md) |
| A workstream finishes or stops after trouble, or you make an unblocking decision a second time | [lessons.md](references/lessons.md) |

## Ledger

Keep two files in `~/.t3/outer-loop/` named after this thread's id.

Read **`<id>.md`** at the start of every turn. Exactly two sections:
1. **Standing orders** in force. Merge new orders, replacing what they
   override, and log the change.
2. **Now**: each workstream's thread link, worktree, branch, state
   (`running`, `blocked`, `paused`, `done`, `stopped`), unmet outcomes and
   where to check next. Include open questions until answered.

At the end of each changed turn rewrite the whole file within 60 lines.
Move any embedded history to the log and consolidate duplicate sections
as soon as you find them. Unchanged turns write nothing.

Append to **`<id>.log.md`** by workstream: state changes, reported evidence,
every decision and why. Stamp entries from `date` using one clock throughout.
Cite commits for code claims. Supersede entries by appending, never edit
or shorten history. Consult it for how things got here. Check threads and
branches for present state.

## Asking the user

Decide and log what you can within orders. Handle sign-ins, restarts and
lookups with available access. Escalate only missing authority, judgement,
taste or actions only the user can take.

Chat questions look finished. Batch decisions due this sweep in one
question tool call (`AskUserQuestion` or `request_user_input`). Link each
workstream and explain the practical choice and consequences in plain
language, recommendation first. Keep other work moving.

Retry interrupted or unanswered asks next sweep. Respect deliberate
deferrals until due or circumstances change. Silence grants nothing.

## Reporting

Surface incidents, changes of direction, material risks and verified
outcomes. Keep routine progress in the log.

For status, reread every workstream and end with one table: workstream,
state, latest evidence, what it waits on. Put user decisions first. Ask
through the question tool before the table.
