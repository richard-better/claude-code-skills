#!/usr/bin/env python3
"""Replay a climb from measurements, or convert an eval runner's JSON to case scores."""

import argparse
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from statistics import median


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(items):
    result = dict(items)
    require(len(items) == len(result), "duplicate JSON key")
    return result


def number(value):
    require(type(value) in (int, float), f"expected a number, got {value!r}")
    return Fraction(str(value))


def fmt(value):
    return f"{float(value):.8g}"


def spread(values):
    return max(values) - min(values)


def from_eval(data):
    cases = {}
    for row in data["results"]:
        name, index = row["case"], row["replicate"]
        require(row["finished"] is True, f"unfinished run for {name}")
        require(type(row["passed"]) is bool, f"invalid result for {name}")
        runs = cases.setdefault(name, {})
        require(index not in runs, f"duplicate run for {name}")
        runs[index] = int(row["passed"])
    summary = data["summary"]
    require(len(cases) == summary["cases"] and cases, "missing cases")
    indices = range(len(summary["replicate_scores"]))
    for name, runs in cases.items():
        require(set(runs) == set(indices), f"incomplete replicates for {name}")
    return {
        "cases": {
            name: [runs[i] for i in indices] for name, runs in sorted(cases.items())
        }
    }


class Sample:
    def __init__(self, data, guards, baseline=None):
        require(
            ("cases" in data) != ("scores" in data), "supply either cases or scores"
        )
        self.cases = data.get("cases", {})
        if "cases" in data:
            require(isinstance(self.cases, dict) and self.cases, "empty case set")
            for name, runs in self.cases.items():
                require(
                    isinstance(runs, list)
                    and all(type(x) is int and x in (0, 1) for x in runs),
                    f"expected binary results for {name}",
                )
            self.scores = [
                Fraction(100 * sum(run), len(run))
                for run in zip(*self.cases.values(), strict=True)
            ]
        else:
            require(isinstance(data["scores"], list), "expected a score array")
            self.scores = list(map(number, data["scores"]))
        self.n = len(self.scores)
        require(self.n >= 3, "need at least three replicates")
        if baseline:
            require(
                self.n == baseline.n and self.cases.keys() == baseline.cases.keys(),
                "case set or replicate count changed",
            )
        self.center = median(self.scores)
        self.guards = {}
        require(data.get("guards", {}).keys() == guards.keys(), "guard set changed")
        for key, runs in data.get("guards", {}).items():
            require(
                isinstance(runs, list) and len(runs) == self.n,
                f"incomplete guard {key}",
            )
            self.guards[key] = list(map(number, runs))

    def noise(self):
        if not self.cases:
            return spread(self.scores)
        # Worst pairwise disagreement bounds the aggregate spread even when flips cancel.
        return max(
            Fraction(
                100 * sum(r[i] != r[j] for r in self.cases.values()), len(self.cases)
            )
            for i, j in combinations(range(self.n), 2)
        )

    def compare(self, control, direction):
        if not self.cases:
            return direction * (self.center - control.center), ""
        changes = []
        for key, runs in sorted(self.cases.items()):
            pairs = list(zip(runs, control.cases[key]))
            wins, losses = pairs.count((1, 0)), pairs.count((0, 1))
            if wins or losses:
                changes.append(f"{key} +{wins}/-{losses}")
        net = [a - b for a, b in zip(self.scores, control.scores)]
        return median(net), ", ".join(changes) or "unchanged"


def replay(record):
    direction = {"higher": 1, "lower": -1}[record["direction"]]
    minimum = number(record.get("minimum", 0))
    require(minimum >= 0, "negative minimum")
    guards = record.get("guards", {})
    base = Sample(record["baseline"], guards)
    require(not base.cases or direction == 1, "pass rate must be higher-is-better")
    noise = base.noise()
    limits = {}
    for name, (op, limit) in guards.items():
        sign = {"<=": 1, ">=": -1}[op]
        limits[name] = sign, sign * number(limit) + spread(base.guards[name])

    lines = [
        f"# {record['metric']} ({record['direction']} is better)",
        "",
        f"Noise {fmt(noise)}, minimum gain {fmt(minimum)}",
        "",
        "| Round | Candidate | Replicates | Median | Gain | Guard medians | Verdict | Case changes | Hypothesis | Cost |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]

    def row(label, data, sample, verdict, gain=None, changes=""):
        values = [
            label,
            data["id"],
            ", ".join(map(fmt, sample.scores)),
            fmt(sample.center),
            fmt(gain) if gain is not None else "",
            ", ".join(f"{k} {fmt(median(v))}" for k, v in sample.guards.items()),
            verdict,
            changes,
            data.get("hypothesis", ""),
            data.get("cost", ""),
        ]
        lines.append(
            "| "
            + " | ".join(str(x).replace("|", r"\|").replace("\n", " ") for x in values)
            + " |"
        )

    def assess(sample, control):
        gain, changes = sample.compare(control, direction)
        broken = [
            k
            for k, (sign, limit) in limits.items()
            if sign * median(sample.guards[k]) > limit
        ]
        if broken:
            verdict = "guard broken: " + ", ".join(broken)
        elif gain <= noise:
            verdict = "worse" if gain < -noise else "no effect"
        elif gain < minimum:
            verdict = "below minimum"
        else:
            verdict = "eligible"
        return verdict, gain, changes

    unstable = sorted(k for k, runs in base.cases.items() if spread(runs))
    row(0, record["baseline"], base, "baseline", changes=", ".join(unstable))
    best = record["baseline"]["id"]
    for index, trial in enumerate(record.get("rounds", []), 1):
        require(trial["control"]["id"] == best, f"round {index} needs control {best}")
        control = Sample(trial["control"], guards, base)
        row(index, trial["control"], control, "control")
        candidates = {}
        for data in trial["candidates"]:
            key = data["id"]
            require(key != best and key not in candidates, f"duplicate candidate {key}")
            sample = Sample(data, guards, base)
            candidates[key] = (data, sample, *assess(sample, control))
        eligible = [k for k, v in candidates.items() if v[2] == "eligible"]
        leader = max(eligible, key=lambda k: candidates[k][3], default=None)
        confirmation = trial.get("confirmation")
        confirmed = False
        if confirmation is not None:
            current, challenger = confirmation["control"], confirmation["candidate"]
            require(
                leader is not None
                and current["id"] == best
                and challenger["id"] == leader,
                f"round {index} must confirm the leader against the incumbent",
            )
            repeat = Sample(current, guards, base)
            fresh = Sample(challenger, guards, base)
            result, delta, detail = assess(fresh, repeat)
            confirmed = result == "eligible"
        for key, (data, sample, verdict, gain, changes) in candidates.items():
            if key == leader:
                verdict = (
                    "confirm leader"
                    if confirmation is None
                    else ("confirmed" if confirmed else "not confirmed")
                )
            elif verdict == "eligible":
                verdict = "runner-up"
            row(index, data, sample, verdict, gain, changes)
        if confirmation is not None:
            row(f"{index} repeat", current, repeat, "control")
            row(f"{index} repeat", challenger, fresh, result, delta, detail)
        decision = trial.get("decision")
        if decision is None:
            require(
                index == len(record["rounds"]), "record the previous decision first"
            )
            continue
        chosen = decision["keep"]
        require(decision["reason"].strip(), "missing decision reason")
        require(not decision.get("repair") or chosen is not None, "missing repair")
        if chosen is not None:
            require(
                decision["holdout"].strip(),
                "cite holdout evidence or explain its absence",
            )
            if decision.get("repair") is True:
                require(
                    candidates[chosen][2] == "no effect",
                    "repair must be within noise and safe",
                )
            else:
                require(
                    confirmed and chosen == leader,
                    "only a confirmed leader can advance",
                )
            best = chosen
        row(
            index,
            {"id": best},
            control if chosen is None else candidates[best][1],
            ("repair" if decision.get("repair") else "decision")
            + ": "
            + decision["reason"]
            + (" (" + decision["holdout"] + ")" if chosen is not None else ""),
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", type=Path, help="verify a saved ledger")
    mode.add_argument(
        "--from-eval", action="store_true", help="convert outer-loop-t3 --json output"
    )
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(), object_pairs_hook=unique_keys)
        if args.from_eval:
            print(json.dumps(from_eval(data), indent=2))
            return
        ledger = replay(data)
        if args.check:
            require(args.check.read_text() == ledger, "ledger differs from replay")
        else:
            print(ledger, end="")
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as error:
        parser.error(f"invalid climb input: {error}")


if __name__ == "__main__":
    main()
