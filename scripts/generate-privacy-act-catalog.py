#!/usr/bin/env python3
"""generate-privacy-act-catalog.py — build the Privacy Act 1988 Schedule 1
(Australian Privacy Principles) reference catalog.

Unlike the APRA CPS 234/230 catalogs (analyst PARAPHRASE, because prudential
standards are Crown-copyright regulator determinations), the APPs are statutory
text: Schedule 1 of an ACT. Australian legislation is not subject to copyright
(s.182A Copyright Act 1968), so this catalog carries the VERBATIM statutory
wording of each sub-clause. Provenance (two-clock, honest): the base text is
pinned to the FRL consolidated compilation (Compilation No. 104, compilation
date 4 June 2026, authorised version C2026C00227). APP 1.7-1.9 (automated
decision-making transparency, added by the POLA Act 2024, commenced
10 December 2026) are appended from a separate verbatim pin because the
4-Jun-2026 compilation predates their commencement.

Structure: 13 APPs as top-level OSCAL groups (grouped under the Schedule's 5
Parts), each sub-clause (e.g. 11.1, 11.2) as a control with a `statement` part.
Each control carries the statutory clause citation and is labelled
'official-text' (verbatim reproduction of statutory text).

Usage:
    python scripts/generate-privacy-act-catalog.py [--check]
"""
from __future__ import annotations
import hashlib, html, io, json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, "data", "privacy-act")
OUT = os.path.join(REPO, "oscal", "privacy-act.catalog.oscal.json")
XHTML = os.path.join(SRC, "privacy_act_1988_compilation_104_2026-06-04.xhtml")
ADM = os.path.join(SRC, "adm-additions.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

CANONICAL = "https://www.legislation.gov.au/C2004A03712/latest"
LEG_URL = "https://www.legislation.gov.au/C2026C00227"

# Schedule 1 Parts -> which APPs they contain
PARTS = [
    ("part-1", "Part 1—Consideration of personal information privacy", ["1", "2"]),
    ("part-2", "Part 2—Collection of personal information", ["3", "4", "5"]),
    ("part-3", "Part 3—Dealing with personal information", ["6", "7", "8", "9"]),
    ("part-4", "Part 4—Integrity of personal information", ["10", "11"]),
    ("part-5", "Part 5—Access to, and correction of, personal information", ["12", "13"]),
]


def parse_schedule1(raw: str) -> list[dict]:
    """Return a list of principle dicts:
    {number, title, groups: [title], clauses: [ {clause, text, parts:[{key,text}]} ]}
    """
    paras = re.split(r"</?(?:p[^>]*|div[^>]*|h[1-6][^>]*)>", raw)
    def cp(s):
        s = re.sub(r"<[^>]+>", "", s)
        s = html.unescape(s)
        s = s.replace("\xa0", " ")
        s = re.sub(r"\s+", " ", s).strip()
        return s
    lines = [cp(p) for p in paras]
    lines = [l for l in lines if l]
    # Schedule 1 body: line 5487 (Note: See section 14.) .. 5822 (end of APP13)
    body = lines[5487:5823]
    # principle heading
    head_re = re.compile(r"^(\d{1,2}) Australian Privacy Principle \1—(.+)$")
    # sub-clause like "11.1" or "12.4"
    clause_re = re.compile(r"^(\d{1,2}\.\d+)\s+(.*)$")
    # sub-item like "(a)", "(i)" — remainder continuation
    item_re = re.compile(r"^\((?:[a-z]+|\d+)\)(.*)$")

    principles = []
    cur = None
    section_title = None  # any non-clause heading inside a principle
    for l in body:
        hm = head_re.match(l)
        if hm:
            if cur is not None:
                principles.append(cur)
            cur = {"number": hm.group(1), "title": hm.group(2),
                   "sections": [], "clauses": []}
            continue
        if cur is None:
            continue
        cm = clause_re.match(l)
        if cm:
            cur["clauses"].append(
                {"clause": cm.group(1), "text": cm.group(2)})
            continue
        # heading within principle (e.g. "Compliance with the Australian Privacy Principles etc.")
        if not re.match(r"^\((?:[a-z]+|\d+)\)", l) and l and l[0].isupper() and len(l) < 90:
            cur["sections"].append(l)
    if cur is not None:
        principles.append(cur)
    return principles


def merge_adm(principles):
    """Inject APP 1.7-1.9 from the ADM pin into principle 1 (after 1.6)."""
    raw = io.open(ADM, encoding="utf-8").read()
    adm = json.loads(raw)
    for p in principles:
        if p["number"] == "1":
            i6 = max(i for i, c in enumerate(p["clauses"]) if c["clause"] == "1.6")
            newclauses = [{"clause": c["clause"], "text": c["text"], "_adm": True}
                          for c in adm["clauses"]]
            p["clauses"] = p["clauses"][:i6 + 1] + newclauses + p["clauses"][i6 + 1:]
            break
    return principles


def _part(base, name, text):
    return {"id": base, "name": name, "prose": text}


def build() -> str:
    raw = io.open(XHTML, encoding="utf-8").read()
    principles = parse_schedule1(raw)
    principles = merge_adm(principles)
    assert len(principles) == 13, f"expected 13 APPs, got {len(principles)}"

    # ---- deterministic hashes & uuids ----
    h = hashlib.sha256()
    for fn in sorted(os.listdir(SRC)):
        p = os.path.join(SRC, fn)
        if os.path.isfile(p):
            h.update(os.path.basename(p).encode())
            h.update(io.open(p, "rb").read())
    srch = h.hexdigest()
    d = hashlib.sha256(srch.encode()).hexdigest()
    cat_uuid = f"{d[0:8]}-{d[8:12]}-4{d[12:15]}-8{d[15:18]}-{d[20:32]}"
    r1 = f"{d[0:8]}-{d[8:12]}-4{d[12:15]}-8{d[15:18]}-{d[20:31]}1"
    r2 = f"{d[0:8]}-{d[8:12]}-4{d[12:15]}-8{d[15:18]}-{d[20:31]}2"

    groups = []
    for part_id, part_title, nums in PARTS:
        part_children = []
        for p in principles:
            if p["number"] not in nums:
                continue
            controls = []
            for c in p["clauses"]:
                cid = f"app-{c['clause'].replace('.', '-')}"
                parts = [_part(f"{cid}-statement", "statement", c["text"])]
                ctrl = {
                    "id": cid,
                    "class": "obligation",
                    "title": f"APP {c['clause']}",
                    "parts": parts,
                    "props": [
                        {"name": "status", "value": "unofficial"},
                        {"name": "source", "value": "official-text"},
                        {"name": "maintainer", "value": "analyst-maintained"},
                        {"name": "statutory-citation",
                         "value": f"Privacy Act 1988 (Cth), Schedule 1, clause {c['clause']}"},
                        {"name": "commenced-by", "value":
                            "POLA Act 2024 (C2024A00128), effective 10 Dec 2026" if c.get("_adm")
                            else "Privacy Amendment (Enhancing Privacy Protection) Act 2012, effective 12 Mar 2014"},
                    ],
                }
                controls.append(ctrl)
            part_children.append({
                "id": f"app-g-{p['number']}",
                "title": f"Australian Privacy Principle {p['number']} — {p['title']}",
                "controls": controls,
            })
        groups.append({"id": part_id, "title": part_title, "groups": part_children})

    metadata = {
        "title": ("Privacy Act 1988, Schedule 1 — Australian Privacy Principles "
                  "(verbatim statutory text; official-text-based, analyst-curated OSCAL catalogue)"),
        "published": "2014-03-12T00:00:00Z",
        "last-modified": "2026-12-11T00:00:00Z",
        "version": "1.0.0",
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": "unofficial"},
            {"name": "maintainer", "value": "analyst-maintained"},
            {"name": "source", "value": "official-text"},
            {"name": "licence",
             "value": "Australian legislation is not subject to copyright (s.182A Copyright Act 1968); statements reproduce the verbatim statutory text of Schedule 1. OSCAL rendering is analyst-curated (official-text-based), not an independent copyright claim."},
            {"name": "legislation-id", "value": "C2026C00227"},
            {"name": "compilation-no", "value": "104"},
            {"name": "compilation-date", "value": "2026-06-04"},
            {"name": "copyright-note",
             "value": "Australian legislation is not subject to copyright (s.182A Copyright Act 1968). Statements are the VERBATIM text of Schedule 1 as in force 4 June 2026, plus APP 1.7-1.9 commenced 10 Dec 2026."},
            {"name": "reform-delta",
             "value": "Version-strict: pinned to consolidated compilation C2026C00227 (4 Jun 2026) + the commenced APP 1.7-1.9 ADM additions. Tranche-2 reform (Privacy Amendment (Personal Data Protection) Bill 2026) is only an exposure draft (not law) and is NOT reflected. Review on any new compilation/enactment."},
            {"name": "verified-at", "value": "2026-12-11"},
            {"name": "provenance",
             "value": f"Official-text-based analyst-curated OSCAL catalogue of Privacy Act 1988 Schedule 1 APPs. Statements reproduce the statutory text verbatim from {CANONICAL} (Compilation No. 104, compilation date 4 Jun 2026); APP 1.7-1.9 appended from the POLA Act 2024 (commenced 10 Dec 2026). For the authoritative in-force text always consult the FRL 'latest' compilation."},
            {"name": "benchmark-sources-hash", "value": srch},
        ],
        "links": [
            {"href": CANONICAL, "rel": "source"},
            {"href": LEG_URL, "rel": "canonical"},
            {"href": "https://www.oaic.gov.au/privacy/australian-privacy-principles", "rel": "guidance"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    doc = {
        "catalog": {
            "uuid": cat_uuid,
            "metadata": metadata,
            "groups": groups,
            "back-matter": {
                "resources": [
                    {"uuid": r1, "title": "Privacy Act 1988 — consolidated compilation (FRL)",
                     "rlinks": [{"href": CANONICAL, "media-type": "text/html"}]},
                    {"uuid": r2, "title": "OAIC — Australian Privacy Principles (guidance)",
                     "rlinks": [{"href": "https://www.oaic.gov.au/privacy/australian-privacy-principles",
                                 "media-type": "text/html"}]},
                ]
            },
        }
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def count_controls(groups):
    n = 0
    for g in groups:
        n += len(g.get("controls", []))
        n += count_controls(g.get("groups", []))
    return n


def main() -> int:
    want = build()
    if "--check" in sys.argv:
        try:
            have = io.open(OUT, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print("OK: privacy-act catalog matches vendored statutory source."
              if ok else
              "ERROR: privacy-act catalog is stale. Run: python scripts/generate-privacy-act-catalog.py")
        return 0 if ok else 1
    io.open(OUT, "w", encoding="utf-8").write(want)
    print("Wrote oscal/privacy-act.catalog.oscal.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())