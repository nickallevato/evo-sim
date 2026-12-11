"""F8a fix pass, POST HOC (descriptive only; no band, prediction score or verdict depends on it).

Brief: research/checks/briefs/F8a-fix-pass.md (ffde1ad). Review: REVIEW-R4-F8a-combined.md (1636dc3).

What had already been seen before this script was written: everything in R4-F8a.md (1064d28) and the combined
review, including the reviewer's own post hoc numbers (C-1 n_seg 761-15 623; C-2 nfrac 0.07-0.30, dead 0.70-0.93;
C-3 Poisson SE 0.020/0.014/0.010; C-5 load per open locus 0.0072-0.0078; D-2 arm D line36.8 0.897 at n_mid 227
and 0.561 at 1 282; K-2 log-load differences vs free). This script re-derives those numbers independently from the
raw files so the write-up cites the audit's own computation, not only the reviewer's. It is a reproduction, not a
test: nothing here can move a band.

What each side would expect (stated before running, for the record):
- Day side: the hard arm's load per open locus implies a sustainable open-locus count of order 230 at modest R
  (ln R / load-per-locus), and arm D (DFE) crosses R_int 0.5 nearer 230 than the single-s arm.
- Critic side: on the human-length maps (line36.8, g23) log-load does not differ from free recombination beyond
  noise; only the 1.5 M map shows a detectable load excess; arm D's crossing is still well above 230.
- Audit expectation: the reviewer's numbers reproduce to their printed precision.

Inputs (read only): research/checks/results/raw/f8a_main.jsonl (per-replicate records) and f8a_analysis.json
(arm D R_int, which needs the registered E[u] over the DFE; taken from the registered analysis, not recomputed).
Output: research/checks/results/raw/f8a_posthoc_fixpass.json. Stdlib only; one process, a few MB, < 1 s.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "results", "raw")
K = 1000          # hard_map_run: K = M = 1000 for every H cell
T_HARD = 3000     # recorded generations per hard replicate


def mean_se(xs):
    n = len(xs)
    m = sum(xs) / n
    if n < 2:
        return m, float("nan")
    v = sum((x - m) ** 2 for x in xs) / (n - 1)
    return m, math.sqrt(v / n)


def main():
    rows = []
    with open(os.path.join(RAW, "f8a_main.jsonl")) as fh:
        for line in fh:
            r = json.loads(line)
            if "label" in r:
                rows.append(r)
    by = {}
    for r in rows:
        by.setdefault(r["label"], []).append(r)
    with open(os.path.join(RAW, "f8a_analysis.json")) as fh:
        ana = json.load(fh)["cells"]

    out = dict(note="post hoc, descriptive; F8a fix pass", hard={}, soft={}, dfe_line36_8={}, derived={})

    # ---------------- hard arm: realised N, selective death, log-load, load per open locus, Poisson SE
    for lab, rs in sorted(by.items()):
        c = rs[0]["cell"]
        if c["arm"] != "H":
            continue
        nfrac = [x["res"]["nfrac"] for x in rs]
        dead = [x["res"]["dead"] for x in rs]
        nopen = [x["res"]["nopen"] for x in rs]
        nmid = [x["res"]["n_mid"] for x in rs]
        L = [-math.log(x) for x in nfrac]
        Lper = [l / n for l, n in zip(L, nopen)]
        m_nf, se_nf = mean_se(nfrac)
        m_L, se_L = mean_se(L)
        m_Lp, _ = mean_se(Lper)
        lamT = c["lam"] * T_HARD
        out["hard"][lab] = dict(
            map=c["map"], lam=c["lam"], R=c["R"], n=len(rs), ext=sum(bool(x["res"]["ext"]) for x in rs),
            nfrac=m_nf, nfrac_se=se_nf, N_real=K * m_nf, N_real_min=K * min(nfrac), N_real_max=K * max(nfrac),
            dead=mean_se(dead)[0], dead_min=min(dead), dead_max=max(dead),
            nopen=mean_se(nopen)[0], n_mid=mean_se(nmid)[0], ratio_open_mid=mean_se(nopen)[0] / mean_se(nmid)[0],
            logload=m_L, logload_se=se_L, load_per_open=m_Lp,
            sustainable_open=math.log(c["R"]) / m_Lp,
            margin_lnR_minus_L=math.log(c["R"]) - m_L,
            poisson_se_4rep=math.sqrt(lamT) / lamT / math.sqrt(len(rs)),
            nopen_growth_for_Rint_half=0.5 * lamT,
        )
    # log-load relative to free, same (lam, R)
    for lab, v in out["hard"].items():
        if v["map"] == "free":
            continue
        ref = out["hard"]["H|free|lam%g|R%g" % (v["lam"], v["R"])]
        d = v["logload"] - ref["logload"]
        se = math.sqrt(v["logload_se"] ** 2 + ref["logload_se"] ** 2)
        v["dlogload_vs_free"] = d
        v["dlogload_se"] = se
        v["dlogload_z"] = d / se if se > 0 else float("nan")

    # ---------------- soft arm: segregating count n_seg against the 230-690 window (reading (b))
    for lab, rs in sorted(by.items()):
        c = rs[0]["cell"]
        if c["arm"] not in ("S1", "S2", "S3"):
            continue
        a = ana[lab]
        nseg = mean_se([x["res"]["n_seg"] for x in rs])[0]
        nmid = mean_se([x["res"]["n_mid"] for x in rs])[0]
        out["soft"][lab] = dict(R=a["R"], R_se=a["R_se"], n_mid=nmid, n_seg=nseg, ratio_seg_mid=nseg / nmid,
                                nseg_in_window=230 <= nseg <= 690)

    # ---------------- arm D on line36.8: R_int and n_mid by supply (k0 from the registered analysis)
    for MU in ("0.32", "3.2", "32", "320"):
        lab = "D|line36.8|M2000|MU" + MU
        a = ana[lab]
        out["dfe_line36_8"][lab] = dict(R=a["R"], R_se=a["R_se"], n_mid=a["n_mid"])

    # ---------------- derived
    h = out["hard"]
    win = [v for v in h.values() if v["map"] in ("line36.8", "g23") and v["nopen"] >= 230]
    out["derived"]["hard_window_N_real_range"] = [min(v["N_real"] for v in win), max(v["N_real"] for v in win)]
    out["derived"]["hard_window_dead_range"] = [min(v["dead"] for v in win), max(v["dead"] for v in win)]
    out["derived"]["hard_all_N_real_range"] = [min(v["N_real"] for v in h.values()), max(v["N_real"] for v in h.values())]
    out["derived"]["hard_all_dead_range"] = [min(v["dead"] for v in h.values()), max(v["dead"] for v in h.values())]
    out["derived"]["hard_ratio_open_mid_range"] = [min(v["ratio_open_mid"] for v in h.values()),
                                                   max(v["ratio_open_mid"] for v in h.values())]
    out["derived"]["hard_load_per_open_range"] = [min(v["load_per_open"] for v in h.values()),
                                                  max(v["load_per_open"] for v in h.values())]
    Lp = sum(v["load_per_open"] for v in h.values()) / len(h)
    out["derived"]["load_per_open_mean"] = Lp
    out["derived"]["sustainable_open_by_R"] = {str(R): math.log(R) / Lp for R in (2, 5.6, 10, 20, 100)}
    out["derived"]["R_where_sustainable_eq_230"] = math.exp(230 * Lp)
    out["derived"]["hard_window_margin_lnR_minus_L_range"] = [min(v["margin_lnR_minus_L"] for v in win),
                                                              max(v["margin_lnR_minus_L"] for v in win)]
    d1, d2 = out["dfe_line36_8"]["D|line36.8|M2000|MU32"], out["dfe_line36_8"]["D|line36.8|M2000|MU320"]
    # extrapolation only: R linear in ln n_mid through the two highest-supply D cells, solved for R = 0.5
    slope = (d2["R"] - d1["R"]) / (math.log(d2["n_mid"]) - math.log(d1["n_mid"]))
    out["derived"]["dfe_nmid_star_loglinear_extrapolation"] = math.exp(math.log(d2["n_mid"]) + (0.5 - d2["R"]) / slope)
    out["derived"]["dfe_nmid_star_lower_bound"] = d2["n_mid"]
    out["derived"]["dfe_lower_bound_over_230"] = d2["n_mid"] / 230

    dst = os.path.join(RAW, "f8a_posthoc_fixpass.json")
    if os.path.exists(dst):
        sys.exit("refusing to overwrite " + dst)
    with open(dst, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
