"""F8c / M-105: does dividing a discrete-generation fixation time by d match an age-structured
population's fixation time? (D-49 W7, roadmap F8, compute-manifest.md part 2 row M-105; Gap: owner.)

Registered 2026-12-10, before any main run. Seed: SeedSequence(20261210).
Engine: new age-class model below; life table, d and Euler-Lotka helpers imported from wf_hc.py
(C2 / R4-H-C2), diffusion fixation time from wf.py (B0.4). Neither is edited.

Target object and quotes (source-map locators; no Q ids are assigned to these rows)
-----------------------------------------------------------------------------------
M-105 (used by A4c). Day, evo005@LNone: "Incorporating d means the 14,648-generation fixation time at
the empirical s for N_e = 10,000 becomes roughly 18,310 generations." Day, evo006@L44: "The only
innovation on my part is to provide the necessary time-weighted correction for overlapping
generations". Duffy reading Day's slide, gg1@01:14:35 (GG-47): "If Kimura's formula gives a fixation
time of 20 generations assuming complete replacement each generation, the actual fixation time in a
population where selection operates at 80% efficiency will take approximately 25 generations."
Critic side, Hancock, A4e q2 (GG-18, 2026-10-03 t=00:48:29): "And you just scale that effective
population size by the slowdown of drift due to overlapping generations."
Settled context: M-013 / R4-H-C2 showed (deterministic phase only) that d x s is exact for a
hazard-scale s and that the factor is 1 for a per-generation s. Day's case is 2 Ne s = 3
(Ne 1e4, s 1.5e-4), where drift dominates and the deterministic result does not carry over.
This check adds the stochastic phase: one new copy, drift and selection, to fixation.

Model
-----
Haploid clonal types A (resident) and B (mutant), yearly age classes 0..44 on the Siler table with
e0 = 32 (wf_hc.life_table_for_e0(32), fertility flat 15-44, R0 = 1): T = 29.71 y (mean age of
mothers), Day's d from his eq. 3.3 on this table d = 0.789 (wf_hc.day_d), lifetime offspring
variance of a newborn Vk = 2.072 (computed below). Post-reproductive ages (>= 45) carry no genes
forward and are not tracked. Each year: exactly B newborns; each newborn is type B with probability
W_B / (W_A + W_B), W = sum_x n(x) b(x) (fecundity-weighted parents at the start of the year);
each individual in class x survives to x+1 with probability exp(-mu(x)). Mutant absorption: lost
when no B remains in ages 0-44, fixed when no A remains there. Time is counted in years and
converted to generations by T.
Arms: V0 neutral; V1 hazard scale, mutant hazard mu(x)(1 - s) at all ages (Day's d applies, R4-H-C2);
V3 per-generation scale, mutant fecundity b(x)(1 + s) at all ages (factor 1, R4-H-C2).
Starts: "new" = one mutant newborn in class 0 (reproductive-value frequency p0 = 1/(B T));
"half" = each resident class split Binomial(n(x), 1/2) (calibration of Ne).

Grid (fixed now; derived from the table, no run): N_eq_pred(B) = B T / (2 Vk) (diploid-equivalent
effective size, haploid analogue of Hill 1972). Nominal s = target / (2 N_eq_pred(B)).
  calibration "half", V0: B = 20 (2000 reps), B = 100 (2000 reps), B = 1000 (400 reps)
  N0  "new", V0, B = 20: until 800 fixations (cap 3e6 reps)
  V1 and V3 "new": (B 100, 2Ns 3), (B 100, 2Ns 30), (B 1000, 2Ns 300); until 1500 fixations at
  2Ns 3 and 1000 at 2Ns 30 and 300 (cap 2e6 reps each). 2Ns 3 is Day's own point (2 x 1e4 x 1.5e-4).
Stopping rule: batches of reps until the fixation target or the cap; a replicate still segregating
after max_years (40 x 4 N_eq_pred x T years) is counted as censored and reported.

Statistics
----------
Ne_hat(B) = mean absorption time from "half" (generations) / (4 ln 2) (diffusion, p = 1/2).
t_ref(s) = wf.diffusion_cond_fix_time(Ne_hat, s, p = 1/(B T)) (Kimura-Ohta conditional time, genic,
           discrete generations at the measured Ne).
rho_obs = mean conditional fixation time of the cell (generations) / t_ref(s_nom).
rho_D   = 1/d = 1.267  (Day: divide the discrete-model time by d).
rho_C   = t_ref(s_gen) / t_ref(s_nom), s_gen = ln(R0_B / R0_A) (the per-generation coefficient;
          V3: ln(1 + s); V1: about 0.78 s) (Hancock / standard: Ne scaling plus per-generation s).
SE of rho_obs: delta method on the cell's SE and on Ne_hat's SE (numerical elasticity of t_ref).
tau = max(0.05, 3 SE_rel(rho_obs)).

Bands (per cell, exhaustive and exclusive)
------------------------------------------
If |rho_D - rho_C| < 2 tau x (rho_D + rho_C)/2 the cell is NON-DISCRIMINATING:
  ND-consistent  rho_obs within tau (relative) of rho_C or of rho_D
  ND-neither     otherwise
Else (discriminating; the two windows cannot overlap):
  C   |rho_obs - rho_C| <= tau rho_C    (standard: Ne scaling plus per-generation s suffices)
  D   |rho_obs - rho_D| <= tau rho_D    (Day: overlap divides the time by d)
  N   neither (reported with its side: below both, between, above both)
Engine bands: E1 Ne_hat / N_eq_pred(B) in [0.85, 1.15] for each B (checks the grid's 2Ns labels
only; the cell bands use Ne_hat, so an E1 miss relabels 2Ns and does not gate). E2 (gates): N0 P_fix
x B T within 3 SE of 1 (reproductive-value martingale), and N0 conditional time / (4 Ne_hat(20)) in
[0.90, 1.10]. If E2 fails it is reported first and the cell bands are read as provisional (no
verdict move from them).

Predictions (registered; each can fail)
---------------------------------------
Day side: rho_obs = 1/d wherever d is the correction, i.e. band D in the cells that use his s. Day
does not state whether s = 1.5e-4 is per generation or hazard scale (M-013: not retrieved), so his
prediction is D in the V3 cells (per-generation s) and D in V1 2Ns 3 (his own case).
  Reachable: V3 lands in D if overlap slows per-generation selection beyond what Ne absorbs
  (rho_obs near 1.27); V1 at 2Ns 3 lands in D if the division holds in the drift-dominated regime.
Critic side (Hancock): band C in every discriminating cell; Ne scaling handles overlap.
  Reachable: C needs rho_obs within tau of rho_C (about 1.0 in V3, 1.10 in V1 at 2Ns 3); it fails
  if V3 sits near 1.27 or outside both windows.
Audit (numeric, from the diffusion and R4-H-C2 before the run):
  A1 E1 holds (Ne_hat / N_eq_pred within 15%).   A2 E2 holds.
  A3 V3 cells: band C at 2Ns 3, 30, 300; rho_obs in [0.95, 1.07].
  A4 V1 at 2Ns 3: band C, rho_obs in [1.03, 1.17] (rho_C about 1.10; rho_D 1.267).
  A5 V1 at 2Ns 30 and 300: ND-consistent (rho_C about 1.20 and 1.22 against 1.267).

Verdict moves (decided now; applied at write-up, not by this script)
--------------------------------------------------------------------
- Materiality ceiling: at Day's d = 0.80 the division changes the time by exactly 25%, and R1 needs
  more than 25%. No band can flip an A4c field by itself; the result sets M-105's tier to T4 and
  fills A4c's readings table (rule RD: per-generation reading and hazard reading).
- V3 in C: under the per-generation reading the /d step is not needed; it goes to the slip ledger
  (25.0%, at the R1 threshold). V3 in D: the /d step is needed even for per-generation s; record a
  point for Day in A4c and M-107 (Hancock's Ne-scaling statement then fails at this table).
- V1 2Ns 3 in C: under the hazard reading /d overstates Day's own case (by rho_D / rho_C, about
  15%): slip ledger. V1 2Ns 3 in D: the hazard reading holds as stated.
- Any N or ND-neither, or a failed engine band: no move; M-013 is reopened as a finding.
What this cannot say: whether published aDNA s values are per generation or hazard scale (M-013),
nor anything about the census-to-Ne ratio of real humans.

Resources (measured locally 2026-12-10, one worker; see the queue note in compute-manifest.md part 2)
-----------------------------------------------------------------------------------------------------
Local smoke (--smoke, small B, all 10 cells, real Pool, 1 worker): 60 s wall, peak RSS 81 MB.
Engine throughput measured locally: 4.3-6.1 us per replicate-year (B 100 and 1000, batched), up to
9 us with few active replicates. Main estimate from expected replicate-years per cell: cal_B20 2 min,
cal_B100 10 min, cal_B1000 about 25-30 min, N0_B20 about 15 min, V1/V3 at 2Ns 3 about 35 min each,
the four 2Ns 30/300 cells about 4 min each: about 2.3 CPU-h in total, wall about 40 min at 6
workers (bounded by the two 2Ns-3 cells). Peak RSS estimate about 150 MB per worker (batch 20,000 x
45 classes, int64). Not yet measured on a host: the host smoke (--hostsmoke: registered B and s,
tiny targets, years capped at 3,000) must print per-cell cpu and rss before the main. Workers:
min(6, free cores) on na-workhorse; builder also fits (RAM under 1 GB in total).
Launch (lead, when na-workhorse has free slots; commit and push first):
  rsync -a research/checks/f8c_m105_overlap_sweep.py research/checks/wf.py research/checks/wf_hc.py \
      na-workhorse:projects/evo-sim/research/checks/
  ssh -o BatchMode=yes na-workhorse 'cd ~/projects/evo-sim && uptime && nohup research/.venv/bin/python -I \
      research/checks/f8c_m105_overlap_sweep.py --hostsmoke --workers 6 > research/checks/results/raw/f8c_hostsmoke.out 2>&1 < /dev/null &'
  (host smoke: every cell, registered B and s, real pool; read it, then launch the main)
  ssh -o BatchMode=yes na-workhorse 'cd ~/projects/evo-sim && nohup /usr/bin/time -v research/.venv/bin/python -I \
      research/checks/f8c_m105_overlap_sweep.py --workers 6 --out research/checks/results/raw/f8c_m105.json \
      > research/checks/results/raw/f8c_m105.out 2>&1 < /dev/null &'
Collect:
  rsync -a 'na-workhorse:projects/evo-sim/research/checks/results/raw/f8c_*' research/checks/results/raw/
  and write raw/f8c_m105.host (hostname, md5 of the script, wf.py and wf_hc.py).
"""
import os, sys, json, time, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # allow `python -I`

import numpy as np
from multiprocessing import Pool
import wf
import wf_hc as h

SEED = 20261210
A_MAX = 45          # ages 0..44 carry genes forward (fertility 15-44)
E0 = 32.0


def life_table():
    mu = h.life_table_for_e0(E0)
    b = h.fert_schedule(mu)
    d, T = h.day_d(mu, b)
    return mu, b, d, T


def lifetime_vk(mu, b):
    """Var of lifetime births of a newborn: given death in class x, births ~ Poisson(sum_{y<=x} b(y))."""
    l = h.lx_of(mu)
    pdie = l * (1 - np.exp(-mu))
    lam = np.cumsum(b)
    m1 = (pdie * lam).sum()
    return m1 + (pdie * lam ** 2).sum() - m1 ** 2


MU, BF, D_DAY, T_GEN = life_table()
VK = lifetime_vk(MU, BF)


def n_eq_pred(B):
    return B * T_GEN / (2 * VK)


def arm_tables(arm, s):
    muB, bB = MU.copy(), BF.copy()
    if arm == "V1":
        muB = MU * (1 - s)
    elif arm == "V3":
        bB = BF * (1 + s)
    elif arm != "V0":
        raise ValueError(arm)
    return muB, bB


def s_gen(arm, s):
    muB, bB = arm_tables(arm, s)
    return float(np.log(h.R0_of(muB, bB) / h.R0_of(MU, BF)))


def sweep_batch(R, B, arm, s, start, rng, max_years):
    """R independent replicates to absorption. Returns (fixed bool[R], t_abs int[R] (-1 censored))."""
    muB, bB = arm_tables(arm, s)
    survA, survB = np.exp(-MU[:A_MAX - 1]), np.exp(-muB[:A_MAX - 1])
    bA_, bB_ = BF[:A_MAX], bB[:A_MAX]
    base = np.round(B * h.lx_of(MU)[:A_MAX]).astype(np.int64)
    base[0] = B
    nA = np.tile(base, (R, 1))
    if start == "new":
        nB = np.zeros_like(nA)
        nA[:, 0] -= 1
        nB[:, 0] = 1
    elif start == "half":
        nB = rng.binomial(nA, 0.5)
        nA = nA - nB
    else:
        raise ValueError(start)
    idx = np.arange(R)
    t_abs = np.full(R, -1, dtype=np.int64)
    fixed = np.zeros(R, dtype=bool)
    # a "half" start can be absorbed at t = 0 only if a class split is degenerate everywhere: not possible
    t = 0
    while idx.size and t < max_years:
        t += 1
        WA = nA @ bA_
        WB = nB @ bB_
        W = WA + WB
        pB = np.divide(WB, W, out=np.zeros_like(WB), where=W > 0)
        births_B = rng.binomial(B, pB)
        newA = np.empty_like(nA)
        newB = np.empty_like(nB)
        newA[:, 1:] = rng.binomial(nA[:, :-1], survA)
        newB[:, 1:] = rng.binomial(nB[:, :-1], survB)
        newA[:, 0] = B - births_B
        newB[:, 0] = births_B
        nA, nB = newA, newB
        totA = nA.sum(1)
        totB = nB.sum(1)
        done = (totA == 0) | (totB == 0)
        if done.any():
            j = idx[done]
            t_abs[j] = t
            fixed[j] = totA[done] == 0
            keep = ~done
            idx, nA, nB = idx[keep], nA[keep], nB[keep]
    return fixed, t_abs


# grid: (calibration B, reps), N0 B, selected (B, 2Ns target, fixation target)
CAL = ((20, 2000), (100, 2000), (1000, 400))
N0_B, N0_FIX, N0_CAP = 20, 800, 3_000_000
SEL = ((100, 3, 1500), (100, 30, 1000), (1000, 300, 1000))
SEL_CAP = 2_000_000
# local smoke only: same code path at small B (B -> SMOKE_B[B]) and small targets, so the analysis runs
SMOKE_B = {20: 8, 100: 10, 1000: 20}


def cells(mode="main"):
    """mode: main (registered grid); hostsmoke (registered grid, B and s, tiny targets, capped years);
    smoke (local: small B, tiny targets, uncapped, exercises the analysis)."""
    bmap = (lambda B: SMOKE_B[B]) if mode == "smoke" else (lambda B: B)
    out = []
    for B, reps in CAL:
        out.append(dict(name=f"cal_B{B}", kind="cal", arm="V0", B=bmap(B), Bgrid=B, s=0.0, start="half",
                        reps=reps if mode == "main" else (40 if mode == "smoke" else 4)))
    out.append(dict(name=f"N0_B{N0_B}", kind="new", arm="V0", B=bmap(N0_B), Bgrid=N0_B, s=0.0, start="new",
                    fix_target=N0_FIX if mode == "main" else (20 if mode == "smoke" else 2),
                    cap=N0_CAP if mode == "main" else 200_000))
    for arm in ("V1", "V3"):
        for B, tgt, ft in SEL:
            s = tgt / (2 * n_eq_pred(B))   # always the registered grid s (smoke only shrinks B)
            assert 0 < s < 0.1, s
            out.append(dict(name=f"{arm}_B{B}_2Ns{tgt}", kind="new", arm=arm, B=bmap(B), Bgrid=B, s=float(s),
                            target=tgt, start="new",
                            fix_target=ft if mode == "main" else (20 if mode == "smoke" else 2),
                            cap=SEL_CAP if mode == "main" else 200_000))
    return out


def run_cell(args):
    cell, seed_seq, mode = args
    rng = np.random.default_rng(seed_seq)
    B = cell["B"]
    max_years = int(40 * 4 * n_eq_pred(B) * T_GEN)
    if mode == "hostsmoke":
        max_years = min(max_years, 3000)
    t0 = time.process_time()
    rec = dict(cell)
    if cell["kind"] == "cal":
        fixed, t_abs = sweep_batch(cell["reps"], B, "V0", 0.0, "half", rng, max_years)
        ok = t_abs >= 0
        rec.update(n=int(cell["reps"]), censored=int((~ok).sum()), n_fix=int(fixed.sum()),
                   t_abs_years=t_abs[ok].tolist())
    else:
        batch = 20_000 if B <= 100 else 5_000
        if mode != "main":
            batch = 500
        n = 0
        t_fix = []
        censored = 0
        while len(t_fix) < cell["fix_target"] and n < cell["cap"]:
            fixed, t_abs = sweep_batch(batch, B, cell["arm"], cell["s"], "new", rng, max_years)
            n += batch
            censored += int((t_abs < 0).sum())
            t_fix.extend(t_abs[fixed & (t_abs >= 0)].tolist())
        rec.update(n=n, censored=censored, n_fix=len(t_fix), t_fix_years=t_fix,
                   s_gen=s_gen(cell["arm"], cell["s"]) if cell["arm"] != "V0" else 0.0)
    rec["cpu_s"] = time.process_time() - t0
    try:
        import resource
        rec["maxrss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    except Exception:
        rec["maxrss_mb"] = None
    return rec


def ne_hat(rec):
    t = np.asarray(rec["t_abs_years"], float) / T_GEN
    if t.size < 2:
        return float("nan"), float("nan")
    k = 4 * np.log(2)
    return t.mean() / k, t.std(ddof=1) / np.sqrt(t.size) / k


def t_ref(Ne, s, B):
    return wf.diffusion_cond_fix_time(Ne, s, p=1.0 / (B * T_GEN))


def analyse(recs):
    by = {r["name"]: r for r in recs}
    lines = []
    P = lines.append
    P(f"life table e0={E0}: T={T_GEN:.4f} y, Day d={D_DAY:.4f} (1/d={1/D_DAY:.4f}), Vk={VK:.4f}")
    ne = {}
    eng_ok = True
    for Bg, _ in CAL:
        r = by[f"cal_B{Bg}"]
        B = r["B"]
        m, se = ne_hat(r)
        ne[Bg] = (m, se)
        ratio = m / n_eq_pred(B)
        e1 = 0.85 <= ratio <= 1.15   # label check only, does not gate (docstring)
        P(f"E1 B={B}: Ne_hat={m:.1f} +- {se:.1f} (N_eq_pred {n_eq_pred(B):.1f}; ratio {ratio:.3f}) "
          f"censored={r['censored']} -> {'pass' if e1 else 'FAIL'}")
    r = by[f"N0_B{N0_B}"]
    BT = r["B"] * T_GEN
    pf = r["n_fix"] / r["n"]
    pse = np.sqrt(pf * (1 - pf) / r["n"]) if r["n"] else float("nan")
    z = (pf * BT - 1) / (pse * BT) if pse > 0 else float("nan")
    tg = np.asarray(r["t_fix_years"], float) / T_GEN
    tr = tg.mean() / (4 * ne[N0_B][0]) if tg.size else float("nan")
    e2 = abs(z) <= 3 and 0.90 <= tr <= 1.10
    eng_ok &= bool(e2)
    P(f"E2 N0: P_fix x B T = {pf*BT:.4f} (z={z:+.2f}); t_fix/(4 Ne_hat) = {tr:.4f} "
      f"(n_fix {r['n_fix']}, censored {r['censored']}) -> {'pass' if e2 else 'FAIL'}")
    P("engine bands: " + ("pass" if eng_ok else "FAIL (cell bands provisional, no verdict move)"))
    out = dict(engine_ok=bool(eng_ok), cells={})
    for name, r in by.items():
        if r.get("arm") not in ("V1", "V3"):
            continue
        B, s, sg = r["B"], r["s"], r["s_gen"]
        Ne, Nese = ne[r["Bgrid"]]
        tg = np.asarray(r["t_fix_years"], float) / T_GEN
        if tg.size < 2 or not np.isfinite(Ne):
            P(f"{name}: too few fixations ({tg.size})")
            continue
        tr_nom = t_ref(Ne, s, B)
        rho = tg.mean() / tr_nom
        el = (np.log(t_ref(Ne * 1.01, s, B)) - np.log(t_ref(Ne * 0.99, s, B))) / (np.log(1.01) - np.log(0.99))
        se_rel = np.sqrt((tg.std(ddof=1) / np.sqrt(tg.size) / tg.mean()) ** 2 + (el * Nese / Ne) ** 2)
        tau = max(0.05, 3 * se_rel)
        rD = 1 / D_DAY
        rC = t_ref(Ne, sg, B) / tr_nom
        if abs(rD - rC) < 2 * tau * (rD + rC) / 2:
            band = "ND-consistent" if (abs(rho - rC) <= tau * rC or abs(rho - rD) <= tau * rD) else "ND-neither"
        elif abs(rho - rC) <= tau * rC:
            band = "C"
        elif abs(rho - rD) <= tau * rD:
            band = "D"
        else:
            lo, hi = sorted((rC, rD))
            band = "N-below" if rho < lo else ("N-above" if rho > hi else "N-between")
        out["cells"][name] = dict(rho_obs=rho, se_rel=se_rel, tau=tau, rho_C=rC, rho_D=rD, band=band,
                                  s=s, s_gen=sg, two_Ne_s=2 * Ne * s, n_fix=int(tg.size), n=r["n"],
                                  p_fix=r["n_fix"] / r["n"], censored=r["censored"])
        P(f"{name}: s={s:.5g} s_gen={sg:.5g} 2Ne_hat s={2*Ne*s:.2f} n_fix={tg.size}/{r['n']} cens={r['censored']} "
          f"rho_obs={rho:.4f} (SE_rel {se_rel:.4f}, tau {tau:.3f}) rho_C={rC:.4f} rho_D={rD:.4f} -> {band}")
    # audit predictions A3-A5
    c = out["cells"]
    def has(n):
        return n in c
    a3 = all(has(f"V3_B{B}_2Ns{t}") and c[f"V3_B{B}_2Ns{t}"]["band"] == "C" and 0.95 <= c[f"V3_B{B}_2Ns{t}"]["rho_obs"] <= 1.07
             for B, t in ((100, 3), (100, 30), (1000, 300)))
    a4 = has("V1_B100_2Ns3") and c["V1_B100_2Ns3"]["band"] == "C" and 1.03 <= c["V1_B100_2Ns3"]["rho_obs"] <= 1.17
    a5 = all(has(n) and c[n]["band"] == "ND-consistent" for n in ("V1_B100_2Ns30", "V1_B1000_2Ns300"))
    P(f"A3 (V3 all C, rho in [0.95,1.07]): {'hit' if a3 else 'miss'}")
    P(f"A4 (V1 2Ns3 C, rho in [1.03,1.17]): {'hit' if a4 else 'miss'}")
    P(f"A5 (V1 2Ns30/300 ND-consistent): {'hit' if a5 else 'miss'}")
    day = [c[n]["band"] for n in ("V3_B100_2Ns3", "V3_B100_2Ns30", "V3_B1000_2Ns300", "V1_B100_2Ns3") if n in c]
    P(f"Day-side prediction (D in V3 cells and V1 2Ns3): bands {day}")
    out.update(A3=a3, A4=bool(a4), A5=a5)
    return lines, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--smoke", action="store_true", help="local smoke: small B, exercises the analysis")
    ap.add_argument("--hostsmoke", action="store_true", help="registered grid, tiny targets: cost and launch test")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    mode = "smoke" if a.smoke else ("hostsmoke" if a.hostsmoke else "main")
    cl = cells(mode)
    seeds = np.random.SeedSequence(SEED).spawn(len(cl))
    t0 = time.time()
    print(f"f8c M-105: {len(cl)} cells, workers={a.workers}, mode={mode}", flush=True)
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
            json.dump(dict(meta=dict(seed=SEED, T=T_GEN, d=D_DAY, Vk=VK, mode=mode), cells=recs,
                           analysis=out, lines=lines), f)


if __name__ == "__main__":
    main()
