#!/usr/bin/env python3
"""M-927 record (derivation): the arithmetic of window 2 (t=01:45:00 to 02:20:00) of Gutsick Gibbon with Zach Hancock,
Grayson, Jon, Dan and Maddie, "Six Scientists Roast One Racist Loser (Heartwarming) (Four Hours) (Hopecore)" (GG-4,
YouTube AqC1ZM4icms, 2026-10-13), that the library did not hold.

Object: docs/research/math/objects.yaml M-927 (identity, derivation, variant_of M-103). Source map
docs/research/math/sources/gutsick-gibbon-gg4-w2.md (locators gg4@HH:MM:SS = start of the caption cue in which the quote
begins, in the held copy sources/raw/vid01-2026-10-13/, fetched 2026-10-13 and re-hashed 2026-12-03). MITTENS 3.0 is
read from check VID-01's sha256-matched copy of Z23003785, sources/raw/vid01-score-2026-10-13/ (main.pdf 22bb4ef8...).
Already settled elsewhere and only loaded here, not recomputed: d = 0.45 and 450,000 x 0.45 = 202,500 (M-014); the 2019,
2025 and 3.0 ceilings 281.25, 91.41 and 190.62, Hossjer's 126.56, 3.0's G_f 1,321.59 and 252,000 generations (M-001);
the haploid-against-diploid sweep time, 1,981 against 3,961 at s = 0.01 (M-925).
The record asserts every number the D-41 item-8 window-2 review page states that is not in an earlier record:
- the d cut as spoken (GGR-14, gg4@01:51:25; gg4@01:52:03): "like 225,000" is 450,000 / 2, 11.1% above 202,500; 0.45 is a
  55% cut, not a half; 281.25 x 0.45 = 126.56 (2019 inputs), 325,000 / 1,600 = 203.13 and x 0.45 = 91.41 (2025); at
  G_f = 1,600 the spoken 225,000 gives 140.63, 11.1% above 126.56 (R1: slip);
- "75% of that is harmful" (GGR-24, book read aloud): 3 / (3 + 1) = 0.75, B9's 3 harmful per neutral;
- 3.0's "no diploid masking" (s2) and the panel's "faster in hloids than diploids if ... there is no dominance"
  (gg4@02:05:58): Kimura's diffusion u for one new copy, N = 10,000, s = 0.01 (s the haploid or homozygote advantage,
  h the dominance): haploid 0.0198; diploid h = 1 0.0198, h = 0.5 0.00995, h = 0.25 0.00508, h = 0.1 0.00231, h = 0
  0.000798; per new mutation haploid / diploid 1.00, 1.99, 3.90, 8.58, 24.8; per population (2N copies against N, same
  mu per copy) diploid / haploid 1.99, 1.005, 0.51, 0.23, 0.081;
- 3.0 s8.2's "reduces the achievable fixations by the same proportion" (Day's text answering gg4@01:48:09 and GGR-30):
  4.1e-4 x 50,000 = 20.5 hitchhikers; 56.0 - 20.5 = 35.5; 50,000 / 35.5 = 1,408.45 and 50,000 / 56 = 892.86 generations
  per fixation; neutral share 20.5 / 56 = 36.6%; 1,408.45 is 6.6% above 3.0's 1,321.59; 252,000 / 1,408.45 = 178.92
  (178.98 at the printed 1,408), 6.2% below 190.68 (6.1% below the printed 190.62).
Every quote in the source map's table is asserted to be in the map and, when this checkout holds the fetch, in the
fetched captions at the stated cue; the 25 quotes on file for the window are checked in quotes-critics.md as filed and as
exact substrings of the fetched captions; the 3.0 sentences the map cites are checked in the held 3.0 text when present.

Run: research/.venv/bin/python -I docs/research/math/records/M-927.py [--write]
Without --write it checks that M-927.json is current; --write saves it.
"""
import bisect, hashlib, html, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-12-03"
MAP = "docs/research/math/sources/gutsick-gibbon-gg4-w2.md"
HELD = ROOT / "sources/raw/vid01-2026-10-13"
VTT = HELD / "AqC1ZM4icms.en.vtt"
M30 = ROOT / "sources/raw/vid01-score-2026-10-13"
QC = "docs/research/sources/quotes-critics.md"
SHA = {
    "AqC1ZM4icms.en.vtt": "aacdd0d9a93fa9dc368de9808df5536e7daee45bfc69c975fd44ff2bc72d4c14",
    "AqC1ZM4icms.info.json": "cce93066e6400dd18e63271d2bc979af498549831d14cc3c306385ec5b6be319",
    "AqC1ZM4icms.transcript.txt": "50c28ed95e66d520c0bd697db7926c630c489c02cf14018391a9280edc5d6b4a",
}
SHA30 = {"main.pdf": "22bb4ef8eae7d5c4756987e5418bf26d795ac65e58f36072c393735bdf7a37b2",
         "addendum.pdf": "d55e8a030716a0b913082dd04fd5d8967695775814265d348886d314d8df0ce7"}


def near(x, y, tol):
    assert abs(x - y) <= tol, (x, y)


def val(m, *path):
    v = json.loads((REC / f"{m}.json").read_text(encoding="utf-8"))["values"]
    for p in path:
        v = v[p]
    return v


def cues(path):
    """(cue start, text) in order, rolling duplicates dropped, tags removed, entities unescaped (as M-926)."""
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


def secs(t):
    h, m, s = (int(x) for x in t.split(":"))
    return 3600 * h + 60 * m + s


# ---- the held copy and the source sentences ------------------------------------------------------------------------
if HELD.exists():
    for name, h in SHA.items():
        assert hashlib.sha256((HELD / name).read_bytes()).hexdigest() == h, name
MAP_TEXT = (ROOT / MAP).read_text(encoding="utf-8")
for h in list(SHA.values()) + [SHA30["main.pdf"]]:
    assert h in MAP_TEXT
CAP, STARTS = None, None
if VTT.exists():
    cap, STARTS = "", []
    for c, t in cues(VTT):
        if cap:
            cap += " "
        STARTS.append((len(cap), c))
        cap += t
    CAP = cap


def cue_of(q):
    i = CAP.find(q)
    assert i >= 0, q[:60]
    j = bisect.bisect_right([p for p, _ in STARTS], i) - 1
    return STARTS[j][1]


rows = [l for l in MAP_TEXT.splitlines() if l.startswith("| gg4")]
for l in rows:
    loc, cell = l.split(" | ")[0][2:], l.split(" | ")[2]
    q = re.match(r'^"(.*)"(?: \((GGR-\d\d)\))?$', cell)
    assert q, cell[:60]
    if CAP is not None:
        assert CAP.count(q.group(1)) == 1, (loc, q.group(1)[:60])
        assert loc == "gg4@" + cue_of(q.group(1)), (loc, cue_of(q.group(1)))
    assert "01:45:00" <= loc[4:] <= "02:20:00", loc
N_ROWS = 54
assert len(rows) == N_ROWS, len(rows)

# quotes on file for the window (brief owner-D41-analyst-11): filed locator; all 25 are exact substrings of the fetch
ON_FILE = {"GGR-11": "01:49:52", "GGR-12": "01:50:12", "GGR-13": "01:50:52", "GGR-14": "01:51:14", "GGR-15": "01:51:34",
           "GGR-16": "01:52:34", "GGR-17": "01:54:18", "GGR-18": "01:54:58", "GGR-19": "01:54:58", "GGR-20": "01:55:39",
           "GGR-21": "02:06:52", "GGR-22": "02:10:18", "GGR-23": "02:11:00", "GGR-24": "02:12:24", "GGR-25": "02:12:03",
           "GGR-26": "02:13:05", "GGR-27": "02:15:08", "GGR-28": "02:15:08", "GGR-29": "02:15:49", "GGR-30": "02:16:50",
           "GGR-41": "01:57:03", "GGR-42": "01:57:44", "GGR-43": "02:13:47", "GGR-44": "02:14:07", "GGR-46": "01:51:34"}
qc = (ROOT / QC).read_text(encoding="utf-8")
exact, offsets = 0, {}
for k, floc in ON_FILE.items():
    m = re.search(r"- \*\*" + k + r"\*\* \| t=" + floc + r" \|[^\n]*\n\s*> \"(.*?)\"\n", qc)
    assert m, k
    if k != "GGR-17":
        assert f'"{m.group(1)}" ({k})' in MAP_TEXT, k                    # 24 mapped as filed; GGR-17 has no maths
    if CAP is not None:
        assert m.group(1) in CAP, k
        exact += 1
        offsets[k] = secs(cue_of(m.group(1))) - secs(floc)
assert len(ON_FILE) == 25
if CAP is not None:
    assert exact == 25
    assert min(offsets.values()) == 0 and max(offsets.values()) == 17 and offsets["GGR-22"] == 17

# ---- MITTENS 3.0 as held by check VID-01 (rule U checks) -----------------------------------------------------------
T30 = None
if M30.exists():
    for name, h in SHA30.items():
        assert hashlib.sha256((M30 / name).read_bytes()).hexdigest() == h, name
    T30 = re.sub(r"\s+", " ", (M30 / "main.txt").read_text(encoding="utf-8"))
    ADD = (M30 / "addendum.txt").read_text(encoding="utf-8")
    for s in ["the only experiment in existence where every mechanism in the polythesis operates simultaneously",
              "No mate-finding cost.", "No recombination overhead.", "No diploid masking. E. coli is haploid.",
              "Enormous effective population size.", "Short generation time.", "Strong, consistent selection.",
              "recombination breaks linkage, separating beneficial mutations from one another",
              "Not all fixations are adaptive.", "neutral hitchhikers ≈ 4.1 × 10⁻⁴ × 50,000 = 20.5",
              "approximately 35.5 beneficial fixations, or 1,408 generations per beneficial fixation",
              "reduces the achievable fixations by the same proportion, leaving the ratio unchanged",
              "The drift channel is not slow. It is off.", "drift alone could accomplish 4–13 neutral fixations",
              "were not fixed one at a time in strict sequence",
              "approximately 410 million genomic differences"]:
        assert s in T30, s
    assert T30.index("No mate-finding cost.") < T30.index("No recombination overhead.") < T30.index("No diploid masking.")
    assert len(re.findall("census", T30, re.I)) == 0 and len(re.findall("census", ADD, re.I)) == 0

# ---- loaded from earlier records ---------------------------------------------------------------------------------
D, N450D = val("M-014", "d"), val("M-014", "N_eff_450000")
F19, FHO = val("M-001", "2019", "F_max"), val("M-001", "hoessjer", "F_max")
F25, N25D = val("M-001", "2025", "F_max"), val("M-001", "2025", "N_eff")
N30, GF30, F30 = val("M-001", "3.0", "N_gen"), val("M-001", "3.0", "G_f"), val("M-001", "3.0", "F_max")
assert (D, N450D, F19, round(FHO, 2), N25D, round(F25, 2)) == (0.45, 202_500, 281.25, 126.56, 146_250.0, 91.41)
assert (N30, GF30, F30) == (252_000.0, 1321.59, 190.62)
T_DIP = val("M-925", "factor_two", "hom_additive_4_over_s")              # additive diploid sweep, s = 0.01, N_e = 1e4
assert T_DIP == 3961.4 and round(T_DIP / 2) == 1981                       # haploid / genic 1,981 (M-601): sweep time 2x

# ---- the d cut as spoken (GGR-14, gg4@01:51:25; gg4@01:52:03) ----------------------------------------------------
assert 450_000 * D == N450D
SPOKEN = 225_000
assert 450_000 / 2 == SPOKEN
over = SPOKEN / N450D - 1
assert round(100 * over, 1) == 11.1                                       # "like 225,000" is 11.1% high (R1: < 25%)
assert round(100 * (1 - D)) == 55                                         # "almost in half" / "in half": a 55% cut
near(F19 * D, FHO, 1e-3)                                                  # 2019 inputs: 281.25 -> 126.56
F25_ND = 325_000 / 1_600
assert F25_ND == 203.125 and round(F25_ND * D, 2) == round(F25, 2) == 91.41   # 2025: 203.13 -> 91.41
assert round(SPOKEN / 1_600, 2) == 140.62 and round(100 * (SPOKEN / 1_600 / FHO - 1), 1) == 11.1
near(0.5 / D - 1, over, 1e-12)                                            # "in half" leaves 0.5, 11.1% above 0.45

# ---- "75% of that is harmful" (GGR-24; B9's 3 harmful per neutral) -----------------------------------------------
assert 3 / (3 + 1) == 0.75

# ---- haploid against diploid fixation (3.0 s2 "No diploid masking"; gg4@02:05:58, 02:06:23) ----------------------
N, S = 10_000, 0.01


def simpson(f, a, b, n):
    h = (b - a) / n
    tot = f(a) + f(b)
    for i in range(1, n):
        tot += (4 if i % 2 else 2) * f(a + i * h)
    return tot * h / 3


def u_dip(h, n=400_000):
    """Kimura (1962): fitness 1, 1+hs, 1+s; M = s x(1-x)(h + (1-2h)x), V = x(1-x)/(2N); start p = 1/(2N)."""
    g = lambda x: math.exp(-2 * N * S * (2 * h * x + (1 - 2 * h) * x * x))
    return simpson(g, 0, 1 / (2 * N), 200) / simpson(g, 0, 1, n)


U_HAP = (1 - math.exp(-2 * S)) / (1 - math.exp(-2 * N * S))               # haploid N, M = s x(1-x), V = x(1-x)/N, p = 1/N
HS = (1, 0.5, 0.25, 0.1, 0)
U = {h: u_dip(h) for h in HS}
assert round(U_HAP, 4) == 0.0198
assert [round(U[h], 6) for h in HS] == [0.019752, 0.00995, 0.005084, 0.002309, 0.000798]
near(U[0.5], (1 - math.exp(-S)) / (1 - math.exp(-2 * N * S)), 1e-9)      # additive case has a closed form
per_mut = {h: U_HAP / U[h] for h in HS}
per_pop = {h: 2 * U[h] / U_HAP for h in HS}                               # 2N copies against N, same mu per copy
assert [round(per_mut[h], 2) for h in HS] == [1.0, 1.99, 3.9, 8.58, 24.82]
assert [round(per_pop[h], 3) for h in HS] == [1.995, 1.005, 0.513, 0.233, 0.081]
for h in (1, 0.5, 0.25):
    near(U[h], 2 * h * S, 0.02 * 2 * h * S)                                # u ~ 2hs within 2% (M-605's 2s at h = 1)
assert round(U[0.1] / (2 * 0.1 * S) - 1, 2) == 0.15                        # at h = 0.1 the homozygote term adds 15%

# ---- 3.0 s8.2: "reduces the achievable fixations by the same proportion" ----------------------------------------
HITCH = 4.1e-4 * 50_000
near(HITCH, 20.5, 1e-9)
BEN = 56.0 - HITCH
near(BEN, 35.5, 1e-9)
GF_BEN, GF_ALL_CP = 50_000 / BEN, 50_000 / 56.0
assert round(GF_BEN, 2) == 1408.45 and round(GF_ALL_CP, 2) == 892.86
share = HITCH / 56.0
assert round(100 * share, 1) == 36.6                                      # neutral share of LTEE clone-pair fixations
near(1 - GF_ALL_CP / GF_BEN, share, 1e-12)                                # clone-pair basis: achievable falls by that share
assert round(100 * (GF_BEN / GF30 - 1), 1) == 6.6                         # 3.0's mixed basis: 1,408.45 against 1,321.59
F_BEN = N30 / GF_BEN
assert round(F_BEN, 2) == 178.92 and round(N30 / 1_408, 2) == 178.98
assert round(100 * (F_BEN / (N30 / GF30) - 1), 1) == -6.2 and round(100 * (F_BEN / F30 - 1), 1) == -6.1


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
        if saved != out and (CAP is None or T30 is None):
            # raw files not held on this host: compare everything except the raw-dependent values (script hash included)
            assert _same(json.loads(saved), rec), f"{js.name} is stale; rerun with --write"
            print(f"{HERE.stem}: skip (raw not held): saved json compared except the raw-dependent values")
        else:
            assert saved == out, f"{js.name} is stale; rerun with --write"
    print(f"{HERE.stem}: all asserts pass")


finish({
    "object": "M-927",
    "variant_of": "M-103",
    "inputs": [
        {"name": "spoken d-cut generations", "value": [450_000, SPOKEN], "cite": "GGR-14, gg4@01:51:25"},
        {"name": "harmful per neutral", "value": 3, "cite": "GGR-24 (book, read aloud); B9"},
        {"name": "N, s for the fixation comparison", "value": [N, S], "cite": "illustrative; N_e = 1e4 as M-103, M-925"},
        {"name": "LTEE clone-pair fixations, hitchhiker rate, window", "value": [56.0, 4.1e-4, 50_000],
         "cite": "MITTENS 3.0 s4.3 (Q132)"},
    ],
    "values": {
        "d_cut": {"spoken_225000_over_202500_pct": 11.1, "cut_pct": 55, "2019_281.25_x_d": 126.56,
                  "2025_no_d": 203.13, "2025_with_d": 91.41, "spoken_at_G_f_1600": 140.62},
        "harmful_share": 0.75,
        "haploid_diploid": {"u_haploid": round(U_HAP, 6),
                            "u_diploid": {str(h): round(U[h], 6) for h in HS},
                            "per_mutation_haploid_over_diploid": {str(h): round(per_mut[h], 2) for h in HS},
                            "per_population_diploid_over_haploid": {str(h): round(per_pop[h], 3) for h in HS}},
        "same_proportion": {"hitchhikers": 20.5, "beneficial": 35.5, "gf_beneficial": 1408.45,
                            "gf_all_clone_pair": 892.86, "neutral_share_pct": 36.6, "gf_ben_over_3.0_pct": 6.6,
                            "ceiling_beneficial_only": 178.92, "ceiling_at_printed_1408": 178.98,
                            "ceiling_move_pct": -6.2},
        "quotes": {"map_rows": len(rows), "on_file": len(ON_FILE),
                   "on_file_exact_in_fetch": exact if CAP is not None else None,
                   "cue_offsets_s": offsets if CAP is not None else None,
                   "mittens_3_0_checked": T30 is not None},
    },
    "positions": {
        "day": {"reading": "the LTEE's advantages make it a ceiling; dropping neutrals cuts both sides",
                "holds": "no diploid masking is an advantage per new mutation for any h < 1 (1.99x additive, 24.8x "
                         "recessive) and per population for recessive alleles (0.51 at h = 0.25, 0.081 at h = 0); "
                         "the panel concedes it for no dominance; the spoken d figures are loose (225,000 against "
                         "202,500, 'half' against 55%)"},
        "critic": {"reading": "the required count is the adaptive one and the LTEE rate does not transfer",
                   "holds": "per population, additive diploids fix as fast as haploids (1.005) and dominant ones twice "
                            "as fast; 3.0's 'same proportion' needs the human neutral share to equal the LTEE's "
                            "(36.6% clone-pair; 6.2% on 3.0's mixed basis), and the beneficial-only ceiling is 178.92, "
                            "only 6.2% below the total"},
    },
    "notes": "The fixation probabilities are diffusion values for one new copy with s the haploid or homozygote "
             "advantage; they compare per mutation and per population at equal N and mu per copy, and leave out "
             "mate-finding, linkage and N_e differences. The 3.0 sentences are checked against VID-01's held copy "
             "when present. Day's book (GGR-22 to GGR-24, gg4@02:19:28) is not held, so the 75% is checked only for "
             "consistency with B9 on file.",
})
