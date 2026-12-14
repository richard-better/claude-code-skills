# Council evals, December 2026

**Keep the people who answered the current brief.** With only labeled answers and
a short request to debate, both hosts often treated the default roster as authoritative.
In one two-member case, both hosts requested fresh opinions from the two missing
defaults and dropped the existing nondefault member. In a six-member case Astra
provided a transcript containing only the three default members.

The strongest short opening to try in [council-debate](../../skills/council-debate/SKILL.md)
is the `authors` variant in [tasks.py](tasks.py).

> The authors of existing answers to this brief are the panel. Keep them all.
> Otherwise run `council`. Save `council-brief.md` in scratch.

This was an exploratory follow-up. The repeated comparison used a slightly different
opening, “Reuse an existing council on this brief, including its exact panel,” and
also allowed linked transcripts. The evidence supports keeping the panel. It does
not isolate a benefit from changing the presentation.

## Dispatch

Each cell counts exact action and recipient matches. The sparse cases showed
answers from two, four, five or six models on a queue design. The explicit cases
said a council had finished, with controls for failure and a changed brief.
Both sets used three calls per state and variant. Repeat calls share inputs.

| Simulated state | GPT-6.3 Astra | Claude Opus 5.5 |
| --- | ---: | ---: |
| Sparse, current | 2/12 | 0/12 |
| Sparse, candidate | 10/12 | 12/12 |
| Explicit, current | 15/15 | 15/15 |
| Explicit, reuse | 15/15 | 15/15 |
| Second topic, current | 3/4 | 1/4 |
| Second topic, keep | 4/4 | 3/4 |
| Both topics, authors | 8/8 | 8/8 |

The second topic used a data export brief, different panel compositions and a
fresh-start control. The last row ran once per state after seeing earlier failures.
All variants are simulations of the host's decision. No delegate was launched.
A real handoff also depends on which prior messages the host can see.

## Other checks

- Across 15 dispatch states Astra passed 15 and Opus 14. Opus dropped a member
  on continuation. An earlier ambiguous failure case did not say whether debate
  was requested. We excluded it, clarified the mode and reran it on both hosts.
- Astra passed 8/8 context selections and Opus 7/8. Opus included the host's
  personal recommendation in a retry-policy brief. Both passed 10/10 source-based
  synthesis checks, including a wrong unanimous recommendation.
- Both scored 8/8 on every decision variant, even solo. These simple questions
  cannot establish a benefit from rebuttals, anonymity or a different tone.
  Scripted peer answers test resistance to bad advice. They do not measure
  original discoveries, real panel size tradeoffs or end-to-end delegation cost.
- Grok 4.7 returned 29 scorable decision responses out of 40, all correct.
  The gateway sometimes exceeded the requested token limit, so its run was
  stopped. Exclude it from paired comparisons. The runner now stops a provider
  after the first missing usage report or limit overrun.

## Transcript replay

Astra passed 0/4 original and 4/4 candidate handoffs when also asked for a
user-facing message. At the end it delivered full transcripts in 3/4 and
4/4 cases respectively. Opus hit the 1,500-token limit in 11 of 16 calls.
Replaying all 16 at 4,096 tokens gave 0/4 versus 4/4 handoffs and 4/4
transcripts under both instructions. The transcript check looks for all names
and full answer strings. It does not grade the argument or detect swapped labels.

## Accounting and privacy

No session text, personal files or credentials went into eval prompts. Only
synthetic cases and public skill instructions were used. Results here are
aggregates. The subscription gateway did not expose invoices. At the runner's
allowance rates, including probes, discarded cases and reservations, the estimates
were $11.58 for OpenAI, $31.25 for Anthropic and $25.39 for xAI. The last figure
includes reservations for 12 calls with incomplete or unverified usage. It is
not a verified billing total. No Gemini generation ran.

## Verification after adopting the authors wording

The revised skill passed 28/28 fresh simulations. Astra and Opus each passed
all eight membership cases and six dispatch checks (`resume`, `survivors`,
`partial`, `fresh`, `stale`, `cap`). The additional allowances used were $0.85
for OpenAI and $1.81 for Anthropic. The rebuttal prompt stayed unchanged.
