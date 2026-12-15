"""Regenerate publications/final-edition/Baseline_Paper_claim_map.csv.

One row per identifier citation in the paper body (before ## Abbreviations),
with the section and subsection it appears in and, for claims, the current
type, status and confidence from evidence/claims/.

Usage: python scripts/build_claim_map.py [paper.md]
"""
import csv
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "publications", "final-edition", "Baseline_Paper.md")
OUT = os.path.splitext(PAPER)[0] + "_claim_map.csv"

claims = {}
for f in glob.glob(os.path.join(ROOT, "evidence", "claims", "*.json")):
    for c in json.load(open(f, encoding="utf-8")):
        claims[c["claim_id"]] = c

text = open(PAPER, encoding="utf-8").read().split("\n## Abbreviations")[0]
section = subsection = ""
rows = []
seen = set()
for line in text.splitlines():
    if line.startswith("## "):
        section, subsection = line[3:].strip(), ""
        continue
    if line.startswith("### "):
        subsection = line[4:].strip()
        continue
    for m in re.finditer(r"\b(CLM|SRC)-([A-Z]+)-(\d{3})\b", line):
        ident = m.group(0)
        key = (section, subsection, ident)
        if key in seen:
            continue
        seen.add(key)
        c = claims.get(ident, {}) if m.group(1) == "CLM" else {}
        rows.append([section, subsection, ident, "claim" if m.group(1) == "CLM" else "source", m.group(2),
                     c.get("claim_type", ""), c.get("verification_status", ""), c.get("confidence", "")])

with open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["paper_section", "subsection", "cited_id", "id_kind", "evidence_prefix", "claim_type",
                "verification_status", "confidence"])
    w.writerows(rows)
print(f"{len(rows)} rows -> {os.path.relpath(OUT, ROOT)}")
