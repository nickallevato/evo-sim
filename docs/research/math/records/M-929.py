#!/usr/bin/env python3
"""M-929 record (derivation): the arithmetic of Dumb-and-Dumber's post "New anti-evolution "paper" today from Vox Day"
(RE-1, r/DebateEvolution 1wss2wj, 2026-09-28, AI-assisted by the poster's own account) and its 103-comment thread that
the library did not hold.

Object: docs/research/math/objects.yaml M-929 (identity, derivation, variant_of M-503). Source map
docs/research/math/sources/reddit-re1.md (locators re1@L<n> = line n of the post's selftext as fetched 2026-12-03;
re1@<id> = a comment). Held copy: sources/raw/re1-2026-12-03/ (Arctic Shift, read-only). MITTENS 3.0 is read from check
VID-01's sha256-matched copy of Z23003785, sources/raw/vid01-score-2026-10-13/ (main.pdf 22bb4ef8..., main.txt).
Already settled elsewhere and only loaded here, not recomputed: 38.4 / 4.1e-4 = 93,658.5 (M-007); 9,676,800 =
38.4 x 252,000 (M-212); 17.5M / 9.68M = 1.808, 4Ne = 40,000-132,000, the empty-start counts 8,140,800 and 4,608,000, the
seven mutator counts and 1,359 / 893 (M-916); 35e6 + 1,140 + 187e6 = 222,001,140 (M-009); 3,840, 384, 0.68 and 0.021
(M-015); 252,000 / 27,600 = 9.13 (M-017); 3.0's 4-13 as 252,000 / 66,000 and / 20,000 (M-928); 1,408 gen per
beneficial fixation (M-927); the Yoo ancestral Ne 132,000-198,000 (M-917 inputs).
The record asserts every number the D-41 item-9 RE-1 review page states that is not in an earlier record:
- 3.0's non-mutator table (s4.1; five populations, 10K-60K): averages 12.6, 21.4, 33.4, 29.6, 36.8, 45.4; the post's
  "12.6, 8.8, 12.0, -3.8, 7.2 and 8.6" are their differences; marginal 794, 1,136, 833, 1,389, 1,163 gen/fix (s4.2);
  first to last -31.7%; halves 33.4 against 12.0 (2.78x), with Ara+5 left out (its 60K cell is past its last sample,
  M-503) 32.25 against 24.5 (1.32x); the 30-40K -3.8 is (+14 +2 -4 -29 -2)/5, Ara-5's 36 -> 7 alone is -29, and
  without Ara-5 the interval is +2.5; a population's count falls in 8 of 25 population-intervals;
- cross-validation: 56 / 36.8 = 1.5217 ("a 52% disagreement"); 50,000 / 56 = 892.9 and 50,000 / 36.8 = 1,358.7;
- 3.0's serial drift count at 4Ne: 252,000 / 132,000 = 1.91 to 252,000 / 40,000 = 6.3;
- s6.4 per individual (two genome copies): 3.2e9 x 2 x 1.2e-8 x 100 = 7,680, 10% = 768 (5x below the printed 3,840);
  0.999^768 = 0.4637 (a 53.6% reduction, against the printed "98%"), 0.99^768 = 4.44e-4; the printed 0.999^3,840 =
  0.0215;
- the "CHLCA point" (RE-17, RE-18) two ways: full pipe at the split = mu L x 4Ne in transit = 1,536,000-5,068,800, which
  is exactly the empty-start deficit (Little's law), so the count returns to mu L T = 9,676,800 and closes 0% of the
  7,823,200 gap; ancestral polymorphism (M-219) = mu L (T + 2 N_anc) per lineage: 10,444,800 and 12,211,200 at 3.0's
  Ne 10,000 and 33,000 (9.8% and 32.4% of the gap), 19,814,400 and 24,883,200 at 132,000 and 198,000; the gap closes
  at N_anc = 101,864.6;
- justatest90's bank: 30 x 365 = 10,950 loans in transit ("11,000", +0.46%);
- HappiestIguana's parody: 200,000 x 12 / 9 = 266,666.7 ("266.666");
- 3.0 s2's generation-time bullet: 60,000 / 6.64 = 9,036 days = 24.74 y ("roughly 25 years"); 60,000 x 25 = 1.5e6;
- 3.0 lists two authors (Zenodo creators Day, Vox and Athos, Claude), not three; its reference list has 11 entries.
- the thread: 103 comment objects (the num_comments field reads 93), two removed (pcopk3j by Reddit, pcsuf77), the
  poster's link fix and AI disclosure 1,108 s (18.5 min) after posting, top comment pco74v0 at score 51; post 1,157 words.
Every quote in the source map's table is asserted to be in the map and, when this checkout holds the fetch, in the
fetched post line or comment it is located at; relayed 3.0 sentences are checked in the held 3.0 text when present. The
eleven quotes on file (RE-01..RE-07, RE-13, RE-16..RE-18) are checked as filed in quotes-critics.md and in the fetch.

Run: research/.venv/bin/python -I docs/research/math/records/M-929.py [--write]
Without --write it checks that M-929.json is current; --write saves it.
"""
import hashlib, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-12-03"
MAP = "docs/research/math/sources/reddit-re1.md"
HELD = ROOT / "sources/raw/re1-2026-12-03"
M30 = ROOT / "sources/raw/vid01-score-2026-10-13"
QC = "docs/research/sources/quotes-critics.md"
SHA = {"post-1wss2wj.json": "d714ad4772f44b873818b98bda6b181e90d00b448576639639abaac8e85f31c1",
       "tree-1wss2wj.json": "fc57f7617202c57df836576cb2d6e7b5da00dc63afb5f966931b9d01eab3f4e8"}
SHA30 = {"main.pdf": "22bb4ef8eae7d5c4756987e5418bf26d795ac65e58f36072c393735bdf7a37b2"}


def norm(s):
    return " ".join(s.replace("\\", "").split())


def near(x, y, tol):
    assert abs(x - y) <= tol, (x, y)


def val(m, *path):
    v = json.loads((REC / f"{m}.json").read_text(encoding="utf-8"))["values"]
    for p in path:
        v = v[p]
    return v


# ---- the held copies ---------------------------------------------------------------------------------------
POST = COMMENTS = None
if all((HELD / f).exists() for f in SHA):
    for f, h in SHA.items():
        assert hashlib.sha256((HELD / f).read_bytes()).hexdigest() == h, f
    p = json.loads((HELD / "post-1wss2wj.json").read_text(encoding="utf-8"))["data"][0]
    assert (p["id"], p["author"], p["created_utc"]) == ("1wss2wj", "Dumb-and-Dumber", 1790632265)
    assert p["title"] == 'New anti-evolution "paper" today from Vox Day' and p["edited"] is False
    assert p["retrieved_on"] - p["created_utc"] == 20                     # archived 20 s after posting (pre-edit)
    POST = p["selftext"].split("\n")
    COMMENTS = {}

    def walk(c):
        if c.get("kind") == "more":
            return
        x = c["data"]
        COMMENTS[x["id"]] = (x["author"], x["body"])
        r = x.get("replies")
        if r and isinstance(r, dict):
            for ch in r["data"]["children"]:
                walk(ch)

    for c in json.loads((HELD / "tree-1wss2wj.json").read_text(encoding="utf-8"))["data"]:
        walk(c)
    assert len(COMMENTS) == 103 and p["num_comments"] == 93
    # no comment by Day; the paper-"gone" comment and its answers
    assert not any(a.lower() in ("voxday", "vox_day", "theodorebeale") for a, _ in COMMENTS.values())
    assert COMMENTS["pco2kdp"][1] == "Paper is now gone it would seem."
    assert "Link corrected, AI assistance disclosed." in COMMENTS["pco5vxo"][1]
    assert "Disclosure: My objections were prepared with the help of AI" in COMMENTS["pcoh58g"][1]
    assert not any("Disclosure" in l for l in POST)                       # the archived selftext is the first version
    assert len(" ".join(POST).split()) == 1157                             # "about 1,160 words"
    raw = json.loads((HELD / "tree-1wss2wj.json").read_text(encoding="utf-8"))["data"]
    created = {}

    def walk2(c):
        if c.get("kind") == "more":
            return
        x = c["data"]; created[x["id"]] = (x["created_utc"], x.get("score"))
        r = x.get("replies")
        if r and isinstance(r, dict):
            for ch in r["data"]["children"]:
                walk2(ch)

    for c in raw:
        walk2(c)
    assert sorted(k for k, (a, b) in COMMENTS.items() if b.strip() in ("[removed]", "[ Removed by Reddit ]")) == ["pcopk3j", "pcsuf77"]
    assert created["pco5vxo"][0] - p["created_utc"] == 1108                 # link fix and disclosure 18.5 min after posting
    assert max(created.items(), key=lambda kv: kv[1][1])[0] == "pco74v0" and created["pco74v0"][1] == 51   # top comment

M30_TEXT = None
if (M30 / "main.txt").exists() and (M30 / "main.pdf").exists():
    assert hashlib.sha256((M30 / "main.pdf").read_bytes()).hexdigest() == SHA30["main.pdf"]
    M30_TEXT = (M30 / "main.txt").read_text(encoding="utf-8")


def in30(q):
    if M30_TEXT is not None:
        assert norm(q) in norm(M30_TEXT), ("3.0", q[:70])


# ---- every quote in the map's table ----------------------------------------------------------------------
MAP_TEXT = (ROOT / MAP).read_text(encoding="utf-8")
rows = [l for l in MAP_TEXT.split("\n") if l.startswith("| re1@") or l.startswith("| 3.0@")]
assert len(rows) >= 60, len(rows)
n_post = n_com = n_30 = 0
for r in rows:
    cells = [c.strip() for c in r.strip("|").split(" | ")]
    loc, cell = cells[0], cells[2]
    m = re.match(r'^"(.*)"(?: \([^"]*\))?$', cell)
    assert m, (loc, cell[:60])
    q = m.group(1)
    if loc.startswith("3.0@"):
        in30(q); n_30 += 1
        continue
    key = loc[len("re1@"):]
    if POST is None:
        continue
    if key == "title":
        assert q == 'New anti-evolution "paper" today from Vox Day'
    elif re.fullmatch(r"L\d+", key):
        assert norm(q) in norm(POST[int(key[1:]) - 1]), (loc, q[:60]); n_post += 1
    else:
        assert norm(q) in norm(COMMENTS[key][1]), (loc, q[:60]); n_com += 1
        if "(relaying Vox Day)" in cells[1]:
            in30(q)

# ---- the quotes on file -----------------------------------------------------------------------------------------
ON_FILE = {
    "RE-01": ("post", "That assumes the entire genome waits for one mutation to finish before another starts."),
    "RE-02": ("post", "Section 6.4 also makes a tenfold arithmetic mistake: 3.2 billion × 1.2 × 10⁻⁸ × 100 is 3,840 mutations per haploid genome, not 38,400."),
    "RE-03": ("post", "Their correction formula then produces minus 906 “true fixations” in Ara−2."),
    "RE-04": ("post", "Their Ara+5 count drops from 38 such mutations at 30,000 generations to zero at 60,000."),
    "RE-05": ("post", "bases affected by a rearrangement are not separate mutation events: one structural change can affect millions of bases."),
    "RE-06": ("post", "or about 9.7 million over its proposed 252,000 generations."),
    "RE-07": ("post", "It follows largely nonrecombining bacteria descended from one clone, repeatedly transferred into the same glucose-limited environment."),
    "RE-13": ("pcovtvf", "ignores that neutral mutations fix at approximately the mutation rate"),
    "RE-16": ("pcug1j0", "It needs the elapsed time to be long compared with the fixation time."),
    "RE-17": ("pcug1j0", "The gap is under a factor of two (much of which is solved with the CHLCA point above), not a factor of 91,600."),
    "RE-18": ("pcug1j0", "Further, at the point of divergence from CHLCA, the ancestral population was already in process of fixing or eliminating mutations."),
}
qc = (ROOT / QC).read_text(encoding="utf-8")
for k, (where, q) in ON_FILE.items():
    assert f"**{k}**" in qc and f'> "{q}"' in qc, k
    assert k in MAP_TEXT, k
    if POST is not None:
        assert q in ("\n".join(POST) if where == "post" else COMMENTS[where][1]), k

# ---- reused, loaded from their records ----------------------------------------------------------------------
U_H, U_E, T, L = 38.4, 4.1e-4, 252_000, 3.2e9
near(val("M-007", "kappa"), U_H / U_E, 0.1)                                  # "roughly 94,000 times"
near(94_000 / (U_H / U_E) - 1, 0.00365, 1e-5)
NEUTRAL = val("M-212", "counts", "dd_haploid")
assert NEUTRAL == U_H * T == 9_676_800                                      # "about 9.7 million" (RE-06)
hn = val("M-916", "human_neutral")
assert hn["four_Ne"] == [40_000, 132_000] and hn["empty_start_counts"] == [8_140_800, 4_608_000]
near(hn["required_over_count"], 17.5e6 / NEUTRAL, 1e-4)                     # "under a factor of two" (RE-17)
near(val("M-916", "table", "1359_over_893"), 1359 / 893, 1e-4)
near(val("M-015", "mutations"), 3840, 1e-6)

# ---- s4.1-s4.2: the non-mutator table and the marginal series (post L23) ---------------------------------------
TABLE = {"Ara+2": [19, 25, 31, 45, 55, 64], "Ara+4": [4, 31, 36, 38, 28, 68], "Ara+5": [16, 13, 38, 34, 14, 0],
         "Ara-5": [9, 16, 36, 7, 63, 60], "Ara-6": [15, 22, 26, 24, 24, 35]}
if M30_TEXT is not None:
    for pop, row in TABLE.items():
        assert re.search(re.escape(pop) + r"\s+" + r"\s+".join(str(x) for x in row) + r"\s", M30_TEXT), pop
    assert re.search(r"Average\s+12\.6\s+21\.4\s+33\.4\s+29\.6\s+36\.8\s+45\.4", M30_TEXT)
sums = [sum(r[i] for r in TABLE.values()) for i in range(6)]
assert sums == [63, 107, 167, 148, 184, 227]
avg = [s / 5 for s in sums]
assert [round(a, 1) for a in avg] == [12.6, 21.4, 33.4, 29.6, 36.8, 45.4]
inc = [round(avg[0], 1)] + [round(avg[i] - avg[i - 1], 1) for i in range(1, 6)]
assert inc == [12.6, 8.8, 12.0, -3.8, 7.2, 8.6]                            # the post's series: holds
marg = [round(10_000 / x) for x in inc if x > 0]
assert marg == [794, 1136, 833, 1389, 1163]                                 # 3.0 s4.2 table: holds
near(8.6 / 12.6 - 1, -0.3175, 1e-4)                                         # first to last
halves = (round(avg[2], 2), round(avg[5] - avg[2], 2))
assert halves == (33.4, 12.0); near(halves[0] / halves[1], 2.7833, 1e-4)
s4 = [sums[i] - TABLE["Ara+5"][i] for i in range(6)]
halves4 = (s4[2] / 4, (s4[5] - s4[2]) / 4)
assert halves4 == (32.25, 24.5); near(halves4[0] / halves4[1], 1.3163, 1e-4)
d3040 = {p: r[3] - r[2] for p, r in TABLE.items()}
assert d3040 == {"Ara+2": 14, "Ara+4": 2, "Ara+5": -4, "Ara-5": -29, "Ara-6": -2}
near(sum(d3040.values()) / 5, -3.8, 1e-9)
near(sum(v for p, v in d3040.items() if p != "Ara-5") / 4, 2.5, 1e-9)
falls = [(p, i) for p, r in TABLE.items() for i in range(1, 6) if r[i] < r[i - 1]]
assert len(falls) == 8                                                       # of 25 population-intervals
assert TABLE["Ara+5"][2] == 38 and TABLE["Ara+5"][5] == 0                    # RE-04: holds

# ---- s3.3: cross-validation (post L19) -------------------------------------------------------------------------
near(56 / 36.8, 1.5217, 1e-4)                                               # "a 52% disagreement"
near(50_000 / 56, 892.86, 0.01); near(50_000 / 36.8, 1358.70, 0.01)        # the printed 893 and 1,359
seven = [110, 932, 803, 978, -906, 273, 1153]
near(sum(seven) / 7, 477.6, 0.03)                                           # the -906 is in the mutator average
near(1 / 7, 0.1429, 1e-4)                                                   # s5.2 "One in seven ... 14%"

# ---- s8.2: the serial count at 2Ne and at 4Ne (post L11) ------------------------------------------------------
near(T / 66_000, 3.818, 1e-3); near(T / 20_000, 12.6, 1e-9)                # 3.0's "4–13" (M-928)
near(T / 132_000, 1.909, 1e-3); near(T / 40_000, 6.3, 1e-9)                # at 4Ne the serial count is smaller still

# ---- s6.4 per individual (post L25) ------------------------------------------------------------------------------
dip = L * 2 * 1.2e-8 * 100
near(dip, 7680, 1e-6); near(dip * 0.1, 768, 1e-6)                           # "gives 768": holds
assert round(3840 / (dip * 0.1), 6) == 5
f768 = (0.999 ** 768, 0.99 ** 768)
near(f768[0], 0.4637, 1e-4); near(f768[1], 4.44e-4, 1e-6)
near(1 - f768[0], 0.5363, 1e-4)
near(0.999 ** 3840, 0.0215, 1e-4)                                           # the printed "≈ 0.02, a 98% fitness reduction"
near(0.999 ** 384, 0.681, 1e-3)                                             # M-015 / A5h (haploid count)

# ---- the CHLCA point (RE-17, RE-18) ----------------------------------------------------------------------------
gap = 17.5e6 - NEUTRAL
near(gap, 7_823_200, 1e-6)
transit = (U_H * 40_000, U_H * 132_000)                                     # Little's law: mu L x 4Ne in transit
near(transit[0], 1_536_000, 1e-6); near(transit[1], 5_068_800, 1e-6)
near(NEUTRAL - hn["empty_start_counts"][0], transit[0], 1e-6)               # = the empty-start deficit (M-201, M-916)
near(NEUTRAL - hn["empty_start_counts"][1], transit[1], 1e-6)
anc = {n: U_H * (T + 2 * n) for n in (10_000, 33_000, 132_000, 198_000)}   # ancestral polymorphism, M-219
near(anc[10_000], 10_444_800, 1e-6); near(anc[33_000], 12_211_200, 1e-6)
near(anc[132_000], 19_814_400, 1e-6); near(anc[198_000], 24_883_200, 1e-6)
closed = {n: (v - NEUTRAL) / gap for n, v in anc.items()}
near(closed[10_000], 0.0982, 1e-4); near(closed[33_000], 0.3240, 1e-4)
assert closed[132_000] > 1 and closed[198_000] > 1
n_close = (17.5e6 / U_H - T) / 2
near(n_close, 101_864.6, 0.1)                                               # claim B5f: "if Ne,anc is ~1e5"
m917 = json.loads((REC / "M-917.json").read_text(encoding="utf-8"))["inputs"]
assert {132_000, 198_000} <= set(next(i["value"] for i in m917 if i["name"] == "Ne_values"))   # the Yoo Ne, M-917

# ---- the analogies and small lookups -----------------------------------------------------------------------------
assert 30 * 365 == 10_950; near(11_000 / 10_950 - 1, 0.00457, 1e-5)       # "11,000 loans going back 30 years"
near(200_000 * 12 / 9, 266_666.67, 0.01)                                    # "266.666 people"
near(60_000 / 6.64 / 365.25, 24.74, 0.01); assert 60_000 * 25 == 1_500_000  # 3.0 s2: "roughly 25 years", "1.5 million"
if M30_TEXT is not None:
    assert "Vox Day and Claude Athos" in M30_TEXT                           # two authors, not three (post L5)
    refs = M30_TEXT[M30_TEXT.index("\nReferences\n"):]
    assert len(re.findall(r"\((?:19|20)\d\d\)\.", refs)) == 11
    rj = json.loads((M30 / "record.json").read_text(encoding="utf-8"))
    md = rj.get("metadata", rj)
    assert [c["name"] for c in md["creators"]] == ["Day, Vox", "Athos, Claude"]


def finish(rec):
    rec = {"id": HERE.stem, "date": DATE, "script": f"docs/research/math/records/{HERE.name}",
           "script_sha256": hashlib.sha256(HERE.read_bytes()).hexdigest(), **rec}
    out = json.dumps(rec, indent=2, ensure_ascii=False) + "\n"
    js = HERE.with_suffix(".json")
    if "--write" in sys.argv:
        js.write_text(out, encoding="utf-8")
    elif js.exists():
        assert js.read_text(encoding="utf-8") == out, f"{js.name} is stale; rerun with --write"
    print(f"{HERE.stem}: all asserts pass ({len(rows)} map rows; checked against the fetch: "
          f"{n_post} post, {n_com} comment, {n_30} 3.0 rows{'' if POST is not None else '; fetch not held'})")


finish({
    "object": "M-929",
    "variant_of": "M-503",
    "inputs": [
        {"name": "U_human, U_ecoli, T, L", "value": [U_H, U_E, T, L], "cite": "M-007, M-212; MITTENS 3.0 s4.3, s6.4, s7.1"},
        {"name": "3.0 s4.1 non-mutator table (>= 95%, 10K-60K)", "value": TABLE, "cite": "3.0 s4.1 (held text); re1@L21, re1@L23"},
        {"name": "3.0 s3.3 50K averages", "value": [56.0, 36.8], "cite": "3.0 s3.3; re1@L19"},
        {"name": "3.0 s8.2 human Ne and drift time", "value": [[10_000, 33_000], [20_000, 66_000]], "cite": "3.0 s8.2; re1@L11, re1@pcug1j0"},
        {"name": "Yoo ancestral Ne (as quoted in PS-1)", "value": [132_000, 198_000], "cite": "M-917 inputs Ne_values"},
        {"name": "s6.4 inputs", "value": [3.2e9, 1.2e-8, 100, 0.1, [0.001, 0.01]], "cite": "3.0 s6.4; re1@L25"},
        {"name": "analogies", "value": {"mortgage_years": 30, "loans": 11_000, "years": 200_000, "gestation_months": 9},
         "cite": "re1@pcug1j0, re1@pco74v0"},
    ],
    "values": {
        "marginal_series": {"averages": [round(a, 1) for a in avg], "increments": inc, "gen_per_fix": marg,
                            "first_to_last": -0.3175, "halves": list(halves), "halves_ratio": 2.7833,
                            "halves_without_ara_p5": list(halves4), "halves_without_ara_p5_ratio": 1.3163,
                            "change_30_40K": d3040, "change_30_40K_without_ara_m5": 2.5, "falls_of_25": len(falls)},
        "cross_validation": {"ratio": 1.5217, "gen_per_fix": [892.86, 1358.70]},
        "serial_count": {"at_2Ne": [3.818, 12.6], "at_4Ne": [1.909, 6.3]},
        "s6_4_per_individual": {"mutations": 7680, "deleterious": 768, "printed_over_768": 5,
                                "fitness_768": {"s=0.001": 0.4637, "s=0.01": 4.44e-4}, "reduction_768_s0.001": 0.5363,
                                "printed_fitness_s0.001": 0.0215},
        "chlca": {"gap": gap, "in_transit_4Ne": list(transit), "pipe_full_count": NEUTRAL, "pipe_full_closes": 0.0,
                  "ancestral_per_lineage": {str(k): v for k, v in anc.items()},
                  "share_of_gap_closed": {str(k): round(v, 4) for k, v in closed.items()},
                  "N_anc_to_close": round(n_close, 1)},
        "analogies": {"loans_in_transit": 10_950, "loans_rounding": 0.00457, "parody_population": 266_666.67},
        "lookups": {"ltee_wall_clock_years": 24.74, "authors": 2, "references": 11,
                    "thread_comments": 103, "num_comments_field": 93},
    },
    "positions": {
        "day": {"reading": "the LTEE net high-frequency count is the throughput; neutral fixation on a human timescale is "
                           "hitchhiking bounded by sweeps",
                "holds": "the marginal series halves 33.4 to 12.0 (still 1.32x with Ara+5 left out); a full ancestral pipe "
                         "adds nothing above mu L T (9.68M, 1.81x short); 768 at s = 0.01 is still fitness 4.4e-4"},
        "critic": {"reading": "the 4-13 is serial; >= 95% is not fixation; the series fluctuates",
                   "holds": "the series and 52% reproduce; the 30-40K drop is one population (Ara-5, -29); counts fall in 8 "
                            "of 25 intervals, which a true-fixation count cannot do; per individual the s6.4 count is 768 "
                            "and at s = 0.001 the cost is 54%, not 98%; ancestral polymorphism closes the gap at N_anc "
                            "about 1.0e5"},
    },
    "notes": "Fetched read-only 2026-12-03 from Arctic Shift: tree-1wss2wj.json sha256 fc57f761... (identical to bib-critics "
             "RE-1), post-1wss2wj.json sha256 d714ad47... (archived 20 s after posting: the first version, without the "
             "later 'Disclosure' line and link fix the thread reports). No comment by Day; no Day-side maths in the thread.",
})
