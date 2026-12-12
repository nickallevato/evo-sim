"""F8f-b: a registered reading-(b) Day-band control at N = 1e4 (D-72 inline run, 2026-12-12; D-71 open item).

PRE-REGISTERED: committed and pushed before any run (smoke included). Host: builder (D-69), 6 workers, < 3 GB.
  research/.venv/bin/python -I research/checks/f8fb_day_band_control.py [smoke]
Output: research/checks/results/raw/f8fb_day_band_control{,_smoke}.jsonl and .out (stdout redirected by the launcher).
Engine: f8f_m604_scale_load.py (c2a8853 + post hoc 943e7e8, 3e0079b; engines unchanged): soft_map_run, k0_soft, s_T,
WIN; wf_f2.mean_se. Same metric and statistic as Arm S: R_int = mean rate / k0 (independent-sites rate), between-rep
SE; n_seg = mean segregating sweeping loci.

WHY. R4-F8f-S review K1 / lead ruling D1 (3d9b4e9) / D-71: under reading (b) (n_seg, the count of segregating
sweeping loci) every Arm S family was S-C on the 36.8 M line, but no in-run cell showed the Day band (R_int + 2 SE <
0.5 with n_seg in [230, 690]) at N = 1e4: the SP control (line1.5, MU 64) had n_seg 1472, outside the window. The
reviewer's post hoc reach (M = 1000, 2 reps) found the Day band under (b) only on maps of 0.5 M or less (line0.5
MU 32: R + 2 SE 0.480, n_seg 484; line0.1 MU 24: 0.318, n_seg 336). F2 and Gc external stay `contested` because
readings (a) and (b) disagree on whether a move is licensed (D-71). This control asks whether the (b) Day band is
reachable at N = 1e4 on this engine.

CELLS. s = 0.01, M = 20000 (N = 1e4), maps line L for L in {0.5, 0.25, 0.1} Morgans, MU in {8, 12, 16, 24}
(expected n_seg ~ 25-35 MU under independence, so the (b) window falls at MU 8-24); 3 reps; burn 3000;
T = s_T(cell) (Arm S rule: clip(400 / k0, 1500, 20000)). 12 cells, 36 tasks. Seeds: SeedSequence([SEED,
crc32(label), rep, 5]); label "B|line<L>|M20000|MU<MU>".

PREDICTIONS
  P1 (RC-D): at least one cell has n_seg in [230, 690] and R_int + 2 SE < 0.5 (the (b) Day band is reachable at
     N = 1e4). Expected on line0.1.
  P2: line0.5 also reaches it (some window cell with R_int + 2 SE < 0.5), as at M = 1000 (0.480, near the edge).
  P3: at fixed MU, R_int falls as the map shortens (0.5 > 0.25 > 0.1), in every MU (sanity of the engine).
  P4: every map has at least one cell with n_seg in [230, 690].

WHAT EACH OUTCOME MEANS (both named before the run; MA-32)
  RC-D (P1 hit): the (b) Day band is reachable in-run at N = 1e4 on this engine (on a short map, as SP was the (a)
    control on a 1.5 M map). The Arm S (b) result (S-C on 36.8 M) becomes a test that could have failed under (b).
    Move 2 (SUM-C under (b) -> toward `contradicted` at scope) is then licensed as Move 1 is under (a); (a) and (b)
    agree, and D-71's "neither sets the field" no longer blocks a move on F2 and Gc. Who it helps: the critics.
    The move itself is NOT made in this run (review pending, D-72); it goes to a fresh combined review.
  RC-U (P1 miss): no map down to 0.1 M shows the (b) Day band at N = 1e4: under (b) the soft-selection throughput
    test cannot show collapse at this N on this engine, so the (b) S-C stays comment-only and the field stays
    `contested` (D-71). Who it helps: Day (reading (b) stays shielded from a move).
  Neither outcome is about human populations: a 0.1-0.5 M map is a control, not a human genome.
"""
import json
import os
import sys
import time
import zlib
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

import f8f_m604_scale_load as F
import wf_f2 as w

MAPS = (0.5, 0.25, 0.1)
MUS = (8, 12, 16, 24)
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "raw")


def cells(smoke):
    out = []
    for L in MAPS:
        for MU in MUS:
            c = dict(arm="S", fam="B", map="line%g" % L, L=L, M=2000 if smoke else 20000, s=0.01, MU=MU,
                     reps=2 if smoke else 3, burn=300 if smoke else 3000, tmin=150 if smoke else 1500)
            c["label"] = "B|line%g|M%d|MU%g" % (L, c["M"], MU)
            out.append(c)
    return out


def job(args):
    c, rep = args
    rng = np.random.default_rng(np.random.SeedSequence([F.SEED, zlib.crc32(c["label"].encode()), rep, 5]))
    T = F.s_T(c)
    t0 = time.process_time()
    r = F.soft_map_run(c["M"], c["MU"] / c["M"], c["s"], c["L"], T, c["burn"], rng)
    return dict(label=c["label"], cell=c, rep=rep, T=T, rate=r["rate"], n_mid=r["n_mid"], n_seg=r["n_seg"],
                cpu_s=time.process_time() - t0, host=os.uname().nodename)


def main():
    smoke = len(sys.argv) > 1 and sys.argv[1] == "smoke"
    cs = cells(smoke)
    tasks = [(c, r) for c in cs for r in range(c["reps"])]
    tasks.sort(key=lambda t: -t[0]["MU"])
    fn = os.path.join(RAW, "f8fb_day_band_control%s.jsonl" % ("_smoke" if smoke else ""))
    rows = []
    with Pool(6) as p, open(fn, "w") as fh:
        for row in p.imap_unordered(job, tasks):
            rows.append(row)
            fh.write(json.dumps(row) + "\n")
            fh.flush()
            print("done", row["label"], "rep", row["rep"], "cpu %.0f s" % row["cpu_s"], flush=True)
    S = {}
    for c in cs:
        rs = [x for x in rows if x["label"] == c["label"]]
        k0 = F.k0_soft(c)
        m, se = w.mean_se([x["rate"] for x in rs])
        S[c["label"]] = dict(L=c["L"], MU=c["MU"], R=m / k0, se=se / k0, n_mid=float(np.mean([x["n_mid"] for x in rs])),
                             n_seg=float(np.mean([x["n_seg"] for x in rs])))
    lo, hi = F.WIN
    print("\nlabel                       R_int    SE      R+2SE   n_mid   n_seg   in(b)win  Day(b)")
    for lab, v in S.items():
        inw = lo <= v["n_seg"] <= hi
        se = v["se"] if np.isfinite(v["se"]) else 0.0
        print("%-26s %.4f  %.4f  %.4f  %6.0f  %6.0f  %-8s  %s" % (lab, v["R"], se, v["R"] + 2 * se, v["n_mid"],
              v["n_seg"], inw, inw and v["R"] + 2 * se < 0.5))
    day = {L: any(lo <= v["n_seg"] <= hi and v["R"] + 2 * (v["se"] if np.isfinite(v["se"]) else 0) < 0.5
                  for v in S.values() if v["L"] == L) for L in MAPS}
    p1 = any(day.values())
    p2 = day[0.5]
    p3 = all(S["B|line0.5|M%d|MU%g" % (cs[0]["M"], MU)]["R"] > S["B|line0.25|M%d|MU%g" % (cs[0]["M"], MU)]["R"] >
             S["B|line0.1|M%d|MU%g" % (cs[0]["M"], MU)]["R"] for MU in MUS)
    p4 = all(any(lo <= v["n_seg"] <= hi for v in S.values() if v["L"] == L) for L in MAPS)
    print("\nDay (b) band reached per map:", day)
    print("PREDICTIONS: P1=%s P2=%s P3=%s P4=%s" % tuple("hit" if x else "miss" for x in (p1, p2, p3, p4)))
    print("OUTCOME:", "RC-D" if p1 else "RC-U")
    json.dump(dict(cells=S, day=day, P=[p1, p2, p3, p4]), open(fn.replace(".jsonl", ".json"), "w"), indent=1,
              default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))


if __name__ == "__main__":
    main()
