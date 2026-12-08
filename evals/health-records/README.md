# health-records evals

Scores how well an agent follows `skills/health-records`. Each **case** is one synthetic PDF,
built from a failure seen in a real trial, with made-up names and values. The agent gets the
skill, real file and shell tools in a scratch folder, and adds the PDF to a new records folder.
Code, not a model, grades what it left: the score is the share of cases where every check passed.

```sh
uv run evals/health-records/run.py                                  # train split, 3 replicates
uv run evals/health-records/run.py --model gpt-6.2-sol --split all
uv run evals/health-records/run.py --skill-dir <folder> --cases <id> --replicates 1 --out /tmp/run
```

Claude models run through the signed-in `claude` CLI; a `--model` starting with `gpt-` runs
through `codex exec` with its own `CODEX_HOME` at `~/.cache/health-records-evals/codex-home`.
The agent inherits `HEALTHKB_SNAPSHOT`, so export it to grade against a local healthkb snapshot.
To compare a change, export the old skill (`git archive <rev> skills/health-records | tar -x -C
/tmp/old`) and pass it as `--skill-dir`.

## A case

`cases/<id>.json` holds `title`, `source` (the trial failure it comes from), `split` (`train` or
`holdout`), `owner` (what the owner would tell the agent), `pdf` and `pages` (the HTML of each
page), and what to check:

| Check | Passes when |
| --- | --- |
| `document` | there is one transcription, and its frontmatter has each `doc` field as given |
| `transcription` | it holds every `present` string and no `absent` string |
| `rows` | `markers.csv` holds exactly the `rows`, matched by name and value |
| `fields` | each matched row's other given fields match; `"*"` means any non-empty value |
| `check` | `records.py check` exits 0 |

Write the skill without reading `cases/`: the holdout split only means something while the
skill is not tuned to it.
