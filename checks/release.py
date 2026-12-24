"""Fetch a release archive, check its SHA-256 and unpack it into a new folder."""
import hashlib
import io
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
