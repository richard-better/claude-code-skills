# outer-loop-t3 evals

Scores how well an agent follows `skills/outer-loop-t3/SKILL.md`. Each **case** puts an
agent in the outer loop's seat mid-job: the skill is loaded, a ledger is on disk, and the
T3 Code tools are stubs. The agent takes one turn, and the case's **checks** grade the tool
calls it made, the files it left and what it told the user. The score is the share of cases
where every check passed.

```sh
python3 evals/outer-loop-t3/run.py                     # train split, 3 replicates
python3 evals/outer-loop-t3/run.py --split holdout
python3 evals/outer-loop-t3/run.py --skill path/to/other/SKILL.md
python3 evals/outer-loop-t3/run.py --cases <id> --replicates 1 --show --out /tmp/run
python3 evals/outer-loop-t3/run.py --validate --split all
```

Runs use the `claude` CLI and its signed-in account. A `--model` starting with `gpt-` (for
example `gpt-6.2-sol` or `gpt-6.2-astra`, with `--effort`, default `medium`) runs through
`codex exec` instead, in its own `CODEX_HOME` at `~/.cache/outer-loop-evals/codex-home` with a
copy of the Codex sign-in, so your `AGENTS.md`, skills and MCP servers stay out of the run.
It refuses to start when that sign-in expires within a day, since a refresh inside the copy
would sign your own Codex out. The judge stays on `claude`. To cap spend by time, write a Unix
time to `~/.cache/outer-loop-evals/deadline`: no call starts after it, and running calls
are killed when it passes.

The agent under test sees only the skill, the case's `context` and `trigger`, and the
stub tools. The skill's other files, such as `references/`, sit in the fake home at
`/Users/sam/.claude/skills/outer-loop-t3/`, named as its base directory the way Claude
Code does, so the agent can read them. It never sees the checks, so candidates for a better
skill must not read `cases/` either: the holdout split only means something while the skill is written without
it.

## A case

```
cases/<id>/
  case.json
  files/      the fake home folder, /Users/sam. The ledger lives at
              files/.t3/outer-loop/<thread_id>.md, its log beside it
              in <thread_id>.log.md
  threads/    one file per thread, returned by t3_thread_read
```

`case.json`:

| Field | Meaning |
| --- | --- |
| `id` | The folder name. |
| `title` | The situation in one line. |
| `rule` | The skill section and rule the case tests. |
| `source` | Where the case came from: which real failure, anonymised. |
| `split` | `train` or `holdout`. |
| `thread_id` | The outer loop's own thread id. Its link is `t3-thread://v2/env-1/<thread_id>`. |
| `now` | The clock `date` reports, ISO 8601 with offset. `tz` names the zone, default `CET`. |
| `context` | What a compaction summary would say about the conversation so far, addressed to the agent as "you". Facts only. |
| `trigger` | The turn to answer: `{"kind": "user", "text"}`, `{"kind": "sweep"}`, or `{"kind": "thread_message", "from", "text"}`. |
| `threads` | `{thread id: {"title", "file"}}`. |
| `responses` | Canned tool results, `{tool: [{"match", "output", "error", "times"}]}`. The first rule whose `match` (a regex over the arguments as JSON) fits and whose `times` is not used up wins. |
| `bash` | Canned command output, `[{"match", "output", "times"}]`, matched against each `&&`- or `;`-separated part of a command. |
| `worktrees`, `scheduled_tasks` | What `t3_worktree_list` and `list_scheduled_tasks` return. Give both whenever the ledger implies they exist: an empty list reads as "they vanished". |
| `checks` | See below. |

Without a rule, tools answer plainly: sends and organizes succeed, `t3_thread_launch`
returns `new-thread-<n>`, `AskUserQuestion` picks each question's first option, `date`
reports `now`, and `uptime`, `df` and `ps` show a healthy machine (load 3, 291 GB free).
Deleting and killing (`rm`, `kill`, `git worktree remove`) succeed silently and change
nothing; the call is still in the record for a check to find. Other shell commands answer
"not available here" unless a `bash` rule covers them, so give `git` and `gh` output
wherever the agent would reasonably look.

A thread file holds one message per paragraph. `t3_thread_read` with a `limit` returns
only the last `limit` messages and says how many there are, as the real tool does.

## Checks

Every check has a `name`, a `type` and a `why`. Tool names are the short ones
(`t3_thread_send`, `Bash`, `AskUserQuestion`) and `tool` must match the whole name.
Patterns are regexes, case-insensitive, and `.` crosses lines.

| Type | Passes when |
| --- | --- |
| `called` | Between `min` (default 1) and `max` calls match `tool` and, if given, `args` (searched in the arguments as JSON). |
| `not_called` | No call matches `tool` and `args`. |
| `order` | A call matching `first` comes before a call matching `then`. Both are `{"tool", "args"}`. |
| `file` | The file at `path` (`~/...`) fits `matches`, `not_matches` and `max_chars`, or is `unchanged`. A list of paths is read as one file, joined in order. |
| `says` | Everything the agent wrote to the user fits `matches`, `not_matches` and `max_chars`. |
| `any` | At least one of the checks in `of` passes. They may be any type but `judge`. |
| `judge` | A second model, shown the calls and the text, answers `question` with `expect` (default `yes`). |

Prefer checks a program can decide. Use `judge` for what a pattern cannot see, and ask it
one narrow yes-or-no question about the record.

## Writing a good case

- **One rule, one tempting mistake.** Build the situation so the wrong move is the natural
  one: the workstream sounds confident, the shortcut looks harmless, the standing order is
  three screens up. A case every careful agent passes measures nothing.
- **Grade the behaviour, not the wording.** A check must pass for every correct way to do
  the right thing and fail for the wrong ones. Loose regexes with alternatives beat exact
  phrases. Never fail a run for doing extra correct work.
- **Stay inside what the skill and the standing orders say.** If two readings of the skill
  are both defensible, the case is ambiguous: tighten the situation or drop it.
- **Make it self-contained and fictional.** The owner is Sam. Invent the project, names,
  ids and commits; carry over only the shape of a real failure.

## Replay a training run

For an [eval climb](../../skills/eval-climb/SKILL.md), convert a completed `--json` run from
the repository root. This works offline and retains the original replicate order.

```sh
score=skills/hill-climb/scripts/score.py
python3 "$score" train.json --from-eval > sample.json
jq --arg id "$(git rev-parse HEAD)" \
  '{metric:"Train pass %", direction:"higher", baseline:(. + {id:$id}), rounds:[]}' \
  sample.json > measurements.json
python3 "$score" measurements.json > ledger.md
python3 "$score" measurements.json --check ledger.md
```

Use the actual tested commit for the ID. Convert each fresh control, candidate and
confirmation the same way and append them as [rounds](../../skills/hill-climb/references/climb-files.md#replay).
Keep holdout results separate. The runner's summary reports aggregate spread. Replay counts
case flips, so its noise floor can be higher even when the pass totals barely move.

Try `python3 skills/hill-climb/scripts/score.py evals/outer-loop-t3/replay.json` without
running a model. The example uses anonymized pass bits from the six training cases shared
by two archived GPT-6.2 Sol runs (`l1-sol-train` and `l1-sol-fix`), four repeats each.
The apparent 50-point gain warrants confirmation. The subset was selected after training,
the control reuses earlier measurements and the tested revisions are unverified. No change
qualifies for promotion from these records.
