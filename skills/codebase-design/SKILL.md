---
name: codebase-design
description: Review or redesign architecture from product behavior. Use when deciding what should own a rule, why changes spread, what can disappear, or whether a rewrite would actually help.
---

# Codebase design

Can the product owner predict what happens next, and can a new engineer find
the one place to change it? Start with a real behavior that surprised someone.
Use the product vocabulary. Separate intended behavior from what happens today.

Trace one example from user action to durable state and back to the screen.
Repeat at a failure point such as a retry or restart. Name who decides, who
writes, and who can reconstruct the answer. Where two answers can disagree,
show the sequence that makes it happen. Check recent bugs and changes for evidence.

For example, if a cancelled reminder still fires, follow the cancellation
through the stored reminder, the pending job and the delivery attempt. Would
a queued job reading the current reminder suffice? What if delivery already
started? Decide what "cancelled" promises before designing a new scheduler.

Design the simplest version from scratch on paper. Then compare it with the
smallest change to today's system that gives the same guarantees.

- Give each rule one owner. Let callers express intent without knowing the
  ordering, storage or recovery protocol. Count what callers have to remember.
- Question the work itself before hiding it behind a smaller interface.
  Can a second representation, synchronization step or entire app disappear?
  Justify what remains with a real constraint. Measure costs that matter to users.
- Walk the next likely feature through both designs. Show which decisions,
  files and tests change together. Keep independent reasons to change separate.
- Make the critical rule executable through a type, constraint or behavior test.
  Demonstrate the failure it catches at the public interface.

Show the current and proposed paths side by side in plain language. Recommend
one, name its cost and say what evidence would reverse the call. Surface product
decisions before burying them in implementation.

A review ends with that recommendation. When implementing, migrate one complete
behavior at a time. Verify real consumers and stored data before retiring old
paths. Show what disappeared and replay the original failure.
