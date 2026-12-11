#!/usr/bin/env python3
"""M-932 record (derivation): the arithmetic and lookups of Camestros Felapton's six posts "Reading Vox Day So You
Don't Have To 2026" [1]-[6] (CF-1..6, 2026-01-24 to 2026-01-31, on the first edition of Probability Zero) and of the
comments that carry maths, that the library did not hold.

Object: docs/research/math/objects.yaml M-932 (identity, derivation). Source map docs/research/math/sources/camestros-cf.md
(cf<k>@p<n> = paragraph n of part k's body as served, the quote file's numbering; cf<k>c#<id> = a WordPress comment).
Held copies: sources/raw/cf-2026-12-03/ (curl, read-only, fetched 2026-12-03 for D-41 item 10, part 2).
Cross-relays read from held copies: McCarthy MC-1 (sources/raw/mccarthy-mc1-2026-11-26/text.txt), GG-1's transcript
(sources/raw/gg-1-2026-11-26/transcript.txt), the Tree of Woe feed (sources/raw/refresh-2026-11-08/sub-treeofwoe/
feed.xml), and quotes-day Q06 (Day's blog 2026-02-04).
Already settled elsewhere and only loaded here, not recomputed: 450,000 / 1,600 = 281.25 (M-001); (1/20,000)^(2e7) =
10^-86,020,600 (M-703); two lineages 10^-172,041,200 (M-914); 20e6 / 281.25 = 71,111 (M-928); 20e6 and 15e6 per
lineage (M-008).
The record asserts every number the D-41 item-10 Camestros review page states that is not in an earlier record:
- the fetches: sizes and sha256 of the six pages, none equal to the bib row's combined hash; post bodies 1,769,
  2,534, 2,301, 1,483, 1,240 and 1,643 words (footnotes included); comment ids 73, 22, 30, 114, 60, 37, one page each; the fourteen quotes on file (CA-01..CA-14) are exact substrings of the paragraph the
  quote file names; every quote in the source map is an exact substring of its locator (after whitespace
  normalisation);
- cross-relays: CA-01's five terms are Q06's five terms; cf4@p6 is word for word in McCarthy's MC-1; GG-1 reads the
  "fastest rate of mutational fixation ever observed" frame with 1,400; the Tree of Woe interviewer quotes "holistic
  probability mind" from "the book";
- Camestros's arithmetic: 3 x 5 x 2 = 30 = 3 / (0.2 x 0.5); 15,000 / 35 = 428.57 (printed "1500÷35≈429"), 15,000 / 34 =
  441.18, 1,500 / 35 = 42.86; 450,000 / 429 = 1,048.95, / 428.57 = 1,050.0, / 428 = 1,051.4 (printed 1051), at 34
  1,020.0, 1,051 / 281.25 = 3.74; 20,000 / 20 = 1,000, / 10 = 2,000, / 1,600 = 12.5, / 100 = 200; 1/45; 1/200 = 0.5%;
  7e9 against 8.2e9 (-14.6%);
- relayed shapes: e^(0.1 x 100) = 22,026 (5% -> 99.91%); the ancestral-polymorphism cut 20e6 x (1 - 0.156) / 281.25 =
  60,018-fold; 20e6 / 15e6 = 1.333; the wind identity 0.5/(v+w) + 0.5/(v-w) = v/(v^2-w^2) (1.333 at v = 1, w = 0.5);
  Ayala's 10^1098.0 and 26^750 = 10^1061.2.
Run: research/.venv/bin/python -I docs/research/math/records/M-932.py [--write]
Without --write it checks that M-932.json is current; --write saves it. If a held copy is missing, the checks that
need it are skipped and the summary line says so; the arithmetic still runs.
"""
import hashlib, html, json, math, pathlib, re, sys
from html.parser import HTMLParser

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-12-03"
MAP = "docs/research/math/sources/camestros-cf.md"
HELD = ROOT / "sources/raw/cf-2026-12-03"
MC1 = ROOT / "sources/raw/mccarthy-mc1-2026-11-26/text.txt"
GG1 = ROOT / "sources/raw/gg-1-2026-11-26/transcript.txt"
TOW = ROOT / "sources/raw/refresh-2026-11-08/sub-treeofwoe/feed.xml"
QC = ROOT / "docs/research/sources/quotes-critics.md"
QD = ROOT / "docs/research/sources/quotes-day.md"
SHA = {"cf1.html": ("3e815b105390ab5ffcf136af9d5558ce6a0df3c359ea02c7fc024454aca72e93", 368_820),
       "cf2.html": ("5013dc0a1453f921624b2cadd690fe056458d6a3060cee76a8aff77732b82646", 238_715),
       "cf3.html": ("8f69552b17b61f69fe08095c4c91d91f5eb3254a89aece5f30defb48cba12b68", 264_805),
       "cf4.html": ("ddad42a6f4e97097749547438e399bd418022d27b878ebc1542a141c42b4299d", 489_737),
       "cf5.html": ("11dadbfd85d9922a81a4a79586f4701b856e78a00ccd38471618268427a8e40d", 335_396),
       "cf6.html": ("1d9c0e8c6a05b66cfbd1faf8ca1867a20fb767fdb57d8a60bcb8348000db8aa9", 278_265)}
SHA_BIB = "3817c19378d4abab76e6915fb07e961d34e736407a0f1e7fb09d35659d7fb6ee"     # one hash over eight older files
N_COMMENTS = {1: 73, 2: 22, 3: 30, 4: 114, 5: 60, 6: 37}
CA_PART = {"CA-01": 2, "CA-02": 2, "CA-03": 2, "CA-04": 2, "CA-05": 2, "CA-06": 3, "CA-07": 3, "CA-08": 3,
           "CA-09": 4, "CA-10": 5, "CA-11": 5, "CA-12": 5, "CA-13": 1, "CA-14": 5}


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
    """Paragraphs of the post body (div.entry-content): p, li, blockquote, headings, table rows."""

    BREAK = ("p", "li", "blockquote", "h2", "h3", "h4", "tr")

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
            if t in self.BREAK or t == "br":
                self.flush()

    def handle_startendtag(self, t, a):
        if self.on and t == "img":
            self.cur += "[IMG]"

    def handle_endtag(self, t):
        if self.on:
            if t in self.BREAK:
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


def post(k):
    p = Body()
    p.feed((HELD / f"cf{k}.html").read_text(encoding="utf-8"))
    return p.paras[:p.paras.index("Share this:")] if "Share this:" in p.paras else p.paras


def comments(k):
    t = (HELD / f"cf{k}.html").read_text(encoding="utf-8")
    ids = [(m.start(), m.group(1)) for m in re.finditer(r'id="comment-(\d+)"', t)]
    out = {}
    for i, (pos, cid) in enumerate(ids):
        if cid in out:
            continue
        seg = t[pos:ids[i + 1][0] if i + 1 < len(ids) else len(t)]
        c = re.search(r'comment-content[^>]*>(.*?)</div>', seg, re.S)
        out[cid] = " ".join(html.unescape(re.sub("<[^>]+>", " ", c.group(1))).split()) if c else ""
    return out


def text_of(p):
    t = p.read_text(encoding="utf-8", errors="replace")
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", html.unescape(t))).split())


HAVE = all((HELD / f).exists() for f in SHA)
POSTS = COMS = None
if HAVE:
    for f, (h, n) in SHA.items():
        assert sha(HELD / f) == h and (HELD / f).stat().st_size == n, f
        assert h != SHA_BIB, f
        assert "comment-page-2" not in (HELD / f).read_text(encoding="utf-8"), f
    POSTS = {k: post(k) for k in range(1, 7)}
    COMS = {k: comments(k) for k in range(1, 7)}
    assert {k: len(v) for k, v in COMS.items()} == N_COMMENTS, {k: len(v) for k, v in COMS.items()}
    assert {k: len(v) for k, v in POSTS.items()} == {1: 35, 2: 55, 3: 45, 4: 35, 5: 26, 6: 33}
    WORDS = {k: sum(len(x.split()) for x in v) for k, v in POSTS.items()}
    assert WORDS == {1: 1769, 2: 2534, 3: 2301, 4: 1483, 5: 1240, 6: 1643}, WORDS
    assert "[ETA: my error–it is also defined in Chapter 13]" in POSTS[2][31]                      # CA-03's SC
    assert "There are 2 supplementary numbers" in POSTS[4][30]                                    # Lotto: 1 to 45

# ---- the quotes on file -----------------------------------------------------------------------------------------
qc = QC.read_text(encoding="utf-8")
on_file = {}
for qid, k in CA_PART.items():
    m = re.search(r"- \*\*" + qid + r"\*\* \| para (\d+) \|[^\n]*\n  > \"(.*)\"", qc)
    assert m, qid
    on_file[qid] = (k, int(m.group(1)), m.group(2))
    if POSTS:
        assert norm(m.group(2)) in norm(POSTS[k][int(m.group(1)) - 1]), (qid, POSTS[k][int(m.group(1)) - 1][:60])

# ---- every quote in the source map ------------------------------------------------------------------------------
rows = [l for l in (ROOT / MAP).read_text(encoding="utf-8").split("\n") if re.match(r"^\| cf\d", l)]
n_post = n_com = 0
qids_in_map = set()
for r in rows:
    cells = [c.strip() for c in r.strip().strip("|").split(" | ")]
    assert len(cells) == 8, (cells[0], len(cells))
    loc = cells[0]
    m = re.match(r'^"(.*)"(?: \((CA-\d\d)\))?$', cells[2])
    assert m, (loc, cells[2][:60])
    q, qid = m.group(1), m.group(2)
    if qid:
        qids_in_map.add(qid)
        k, n, text = on_file[qid]
        assert norm(q) == norm(text) and loc == f"cf{k}@p{n}", qid
    if not HAVE:
        continue
    k = int(loc[2])
    if "@p" in loc:
        n = int(loc.split("@p")[1])
        assert norm(q) in norm(POSTS[k][n - 1]), (loc, q[:60])
        n_post += 1
    else:
        cid = loc.split("#")[1]
        assert norm(q) in norm(COMS[k][cid]), (loc, q[:60])
        n_com += 1
assert qids_in_map == set(CA_PART), set(CA_PART) - qids_in_map
n_rows = len(rows)
n_comment_rows = sum(1 for r in rows if "c#" in r.split(" | ")[0])
assert n_comment_rows == 13, n_comment_rows

# ---- cross-relays -----------------------------------------------------------------------------------------------
qd = QD.read_text(encoding="utf-8")
q06 = re.search(r"### Q06 .*?\n- quote: \"(.*?)\"\n", qd, re.S).group(1).lower()
for term in ("maximum achievable fixations", "divergence time", "generation length", "selective turnover coefficient",
             "generations per fixation", "(t_div × d) / (g_len × g_f)"):
    assert term in q06, term
dar = norm("For the human lineage, the probability of 20 million independent fixation events each succeeding with "
           "probability 1 in 20,000 is: (1/20,000)20,000,000 = 10−86,000,000")
mc1_match = gg1_match = tow_match = None
if MC1.exists():
    mc1_match = dar in norm(text_of(MC1))
    assert mc1_match
    assert "10−86,000,000 ⋅ 10−86,000,000 = 10−172,000,000" in text_of(MC1)
if GG1.exists():
    g = " ".join(GG1.read_text(encoding="utf-8").split())
    gg1_match = ("The fastest rate of mutational fixation ever observed in any organism under any conditions comes from "
                 "a 2009 study of E. coli bacteria published in nature, 1,400 generations per fixed mutation") in g
    assert gg1_match
if TOW.exists():
    tow_match = "in the book you describe that as your “holistic probability mind”" in text_of(TOW)
    assert tow_match

# ---- arithmetic -------------------------------------------------------------------------------------------------
assert 3 * 5 * 2 == 30
near(3 / (0.2 * 0.5), 30, 1e-9)
g35, g34, g1500 = 15_000 / 35, 15_000 / 34, 1_500 / 35
near(g35, 428.571, 0.001); near(g34, 441.176, 0.001); near(g1500, 42.857, 0.001)
assert round(g35) == 429
N_GEN = 9e6 / 20
assert N_GEN == val("M-001", "2019", "N_gen") == 450_000
f429, f35, f428, f34 = N_GEN / 429, N_GEN / g35, N_GEN / 428, N_GEN / g34
near(f429, 1048.95, 0.01); near(f35, 1050.0, 1e-6); near(f428, 1051.40, 0.01); near(f34, 1020.0, 1e-6)
assert round(f428) == 1051 and round(f429) != 1051 and round(f35) != 1051
F1 = val("M-001", "2019", "F_max")
assert F1 == 281.25 and round(F1) == 281
ratio_1051 = 1051 / F1
near(ratio_1051, 3.737, 0.001)
lte = {"20": 20_000 / 20, "10": 20_000 / 10, "1600": 20_000 / 1_600, "100": 20_000 / 100}
assert lte == {"20": 1000, "10": 2000, "1600": 12.5, "100": 200}
lotto = 1 / 45
near(lotto, 0.02222, 1e-5)
khan = 1 / 200
assert khan == 0.005
pop = 7e9 / 8.2e9 - 1
near(pop, -0.1463, 0.0001)
odds_gain = math.exp(0.1 * 100)
near(odds_gain, 22026.47, 0.01)
o200 = 0.05 / 0.95
p300 = o200 * odds_gain / (1 + o200 * odds_gain)
near(p300, 0.99914, 0.00001)
anc = 0.156                                              # A3c (R4 GAP-07c): human-derived divergent SNVs still polymorphic
short_anc = 20e6 * (1 - anc) / F1
near(short_anc, 60_017.8, 0.1)
assert val("M-928", "mixed_2019_shortfall") == 71_111 and round(20e6 / F1) == 71_111
req = val("M-008", "required_2025_per_lineage") / (val("M-008", "required_2019_total") / 2)
near(req, 1.3333, 0.0001)
v, w = 1.0, 0.5
wind = 0.5 / (v + w) + 0.5 / (v - w)
near(wind, v / (v * v - w * w), 1e-12); near(wind, 1.3333, 0.0001)
ayala = math.log10(5e9) + math.log10(2.5e11) + 1061 + math.log10(8e15)
near(ayala, 1098.0, 0.05)
letters = 750 * math.log10(26)
near(letters, 1061.2, 0.05)
near(val("M-703", "log10_P", "Darwillion_(1/20000)^2e7"), -86_020_599.9, 0.1)
assert val("M-914", "day_text", "log10_two_lineages") == -172_041_200


def _same(saved, fresh):
    """Equal, except that a fresh None/False (a value only computable with the held raw text) stands in for the saved one."""
    if fresh is None or (fresh is False and saved is True):
        return True
    if isinstance(fresh, dict):
        return isinstance(saved, dict) and saved.keys() == fresh.keys() and all(_same(saved[k], fresh[k]) for k in fresh)
    if isinstance(fresh, list):
        return isinstance(saved, list) and len(saved) == len(fresh) and all(_same(s, f) for s, f in zip(saved, fresh))
    return saved == fresh


def finish(rec):
    rec = {"id": HERE.stem, "date": DATE, "script": f"docs/research/math/records/{HERE.name}",
           "script_sha256": hashlib.sha256(HERE.read_bytes()).hexdigest(), **rec}
    out = json.dumps(rec, indent=2, ensure_ascii=False) + "\n"
    js = HERE.with_suffix(".json")
    if "--write" in sys.argv:
        js.write_text(out, encoding="utf-8")
    elif js.exists():
        saved = js.read_text(encoding="utf-8")
        if saved != out and (not HAVE or None in (mc1_match, gg1_match, tow_match)):
            # raw files not held on this host: compare everything except the raw-dependent values (script hash included)
            assert _same(json.loads(saved), rec), f"{js.name} is stale; rerun with --write"
            print(f"{HERE.stem}: skip (raw not held): saved json compared except the raw-dependent values")
        else:
            assert saved == out, f"{js.name} is stale; rerun with --write"
    held = "" if HAVE and None not in (mc1_match, gg1_match, tow_match) else "; a held copy is missing"
    print(f"{HERE.stem}: all asserts pass ({n_rows} map rows; checked against the fetch: {n_post} post, {n_com} "
          f"comment rows; 14 quotes on file{held})")


finish({
    "object": "M-932",
    "inputs": [
        {"name": "fetches", "value": {f: {"sha256": h, "bytes": n} for f, (h, n) in SHA.items()},
         "cite": "sources/raw/cf-2026-12-03/ (read-only curl, 2026-12-03); bib-critics CF-1..6"},
        {"name": "first-edition introduction", "value": {"t_div_y": 9e6, "g_len_y": 20, "d": 1, "G_f": 1600,
                                                         "required": 20e6}, "cite": "cf2@p37-p42 (relay); M-001"},
        {"name": "Camestros LTEE recount", "value": {"mutations": 35, "quoted_thirty_four": 34, "generations": 15000,
                                                     "printed": "1500÷35≈429", "printed_F": 1051},
         "cite": "cf3@p26, cf3@p28 (CA-06)"},
        {"name": "Wikipedia LTEE relay", "value": {"beneficial": [10, 20], "total_below": 100, "generations": 20000},
         "cite": "cf3@p30, cf3@p32"},
        {"name": "sweep relay", "value": {"s": 0.1, "from_gen": 200, "to_gen": 300}, "cite": "cf3@p36"},
        {"name": "world population", "value": {"camestros": 7e9, "day_rrme_2025": 8.2e9},
         "cite": "cf2@p47; claim B3c via M-210"},
        {"name": "ancestral polymorphism share", "value": anc, "cite": "claim A3c (R4 GAP-07c)"},
        {"name": "Ayala", "value": {"people": 5e9, "paragraphs": 2.5e11, "log10_combinations": 1061,
                                    "minutes": 8e15, "printed": "10⁻¹⁰⁹⁸"}, "cite": "cf4c#105875"},
    ],
    "values": {
        "fetch": {"words": {"[1]": 1769, "[2]": 2534, "[3]": 2301, "[4]": 1483, "[5]": 1240, "[6]": 1643},
                  "comments": {f"[{k}]": n for k, n in N_COMMENTS.items()}, "hash_equals_bib": False,
                  "quotes_on_file_exact": sorted(CA_PART), "map_rows": n_rows, "comment_rows": n_comment_rows},
        "cross_relays": {"CA-01_terms_match_Q06": True, "darwillion_matches_MC-1": mc1_match,
                         "GG-1_frame_with_1400": gg1_match, "tree_of_woe_quotes_holistic": tow_match},
        "batch_analogy": {"product": 30, "reciprocal": 30.0},
        "ca06": {"15000_over_35": round(g35, 2), "15000_over_34": round(g34, 2), "1500_over_35": round(g1500, 2),
                 "F_at_429": round(f429, 2), "F_at_428.57": round(f35, 2), "F_at_428": round(f428, 2),
                 "F_at_34": round(f34, 2), "printed_1051_reproduces_at": 428, "over_281.25": round(ratio_1051, 3)},
        "ltee_relay": lte,
        "lotto_first_ball": round(lotto, 5),
        "khan_share": khan,
        "population_7e9_vs_8.2e9": round(pop, 4),
        "sweep": {"odds_gain_100_gen": round(odds_gain, 2), "p_at_300_from_5pct": round(p300, 5)},
        "ancestral_cut_shortfall": round(short_anc, 1),
        "required_2025_over_2019": round(req, 4),
        "wind": {"v1_w0.5": round(wind, 4), "identity": "0.5/(v+w) + 0.5/(v-w) = v/(v^2 - w^2) > 1/v"},
        "ayala": {"log10_denominator": round(ayala, 2), "log10_26_pow_750": round(letters, 2)},
        "loaded": {"M-001": {"F_max_1e": F1, "N_gen": N_GEN}, "M-703": {"log10_darwillion": -86_020_599.9},
                   "M-914": {"log10_two_lineages": -172_041_200}, "M-928": {"shortfall": 71_111}},
    },
    "positions": {
        "day": {"reading": "The series grants the first edition's arithmetic (CA-02) and that G_f is an average (CA-10); "
                           "its own recount (CA-06) carries three slips and compares a sweep's duration with a mean "
                           "spacing; independence and 1/(2N) are standard",
                "holds": "281.25 and 10^-86,020,600 reproduce; ancestral polymorphism at 15.6% leaves a 60,018-fold gap"},
        "critic": {"reading": "1,600 is an average called a maximum and is moved from bacteria to apes without a factor; "
                              "the Darwillion prices a named list, not the event that happened",
                   "holds": "on the relayed LTEE counts 1,600 sits inside 1,000-2,000 and all-cause spacing can be "
                            "as short as 200; Ayala's 10^-1098 parody reproduces"},
    },
    "notes": "CF-1..6 re-fetched 2026-12-03; no hash equals the bib row's combined hash (eight older files not on disk); "
             "the fourteen quotes on file match the bodies exactly. The book (first edition) is not held, so every "
             "Day passage is a relay (rule U); CA-01 and the Darwillion passage match independent held texts "
             "(Q06; McCarthy MC-1). Barrick 2009, Wikipedia, Tenaillon 2016 and the Google Books passage were not "
             "fetched; their numbers are scored on the relayed values only.",
})
