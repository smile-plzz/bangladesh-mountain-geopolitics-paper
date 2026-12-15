"""Build the SQLite evidence database from the repository's JSON evidence files.

Usage:  python scripts/build_database.py [--strict]

Reads database/schema.sql, database/seeds/*.json and every evidence/**/*.json
companion file, writes database/mountains.db, CSV exports in database/exports/,
and chronology/master-timeline.csv + chronology/*-events.json.

Prints a validation report: dangling source references, invalid vocabulary
values, duplicate IDs. --strict exits non-zero if any problem is found.
"""
import csv
import glob
import json
import os
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "database", "mountains.db")

VOCAB = {
    "verification_status": {"verified", "corroborated", "reported", "contested", "unverified", "disputed_attribution"},
    "confidence": {"high", "medium", "low", "insufficient_evidence"},
    "claim_type": {"fact", "allegation", "official_statement", "interpretation", "estimate", "hypothesis"},
    "independence": {"independent", "partially_independent", "derivative", "unknown"},
    "direction": {"supports", "contradicts", "contextualises", "neutral"},
}

problems = []


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def norm(value):
    if isinstance(value, str):
        return value.strip().lower().replace(" ", "_").replace("-", "_")
    return value


def check_vocab(kind, ident, field, value):
    if value is None:
        return value
    v = norm(value)
    if v not in VOCAB[field]:
        problems.append(f"{kind} {ident}: {field}={value!r} not in controlled vocabulary")
    return v


def cols(conn, table):
    return [r[1] for r in conn.execute(f"PRAGMA table_info({table})")]


def insert(conn, table, row, kind):
    allowed = cols(conn, table)
    data = {k: (json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v)
            for k, v in row.items() if k in allowed}
    if isinstance(data.get("accessed_directly"), bool):
        data["accessed_directly"] = int(data["accessed_directly"])
    keys = ",".join(data)
    marks = ",".join("?" * len(data))
    try:
        conn.execute(f"INSERT INTO {table} ({keys}) VALUES ({marks})", list(data.values()))
        return True
    except sqlite3.IntegrityError as e:
        problems.append(f"{kind} {row.get(allowed[0])}: {e}")
        return False


def main():
    strict = "--strict" in sys.argv
    if os.path.exists(DB):
        os.remove(DB)
    conn = sqlite3.connect(DB)
    conn.executescript(open(os.path.join(ROOT, "database", "schema.sql"), encoding="utf-8").read())
    conn.execute("PRAGMA foreign_keys = OFF")  # load in any order, check references below

    for a in load(os.path.join(ROOT, "agents", "agents.json")):
        insert(conn, "agents", {**a, "status": "active"}, "agent")
    for loc in load(os.path.join(ROOT, "database", "seeds", "locations.json")):
        insert(conn, "locations", loc, "location")
    for t in load(os.path.join(ROOT, "database", "seeds", "tasks.json")):
        insert(conn, "tasks", t, "task")
        for d in t.get("depends_on", []):
            insert(conn, "task_dependencies", {"task_id": t["task_id"], "depends_on": d}, "task_dep")

    ev = os.path.join(ROOT, "evidence")
    counts = {}

    for path in sorted(glob.glob(os.path.join(ev, "sources", "*.sources.json"))):
        for s in load(path):
            s["independence"] = check_vocab("source", s.get("source_id"), "independence", s.get("independence"))
            if insert(conn, "sources", s, "source"):
                counts["sources"] = counts.get("sources", 0) + 1

    for path in sorted(glob.glob(os.path.join(ev, "actors", "*.actors.json"))):
        for a in load(path):
            if insert(conn, "actors", a, "actor"):
                counts["actors"] = counts.get("actors", 0) + 1
            for al in a.get("aliases", []) or []:
                if isinstance(al, str):
                    al = {"alias": al}
                insert(conn, "actor_aliases", {"actor_id": a["actor_id"], **al}, "alias")

    for path in sorted(glob.glob(os.path.join(ev, "events", "*.events.json"))):
        for e in load(path):
            e["verification_status"] = check_vocab("event", e.get("event_id"), "verification_status", e.get("verification_status"))
            if insert(conn, "events", e, "event"):
                counts["events"] = counts.get("events", 0) + 1
            for p in e.get("participants", []) or []:
                insert(conn, "event_participants", {"event_id": e["event_id"], **p}, "participant")

    report_id = None
    for path in sorted(glob.glob(os.path.join(ev, "claims", "*.claims.json"))):
        report_id = os.path.basename(path).replace(".claims.json", "")
        for c in load(path):
            cid = c.get("claim_id")
            for f in ("verification_status", "confidence", "claim_type"):
                c[f] = check_vocab("claim", cid, f, c.get(f))
            c.setdefault("report_id", report_id)
            if insert(conn, "claims", c, "claim"):
                counts["claims"] = counts.get("claims", 0) + 1
            if not c.get("evidence"):
                problems.append(f"claim {cid}: no evidence entries")
            for i, e in enumerate(c.get("evidence", []) or [], 1):
                e = dict(e)
                e["direction"] = check_vocab("evidence", cid, "direction", e.get("direction"))
                insert(conn, "evidence", {"evidence_id": f"{cid}-E{i}", "claim_id": cid, **e}, "evidence")

    for path in sorted(glob.glob(os.path.join(ev, "relationships", "*.relationships.json"))):
        for r in load(path):
            r["verification_status"] = check_vocab("relationship", r.get("relationship_id"), "verification_status", r.get("verification_status"))
            insert(conn, "actor_relationships", r, "relationship")

    for path in sorted(glob.glob(os.path.join(ev, "verification", "*.estimates.json"))):
        for e in load(path):
            insert(conn, "estimates", e, "estimate")

    # Assessment changes (methodology §8: never overwrite; every regrade is logged here)
    hist_path = os.path.join(ev, "verification", "assessment_history.json")
    if os.path.exists(hist_path):
        for h in load(hist_path):
            for f in ("old_verification_status", "new_verification_status"):
                h[f] = check_vocab("history", h.get("claim_id"), "verification_status", h.get(f))
            for f in ("old_confidence", "new_confidence"):
                h[f] = check_vocab("history", h.get("claim_id"), "confidence", h.get(f))
            if insert(conn, "claim_assessment_history", h, "history"):
                counts["claim_assessment_history"] = counts.get("claim_assessment_history", 0) + 1
            cur = conn.execute("SELECT verification_status, confidence FROM claims WHERE claim_id=?", (h["claim_id"],)).fetchone()
            if cur is None:
                problems.append(f"history {h['claim_id']}: unknown claim")

    for path in sorted(glob.glob(os.path.join(ROOT, "research", "**", "accord_provisions.json"), recursive=True)):
        for p in load(path):
            insert(conn, "accord_provisions", p, "provision")

    for path in sorted(glob.glob(os.path.join(ROOT, "research", "**", "*.md"), recursive=True)):
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        name = os.path.splitext(os.path.basename(path))[0]
        insert(conn, "reports", {"report_id": name, "title": name.replace("_", " "), "version": "0.1",
                                 "status": "verification", "repository_path": rel}, "report")

    conn.commit()

    # Referential checks
    for (cid, sid) in conn.execute("SELECT claim_id, source_id FROM evidence WHERE source_id NOT IN (SELECT source_id FROM sources)"):
        problems.append(f"claim {cid}: evidence cites unknown source {sid}")
    for (rid, a, b) in conn.execute("SELECT relationship_id, actor_a, actor_b FROM actor_relationships"):
        for x in (a, b):
            if not conn.execute("SELECT 1 FROM actors WHERE actor_id=?", (x,)).fetchone():
                problems.append(f"relationship {rid}: unknown actor {x}")
    for (eid, aid) in conn.execute("SELECT event_id, actor_id FROM event_participants WHERE actor_id NOT IN (SELECT actor_id FROM actors)"):
        problems.append(f"event {eid}: participant {aid} has no actor record (add dossier entry)")
    for (sid,) in conn.execute("SELECT source_id FROM sources WHERE source_id NOT IN (SELECT DISTINCT source_id FROM evidence WHERE source_id IS NOT NULL)"):
        problems.append(f"source {sid}: not used by any claim (informational)")

    # Exports
    exp = os.path.join(ROOT, "database", "exports")
    os.makedirs(exp, exist_ok=True)
    for table in ("sources", "claims", "evidence", "claim_assessment_history", "actors", "actor_aliases", "events", "event_participants",
                  "actor_relationships", "estimates", "accord_provisions", "locations", "tasks", "reports"):
        cur = conn.execute(f"SELECT * FROM {table}")
        with open(os.path.join(exp, f"{table}.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow([d[0] for d in cur.description])
            w.writerows(cur)

    chrono = os.path.join(ROOT, "chronology")
    rows = conn.execute("SELECT event_id, start_date, end_date, date_precision, title, event_type, location_id, "
                        "verification_status FROM events ORDER BY start_date").fetchall()
    with open(os.path.join(chrono, "master-timeline.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["event_id", "start_date", "end_date", "date_precision", "title", "event_type", "location_id", "verification_status"])
        w.writerows(rows)
    keys = ["event_id", "start_date", "end_date", "date_precision", "title", "event_type", "location_id", "verification_status"]
    hist = [dict(zip(keys, r)) for r in rows if (r[1] or "") < "2021"]
    cont = [dict(zip(keys, r)) for r in rows if (r[1] or "") >= "2021"]
    json.dump(hist, open(os.path.join(chrono, "historical-events.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    json.dump(cont, open(os.path.join(chrono, "contemporary-events.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    status = dict(conn.execute("SELECT verification_status, COUNT(*) FROM claims GROUP BY 1").fetchall())
    conn.close()

    print("Loaded:", json.dumps(counts))
    print("Claims by verification status:", json.dumps(status))
    real = [p for p in problems if "(informational)" not in p]
    info = [p for p in problems if "(informational)" in p]
    print(f"Problems: {len(real)}  (informational: {len(info)})")
    for p in real[:200]:
        print("  -", p)
    if strict and real:
        sys.exit(1)


if __name__ == "__main__":
    main()
