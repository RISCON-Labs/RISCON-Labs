"""Fetch release archives and repositories at a fixed version, each into a new folder."""
import hashlib
import io
import subprocess
import tarfile
import urllib.request


def fetch(url, sha256, folder):
    with urllib.request.urlopen(url, timeout=120) as r:
        data = r.read()
    got = hashlib.sha256(data).hexdigest()
    if got != sha256:
        raise SystemExit("archive digest differs: %s" % got)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as t:
        t.extractall(folder, filter="data")


def checkout(url, commit, folder):
    """Get one commit of a public git repository into a new folder."""
    subprocess.run(["git", "init", "-q", str(folder)], check=True)
    git = ["git", "-C", str(folder)]
    subprocess.run(git + ["fetch", "-q", "--depth", "1", url, commit], check=True, timeout=300)
    subprocess.run(git + ["checkout", "-q", "FETCH_HEAD"], check=True)
    got = subprocess.run(git + ["rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
    if got != commit:
        raise SystemExit("unexpected commit: %s" % got)
