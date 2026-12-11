"""L5b fix pass -- POST HOC computations (not a registration; every number it prints is post hoc).

Brief: research/checks/briefs/L5b-fix-pass.md (lead, 2026-12-11, f094553).  Review answered:
research/checks/results/REVIEW-R4-L5b-combined.md (c83044d).  Registered parent: l5b_ph2_weak_s.py (7f56d86), imported
unchanged; its committed json results/raw/l5b_ph2/l5b_ph2_main.json is read, never rewritten.

WHAT HAD ALREADY BEEN SEEN before this script was written (disclosure): the registered outputs (ef316ef), the write-up
R4-L5b.md (8363591) and the combined review, whose reviewer ran these same quantities outside the repo and reported:
  (C-2)  Rd-P with the Z50 rise 0.4 (worded ">90%" definition): 1e-3 MIXED max 28.6, (h) max 629; 3e-3 MIXED max
         1.21e4; 1e-2 NOT-EXCLUDED.
  (C-3)  at 1e-3, Rd-P(fixation) (h) 0.0781, (gy20) 0.0472; Rd-F (h) 0.0302, (gy20) 0.016; at 3e-3 Rd-F (h) MIXED 155,
         (gy20) MIXED 3.61.
  (C-4)  A8 on C1a's own S* set: 7 of 8 EXCLUDED, Gazave hard 3e-3 v66 ALLOWED (2.816 vs 44.98).
  (C-6)  pushes k (delta x k) needed for each PH-2 figure to be ALLOWED: 3 / 6 / 3 / 9 (const1e4 / Gravel / Gazave /
         Nelson), TB 2.89 (const1e4) and 14.1 (Gazave) at that k.
  (C-1a) V-MC's two-class WF conditioned on the kept focal: tails 0.936 / 0.815 / 0.474 against the bound 0.819 / 0.449
         / 0.165 (z = 0.1 / 0.2 / 0.3); second setting 1 against 0.027.
  (C-1b, K-1) stage D kept sweeps: |x0 - x7| / delta 90th percentile 1.63 (hard 1e-3), 2.27 (standing 1e-3), maxima 3.29
         and 5.14; largest kept focal net change 0.12 (hard 1e-3), 0.19 (standing 1e-3), <= 0.26 in any D cell.
This script reproduces them as code (D-40 "record math as code") so the fix pass does not cite numbers that exist only
in a reviewer's scratch space.  No registered output is overwritten; nothing here rescores a registered prediction.

WHAT EACH SIDE EXPECTS (stated before the run; both expectations come from the review, so neither is blind):
  Day side: the worded Rd-P is MIXED at 1e-3 (C-2); conditioning on kept sweeps breaks the bound (C-1a tails above
    it), so TB does not exclude PH-2; small k (3) suffices for const1e4 and Gazave.
  Critic side: the kept focal paths move far less (<= ~0.26) than the 0.85 to 0.95 population jumps the bracket's events
    need (K-1), and Rd-F / Rd-P(fixation) at 1e-3 stay CRITIC under (h) and (gy20) (C-3).
  If the numbers reproduce within Monte Carlo error (V-MC tails +-0.01; stage D statistics exact, same seeds), the
  write-up cites them as reproduced; any difference is reported as a difference, not smoothed over.

Run (local; one process, < 500 MB, < 1 min):
    research/.venv/bin/python -I research/checks/l5b_posthoc_fixpass.py
  writes research/checks/results/raw/l5b_posthoc_fixpass.json (every number printed is also in the json; stdout is
  not committed, because the brief allows only the script, the json and the write-up).
"""
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import l5b_ph2_weak_s as b
from l5b_ph2_weak_s import MAIN, GY20, S_WEAK, CANDS, CKEY, MU, DESIGNS, NPANEL, ROOT_SEED, TAG, l5, c1a

OUT_JSON = os.path.join(HERE, "results", "raw", "l5b_posthoc_fixpass.json")


def band(v):
    return b.band_of(v)


def mult(c, dn):
    """(links * wmax + foc) of one cell and design, from the stored cell fields (as run_main builds TB)"""
    links = c["Fn"] * c["hh"] * DESIGNS[dn][2] / NPANEL
    foc = c["Fn"] * c["n_kept"] * c["c2"] * 0.5
    return links * c["wmax"] + foc, foc


def main():
    t0 = time.time()
    with open(os.path.join(HERE, "results", "raw", "l5b_ph2", "l5b_ph2_main.json")) as f:
        res = json.load(f)
    cells = res["cells"]
    get = lambda d, mo, s: next(c for c in cells if c["demog"] == d and c["mode"] == mo and c["s"] == s)
    out = {}

    # ---- C-2 / C-3: Rd-P with rise 0.4 (worded) and 0.5 (as run); Rd-P(fix) and Rd-F under (h) and (gy20)
    print("== C-2 / C-3: readings Rd-P (rise 0.5 as run; 0.4 as worded) and Rd-F, base / (h) / (gy20)")
    rd = {}
    for s in S_WEAK:
        row = {}
        for var in ("base", "h", "gy20"):
            mu_n = "any_h" if var == "h" else "additive"
            vals = {"P05": [], "P04": [], "F": []}
            for d in MAIN:
                for mo in l5.MODES:
                    dd = GY20.get(d, d) if var == "gy20" else d
                    c = get(dd, mo, s)
                    wins = b.window(dd, s, MU[mu_n])
                    p05, p04, fF = [], [], []
                    for dn, st in CANDS:
                        m, foc = mult(c, dn)
                        tb = res["tb"]["%s|%g|%s|%s|%s" % (dd, s, mu_n, dn, st)]
                        p05.append(m * b.tb_pop(wins, 0.5 if st == "Z50" else 0.8))
                        p04.append(m * b.tb_pop(wins, 0.4 if st == "Z50" else 0.8))
                        fF.append(foc * tb)
                    vals["P05"].append(max(p05)); vals["P04"].append(max(p04)); vals["F"].append(max(fF))
            row[var] = {k: dict(band=band(v), max=max(v), min=min(v)) for k, v in vals.items()}
            print("  s=%-6g %-5s Rd-P(rise .5) %-12s max %-10.4g | Rd-P(rise .4) %-12s max %-10.4g min %-10.4g | "
                  "Rd-F %-12s max %.4g" % (s, var, row[var]["P05"]["band"], row[var]["P05"]["max"],
                                          row[var]["P04"]["band"], row[var]["P04"]["max"], row[var]["P04"]["min"],
                                          row[var]["F"]["band"], row[var]["F"]["max"]))
        rd["%g" % s] = row
    # consistency with the registered printout (as-run Rd-P and Rd-F base labels)
    out["readings"] = rd

    # ---- C-4: A8 on C1a's own S* set (v62|Z50 by tie order; Gazave hard 3e-3 v66|Z50, R4-L5-C1a tie-rule note)
    print("\n== C-4: A8 on the registered S* set (8 hard cells, s <= 3e-3)")
    a8 = []
    for d in MAIN:
        for s in S_WEAK[:2]:
            ck = "v66|Z50" if (d == "Gazave" and s == 3e-3) else "v62|Z50"
            v = get(d, "hard", s)["cand"][ck]
            a8.append(dict(demog=d, s=s, cand=ck, R_tp=v["R_tp"], TB_R=v["TB_R"], excluded=v["R_tp"] > v["TB_R"]))
            print("  %-9s s=%-6g %s R_tp %-10.4g TB_R %-10.4g %s" % (d, s, ck, v["R_tp"], v["TB_R"],
                                                              "EXCLUDED" if v["R_tp"] > v["TB_R"] else "ALLOWED"))
    print("  excluded %d of %d" % (sum(x["excluded"] for x in a8), len(a8)))
    out["A8_sstar"] = a8

    # ---- C-6: pushes k needed for each PH-2 figure to be ALLOWED (delta x k, as the registered k*)
    print("\n== C-6: k (delta x k) at which each PH-2 figure (hard 1e-3 v62|Z50) is ALLOWED")
    des = b.Design("v62", "Z50")
    kk = {}
    for d in MAIN:
        c = get(d, "hard", 1e-3)
        v = c["cand"]["v62|Z50"]
        m, _ = mult(c, "v62")
        base_w = b.window(d, 1e-3, MU["additive"])
        hit = None
        for k in range(1, 41):
            tbk = m * b.tb_snp(des, [(dl * k, V) for dl, V in base_w])
            if tbk >= v["bracket"]:
                hit = dict(k=k, TB_k=tbk)
                break
        kk[d] = dict(bracket=v["bracket"], TB=v["TB"], **(hit or dict(k=None, TB_k=None)))
        print("  %-9s bracket %-8.4g TB(k=1) %-10.4g -> k = %s, TB(k) %s"
              % (d, v["bracket"], v["TB"], kk[d]["k"], "-" if hit is None else "%.4g" % hit["TB_k"]))
    out["ph2_k"] = kk

    # ---- C-1a: V-MC's two-class WF, tails unconditioned and conditioned on the kept focal
    print("\n== C-1a: two-class WF (V-MC's dynamics), P(f_T >= u0 + delta + z), all and kept (focal x_T >= keep)")
    mc = []
    for si, (twoN, s, r, T, u0, keep, zs) in enumerate(((400, 0.05, 0.01, 40, 0.3, 0.9, (0.1, 0.2, 0.3)),
                                                         (2000, 0.01, 0.0, 100, 0.5, 0.95, (0.3,)))):
        R = 200_000
        rng = np.random.default_rng(np.random.SeedSequence([ROOT_SEED, TAG, 91, si]))
        delta, V = T * s / 8.0, T / (4.0 * twoN)
        n1 = np.full(R, int(round(u0 * twoN)))
        k1, k0 = n1.copy(), np.zeros(R, np.int64)
        f_start = (k1 + k0) / twoN
        for _ in range(T):
            x = n1 / twoN
            y1 = np.where(n1 > 0, k1 / np.maximum(n1, 1), 0.0)
            y0 = np.where(n1 < twoN, k0 / np.maximum(twoN - n1, 1), 0.0)
            xs = l5.sel(x, s)
            fs = xs * y1 + (1 - xs) * y0
            yb1, yb0 = (1 - r) * y1 + r * fs, (1 - r) * y0 + r * fs
            n1 = rng.binomial(twoN, xs)
            k1 = rng.binomial(n1, np.clip(yb1, 0, 1))
            k0 = rng.binomial(twoN - n1, np.clip(yb0, 0, 1))
        fT, kept = (k1 + k0) / twoN, (n1 / twoN) >= keep
        for z in zs:
            ev = fT >= f_start + delta + z
            rec = dict(twoN=twoN, s=s, r=r, T=T, u0=u0, keep=keep, z=z, n_kept=int(kept.sum()),
                       all=float(ev.mean()), kept=float(ev[kept].mean()) if kept.any() else None,
                       bound=math.exp(-z * z / (2 * V)))
            mc.append(rec)
            print("  2N=%-5d s=%-5g r=%-5g T=%-4d u0=%.1f keep>=%.2f z=%.1f: all %.4f kept %.4f (n %d) bound %.4f"
                  % (twoN, s, r, T, u0, keep, z, rec["all"], rec["kept"], rec["n_kept"], rec["bound"]))
    out["vmc_conditioned"] = mc

    # ---- C-1b / K-1: stage D kept focal paths (registered key 71, D_SIZES, same seeds as the main run)
    print("\n== C-1b / K-1: stage D kept focal paths (const1e4 gy 25; registered seeds)")
    dd = {}
    for ci, (mode, s) in enumerate(b.D_CELLS):
        r, ns, cx = b.d_pass(mode, s, ci, b.D_SIZES, 71)
        V = r["V"]
        x7, x6, x0 = (V[c1a.CC[k]] for k in ("x7", "x6", "xE"))
        d7 = b.window("const1e4", s, MU["additive"])[0][0]
        net = np.abs(x0 - x7)
        pair = np.nanmax(np.stack([np.abs(x0 - x7), np.abs(x6 - x7), np.abs(x0 - x6)]), axis=0)
        rec = dict(n_kept=int(V.shape[1]), delta7=d7, net_max=float(np.nanmax(net)),
                   pair_max=float(np.nanmax(pair)), ratio_p90=float(np.nanpercentile(net / d7, 90)),
                   ratio_max=float(np.nanmax(net / d7)), share_ge2=float(np.nanmean(net / d7 >= 2.0)),
                   n_nan=int(np.isnan(net).sum()))
        dd["%s|%g" % (mode, s)] = rec
        print("  %-8s s=%-6g n_kept %-5d delta7 %.4f |x0-x7| max %.4f, any-pair max %.4f; |x0-x7|/delta7 p90 %.3f max "
              "%.3f, share >= 2 %.3f (nan %d)" % (mode, s, rec["n_kept"], d7, rec["net_max"], rec["pair_max"],
                                                  rec["ratio_p90"], rec["ratio_max"], rec["share_ge2"], rec["n_nan"]))
    out["stageD_paths"] = dd
    out["meta"] = dict(secs=round(time.time() - t0, 1), note="post hoc, L5b fix pass")
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print("\ndone %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
