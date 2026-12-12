"""A19 (ST-06): XT discordance, a U-scaling rerun in fwdpy11 (D-72 inline run, 2026-12-12).

PRE-REGISTERED: committed and pushed before any run (dcbad38). POST HOC (pre-run, no task result seen): numpy bools
cast to bool for json; the failed smoke printed only its traceback. Host: na-workhorse (fwdpy11 0.24.7 is not on builder),
at most 6 workers, under 2 GB.
  research/.venv/bin/python -I research/checks/a19_xt_u_scaling.py [smoke] > research/checks/results/raw/a19_xt_u_scaling.out
Output: research/checks/results/raw/a19_xt_u_scaling.json. Reuses xt_cross_tool.py's engine (run_const, S_NEUTRAL;
unchanged, registered at da1c178).

BACKGROUND. R4-XT found every fwdpy11 k/U-type count low, by a deficit that tracks the per-gamete mutation rate U:
0.7% (U 0.0125), 1.7% (0.025), 2.9% (0.05), 21% (0.5, B1 equilibrium), 36% (1.0, cohort). It was not localised.
ROADMAP A19: "Rerun the B1 equilibrium and cohort rows at four values of U with the same seeds; both outcomes
named in advance (deficit vanishes as U falls: harness; persists: something else)".

LEAD'S OBSERVATION BEFORE REGISTRATION (from R4-XT's published numbers only; no new run seen): the deficits match
(1 - e^-U)/U, the expected number of gametes carrying at least one new mutation per U: 0.9938 (0.0125), 0.9877
(0.025), 0.9754 (0.05), 0.787 (0.5), 0.632 (1.0), against observed 0.993, 0.983, 0.971, 0.790, ~0.64. Hypothesis
H-SAT: fwdpy11 (as called here) places at most one new mutation per gamete per generation, with
P(>= 1) = 1 - e^-U.

DESIGN. Neutral (S = 1e-10), constant N = 100, R = 1.0 (as XT B1). U in {0.0125, 0.05, 0.2, 0.5, 1.0}.
 Arm M (mechanism, direct): one generation forward from an empty population; count the new mutations present
   (len of pop.mutations with mcounts > 0, plus any already lost cannot be seen, so we use generation-1 offspring
   counts: every new mutation is carried by exactly one gamete in the offspring generation, so the count is the
   arrival count). 400 seeds per U. Statistic A = mean arrivals / (2 N U).
 Arm E (equilibrium k/U, the B1 equilibrium row): burn 20 N = 2,000; arrival window G = round(1,500 / U)
   generations, tail 15 N; 12 chunks; statistic k/U = fixations in window / (U x window length), ratio of sums,
   between-chunk SE.
 Seeds: seed_of("A19", arm, U, i).

PREDICTIONS
 P1 (H-SAT, Arm M): A = (1 - e^-U)/U within 3 SE at every U (0.9938, 0.9754, 0.9063, 0.7869, 0.6321).
 P2 (H-SAT, Arm E): k/U = (1 - e^-U)/U within 3 SE at every U.
 P3: Arm E agrees with Arm M within 3 combined SE at every U (the deficit is all at arrival, none downstream).
 Named alternatives and what they would show:
  H-NULL (engine arrivals correct; deficit downstream, e.g. in fixation tracking): Arm M A = 1 within 3 SE at
    every U, while Arm E is low.
  H-OTHER: A != 1 and A != (1 - e^-U)/U (some other arrival law), or Arm E departs from Arm M.
 Outcome as ROADMAP A19 named it: deficit vanishes as U -> 0 (all three hypotheses predict this at U 0.0125 to
 within about 0.6%), so the decisive contrast is the shape at U 0.2-1.0.

WHAT IT MOVES. No verdict field (low-stakes tool validation; review pending, D-72). If P1-P3 hold, R4-XT's "not
localised" becomes "localised: at most one new mutation per gamete per generation in fwdpy11 as called"; the B1,
B3b and cohort misses are then an artefact of the call, not evidence against the numpy WF results (critics'
numbers) or for Day's forms (which the misses never took: flat in Ne/N, constant in cohort size). If H-NULL holds,
the deficit is downstream and remains unlocalised, and the numpy cross-replication of k/U rows stays unclaimed.
"""
import json
import math
import os
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

import xt_cross_tool as XT

N = 100
R = 1.0
US = (0.0125, 0.05, 0.2, 0.5, 1.0)
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "raw")


def task(a):
    fwdpy11, _ = XT._fp()
    if a["arm"] == "M":
        pop = fwdpy11.DiploidPopulation(N, 1.0)
        rng = fwdpy11.GSLrng(a["seed"])
        gr = XT.make_graph([N, N])
        XT.evolve(pop, rng, gr, 1, a["U"], XT.S_NEUTRAL, R)
        n = int(sum(1 for c in pop.mcounts if c > 0))
        return dict(a, n=n)
    B = 20 * N
    G = a["G"]
    tail = 15 * N
    g0, ft, unres = XT.run_const(N, a["U"], B + G, tail, R, XT.S_NEUTRAL, 0.0, a["seed"])
    inwin = (g0 > B) & (g0 <= B + G)
    return dict(a, nfix=int(inwin.sum()), unres=int(unres))


def main():
    smoke = len(sys.argv) > 1 and sys.argv[1] == "smoke"
    nm = 20 if smoke else 400
    nch = 2 if smoke else 12
    gscale = 0.05 if smoke else 1.0
    tasks = []
    for U in US:
        for i in range(nm):
            tasks.append(dict(arm="M", U=U, i=i, seed=XT.seed_of("A19", "M", U, i)))
        for i in range(nch):
            tasks.append(dict(arm="E", U=U, i=i, G=max(200, int(round(1500 / U * gscale))),
                              seed=XT.seed_of("A19", "E", U, i)))
    with Pool(6) as p:
        res = p.map(task, tasks, chunksize=1)
    out, verdict = [], {"P1": True, "P2": True, "P3": True}
    print(f"A19 {'SMOKE ' if smoke else ''}N={N} R={R}")
    for U in US:
        sat = (1 - math.exp(-U)) / U
        m = np.array([r["n"] for r in res if r["arm"] == "M" and r["U"] == U], float) / (2 * N * U)
        A, Ase = m.mean(), m.std(ddof=1) / math.sqrt(len(m))
        e = [r for r in res if r["arm"] == "E" and r["U"] == U]
        per = np.array([r["nfix"] / (U * r["G"]) for r in e])
        K = sum(r["nfix"] for r in e) / sum(U * r["G"] for r in e)
        Kse = per.std(ddof=1) / math.sqrt(len(per))
        z1 = (A - sat) / Ase if Ase > 0 else float("inf")
        z2 = (K - sat) / Kse if Kse > 0 else float("inf")
        z3 = (K - A) / math.hypot(Kse, Ase)
        zn = (A - 1) / Ase if Ase > 0 else float("inf")
        verdict["P1"] = bool(verdict["P1"] and abs(z1) < 3)
        verdict["P2"] = bool(verdict["P2"] and abs(z2) < 3)
        verdict["P3"] = bool(verdict["P3"] and abs(z3) < 3)
        print(f"U={U:<7g} sat={sat:.4f} | M: A={A:.4f}+-{Ase:.4f} z_sat={z1:+.2f} z_null={zn:+.2f} (n={len(m)}) | "
              f"E: k/U={K:.4f}+-{Kse:.4f} z_sat={z2:+.2f} (fix={sum(r['nfix'] for r in e)}) | z_E-M={z3:+.2f}")
        out.append(dict(U=U, sat=sat, A=A, Ase=Ase, K=K, Kse=Kse, z_sat_M=z1, z_null_M=zn, z_sat_E=z2, z_EM=z3,
                        nfix=sum(r["nfix"] for r in e)))
    print("PREDICTIONS: " + " ".join(f"{k}={'hit' if v else 'miss'}" for k, v in verdict.items()))
    fn = os.path.join(RAW, "a19_xt_u_scaling_smoke.json" if smoke else "a19_xt_u_scaling.json")
    json.dump(dict(rows=out, verdict=verdict), open(fn, "w"), indent=1)


if __name__ == "__main__":
    main()
