"""A22 (ST-11): base-rate control for the B3 family reconstruction of 32.3 (D-72 inline run, 2026-12-12).

PRE-REGISTERED: this docstring and code are committed and pushed before the first run. Local, one process,
stdlib only, < 1 s, < 50 MB (ROADMAP A22: "run locally (trivial)").
  research/.venv/bin/python -I research/checks/a22_b3_baserate.py > research/checks/results/raw/a22_b3_baserate.out

TARGET: the B3 / B3d sentence of R4-B3.md P2: "every combination within 2% of 32.3 uses a count of 205e6 or 410e6
(base-pair totals); none uses an SNV or event count" (8 of 480 grid cells), cited as "32.3 reconstructs only from
base-pair totals". ST-11 (severe-testing-2026-10-12.md): "Apply L7's control to the B3 grid: how often does a random
target in the plausible range get a hit within 2% from this grid, and how often only from base-pair counts."
Day's quote (B3-3, blog 2026-10-01 para 7): "comparing Bergeron's (2023) pedigree-measured mammalian mutation rate
against the required substitution rate from Yoo et al. (2025) gives k = 32.3μ, not k = μ."

GRID: identical to b3_family_reconstruction.py P2: k/mu = (count / T) / (mu x L), count {17.5e6, 20e6, 21.05e6
[SNV/event], 205e6, 410e6 [base-pair totals]}, T {252,000, 260,000, 280,000, 325,000}, mu {7.97e-9, 1.1e-8, 1.2e-8,
1.25e-8}, L {3.0, 3.1, 3.2}e9, count halved or not: 480 cells. Tolerance 2% (and 1% as sensitivity).

RANDOM TARGETS (L7 method): 2,000 targets, seed 20261212, log-uniform on three ranges:
  R-bp  [8, 68]     the base-pair-reachable band of this grid (min and max bp cells, rounded outward);
  R-all [1, 100]    any plausible "pedigree vs divergence" ratio;
  R-ev  [1.3, 3.6]  the event-reachable band.

PREDICTIONS (registered)
  P1  Event/SNV cells span about 1.36-3.49; base-pair cells about 7.9-68; no cell lies in (3.6, 7.8).
  P2  The number of grid hits within 2% of 32.3 (8, as R4-B3 reports) lies inside the 5th-95th percentile of hit
      counts for R-bp targets: a numerical match to 32.3 is NOT specific evidence of the route (as L7 found for 410 M).
  P3  Of R-bp targets with at least one hit, 100% are hit only by base-pair cells (true by arithmetic: P1). Of R-all
      targets above 3.56, likewise 100%. So "reconstructs only from base-pair totals" carries no information beyond
      the magnitude: any target above ~3.6 has that property on this grid.
  P4  At least 80% of R-bp targets have >= 1 hit within 2% (the grid is dense in that band).
  P5  The substantive inference survives: the largest event/SNV cell (3.49) is below 32.3 / 1.02 by a factor > 8.

WHAT EACH SIDE PREDICTS
  Day side (ST-11 "Day if hits are common"): the reconstruction is not specific; the audit cannot say from the match
    which inputs Day used, so the attribution "32.3 = base-pair count" is an inference, not a finding.
  Critic side ("the critics if 32.3 stands out"): 32.3 is reachable only from base-pair totals; no event count gets
    near it.
  Reachability (MA-32): Day's band (match not specific) is reached if P2 holds; the critic band (32.3 stands out:
  hit count above the 95th percentile) is reached if P2 fails. Both are possible outcomes before the run.

VERDICT MOVES: none registered. B3 internal stays `pending` (umbrella, D-59); B3d fields unchanged. If P2 and P3 hold,
the recommended rewording (for a later reviewed integration) is from "reconstructs only from base-pair totals" to
"is reachable on the grid only by base-pair totals, as is every value above ~3.6; no SNV or event count comes within
8x". Review pending (D-72): no move in this run.
"""
import itertools
import math
import random

COUNTS = (17.5e6, 20e6, 21.05e6, 205e6, 410e6)
BP = (205e6, 410e6)
TS = (252000, 260000, 280000, 325000)
MUS = (7.97e-9, 1.1e-8, 1.2e-8, 1.25e-8)
LS = (3.0e9, 3.1e9, 3.2e9)
TARGET = 32.3


def grid():
    out = []
    for c, T, mu, L, half in itertools.product(COUNTS, TS, MUS, LS, (False, True)):
        out.append((c in BP, (c / (2 if half else 1) / T) / (mu * L)))
    return out


def hits(cells, t, tol):
    h = [bp for bp, v in cells if abs(v - t) / t <= tol]
    return len(h), sum(h)


def pct(sorted_vals, q):
    return sorted_vals[min(len(sorted_vals) - 1, int(q * len(sorted_vals)))]


def main():
    cells = grid()
    ev = sorted(v for bp, v in cells if not bp)
    bpv = sorted(v for bp, v in cells if bp)
    print(f"cells {len(cells)}; event/SNV span {ev[0]:.3f}-{ev[-1]:.3f}; base-pair span {bpv[0]:.3f}-{bpv[-1]:.3f}")
    gap = [v for _, v in cells if 3.6 < v < 7.8]
    p1 = len(gap) == 0 and ev[-1] < 3.6 and bpv[0] > 7.8
    print(f"P1 cells in (3.6, 7.8): {len(gap)} -> {'hit' if p1 else 'miss'}")
    rng = random.Random(20261212)
    ranges = {"R-bp": (8, 68), "R-all": (1, 100), "R-ev": (1.3, 3.6)}
    res = {}
    for tol in (0.02, 0.01):
        n32, n32bp = hits(cells, TARGET, tol)
        print(f"\n## tolerance {tol:.0%}: 32.3 has {n32} hits ({n32bp} base-pair)")
        for name, (a, b) in ranges.items():
            ts = [math.exp(rng.uniform(math.log(a), math.log(b))) for _ in range(2000)]
            hc = [hits(cells, t, tol) for t in ts]
            counts = sorted(h for h, _ in hc)
            any_hit = sum(1 for h, _ in hc if h > 0) / len(hc)
            hit_ts = [(t, h, nb) for t, (h, nb) in zip(ts, hc) if h > 0]
            bp_only = (sum(1 for t, h, nb in hit_ts if nb == h) / len(hit_ts)) if hit_ts else float("nan")
            above = [(h, nb) for t, h, nb in hit_ts if t > 3.56]
            bp_only_above = (sum(1 for h, nb in above if nb == h) / len(above)) if above else float("nan")
            mean = sum(counts) / len(counts)
            p5, p95 = pct(counts, 0.05), pct(counts, 0.95)
            below = sum(1 for c in counts if c < n32) / len(counts)
            print(f"{name} [{a}, {b}]: mean hits {mean:.2f}, 5-95% {p5}-{p95}, max {counts[-1]}; >=1 hit {any_hit:.3f}; "
                  f"bp-only among hit {bp_only:.3f}; bp-only among hit targets > 3.56 {bp_only_above:.3f}; "
                  f"32.3 percentile {below:.3f}")
            res[(tol, name)] = dict(p5=p5, p95=p95, any_hit=any_hit, bp_only=bp_only, bp_only_above=bp_only_above,
                                    n32=n32)
    r = res[(0.02, "R-bp")]
    p2 = r["p5"] <= r["n32"] <= r["p95"]
    p3 = r["bp_only"] == 1.0 and res[(0.02, "R-all")]["bp_only_above"] == 1.0
    p4 = r["any_hit"] >= 0.80
    p5 = (TARGET / 1.02) / ev[-1] > 8
    print(f"\nP5 factor (32.3/1.02)/max event cell = {(TARGET / 1.02) / ev[-1]:.2f}")
    print(f"PREDICTIONS: P1={'hit' if p1 else 'miss'} P2={'hit' if p2 else 'miss'} P3={'hit' if p3 else 'miss'} "
          f"P4={'hit' if p4 else 'miss'} P5={'hit' if p5 else 'miss'}")
    print("BAND:", "DAY (match not specific)" if p2 else ("CRITIC (32.3 stands out)" if r["n32"] > r["p95"] else
                                                         "OTHER (32.3 below the 5th percentile)"))


if __name__ == "__main__":
    main()
