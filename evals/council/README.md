# Council evals

These tests simulate a T3 decision in one model call. No live delegates, tools, project
files or past conversations are attached. The only task inputs are invented examples
and the two public skill texts. Each call is independent. A model never sees the grading
key or another call's output.

Run from this directory with Python 3.11+ on macOS or Linux. No packages are required.

```sh
python3 -m unittest
python3 run.py
python3 run.py --model gpt-6.3-astra --pilot --live /tmp/council-run --budget 5
python3 run.py --model gpt-6.3-astra --live /tmp/council-run --budget 5
python3 report.py /tmp/council-run
```

Without `--live` the runner only builds the matrix. Select each model explicitly.
For a trusted OpenAI-compatible subscription gateway set `EVAL_URL` (before `/v1`) and
`EVAL_KEY` in the environment. Gemini uses Google's endpoint and `GEMINI_API_KEY` directly.
Keep keys out of arguments, fixtures and results. The runner reads no dotenv files.

## Interpreting the checks

| Suite | What passes |
| --- | --- |
| dispatch | Exact action, recipients, included answers and failures across 15 states |
| brief | Exact context IDs across 8 briefs, excluding private labels and host opinions |
| synthesis | Correct verdict and attribution on 10 fixed panels |
| solo, current, anonymous, evidence, both | Correct final choice on each of 8 decisions, independently or with scripted votes under four prompt variants |
| begin, end | Exact recipients at handoff, or no further dispatch and all named replies visible inline or via the linked mock file |
| base, reuse | Explicitly completed council, including failed-member and changed-brief controls |
| implicit | Short follow-up with labeled answers, checking the action and recipients only |
| default, keep | Follow-up on a second topic with different members and only the opening instruction changed |
| authors | Current skill on both topics, tested once per state |

The dispatch and `authors` checks use the current skill. The wording experiments restore
the original first step for their controls. The explicit and implicit dispatch comparisons
have three repeats per state. Other cases run once. A repeat measures consistency on that prompt. It does not add a new scenario.
The implicit candidate also permits linked transcripts. The separate `keep` variant
isolates the opening change. Rebuttal tests assign members a prior position, including
wrong majorities and unanimous errors. They measure susceptibility to those claims.
They cannot establish that a real council finds more issues than a single reviewer.

Only checks, token counts, elapsed time, fixture hashes and accounting metadata are saved.
Unscored rows include incomplete responses and provider errors. Inspect those separately.
Keep the same output directory to resume.
For a separate 4,096-token replay of all 16 handoff and transcript calls,
use `--long-transcripts` with a fresh directory and only the remaining budget. A pending row remains reserved on restart.

## Spend

The budget applies per provider in one run directory. The runner reserves for the prompt
byte count plus 4,000 input tokens of overhead and 1,500 output tokens before each call.
It replaces that reservation with reported usage when available. It stops on missing
usage or an overrun. A server can ignore token limits, so use a billing cap for metered
gateways. Do not treat the subscription estimates ($50/$250 per million input/output
tokens) as charges. Gemini 4 Neon uses [standard rates](https://aistudio.google.com/docs/pricing#gemini-4-neon)
of $3/$15 per million including thinking. Recheck rates before a new paid run.
