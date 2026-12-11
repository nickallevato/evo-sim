"""F8d / M-126: is gene flow "a structural hindrance to the pace of fixation"? Island-model
Wright-Fisher, rate and latency of species-wide fixation against migration. (D-49 W7, roadmap F8,
compute-manifest.md part 2 row M-126; Gap: owner.)

Registered 2026-12-10, before any main run. Seed: SeedSequence(20261211).
Engine: new island model below (no existing structured engine in research/checks/); wf.py supplies
the panmictic references (kimura_u, diffusion_cond_fix_time). Nothing is edited.

Target object and quotes
------------------------
M-126 (new_claim; no claim node). Day, gene-flow@L3 (voxday.net "Neutral Drift and Gene Flow",
2026-11-08; source map docs/research/math/sources/gene-flow.md): "gene flow not only doesn't help,
it is a structural hindrance to the pace of fixation by both natural selection and neutral
substitution." Day's own Hard Limits paper, B7 q1 (Z22129121, s Third Objection): "Maruyama's
invariance principle (1970, 1974) holds that under conservative migration the neutral substitution
rate is exactly mu and the neutral fixation probability exactly 1/(2N)". No critic has answered the
post first-hand; the critic-side prediction is the M-126 critic position (rate unchanged by
structure, latency not held), which rests on that same principle.

Readings of "pace" (rule RD; all three are scored, none is chosen here)
- R-rate:    structure lowers the substitution rate (fixations per generation = supply x P_fix).
- R-latency: structure lengthens the time from origin to species-wide fixation.
- R-flow:    more gene flow itself slows fixation (the literal subject of the sentence).
Materiality: Day's accounting gap is a rate over a window; only R-rate moves a count. Latency shifts
an empty-start count by the extra transit once (M-201), at most (L - 1) x 4 N_T generations.

Model
-----
D = 10 demes of n = 100 diploids (N_T = 1,000, 2,000 gene copies), genic selection (copy fitness
1 + s), soft selection (deme sizes fixed), conservative island migration. Each generation in every
deme: p -> p(1+s)/(1+sp); p -> (1-m) p + m pbar (pbar = mean over demes); k ~ Binomial(2n, p).
m = 1 is exactly panmictic Wright-Fisher of N_T (sum of independent binomials at a common p).
Migration grid: 4nm in {0.2, 1, 5, 20} (m = 0.0005, 0.0025, 0.0125, 0.05) and m = 1 (pan).
Classes per m:
  Nd   neutral, deme 0 starts all mutant (species frequency 0.1): 4,000 reps (martingale test).
  Nn   neutral, one new copy in deme 0: until 2,000 fixations (cap 8e6 reps).
  S4   s = 0.002 (2 N_T s = 4), one new copy in deme 0: until 3,000 fixations (cap 4e6 reps).
  S20  s = 0.01  (2 N_T s = 20), one new copy in deme 0: until 3,000 fixations (cap 2e6 reps).
20 cells. A replicate unabsorbed after 400 x N_T generations is censored and reported.

Theory used for the audit's numbers (fixed now): F_ST(m) = 1 / (1 + 4nm D^2/(D-1)^2) (Nei and
Takahata 1993 form); latency factor L(m) = 1/(1 - F_ST) = 1 + (D-1)^2 / (4nm D^2):
4nm 0.2 -> 5.05; 1 -> 1.81; 5 -> 1.162; 20 -> 1.041. Under the many-demes diffusion
N_e s_e = N_T s, so P_fix is unchanged and the conditional time scales by about L.

Statistics and bands (per cell; exhaustive and exclusive)
---------------------------------------------------------
r_P = P_fix(m) / P_fix(pan) for S4 and S20; r_P = P_fix(m) x 2 N_T for Nn; tol_P = max(0.10, 3 SE).
  slower: r_P < 1 - tol_P      invariant: |r_P - 1| <= tol_P      faster: r_P > 1 + tol_P
r_T = mean conditional fixation time (m) / (pan), with SE by the delta method.
  longer: r_T >= 1.25          similar: 0.80 < r_T < 1.25          shorter: r_T <= 0.80
R-flow (per class): Delta = t(4nm 20) - t(4nm 1), SE combined:
  flow slows: Delta > 3 SE     flow speeds: Delta < -3 SE      flat: otherwise
Summary per reading (each exhaustive over the cell bands):
  R-rate:    "Day" if any S4/S20/Nn cell at 4nm <= 1 is slower; "critic" if every cell of every m
             is invariant; "neither" otherwise (no slower cell at 4nm <= 1, but some cell not invariant).
  R-latency: "Day" if every class (Nn, S4, S20) is longer at both 4nm = 0.2 and 4nm = 1;
             "not supported" otherwise.
  R-flow:    "Day" if any class shows flow slows; "refuted" if every class shows flow speeds;
             "open" otherwise.
Engine bands (gate verdict moves; reported first): G1 Nd P_fix within 3 SE of 0.1 at every m
(martingale; fails only if migration is not conservative or the code is wrong); G2 pan cells: Nn
conditional time within 3 SE of wf.diffusion_cond_fix_time(1000, 0) (= 3,996), S4/S20 P_fix within
3 SE of wf.kimura_u(1000, s), S4/S20 conditional time within 5% of wf.diffusion_cond_fix_time.

Predictions (registered; each can fail)
---------------------------------------
Day side (gene-flow@L3, all readings, as he states it for "both natural selection and neutral
substitution"): R-rate "Day" (slower) and R-latency "Day" (longer).
  Reachable: R-rate "Day" needs P_fix of a beneficial allele to fall at strong structure (finite-D
  and strong-F_ST effects can move it); for the neutral class the band is reachable only through an
  engine fault (G1/Nn invariance is a theorem), so the neutral rate cell is an engine check, not a
  test of Day. R-latency "Day" is reached if r_T >= 1.25 at 4nm <= 1.
Critic side (M-126 position, resting on Day's own B7 q1): R-rate "critic" (invariant) for all
classes; latency is not disputed (critics predict longer as well; the band cannot separate sides).
  Reachable: every r_P within tol_P of 1.
Audit (numeric):
  A1 G1 and G2 hold.
  A2 Nn: r_P invariant at every m.
  A3 S4, S20: r_P invariant at 4nm >= 1; at 4nm = 0.2 within [0.85, 1.15].
  A4 Nn: r_T in L(m) x [0.85, 1.15] at every m.
  A5 S4, S20: r_T in L(m) x [0.75, 1.25] at every m.
  A6 R-flow "refuted" (more flow, faster fixation); R-latency "Day"; R-rate "critic".

Verdict moves (decided now; applied at write-up)
-------------------------------------------------
M-126 has no claim node; no verdict field moves. The write-up sets M-126's tier to T4 and its
readings table: R-rate "critic" -> Day's sentence fails under the rate reading (the only reading
that bears on the accounting gap), with his own B7 q1 as the reason; R-rate "Day" with a selected-
class drop > 25% (R1) -> a point for Day's rate reading, and the lead decides whether to open a
node. R-latency "Day" -> Day's direction holds under the latency reading (both sides agree; it moves
an empty-start count only, M-201). R-flow "refuted" -> the literal reading fails (more gene flow
speeds species-wide fixation). Any engine-band failure: no move; report.
What this cannot say: the real migration rates and deme structure of the human and chimpanzee
lineages (variables_missing), hard selection, isolation by distance, or post-split gene flow (K4).

Resources (measured locally 2026-12-10, one worker)
---------------------------------------------------
Local smoke (--smoke: all 20 cells, real Pool, 1 worker, tiny targets): 10 s wall, peak RSS 80 MB.
Engine throughput measured locally: 0.58-0.61 us per replicate-generation in batches of 2,000-50,000
(1.1 us at 50 active); a batch of 50,000 new neutral copies at 4nm = 1 took 1.24 CPU-s to absorption.
Main estimate from that: Nn about 160 CPU-s per m (about 4e6 reps), S4 about 45 s, S20 and Nd under
20 s each: about 20 CPU-min in total (0.35 CPU-h; the manifest's 4 CPU-h was unmeasured), wall about
5 min at 6 workers. Peak RSS estimate under 100 MB per worker (batch 50,000 x 10 demes). Not yet
measured on a host: run --hostsmoke first. Workers: min(6, free cores); builder also fits.
Launch (lead, when a host has free slots; commit and push first):
  rsync -a research/checks/f8d_m126_island.py research/checks/wf.py na-workhorse:projects/evo-sim/research/checks/
  ssh -o BatchMode=yes na-workhorse 'cd ~/projects/evo-sim && uptime && nohup research/.venv/bin/python -I \
      research/checks/f8d_m126_island.py --hostsmoke --workers 6 > research/checks/results/raw/f8d_hostsmoke.out 2>&1 < /dev/null &'
  (host smoke: every cell, registered parameters, real pool; read it, then launch the main)
  ssh -o BatchMode=yes na-workhorse 'cd ~/projects/evo-sim && nohup /usr/bin/time -v research/.venv/bin/python -I \
      research/checks/f8d_m126_island.py --workers 6 --out research/checks/results/raw/f8d_m126.json \
      > research/checks/results/raw/f8d_m126.out 2>&1 < /dev/null &'
Collect:
  rsync -a 'na-workhorse:projects/evo-sim/research/checks/results/raw/f8d_*' research/checks/results/raw/
  and write raw/f8d_m126.host (hostname, md5 of the script and wf.py).
"""
import os, sys, json, time, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # allow `python -I`

import numpy as np
from multiprocessing import Pool
import wf

SEED = 20261211
D, n = 10, 100
NT = D * n
M = 2 * n
FOUR_NM = (0.2, 1.0, 5.0, 20.0)
M_GRID = [("4nm" + f"{x:g}", x / (4 * n)) for x in FOUR_NM] + [("pan", 1.0)]
CLASSES = {  # name: (s, start, reps or fixation target, cap)
    "Nd": (0.0, "deme", 4000, None),
    "Nn": (0.0, "new", 2000, 8_000_000),
    "S4": (0.002, "new", 3000, 4_000_000),
    "S20": (0.01, "new", 3000, 2_000_000),
}


def L_factor(four_nm):
    return 1 + (D - 1) ** 2 / (four_nm * D ** 2)


def island_batch(R, m, s, start, rng, max_gens):
    """R replicates to absorption. Returns (fixed bool[R], t_abs int[R], -1 = censored)."""
    k = np.zeros((R, D), dtype=np.int64)
    if start == "new":
        k[:, 0] = 1
    elif start == "deme":
        k[:, 0] = M
    else:
        raise ValueError(start)
    idx = np.arange(R)
    t_abs = np.full(R, -1, dtype=np.int64)
    fixed = np.zeros(R, dtype=bool)
    g = 0
    while idx.size and g < max_gens:
        g += 1
        p = k / M
        if s:
            p = p * (1 + s) / (1 + s * p)
        if m >= 1.0:
            p = np.broadcast_to(p.mean(1, keepdims=True), p.shape)
        elif m > 0:
            p = (1 - m) * p + m * p.mean(1, keepdims=True)
        k = rng.binomial(M, p)
        tot = k.sum(1)
        done = (tot == 0) | (tot == M * D)
        if done.any():
            j = idx[done]
            t_abs[j] = g
            fixed[j] = tot[done] == M * D
            keep = ~done
            idx, k = idx[keep], k[keep]
    return fixed, t_abs


def cells(mode="main"):
    out = []
    for mlab, m in M_GRID:
        for cl, (s, start, tgt, cap) in CLASSES.items():
            if mode != "main":
                tgt = {"Nd": 40, "Nn": 3, "S4": 5, "S20": 10}[cl] if mode == "smoke" else {"Nd": 8, "Nn": 1, "S4": 2, "S20": 2}[cl]
                cap = 400_000 if cap else None
            out.append(dict(name=f"{cl}_{mlab}", cls=cl, mlab=mlab, m=m, s=s, start=start, target=tgt, cap=cap))
    return out


def run_cell(args):
    cell, seed_seq, mode = args
    rng = np.random.default_rng(seed_seq)
    max_gens = 400 * NT if mode != "hostsmoke" else 20 * NT
    t0 = time.process_time()
    rec = dict(cell)
    if cell["start"] == "deme":
        fixed, t_abs = island_batch(cell["target"], cell["m"], cell["s"], "deme", rng, max_gens)
        ok = t_abs >= 0
        rec.update(n=int(cell["target"]), censored=int((~ok).sum()), n_fix=int((fixed & ok).sum()),
                   t_abs_mean=float(t_abs[ok].mean()) if ok.any() else None)
    else:
        batch = 50_000 if mode == "main" else 5_000
        nrep, censored, t_fix = 0, 0, []
        while len(t_fix) < cell["target"] and nrep < cell["cap"]:
            fixed, t_abs = island_batch(batch, cell["m"], cell["s"], "new", rng, max_gens)
            nrep += batch
            censored += int((t_abs < 0).sum())
            t_fix.extend(t_abs[fixed & (t_abs >= 0)].tolist())
        rec.update(n=nrep, censored=censored, n_fix=len(t_fix), t_fix=t_fix)
    rec["cpu_s"] = time.process_time() - t0
    try:
        import resource
        rec["maxrss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    except Exception:
        rec["maxrss_mb"] = None
    return rec


def pstats(r):
    p = r["n_fix"] / r["n"] if r["n"] else float("nan")
    return p, (np.sqrt(p * (1 - p) / r["n"]) if r["n"] else float("nan"))


def tstats(r):
    t = np.asarray(r.get("t_fix", []), float)
    if t.size < 2:
        return float("nan"), float("nan")
    return t.mean(), t.std(ddof=1) / np.sqrt(t.size)


def analyse(recs):
    by = {r["name"]: r for r in recs}
    lines = []
    P = lines.append
    out = dict(cells={})
    # engine bands
    g1 = True
    for mlab, _ in M_GRID:
        p, se = pstats(by[f"Nd_{mlab}"])
        ok = se > 0 and abs(p - 0.1) <= 3 * se
        g1 &= bool(ok)
        P(f"G1 Nd_{mlab}: P_fix={p:.4f} +- {se:.4f} (target 0.1) -> {'pass' if ok else 'FAIL'}")
    g2 = True
    t, se = tstats(by["Nn_pan"])
    ref = wf.diffusion_cond_fix_time(NT, 0.0)
    ok = np.isfinite(t) and abs(t - ref) <= 3 * se
    g2 &= bool(ok)
    P(f"G2 Nn_pan: t={t:.0f} +- {se:.0f} vs diffusion {ref:.0f} -> {'pass' if ok else 'FAIL'}")
    for cl in ("S4", "S20"):
        s = CLASSES[cl][0]
        p, pse = pstats(by[f"{cl}_pan"])
        u = wf.kimura_u(NT, s)
        t, tse = tstats(by[f"{cl}_pan"])
        tref = wf.diffusion_cond_fix_time(NT, s)
        okp = pse > 0 and abs(p - u) <= 3 * pse
        okt = np.isfinite(t) and abs(t / tref - 1) <= 0.05
        g2 &= bool(okp and okt)
        P(f"G2 {cl}_pan: P_fix={p:.5f} +- {pse:.5f} vs Kimura {u:.5f} ({'pass' if okp else 'FAIL'}); "
          f"t={t:.0f} vs diffusion {tref:.0f} ({t/tref:.3f}; {'pass' if okt else 'FAIL'})")
    gates = bool(g1 and g2)
    P("engine bands: " + ("pass" if gates else "FAIL (no verdict move)"))
    out["engine_ok"] = gates
    # per-cell bands
    a2 = a3 = a4 = a5 = True
    for cl in ("Nn", "S4", "S20"):
        ppan, ppse = pstats(by[f"{cl}_pan"])
        tpan, tpse = tstats(by[f"{cl}_pan"])
        for mlab, m in M_GRID:
            r = by[f"{cl}_{mlab}"]
            p, pse = pstats(r)
            if cl == "Nn":
                rP, rPse = p * 2 * NT, pse * 2 * NT
            else:
                rP = p / ppan
                rPse = rP * np.sqrt((pse / p) ** 2 + (ppse / ppan) ** 2) if p > 0 else float("nan")
            tolP = max(0.10, 3 * rPse) if np.isfinite(rPse) else float("nan")
            bP = "slower" if rP < 1 - tolP else ("faster" if rP > 1 + tolP else "invariant")
            t, tse = tstats(r)
            rT = t / tpan
            rTse = rT * np.sqrt((tse / t) ** 2 + (tpse / tpan) ** 2) if np.isfinite(t) else float("nan")
            bT = "longer" if rT >= 1.25 else ("shorter" if rT <= 0.80 else "similar")
            out["cells"][r["name"]] = dict(r_P=rP, r_P_se=rPse, band_P=bP, r_T=rT, r_T_se=rTse, band_T=bT,
                                           t=t, t_se=tse, p=p, n=r["n"], n_fix=r["n_fix"], censored=r["censored"])
            line = (f"{r['name']}: P_fix={p:.3g} r_P={rP:.3f} (tol {tolP:.3f}) {bP}; t={t:.0f} r_T={rT:.3f} {bT}"
                    f"; n_fix {r['n_fix']}/{r['n']} cens {r['censored']}")
            if mlab != "pan":
                x = float(mlab[3:])
                Lx = L_factor(x)
                line += f"; L={Lx:.3f}"
                if cl == "Nn":
                    a2 &= bP == "invariant"
                    a4 &= bool(0.85 * Lx <= rT <= 1.15 * Lx)
                else:
                    if x >= 1:
                        a3 &= bP == "invariant"
                    else:
                        a3 &= bool(0.85 <= rP <= 1.15)
                    a5 &= bool(0.75 * Lx <= rT <= 1.25 * Lx)
            P(line)
    c = out["cells"]
    low = [f"{cl}_4nm{x:g}" for cl in ("Nn", "S4", "S20") for x in (0.2, 1.0)]
    if any(c[k]["band_P"] == "slower" for k in low):
        rr = "Day"
    elif all(v["band_P"] == "invariant" for v in c.values()):
        rr = "critic"
    else:
        rr = "neither"
    rl = "Day" if all(c[f"{cl}_4nm{x:g}"]["band_T"] == "longer" for cl in ("Nn", "S4", "S20") for x in (0.2, 1.0)) \
        else "not supported"
    flows = []
    for cl in ("Nn", "S4", "S20"):
        a, b = c[f"{cl}_4nm20"], c[f"{cl}_4nm1"]
        dl = a["t"] - b["t"]
        se = np.hypot(a["t_se"], b["t_se"])
        flows.append("flow slows" if dl > 3 * se else ("flow speeds" if dl < -3 * se else "flat"))
    rf = "Day" if "flow slows" in flows else ("refuted" if all(f == "flow speeds" for f in flows) else "open")
    P(f"R-rate: {rr}; R-latency: {rl}; R-flow: {rf} ({flows})")
    a6 = rr == "critic" and rl == "Day" and rf == "refuted"
    P(f"A2 {'hit' if a2 else 'miss'}; A3 {'hit' if a3 else 'miss'}; A4 {'hit' if a4 else 'miss'}; "
      f"A5 {'hit' if a5 else 'miss'}; A6 {'hit' if a6 else 'miss'}")
    P(f"Day-side prediction (R-rate Day, R-latency Day): {'hit' if (rr == 'Day' and rl == 'Day') else 'miss'}; "
      f"critic-side (R-rate critic): {'hit' if rr == 'critic' else 'miss'}")
    out.update(R_rate=rr, R_latency=rl, R_flow=rf, flows=flows, A2=bool(a2), A3=bool(a3), A4=bool(a4),
               A5=bool(a5), A6=bool(a6))
    return lines, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--smoke", action="store_true", help="local: every cell, tiny targets, exercises the analysis")
    ap.add_argument("--hostsmoke", action="store_true", help="every cell, tiny targets, capped generations")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    mode = "smoke" if a.smoke else ("hostsmoke" if a.hostsmoke else "main")
    cl = cells(mode)
    seeds = np.random.SeedSequence(SEED).spawn(len(cl))
    t0 = time.time()
    print(f"f8d M-126: {len(cl)} cells, workers={a.workers}, mode={mode}", flush=True)
    recs = []
    with Pool(a.workers) as pool:
        for rec in pool.imap_unordered(run_cell, [(c, sd, mode) for c, sd in zip(cl, seeds)]):
            print(f"  done {rec['name']}: n={rec['n']} n_fix={rec['n_fix']} censored={rec['censored']} "
                  f"cpu={rec['cpu_s']:.1f}s rss={rec['maxrss_mb']:.0f}MB", flush=True)
            recs.append(rec)
    lines, out = analyse(recs)
    print("\n".join(lines))
    print(f"wall {time.time()-t0:.1f}s; total cpu {sum(r['cpu_s'] for r in recs):.1f}s")
    if a.out:
        with open(a.out, "w") as f:
            json.dump(dict(meta=dict(seed=SEED, D=D, n=n, mode=mode), cells=recs, analysis=out, lines=lines), f)


if __name__ == "__main__":
    main()
