import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills/ui-judge/scripts/score.py"


def test_reviewer_swaps_scores_without_moving_headline(tmp_path):
    (tmp_path / "labels.json").write_text('{"A":"product"}')
    for index, (text, spacing) in enumerate([(6, 8), (8, 6), (7, 7)], 1):
        (tmp_path / f"review-{index}-Sol.md").write_text(
            f"```scores\nsubject: A\nText: {text}\nSpacing: {spacing}\n"
            f"case: Empty state: {spacing}\nveto: Fits: 9\n```\n"
        )
    subprocess.run([sys.executable, str(SCRIPT), str(tmp_path)], check=True)
    scores = json.loads((tmp_path / "scores.json").read_text())
    assert scores["general"]["product"]["median"] == 7
    assert scores["general"]["product"]["spread"]["Sol"] == 0
    assert scores["veto: Fits"]["product"]["median"] == 9
    rows = json.loads((tmp_path / "rows.json").read_text())
    for name in ("Text", "Spacing", "case: Empty state"):
        assert rows[name]["product"]["spread"]["Sol"] == 2


def test_changed_rubric_cannot_look_stable(tmp_path):
    (tmp_path / "labels.json").write_text('{"A":"product"}')
    for index, row in enumerate(["Text", "Spacing"], 1):
        (tmp_path / f"review-{index}-Sol.md").write_text(
            f"```scores\nsubject: A\n{row}: 7\n```\n"
        )
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path)],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0 and "rubric changed" in result.stderr
