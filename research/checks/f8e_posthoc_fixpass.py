"""F8e / M-505 fix pass: POST HOC descriptive arithmetic for review items C-1, C-2 and K-1. Stdlib only.

Status: POST HOC. Written 2026-12-11 for the fix pass of R4-F8e.md (brief
research/checks/briefs/F8e-fix-pass.md, 92aa6db), after the registered run and analysis
(f8e_m505_dfe.py, 33f744e; raw collected in 6837319), after the write-up (6a5e5cf) and after the
combined review (REVIEW-R4-F8e-combined.md, a07473c), which already printed the numbers below from
the reviewer's own uncommitted script. Nothing here is blind. It reproduces the reviewer's numbers
from committed code and the committed raw file. No band, score or verdict depends on them; the
registered scores stand (lead ruling, C-1 accepted).

Input: research/checks/results/raw/f8e_main.jsonl only (header line skipped). Cell mean and SE as in
the registered summarize(): SE = sample sd (n - 1) / sqrt(n). Exponent and delta-method SE as in the
registered exponent(): a = ln(r_hi / r_lo) / ln 100. R_int SE is taken as R_int * SE(rate) / rate,
which needs no k0 (the R_int values themselves are quoted from f8e_chain.out, not recomputed here).

What it prints (JSON)
- C-1: d = a(0.003) - a(0.03) per map mode (line36.8, line1.5, clonal) on both pairs (0.32 -> 32 and
  3.2 -> 320), se_d = sqrt(se1^2 + se2^2); the linkage-specific part d(line36.8) - d(clonal) and its SE.
- C-1 (matched k0): the clonal R_int comparison at k0 ~ 1.8-1.9 (0.003 MU320 vs 0.03 MU32) as a z.
- C-2: the low-k0 matched comparison on line36.8 (0.003 MU32 vs 0.03 MU3.2) in combined SE.
- K-1: a(line36.8, 0.32 -> 32) at 0.03 minus 2 SE, against the 0.90 A-C threshold.

Expectations (each side; both read the reviewer's numbers first)
- Reviewer (post hoc, REVIEW C-1/C-2/K-1): d decisive pair 0.247 +- 0.007 (line36.8), 0.271 +- 0.007
  (line1.5), 0.169 +- 0.018 (clonal); 0.32 -> 32: 0.069 +- 0.013, 0.192 +- 0.018, 0.179 +- 0.033.
  Linkage part +0.078 +- 0.020 (decisive), -0.110 +- 0.035 (0.32 -> 32). Clonal matched-k0 z = 7.9.
  Low-k0 gap 1.04 combined SE. K-1: 0.924 - 2 x 0.0067 = 0.911 >= 0.90.
- Day side reads the clonal d as "the direction is not a linkage effect, so it does not credit the
  critics' linkage mechanism". Critic side reads the +0.08 decisive-pair linkage part as "linkage still
  adds to the direction on the human-map pair". Neither reading is scored here.

Resources: one process, < 20 MB, < 1 s. Run locally:
    research/.venv/bin/python -I research/checks/f8e_posthoc_fixpass.py \
        > research/checks/results/raw/f8e_posthoc_fixpass.json
"""
import json
import math
import pathlib
import statistics

RAW = pathlib.Path(__file__).resolve().parent / "results" / "raw" / "f8e_main.jsonl"
MODES = ("line36.8", "line1.5", "clonal")
PAIRS = ((0.32, 32), (3.2, 320))
MEANS = (0.003, 0.03)


def load():
    by = {}
    for line in RAW.read_text().splitlines():
        r = json.loads(line)
        if "label" not in r:
            continue
        by.setdefault(r["label"], {})[r["rep"]] = r["res"]["rate"]
    S = {}
    for lab, reps in by.items():
        x = [reps[k] for k in sorted(reps)]
        S[lab] = (statistics.mean(x), statistics.stdev(x) / math.sqrt(len(x)), len(x))
    return S


def lab(mp, mu, mean):
    return "E|%s|M2000|MU%g|m%g" % (mp, mu, mean)


def expo(S, mp, mean, lo, hi):
    (r1, s1, _), (r2, s2, _) = S[lab(mp, lo, mean)], S[lab(mp, hi, mean)]
    return math.log(r2 / r1) / math.log(100), math.sqrt((s1 / r1) ** 2 + (s2 / r2) ** 2) / math.log(100)


def rel(S, mp, mu, mean):
    r, s, _ = S[lab(mp, mu, mean)]
    return s / r   # relative SE; R_int SE = R_int * this


def main():
    S = load()
    out = {"status": "post hoc, descriptive only; no band, score or verdict depends on these",
           "n_cells": len(S), "n_per_cell": sorted({v[2] for v in S.values()})}
    d = {}
    for lo, hi in PAIRS:
        key = "%g->%g" % (lo, hi)
        d[key] = {}
        for mp in MODES:
            a3, e3 = expo(S, mp, 0.003, lo, hi)
            a30, e30 = expo(S, mp, 0.03, lo, hi)
            d[key][mp] = dict(a_003=round(a3, 4), se_003=round(e3, 4), a_03=round(a30, 4), se_03=round(e30, 4),
                              d=round(a3 - a30, 4), se_d=round(math.hypot(e3, e30), 4))
        L, C = d[key]["line36.8"], d[key]["clonal"]
        d[key]["linkage_part_line36.8_minus_clonal"] = dict(
            value=round(L["d"] - C["d"], 4), se=round(math.hypot(L["se_d"], C["se_d"]), 4))
    out["C-1_direction_by_mode"] = d

    # R_int values as printed in f8e_chain.out (quoted, not recomputed: k0 needs E[u])
    R = {("line36.8", 32, 0.003): 0.941, ("line36.8", 3.2, 0.03): 0.978,
         ("clonal", 320, 0.003): 0.119, ("clonal", 32, 0.03): 0.049}

    def cmp(c1, c2):
        a, b = R[c1], R[c2]
        sa, sb = a * rel(S, *c1), b * rel(S, *c2)
        return dict(R1=a, se1=round(sa, 4), R2=b, se2=round(sb, 4),
                    diff=round(a - b, 4), combined_se=round(math.hypot(sa, sb), 4),
                    z=round((a - b) / math.hypot(sa, sb), 2))
    out["C-1_matched_k0_clonal_high"] = cmp(("clonal", 320, 0.003), ("clonal", 32, 0.03))
    out["C-2_matched_k0_line36.8_low"] = cmp(("line36.8", 32, 0.003), ("line36.8", 3.2, 0.03))

    a, e = expo(S, "line36.8", 0.03, 0.32, 32)
    out["K-1_line36.8_0.32->32_m0.03"] = dict(a=round(a, 4), se=round(e, 4), a_minus_2se=round(a - 2 * e, 4),
                                             A_C_resolved=(a - 2 * e) >= 0.90)
    a, e = expo(S, "line36.8", 0.003, 0.32, 32)
    out["K-1_line36.8_0.32->32_m0.003"] = dict(a=round(a, 4), se=round(e, 4), a_minus_2se=round(a - 2 * e, 4),
                                              A_C_resolved=(a - 2 * e) >= 0.90)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
