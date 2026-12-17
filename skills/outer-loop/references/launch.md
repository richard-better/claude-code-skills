# Launch or adopt

Every workstream gets this **reporting line**, with this thread's link:

> I'm coordinating this work from `<link>`. If you get stuck or need a
> decision, message me there with `t3_thread_send`, and keep going on
> whatever you can meanwhile. When you finish, send me what you did, where it
> is (branch and commit), and the evidence that it works. Remove each
> worktree you or your subagents created once its work has landed.

- **Adopt** a thread the user names. Read it with `t3_thread_read`, record
  its state, and send it the reporting line.
- **Launch** a new one with `t3_thread_launch`, in its own worktree. If the
  work touches the same files as a running workstream, stack it on that
  workstream's branch or wait for it to finish. Urgent work stacks: two
  branches that edit the same files from the default branch rebase on every
  land, which costs more than the wait. A launched thread has none of
  this conversation, so its brief carries the goal, what done looks like, the
  relevant standing orders, and the reporting line. Point at issues, specs
  and commits instead of restating them.

A launch or adoption is complete when every workstream is in the ledger with a
thread link and a worktree.