#!/usr/bin/env python3
"""M-920 record (derivation): the arithmetic of window 2 (t=00:00-01:28, the opening: overlapping generations and
the lead-in to issue two) of Gutsick Gibbon with Zach Hancock, "No, Vox Day's AI-Generated Books Did Not Debunk
Evolution" (GG-1, YouTube _Vu0ZVVjwHc, 2026-10-03), that the library did not hold.

Object: docs/research/math/objects.yaml M-920 (identity, derivation, variant_of M-013). Source map
docs/research/math/sources/gutsick-gibbon-gg1-w2.md (locators gg1@HH:MM:SS = cue start in the 2026-11-26 fetch,
reused from window 1 and re-hashed 2026-11-29).
Already settled elsewhere and only loaded here, not recomputed: 252,000 (M-110); 180 and 190.6 (M-711); d = 0.45
(M-014); 0.018 per year and 4,765.5 (M-013); 813.5 (M-919).
The record asserts every number the D-41 item-7 window-2 review page states that is not in an earlier record:
- Hancock's overlapping-generation N_e read as N b/D: b 20-25 y, D 75-80 y give 0.25-0.333 (cross values 0.267,
  0.3125); "about a third" is the top of the range, 20/80 is 25% below a third; "reduced by about a third" (2/3) is
  2.0-2.67x the range; N/N_e = 3-4, so the literal substitution 2N mu x 1/(2N_e) gives k = 3-4 mu;
- D/b = 3-4 generations alive at once against the slide's "four or five";
- GG-47: 20 / 0.80 = 25 exactly;
- GG-22: d = g cancels, F_max = 6.3e6 / 1,400 = 4,500 = 25 x 180;
- the relayed d = 0.0225 per year: x 20 = 0.45 exactly (Day's d), x 25 = 0.5625, 1/0.0225 = 44.4 y, and 1.25x the
  0.018 per year that d = 0.45 implies at g = 25.
Every quote in the source map's table is asserted to be in the map and, when this checkout holds the fetch, in the
fetched captions; the 24 quotes on file for the window are checked in quotes-critics.md as filed, in the 2026-10-14
caption copy when it is on disk, and in the fetched wording, with the offset of each fetched cue start from the
filed locator.

Run: research/.venv/bin/python -I docs/research/math/records/M-920.py [--write]
Without --write it checks that M-920.json is current; --write saves it.
"""
import bisect, hashlib, html, json, pathlib, re, sys
from fractions import Fraction as Fr

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-11-29"
MAP = "docs/research/math/sources/gutsick-gibbon-gg1-w2.md"
VTT = "sources/raw/gg-1-2026-11-26/_Vu0ZVVjwHc.en.vtt"
OLD = "sources/raw/refresh-2026-10-14b/yt-vu0/No, Vox Day's AI-Generated Books Did Not Debunk Evolution [_Vu0ZVVjwHc].en.vtt"
QC = "docs/research/sources/quotes-critics.md"
SHA = {
    "_Vu0ZVVjwHc.en.vtt": "9f187818e56b2b71c569a31ea40a44ad141a4e1561d98b897b6f0d360e7fec21",
    "_Vu0ZVVjwHc.info.json": "663e67ef5fb0c66916029154fd420b53abc78aa90051a7d1b71294f887c62315",
    "transcript.txt": "d17c377c5d0ee96ff3a84dc216eaed45d78117c21e859b8c987ad50979fd414c",
}


def norm(s):
    return " ".join(s.split())


def near(x, y, tol):
    assert abs(x - y) <= tol, (x, y)


def val(m, *path):
    v = json.loads((REC / f"{m}.json").read_text(encoding="utf-8"))["values"]
    for p in path:
        v = v[p]
    return v


def cues(path):
    """(cue start, text) in order, rolling duplicates dropped, tags removed, entities unescaped (as vtt.py)."""
    out, last, cur = [], "", None
    for line in path.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"(\d\d:\d\d:\d\d)\.\d+ --> ", line)
        if m:
            cur = m.group(1)
            continue
        if not line.strip() or line.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        txt = html.unescape(re.sub(r"<[^>]+>", "", line).strip())
        if txt and txt != last:
            out.append((cur, txt))
            last = txt
    return out


def secs(hms):
    h, m, s = map(int, hms.split(":"))
    return 3600 * h + 60 * m + s


# ---- the held copy and the source sentences ------------------------------------------------------------------------
HELD = ROOT / "sources/raw/gg-1-2026-11-26"
if HELD.exists():
    for name, h in SHA.items():
        assert hashlib.sha256((HELD / name).read_bytes()).hexdigest() == h, name
MAP_TEXT = (ROOT / MAP).read_text(encoding="utf-8")
for h in SHA.values():
    assert h in MAP_TEXT
CAP, STARTS = None, None
if (ROOT / VTT).exists():
    cap, STARTS = "", []
    for c, t in cues(ROOT / VTT):
        if cap:
            cap += " "
        STARTS.append((len(cap), c))
        cap += t
    CAP = cap
OLD_CAP = norm(" ".join(t for _, t in cues(ROOT / OLD))) if (ROOT / OLD).exists() else None


def cue_of(q):
    i = CAP.find(q)
    assert i >= 0, q[:60]
    j = bisect.bisect_right([p for p, _ in STARTS], i) - 1
    return STARTS[j][1]


rows = [l for l in MAP_TEXT.splitlines() if l.startswith("| gg1")]
for l in rows:
    loc, cell = l.split(" | ")[0][2:], l.split(" | ")[2]
    q = re.match(r'^"(.*)"(?: \((GG-\d\d)\))?$', cell)
    assert q, cell[:60]
    if CAP is not None:
        assert q.group(1) in CAP, (loc, q.group(1)[:60])
        assert loc == "gg1@" + cue_of(q.group(1)), (loc, cue_of(q.group(1)))
    assert "00:00:00" <= loc[4:] < "01:28:00", loc
assert len(rows) == 43, len(rows)

# quotes on file for the window: as filed (quotes-critics.md), filed locator, and as fetched (None = same as filed)
ON_FILE = {
    "GG-14": ("00:09:11", "I have a PhD in ecology and evolutionary biology.", None),
    "GG-15": ("00:09:31", "now I am an assistant professor at Augusta University where I teach population genetics.", None),
    "GG-17": ("00:43:38", "And the Moran model is the model of overlapping generations.", None),
    "GG-18": ("00:48:29", "And you just scale that effective population size by the slowdown of drift due to overlapping generations.", None),
    "GG-19": ("00:51:57", "That's not what Kamura did.", "That's not what Kimura did."),
    "GG-20": ("01:00:59", "it's a correction factor that enables you to take the census population size and correct it for the observed rate of genetic drift", None),
    "GG-21": ("01:20:50", "I don't know what D is like there is no equivalent term in population genetics.",
              "I don't know what D is. Like there is no equivalent term in population genetics."),
    "GG-22": ("01:21:10", "if you plugged in 25 there then you also have 25 in the denominator and cancel",
              "if you plugged in 25 there, then you also have 25 in the denominator. And then it cancels out."),
    "GG-23": ("01:23:35", "In population genetics, selection coefficients tend to describe fitness differences between genotypes, whereas day selection coefficient seems to just be a summation of background demographies within populations.",
              "In population genetics, selection coefficients tend to describe fitness differences between genotypes, whereas Day's selection coefficient seems to just be a summation of background demographies within populations."),
    "GG-32": ("00:27:23", "any new idea must run the gauntlet and be able to survive the theoretical edifice of population genetics", None),
    "GG-33": ("00:23:55", "And what this shows us is that this math is not arbitrary.", None),
    "GG-34": ("00:26:41", "The blunt fact of the matter is Vox Day's math can't do any of this.", None),
    "GG-35": ("00:29:09", "natural selection is a statistical co-variance between a trait value and how many offspring you leave, right?",
              "natural selection is a statistical covariance between a trait value and how many offspring you leave, right?"),
    "GG-36": ("00:29:29", "So to say it's a statistically impossible is like to misunderstand the basics of like what a covariance is.",
              "So, to say it's a statistically impossible is like to misunderstand the basics of like what a covariance is."),
    "GG-39": ("00:31:35", "I think if you're going to include Tipler's quote in your rebuttal here, you probably should Google him and see that he's an ID proponent.", None),
    "GG-40": ("00:14:00", "And so like to say that he is not a mathematician or that like there were no mathematicians involved in the modern synthesis is just like wild to me.", None),
    "GG-41": ("00:14:21", "coallescent theory was invented by JFC Kingman who is like a pure mathematician",
              "coalescent theory was invented by J.F.C. Kingman, who is like a pure mathematician"),
    "GG-42": ("00:17:44", "Carl Pearson being trained as a pure mathematician was one of the first to start this.",
              "Karl Pearson being trained as a pure mathematician was one of the first to start this."),
    "GG-43": ("00:50:34", "Now my understanding is that this is just the waiting time problem.",
              "Now, my understanding is that this is just the waiting time problem."),
    "GG-44": ("00:50:54", "It is it is in definitely in the lineage of waiting time problems.",
              "It is it is in definitely in the lineage of waiting time problems, yeah."),
    "GG-45": ("00:41:55", "the generational models including the right fisher model that underlies most fixation theory assumes that the entire parental generation is completely replaced by the offspring generation.",
              "the generational models, including the Wright-Fisher model that underlies most fixation theory, assumes that the entire parental generation is completely replaced by the offspring generation."),
    "GG-46": ("00:59:16", "In standard fixation models, a generation represents the entire population", None),
    "GG-47": ("01:14:43", "fixation time in a population where selection operates at 80% efficiency will take approximately 25 generations", None),
    "GG-48": ("00:13:19", "The neodyarwinian synthesis had been constructed by naturalists and geneticists, not by mathematicians.",
              "The neo-Darwinian synthesis had been constructed by naturalists and geneticists, not by mathematicians."),
}
qc = (ROOT / QC).read_text(encoding="utf-8")
exact, offsets = 0, {}
for k, (floc, filed, fetched) in ON_FILE.items():
    assert f"- **{k}** | t={floc} |" in qc and f'> "{filed}"' in qc, k
    if OLD_CAP is not None:
        assert norm(filed) in OLD_CAP, k
    if CAP is not None:
        if fetched is None:
            assert filed in CAP, k
            exact += 1
        else:
            assert filed not in CAP and fetched in CAP, k
        offsets[k] = secs(cue_of(fetched or filed)) - secs(floc)
assert len(ON_FILE) == 24
if CAP is not None:
    assert exact == 12, exact
    neg = {k: v for k, v in offsets.items() if v < 0}
    assert neg == {"GG-33": -1}, neg
    assert min(v for v in offsets.values() if v >= 0) == 0 and max(offsets.values()) == 36
    assert offsets["GG-14"] == 36 and offsets["GG-15"] == 32

# ---- loaded from earlier records ---------------------------------------------------------------------------------
T = val("M-110", "nominal_d1")
F_BOOK = val("M-711", "fixations_book")
D_DAY = Fr(val("M-014", "d")).limit_denominator(100)
HAZ25 = val("M-013", "implied_mean_mortality_force_per_y")
F_D25_30 = val("M-013", "F_max_hancock_d_25")
PER_LIN = val("M-919", "gg11", "per_gen_per_lineage")
assert T == 252_000 and F_BOOK == 180 and D_DAY == Fr(9, 20) and HAZ25 == 0.018
assert T == 6_300_000 / 25
near(PER_LIN, 205e6 / T, 0.001)                                      # 813.5: the 205M over the 252,000 of the slip

# ---- N_e under overlapping generations, read as N b/D (gg1@00:45:57-01:02:47) ---------------------------------------
B, D = (Fr(20), Fr(25)), (Fr(75), Fr(80))
ratios = sorted({b / d for b in B for d in D})
assert ratios == [Fr(1, 4), Fr(4, 15), Fr(5, 16), Fr(1, 3)]
lo, hi = ratios[0], ratios[-1]
assert hi == Fr(25, 75) == Fr(1, 3)                                  # "about a third" = the top of the range
assert (lo - Fr(1, 3)) / Fr(1, 3) == Fr(-1, 4)                       # 20/80 is 25% below a third
reduced = 1 - Fr(1, 3)                                               # "reduced by about a third"
assert reduced == Fr(2, 3) and reduced / hi == 2 and reduced / lo == Fr(8, 3)
assert not (lo <= reduced <= hi)
n_over_ne = (1 / hi, 1 / lo)                                         # N/N_e
assert n_over_ne == (3, 4)
# literal "plug N_e into any fixation probability": 2N mu x 1/(2 N_e) = mu x N/N_e
for r in (hi, lo):
    N = Fr(30_000)
    assert 2 * N * (1 / (2 * N * r)) == 1 / r                       # k / mu = 3 at 1/3, 4 at 1/4

# ---- generations alive at once (gg1@00:59:50) ---------------------------------------------------------------------
alive = sorted({d / b for b in B for d in D})
assert alive[0] == 3 and alive[-1] == 4                              # 75/25 and 80/20; the slide says "four or five"

# ---- GG-47 (gg1@01:14:35) ----------------------------------------------------------------------------------------
assert Fr(20) / Fr(4, 5) == 25

# ---- GG-22 and the "completely different number" (gg1@01:21:22-01:21:34) -----------------------------------------
t_div, g, G_f = 6_300_000, 25, 1_400
F_d_eq_g = Fr(t_div * g, g * G_f)
assert F_d_eq_g == 4_500 and F_d_eq_g / F_BOOK == 25
near(F_D25_30, t_div / 1_322, 2.0)                                   # M-013's 3.0 value at G_f 1,322

# ---- the relayed d = 0.0225 per year (gg1@01:23:08) ---------------------------------------------------------------
d_y = Fr(225, 10_000)
assert d_y * 20 == D_DAY == Fr(9, 20)                                # 0.45 exactly at a 20 y generation
assert d_y * 25 == Fr(9, 16)                                         # 0.5625
near(float(1 / d_y), 44.444, 0.0005)                                 # full turnover in 44.4 y
assert d_y / Fr(18, 1000) == Fr(5, 4)                                # 1.25x the 0.018/y of d = 0.45 at g = 25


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
        if saved != out and (CAP is None or OLD_CAP is None):
            # raw files not held on this host: compare everything except the raw-dependent values (script hash included)
            assert _same(json.loads(saved), rec), f"{js.name} is stale; rerun with --write"
            print(f"{HERE.stem}: skip (raw not held): saved json compared except the raw-dependent values")
        else:
            assert saved == out, f"{js.name} is stale; rerun with --write"
    print(f"{HERE.stem}: all asserts pass")


finish({
    "object": "M-920",
    "variant_of": "M-013",
    "inputs": [
        {"name": "b (age at reproduction), D (age at death), y", "value": [[20, 25], [75, 80]], "cite": "gg1@01:00:27, 01:00:47"},
        {"name": "Kimura time, efficiency", "value": [20, 0.8], "cite": "gg1@01:14:35 (slide, GG-47)"},
        {"name": "t_div, g, G_f", "value": [t_div, g, G_f], "cite": "gg1@01:24:24 (slide); M-711"},
        {"name": "relayed d per year", "value": 0.0225, "cite": "gg1@01:23:08 (friend's text about the book, p. 153)"},
    ],
    "values": {
        "ne_over_n_b_over_D": {"range": [float(lo), round(float(hi), 4)], "cross": [round(float(ratios[1]), 4), float(ratios[2])],
                               "low_vs_third": -0.25, "reduced_by_a_third": round(float(reduced), 4),
                               "reduced_over_range": [2.0, round(float(reduced / lo), 3)], "N_over_Ne": [3, 4],
                               "literal_k_over_mu": [3, 4]},
        "generations_alive_D_over_b": [3, 4],
        "gg47_20_over_0.8": 25,
        "gg22_F_max_d_eq_g": {"book_G_f_1400": 4500, "over_180": 25},
        "relayed_d": {"x20": 0.45, "x25": 0.5625, "turnover_years": round(float(1 / d_y), 3), "over_0.018": 1.25},
        "quotes": {"map_rows": len(rows), "on_file": len(ON_FILE),
                   "on_file_exact_in_fetch": exact if CAP is not None else None,
                   "cue_offsets_s": offsets if CAP is not None else None},
    },
    "positions": {
        "day": {"reading": "overlap is a fact both sides state (4-5 generations alive on the slide, D/b = 3-4 on Hancock's inputs); "
                           "d rescales selected change, which N_e does not touch",
                "holds": "20/0.8 = 25 and 0.0225 x 20 = 0.45 reproduce; 'plug N_e into any fixation probability' taken literally "
                         "gives k = 3-4 mu at his N_e/N, the N/N_e error Day withdrew (B3g); GG-22's cancellation is not Day's d"},
        "critic": {"reading": "N_e (or the Moran model) already carries overlap into the standard formulas",
                   "holds": "N_e/N = b/D = 0.25-0.333 on his inputs ('about a third'); with d = g F_max is 4,500, 25x the 180, so d "
                            "and g_len are not independent if d is defined through time; the slide's 1/(2N_e) is the position Day "
                            "withdrew; on M-013 a per-generation s needs no 0.80 factor, so the 25 generations do not follow"},
    },
    "notes": "Rationals throughout except the 44.4 y turnover. N_e = N b/D is the mapper's reading of a formula spoken "
             "without its operator (the speaker's 'about a third' matches it at 25/75); its life-table basis and the "
             "speaker's citation (Felsenstein, early 1970s) are not retrieved. 'Generations alive at once' D/b is a rough "
             "count. The book page behind d = 0.0225 per year is not held; the relay is two steps removed.",
})
