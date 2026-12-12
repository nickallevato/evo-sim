"""F8g: Arm S's soft window test on a human-like map (23 chromosomes; with and without recombination hotspots),
N = 1e4. D-72 inline run, 2026-12-12 (X-SEVERE: the scope gap of every F2/Gc result, "one 36.8 M line").

PRE-REGISTERED: committed and pushed before any run (smoke included). Host: builder (D-69), 6 workers, < 3 GB.
  research/.venv/bin/python -I research/checks/f8g_human_map.py [smoke]
Output: research/checks/results/raw/f8g_human_map{,_smoke}.jsonl / .json; stdout -> .out (launcher).

QUESTION. R4-F8f-S (soft selection, N = 1e4) found S-C under readings (a) n_mid and (b) n_seg on one 36.8 M line, and
F8f-b showed the Day band is reachable on maps <= 0.5 M. Every F2/Gc statement is scoped "one 36.8 M line". A human
genome is 23 autosome-like groups (independent assortment between them) with crossovers concentrated in hotspots,
which leaves long cold stretches where linked sweeps interfere more. Does S-C survive a human-like map?

ENGINE. Same model as soft_map_run (haploid genic soft selection, two parents per offspring both drawn by fitness
exp(s x count), new beneficial mutations M U per generation at fresh loci, removed on loss or fixation, n_mid
(0.1 < f < 0.9) and n_seg recorded every 50 generations, rate = fixations / T), written with f8a.map_mask (which
supports nchr groups: Poisson(L) crossovers over the whole map, groups assort independently). Locus positions: a
physical coordinate u ~ U(0, 1) is mapped to a genetic coordinate by the map's CDF; crossovers are uniform in the
genetic coordinate.
  MAPS (total L = 36.8 M in all three):
   line   one group of 36.8 M, uniform (Arm S's map; a cross-engine replication of Arm S S10 MU 32 and 64)
   chr23  23 equal groups of 1.6 M each, uniform within a group
   hot23  chr23 with hotspots: each group is split into 100 equal physical bins; 10 bins per group (fixed by
          SeedSequence([20261212, 23])) carry 80% of that group's genetic length, the other 90 share 20%. So 90% of
          loci sit in cold sequence with a local map density of 0.22x the average.
  CELLS: s = 0.01 (family S10), M = 20000, MU in {32, 64} (Arm S's (a)-window cells: n_mid about 230-500), plus
  MU 16 (Arm S's (b)-window range), 3 reps, burn 3000, T = s_T(cell) (Arm S rule). R_int = mean rate / k0_soft(cell),
  SE between reps; bands as Arm S's window_band (window [230, 690]) per reading. 3 maps x 3 MU = 9 cells, 27 tasks.
  Seeds: SeedSequence([20261212, crc32(label), rep]).

PREDICTIONS
  G1 (engine): line reproduces Arm S S10 at MU 32 and 64 (R_int 0.871 is SD's; S10's registered values are in
     f8f_S_analysis.json) within 3 combined SE. Checked by reading the Arm S json, both values printed.
  G2: chr23 R_int >= line R_int - 2 combined SE at every MU (independent assortment adds recombination between groups;
     the within-group map is shorter, so the sign is not certain; the lead predicts a small net change, |dR| < 0.05).
  G3: hot23 R_int < chr23 R_int at every MU (cold stretches raise interference), by 0.02 to 0.15.
  G4: hot23 is still S-C under readings (a) and (b) where it has window cells: R_int - 2 SE >= 0.5 in every window cell.
WHAT EACH OUTCOME MEANS
  G4 hit: the critics' S-C extends from one long line to a 23-group map with hotspots at N = 1e4 (scope widened).
  G4 miss with some hot23 window cell in the Day band (R_int + 2 SE < 0.5): hotspots defeat the long-map result at
    Day's 230 load, which supports the Day side and narrows F2/Gc's critic reading to uniform maps.
  G4 miss with S-X (neither band): unsettled on the human-like map.
  Both bands are reachable on this engine (Day band: F8f-b on short maps; critic band: Arm S).
VERDICT MOVES: none in this run (review pending, D-72). The result feeds the review of F8f-b's move 2 and the scope
line of any F2/Gc move.
"""
import json
import os
import sys
import time
import zlib
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

import f8a_m505_m604 as f8a
import f8f_m604_scale_load as F
import wf_f2 as w

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "raw")
LTOT = 36.8
NCHR = 23


def hot_cdf():
    rng = np.random.default_rng(np.random.SeedSequence([20261212, 23]))
    dens = np.full((NCHR, 100), 0.2 / 90)
    for c in range(NCHR):
        hot = rng.choice(100, 10, replace=False)
        dens[c, hot] = 0.8 / 10
    return np.concatenate([np.zeros((NCHR, 1)), np.cumsum(dens, axis=1)], axis=1)   # (NCHR, 101), rows end at 1


HOT = hot_cdf()


def to_genetic(u, mp):
    if mp == "line":
        return u
    g = np.minimum((u * NCHR).astype(np.int64), NCHR - 1)
    x = u * NCHR - g
    if mp == "chr23":
        y = x
    else:
        b = np.minimum((x * 100).astype(np.int64), 99)
        fr = x * 100 - b
        y = HOT[g, b] + fr * (HOT[g, b + 1] - HOT[g, b])
    return (g + np.minimum(y, 1 - 1e-12)) / NCHR


def run(M, U, s, mp, T, burn, rng):
    mapk = ("line", LTOT, 1 if mp == "line" else NCHR)
    G = np.zeros((0, M), dtype=np.uint8)
    pos = np.zeros(0)
    n_fix = 0
    mid = seg = 0.0
    rec = 0
    for g in range(burn + T):
        if G.shape[0]:
            lf = s * G.sum(axis=0, dtype=np.int64)
            w_ = np.exp(lf - lf.max())
        else:
            w_ = np.ones(M)
        cw = np.cumsum(w_)
        cw /= cw[-1]
        a = np.minimum(np.searchsorted(cw, rng.random(M)), M - 1)
        if G.shape[0]:
            b = np.minimum(np.searchsorted(cw, rng.random(M)), M - 1)
            mask = f8a.map_mask(pos, mapk, M, rng)
            G = np.where(mask, np.take(G, b, axis=1), np.take(G, a, axis=1))
        nm = rng.poisson(M * U)
        if nm:
            new = np.zeros((nm, M), dtype=np.uint8)
            new[np.arange(nm), rng.integers(0, M, nm)] = 1
            G = np.concatenate([G, new]) if G.shape[0] else new
            pos = np.concatenate([pos, to_genetic(rng.random(nm), mp)])
        if G.shape[0]:
            cnt = G.sum(axis=1, dtype=np.int64)
            fixed = cnt == M
            if g >= burn:
                n_fix += int(fixed.sum())
            keep = ~(fixed | (cnt == 0))
            if not keep.all():
                G = G[keep]
                pos = pos[keep]
                cnt = cnt[keep]
            if g >= burn and (g - burn) % 50 == 0:
                f = cnt / M
                mid += float(((f > 0.1) & (f < 0.9)).sum())
                seg += G.shape[0]
                rec += 1
        elif g >= burn and (g - burn) % 50 == 0:
            rec += 1
    return dict(rate=n_fix / T, n_mid=mid / max(rec, 1), n_seg=seg / max(rec, 1))


def cells(smoke):
    out = []
    for mp in ("line", "chr23", "hot23"):
        for MU in (16, 32, 64):
            c = dict(arm="S", fam="G", map=mp, M=2000 if smoke else 20000, s=0.01, MU=MU * (0.1 if smoke else 1),
                     reps=2 if smoke else 3, burn=300 if smoke else 3000, tmin=150 if smoke else 1500)
            c["label"] = "G|%s|M%d|MU%g" % (mp, c["M"], MU)
            out.append(c)
    return out


def job(args):
    c, rep = args
    rng = np.random.default_rng(np.random.SeedSequence([20261212, zlib.crc32(c["label"].encode()), rep]))
    T = F.s_T(c)
    t0 = time.process_time()
    r = run(c["M"], c["MU"] / c["M"], c["s"], c["map"], T, c["burn"], rng)
    return dict(label=c["label"], cell=c, rep=rep, T=T, cpu_s=time.process_time() - t0, host=os.uname().nodename, **r)


def band(v, key):
    lo, hi = F.WIN
    if not lo <= v[key] <= hi:
        return "-"
    if v["R"] + 2 * v["se"] < 0.5:
        return "D"
    if v["R"] - 2 * v["se"] >= 0.5:
        return "C"
    return "X"


def main():
    smoke = len(sys.argv) > 1 and sys.argv[1] == "smoke"
    cs = cells(smoke)
    tasks = sorted([(c, r) for c in cs for r in range(c["reps"])], key=lambda t: -t[0]["MU"])
    fn = os.path.join(RAW, "f8g_human_map%s.jsonl" % ("_smoke" if smoke else ""))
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
        S[c["label"]] = dict(map=c["map"], MU=c["MU"], R=m / k0, se=(se / k0 if np.isfinite(se) else 0.0),
                             n_mid=float(np.mean([x["n_mid"] for x in rs])), n_seg=float(np.mean([x["n_seg"] for x in rs])))
    print("\nlabel                  R_int   SE      n_mid   n_seg   band(a) band(b)")
    for lab, v in S.items():
        print("%-22s %.4f  %.4f  %6.0f  %6.0f  %-7s %s" % (lab, v["R"], v["se"], v["n_mid"], v["n_seg"], band(v, "n_mid"),
                                                          band(v, "n_seg")))
    M = cs[0]["M"]
    get = lambda mp, MU: S["G|%s|M%d|MU%g" % (mp, M, MU)]
    ref = {}
    try:
        A = json.load(open(os.path.join(RAW, "f8f_S_analysis.json")))
        print("Arm S analysis keys (for G1):", list(A.keys())[:12])
        ref = A
    except Exception as e:
        print("Arm S json not readable here:", e)
    g2 = all(get("chr23", MU)["R"] >= get("line", MU)["R"] - 2 * np.hypot(get("chr23", MU)["se"], get("line", MU)["se"])
             for MU in (16, 32, 64))
    g3 = all(0.02 <= get("chr23", MU)["R"] - get("hot23", MU)["R"] <= 0.15 for MU in (16, 32, 64))
    hw = [(v, k) for v in S.values() if v["map"] == "hot23" for k in ("n_mid", "n_seg") if band(v, k) != "-"]
    g4 = bool(hw) and all(band(v, k) == "C" for v, k in hw)
    print("PREDICTIONS (G1 read by hand from Arm S): G2=%s G3=%s G4=%s" % tuple("hit" if x else "miss" for x in (g2, g3, g4)))
    print("hot23 window bands:", [(v["MU"], k, band(v, k)) for v, k in hw])
    json.dump(dict(cells=S, G2=bool(g2), G3=bool(g3), G4=bool(g4)), open(fn.replace(".jsonl", ".json"), "w"), indent=1)


if __name__ == "__main__":
    main()
