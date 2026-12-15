"""Compare the government's own clause-level Accord status (MoCHTA Annual
Report 2021-22, section 6.1, SRC-STATE-060) with the government positions
as quoted by the PCJSS in its 2 December 2026 report (accord_provisions.json).

The 2021-22 list is transcribed by hand from the report, which is set in a
legacy (Bijoy) Bangla font that does not convert to Unicode text; the clause
numbers are given in Arabic numerals in the original and are copied exactly.

Writes evidence/verification/accord_government_2022_comparison.csv and
prints a summary. Usage: python scripts/compare_government_clause_list.py
"""
import collections
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# MoCHTA Annual Report 2021-22, p.190 (section 6.1). Clause B.4 is listed as
# "4(N)" (= 4(d)) under partial; it is mapped to ACC-B-4.
GOV_2022 = {
    "implemented": {"A": [1, 2, 3, 4],
                    "B": [1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 25, 28, 30, 31, 32, 33],
                    "C": [1, 7, 8, 9, 10, 12, 14],
                    "D": [1, 5, 8, 10, 11, 12, 13, 14, 15, 16, 19]},
    "partially_implemented": {"B": [4, 9, 19, 24, 27, 34], "C": [2, 3, 4, 5, 6], "D": [4, 6, 17, 18]},
    "under_implementation": {"B": [26, 29, 35], "C": [11, 13], "D": [2, 3, 7, 9]},
}


def main():
    gov22 = {}
    for status, parts in GOV_2022.items():
        for part, nums in parts.items():
            for n in nums:
                pid = f"ACC-{part}-{n}"
                assert pid not in gov22, pid
                gov22[pid] = status
    assert len(gov22) == 72, len(gov22)
    counts = collections.Counter(gov22.values())
    assert counts == {"implemented": 48, "partially_implemented": 15, "under_implementation": 9}, counts

    tracker = json.load(open(os.path.join(ROOT, "research", "military-and-government", "accord_provisions.json"), encoding="utf-8"))
    rows = []
    cmp = collections.Counter()
    for p in tracker:
        pid = p["provision_id"]
        cs = p.get("current_status") or ""
        m = re.search(r"government=([a-z_]+)", cs)
        if m:
            quoted = m.group(1)
        elif cs in ("implemented", "partially_implemented", "not_implemented", "under_implementation"):
            quoted = cs if p.get("government_assessment") else ""
        else:
            quoted = ""
        if not p.get("government_assessment"):
            quoted = ""
        g = gov22[pid]
        if not quoted:
            rel = "not quoted by PCJSS"
        elif quoted == g:
            rel = "same"
        else:
            order = ["under_implementation", "partially_implemented", "implemented"]
            rel = "2026 quote higher" if order.index(quoted) > order.index(g) else "2026 quote lower"
        cmp[rel] += 1
        rows.append([pid, g, quoted or "-", rel])

    out = os.path.join(ROOT, "evidence", "verification", "accord_government_2022_comparison.csv")
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["provision_id", "government_2021_22_own_document", "government_as_quoted_by_pcjss_2026", "relation"])
        w.writerows(rows)
    print("2021-22 counts:", dict(counts))
    print("comparison:", dict(cmp))
    for r in rows:
        if r[3] == "2026 quote lower":
            print("  lower:", r)
    print("->", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
