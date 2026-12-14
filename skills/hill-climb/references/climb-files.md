# Climb files

Commit the frame in `climb.md`, raw evidence under `rounds/<n>/`, owner decisions in
`decisions.md` and claims with ledger row citations in `learnings.md`. Only the parent writes
the ledger. For numeric climbs save `measurements.json` and generate `ledger.md` from it.
A light climb can keep the frame in the JSON and skip the other notes. UI panels use
`ui-judge`'s own scores and a hand-written ledger with the same verdicts.

## Replay

From the climb folder, with Python 3.10+ and SKILL pointing to hill-climb:

```sh
python3 "$SKILL/scripts/score.py" measurements.json > ledger.md
python3 "$SKILL/scripts/score.py" measurements.json --check ledger.md
```

```json
{
  "metric": "CPU ms", "direction": "lower", "minimum": 1,
  "guards": {"CI seconds": ["<=", 60]},
  "baseline": {"id":"abc", "scores":[22,22.5,22], "guards":{"CI seconds":[59,60,59]}},
  "rounds": [{
    "control": {"id":"abc", "scores":[21,22,22], "guards":{"CI seconds":[60,59,59]}},
    "candidates": [
      {"id":"def", "hypothesis":"Cache removes render work", "cost":"$0.35",
       "scores":[10,11,10], "guards":{"CI seconds":[59,60,60]}}
    ],
    "confirmation": {
      "control": {"id":"abc", "scores":[22,21,22], "guards":{"CI seconds":[59,60,60]}},
      "candidate": {"id":"def", "scores":[11,10,10], "guards":{"CI seconds":[60,59,60]}}
    },
    "decision": {"keep":"def", "reason":"Tests passed", "holdout":"rounds/1/unseen.txt"}
  }]
}
```

Use commit IDs. Start with empty rounds. Set direction to `higher` or `lower`, guards to
`<=` or `>=`. Omit unused guards and minimum (default zero). For pass rates replace every
`scores` with `"cases":{"a":[1,0,1],"b":[0,0,1]}` using matched repeat order. Gain is the
median paired difference in percentage points. The baseline lists unstable cases and later
rows count flips to pass (+) and fail (-).

Replay after adding candidates, then again with fresh confirmation for the leader (first on
ties). Record the owner's decision separately from the computed verdict. Use `"keep":null`
for no promotion, `"repair":true` for an explicit within-noise repair. Cite the holdout or
explain why none exists. Replay checks the arithmetic and decision history. Verify the cited
evidence yourself.
