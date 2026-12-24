"""Recount the error dataset in the current folder and compare it with its README."""
import collections
import csv
import json
import re

rows = [json.loads(line) for line in open("data/errors.jsonl", encoding="utf-8") if line.strip()]
with open("data/errors.csv", encoding="utf-8", newline="") as f:
    table = list(csv.DictReader(f))
readme = open("README.md", encoding="utf-8").read()

confirmed = [r for r in rows if r["verdict"] == "confirmed"]
severity = collections.Counter(r["severity"] for r in confirmed)
line = "%d fatal, %d major, %d minor, %d unrated" % (
    severity["FATAL"], severity["MAJOR"], severity["MINOR"], severity[None])
official = re.compile(r"https://(pubmed\.ncbi\.nlm\.nih\.gov|(www\.)?clinicaltrials\.gov)/")


def links(source):
    return [source.get("url", "")] + [cite["url"] for cite in source.get("cites", [])]


linked = [r for r in rows if any(official.match(url) for url in links(r["source"] or {}))]
other = {r["record_type"] for r in rows if r not in linked}

assert len({r["id"] for r in rows}) == len(rows), "duplicate ids"
assert [r["id"] for r in rows] == [r["id"] for r in table], "JSONL and CSV disagree"
assert "**%d judged statements**" % len(rows) in readme, "statement count differs from the README"
assert "The %d confirmed errors" % len(confirmed) in readme, "confirmed count differs from the README"
assert line in readme, "severity counts differ from the README: " + line
assert len(linked) >= 517, "rows with a direct source link: %d" % len(linked)
assert other <= {"judgment_commentary"}, "rows of these types have no direct source link: %s" % other
print("%d statements, %d confirmed: %s; %d link to PubMed or ClinicalTrials.gov" % (
    len(rows), len(confirmed), line, len(linked)))
