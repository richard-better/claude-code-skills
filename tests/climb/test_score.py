import json
import runpy
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "skills/hill-climb/scripts/score.py"
score = runpy.run_path(str(SCRIPT))
replay = score["replay"]


def sample(name, value, guard=10):
    return {"id": name, "scores": [value] * 3, "guards": {"size": [guard] * 3}}


@pytest.fixture
def record():
    return {
        "metric": "ms",
        "direction": "lower",
        "minimum": 0.2,
        "guards": {"size": ["<=", 10]},
        "baseline": {
            "id": "base",
            "scores": [4, 4.1, 4],
            "guards": {"size": [9, 10, 9]},
        },
        "rounds": [
            {
                "control": sample("base", 3),
                "candidates": [
                    sample("slow", 3.2),
                    sample("tiny", 2.85),
                    sample("noise", 2.9),
                    sample("large", 1, 12),
                    sample("second", 2.8),
                    sample("first", 2, 11),
                ],
                "confirmation": {
                    "control": sample("base", 2.5),
                    "candidate": sample("first", 2.3),
                },
                "decision": {
                    "keep": "first",
                    "reason": "verified",
                    "holdout": "r1/check.txt",
                },
            }
        ],
    }


def test_replay(record, tmp_path):
    source, output = tmp_path / "data.json", tmp_path / "ledger.md"
    source.write_text(json.dumps(record))
    command = [sys.executable, str(SCRIPT), str(source)]
    ledger = subprocess.check_output(command, text=True)
    for result in (
        "worse",
        "below minimum",
        "no effect",
        "guard broken: size",
        "runner-up",
        "confirmed",
        "decision: verified",
    ):
        assert result in ledger
    output.write_text(ledger)
    subprocess.run(command + ["--check", str(output)], check=True)
    record["rounds"][0]["decision"]["keep"] = None
    source.write_text(json.dumps(record))
    assert (
        subprocess.run(command + ["--check", str(output)], check=False).returncode == 2
    )


def test_fresh_comparison_and_rung(record):
    r = record["rounds"][0]
    r["confirmation"]["control"] = sample("base", 2.4)
    with pytest.raises(ValueError, match="confirmed"):
        replay(record)
    r["decision"] = {"keep": None, "reason": "failed confirmation"}
    assert "not confirmed" in replay(record)
    record["rounds"].append({"control": sample("first", 2), "candidates": []})
    with pytest.raises(ValueError, match="needs control"):
        replay(record)


def test_repair(record):
    decision = record["rounds"][0]["decision"]
    decision.update(keep="noise", repair=True)
    assert "repair: verified" in replay(record)
    decision["keep"] = "large"
    with pytest.raises(ValueError, match="repair"):
        replay(record)


def test_paired_cases():
    base = {
        "id": "base",
        "cases": {"a": [1, 0, 1], "b": [0, 1, 0], "c": [0] * 3, "d": [0] * 3},
    }
    trial = {
        "id": "candidate",
        "cases": {"b": [1, 0, 0], "a": [0, 1, 1], "c": [1] * 3, "d": [1] * 3},
    }
    record = {
        "direction": "higher",
        "metric": "pass %",
        "baseline": base,
        "rounds": [{"control": base, "candidates": [trial]}],
    }
    ledger = replay(record)
    assert "Noise 50" in ledger and "no effect" in ledger and "a +1/-1" in ledger
    trial["cases"]["e"] = trial["cases"].pop("d")
    with pytest.raises(ValueError, match="case set"):
        replay(record)


def test_import():
    convert = score["from_eval"]
    data = {
        "summary": {"cases": 1, "replicate_scores": [100, 0, 100]},
        "results": [
            {"case": "a", "finished": True, "passed": i != 1, "replicate": i}
            for i in [2, 0, 1]
        ],
    }
    assert convert(data) == {"cases": {"a": [1, 0, 1]}}
    data["results"][0]["finished"] = False
    with pytest.raises(ValueError, match="unfinished"):
        convert(data)
    data["results"].pop(0)
    with pytest.raises(ValueError, match="incomplete"):
        convert(data)


@pytest.mark.parametrize(
    "change",
    [
        {"scores": [1, 2]},
        {"guards": {}},
        {"scores": [1, 2, 3, 4]},
        {"scores": [1, 2, float("nan")]},
    ],
)
def test_invalid_samples(record, change):
    record["rounds"][0]["candidates"][0].update(change)
    with pytest.raises(ValueError):
        replay(record)


def test_documented_example():
    guide = SCRIPT.parents[1] / "references/climb-files.md"
    example = guide.read_text().split("```json")[1].split("```")[0]
    assert "confirmed" in replay(json.loads(example))


def test_archived_eval():
    example = SCRIPT.parents[3] / "evals/outer-loop-t3/replay.json"
    ledger = replay(json.loads(example.read_text()))
    assert "| 50 |" in ledger and "confirm leader" in ledger
    assert "case-6 +1/-0" in ledger
    assert "train-subset" in ledger.splitlines()[-1]
