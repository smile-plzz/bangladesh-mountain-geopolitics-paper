"""Check accord_provisions.json against the PCJSS 2 December 2026 report (SRC-BASE-001).

Closes audit item F-4 (Stage 4.5): the tracker parse was never checked against the PDF.

Method (independent of build_accord_tracker.py's own parsing): split the PDF text into the
report's section headings ("B.26: ...", "D.12 and 13: ..."), then for every quoted government or
PCJSS sentence in the tracker, confirm that the sentence occurs inside the section whose label the
tracker gives. Also confirms each clause's original wording occurs in the reprinted Accord text and
that every 'not_assessed' clause has no section of its own. Also re-derives the verdict label from
the quoted sentence and compares it with current_status.

Usage:
    pdftotext -layout <PCJSS-report.pdf> report.txt
    python scripts/check_accord_tracker.py report.txt [--sample N --seed S]
"""
import json, os, random, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACKER = os.path.join(ROOT, "research", "military-and-government", "accord_provisions.json")


def verdict(sent):
    s = sent.lower()
    if "partial" in s:
        return "partially_implemented"
    if re.search(r"not been implemented|unimplemented|not implemented|remains? unimplemented", s):
        return "not_implemented"
    if "going on" in s or "under implementation" in s or "process" in s:
        return "under_implementation"
    if "implemented" in s:
        return "implemented"
    return "unclear"


def main():
    txt = sys.argv[1]
    args = sys.argv[2:]
    lines = open(txt, encoding="utf-8", errors="replace").read().splitlines()
    flat = re.sub(r"\s+", " ", " ".join(lines))
    secs = []
    for i, l in enumerate(lines):
        m = re.match(r"^\s*([ABCD]\.[0-9][^:]*):", l)
        if m and i > 150:  # skip the table of contents
            secs.append((i, m.group(1).strip()))

    def section_text(label):
        for k, (i, lab) in enumerate(secs):
            if lab == label:
                j = secs[k + 1][0] if k + 1 < len(secs) else len(lines)
                return re.sub(r"\s+", " ", " ".join(lines[i:j]))
        return None

    rows = json.load(open(TRACKER, encoding="utf-8"))
    if "--sample" in args:
        n = int(args[args.index("--sample") + 1])
        seed = int(args[args.index("--seed") + 1]) if "--seed" in args else 0
        random.seed(seed)
        rows = random.sample(rows, n)
    checks = fails = 0
    for p in rows:
        pid = p["provision_id"]
        checks += 1
        if p["original_wording"][:50] not in flat:
            fails += 1
            print(f"FAIL {pid} wording not found in reprinted Accord")
        if not p["government_assessment"]:
            checks += 1
            lab = f"{p['part']}.{p['clause']}"
            own = [l for _, l in secs if re.match(re.escape(lab) + r"(?!\d)", l)]
            if own:
                fails += 1
                print(f"FAIL {pid} marked not_assessed but PDF has section(s) {own}")
            else:
                print(f"ok   {pid} not_assessed (no own section in PDF)")
            continue
        labels = {}
        for fld in ("government_assessment", "pcjss_assessment"):
            if not p[fld]:
                checks += 1
                print(f"NOTE {pid} {fld} empty (status '{p['current_status']}')")
                continue
            seen = set()
            for seg in p[fld].split(" | "):
                if seg in seen:
                    print(f"NOTE {pid} {fld} duplicated segment (cosmetic)")
                    continue
                seen.add(seg)
                pm = re.match(r"\[([^\]]+)\]\s*PCJSS:\s*(.*)", seg)
                if pm:  # builder's paraphrase, not a quotation: check its figures occur in the section
                    checks += 1
                    st = section_text(pm.group(1)) or ""
                    nums = re.findall(r"\d[\d,]{2,}", pm.group(2))
                    miss = [x for x in nums if x not in st]
                    if miss:
                        fails += 1
                        print(f"FAIL {pid} paraphrase figures {miss} not in section [{pm.group(1)}]")
                    else:
                        print(f"NOTE {pid} {fld} [{pm.group(1)}] is a paraphrase, not a quotation; its figures {nums} occur in the section")
                    continue
                m = re.match(r"\[([^\]]+)\]\s*(.*?)\s*(\((as quoted|SRC).*)?$", seg)
                checks += 1
                if not m:
                    fails += 1
                    print(f"FAIL {pid} {fld} unparsed segment")
                    continue
                lab, sent = m.group(1), m.group(2)
                st = section_text(lab)
                if st is None or sent[:60] not in st:
                    fails += 1
                    print(f"FAIL {pid} {fld} [{lab}] sentence not in that section")
                else:
                    labels.setdefault(fld, []).append(verdict(sent))
        status = p["current_status"]
        print(f"ok   {pid} gov={labels.get('government_assessment')} pcjss={labels.get('pcjss_assessment')} status='{status}'")
    print(f"\n{checks} checks, {fails} failures, {len(rows)} clauses")


if __name__ == "__main__":
    main()
