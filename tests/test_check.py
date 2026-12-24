"""The checker must be able to fail. Run: python3 -m unittest discover -s tests"""
import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("check", os.path.join(ROOT, "check.py"))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def local_repo(work, name):
    path = os.path.join(work, name)
    subprocess.run(["git", "init", "-q", path], check=True)
    return path


class CheckTest(unittest.TestCase):
    def test_record_without_the_expected_text_fails(self):
        item = {"id": "x", "kind": "accepted", "record": "https://example.invalid", "expect_text": ["\"merged\":true"]}
        with mock.patch.object(check, "read_record", return_value={"merged": False}):
            self.assertEqual(check.check(item, "", 5)[0], "fail")
        with mock.patch.object(check, "read_record", return_value={"merged": True}):
            self.assertEqual(check.check(item, "", 5)[0], "pass")

    def test_unreadable_record_fails(self):
        item = {"id": "x", "kind": "accepted", "record": "https://example.invalid", "expect_text": ["a"]}
        with mock.patch.object(check, "read_record", side_effect=OSError("down")):
            self.assertEqual(check.check(item, "", 5)[0], "fail")

    def test_failing_command_and_timeout_fail(self):
        with tempfile.TemporaryDirectory() as work:
            local_repo(work, "r")
            base = {"id": "x", "kind": "rerun", "repo": "r", "needs": []}
            self.assertEqual(check.check(dict(base, run=[["python3", "-c", "raise SystemExit(3)"]]), work, 30)[0], "fail")
            self.assertEqual(check.check(dict(base, run=[["python3", "-c", "import time; time.sleep(9)"]]), work, 1)[0], "fail")
            self.assertEqual(check.check(dict(base, run=[["python3", "-c", "pass"]]), work, 30)[0], "pass")

    def test_missing_tool_is_reported_not_passed(self):
        item = {"id": "x", "kind": "rerun", "repo": "r", "needs": ["no-such-tool-here"], "run": []}
        self.assertEqual(check.check(item, "", 5)[0], "skip")

    def test_every_result_is_complete(self):
        with open(os.path.join(ROOT, "results.json"), encoding="utf-8") as f:
            data = json.load(f)
        ids = [r["id"] for r in data["results"]]
        self.assertEqual(len(ids), len(set(ids)))
        for r in data["results"]:
            self.assertIn(r["kind"], data["kinds"])
            self.assertTrue(r["claim"] and r["pass_means"] and r["track"])
            self.assertTrue(r.get("record") if r["kind"] == "accepted" else r.get("run") and r.get("repo"))

    def test_weekly_run_and_readme_cover_every_result(self):
        with open(os.path.join(ROOT, "results.json"), encoding="utf-8") as f:
            results = json.load(f)["results"]
        with open(os.path.join(ROOT, ".github/workflows/recheck.yml"), encoding="utf-8") as f:
            workflow = f.read()
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            readme = f.read()
        for r in results:
            self.assertRegex(workflow, r"\{id: %s[,}]" % r["id"])
            self.assertIn("| %s | `%s` | **%s.** %s |" % (r["claim"], r["id"], r["kind"], r["pass_means"]), readme)


if __name__ == "__main__":
    unittest.main()
