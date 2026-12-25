"""Run pqc-inventory on the groundtruth-pqc benchmark and score it with the benchmark's own code.

groundtruth-pqc is written and labeled by someone outside RISCON Labs. Run inside the pqc-inventory repository.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from release import checkout

URL = "https://github.com/staraysiv/groundtruth-pqc.git"
COMMIT = "ad9c7564673276945a72ecea478c7badec0b659a"
PUBLISHED = {"python": (52, 0, 16), "java": (50, 4, 29), "go": (49, 2, 21), "c": (68, 2, 41)}


def for_scorer(raw):
    """Move two values the scanner already reports into the standard fields that the scorer reads.

    The scanner writes "file:line" as one location, and the algorithm family as a property of its own.
    """
    bom = json.loads(raw)
    for c in bom["components"]:
        family = {p["name"]: p["value"] for p in c.get("properties", [])}.get("riscon:pqc:algorithm_family")
        if family:
            c["cryptoProperties"].setdefault("algorithmProperties", {})["algorithmFamily"] = family
        for o in c.get("evidence", {}).get("occurrences", []):
            path, _, line = o["location"].rpartition(":")
            o["location"], o["line"] = path, int(line)
    return json.dumps(bom).encode()


def main():
    wrong = []
    with tempfile.TemporaryDirectory() as d:
        bench = Path(d).resolve() / "groundtruth"
        checkout(URL, COMMIT, bench)
        sys.path.insert(0, str(bench))
        from scoring import ingest
        from scoring.score import load_cases, score
        cases = {lang: load_cases(lang) for lang in PUBLISHED}

        def grade(raw, lang):
            placed, _ = ingest.place(ingest.read(raw)[2], lang, cases)
            return score(placed.get(lang, []), cases[lang])["overall"]

        for lang, published in PUBLISHED.items():
            out = Path(d) / (lang + ".json")
            subprocess.run([sys.executable, "-B", "pqc-inventory.py", "scan", "--repo", str(bench / "corpus" / lang),
                            "--out", str(out)], check=True, stdout=subprocess.DEVNULL)
            ours = grade(for_scorer(out.read_bytes()), lang)
            others = {}
            for f in sorted((bench / "results" / lang).glob("*.json")):
                if f.name != "manifest.json":
                    others[f.stem] = grade(f.read_bytes(), lang)["f1"]
            best = max(others, key=others.get)
            got = (ours["tp"], ours["fp"], ours["fn"])
            print("%-7s right %d  wrong %d  missed %d  F1 %.4f  next best of %d: %s %.4f"
                  % ((lang,) + got + (ours["f1"], len(others), best, others[best])))
            if got != published or ours["f1"] <= others[best]:
                wrong.append(lang)
    if wrong:
        raise SystemExit("differs from the published scores: " + ", ".join(wrong))


if __name__ == "__main__":
    main()
