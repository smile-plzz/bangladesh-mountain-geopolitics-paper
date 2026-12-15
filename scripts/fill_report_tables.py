"""Fill the claims register and bibliography of a research report from its evidence files.

Each report contains two markers, <!-- CLAIMS_REGISTER --> and <!-- BIBLIOGRAPHY -->. This script
replaces everything from a marker to the next '## ' heading (or end of file) with a table generated
from evidence/claims/<Name>.claims.json and evidence/sources/<Name>.sources.json, so the tables in
the Markdown always mirror the machine-readable files (RESEARCH_METHODOLOGY §5).

Usage: python scripts/fill_report_tables.py research/<area>/<Name>.md [...]
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cell(s):
    return (s or "").replace("|", "/").replace("\n", " ")


def register(claims):
    rows = ["| Claim | Statement | Type | Status | Confidence | Sources |", "|---|---|---|---|---|---|"]
    for c in claims:
        srcs = ", ".join(sorted({e["source_id"] for e in c.get("evidence", [])}))
        rows.append(f"| {c['claim_id']} | {cell(c['statement'])} | {c['claim_type']} | {c['verification_status']} | {c['confidence']} | {srcs} |")
    return "\n".join(rows)


def biblio(sources):
    out = []
    for s in sources:
        direct = "opened directly" if s.get("accessed_directly") else "search summary only (not opened)"
        out.append(f"- **{s['source_id']}** {cell(s.get('author'))} ({s.get('publication_date') or 'n.d.'}). *{cell(s['title'])}*. "
                   f"{cell(s.get('publisher'))}. {s.get('url') or ''} Layer {s.get('source_layer')}; {s.get('independence')}; {direct}; accessed {s.get('access_date')}.")
    return "\n".join(out)


def fill(md_path):
    name = os.path.splitext(os.path.basename(md_path))[0]
    claims = json.load(open(os.path.join(ROOT, "evidence", "claims", f"{name}.claims.json"), encoding="utf-8"))
    sources = json.load(open(os.path.join(ROOT, "evidence", "sources", f"{name}.sources.json"), encoding="utf-8"))
    text = open(md_path, encoding="utf-8").read()
    for marker, body in (("<!-- CLAIMS_REGISTER -->", register(claims)), ("<!-- BIBLIOGRAPHY -->", biblio(sources))):
        pat = re.compile(re.escape(marker) + r".*?(?=\n## |\Z)", re.S)
        text = pat.sub(lambda m: marker + "\n\n" + body + "\n", text)
    open(md_path, "w", encoding="utf-8", newline="\n").write(text)
    print(f"{md_path}: {len(claims)} claims, {len(sources)} sources")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        fill(p)
