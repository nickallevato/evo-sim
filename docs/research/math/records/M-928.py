#!/usr/bin/env python3
"""M-928 record (derivation): the arithmetic of window 3 (t=00:00:00 to 00:45:00 and 02:20:00 to 04:14:02) of Gutsick
Gibbon with Zach Hancock, Grayson, Jon, Dan and Maddie, "Six Scientists Roast One Racist Loser (Heartwarming) (Four
Hours) (Hopecore)" (GG-4, YouTube AqC1ZM4icms, 2026-10-13), that the library did not hold.

Object: docs/research/math/objects.yaml M-928 (identity, derivation, variant_of M-212). Source map
docs/research/math/sources/gutsick-gibbon-gg4-w3.md (locators gg4@HH:MM:SS = start of the caption cue in which the quote
begins, in the held copy sources/raw/vid01-2026-10-13/, fetched 2026-10-13 and re-hashed 2026-12-03). MITTENS 3.0 is
read from check VID-01's sha256-matched copy of Z23003785, sources/raw/vid01-score-2026-10-13/ (main.pdf 22bb4ef8...).
Already settled elsewhere and only loaded here, not recomputed: the 2019, 2025 and 3.0 ceilings and shortfalls (M-001);
1,600 = 40,000/25 and 1,587 (M-003); 38.4, 4.1e-4 and their ratio 93,659 (M-006); the supermutator arithmetic 3,840,
384, 0.68 and 0.021 (M-015); 9,676,800 = 38.4 x 252,000 and 76.8 (M-212); Lynch's fitness-halving years (M-222).
The record asserts every number the D-41 item-8 window-3 review page states that is not in an earlier record:
- the host's 2019 formula on the 2025 count (gg4@00:17:44, 00:19:37): 20e6 / 281.25 = 71,111;
- the effectively-neutral threshold behind gg4@02:20:46: 1 / (2 x 1e4) = 5e-5;
- the panel's LTEE-count pairings (gg4@02:30:29 to 02:31:13): 60,000 / 25 = 2,400; 600 - 25 = 575; 3.0's non-mutator
  table (s4.1) has five populations, counts 0 to 68, 227 in all at 60K and mean 45.4;
- k = mu L as spoken (gg4@02:36:23, 02:36:37): 4e6 x 1e-10 = 4e-4 (2.4% below 4.1e-4); 3.2e9 x 1e-8 = 32; 32 / 4e-4 =
  80,000;
- the neutral count per lineage at 38.4 per generation over 252,000, 325,000 and 450,000 generations (9.68M, 12.48M,
  17.28M) against 17.5M and 20M, and 76.8 x 450,000 = 34.56M (gg4@02:37:49, 02:41:22);
- the 98% (gg4@02:54:30): 3e9 x 0.02 = 6e7; 3e9 x 0.0123 = 3.69e7; ratio 1.63;
- the fastest counting rule (gg4@03:00:32): 252,000 / 523 = 481.84; shortfalls 425,456 (205e6) and 36,319 (17.5e6);
  1,075,440 / 425,456 = 2.53;
- 3.0's "drift alone could accomplish 4–13 neutral fixations" (gg4@03:04:08): 252,000 / 66,000 = 3.82 and 252,000 /
  20,000 = 12.6;
- the 38,400 slip as spoken (GGR-31 to GGR-34, gg4@03:46:27, 03:46:44): 38,400 / 3,840 = 10; "like 3,800" is 1.04% low;
  3e9 x 1e-8 x 100 = 3,000; (1 - 1.2e-6)^3.2e9 = e^-3,840.0; log10 e^-384 = -166.8 and log10 e^-3,840 = -1,667.7;
  "load" occurs 0 times in 3.0 and its addendum, and neither 38,400 nor 3,840 in the addendum;
- the book's "about 80 years. Four generations." (gg4@04:05:16): 80 / 4 = 20; Lynch's 338 and 3,457 years are 4.2x and
  43.2x longer.
Every quote in the source map's table is asserted to be in the map and, when this checkout holds the fetch, in the
fetched captions at the stated cue; the five quotes on file for the window (GGR-31 to GGR-35) are checked in
quotes-critics.md as filed and as exact substrings of the fetched captions; the 3.0 sentences the map cites are checked in
the held 3.0 text when present.

Run: research/.venv/bin/python -I docs/research/math/records/M-928.py [--write]
Without --write it checks that M-928.json is current; --write saves it.
"""
import bisect, hashlib, html, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-12-03"
MAP = "docs/research/math/sources/gutsick-gibbon-gg4-w3.md"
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
    """(cue start, text) in order, rolling duplicates dropped, tags removed, entities unescaped (as M-926, M-927)."""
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
    t = loc[4:]
    assert "00:00:00" <= t < "00:45:00" or "02:20:00" <= t <= "04:14:02", loc
N_ROWS = 71
assert len(rows) == N_ROWS, len(rows)

# quotes on file for the window (brief owner-D41-analyst-12): filed locator; all five are exact substrings of the fetch
ON_FILE = {"GGR-31": "03:44:42", "GGR-32": "03:46:25", "GGR-33": "03:46:03", "GGR-34": "03:46:03", "GGR-35": "03:45:22"}
qc = (ROOT / QC).read_text(encoding="utf-8")
exact, offsets = 0, {}
for k, floc in ON_FILE.items():
    m = re.search(r"- \*\*" + k + r"\*\* \| t=" + floc + r" \|[^\n]*\n\s*> \"(.*?)\"\n", qc)
    assert m, k
    assert f'"{m.group(1)}" ({k})' in MAP_TEXT, k                        # all five mapped as filed
    if CAP is not None:
        assert m.group(1) in CAP, k
        exact += 1
        offsets[k] = secs(cue_of(m.group(1))) - secs(floc)
assert len(ON_FILE) == 5
if CAP is not None:
    assert exact == 5
    assert min(offsets.values()) == 4 and max(offsets.values()) == 18 and offsets["GGR-35"] == 18

# ---- MITTENS 3.0 as held by check VID-01 (rule U checks) -----------------------------------------------------------
T30, TABLE = None, None
if M30.exists():
    for name, h in SHA30.items():
        assert hashlib.sha256((M30 / name).read_bytes()).hexdigest() == h, name
    RAW = (M30 / "main.txt").read_text(encoding="utf-8")
    T30 = re.sub(r"\s+", " ", RAW)
    ADD = (M30 / "addendum.txt").read_text(encoding="utf-8")
    for s in ["A 100-fold increase in mutation rate in the human genome would produce approximately 38,400 mutations "
              "per individual per generation (3.2 × 10⁹ bp × 1.2 × 10⁻⁸ × 100).",
              "obtained independently by parent-offspring trio sequencing — are consistent with one another and with "
              "the accumulated divergence",
              "Ara-2 achieved negative net fixations", "−906 by clone-pair analysis",
              "were not fixed one at a time in strict sequence", "The 1,322 gen/fix rate is not a sequential rate",
              "It is the total throughput", "multiple sweeps competing and completing simultaneously",
              "Not all fixations are adaptive.", "drift alone could accomplish 4–13 neutral fixations",
              "Vox Day and Claude Athos", "No recombination overhead.", "all founded from the same ancestral clone (REL606)",
              "The fixation rate decelerates over time",
              "the remaining beneficial mutations have smaller effects, take longer to sweep",
              "(Day and Athos 2025, Appendix D)", "The drift channel is not slow. It is off."]:
        assert s in T30, s
    assert T30.count("38,400") == 1 and "38,400" not in ADD and "3,840" not in ADD   # s6.4's slip, uncorrected (no SC)
    assert len(re.findall(r"\bload\b", T30, re.I)) == 0 and len(re.findall(r"\bload\b", ADD, re.I)) == 0
    a, b = RAW.index("4.1 Fixation Counts by Population and Timepoint"), RAW.index(" Average")
    TABLE = {r[0]: [int(x) for x in r[1:]] for r in
             (l.split() for l in RAW[a:b].split("\n")) if r and re.fullmatch(r"Ara[+-]\d", r[0])}
    assert sorted(TABLE) == ["Ara+2", "Ara+4", "Ara+5", "Ara-5", "Ara-6"] and all(len(v) == 6 for v in TABLE.values())
    cells = [x for v in TABLE.values() for x in v]
    assert (min(cells), max(cells)) == (0, 68) and TABLE["Ara+5"][5] == 0 and TABLE["Ara+4"][5] == 68
    at60 = sum(v[5] for v in TABLE.values())
    assert at60 == 227 and at60 / 5 == 45.4                                # "0 to 68"; mean 45.4 as printed

# ---- loaded from earlier records ---------------------------------------------------------------------------------
F19, SH19 = val("M-001", "2019", "F_max"), val("M-001", "2019", "shortfall_per_lineage")
SH25 = val("M-001", "2025", "shortfall_unrounded")
N30, SH30 = val("M-001", "3.0", "N_gen"), val("M-001", "3.0", "shortfall")
assert (F19, round(SH19), SH25, N30, SH30) == (281.25, 53_333, 218_803.0, 252_000.0, 1_075_440.0)
assert val("M-003", "1600", "value") == 1600 and val("M-003", "1587", "value") == 1587.3
U_H, U_E, KAPPA = val("M-006", "U_h"), val("M-006", "U_E"), val("M-006", "kappa")
assert (U_H, U_E, round(KAPPA, 1)) == (38.4, 4.1e-4, 93_658.5)            # printed 93,659
assert (val("M-015", "mutations"), val("M-015", "printed_mutations"), val("M-015", "deleterious")) == (3840.0, 38400, 384.0)
assert (round(val("M-015", "fitness_s0.001"), 2), round(val("M-015", "fitness_s0.01"), 3)) == (0.68, 0.021)
DD, H76 = val("M-212", "counts", "dd_haploid"), val("M-212", "hancock_per_gen")
assert (DD, H76) == (9_676_800.0, 76.8)
LY = val("M-222", "lynch_years_W0.5_W0.1")
L_LO, L_HI = LY["0.05"][0], LY["0.005"][0]
assert (round(L_LO), round(L_HI)) == (338, 3457)

# ---- the host's 2019 formula on the 2025 count (gg4@00:17:44, 00:19:37) ------------------------------------------
assert 9e6 / 20 == 450_000 and 450_000 * 1 / 1_600 == F19
MIXED = 20e6 / F19
assert round(MIXED) == 71_111                                             # against 2019's 53,333 and 2025's 218,803

# ---- effectively neutral (gg4@02:20:46, implicit premise) ---------------------------------------------------------
assert 1 / (2 * 10_000) == 5e-5

# ---- the panel's LTEE-count pairings (gg4@02:30:29 to 02:31:13) ---------------------------------------------------
assert 40_000 / 25 == 1_600 and 60_000 / 25 == 2_400 and 600 - 25 == 575
assert round(60_000 / (189 / 5), 1) == 1587.3

# ---- k = mu L as spoken (gg4@02:35:40 to 02:37:18) ----------------------------------------------------------------
EC = 4e6 * 1e-10
near(EC, 4e-4, 1e-15)
assert round(100 * (1 - EC / U_E), 1) == 2.4                              # 2.4% below 3.0's 4.1e-4 (Q132)
assert 4e6 * 2.5e-7 == 1.0                                                # "less than one" for any rate below 2.5e-7
HU = 3.2e9 * 1e-8
near(HU, 32, 1e-9)
assert round(HU / EC) == 80_000 and round(3.2e9 * 1.2e-8, 6) == U_H
assert 2 * U_H == H76                                                     # 70-80 is 2 mu L; one lineage gets mu L

# ---- the neutral count per lineage (gg4@02:37:49, 02:41:22) -------------------------------------------------------
SPANS = (252_000, 325_000, 450_000)
COUNT = {n: U_H * n for n in SPANS}
near(COUNT[252_000], DD, 1e-6)
assert [round(COUNT[n]) for n in SPANS] == [9_676_800, 12_480_000, 17_280_000]
assert [round(COUNT[n] / 17.5e6, 2) for n in SPANS] == [0.55, 0.71, 0.99]
assert [round(COUNT[n] / 20e6, 2) for n in SPANS] == [0.48, 0.62, 0.86]
TWO = H76 * 450_000
assert round(TWO) == 34_560_000 and round(TWO / 20e6, 2) == 1.73

# ---- the 98% (gg4@02:54:30) ---------------------------------------------------------------------------------------
D98, DCSAC = 3e9 * 0.02, 3e9 * 0.0123
near(D98, 6e7, 1e-6)
near(DCSAC, 3.69e7, 1e-6)
assert round(D98 / DCSAC, 2) == 1.63 and round(100 * (1 - 0.0123), 2) == 98.77

# ---- the fastest counting rule (gg4@03:00:32; M-503's 523 to 1,587) -----------------------------------------------
F523 = N30 / 523
assert round(F523, 2) == 481.84
SH523, SH523_SNV = 205e6 / F523, 17.5e6 / F523
assert (round(SH523), round(SH523_SNV)) == (425_456, 36_319)
assert round(SH30 / SH523, 2) == 2.53

# ---- 3.0's "drift alone could accomplish 4–13 neutral fixations" (gg4@03:04:08) -----------------------------------
LO, HI = N30 / 66_000, N30 / 20_000
assert (round(LO, 2), round(HI, 1)) == (3.82, 12.6) and (round(LO), round(HI)) == (4, 13)

# ---- the 38,400 slip as spoken (GGR-31 to GGR-35, gg4@03:46:27, 03:46:44) ----------------------------------------
PROD = 3.2e9 * 1.2e-8 * 100
near(PROD, 3_840, 1e-6)
assert round(38_400 / PROD, 9) == 10                                      # Day's printed product is exactly 10x
assert round(100 * (38_400 / PROD - 1)) == 900                            # R1 on Day: +900%, both fitnesses move (M-015)
assert round(100 * (3_800 / PROD - 1), 2) == -1.04                        # the panel's "like 3,800": slip, then SC
near(3e9 * 1e-8 * 100, 3_000, 1e-6)                                       # order 1e3 against Day's order 1e4
assert math.floor(math.log10(3_000)) == 3 and math.floor(math.log10(38_400)) == 4
LNP = 3.2e9 * math.log1p(-1.2e-6)
assert round(LNP, 1) == -3840.0                                           # (1 - mu)^L = e^-3,840.0 at the 100x rate
L384, L3840 = -384 / math.log(10), -3_840 / math.log(10)
assert (round(L384, 1), round(L3840, 1)) == (-166.8, -1667.7)
assert f"{math.exp(-384):.1e}" == "1.7e-167"

# ---- the book's "about 80 years. Four generations." (gg4@04:05:16) ------------------------------------------------
assert 80 / 4 == 20
assert (round(L_LO / 80, 1), round(L_HI / 80, 1)) == (4.2, 43.2)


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
    "object": "M-928",
    "variant_of": "M-212",
    "inputs": [
        {"name": "2019 span and ceiling; 2025 count", "value": [450_000, F19, 20e6], "cite": "M-001, M-008; gg4@00:19:37"},
        {"name": "panel's LTEE counts", "value": [25, 60_000, 600], "cite": "gg4@02:30:29 to 02:31:13"},
        {"name": "spoken genome sizes and per-site rates", "value": [[4e6, 1e-10], [3.2e9, 1e-8]],
         "cite": "gg4@02:36:23, 02:36:37 (the E. coli exponent is cut off in the captions)"},
        {"name": "Day's per-genome supply and spans", "value": [U_H, list(SPANS)], "cite": "Q135; M-001"},
        {"name": "98% and CSAC's 1.23%", "value": [0.02, 0.0123], "cite": "gg4@02:54:30 (book); M-010"},
        {"name": "fastest non-mutator counting rule", "value": 523, "cite": "M-503"},
        {"name": "3.0's human N_e range as drift fixation times", "value": [20_000, 66_000], "cite": "Q137 (s8.2)"},
        {"name": "s6.4 inputs and the spoken 3,800", "value": [3.2e9, 1.2e-8, 100, 3_800], "cite": "Q135; GGR-31"},
        {"name": "book's extinction time", "value": [80, 4], "cite": "gg4@04:05:16 (book, read aloud)"},
    ],
    "values": {
        "mixed_2019_shortfall": round(MIXED),
        "neutral_threshold_Ne_1e4": 5e-5,
        "ltee_pairings": {"60000_over_25": 2_400, "600_minus_25": 575,
                          "table_min_max": [0, 68] if TABLE else None, "table_sum_60K": 227 if TABLE else None},
        "k_mu_L": {"ecoli_spoken": EC, "ecoli_below_4.1e-4_pct": 2.4, "human_spoken": 32.0,
                   "ratio_spoken": 80_000, "two_mu_L": H76},
        "neutral_count_per_lineage": {str(n): round(COUNT[n]) for n in SPANS},
        "over_17.5M": [round(COUNT[n] / 17.5e6, 2) for n in SPANS],
        "over_20M": [round(COUNT[n] / 20e6, 2) for n in SPANS],
        "two_lineage_450k": round(TWO),
        "ninety_eight": {"at_2pct": D98, "at_1.23pct": DCSAC, "ratio": 1.63},
        "fastest_rule": {"F_max": 481.84, "shortfall_205M": round(SH523), "shortfall_17.5M": round(SH523_SNV),
                         "against_3.0": 2.53},
        "drift_alone_4_13": [round(LO, 2), round(HI, 1)],
        "slip_38400": {"product": 3840, "printed_over_product": 10, "r1_day_pct": 900, "spoken_3800_pct": -1.04,
                       "order_check": 3000, "one_minus_mu_to_L_ln": -3840.0, "log10_e_-384": -166.8,
                       "log10_e_-3840": -1667.7, "load_in_3.0_and_addendum": 0 if T30 else None},
        "extinction_80y": {"years_per_gen": 20, "lynch_over_80": [4.2, 43.2]},
        "quotes": {"map_rows": len(rows), "on_file": len(ON_FILE),
                   "on_file_exact_in_fetch": exact if CAP is not None else None,
                   "cue_offsets_s": offsets if CAP is not None else None,
                   "mittens_3_0_checked": T30 is not None},
    },
    "positions": {
        "day": {"reading": "the LTEE G_f is a measured throughput; every fixation rides a sweep; s6.4's direction",
                "holds": "the critics' load formula, adopted, gives e^-384 and strengthens 'functionally dead'; the "
                         "neutral count at mu L per lineage is 9.68M-17.28M, below 20M, so 'way more' fails; the panel "
                         "pairs 25 with 60,000 (2,400) and the fastest counting rule still leaves 425,456-fold"},
        "critic": {"reading": "the required count is the adaptive one; drift is counted wrongly; the slip is real",
                   "holds": "38,400 is 10x the product of its own inputs, uncorrected in 3.0 and its addendum; k = mu "
                            "gives 9.68M-17.28M per lineage against 3.0's 4-13 by drift alone; the 2019 formula on the "
                            "2025 count is 71,111-fold short only if every difference must be selected"},
    },
    "notes": "The window's numbers are compared with Day's own inputs; the per-lineage neutral count uses mu L with L "
             "the haploid genome (one lineage), and 2 mu L = 76.8 is the per-diploid count or the two-lineage "
             "divergence rate. The E. coli exponent is cut off in the captions and 1e-10 is the reading that gives "
             "3.0's 4.1e-4. Day's book (gg4@02:39:10, 02:54:30, 03:44:29, 04:05:16) is not held, so its numbers are "
             "checked only for internal consistency.",
})
