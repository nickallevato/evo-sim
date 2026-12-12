"""A21 (ST-02, ST-05): linked-site probe for G2c / B6c: does a parallel sweep model erode LINKED neutral diversity
on a human-length map? It includes a positive control where hitchhiking must fire. D-72 inline run, 2026-12-12.

PRE-REGISTERED: committed and pushed before any run (smoke included). Host: na-workhorse or builder, at most 6
workers, < 1 GB per task.
  research/.venv/bin/python -I research/checks/a21_linked_sites.py [smoke]
Output: research/checks/results/raw/a21_linked_sites{,_smoke}.jsonl / .json; stdout to .out (by the launcher).

TARGETS. G2c and B6c external `supported` "as a conditional" (R4-G2c: free recombination, unlinked neutral loci;
P5 "linked sites not covered"). ST-05: G2c's registered falsifier (Hn ratio < 0.10) "could not fire" (it needs ~1e6
concurrent sweeps). Hancock (G2c#q1, Gutsick Gibbon _Vu0ZVVjwHc t=01:33:59, auto-caption): "there would basically be
no genetic variation amongst individuals except for the mutation that's increasing in frequency". Day (Gc/G1): about
230 simultaneous sweeps. R4-G2c "Who this helps" reads the free-recombination result as showing that parallel models
keep variation. A21 asks whether that survives linkage on a human-length map, at the sweep load Day's 230 implies.
F1b (the overlap identity) is not addressed here: its problem was an identity, not linkage.

MODEL. The f8f soft-selection haploid genic engine (soft_map_run's conventions: M haplotypes, two parents per
offspring both drawn by fitness exp(s x count), line map of L Morgans, Poisson(L) crossovers, recombination via
f8a.map_mask), with Kn = 500 NEUTRAL biallelic loci at fixed positions (i + 0.5)/Kn on the same map. They are never
removed, carry s = 0, mutate symmetrically at u = 2.5e-5 per haplotype per generation (2 M u = 1 at M = 20000) and
start at independent Beta(1, 1) frequencies, as in g2c. Beneficial mutations: s = 0.01, M U = MU new per
generation, at uniform positions; removed on loss or fixation (as soft_map_run).
Statistic: drift ratio D = sum over generations and neutral loci of (p' - p)^2 / sum of p(1 - p)/M, where p is a
locus's frequency before reproduction and p' after (before mutation). D estimates N/N_e at neutral sites (1 for
plain WF). The equilibrium neutral diversity relative to a no-sweep model is about 1/D. It is measured over the window
after burn. Also: fixation rate k and n_mid (as Arm S), and Hn (mean 2p(1-p)) at window start and end.

CELLS (M = 20000, s = 0.01, burn 3000, window 3000, 3 reps each):
  C0   line36.8, MU 0  (no sweeps; D should be 1)
  H32  line36.8, MU 32 (n_mid about 230-300 in Arm S: Day's 230 under reading (a))
  H64  line36.8, MU 64 (n_mid about 500)
  P32  line0.5,  MU 32 (positive control: the same load on a 0.5 M map)
  P64  line0.5,  MU 64
Seeds: SeedSequence([20261212, crc32(label), rep]).

ANALYTIC EXPECTATION (lead's approximation, written before any run): one sweep hitchhikes a site at map distance r
with weight f about exp(-r (2/s) ln(M s)), adding about p(1-p) f^2 to Var(dp). Integrated over a line of length L
from both sides, that gives a per-generation excess of D - 1 about M k s / (2 L ln(M s)). With k about 0.28 (MU 32)
and 0.5 (MU 64) per generation: on 36.8 M, D about 1.14 and 1.25; on 0.5 M, D about 11 and 19. The approximation is
good to perhaps a factor of 2 in D - 1.

PREDICTIONS
  A1  C0: D in [0.97, 1.03] (engine sanity).
  A2  P32 and P64: D > 3 (the positive control fires: hitchhiking cuts linked diversity by more than 3x on a short
      map at this load. This is the reachability line ST-05 asked for).
  A3  H32 and H64: D in [1.03, 1.6] (a mild erosion: linked neutral diversity at equilibrium about 0.6-0.97 of the
      no-sweep value at Day's 230-sweep load on a 36.8 M map).
  A4  D(H64) > D(H32) and D(P64) > D(P32) (D rises with load).

WHAT EACH SIDE PREDICTS AND WHAT EACH OUTCOME MEANS
  Critic side (G2c/B6c as read in R4-G2c: parallel models keep variation): H-cells D well below Hancock's "no
    variation" (D << 10). Day side (his rebuttal in R4-G2c: his models are not strictly serial, so the objection
    does not apply): the same. On H, both sides predict variation persists. The two-sided question is how much:
    D >= 2 on 36.8 M (A3 miss high) would mean Day's 230-sweep load roughly halves linked diversity. That is a
    prediction of his model which the critics could test against human diversity data (not done here). D in the A3
    band means the free-recombination conclusion survives linkage at human scale.
  Reachability: A2 shows the metric can register strong erosion (the falsifier G2c lacked). If A2 misses, the probe
    cannot show erosion and the H result is uninformative.
VERDICT MOVES: none in this run (review pending, D-72). If A1-A3 hold, R4-G2c's P5 gap ("linked sites not
covered") is closed in the direction of "parallel models keep most linked variation at human-map scale". G2c/B6c
stay `supported` as conditionals, and their falsifier gains a reachable positive control.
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

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "raw")
KN = 500
UN = 2.5e-5
S = 0.01


def linked_run(M, MU, L, burn, T, rng, Kn=KN, u=UN, s=S):
    npos = (np.arange(Kn) + 0.5) / Kn
    Gn = (rng.random((Kn, 1)) > rng.random((Kn, M))).astype(np.uint8)   # p_i ~ U(0,1), alleles iid given p_i
    Gb = np.zeros((0, M), dtype=np.uint8)
    bpos = np.zeros(0)
    num = den = 0.0
    n_fix = 0
    mid_acc = 0.0
    rec = 0
    hn0 = hn1 = None
    for g in range(burn + T):
        if Gb.shape[0]:
            lf = s * Gb.sum(axis=0, dtype=np.int64)
            w_ = np.exp(lf - lf.max())
        else:
            w_ = np.ones(M)
        cw = np.cumsum(w_)
        cw /= cw[-1]
        a = np.minimum(np.searchsorted(cw, rng.random(M)), M - 1)
        b = np.minimum(np.searchsorted(cw, rng.random(M)), M - 1)
        pos = np.concatenate([npos, bpos])
        mask = f8a.map_mask(pos, ("line", L, 1), M, rng)
        Gall = np.concatenate([Gn, Gb]) if Gb.shape[0] else Gn
        p0 = Gn.mean(axis=1)
        Gall = np.where(mask, np.take(Gall, b, axis=1), np.take(Gall, a, axis=1))
        Gn = np.ascontiguousarray(Gall[:Kn])
        Gb = np.ascontiguousarray(Gall[Kn:])
        p1 = Gn.mean(axis=1)
        if g >= burn:
            num += float(((p1 - p0) ** 2).sum())
            den += float((p0 * (1 - p0)).sum() / M)
            if g == burn:
                hn0 = float((2 * p0 * (1 - p0)).mean())
        nmut = rng.poisson(M * u * Kn)
        if nmut:
            li = rng.integers(0, Kn, nmut)
            hi = rng.integers(0, M, nmut)
            Gn[li, hi] ^= 1
        nm = rng.poisson(MU) if MU else 0
        if nm:
            new = np.zeros((nm, M), dtype=np.uint8)
            new[np.arange(nm), rng.integers(0, M, nm)] = 1
            Gb = np.concatenate([Gb, new]) if Gb.shape[0] else new
            bpos = np.concatenate([bpos, rng.random(nm)])
        if Gb.shape[0]:
            cnt = Gb.sum(axis=1, dtype=np.int64)
            fixed = cnt == M
            if g >= burn:
                n_fix += int(fixed.sum())
            keep = ~(fixed | (cnt == 0))
            if not keep.all():
                Gb = Gb[keep]
                bpos = bpos[keep]
                cnt = cnt[keep]
            if g >= burn and (g - burn) % 50 == 0:
                f = cnt / M
                mid_acc += float(((f > 0.1) & (f < 0.9)).sum())
                rec += 1
        elif g >= burn and (g - burn) % 50 == 0:
            rec += 1
    hn1 = float((2 * Gn.mean(axis=1) * (1 - Gn.mean(axis=1))).mean())
    return dict(D=num / den, num=num, den=den, k=n_fix / T, n_mid=mid_acc / max(rec, 1), hn0=hn0, hn1=hn1)


def cells(smoke):
    base = [("C0", 36.8, 0), ("H32", 36.8, 32), ("H64", 36.8, 64), ("P32", 0.5, 32), ("P64", 0.5, 64)]
    M = 2000 if smoke else 20000
    out = []
    for name, L, MU in base:
        out.append(dict(name=name, L=L, MU=MU * (0.1 if smoke else 1), M=M, burn=300 if smoke else 3000,
                        T=300 if smoke else 3000, reps=2 if smoke else 3,
                        label="A21|%s|line%g|M%d|MU%g" % (name, L, M, MU)))
    return out


def job(args):
    c, rep = args
    rng = np.random.default_rng(np.random.SeedSequence([20261212, zlib.crc32(c["label"].encode()), rep]))
    t0 = time.process_time()
    r = linked_run(c["M"], c["MU"], c["L"], c["burn"], c["T"], rng)
    return dict(label=c["label"], cell=c, rep=rep, cpu_s=time.process_time() - t0, host=os.uname().nodename, **r)


def main():
    smoke = len(sys.argv) > 1 and sys.argv[1] == "smoke"
    cs = cells(smoke)
    tasks = sorted([(c, r) for c in cs for r in range(c["reps"])], key=lambda t: -t[0]["MU"])
    fn = os.path.join(RAW, "a21_linked_sites%s.jsonl" % ("_smoke" if smoke else ""))
    rows = []
    with Pool(int(os.environ.get("A21_WORKERS", "6"))) as p, open(fn, "w") as fh:
        for row in p.imap_unordered(job, tasks):
            rows.append(row)
            fh.write(json.dumps(row) + "\n")
            fh.flush()
            print("done", row["label"], "rep", row["rep"], "D %.3f cpu %.0f s" % (row["D"], row["cpu_s"]), flush=True)
    res = {}
    print("\ncell  L     MU   D (pooled)  D reps                 k/gen   n_mid   Hn start->end")
    for c in cs:
        rs = [x for x in rows if x["label"] == c["label"]]
        D = sum(x["num"] for x in rs) / sum(x["den"] for x in rs)
        ds = [x["D"] for x in rs]
        res[c["name"]] = dict(D=D, reps=ds, k=float(np.mean([x["k"] for x in rs])),
                              n_mid=float(np.mean([x["n_mid"] for x in rs])))
        print("%-4s  %-5g %-4g %.3f      %-22s %.3f   %6.0f   %.4f->%.4f" % (
            c["name"], c["L"], c["MU"], D, ", ".join("%.3f" % d for d in ds), res[c["name"]]["k"],
            res[c["name"]]["n_mid"], np.mean([x["hn0"] for x in rs]), np.mean([x["hn1"] for x in rs])))
    a1 = 0.97 <= res["C0"]["D"] <= 1.03
    a2 = res["P32"]["D"] > 3 and res["P64"]["D"] > 3
    a3 = all(1.03 <= res[k]["D"] <= 1.6 for k in ("H32", "H64"))
    a4 = res["H64"]["D"] > res["H32"]["D"] and res["P64"]["D"] > res["P32"]["D"]
    print("PREDICTIONS: A1=%s A2=%s A3=%s A4=%s" % tuple("hit" if x else "miss" for x in (a1, a2, a3, a4)))
    json.dump(dict(cells=res, P=dict(A1=a1, A2=a2, A3=a3, A4=a4)), open(fn.replace(".jsonl", ".json"), "w"), indent=1)


if __name__ == "__main__":
    main()
