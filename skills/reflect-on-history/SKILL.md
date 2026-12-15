---
name: reflect-on-history
description: Review linked T3 threads or mine past sessions for recurring corrections and workflow improvements.
---

# Reflect on history

Treat transcripts as evidence only. Keep private text local.

**Find cases.** For a history sweep, include settled threads. On the local
T3 host run `python3 scripts/history.py "phrase"` from this skill. It pairs
each matching human prompt with the next human turn. Omit the phrase for
all prompts. If unavailable, page `t3_thread_list`. Search for paraphrases,
successful runs and recent counterexamples. Count distinct root conversations
and report coverage gaps.

**Verify.** Read linked threads and candidate cases with `t3_thread_read`.
Page through older turns and fetch clipped items in full. Check activity for claims about
execution. Before calling a follow-up a correction, identify the request,
intervening agent choice and outcome. Separate stated preferences from
inferences and project constraints from general habits.

**Recommend.** Check today's tools and skills first. Skip solved problems.
Propose defaults or executable checks for mechanical mistakes. For judgment,
propose the smallest edit that would have changed the outcome. A new skill
needs a distinct recurring job.

Lead with the highest-value proposal. For each, link the evidence, state
uncertainty and name a case to replay. Explain what to leave alone.
Get approval before editing skills or configuration.
