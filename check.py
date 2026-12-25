#!/usr/bin/env python3
"""Check RISCON Labs results yourself. Standard library only.

    python3 check.py              list the results
    python3 check.py pq-verify    check one (or several)
    python3 check.py --all        check everything

Each check reads an outside body's public record, or clones the public
repository and runs the command in results.json. Nothing is sent to RISCON.
Exit status: 0 all passed, 1 a check failed, 2 a tool is missing.
"""
import argparse
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ORG = "https://github.com/RISCON-Labs/"
MODULES = {"numpy", "scipy", "qpsolvers", "cryptography", "asn1crypto"}
EIGEN = ("/usr/include/eigen3", "/usr/local/include/eigen3", "/opt/homebrew/include/eigen3")


def missing(needs):
    out = []
    for n in needs:
        if n in MODULES:
            ok = importlib.util.find_spec(n) is not None
        elif n == "eigen":
            ok = any(os.path.isdir(p) for p in EIGEN)
        else:
            ok = shutil.which(n) is not None
        if not ok:
            out.append(n)
    return out


def read_record(url):
    headers = {"User-Agent": "result-check", "Accept": "application/json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return json.load(r)


def check(item, work, timeout):
    """Return (status, detail, commit)."""
    if item["kind"] == "accepted":
        try:
            text = json.dumps(read_record(item["record"]), separators=(",", ":"), ensure_ascii=False)
        except Exception as e:
            return "fail", "could not read the record: %s" % e, None
        absent = [e for e in item["expect_text"] if e not in text]
        return ("fail", "not in the record: " + ", ".join(absent), None) if absent else ("pass", item["record"], None)
    lack = missing(["git"] + item["needs"])
    if lack:
        return "skip", "install first: " + ", ".join(lack), None
    repo = os.path.join(work, item["repo"])
    if not os.path.isdir(repo):
        c = subprocess.run(["git", "clone", "-q", "--depth", "1", ORG + item["repo"] + ".git", repo],
                           capture_output=True, text=True)
        if c.returncode:
            return "fail", "clone failed: " + c.stderr.strip()[-300:], None
    commit = subprocess.run(["git", "-C", repo, "rev-parse", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    for cmd in item["run"]:
        cmd = [a.replace("{tmp}", work).replace("{here}", HERE) for a in cmd]
        if cmd[0] == "python3":
            cmd[0] = sys.executable
        try:
            p = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return "fail", "timed out: " + " ".join(cmd), commit
        if p.returncode:
            tail = (p.stdout + p.stderr).strip()[-1200:]
            return "fail", "exit %d: %s\n%s" % (p.returncode, " ".join(cmd), tail), commit
    return "pass", " && ".join(" ".join(c) for c in item["run"]), commit


def main():
    ap = argparse.ArgumentParser(description="Check RISCON Labs results yourself.")
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", metavar="FILE", help="write the outcome to FILE")
    ap.add_argument("--jobs", type=int, default=4, help="repositories checked at the same time")
    ap.add_argument("--timeout", type=int, default=900, help="seconds per command")
    a = ap.parse_args()
    with open(os.path.join(HERE, "results.json"), encoding="utf-8") as f:
        items = json.load(f)["results"]
    known = [i["id"] for i in items]
    bad = [i for i in a.ids if i not in known]
    if bad:
        ap.error("unknown result: %s (known: %s)" % (", ".join(bad), ", ".join(known)))
    if not a.all and not a.ids:
        for i in items:
            print("%-15s %-10s %s" % (i["id"], i["kind"], i["claim"]))
        print("\npython3 check.py <name> checks one result, --all checks every result.")
        return 0
    chosen = [i for i in items if a.all or i["id"] in a.ids]
    # Results that share a repository share one clone, so they run one after another.
    groups = {}
    for i in chosen:
        groups.setdefault(i.get("repo", i["id"]), []).append(i)

    def run_group(group):
        out = []
        for i in group:
            t = time.time()
            status, detail, commit = check(i, work, a.timeout)
            sec = round(time.time() - t, 1)
            text = "%-4s  %-15s %-10s %6.1fs  %s" % (status.upper(), i["id"], i["kind"], sec, i["pass_means"])
            if status != "pass":
                text += "\n      " + detail.replace("\n", "\n      ")
            print(text, flush=True)
            out.append({"id": i["id"], "kind": i["kind"], "status": status, "seconds": sec,
                        "commit": commit, "detail": detail})
        return out

    with tempfile.TemporaryDirectory(prefix="result-check-") as work:
        with ThreadPoolExecutor(max_workers=max(1, a.jobs)) as pool:
            rows = [r for part in pool.map(run_group, groups.values()) for r in part]
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "rows": rows}, f, indent=1)
    if any(r["status"] == "fail" for r in rows):
        return 1
    return 2 if any(r["status"] == "skip" for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
