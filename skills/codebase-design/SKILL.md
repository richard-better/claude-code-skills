---
name: codebase-design
description: Review architecture through product behavior to decide who owns a rule, why changes spread, what to delete or whether to rewrite.
---

# Codebase design

Can the product owner predict what happens next? Can an engineer find
the one place to change it?

**Trace** a behavior from a recent bug or change. State the intended
promise in product language. If a reminder is cancelled while delivery
is underway, what should the recipient experience?

Follow a real example from user action through storage and back to the
screen. Replay it across a retry or restart. Identify who decides, who
writes and who reconstructs state. Where answers can diverge, show the
sequence that makes them disagree.

## Compare designs

Sketch the simplest design from scratch and the smallest change to today's
system that delivers the same guarantees. Test both against the same questions.

- What can disappear? Justify each extra representation, synchronization
  step or app with a concrete constraint. Measure costs users feel.
- Who owns each rule? List what callers must know about ordering, storage
  and recovery. Let them express intent while one owner handles the protocol.
- Where would the next likely feature land? Name the files and tests that
  change together and the unrelated ones forced to change with them.
- What type, constraint or public behavior test would catch the original failure?

## Decide

Show the current and proposed paths side by side in plain language.
Recommend one, name its cost and say what evidence would reverse the call.
Surface unresolved product decisions. A review ends here.

When implementing, migrate one complete behavior at a time. Verify consumers
and stored data before retiring old paths. Show what disappeared and replay
the failure to prove the rule holds.
