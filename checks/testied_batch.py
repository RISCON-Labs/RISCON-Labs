"""Compare the TESTIED batch verifier with three open verifiers on new test records. Run inside the testied repository."""
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

SOTA = Path("tools/sota").resolve()
sys.path.insert(0, str(SOTA))
import run_testied_sota_eval as sota

SEED = 20261225
os.environ.setdefault("GOTOOLCHAIN", "go1.27.3+auto")

with tempfile.TemporaryDirectory() as d:
    out = Path(d)
    flags = ["-O3", "-std=gnu11"]
    if platform.system() == "Darwin":
        prefix = subprocess.check_output(["brew", "--prefix", "openssl@4"], text=True).strip()
        flags += ["-I%s/include" % prefix, "-L%s/lib" % prefix, "-Wl,-rpath,%s/lib" % prefix]
    for source, name in (("testied_fast_verifier.c", "candidate"), ("baseline_openssl.c", "openssl")):
        subprocess.run([os.environ.get("CC", "cc"), *flags, str(SOTA / source), "-lcrypto", "-o", str(out / name)], check=True)
    for folder, name in (("baseline_go", "go"), ("baseline_go_batch", "go_batch")):
        subprocess.run(["go", "build", "-o", str(out / name), "."], cwd=SOTA / folder, check=True)
    report = sota.evaluate_suite({name: out / name for name in sota.ENGINES}, SEED, iters=3)

for key in ("aggregate_speedup_vs_go_batch", "aggregate_speedup_vs_go", "aggregate_speedup_vs_openssl",
            "min_block_speedup_vs_go_batch", "total_clean_records", "total_adversarial_records"):
    print(key, report[key])
print(report["gates"], report["parity_errors"])
if not report["all_gates_pass"]:
    raise SystemExit("a gate failed")
