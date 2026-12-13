"""Summarize checks without displaying prompts or model prose."""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from run import jobs


def summary(folder):
    counts = defaultdict(Counter)
    spend = Counter()
    valid = {j[:3] for j in jobs()}
    for path in folder.glob("*.json"):
        row = json.loads(path.read_text())
        model, name, variant = row["model"], row["case"], row["variant"]
        spend[model] += row["cost"]
        if (name, variant, model) not in valid:
            continue
        if name.startswith(("begin-", "end-", "implicit-")):
            variant = name.split("-")[0] + "/" + variant
        if row["status"] != "ok":
            outcome = "unscored"
        else:
            outcome = "pass" if all(row["checks"].values()) else "fail"
        counts[model, variant][outcome] += 1
    return counts, spend


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    counts, spend = summary(args.folder)
    for model in sorted(spend):
        print(f"{model} allowance used including reservations: ${spend[model]:.2f}")
        print(f"{'suite':22}  pass  fail  unscored")
        for (m, suite), c in sorted(counts.items()):
            if m == model:
                print(f"{suite:22}  {c['pass']:4}  {c['fail']:4}  {c['unscored']:8}")
