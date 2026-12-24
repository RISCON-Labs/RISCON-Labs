"""Grade Core 24 again from the published solver logs, with both graders. Run inside the kernels repository."""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from release import fetch

URL = ("https://github.com/RISCON-Labs/wstiger-cpp-kernels-public/releases/download/"
       "core24-v612-audit-v1/core24-v612-raw-logs-18.tar.gz")
SHA = "56d6040c13f1f7229a84a5e032d9113d972986bdc5ab998f6efaa4a1f56d9e99"
GRADE = "docs/core24_v612_sota/grade/"

with tempfile.TemporaryDirectory() as d:
    fetch(URL, SHA, d)
    outs = []
    for script in ("judge_codex.py", "judge_crosscheck.py"):
        out = os.path.join(d, script + ".json")
        subprocess.run([sys.executable, GRADE + script, "--raw-dir", d + "/raw", "--problems-json", d + "/problems_set1.json",
                        "--seed-json", d + "/SEED-v612.json", "--out", out], check=True, stdout=subprocess.DEVNULL)
        with open(out, encoding="utf-8") as f:
            score = json.load(f)
        got = (score["cells_passed"], score["cells_graded"], score["core24_total_solves"], score["core24_false_solved"])
        if got != (30, 30, 5670, 0):
            raise SystemExit("%s: passed, graded, solves, false = %s" % (script, got))
        outs.append(out)
    subprocess.run([sys.executable, GRADE + "verify_dual_agreement.py", *outs, "--require-complete"], check=True)
