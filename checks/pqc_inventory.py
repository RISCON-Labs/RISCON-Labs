"""Run pqc-inventory on its published test set and score it again. Run inside the pqc-inventory repository."""
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from release import fetch

URL = "https://github.com/RISCON-Labs/pqc-inventory/releases/download/v0.6.0/pqc-inventory-v0.6.0-holdout-a3.tar.gz"
SHA = "80b39e19127be0aad312db9e66dd866a6fddffcb4507f717b58a2e567477eafb"

with tempfile.TemporaryDirectory() as d:
    fetch(URL, SHA, d)
    root = Path(d).resolve() / "pqc-inventory-v0.6.0-holdout-a3"
    sys.path.insert(0, str(root))
    import pqc_eval_common as ev
    catalog = json.loads((root / "holdout_a3_catalog.json").read_text(encoding="utf-8"))
    found, _ = ev.run_pqc_inventory(root / "holdout_a3", Path.cwd())
    score = ev.score_predictions(catalog, found)["detection"]
print(score)
if (score["f1"], score["tp"], score["fp"], score["fn"]) != (0.9319, 472, 6, 63):
    raise SystemExit("the score differs from the published one")
