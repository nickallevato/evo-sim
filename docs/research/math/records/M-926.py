#!/usr/bin/env python3
"""M-926 record (derivation): the arithmetic of window 1 (t=00:45:00 to 01:45:00) of Gutsick Gibbon with Zach Hancock,
Grayson, Jon, Dan and Maddie, "Six Scientists Roast One Racist Loser (Heartwarming) (Four Hours) (Hopecore)" (GG-4,
YouTube AqC1ZM4icms, 2026-10-13), that the library did not hold.

Object: docs/research/math/objects.yaml M-926 (identity, derivation, variant_of M-019). Source map
docs/research/math/sources/gutsick-gibbon-gg4-w1.md (locators gg4@HH:MM:SS = start of the caption cue in which the quote
begins, in the held copy sources/raw/vid01-2026-10-13/, fetched 2026-10-13 and re-hashed 2026-12-03).
Already settled elsewhere and only loaded here, not recomputed: MITTENS 3.0's 252,000 generations, G_f 1,322 (1,321.59 unrounded), ceiling
190.62 and shortfall 1,075,440 (printed 1,075,000), and the 2025 ceiling 91.41 and shortfall 218,803 (printed 219,780)
(M-001); the 2025 per-lineage requirement 20e6 and the s7.3 SNV-only 17.5e6 (M-008); the 3.0 mutator row, 2,407
achievable (Q17, M-008); Day's Haldane figures 1,083.33 without d and 487.5 with d (M-802) and the 300-generation interval
(M-801); G_f = 1,600 generations per fixation (M-003); 3,840 against the printed 38,400 (M-015).
The record asserts every number the D-41 item-8 window-1 review page states that is not in an earlier record:
- the relayed "the latest numbers make the problem 10 times worse" (gg4@00:54:37): 205e6 / 20e6 = 10.25 on the
  requirement; 1,075,440 / 218,803 = 4.92 on the shortfall (printed 1,075,000 / 219,780 = 4.89); between 3.0's headline
  and its own s7.3 row, 205e6 / 17.5e6 = 11.71 and 1,075,000 / 91,600 = 11.74;
- "roughly 20 million per lineage" = 40e6 / 2 (M-008); "largely that earlier conservative math": 17.5e6 is 12.5% below 20e6;
- the core equation as "divergence time over generation length" times "fixations per generation": 6.3e6 / 25 = 252,000
  and 252,000 / 1,322 = 190.62 (M-001; 190.68 at the unrounded 1,321.59), two numbers multiplied;
- the LLM's "roughly 1,600 selected fixations over the past 6 to 7 million years ... one substitution per 300
  generations" (gg4@01:37:05): 1,600 x 300 = 480,000 generations, i.e. 12.5-14.6 y per generation; at 20 y the 1/300
  budget over 6-7 My is 1,000-1,167 and at 25 y 800-933; 1,600 is +47.7% on Day's own 1,083 (no d) and 3.28x his 487.5
  (with d), so putting Day's figure in its place moves the LLM's ceiling -32% or -70%; 1,600 equals Day's G_f in
  generations per fixation (M-003);
- the panel's "approximately 1 to 2,000" positively selected alleles (read 1,000-2,000) against "20 million": 1e4-2e4,
  4.0-4.3 orders (against 205e6: 5.0-5.3; against 17.5e6: 3.9-4.2); against Day's own ceilings: 3.0 non-mutator 190.62
  (5.25-10.49x over), 2025 91.41 (10.9-21.9x), 3.0 mutator 2,407 (0.42-0.83x), Haldane with d 487.5 (2.05-4.10x), without
  d 1,083.33 (0.92-1.85x), and the 1/300 budget over 6-7 My at 20 y (0.86-2.00x);
- "170 years" / "over 150 years" of naturalists: 2026 - 1859 = 167.
Every quote in the source map's table is asserted to be in the map and, when this checkout holds the fetch, in the
fetched captions at the stated cue; the 16 quotes on file for the window are checked in quotes-critics.md as filed and
as exact substrings of the fetched captions.

Run: research/.venv/bin/python -I docs/research/math/records/M-926.py [--write]
Without --write it checks that M-926.json is current; --write saves it.
"""
import bisect, hashlib, html, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
REC = ROOT / "docs/research/math/records"
DATE = "2026-12-03"
MAP = "docs/research/math/sources/gutsick-gibbon-gg4-w1.md"
HELD = ROOT / "sources/raw/vid01-2026-10-13"
VTT = HELD / "AqC1ZM4icms.en.vtt"
QC = "docs/research/sources/quotes-critics.md"
SHA = {
    "AqC1ZM4icms.en.vtt": "aacdd0d9a93fa9dc368de9808df5536e7daee45bfc69c975fd44ff2bc72d4c14",
    "AqC1ZM4icms.info.json": "cce93066e6400dd18e63271d2bc979af498549831d14cc3c306385ec5b6be319",
    "AqC1ZM4icms.transcript.txt": "50c28ed95e66d520c0bd697db7926c630c489c02cf14018391a9280edc5d6b4a",
}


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


# ---- the held copy and the source sentences ------------------------------------------------------------------------
if HELD.exists():
    for name, h in SHA.items():
        assert hashlib.sha256((HELD / name).read_bytes()).hexdigest() == h, name
MAP_TEXT = (ROOT / MAP).read_text(encoding="utf-8")
for h in SHA.values():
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
        assert q.group(1) in CAP, (loc, q.group(1)[:60])
        assert loc == "gg4@" + cue_of(q.group(1)), (loc, cue_of(q.group(1)))
    assert "00:45:00" <= loc[4:] <= "01:45:00", loc
N_ROWS = 50
assert len(rows) == N_ROWS, len(rows)

# quotes on file for the window (brief owner-D41-analyst-10): filed locator; all 16 are exact substrings of the fetch
ON_FILE = {"GGR-36": "00:50:24", "GGR-37": "00:50:45", "GGR-01": "01:06:15", "GGR-02": "01:06:35", "GGR-03": "01:06:55",
           "GGR-04": "01:06:15", "GGR-05": "01:07:15", "GGR-06": "01:07:38", "GGR-07": "01:07:59", "GGR-45": "01:22:28",
           "GGR-38": "01:22:49", "GGR-39": "01:23:13", "GGR-08": "01:38:29", "GGR-09": "01:38:29", "GGR-10": "01:38:50",
           "GGR-40": "01:44:00"}
qc = (ROOT / QC).read_text(encoding="utf-8")
exact = 0
for k, floc in ON_FILE.items():
    m = re.search(r"- \*\*" + k + r"\*\* \| t=" + floc + r" \|[^\n]*\n\s*> \"(.*?)\"\n", qc)
    assert m, k
    if CAP is not None:
        assert m.group(1) in CAP, k
        exact += 1
assert len(ON_FILE) == 16
if CAP is not None:
    assert exact == 16

# ---- loaded from earlier records ---------------------------------------------------------------------------------
N30, GF30, F30 = val("M-001", "3.0", "N_gen"), val("M-001", "3.0", "G_f"), val("M-001", "3.0", "F_max")
SF30, SF30P = val("M-001", "3.0", "shortfall"), val("M-001", "3.0", "printed")
F25, SF25, SF25P = val("M-001", "2025", "F_max"), val("M-001", "2025", "shortfall_unrounded"), val("M-001", "2025", "shortfall_printed")
R25, RSNV = val("M-008", "required_2025_per_lineage"), val("M-008", "required_3_0_per_lineage")
H_D, H_NOD = val("M-802", "fixations_exact"), val("M-802", "fixations_without_d")
HAL = val("M-801", "interval_generations")
GF1600 = val("M-003", "1600", "value")
assert (N30, round(F30, 2), SF30, SF30P) == (252_000.0, 190.62, 1_075_440.0, 1_075_000)
assert (round(F25, 2), SF25, SF25P) == (91.41, 218_803.0, 219_780)
assert (R25, RSNV, H_D, H_NOD, HAL, GF1600) == (20_000_000, 17_500_000, 487.5, 1083.33, 300.0, 1600)
assert (val("M-015", "mutations"), val("M-015", "printed_mutations")) == (3840.0, 38400)
MUT = 2_407                                                              # Q17: "At 105 gen/fix (mutator): 2,407 achievable."
REQ30 = 205e6                                                            # Q01: 410 million halved per lineage
SNV_SF = 91_600                                                          # Q17: "Shortfall: 91,600x."

# ---- the core equation (gg4@01:06:46-01:06:58; M-001) --------------------------------------------------------------
assert 6.3e6 / 25 == N30                                                 # "divergence time over generation length"
near(N30 / 1_322, F30, 0.005)                                            # times fixations per generation (1/1,322, as printed)
assert round(N30 / GF30, 2) == 190.68                                    # the unrounded 60,000/45.4 gives 190.68

# ---- "roughly 20 million per lineage" and "largely that earlier conservative math" (gg4@00:53:55, 00:55:18) --------
assert 40e6 / 2 == R25
near(RSNV / R25 - 1, -0.125, 1e-12)

# ---- "the latest numbers make the problem 10 times worse" (gg4@00:54:37; relay, Day's words not on file) ---------
near(REQ30 / R25, 10.25, 1e-12)                                          # on the requirement
r_sf = SF30 / SF25
r_sfp = SF30P / SF25P
assert round(r_sf, 2) == 4.92 and round(r_sfp, 2) == 4.89                # on the shortfall, unrounded and printed
assert round(REQ30 / RSNV, 2) == 11.71 and round(SF30P / SNV_SF, 2) == 11.74   # 3.0 headline against its own s7.3 row

# ---- the LLM's Haldane ceiling (gg4@01:37:05; relay of an LLM, rule U) ---------------------------------------------
LLM_F = 1_600
gens_needed = LLM_F * HAL
assert gens_needed == 480_000
y_lo, y_hi = 6e6 / gens_needed, 7e6 / gens_needed
assert round(y_lo, 1) == 12.5 and round(y_hi, 1) == 14.6                 # years per generation the 1,600 implies


def budget(years, g):
    return years / g / HAL


b20 = (budget(6e6, 20), budget(7e6, 20))
b25 = (budget(6e6, 25), budget(7e6, 25))
assert (round(b20[0]), round(b20[1])) == (1_000, 1_167) and (round(b25[0]), round(b25[1])) == (800, 933)
assert round(100 * (LLM_F / H_NOD - 1), 1) == 47.7                       # +47.7% on Day's 1,083 without d
assert round(LLM_F / H_D, 2) == 3.28                                     # 3.28x his 487.5 with d
assert round(100 * (H_NOD / LLM_F - 1)) == -32 and round(100 * (H_D / LLM_F - 1)) == -70   # R1 move on the LLM's number
assert LLM_F == GF1600                                                   # the number is Day's G_f, generations per fixation

# ---- "approximately 1 to 2,000" positively selected against "20 million" (gg4@01:41:23, 01:41:59) ----------------
ADA = (1_000, 2_000)                                                     # reading "one to two thousand"; uncited (rule F)
assert (R25 / ADA[1], R25 / ADA[0]) == (1e4, 2e4)
oom = lambda req: (round(math.log10(req / ADA[1]), 2), round(math.log10(req / ADA[0]), 2))
assert oom(R25) == (4.0, 4.3) and oom(REQ30) == (5.01, 5.31) and oom(RSNV) == (3.94, 4.24)
over = lambda ceil: (round(ADA[0] / ceil, 2), round(ADA[1] / ceil, 2))
assert over(F30) == (5.25, 10.49)                                        # 3.0 non-mutator, 190.62
assert over(F25) == (10.94, 21.88)                                       # 2025, 91.41
assert over(MUT) == (0.42, 0.83)                                         # 3.0 mutator row, 2,407
assert over(H_D) == (2.05, 4.1)                                          # Day's Haldane with d, 487.5
assert over(H_NOD) == (0.92, 1.85)                                       # Day's Haldane without d, 1,083.33
assert (round(ADA[0] / b20[1], 2), round(ADA[1] / b20[0], 2)) == (0.86, 2.0)   # 1/300 over 6-7 My at 20 y

# ---- "170 years" (gg4@01:05:09; Q81) and "over 150 years" (gg4@00:47:18) -------------------------------------------
assert 2026 - 1859 == 167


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
        if saved != out and (CAP is None):
            # raw files not held on this host: compare everything except the raw-dependent values (script hash included)
            assert _same(json.loads(saved), rec), f"{js.name} is stale; rerun with --write"
            print(f"{HERE.stem}: skip (raw not held): saved json compared except the raw-dependent values")
        else:
            assert saved == out, f"{js.name} is stale; rerun with --write"
    print(f"{HERE.stem}: all asserts pass")


finish({
    "object": "M-926",
    "variant_of": "M-019",
    "inputs": [
        {"name": "required, 2025 and 3.0", "value": [R25, REQ30], "cite": "gg4@00:53:55, gg4@00:59:35; M-008, Q01"},
        {"name": "LLM ceiling, interval, span (y)", "value": [LLM_F, HAL, [6e6, 7e6]], "cite": "gg4@01:37:05 (LLM output read aloud)"},
        {"name": "positively selected alleles, as read", "value": list(ADA), "cite": "gg4@01:41:23 ('approximately 1 to 2,000'; uncited)"},
        {"name": "year of the Origin", "value": 1859, "cite": "for '170 years' (Q81) and 'over 150 years'"},
    ],
    "values": {
        "ten_times_worse": {"requirement_205M_over_20M": 10.25, "shortfall_unrounded": round(r_sf, 2),
                            "shortfall_printed": round(r_sfp, 2), "headline_over_snv_requirement": 11.71,
                            "headline_over_snv_shortfall_printed": 11.74},
        "snv_row_below_2025_pct": -12.5,
        "llm_haldane": {"generations_for_1600": gens_needed, "years_per_gen": [round(y_lo, 1), round(y_hi, 1)],
                        "budget_6_7My_at_20y": [round(b20[0]), round(b20[1])],
                        "budget_6_7My_at_25y": [round(b25[0]), round(b25[1])],
                        "over_day_no_d_pct": 47.7, "over_day_with_d": 3.28, "r1_move_pct": [-32, -70], "equals_day_G_f": True},
        "adaptive_1000_2000": {"orders_below_20M": [4.0, 4.3], "orders_below_205M": [5.01, 5.31],
                               "orders_below_17.5M": [3.94, 4.24],
                               "over_ceiling": {"3.0_nonmutator_190.62": [5.25, 10.49], "2025_91.41": [10.94, 21.88],
                                                "3.0_mutator_2407": [0.42, 0.83], "haldane_d_487.5": [2.05, 4.1],
                                                "haldane_no_d_1083": [0.92, 1.85], "one_per_300_6_7My_20y": [0.86, 2.0]}},
        "years_since_origin": 167,
        "quotes": {"map_rows": len(rows), "on_file": len(ON_FILE), "on_file_exact_in_fetch": exact if CAP is not None else None},
    },
    "positions": {
        "day": {"reading": "separating neutral from selected substitutions does not close the gap",
                "holds": "on the panel's own 1,000-2,000 adaptive fixations, the 3.0 non-mutator ceiling (190.62) is 5.25-10.49x "
                         "short and the 2025 ceiling 10.94-21.88x; the LLM answered a 1,600-fixation ceiling Day never stated "
                         "(1,600 is his G_f; his Haldane figures are 1,083 and 487.5)"},
        "critic": {"reading": "the required count is the adaptive one",
                   "holds": "1,000-2,000 is 4.0-4.3 orders below 20M and 5.0-5.3 below 205M; it sits within the 1/300 budget over "
                            "6-7 My at 20 y (0.86-2.0x), within Day's no-d Haldane figure (0.92-1.85x) and under the 3.0 mutator "
                            "row (0.42-0.83x); '10 times worse' is 10.25 on the base-pair requirement, which is about 10x the "
                            "event count (M-011)"},
    },
    "notes": "'1 to 2,000' is read as one to two thousand; the speaker cites 'the literature' without a reference, so the "
             "input is unverifiable (rule F) and the ratios are conditional on it. Day's ceilings are LTEE-derived (M-003, "
             "M-103); whether they transfer is not settled here. '10 times worse' is the host's relay; Day's own words are "
             "not on file, so which ratio he meant (10.25 on the requirement, 4.9 on the shortfall) cannot be told.",
})
