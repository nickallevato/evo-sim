"""A19b: low-U fwdpy11 rerun of the XT equilibrium k/U row, the cross-tool claim (D-72 inline run, 2026-12-12).

PRE-REGISTERED: committed and pushed before any run. It follows R4-A19 (e8b4f62), which found the fwdpy11 equilibrium
k/U = (1 - e^-U)/U (the deficit is downstream of arrival). Host: na-workhorse (fwdpy11), 6 workers.
  research/.venv/bin/python -I research/checks/a19b_xt_low_u.py > research/checks/results/raw/a19b_xt_low_u.out
Engine and arm E are as in a19_xt_u_scaling.task (N 100, R 1, neutral S 1e-10, burn 20 N, tail 15 N). Window
G = round(4000 / U) (about 4,000 expected fixations per chunk), 12 chunks per U, U in {0.01, 0.005}.
Seeds: seed_of("A19b", "E", U, i).

PREDICTIONS
  Q1: k/U is within 3 SE of the law (1 - e^-U)/U (0.99502, 0.99750) at both U.
  Q2 (the cross-tool claim, R4-XT's agreement criterion): k/U is within 3 SE of 1 (numpy / theory) AND within 1%
      of 1, at both U. If Q2 holds, fwdpy11 reproduces the numpy equilibrium k = U once U is small enough that the
      law's deficit (< 0.5%) is below the Monte Carlo resolution. The B1 equilibrium row then counts as replicated
      at low U, with the U-dependence explained by A19.
  Expected SE about 1 / sqrt(48,000) = 0.0046, so Q1 and Q2 cannot both be rejected by the law's 0.25-0.5% offset:
  this run tests agreement with 1 at low U, not the law (already tested in A19).
No verdict field moves (review pending, D-72).
"""
import json
import math
import os
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

import a19_xt_u_scaling as A
import xt_cross_tool as XT

US = (0.01, 0.005)


def main():
    tasks = [dict(arm="E", U=U, i=i, G=int(round(4000 / U)), seed=XT.seed_of("A19b", "E", U, i))
             for U in US for i in range(12)]
    with Pool(6) as p:
        res = p.map(A.task, tasks, chunksize=1)
    ok1 = ok2 = True
    rows = []
    for U in US:
        e = [r for r in res if r["U"] == U]
        per = np.array([r["nfix"] / (U * r["G"]) for r in e])
        K = sum(r["nfix"] for r in e) / sum(U * r["G"] for r in e)
        se = per.std(ddof=1) / math.sqrt(len(per))
        law = (1 - math.exp(-U)) / U
        z1, z2 = (K - law) / se, (K - 1) / se
        ok1 = bool(ok1 and abs(z1) < 3)
        ok2 = bool(ok2 and abs(z2) < 3 and abs(K - 1) <= 0.01)
        print(f"U={U:g}: k/U={K:.4f}+-{se:.4f} (fix={sum(r['nfix'] for r in e)}) law={law:.5f} z_law={z1:+.2f} z_1={z2:+.2f}")
        rows.append(dict(U=U, K=K, se=se, law=law, z_law=z1, z_one=z2))
    print(f"PREDICTIONS: Q1={'hit' if ok1 else 'miss'} Q2={'hit' if ok2 else 'miss'}")
    json.dump(dict(rows=rows, Q1=ok1, Q2=ok2), open(os.path.join(A.RAW, "a19b_xt_low_u.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
