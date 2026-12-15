"""Generate one dossier per organisation (Gate 2) from the evidence files.

For every actor except ethnic communities and the refugee population (which
are covered collectively by the Indigenous Communities report), writes
research/actor-dossiers/<ACTOR_ID>.md with:
  * the profile from evidence/actors/;
  * every recorded relationship (both directions) with its status, claim and source;
  * the claims and events whose text names the actor (by name or alias).

The claim list is a text match, not a curated attribution: a claim can name an
actor without being about it. Each claim keeps its own verification status
and confidence; nothing in a dossier is stronger than the claim it lists.

Also writes research/actor-dossiers/README.md (index and coverage table).
Usage: python scripts/build_actor_dossiers.py
"""
import glob
import json
import os
import re
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.join(ROOT, "research", "actor-dossiers")
SKIP = {"community", "displaced_community"}

# Search terms per actor. Defaults: the ID suffix and any parenthesised
# acronym in the name. Broad words ("government", "army") are avoided where
# they would match other actors.
ALIASES = {
    "ACT-ARMY": [r"Bangladesh Army", r"\bArmy\b(?! \()", r"ISPR"],
    "ACT-24DIV": [r"24th Infantry Division", r"24 Infantry Division"],
    "ACT-BGB": [r"\bBGB\b", r"\bBDR\b", r"Border Guard Bangladesh"],
    "ACT-POLICE": [r"\b[Pp]olice\b", r"\bAPBn\b", r"\bRAB\b"],
    "ACT-ANSAR-VDP": [r"\bAnsar\b", r"\bVDP\b"],
    "ACT-MOCHTA": [r"\bMoCHTA\b", r"[Mm]inistry of (the )?(Chittagong Hill Tracts|CHT) Affairs", r"CHT Affairs ministry", r"CHT [Mm]inist(er|ry)"],
    "ACT-CHTRC": [r"\bCHTRC\b", r"Regional Council"],
    "ACT-HDC-RAN": [r"Rangamati Hill District Council", r"\bHDCs?\b"],
    "ACT-HDC-KHA": [r"Khagrachhari Hill District Council", r"\bHDCs?\b"],
    "ACT-HDC-BAN": [r"Bandarban Hill District Council", r"\bHDCs?\b"],
    "ACT-LANDCOM": [r"Land (Dispute Resolution |Dispute Settlement )?Commission", r"\bLDRC\b"],
    "ACT-CHTDB": [r"\bCHTDB\b", r"Development Board"],
    "ACT-AIMC": [r"Implementation (and Monitoring )?Committee", r"\bAIMC\b"],
    "ACT-TASKFORCE": [r"Task Force"],
    "ACT-NCCHT": [r"National Committee"],
    "ACT-AFD": [r"Armed Forces Division"],
    "ACT-BD-GOV": [r"Government of Bangladesh", r"[Ii]nterim government", r"Bangladesh government", r"BNP government", r"Dhaka"],
    "ACT-SENA-KALYAN": [r"Sena Kalyan"],
    "ACT-NHRC": [r"\bNHRC\b", r"National Human Rights Commission"],
    "ACT-RAJA-CHAKMA": [r"Chakma (Circle )?Chief", r"Chakma Raja", r"Chakma Circle"],
    "ACT-RAJA-BOHMONG": [r"Bohmong"],
    "ACT-RAJA-MONG": [r"\bMong (Circle|Raja|Chief)"],
    "ACT-HEADMEN": [r"[Hh]eadm[ae]n", r"[Kk]arbari"],
    "ACT-BAWM-SC": [r"Bawm Social Council"],
    "ACT-INDIA": [r"\bIndia\b", r"\bIndian\b", r"New Delhi", r"\bMEA\b"],
    "ACT-CHINA": [r"\bChina\b", r"\bChinese\b", r"Beijing"],
    "ACT-JAPAN": [r"\bJapan\b", r"\bJICA\b", r"Matarbari"],
    "ACT-USA": [r"United States", r"\bUS\b(?!\$)", r"\bUSAID\b", r"Washington"],
    "ACT-BSF": [r"\bBSF\b", r"Border Security Force"],
    "ACT-UNPFII": [r"\bUNPFII\b", r"Permanent Forum"],
    "ACT-WFP": [r"\bWFP\b", r"World Food Programme"],
    "ACT-PCCP": [r"\bPCCP\b", r"Chhatra Parishad"],
    "ACT-KAPAEENG": [r"Kapaeeng"],
    "ACT-EXFORCES": [r"Ex-Forces"],
    "ACT-AICSU": [r"\bAICSU\b", r"All India Chakma"],
    "ACT-CYLA": [r"\bCYLA\b", r"Young Lai"],
    "ACT-PEC-KNF": [r"Peace Establishment Committee"],
    "ACT-PCP": [r"\bPCP\b", r"Pahari Chhatra Parishad"],
    "ACT-PGP": [r"\bPGP\b", r"Pahari Gana Parishad"],
    "ACT-HWF": [r"\bHWF\b", r"Hill Women"],
    "ACT-GJF": [r"\bGJF\b", r"Ganatantrik Jubo Forum"],
    "ACT-PCNP": [r"\bPCNP\b", r"Nagorik Parishad"],
    "ACT-PCSOA": [r"\bPCSOA\b", r"Samo-Odhikar"],
    "ACT-PBCP": [r"\bPBCP\b", r"Bangalee Chhatra Parishad"],
    "ACT-AA": [r"\bAA\b", r"Arakan Army"],
    "ACT-ARSA": [r"\bARSA\b"],
    "ACT-RSO": [r"\bRSO\b", r"Rohingya Solidarity Organi[sz]ation"],
    "ACT-ARA": [r"\bARA\b", r"Arakan Rohingya Army"],
    "ACT-RIM": [r"\bRIM\b", r"Rohingya Islamic Mahaz"],
    "ACT-CNF": [r"\bCNF\b", r"\bCNA\b", r"Chin National Front"],
    "ACT-CHIN-BROTHERHOOD": [r"Chin Brotherhood"],
    "ACT-ULA": [r"\bULA\b", r"United League of Arakan"],
    "ACT-TATMADAW": [r"Tatmadaw", r"Myanmar (military|army|armed forces|junta)", r"\bjunta\b"],
    "ACT-CHINLAND-COUNCIL": [r"Chinland Council"],
    "ACT-MIZORAM-GOV": [r"Mizoram"],
    "ACT-PCJSS": [r"\bPCJSS\b(?! ?\(M)", r"\bJSS\b", r"Jana Samhati Samiti"],
    "ACT-PCJSS-MNL": [r"M\.? ?N\.? Larma\)", r"PCJSS \(M", r"JSS \(M"],
    "ACT-UPDF": [r"\bUPDF\b(?!-D| ?\(D)"],
    "ACT-UPDF-D": [r"\bUPDF-D\b", r"UPDF ?\(Democratic\)"],
    "ACT-SHANTI-BAHINI": [r"Shanti Bahini"],
    "ACT-PCJSS-PRITI": [r"\bPriti\b", r"\bPreeti\b"],
    "ACT-KNF": [r"\bKNF\b", r"Kuki-Chin National Front"],
    "ACT-KNA": [r"\bKNA\b", r"Kuki-Chin National Army"],
    "ACT-JAFHS": [r"\bJAFHS\b", r"Hindal Sharqiya"],
}


def load(kind):
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "evidence", kind, "*.json"))):
        with open(f, encoding="utf-8") as fh:
            rows.extend(json.load(fh))
    return rows


def cell(t):
    return (t or "").replace("|", "/").replace("\n", " ")


def main():
    actors = load("actors")
    rels = load("relationships")
    claims = load("claims")
    events = load("events")
    names = {a["actor_id"]: a["name"] for a in actors}
    os.makedirs(OUTDIR, exist_ok=True)

    index = []
    for a in sorted(actors, key=lambda x: (x["category"], x["actor_id"])):
        if a["category"] in SKIP:
            continue
        aid = a["actor_id"]
        pats = ALIASES.get(aid)
        if not pats:
            pats = [re.escape(aid[4:])]
            m = re.search(r"\(([A-Z][A-Za-z\-]+)\)", a["name"])
            if m:
                pats.append(r"\b" + re.escape(m.group(1)) + r"\b")
        rx = re.compile("|".join(f"(?:{p})" for p in pats))
        my_rels = [r for r in rels if aid in (r["actor_a"], r["actor_b"])]
        my_claims = sorted((c for c in claims if rx.search(c["statement"])),
                           key=lambda c: (str(c.get("event_date") or ""), c["claim_id"]))
        my_events = sorted((e for e in events if rx.search(e["title"] + " " + (e.get("summary") or ""))),
                           key=lambda e: str(e["start_date"]))
        status_count = {}
        for c in my_claims:
            status_count[c["verification_status"]] = status_count.get(c["verification_status"], 0) + 1

        L = []
        w = L.append
        w(f"# {a['name']} ({aid})")
        w("")
        w(f"Actor dossier, generated by `scripts/build_actor_dossiers.py` on {date.today().isoformat()}. "
          "Do not edit by hand: correct the evidence files and regenerate.")
        w("")
        w("## Profile")
        w("")
        for k, label in [("category", "Category"), ("origin", "Origin"), ("start_date", "Start"),
                         ("end_date", "End"), ("historical_status", "Status"),
                         ("description", "Description"), ("objectives", "Objectives (as stated or as assessed)"),
                         ("evidence_notes", "Evidence notes")]:
            if a.get(k):
                w(f"- **{label}:** {a[k]}")
        w("")
        w("## Recorded relationships")
        w("")
        if my_rels:
            w("| Relationship | Other actor | Type | Period | Status | Claim | Source |")
            w("|---|---|---|---|---|---|---|")
            for r in sorted(my_rels, key=lambda r: r["relationship_id"]):
                other = r["actor_b"] if r["actor_a"] == aid else r["actor_a"]
                direction = "to" if r["actor_a"] == aid else "from"
                period = f"{r.get('valid_from') or '?'} to {r.get('valid_to') or 'present'}"
                w(f"| {r['relationship_id']} | {direction} {names.get(other, other)} ({other}) | "
                  f"{r['relationship_type']} | {period} | {r['verification_status']} | "
                  f"{r.get('supporting_claim_id') or '-'} | {r.get('source_id') or '-'} |")
        else:
            w("No relationship recorded. This is a gap in the relationship file, not evidence that "
              "the actor has no relationships.")
        w("")
        w("## Claims naming this actor")
        w("")
        w(f"{len(my_claims)} claims match the search terms `{' | '.join(pats)}`. "
          "This is a text match: some claims mention the actor without being about it. "
          "Status counts: " + (", ".join(f"{k} {v}" for k, v in sorted(status_count.items())) or "none") + ".")
        w("")
        if my_claims:
            w("| Claim | Date | Type | Status | Confidence | Statement |")
            w("|---|---|---|---|---|---|")
            for c in my_claims:
                w(f"| {c['claim_id']} | {cell(str(c.get('event_date') or ''))} | {c['claim_type']} | "
                  f"{c['verification_status']} | {c['confidence']} | {cell(c['statement'])} |")
            w("")
        w("## Events naming this actor")
        w("")
        if my_events:
            w("| Event | Date | Title | Status |")
            w("|---|---|---|---|")
            for e in my_events:
                w(f"| {e['event_id']} | {e['start_date']} | {cell(e['title'])} | {e['verification_status']} |")
        else:
            w("None.")
        w("")
        with open(os.path.join(OUTDIR, f"{aid}.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(L))
        index.append((a, len(my_rels), len(my_claims), len(my_events)))

    L = ["# Actor Dossiers", "",
         f"Generated by `scripts/build_actor_dossiers.py` on {date.today().isoformat()}: "
         f"{len(index)} organisations and institutions. Ethnic communities and the Rohingya refugee "
         "population are covered collectively in `research/ethnic-communities/` and are not given "
         "organisational dossiers.", "",
         "Claim counts are text matches on each actor's name or aliases (see each dossier). "
         "Dossiers with no recorded relationship mark gaps in `evidence/relationships/`.", "",
         "| Actor | Category | Status | Relationships | Claims naming | Events naming |",
         "|---|---|---|---|---|---|"]
    for a, nr, nc, ne in index:
        L.append(f"| [{a['name']}]({a['actor_id']}.md) ({a['actor_id']}) | {a['category']} | "
                 f"{a.get('historical_status') or '-'} | {nr} | {nc} | {ne} |")
    no_rel = [a["actor_id"] for a, nr, _, _ in index if nr == 0]
    thin = [a["actor_id"] for a, _, nc, _ in index if nc < 3]
    L += ["", f"Without any recorded relationship ({len(no_rel)}): {', '.join(no_rel) or 'none'}.", "",
          f"Fewer than three claims ({len(thin)}): {', '.join(thin) or 'none'}.", ""]
    with open(os.path.join(OUTDIR, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L))
    print(f"dossiers {len(index)}; no relationship {len(no_rel)}; <3 claims {len(thin)}")
    print("no rel:", no_rel)
    print("thin:", thin)


if __name__ == "__main__":
    main()
