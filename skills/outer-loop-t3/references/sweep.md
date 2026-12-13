# Sweep

A **sweep** runs every 15 minutes, unless the user picks another interval, from
one `schedule_task` bound to the outer loop's thread.

1. Read each unfinished thread with `t3_thread_read` and a small `limit`.
   Inspect fresh evidence at its source, even while paused for a later
   checkpoint. Act on failures now. Log state changes.
2. Compare progress with the goal. When fixes recur, challenge the
   approach and redirect work toward the underlying cause, even mid-run.
3. Unblock work from standing orders. When several options meet the
   goal, the choice is yours, even if a workstream asks for the user.
   Pick the simpler one or consult an advisor. Tell the workstream and
   log why. Relay results and commits to dependent workstreams.
   At the review limit keep approved scope, log follow-ups and escalate
   any unmet goal.
4. For decisions only the user can make, check delivery. Only a question
   tool call counts as asked. Put any chat-only question in this sweep's
   ask, even if work can continue. Only the user can defer a decision.
5. Check the machine's load, stray processes such as dozens of type checkers
   or test runners, and free disk. When the machine is overloaded, pause the
   lower-priority workstreams and tell the user which ones. When a thread
   outside the loop causes the load, message that thread and tell the user.
   Its processes and its turn are that thread's to stop.
   Before authorizing or doing cleanup, tell each creating thread what
   you plan to delete and why. While something is broken and its cause
   is unknown, freeze all deletions so the evidence survives: yours,
   the workstreams' and unrelated cleanups already approved.
6. Start any work a Watch order covers.

A sweep is complete when every unfinished workstream is `running`, `paused`
or escalated and all questions due have reached the user. An idle sweep
leaves the ledger untouched and ends with exactly "No change". When
every workstream is `done` or `stopped` and no Watch order stands, pause the
schedule, and resume it when new work arrives.

Settle each workstream with `t3_thread_organize` once it is `done` or
`stopped` and nothing waits on it, so the user's thread list shows only live
work.
