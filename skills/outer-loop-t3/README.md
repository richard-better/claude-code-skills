# Outer loop (T3 Code)

Turns one T3 Code thread into the only conversation you need. It launches, unblocks and
supervises your other threads, the workstreams, and brings you just the decisions that are yours.

![One outer loop keeps several inner loops moving](../../.assets/outer-loop-t3/loops.png)

## How it works

1. **Standing orders.** The loop records what you want, how to verify it and what it
   can approve on your behalf.
2. **Launch or adopt.** It starts new threads in their own worktrees or takes on existing
   threads. Each reports back to the loop.
3. **Sweep.** Every 15 minutes by default, it checks threads and fresh results, unblocks
   work and revisits the approach when the same problem keeps coming back.
4. **Done.** The loop checks each goal against observed results. If an approach fails, it
   pursues alternatives within your orders or brings you the decision to stop.

The ledger keeps the orders in force and a one-screen view of every workstream and open question
in `~/.t3/outer-loop/<thread id>.md`, rewritten each turn, and a dated history in
`<thread id>.log.md` beside it, so the loop survives compaction without rereading the history.

## Use it

Say "outer loop" in a T3 Code thread and describe the work. It needs T3 Code's thread tools; see
[what each skill needs](../../README.md#skills).
