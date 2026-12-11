#!/usr/bin/env python3
"""M-925 record (derivation): the arithmetic of window 3 (t=02:05 to the end, 03:30:28) of Gutsick Gibbon with Zach
Hancock, "No, Vox Day's AI-Generated Books Did Not Debunk Evolution" (GG-1, YouTube _Vu0ZVVjwHc, 2026-10-03), that the
library did not hold: the slide passage on neutral against beneficial fixation time and Hancock's factor-of-two remark.

Object: docs/research/math/objects.yaml M-925 (identity, derivation, variant_of M-601). Source map
docs/research/math/sources/gutsick-gibbon-gg1-w3.md (locators gg1@HH:MM:SS = cue start in the 2026-11-26 fetch,
reused from window 1 and re-hashed 2026-12-03).
Already settled elsewhere and only loaded here, not recomputed: the sweep latency (2/s) ln(2 N_e) = 1,980.7 at s = 0.01
and 19,807 at 0.001, and the conditional mean 1,313.7 at 0.01 (M-601); the 15.87% window loss of a neutral count from an
empty start at N_e = 1e4 and T = 252,000 (M-201); T = 252,000 (M-110).
The record asserts every number the D-41 item-7 window-3 review page states that is not in an earlier record:
- the slide's 4 N_e = 40,000 generations at N_e = 10,000, x 20 y = 800,000 y;
- "s equals 0.001 ... approximately 2,000 generations": 19,807 / 2,000 = 9.9;
- latency ratios: 40,000 / 1,980.7 = 20.19 ("more than 20 times slower"), / 1,313.7 = 30.4, / 19,807 = 2.02, and the
  move from 20.19 to 2.02 is -90%;
- Hancock's factor of two: (4/s) ln(2 N_e) = 3,961 at s = 0.01 (homozygote advantage s, additive), 40,000 / 3,961 = 10.1,
  -50% on 20.19; N haploid copies give (2/s) ln N = 1,842; the haploid neutral time is 2N = 20,000; the exact
  discrete recursion under each fitness convention lands within 2% of 1,981 and 3,961;
- 40,000 / 252,000 = 15.87%, as M-201;
- against Day's own Haldane interval of 300 generations per adaptive substitution (M-801), a serial chain of
  1,980.7-generation sweeps is 1,980.7 / 300 = 6.6x slower than the cap, so parallel sweeps buy up to 6.6x below it.
Every quote in the source map's table is asserted to be in the map and, when this checkout holds the fetch, in the
fetched captions at the stated cue; the 8 quotes on file for the window are checked in quotes-critics.md as filed, in
the 2026-10-14 caption copy when it is on disk, and in the fetched wording, with the offset of each fetched cue start
from the filed locator.

Run: research/.venv/bin/python -I docs/research/math/records/M-925.py [--write]
Without --write it checks that M-925.json is current; --write saves it.
"""
import bisect, hashlib, html, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-12-03"
MAP = "docs/research/math/sources/gutsick-gibbon-gg1-w3.md"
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
    assert "02:05:00" <= loc[4:] <= "03:30:28", loc
assert len(rows) == 32, len(rows)

# quotes on file for the window: filed locator, as filed (quotes-critics.md), and as fetched (None = same as filed)
ON_FILE = {
    "GG-26": ("02:07:18", "the cost of selection is only applicable for hard selection models where selection's effect is independent of the genotypes", None),
    "GG-27": ("02:12:32", "the frequency doesn't have to be very low. It could have been a neutral alil and so it could have been at intermediate frequencies, right?",
              "the frequency doesn't have to be very low. It could have been a neutral allele, and so it could have been at intermediate frequencies, right?"),
    "GG-28": ("02:08:20", "that's important in populations that are really small in size and most of the issues come from uh being poorly adapted to your environment.",
              "that's important in populations that are really small in size and most of the issues come from being poorly adapted to your environment."),
    "GG-29": ("02:18:21", "So like drift can still dominate at the molecular level and selection is dominating at the phenotypic level.",
              "so like drift can still dominate at the molecular level and selection is dominating at the phenotypic level"),
    "GG-30": ("02:20:03", "Um the these models existed long before Vox day um and exist completely independently of him.",
              "Um the these models existed long before Vox Day um and exist completely independently of him."),
    "GG-31": ("02:16:59", "we are not here to like save Darwin as a human", None),
    "GG-37": ("03:04:48", "Generally, none of them have a particularly prevalent biology or population genetics background",
              "generally. None of them have a particularly prevalent biology or population genetics background"),
    "GG-38": ("03:05:09", "And in fact, Hosture has made blunders very similar", "And in fact, Hauger has made blunders very similar"),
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
assert len(ON_FILE) == 8
if CAP is not None:
    assert exact == 2, exact
    assert min(offsets.values()) == -1 and max(offsets.values()) == 15, offsets
    assert [k for k, v in offsets.items() if v < 0] == ["GG-29"]

# ---- loaded from earlier records ---------------------------------------------------------------------------------
LAT01 = val("M-601", "sweep_time", "0.01")
LAT001 = val("M-601", "sweep_time", "0.001")
CM01 = val("M-601", "conditional_mean", "0.01")
LOSS = val("M-201", "loss_pct_leading", "1e4")
T = val("M-110", "nominal_d1")
assert (LAT01, LAT001, CM01, LOSS, T) == (1980.7, 19807.0, 1313.7, 15.87, 252_000)

# ---- the slide's neutral fixation time (gg1@02:15:33-02:15:45) -----------------------------------------------------
NE, G = 10_000, 20
four_ne = 4 * NE
assert four_ne == 40_000 and four_ne * G == 800_000                  # "approximately 40,000 generations, roughly 800,000 years"


def lat(s, copies):
    return (2 / s) * math.log(copies)


near(lat(0.01, 2 * NE), LAT01, 0.05)                                   # 1,980.7 (M-601), recomputed only as a cross-check
near(lat(0.001, 2 * NE), LAT001, 0.5)

# ---- "s equals 0.001 ... approximately 2,000 generations" (gg1@02:15:55) -------------------------------------------
near(LAT001 / 2_000, 9.9, 0.005)                                       # 19,807 is 9.9x the spoken 2,000
assert abs(LAT01 - 2_000) / 2_000 < 0.01                               # 1,981 is "approximately 2,000"

# ---- latency ratios (gg1@02:16:01, 02:16:23) -----------------------------------------------------------------------
r01 = four_ne / LAT01
assert r01 > 20 and round(r01, 2) == 20.19                             # "more than 20 times slower"
assert round(four_ne / CM01, 1) == 30.4                                # against the stochastic conditional mean (M-601)
r001 = four_ne / LAT001
assert round(r001, 2) == 2.02
near(r001 / r01 - 1, -0.90, 0.0005)                                    # the ratio at s = 0.001 is 90% lower

# ---- Hancock's factor of two (gg1@02:16:41-02:16:50) ---------------------------------------------------------------
hom = 2 * lat(0.01, 2 * NE)                                            # (4/s) ln(2N_e): s = homozygote advantage, additive
assert round(hom) == 3_961
r_hom = four_ne / hom
assert round(r_hom, 1) == 10.1
near(r_hom / (four_ne / lat(0.01, 2 * NE)) - 1, -0.5, 1e-12)           # exactly half the ratio
assert round(lat(0.01, NE)) == 1_842                                   # N haploid copies: (2/s) ln N
assert 2 * NE == 20_000                                                # haploid neutral time 2N against diploid 4N


def gens(w11, w12, n=NE):
    """Generations for the exact discrete diploid recursion to go from 1/(2N) to 1 - 1/(2N)."""
    p, t = 1 / (2 * n), 0
    while p < 1 - 1 / (2 * n):
        q = 1 - p
        p = p * (p * w11 + q * w12) / (p * p * w11 + 2 * p * q * w12 + q * q)
        t += 1
    return t


s = 0.01
t_genic = gens(1 + 2 * s, 1 + s)                                       # heterozygote 1+s, homozygote 1+2s
t_add = gens(1 + s, 1 + s / 2)                                         # heterozygote 1+s/2, homozygote 1+s
assert abs(t_genic / LAT01 - 1) < 0.02, t_genic
assert abs(t_add / hom - 1) < 0.02, t_add

# ---- the latency's cost to a window count (gg1@02:16:05; M-201) ----------------------------------------------------
assert round(100 * four_ne / T, 2) == LOSS                             # 40,000 / 252,000 = 15.87%

# ---- parallel sweeps under Day's own Haldane interval (gg1@02:11:12; M-801) ----------------------------------------
HALDANE = val("M-801", "interval_generations")
assert HALDANE == 300.0
assert round(LAT01 / HALDANE, 1) == 6.6                                # serial 1,981-generation sweeps run 6.6x below 1 per 300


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
    "object": "M-925",
    "variant_of": "M-601",
    "inputs": [
        {"name": "N_e, years per generation", "value": [NE, G], "cite": "gg1@02:15:45 (slide, read by the host)"},
        {"name": "s as spoken, time as spoken", "value": [0.001, 2_000], "cite": "gg1@02:15:55"},
        {"name": "s, time", "value": [0.01, 1_981], "cite": "gg1@02:16:17"},
        {"name": "neutral time, ratio", "value": [40_000, "more than 20"], "cite": "gg1@02:16:23"},
    ],
    "values": {
        "four_Ne": four_ne, "years_at_20": four_ne * G,
        "lat_0.01_over_haldane_300": round(LAT01 / HALDANE, 1),
        "lat_0.001_over_2000": round(LAT001 / 2_000, 2),
        "ratio_40000_over": {"lat_0.01": round(r01, 2), "cond_mean_0.01": round(four_ne / CM01, 1),
                             "lat_0.001": round(r001, 2), "move_0.01_to_0.001": -0.9},
        "factor_two": {"hom_additive_4_over_s": round(hom, 1), "ratio": round(r_hom, 1), "move": -0.5,
                       "haploid_copies_2_over_s_lnN": round(lat(0.01, NE), 1), "haploid_neutral_2N": 2 * NE,
                       "recursion_genic": t_genic, "recursion_additive": t_add},
        "window_loss_pct": round(100 * four_ne / T, 2),
        "quotes": {"map_rows": len(rows), "on_file": len(ON_FILE),
                   "on_file_exact_in_fetch": exact if CAP is not None else None,
                   "cue_offsets_s": offsets if CAP is not None else None},
    },
    "positions": {
        "day": {"reading": "per allele, drift is far slower than selection, so neutral theory is no escape",
                "holds": "4N_e = 40,000 and 800,000 y at 20 y reproduce; 1,981 at s = 0.01 reproduces (M-601); 40,000/1,981 = "
                         "20.19 is 'more than 20'; against the stochastic mean the ratio is 30.4; under the genic convention "
                         "(1, 1+s, 1+2s) the sweep formula is the diploid one, so the factor of two is not an error"},
        "critic": {"reading": "the count in a window is set by the substitution rate, not the latency",
                   "holds": "the spoken s = 0.001 gives 19,807, not 2,000 (9.9x), and a ratio of 2.02; if s is the homozygote "
                            "advantage the diploid time is 3,961 and the ratio 10.1 (-50%); a 40,000-generation latency costs "
                            "15.87% of a neutral count in 252,000 generations from an empty start (M-201), not a factor of 20"},
    },
    "notes": "The sweep times are the deterministic logistic form the slide uses, (2/s) ln(2 N_e) (M-601); the discrete "
             "recursion is a cross-check of the two fitness conventions, not a fixation-time model. Which line "
             "Hancock's factor of two refers to is not said; the slide states no fitness convention as spoken. Whether "
             "'0.001' is the book's, the reading's or the recogniser's cannot be told from the captions.",
})
