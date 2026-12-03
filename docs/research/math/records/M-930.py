#!/usr/bin/env python3
"""M-930 record (derivation): the arithmetic of Gutsick Gibbon's r/DebateEvolution thread "Vox Day is Wrong on
Evolution According to Every Scientist But Ten*" (GG-3, post 1wv4zeg, 2026-10-01) and of Matev's comments under
McCarthy's two posts (MV-1) that the library did not hold.

Object: docs/research/math/objects.yaml M-930 (identity, derivation, variant_of M-212). Source maps
docs/research/math/sources/reddit-gg3.md (gg3@L<n> = line n of the post's selftext; gg3@<id> = a comment) and
docs/research/math/sources/matev-mv1.md (mc1c#<id>, mc2c#<id> = Substack comment ids). Held copies:
sources/raw/gg3-2026-12-03/ (Arctic Shift, read-only, fetched 2026-12-03) and sources/raw/mccarthy-mc1-2026-11-26/
(Substack API, fetched 2026-11-26 for D-41 item 1). MITTENS 3.0 is read from check VID-01's sha256-matched copy of
Z23003785, sources/raw/vid01-score-2026-10-13/ (main.pdf 22bb4ef8..., main.txt).
Already settled elsewhere and only loaded here, not recomputed: 38.4 / 4.1e-4 = 93,658.5 (M-007); 9,676,800 =
38.4 x 252,000 and Day's 8.25 and 2,424,242 (M-212); 17.5M / 9.68M = 1.808 and 4Ne = 40,000-132,000 (M-916); the s4.1
averages 12.6-45.4 and 50,000 / 36.8 = 1,358.7 (M-929); Var 39,250, CV 0.252% and Var(ln w) = 3.886 at n = 157,000
(M-702); 1.01^1,474 = 2.343e6 against 14.74 (M-701); SD 4,743.3 on a mean of 22.5M (M-704); 180 = 252,000 / 1,400
(M-711).
The record asserts every number the D-41 item-9 GG-3 / MV-1 review page states that is not in an earlier record:
- Tricky_Okra8291 (gg3@pdbgj4h): 60,000 / 36.8 = 1,630.4 (not 1,359), 60,000 / 45.4 = 1,321.6; haploid drift time
  2N = 6e7 at 3.0's Ne 3e7, 1,000x the 60,000 elapsed; 70 / 0.001 = 70,000 and 0.001 / 4.1e-4 = 2.44; the stated
  70 x 20,000 = 1.4e6, 60,000 / 1.4e6 = 0.0429, 1/70 = 0.0143, 70 x 300,000 = 2.1e7; at the per-gamete rate (k = mu
  per haploid genome copy, M-213) 70 / 2 = 35 and 3.0's 38.4: 768,000 (-45.1%), 0.0781, 1/38.4 = 0.026, 11.52M and
  10.5M per lineage (1.519x and 1.667x short of 17.5M), pairwise 2 x 35 x 300,000 = 21M against 35M (1.667x);
- oscardssmith (gg3@pd8up6t): N x 65 / (2N) = 32.5 (reading 1) or 65 (reading 2); 3.0's per individual 2 x 38.4 = 76.8;
- Sinaticus_Apologia (gg3@pd8us8a): 9,676,800 / 12.6 = 768,000 (10^5.89) and / (252,000 / 66,000) = 2,534,400
  (10^6.40);
- evocativename (gg3@pd9atcm): Kimura P_fix (M-113) at s = 0.01 is 0.0198 at N = 1e4 and at N = 3e7, so the beneficial
  substitution rate 2N mu_b P_fix scales 3,000x between them; the neutral rate 2N mu / (2N) = mu for both;
- Fun-Friendship4898 (RE-14): 2 x 187e6 + 35e6 = 409e6 (M-009's reconstruction);
- Artistic-Course-1334 (gg3@pdcy1fo) against Matev (mc1c#338963242): character similarity of three sentence pairs
  0.927, 0.882, 0.853, joined 0.882 (difflib SequenceMatcher);
- the Bernoulli Barrier under additive fitness w = 1 + sK (K ~ Binomial(n, 1/2), s = 0.01): Var(w) / wbar^2 = 6.944e-4
  at n = 1,000 and 6.353e-6 at n = 157,000 (falls 109.3x); per-locus relative effect s / wbar = 1.667e-3 and 1.272e-5;
  under multiplicative fitness Var(ln w) = 0.02475 and 3.886 (rises 157x; M-702);
- Matev's binomial test (RF-5, mc2c#345248135, mc2c#347329000): Poisson log10 P(X <= 180) = -4,201,652.7 at mean
  9,676,800 (3.0's inputs, k = mu) and -9,770,631.8 at 22.5M (McCarthy); at Day's mean 8.25 P(X <= 180) = 1 to within
  1e-150; one-run spread at McCarthy's inputs 4,743.3 / 22.5e6 = 2.11e-4;
- Day's relayed "60,000 generations of the 80,000 ... 40k more than Barrick": 60,000 - 40,000 = 20,000;
- the fetches: GG-3 post 359 words, 2,034 characters, archived 31 s after posting, unedited, score 170; 157 comment
  objects (num_comments 142; bib row 137); no comment by Day; the comment-tree hash differs from the bib row; three
  self-described doctorates among the credentialed replies; the post's list holds ten degree-plus-error entries (nine
  human, one signed as an AI); MV-1 seven Matev comments (one MC-1, six MC-2), none
  answered by anyone; the two held JSON hashes differ from the MV-1 bib row.
Every quote in both maps' tables is asserted to be in the map and, when this checkout holds the fetch, in the fetched
post line or comment it is located at (Matev rows: in a comment by handle ns670106); relayed 3.0 sentences are checked
in the held 3.0 text. The quotes on file (RE-12, RE-14, RE-15, RF-1..RF-5) are checked as filed in quotes-critics.md
and in the fetch.

Run: research/.venv/bin/python -I docs/research/math/records/M-930.py [--write]
Without --write it checks that M-930.json is current; --write saves it.
"""
import difflib, hashlib, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-12-03"
MAP_GG = "docs/research/math/sources/reddit-gg3.md"
MAP_MV = "docs/research/math/sources/matev-mv1.md"
HELD_GG = ROOT / "sources/raw/gg3-2026-12-03"
HELD_MV = ROOT / "sources/raw/mccarthy-mc1-2026-11-26"
M30 = ROOT / "sources/raw/vid01-score-2026-10-13"
QC = "docs/research/sources/quotes-critics.md"
BIB = "docs/research/sources/bib-critics.md"
SHA_GG = {"post-1wv4zeg.json": "4e4030a00d322ff4d9a899fd73edbf7052d65d6ef6d598fd378d4e21fdf0dfa6",
          "tree-1wv4zeg.json": "b44c9f9c5bcbe685e131fc08b3868e842b04df66d5f910038ccc86aa54a3751b"}
SHA_GG_BIB = "ed4b783e2df5d5ac1b6584625b1f47fe058649e0252f00b46c17c79a1524f734"
SHA_MV = {"comments.json": "e7a91ff112c935c566680858f73851763076cdb4e26a865be445d617f1dd5616",
          "comments-vdr.json": "4bdd3432f791d126f36c1ac7fe3c4401eb460063963f9d5a8ee5a5a22bb8c51d"}
SHA_MV_BIB = ["cba6b15b13d3cd04e38005a9c1388bb65f473abcdc1651d95dffdab889da92bc",
              "b35ba106f11fa727c9e1a255b02a2de67bfea14466cf8903938b3324ccf47e5b"]
SHA30 = {"main.pdf": "22bb4ef8eae7d5c4756987e5418bf26d795ac65e58f36072c393735bdf7a37b2"}
MATEV = "ns670106"


def norm(s):
    return " ".join(s.replace("\\", "").replace("*", "").split())


def near(x, y, tol):
    assert abs(x - y) <= tol, (x, y)


def val(m, *path):
    v = json.loads((REC / f"{m}.json").read_text(encoding="utf-8"))["values"]
    for p in path:
        v = v[p]
    return v


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---- the held copies: GG-3 -----------------------------------------------------------------------------------
POST = COMMENTS = None
if all((HELD_GG / f).exists() for f in SHA_GG):
    for f, h in SHA_GG.items():
        assert sha(HELD_GG / f) == h, f
    assert SHA_GG["tree-1wv4zeg.json"] != SHA_GG_BIB                         # re-serialised since 2026-10-09
    p = json.loads((HELD_GG / "post-1wv4zeg.json").read_text(encoding="utf-8"))["data"][0]
    assert (p["id"], p["author"], p["created_utc"]) == ("1wv4zeg", "Gutsick_Gibbon", 1790874242)
    assert p["title"] == "Vox Day is Wrong on Evolution According to Every Scientist But Ten*"
    assert p["edited"] is False and p["score"] == 170
    assert p["retrieved_on"] - p["created_utc"] == 31                          # archived 31 s after posting
    assert len(p["selftext"]) == 2034 and len(p["selftext"].split()) == 359
    POST = p["selftext"].split("\n")
    COMMENTS = {}

    def walk(c):
        if c.get("kind") == "more":
            return
        x = c["data"]
        COMMENTS[x["id"]] = (x["author"], x["body"], x["created_utc"])
        r = x.get("replies")
        if r and isinstance(r, dict):
            for ch in r["data"]["children"]:
                walk(ch)

    for c in json.loads((HELD_GG / "tree-1wv4zeg.json").read_text(encoding="utf-8"))["data"]:
        walk(c)
    assert len(COMMENTS) == 157 and p["num_comments"] == 142
    assert not any(a.lower() in ("voxday", "vox_day", "theodorebeale", "sigmagame") for a, _, _ in COMMENTS.values())
    assert max(t for _, _, t in COMMENTS.values()) - p["created_utc"] > 15 * 86400   # comments to 2026-10-17
    assert [k for k, (a, _, _) in COMMENTS.items() if a == "Gutsick_Gibbon"] == ["pgzwp91"]   # the poster's one comment
    # the self-described doctorates among the credentialed replies (credentials are not scored)
    phd = {"pd96ru6": "I have a PhD in Medical Biochemistry", "pd99y5x": "PhD in genetics and microbiology",
           "pdbgj4h": "PhD population geneticist here."}
    for k, s in phd.items():
        assert s in COMMENTS[k][1], k
    assert "Credentials: Am Major AI Model" in COMMENTS["pdcrd62"][1]
    # the post's list (gg3@L17): replies that state a degree and name an error; ten entries, one of them signed as an AI
    cred = {"pd8up6t": "Bachelors of Computer Science and Mathematics", "pd96ru6": "PhD in Medical Biochemistry",
            "pd99y5x": "PhD in genetics and microbiology", "pd9atcm": "While I do have a relevant degree",
            "pd9e9l9": "Masters in (bio)engineering", "pdbgj4h": "PhD population geneticist",
            "pdc1m5n": "Bachelors in MCD Bio and Masters in Science Education", "pdcy1fo": "Credentials: M.S. in Mathematics.",
            "pdug1oj": "My credential: BS, Computer Science", "pdcrd62": "Credentials: Am Major AI Model"}
    for k, s in cred.items():
        assert s in COMMENTS[k][1], k
    assert len(cred) == 10 and len(cred) - 1 == 9 and len(phd) == 3
    assert "Removed, participate with effort" in COMMENTS["pdadp1y"][1]          # the ChatGPT critique removed

# ---- the held copies: MV-1 -----------------------------------------------------------------------------------
MV = None
if all((HELD_MV / f).exists() for f in SHA_MV):
    for f, h in SHA_MV.items():
        assert sha(HELD_MV / f) == h and h not in SHA_MV_BIB, f              # hashes differ from the bib row
    MV = {}
    for thread, f in (("mc1c", "comments.json"), ("mc2c", "comments-vdr.json")):
        flat = []

        def walk_s(cs):
            for c in cs:
                flat.append(c)
                walk_s(c.get("children", []))

        walk_s(json.loads((HELD_MV / f).read_text(encoding="utf-8"))["comments"])
        MV[thread] = {c["id"]: c for c in flat}
    mat = {t: sorted(i for i, c in d.items() if c.get("handle") == MATEV) for t, d in MV.items()}
    assert mat == {"mc1c": [338963242],
                   "mc2c": [339796317, 340270022, 345248135, 345874325, 347329000, 375583044]}, mat
    for t, d in MV.items():                                                   # nobody answers Matev
        for i in mat[t]:
            assert d[i]["children"] == [] and d[i]["name"] == "Matev"
            assert not any(c["ancestor_path"].split(".")[-1] == str(i) for c in d.values() if c["ancestor_path"])
    assert MV["mc1c"][338963242]["ancestor_path"].split(".")[-1] == "337302874"   # a reply to Day's comment
    assert MV["mc1c"][337302874]["name"] == "Vox Day"

M30_TEXT = None
if (M30 / "main.txt").exists() and (M30 / "main.pdf").exists():
    assert sha(M30 / "main.pdf") == SHA30["main.pdf"]
    M30_TEXT = (M30 / "main.txt").read_text(encoding="utf-8")


def in30(q):
    if M30_TEXT is not None:
        assert norm(q).lower() in norm(M30_TEXT).lower(), ("3.0", q[:70])
        return 1
    return 0


def quote_of(cell, loc):
    m = re.match(r'^"(.*)"(?: \([^"]*\))?$', cell)
    assert m, (loc, cell[:60])
    return m.group(1)


# ---- every quote in the GG-3 map -------------------------------------------------------------------------------
GG_TEXT = (ROOT / MAP_GG).read_text(encoding="utf-8")
rows_gg = [l for l in GG_TEXT.split("\n") if l.startswith("| gg3@")]
assert len(rows_gg) == 84, len(rows_gg)
assert len({r.split(" | ")[0] for r in rows_gg if r.startswith("| gg3@p")}) == 32   # 32 of the 157 comments mapped
n_post = n_com = n_30 = 0
for r in rows_gg:
    cells = [c.strip() for c in r.strip("|").split(" | ")]
    loc, speaker, q = cells[0], cells[1], quote_of(cells[2], cells[0])
    if "Relay of 3.0" in cells[4]:
        n_30 += in30(q)
    if POST is None:
        continue
    key = loc[len("gg3@"):]
    if key == "title":
        assert q == "Vox Day is Wrong on Evolution According to Every Scientist But Ten*"
    elif re.fullmatch(r"L\d+", key):
        assert norm(q) in norm(POST[int(key[1:]) - 1]), (loc, q[:60]); n_post += 1
    else:
        a, body, _ = COMMENTS[key]
        assert norm(q) in norm(body), (loc, q[:60]); n_com += 1
        assert a == speaker.split(" (relaying")[0], (loc, a, speaker)

# ---- every quote in the MV-1 map --------------------------------------------------------------------------------
MV_TEXT = (ROOT / MAP_MV).read_text(encoding="utf-8")
rows_mv = [l for l in MV_TEXT.split("\n") if l.startswith("| mc1c#") or l.startswith("| mc2c#")]
assert len(rows_mv) >= 25, len(rows_mv)
n_mv = 0
for r in rows_mv:
    cells = [c.strip() for c in r.strip("|").split(" | ")]
    loc, speaker, q = cells[0], cells[1], quote_of(cells[2], cells[0])
    assert speaker.startswith("Matev"), loc
    if MV is None:
        continue
    t, i = loc.split("#")
    c = MV[t][int(i)]
    assert c.get("handle") == MATEV and norm(q) in norm(c["body"]), (loc, q[:60]); n_mv += 1
for row in ("mc2c#375583044", "mc2c#345248135", "mc2c#340270022"):              # the mc2 map rows linked, not redone
    assert f"| {row} | Matev |" in (ROOT / "docs/research/math/sources/mccarthy-mc2.md").read_text(encoding="utf-8")
assert "338963242" not in (ROOT / "docs/research/math/sources/mccarthy-mc1.md").read_text(encoding="utf-8")

# ---- the quotes on file ------------------------------------------------------------------------------------------
ON_FILE = {
    "RE-12": ("gg3@L13", 'I am only aware of three people with doctorates who have "vetted" Day\'s work, and they are all associates of the Discovery Institute'),
    "RE-14": ("gg3@pdbyv0a", "It seems like he (or rather, his LLM), is multiplying 187Mb by 2, then adding the 35 million SNVs onto it?"),
    "RE-15": ("gg3@pdebkr5", "Looking at the graphs provided, over half of these human SDRs are classified as centromere and acrocentric."),
    "RF-1": ("mc1c#338963242", "While this coefficient of variation does go to zero as n increases, the variance of the beneficial allele count of an individual just increases as n increases."),
    "RF-2": ("mc2c#345248135", "the probability that some allele from this set will eventually fix would be 2N/(2Nₑ) = N/Nₑ, which is greater than one and therefore not even a valid probability when N > Nₑ."),
    "RF-3": ("mc2c#345248135", "He is using a fixation probability of one over sixteen-billion for every single mutation under consideration, including the ones introduced in the first generation after the split."),
    "RF-4": ("mc2c#340270022", "The reasoning is that 1/X1 is high (due to 1/B1 being high), so it very generous for the estimation of X2 to use the A1 value as an estimate for A2 even though A1 isn't why 1/X1 is high."),
    "RF-5": ("mc2c#340270022", "use a binomial distribution and the numbers from the book to calculate the probability of there being 180 or fewer eventual fixations from neutral mutations alone."),
}
qc = (ROOT / QC).read_text(encoding="utf-8")
for k, (where, q) in ON_FILE.items():
    assert f"**{k}**" in qc and f'> "{q}"' in qc, k
    assert k in (GG_TEXT if where.startswith("gg3@") else MV_TEXT), k
    if where.startswith("gg3@") and POST is not None:
        key = where[4:]
        held = POST[int(key[1:]) - 1] if key.startswith("L") else COMMENTS[key][1]
        assert q in held, k
    if where.startswith("mc") and MV is not None:
        t, i = where.split("#")
        assert q in MV[t][int(i)]["body"], k
bib = (ROOT / BIB).read_text(encoding="utf-8")
assert SHA_GG_BIB in bib and all(h in bib for h in SHA_MV_BIB)

# ---- reused, loaded from their records -----------------------------------------------------------------------
U_H, U_E, T, L = 38.4, 4.1e-4, 252_000, 3.2e9
near(val("M-007", "kappa"), U_H / U_E, 0.1)
NEUTRAL = val("M-212", "counts", "dd_haploid")
assert NEUTRAL == U_H * T == 9_676_800
assert val("M-212", "counts", "day_corrected") == 8.25
near(val("M-916", "human_neutral", "required_over_count"), 17.5e6 / NEUTRAL, 1e-4)
assert val("M-916", "human_neutral", "four_Ne") == [40_000, 132_000]
assert val("M-929", "marginal_series", "averages")[4:] == [36.8, 45.4]
near(val("M-929", "cross_validation", "gen_per_fix")[1], 50_000 / 36.8, 0.01)
m702 = val("M-702")
assert m702["var_K"] == 39_250.0 and m702["cv_percent"] == 0.2524
m701 = val("M-701")
assert m701["multiplicative"]["1.01^1474"] == "2.343e+06" and m701["additive"]["available_1474x0.01"] == 14.74
m704 = val("M-704", "any_k_of_M")
assert m704["mean"] == 22_500_000.0 and m704["sd"] == 4743.3
assert val("M-711", "fixations_book") == 180.0
if M30_TEXT is not None:
    for s in ("Ne ≈ 3 × 10⁷ in the LTEE", "Ne ≈ 10,000– 33,000", "Shortfall: 91,600×",
              "is not a sequential rate that needs to be divided by a parallelism factor"):
        assert norm(s) in norm(M30_TEXT), s
    assert "fastest possible" not in M30_TEXT                                  # gg3@pdd4pxs's phrase is not 3.0's
    assert re.search(r"Average\s+12\.6\s+21\.4\s+33\.4\s+29\.6\s+36\.8\s+45\.4", M30_TEXT)

# ---- Tricky_Okra8291 (gg3@pdbgj4h) -----------------------------------------------------------------------------------
near(60_000 / 36.8, 1630.43, 0.01)                                         # the stated division gives 1,630, not 1,359
near(60_000 / 45.4, 1321.59, 0.01)                                         # 3.0's headline 1,322
N_LTEE = 3e7
assert 2 * N_LTEE == 6e7 and 2 * N_LTEE / 60_000 == 1000                   # haploid drift time; 1,000x the elapsed
assert val("M-916", "human_neutral", "ltee_drift_time") == 4 * N_LTEE       # M-916 holds the diploid form
assert 4 * 10_000 == 40_000
near(70 / 0.001, 70_000, 1e-6); near(0.001 / U_E, 2.439, 1e-3)
stated = {"fix_40_60k": 70 * 20_000, "gen_per_fix": 60_000 / (70 * 20_000), "limit": 1 / 70, "count_300k": 70 * 300_000}
assert stated["fix_40_60k"] == 1_400_000 and stated["count_300k"] == 21_000_000
near(stated["gen_per_fix"], 0.042857, 1e-6); near(stated["limit"], 0.0142857, 1e-7)
k_gamete = {"half_of_70": 70 / 2, "3.0": U_H}                              # k = mu per haploid copy (M-213)
corr = {"fix_40_60k": U_H * 20_000, "gen_per_fix": 60_000 / (U_H * 20_000), "limit": 1 / U_H,
        "count_300k_38.4": U_H * 300_000, "count_300k_35": 35 * 300_000}
near(corr["fix_40_60k"], 768_000, 1e-6); near(corr["gen_per_fix"], 0.078125, 1e-9)
near(corr["limit"], 0.0260417, 1e-7)
near(corr["count_300k_38.4"], 11_520_000, 1e-6); assert corr["count_300k_35"] == 10_500_000
move = corr["fix_40_60k"] / stated["fix_40_60k"] - 1
near(move, -0.45143, 1e-5)                                                  # R1: > 25% at the number
near(corr["count_300k_35"] / stated["count_300k"] - 1, -0.5, 1e-12)
short = {"38.4": 17.5e6 / corr["count_300k_38.4"], "35": 17.5e6 / corr["count_300k_35"]}
near(short["38.4"], 1.5191, 1e-4); near(short["35"], 1.6667, 1e-4)
pairwise = 2 * 35 * 300_000
assert pairwise == 21_000_000; near(35e6 / pairwise, 1.6667, 1e-4)           # reading 2: both lineages
assert 1359 / corr["gen_per_fix"] > 1e4 and 1359 / stated["gen_per_fix"] > 1e4   # four orders either way

# ---- oscardssmith, Sinaticus_Apologia ---------------------------------------------------------------------------------
N = 10_000
assert N * 65 / (2 * N) == 32.5 and 2 * N * 65 / (2 * N) == 65              # readings 1 and 2
near(2 * U_H, 76.8, 1e-12)
orders = (NEUTRAL / (T / 20_000), NEUTRAL / (T / 66_000))
near(orders[0], 768_000, 1e-6); near(orders[1], 2_534_400, 1e-6)
near(math.log10(orders[0]), 5.885, 1e-3); near(math.log10(orders[1]), 6.404, 1e-3)

# ---- evocativename: rate against per-allele probability (M-113) ----------------------------------------------------
def p_fix(n, s):
    return (1 - math.exp(-2 * s)) / (1 - math.exp(-4 * n * s))


pf = (p_fix(1e4, 0.01), p_fix(3e7, 0.01))
near(pf[0], 0.019801, 1e-6); near(pf[0], pf[1], 1e-15)
near((2 * 3e7 * pf[1]) / (2 * 1e4 * pf[0]), 3000, 1e-6)                    # beneficial rate scales with N
assert (2 * 1e4) * (1 / (2 * 1e4)) == (2 * 3e7) * (1 / (2 * 3e7)) == 1      # neutral: 2N mu x 1/(2N) = mu for any N

# ---- Fun-Friendship4898 (RE-14) ---------------------------------------------------------------------------------------
assert 2 * 187e6 + 35e6 == 409e6; near(410e6 / 409e6 - 1, 0.00244, 1e-5)

# ---- Artistic-Course-1334 against Matev --------------------------------------------------------------------------------
PAIRS = [
    ('He is considering the coefficient of variation for the number of n beneficial alleles that are "segregating simultaneously in a population" carried by an individual of this population.',
     'The paper looks at the coefficient of variation for the number of n beneficial alleles that are "segregating simultaneously in a population" carried by an individual of this population.'),
    ('The argument seems to be that since this coefficient of variation goes to zero as n increases, Fisher\'s Fundamental Theorem of Natural Selection implies that the rate of increase in mean fitness must also go to zero as n increases and that this makes parallel fixation "self-defeating".',
     'The argument appears to be that since this coefficient of variation goes to zero as n increases, Fisher\'s Fundamental Theorem of Natural Selection implies that the rate of increase in mean fitness must also go to zero as n increases and that this is a "self-defeating mechanism" for parallel fixation.'),
    ("This coefficient of variation for the beneficial allele count of an individual is not the same thing as the additive genetic variance in fitness in the theorem that he is trying to use.",
     "First, this coefficient of variation for the beneficial allele count of an individual is not the same thing as the additive genetic variance in fitness in the theorem that is attempted to be applied here."),
]
if COMMENTS is not None and MV is not None:
    for g, m in PAIRS:
        assert g in COMMENTS["pdcy1fo"][1] and m in MV["mc1c"][338963242]["body"]
    assert "zenodo.org/records/18167588" in COMMENTS["pdcy1fo"][1]
sim = [round(difflib.SequenceMatcher(None, g, m).ratio(), 3) for g, m in PAIRS]
assert sim == [0.927, 0.882, 0.853], sim
sim_all = round(difflib.SequenceMatcher(None, " ".join(g for g, _ in PAIRS), " ".join(m for _, m in PAIRS)).ratio(), 3)
assert sim_all == 0.882, sim_all

# ---- the Bernoulli Barrier: additive against multiplicative fitness ----------------------------------------------
S, P = 0.01, 0.5
bb = {}
for n in (1_000, 157_000):
    var_w = S ** 2 * n * P * (1 - P)
    wbar = 1 + S * n * P
    bb[n] = {"var_w": var_w, "wbar": wbar, "rel_var": var_w / wbar ** 2, "rel_s": S / wbar,
             "var_ln_w_mult": math.log1p(S) ** 2 * n * P * (1 - P)}
near(bb[1_000]["rel_var"], 6.9444e-4, 1e-8); near(bb[157_000]["rel_var"], 6.3532e-6, 1e-10)
near(bb[1_000]["rel_s"], 1.6667e-3, 1e-7); near(bb[157_000]["rel_s"], 1.2723e-5, 1e-9)
near(bb[1_000]["var_ln_w_mult"], 0.024752, 1e-6)
near(bb[157_000]["var_ln_w_mult"], m702["var_ln_w_multiplicative"], 1e-4)   # = M-702's 3.886
near(bb[1_000]["rel_var"] / bb[157_000]["rel_var"], 109.31, 0.01)           # additive: relative variance falls
near(bb[157_000]["var_ln_w_mult"] / bb[1_000]["var_ln_w_mult"], 157, 1e-9)  # multiplicative: rises with n

# ---- Matev's binomial test (RF-5) and the one-run spread -------------------------------------------------------------
def log10_pois_cdf(lam, k):
    lp = -lam + k * math.log(lam) - math.lgamma(k + 1)
    s, term = 0.0, 1.0
    for j in range(k, -1, -1):                                              # sum of pmf(j)/pmf(k), j = k..0
        s += term
        term *= j / lam
    return (lp + math.log(s)) / math.log(10)


tail = {"3.0_k=mu": log10_pois_cdf(NEUTRAL, 180), "mccarthy": log10_pois_cdf(22.5e6, 180)}
near(tail["3.0_k=mu"], -4_201_652.7, 0.05); near(tail["mccarthy"], -9_770_631.8, 0.05)
upper = sum(math.exp(-8.25 + j * math.log(8.25) - math.lgamma(j + 1)) for j in range(181, 400))
assert upper < 1e-150                                                       # at Day's 8.25, P(X <= 180) = 1
spread = math.sqrt(4.5e11 * 5e-5 * (1 - 5e-5))
near(spread, m704["sd"], 0.01); near(spread / 22.5e6, 2.108e-4, 1e-7)

# ---- Day's relayed data note ------------------------------------------------------------------------------------
assert 60_000 - 40_000 == 20_000
m003 = (ROOT / "docs/research/math/objects.yaml").read_text(encoding="utf-8")
assert "Barrick 2009 reports 20,000-generation genomes" in m003


def finish(rec):
    rec = {"id": HERE.stem, "date": DATE, "script": f"docs/research/math/records/{HERE.name}",
           "script_sha256": hashlib.sha256(HERE.read_bytes()).hexdigest(), **rec}
    out = json.dumps(rec, indent=2, ensure_ascii=False) + "\n"
    js = HERE.with_suffix(".json")
    if "--write" in sys.argv:
        js.write_text(out, encoding="utf-8")
    elif js.exists():
        assert js.read_text(encoding="utf-8") == out, f"{js.name} is stale; rerun with --write"
    held = "" if POST is not None and MV is not None else "; a fetch is not held"
    print(f"{HERE.stem}: all asserts pass ({len(rows_gg)} GG-3 rows, {len(rows_mv)} MV-1 rows; checked against the "
          f"fetch: {n_post} post, {n_com} comment, {n_mv} Matev, {n_30} 3.0 rows{held})")


finish({
    "object": "M-930",
    "variant_of": "M-212",
    "inputs": [
        {"name": "U_human, U_ecoli, T, L", "value": [U_H, U_E, T, L], "cite": "M-007, M-212; MITTENS 3.0 s4.3, s6.4, s7.1"},
        {"name": "Tricky_Okra8291's inputs", "value": {"N_ltee": N_LTEE, "Ne_human": 10_000, "mu_human_per_individual": 70,
                                                     "mu_ecoli": 0.001, "window": [40_000, 60_000], "T": 300_000},
         "cite": "gg3@pdbgj4h"},
        {"name": "oscardssmith per person", "value": 65, "cite": "gg3@pd8up6t"},
        {"name": "Bernoulli Barrier", "value": {"n": [1_000, 157_000], "p": P, "s": S}, "cite": "Z18167588 s3, s7.10 via claim G; M-701, M-702"},
        {"name": "binomial test", "value": {"k": 180, "means": [NEUTRAL, 22.5e6, 8.25]}, "cite": "RF-5; M-711, M-212, M-704"},
    ],
    "values": {
        "tricky_okra": {"stated_division": 1630.43, "headline_60k_45.4": 1321.59, "haploid_drift_time_ltee": 6e7,
                        "drift_over_elapsed": 1000, "mu_ratio_stated": 70_000, "ecoli_mu_over_3.0": 2.439,
                        "stated": stated, "k_per_gamete": k_gamete,
                        "corrected": {kk: round(v, 7) for kk, v in corr.items()}, "move_at_number": round(move, 5),
                        "short_of_17.5M": {kk: round(v, 4) for kk, v in short.items()},
                        "pairwise_reading": {"count": pairwise, "short_of_35M": 1.6667}},
        "oscardssmith": {"reading_1": 32.5, "reading_2": 65, "3.0_per_individual": 76.8},
        "sinaticus_orders": {"over_12.6": orders[0], "over_3.818": orders[1], "log10": [5.885, 6.404]},
        "evocativename": {"p_fix_s0.01": round(pf[0], 6), "beneficial_rate_ratio_3e7_vs_1e4": 3000, "neutral_rate": "mu for any N"},
        "re14_route": 409e6,
        "artistic_vs_matev": {"pairs": sim, "joined": sim_all},
        "bernoulli_fitness_model": {str(n): {kk: round(v, 10) for kk, v in d.items()} for n, d in bb.items()},
        "binomial_test": {"log10_P_le_180": {kk: round(v, 1) for kk, v in tail.items()}, "day_8.25": "P = 1 - <1e-150",
                          "one_run_cv_mccarthy": 2.108e-4},
        "lookups": {"post_words": 359, "post_chars": 2034, "archived_after_s": 31, "comments": 157,
                    "num_comments_field": 142, "bib_comments": 137, "self_described_doctorates": 3,
                    "list_entries": 10, "list_entries_human": 9, "comments_mapped": 32,
                    "matev_comments": {"mc1c": 1, "mc2c": 6}, "matev_replies_received": 0,
                    "barrick_gap": 20_000},
    },
    "positions": {
        "day": {"reading": "G_f is an aggregate rate (the thread's own population geneticist concedes it); the CV step "
                           "is a garbled form of a real effect under additive fitness",
                "holds": "under additive fitness the relative fitness variance falls 109x from n = 1,000 to 157,000; the "
                         "thread's k = mu with the diploid count overstates the neutral count 2x (21M against 10.5-11.5M); "
                         "Matev's binomial test presupposes neutral k = mu, so it restates the dispute"},
        "critic": {"reading": "s8.2's drift count is serial; the CV is not Fisher's variance; LTEE throughput cannot carry "
                              "recombination",
                   "holds": "at the per-gamete rate the LTEE-style comparison still gives 0.078 gen/fix against 1,359; "
                            "under the paper's stated multiplicative fitness Var(ln w) rises 157x; at k = mu P(X <= 180) "
                            "is 10^-4.2 million; the 3.0 counts are per-population, so no duplicate is dropped"},
    },
    "notes": "GG-3 fetched read-only 2026-12-03 from Arctic Shift: post-1wv4zeg.json sha256 4e4030a0..., tree-1wv4zeg.json "
             "sha256 b44c9f9c... (differs from bib-critics GG-3 ed4b783e...: re-serialised, more comments; RE-12, RE-14, "
             "RE-15 match by text). MV-1 reuses the D-41 item-1 fetch (hashes differ from the bib row; RF-1..RF-5 match by "
             "text). No comment by Day in GG-3; Day does not answer Matev in either Substack thread.",
})
