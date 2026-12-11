"""POST HOC (fix pass, 2026-12-11) for R4-L5-C1a: arithmetic on the registered run's outputs.

Not a registered check. Nothing here moves a band, a label or a verdict. It recomputes
the figures that the combined review (REVIEW-R4-L5-C1a-combined.md) introduced, so the
fix pass can quote them from a committed source instead of from the reviewer's
uncommitted scratchpad.

Already seen before this script was written: the full registered output
(raw/l5c1a_analysis.txt), the write-up R4-L5-C1a.md, and the combined review, which
reports (post hoc, its own scratchpad):
  K3  v62/N100 D2_iw / R = 0.0238 to 0.0305 in every 25-y sweep cell at s >= 0.03.
  D2  two-point bracket, hard s <= 0.003: D2_tp / R_tp = 2.24-2.62 (v62/Z50),
      2.25-2.56 (v66/Z50), 2.76-2.83 (blog/B10); standing s <= 0.003: B10 0.73-0.80,
      Z50 0.01-0.14.
  C4  rule C on the bracket's numbers picks v66/Z50 in all 16 s >= 0.05 25-y cells,
      ratios 1.84 to 2.60.
  C3  top-5 sweeps carry 27-45% of the D2_iw B10 sum at standing s = 0.05 (R about 10%),
      and 31-42% at hard s = 0.05 (CV 0.21), where V-iw passes.

What each side expects: Day's side, that the bracket B10 ratio at hard s <= 0.003 is
above 1 (his sign does not hang on Z50); the critics' side, that N100 on the panel is
far below R (the paper's own "fixation" count is lowered by the ascertainment). The
reviewer's figures predict both; this script only confirms or corrects the numbers.

Inputs: the 84 committed task JSONs in raw/l5c1a/ (25-y and 20-y sweep cells) and, for
C3 only, the uncommitted npz arrays (path given as argv[1]; combined md5 in
raw/l5c1a.host). One process, one npz loaded at a time, two arrays each.

Run: research/.venv/bin/python -I research/checks/l5_c1a_posthoc_fixpass.py <npz_dir>
Output: research/checks/results/raw/l5c1a_posthoc_fixpass.out
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
JDIR = os.path.join(HERE, "results", "raw", "l5c1a")
DEMOGS = ["const1e4", "Gravel", "Gazave", "Nelson"]  # 25-y cells
SS = ["0.001", "0.003", "0.01", "0.02", "0.03", "0.05", "0.1"]
MODES = ["hard", "standing"]


def load(demog, mode, s):
    with open(os.path.join(JDIR, f"c1a_sweep_{demog}_{mode}_s{s}.json")) as f:
        return json.load(f)


def csum(d, panel, var, stat):
    e = d["comp"][panel][var][stat]
    return e["E_hh"] + e["E_f"]


def ratio(a, b):
    return a / b if b > 0 else float("nan")


def rng(xs):
    xs = [x for x in xs if x == x]
    return f"{min(xs):.4g} to {max(xs):.4g} (n={len(xs)})" if xs else "none"


def main():
    npz_dir = sys.argv[1]

    print("== K3: v62/N100 D2_iw / R, 25-y sweep cells, s >= 0.03 (formula)")
    allr = []
    for mode in MODES:
        for s in ["0.03", "0.05", "0.1"]:
            row = []
            for dm in DEMOGS:
                d = load(dm, mode, s)
                row.append(ratio(csum(d, "D2", "v62", "N100"), csum(d, "R", "v62", "N100")))
            allr += row
            print(f"  {mode:8s} s={s:5s} " + " ".join(f"{x:.4f}" for x in row))
    print(f"  all: {rng(allr)};  1/max .. 1/min = {1/max(allr):.1f} .. {1/min(allr):.1f}")

    print("\n== D2: two-point bracket D2_tp / R_tp, s <= 0.003, 25-y")
    for mode in MODES:
        for stat in [("v62", "Z50"), ("v66", "Z50"), ("blog", "B10")]:
            row = []
            for s in ["0.001", "0.003"]:
                for dm in DEMOGS:
                    d = load(dm, mode, s)
                    row.append(ratio(csum(d, "D2_tp", *stat), csum(d, "R_tp", *stat)))
            print(f"  {mode:8s} {stat[0]}/{stat[1]}: " + " ".join(f"{x:.3g}" for x in row)
                  + f"  -> {rng(row)}")

    print("\n== C4: rule C on the bracket's numbers (largest D2_tp sum), s >= 0.05, 25-y")
    picks, rhos = {}, []
    for mode in MODES:
        for s in ["0.05", "0.1"]:
            for dm in DEMOGS:
                d = load(dm, mode, s)
                cand = {st: csum(d, "D2_tp", *st) for st in
                        [("v62", "Z50"), ("v66", "Z50"), ("blog", "B10")]}
                best = max(cand, key=cand.get)
                r = ratio(cand[best], csum(d, "R_tp", *best))
                picks[best] = picks.get(best, 0) + 1
                rhos.append(r)
                print(f"  {mode:8s} s={s:4s} {dm:9s} pick {best[0]}/{best[1]}  "
                      f"D2_tp {cand[best]:.4g}  rho {r:.4f}")
    print(f"  picks {picks}; rho {rng(rhos)}")

    print("\n== C3: concentration of D2_iw and R blog/B10 per-sweep sums, s = 0.05, 25-y")
    for mode in MODES:
        for dm in DEMOGS:
            z = np.load(os.path.join(npz_dir, f"c1a_sweep_{dm}_{mode}_s0.05.npz"))
            out = []
            for p in ["D2", "R"]:
                x = z[f"{p}|blog|B10"].astype(np.float64)
                tot = x.sum()
                top5 = np.sort(x)[-5:].sum() / tot
                cv = np.sqrt(len(x)) * x.std(ddof=1) / tot
                out.append(f"{p} n={len(x)} top5 {top5:.3f} CV {cv:.3f}")
            print(f"  {mode:8s} {dm:9s} " + ";  ".join(out))
            del z


if __name__ == "__main__":
    main()
