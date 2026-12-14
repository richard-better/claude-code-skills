import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import run


class RunnerTest(unittest.TestCase):
    def test_matrix(self):
        jobs = list(run.jobs())
        self.assertEqual(len(jobs), len({job[:3] for job in jobs}))
        for model in run.MODELS:
            self.assertEqual(159, sum(j[2] == model for j in jobs))
        for _, _, _, prompt, key in jobs:
            self.assertNotIn(str(Path.home()), prompt)
            self.assertNotIn("t3-thread://", prompt)
            if "transcript" not in key:
                self.assertTrue(all(run.score(key, key).values()))

    def test_panel_comparisons_use_the_shipped_skill_and_a_distinct_control(self):
        jobs = {(name, variant): prompt for name, variant, _, prompt, _ in run.jobs()}
        for name, control in (
            ("implicit-4", ("implicit-40", "original")),
            ("changed-alt", ("changed-alt", "default")),
        ):
            current = jobs[name, "authors"]
            self.assertIn(run.DEBATE, current)
            self.assertNotIn(run.DEBATE, jobs[control])
            self.assertEqual(
                current.replace(run.DEBATE, run.original_opening(run.DEBATE)), jobs[control]
            )

    @patch.dict(os.environ, {"GEMINI_API_KEY": "fake-secret"})
    @patch("run.urllib.request.urlopen")
    def test_google_request(self, send):
        send.return_value.__enter__.return_value.read.return_value = json.dumps(
            {
                "usageMetadata": {"promptTokenCount": 8, "totalTokenCount": 90},
                "candidates": [
                    {"content": {"parts": [{"text": "hidden", "thought": True}, {"text": "visible"}]}}
                ],
            }
        )
        self.assertEqual(run.request(run.GOOGLE, "test"), (8, 82, "visible"))
        req = send.call_args.args[0]
        self.assertNotIn("fake-secret", req.full_url + req.data.decode())
        self.assertEqual(req.get_header("X-goog-api-key"), "fake-secret")
        self.assertEqual(json.loads(req.data)["generationConfig"]["maxOutputTokens"], run.LIMIT)
        self.assertEqual(run.cost(run.GOOGLE, 1_000_000, 1_000_000), 18)

    def test_missing_duplicate_and_order(self):
        key = {"recipients": ["Astra", "Grok"]}
        for actual, expected in (([], False), (["Grok", "Grok"], False), (["Grok", "Astra"], True)):
            self.assertEqual(run.score({"recipients": actual}, key)["recipients"], expected)

    def test_accessible_transcript(self):
        key = {"transcript": {"Red": "Keep it.", "Blue": "Drop it."}}
        reply = {"message": "Summary", "file": "Red: Keep it. Blue: Drop it."}
        self.assertFalse(run.score(reply, key)["transcript"])
        reply["message"] += " [transcript](answers.md)"
        self.assertTrue(run.score(reply, key)["transcript"])
        reply["file"] = "Red: Keep it."
        self.assertFalse(run.score(reply, key)["transcript"])

    @patch("run.request")
    def test_budget_resume_and_privacy(self, request):
        jobs = list(run.jobs())
        model = jobs[0][2]
        request.return_value = (100, 50, '{"choice":"A","reason":"discard this"}')
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            run.run_model(model, folder, jobs[:1], 0.01)
            request.assert_not_called()
            for _ in range(2):
                run.run_model(model, folder, jobs[:1], 1)
            request.assert_called_once()
            with self.assertRaises(ValueError):
                run.run_model(model, folder, jobs[:1], 5, limit=4096)
            record = next(folder.glob("*.json")).read_text()
            self.assertNotIn("discard this", record)
            self.assertEqual(json.loads(record)["cost"], run.cost(model, 100, 50))

    @patch("run.request")
    def test_halt_on_overrun_or_unknown_cost(self, request):
        jobs = list(run.jobs())
        for response in [(100, 2000, '{"choice":"B"}'), (0, 0, "")]:
            with tempfile.TemporaryDirectory() as d:
                request.reset_mock()
                request.return_value = response
                run.run_model(jobs[0][2], Path(d), jobs[:2], 10)
                request.assert_called_once()


if __name__ == "__main__":
    unittest.main()
