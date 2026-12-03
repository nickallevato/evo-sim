#!/usr/bin/env python3
"""M-931 record (derivation): the arithmetic and lookups of P.Z. Myers's three Pharyngula posts on MITTENS 3.0
(PM-1 2026-10-02, PM-2 2026-10-03, PM-3 2026-10-04) and their comments that the library did not hold.

Object: docs/research/math/objects.yaml M-931 (identity, derivation). Source map docs/research/math/sources/myers-pm.md
(pm<k>@p<n> = paragraph n of post k as served, the opening image counted as paragraph 1; pm<k>c#<id> = a WordPress
comment). Held copies: sources/raw/pm-2026-12-03/ (curl, read-only, fetched 2026-12-03 for D-41 item 10, part 1).
MITTENS 3.0 is read from check VID-01's sha256-matched copy of Z23003785, sources/raw/vid01-score-2026-10-13/
(main.pdf 22bb4ef8..., main.txt); the Dembski interview from bib DM-1b, sources/raw/qm03-dembski-2026-10-14/.
Already settled elsewhere and only loaded here, not recomputed: 252,000 / 1,322 = 190.62 and 1,075,438 (M-901); the
SNV-only 17.5M / 191 = 91,623 (M-008); 3.0 has 11 references (M-929); s8.2's 4-13 drift fixations (M-916).
The record asserts every number the D-41 item-10 Myers review page states that is not in an earlier record:
- the fetches: sizes and sha256 of the three pages, all different from the bib rows; post bodies 1,686, 172 and 185
  words; comments 30, 8 and 33, one page each; the seven quotes on file (PZ-01..PZ-06, TI-02) are exact substrings of
  the paragraph the quote file names; every quote in the source map is an exact substring of its locator (after
  whitespace normalisation), and every "Myers (relaying Vox Day)" row of PM-1 is also in the interview or in 3.0;
- 3.0's reference list: 11 entries = 6 LTEE-population papers + Gerrish & Lenski 1998 + 2 ape-genome papers + 2 by
  Day V and Athos C, so Myers's 11 / 7 / 2 / 2 (PZ-03, pm1@p23) reproduce with Gerrish & Lenski counted as LTEE;
- the interview: 68 distinct questions (the page holds each twice); at least seven of them are on MITTENS's maths,
  including "evolution is not a serial search" (pm1@p6 says Dembski does not "dig into the mathematics");
- imback (pm1c#2313304): 2.1e9 s / 3e13 cells = 7.0e-5 s (the stated 0.00007), 2.1e9 s = 66.5 years;
- zetopan (pm1c#2313318): 100 / (2 x 38.4) = 1.30;
- PM-2: GG-1's 3:30:28 = 3.508 h ("3½ hour"); PM-3: 2026 - 1859 = 167.
Run: research/.venv/bin/python -I docs/research/math/records/M-931.py [--write]
Without --write it checks that M-931.json is current; --write saves it. If a held copy is missing, the checks that
need it are skipped and the summary line says so; the arithmetic still runs.
"""
import hashlib, html, json, pathlib, re, sys
from html.parser import HTMLParser

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-12-03"
MAP = "docs/research/math/sources/myers-pm.md"
HELD = ROOT / "sources/raw/pm-2026-12-03"
M30 = ROOT / "sources/raw/vid01-score-2026-10-13"
DM1 = ROOT / "sources/raw/qm03-dembski-2026-10-14/dembski-interview.html"
QC = ROOT / "docs/research/sources/quotes-critics.md"
SHA = {"pm1.html": ("b4f3aef776cfeef03c58e531b383c8d69f164dfac9fc98ea38bce6b08b05e5e5", 127_938),
       "pm2.html": ("9851c6251db98d1a132500271bfc25bc4c3ceb770249711a7c02bd7c84dc4be3", 82_643),
       "pm3.html": ("55b04545c75da857660543c472d0923e0453c3dcf17c62c562d300edb53223ee", 128_356)}
SHA_BIB = {"pm1.html": "456fdcd9f87ce6135c1e9e08c04a6fd4341b1b050ee5e1849b89134d4c5c9089",
           "pm2.html": "43fd2696e5295bf2a4e469aa378b8e088574f42cbf6cbdebee31984c788fc749",
           "pm3.html": "10366af4018a335c9d24c6dc9914059c54fe6ea545fafa2bcc131de866099256"}
SHA30 = "22bb4ef8eae7d5c4756987e5418bf26d795ac65e58f36072c393735bdf7a37b2"
SHA_DM1 = "d84dc78b2efb90e601ec18826563e258b85db1d8d59481bd58804c52aa4c15a0"


def norm(s):
    s = s.replace("...", "…")
    s = " ".join(s.split())
    return re.sub(r" ([,.;:])", r"\1", s)


def near(x, y, tol):
    assert abs(x - y) <= tol, (x, y)


def val(m, *path):
    v = json.loads((REC / f"{m}.json").read_text(encoding="utf-8"))["values"]
    for p in path:
        v = v[p]
    return v


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


class Body(HTMLParser):
    """Paragraphs of the post body (div.entry-content), an image-only paragraph counted as one."""

    def __init__(self):
        super().__init__()
        self.on, self.depth, self.cur, self.paras = False, 0, "", []

    def handle_starttag(self, t, a):
        a = dict(a)
        if not self.on and t == "div" and "entry-content" in (a.get("class") or ""):
            self.on, self.depth = True, 1
            return
        if self.on:
            if t == "div":
                self.depth += 1
            if t in ("p", "li", "blockquote", "h2", "h3", "br"):
                self.flush()

    def handle_startendtag(self, t, a):
        if self.on and t == "img":
            self.cur += "[IMG]"

    def handle_endtag(self, t):
        if self.on:
            if t in ("p", "li", "h2", "h3", "blockquote"):
                self.flush()
            if t == "div":
                self.depth -= 1
                if self.depth == 0:
                    self.flush()
                    self.on = False

    def handle_data(self, d):
        if self.on:
            self.cur += d

    def flush(self):
        if self.cur.strip():
            self.paras.append(" ".join(self.cur.split()))
        self.cur = ""


def post(name):
    p = Body()
    p.feed((HELD / name).read_text(encoding="utf-8"))
    paras = p.paras[:p.paras.index("Share this:")]
    if name == "pm3.html":                                   # the image and its caption are one paragraph
        paras = [paras[0] + " " + paras[1]] + paras[2:]
    return paras


def comments(name):
    t = (HELD / name).read_text(encoding="utf-8")
    ids = [(m.start(), m.group(1)) for m in re.finditer(r'id="comment-(\d+)"', t)]
    out = {}
    for i, (pos, cid) in enumerate(ids):
        seg = t[pos:ids[i + 1][0] if i + 1 < len(ids) else len(t)]
        a = re.search(r'itemprop="name">(.*?)</span>', seg, re.S)
        c = re.search(r'comment-content[^>]*>(.*?)</div>', seg, re.S)
        out[cid] = (html.unescape(re.sub("<[^>]+>", "", a.group(1))).strip() if a else "",
                    " ".join(html.unescape(re.sub("<[^>]+>", " ", c.group(1))).split()))
    return out


HAVE = all((HELD / f).exists() for f in SHA)
POSTS = COMS = None
if HAVE:
    for f, (h, n) in SHA.items():
        assert sha(HELD / f) == h and (HELD / f).stat().st_size == n, f
        assert h != SHA_BIB[f], f                            # re-served page: theme, sidebar, later comments
    POSTS = {k: post(f"pm{k}.html") for k in (1, 2, 3)}
    COMS = {k: comments(f"pm{k}.html") for k in (1, 2, 3)}
    words = {k: sum(len(p.split()) for p in v if p != "[IMG]") for k, v in POSTS.items()}
    words[3] -= len("[IMG]".split())                          # the caption paragraph carries the image marker
    assert words == {1: 1686, 2: 172, 3: 185}, words
    assert {k: len(v) for k, v in COMS.items()} == {1: 30, 2: 8, 3: 33}
    for k in (1, 2, 3):
        assert "comment-page-2" not in (HELD / f"pm{k}.html").read_text(encoding="utf-8")
    assert COMS[1]["2313387"][1].startswith("[…] is one thing that is going to wake him up")   # Day's pingback

M30_TEXT = DM1_TEXT = None
if (M30 / "main.pdf").exists():
    assert sha(M30 / "main.pdf") == SHA30
    M30_TEXT = (M30 / "main.txt").read_text(encoding="utf-8")
if DM1.exists():
    assert sha(DM1) == SHA_DM1
    DM1_TEXT = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", DM1.read_text(encoding="utf-8"))).split())

# ---- the quotes on file -----------------------------------------------------------------------------------------
QIDS = {"PZ-01": (1, 5), "PZ-02": (1, 3), "PZ-03": (1, 23), "TI-02": (1, 19), "PZ-04": (2, 1), "PZ-06": (2, 2),
        "PZ-05": (3, 2)}
qc = QC.read_text(encoding="utf-8")
on_file = {}
for qid, (k, n) in QIDS.items():
    m = re.search(r"- \*\*" + qid + r"\*\* \| para (\d+) \|[^\n]*\n  > \"(.*)\"", qc)
    assert m and int(m.group(1)) == n, qid
    on_file[qid] = m.group(2)
    if POSTS:
        assert norm(on_file[qid]) in norm(POSTS[k][n - 1]), (qid, POSTS[k][n - 1][:60])

# ---- every quote in the source map ------------------------------------------------------------------------------
rows = [l for l in (ROOT / MAP).read_text(encoding="utf-8").split("\n") if re.match(r"^\| pm\d", l)]
assert len(rows) == 50, len(rows)
n_post = n_com = n_dm1 = n_30 = 0
for r in rows:
    cells = [c.strip() for c in r.strip().strip("|").split(" | ")]
    loc, speaker = cells[0], cells[1]
    m = re.match(r'^"(.*)"(?: \(([A-Z]{2}-\d\d)\))?$', cells[2])
    assert m, (loc, cells[2][:60])
    q, qid = m.group(1), m.group(2)
    if qid:
        assert norm(q) == norm(on_file[qid]), qid
    if speaker == "Myers (relaying Vox Day)" and loc.startswith("pm1@"):
        if loc == "pm1@p4":
            if M30_TEXT is not None:
                assert norm(q) in norm(M30_TEXT), loc
                n_30 += 1
        elif DM1_TEXT is not None:
            assert norm(q) in norm(DM1_TEXT), loc
            n_dm1 += 1
    if not HAVE:
        continue
    k = int(loc[2])
    if "@p" in loc:
        n = int(loc.split("@p")[1])
        assert norm(q) in norm(POSTS[k][n - 1]), (loc, q[:60])
        n_post += 1
    else:
        cid = loc.split("#")[1]
        assert norm(q) in norm(COMS[k][cid][1]), (loc, q[:60])
        n_com += 1
n_mapped_comments = len({r.split(" | ")[0] for r in rows if "c#" in r.split(" | ")[0]})
assert n_mapped_comments == 8

# ---- 3.0's reference list (PZ-03) -------------------------------------------------------------------------------
REFS = [("Barrick JE, Yu DS, Yoon SH", 2009, "LTEE"), ("Blount ZD, Barrick JE, Davidson CJ, Lenski RE", 2012, "LTEE"),
        ("Chimpanzee Sequencing and Analysis Consortium", 2005, "ape"), ("Couce A, et al.", 2024, "LTEE"),
        ("Day V, Athos C. The Mathematical Impossibility", 2025, "Day"),
        ("Day V, Athos C. The Human-Derived Fixation Rate", 2025, "Day"),
        ("Gerrish PJ, Lenski RE", 1998, "LTEE-theory"),
        ("Good BH, McDonald MJ, Barrick JE, Lenski RE, Desai MM", 2017, "LTEE"),
        ("Lenski RE. Revisiting the Design", 2023, "LTEE"), ("Tenaillon O, Barrick JE, Ribeck N", 2016, "LTEE"),
        ("Yoo D, et al.", 2025, "ape")]
n_refs_text = None
if M30_TEXT is not None:
    sec = norm(M30_TEXT[M30_TEXT.rindex("\nReferences\n"):])
    n_refs_text = len(re.findall(r"\((?:19|20)\d\d\)\.", sec))
    assert n_refs_text == len(REFS) == 11
    for head, yr, _ in REFS:
        i = sec.find(head)
        assert i >= 0 and f"({yr})" in sec[i:i + 300], head
cat = {c: sum(1 for *_, x in REFS if x == c) for c in ("LTEE", "LTEE-theory", "ape", "Day")}
assert cat == {"LTEE": 6, "LTEE-theory": 1, "ape": 2, "Day": 2}
assert cat["LTEE"] + cat["LTEE-theory"] == 7 and sum(cat.values()) == 11
assert val("M-929", "lookups", "references") == 11

# ---- the interview's questions (pm1@p6) -------------------------------------------------------------------------
MATHS_Q = ["A critic may say that MITTENS tests a package of assumptions",
           "MITTENS depends on empirically determined numbers",
           "Neutral theory holds that the rate of neutral substitution",
           "A critic could accept the logic of using experimental evolution as a benchmark",
           "Population-genetic critics may also object that evolution is not a serial search",
           "Would you be willing to collaborate with a population geneticist",
           "Suppose a mathematically sophisticated evolutionary biologist accepts your calculations"]
n_q = None
if DM1_TEXT is not None:
    qs = re.findall(r"Bill: (.*?)(?= Vox: )", DM1_TEXT)
    unesc = lambda s: re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), s).replace('\\"', '"')
    distinct = list(dict.fromkeys(norm(unesc(q)) for q in qs))      # the page holds the text and a JSON copy
    n_q = len(distinct)
    assert len(qs) == 136 and n_q == 68, (len(qs), n_q)
    for s in MATHS_Q:
        assert sum(1 for q in distinct if q.startswith(s)) == 1, s
    assert "evolution is not a serial search: many variants arise in parallel" in DM1_TEXT
    assert "every single one of these mechanisms has already been incorporated into the core analysis" in DM1_TEXT
    assert "about 750 of the 20 effective criticisms" in DM1_TEXT                    # Day's own wording (pm1@p15)

# ---- arithmetic -------------------------------------------------------------------------------------------------
cell_t = 2.1e9 / 30e12
near(cell_t, 7.0e-5, 1e-12)
years = 2.1e9 / (365.25 * 86_400)
near(years, 66.54, 0.01)
per_person_30 = 2 * 38.4
zet = 100 / per_person_30
near(zet, 1.302, 0.001)
gg1_h = (3 * 3600 + 30 * 60 + 28) / 3600
near(gg1_h, 3.508, 0.001)
darwin = 2026 - 1859
assert darwin == 167
near(val("M-901", "F_max"), 252_000 / 1_322, 0.005)
assert val("M-901", "shortfall") == 1_075_438 and val("M-008", "shortfall_at_191") == 91_623.0


def finish(rec):
    rec = {"id": HERE.stem, "date": DATE, "script": f"docs/research/math/records/{HERE.name}",
           "script_sha256": hashlib.sha256(HERE.read_bytes()).hexdigest(), **rec}
    out = json.dumps(rec, indent=2, ensure_ascii=False) + "\n"
    js = HERE.with_suffix(".json")
    if "--write" in sys.argv:
        js.write_text(out, encoding="utf-8")
    elif js.exists():
        assert js.read_text(encoding="utf-8") == out, f"{js.name} is stale; rerun with --write"
    held = "" if HAVE and M30_TEXT is not None and DM1_TEXT is not None else "; a held copy is missing"
    print(f"{HERE.stem}: all asserts pass ({len(rows)} map rows; checked against the fetch: {n_post} post, {n_com} "
          f"comment rows; {n_dm1} interview relays, {n_30} 3.0 relays{held})")


finish({
    "object": "M-931",
    "inputs": [
        {"name": "fetches", "value": {f: {"sha256": h, "bytes": n} for f, (h, n) in SHA.items()},
         "cite": "sources/raw/pm-2026-12-03/ (read-only curl, 2026-12-03); bib-critics PM-1..PM-3"},
        {"name": "3.0 reference list", "value": [f"{h} ({y}): {c}" for h, y, c in REFS],
         "cite": "Z23003785 References (VID-01 copy, main.pdf 22bb4ef8...)"},
        {"name": "imback", "value": {"seconds": 2.1e9, "cells": 30e12, "stated": 0.00007}, "cite": "pm1c#2313304"},
        {"name": "zetopan per person", "value": 100, "cite": "pm1c#2313318"},
        {"name": "3.0 per genome", "value": 38.4, "cite": "3.0 s6.4; M-212, M-213"},
        {"name": "GG-1 runtime", "value": "3:30:28", "cite": "bib-critics GG-1"},
    ],
    "values": {
        "fetch": {"words": {"PM-1": 1686, "PM-2": 172, "PM-3": 185}, "comments": {"PM-1": 30, "PM-2": 8, "PM-3": 33},
                  "hash_equals_bib": False, "quotes_on_file_exact": sorted(QIDS), "map_rows": len(rows),
                  "comments_mapped": n_mapped_comments},
        "references": {"total": 11, "ltee_population": 6, "gerrish_lenski_1998": 1, "ltee_as_myers_counts": 7,
                       "ape_genome": 2, "day_self": 2, "myers_11_7_2_2_reproduce": True},
        "interview": {"distinct_questions": 68, "maths_questions_at_least": len(MATHS_Q),
                      "serial_question_asked": True, "day_750_of_20_wording": True},
        "imback": {"seconds_per_cell": cell_t, "reproduces_stated": True, "years": round(years, 2)},
        "zetopan": {"per_person_3_0": per_person_30, "ratio": round(zet, 3)},
        "gg1_hours": round(gg1_h, 3),
        "darwin_years": darwin,
        "loaded": {"M-901": {"F_max": 190.62, "shortfall": 1_075_438}, "M-008": {"shortfall_at_191": 91_623}},
    },
    "positions": {
        "day": {"reading": "3.0's G_f is an aggregate over overlapping sweeps (s8.1), so PM-1's serial description is a "
                           "misread; the interview Myers links asks the serial question and Day answers it",
                "holds": "at least seven of the interview's 68 questions are on the maths, one of them the serial objection; "
                         "imback's parody hits a serial division, which G_f is not"},
        "critic": {"reading": "PM-1's charge holds against 3.0 s8.2's drift count and Appendix A; the process points "
                              "(no peer review, a short reference list, AI drafting) are facts",
                   "holds": "11 references, 7 LTEE-related, 2 ape-genome and 2 by Day: exact; zetopan's 100 is within "
                            "1.3x of 3.0's own 76.8 per person"},
    },
    "notes": "PM-1..PM-3 re-fetched 2026-12-03; all three hashes differ from the bib rows (the pages are re-served), the "
             "seven quotes on file match the bodies exactly. Day's 'PZ on PZ' (bib-day B2026-10-03-pz-on-pz) is not "
             "held on the workstation or na-workhorse; PM-3's Day text is a relay (rule U). The PM-1 interview relays "
             "match DM-1b except for an italic tag's spacing and '...' against '…'.",
})
