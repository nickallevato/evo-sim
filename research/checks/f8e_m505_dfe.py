r"""F8e: DFE-mean sensitivity of F8a's M-505 arm (mutator exponent a on the human map).  THROWAWAY research code.
POST HOC relative to F8a: F8a's registration (2e902fa, research/checks/f8a_m505_m604.py) fixes the beneficial DFE
mean at DFE_MEAN = 0.01 as an unsourced audit assumption ("an audit assumption: no sourced beneficial DFE,
variables_missing in objects.yaml", F8a docstring s2, arm D); F8a's agent suggested 0.003.  This file is the
separate, pre-registered sensitivity arm (lead, D-50 plan, research/checks/briefs/owner-D50-15h-plan.md l.15;
owner D-45/D-49 "look for spare CPU and run some math").  M-505 cells only; no M-604 cell.

BLINDNESS.  Designed and committed while F8a's main run was still running on na-workhorse.  The author did not ssh to
na-workhorse and read no f8a_main* output.  The author DID read F8a's committed host-smoke outputs
(research/checks/results/raw/f8a_hostsmoke.jsonl, .out, .host, _project.txt): per-cell CPU-s per generation and peak
RSS (used for the cost estimate in s6), and the smoke's exponent at mean 0.01, line36.8 3.2 -> 320:
a = 0.866 (1 replicate, burn 2000 + T 500; not a scored result).  That number informed PE1 and PE3 below.

Engine: imports f8a_m505_m604 (and through it wf_f2, wf, h2_hard_selection_multilocus) UNCHANGED and calls
wf_f2.sim exactly as F8a's job() does for arm D, with dfe_mean passed explicitly.  Nothing in F8a is monkeypatched
(F8a's mean_u_dfe binds mean=DFE_MEAN as a default at definition time, so k0 here is computed by passing mean=...).

Run (python -I, one BLAS thread per process):
  research/.venv/bin/python -I research/checks/f8e_m505_dfe.py localsmoke         # workstation: 1 process, every
                                                     # cell, burn 15 + T 15: 11 s wall, 246 MB peak (code paths only)
  research/.venv/bin/python -I research/checks/f8e_m505_dfe.py hostsmoke 6        # builder, real pool, every cell
  research/.venv/bin/python -I research/checks/f8e_m505_dfe.py gate               # sizes main from hostsmoke
  research/.venv/bin/python -I research/checks/f8e_m505_dfe.py main auto          # builder; worker count from gate
  research/.venv/bin/python -I research/checks/f8e_m505_dfe.py analyse            # reads f8e_main.jsonl
  research/.venv/bin/python -I research/checks/f8e_m505_dfe.py compare            # local, after F8a main AND F8e
                                                                                  #   main are collected
Outputs (research/checks/results/raw/): f8e_<stage>.jsonl (one line per finished task, appended; a relaunch skips
(label, rep) pairs already in the file), f8e_gate.json, f8e_analysis[_hostsmoke].json, f8e_compare.json.
Seeds: SeedSequence([20261212, crc32(label), rep, stage]); labels carry the mean, so no seed is shared with F8a.

=====================================================================================================================
1. TARGET CLAIMS AND QUOTES (verbatim; ids as in sources/quotes-*.md and objects.yaml `sources`)
  E7#q1 (Z23020792, 2026-09-28, s2.1): "a 100-fold increase in mutation rate produces only an average 12.75-fold
        increase in fixation rate (in the range 8-17x, depending on the exact measurement window and counting
        methodology)"
  E7#q3 (Z23020792, s2.1): "Fixation is bottlenecked not by mutation supply but by sweep dynamics: beneficial
        mutations compete with each other for fixation (clonal interference), and elevated mutation rates exacerbate
        this interference rather than overcoming it."
  Q134  (Z23003785, MITTENS 3.0, 2026-09-28, s4.2, PDF p.7; Day): "As those are exhausted, the remaining beneficial
        mutations have smaller effects, take longer to sweep, and are more easily displaced by competing variants."
  Q44   (B2026-01-19-probability-zero-qa, para 5; Day): "N_e = 10,000 (standard effective population constant) T = 22
        years (generation, Gurven & Kaplan 2007) L = 51 years (lifespan based on Coale-Demeny-West life tables)
        s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per fixation"
  GGR-37 (critics' panel video, t=00:50:45; critic side): "every single mutation in that distribution of fitness
        effects has a unique probability of fixation based on where it falls in that distribution of fitness
        effects"
  M-505 critic position (objects.yaml, audit summary of RE-07, GA-01, MC-07, not a quote): sublinearity is a
        property of the non-recombining LTEE and "does not transfer to sexual vertebrates".
  Exponents implied by E7: 8.5x -> a = 0.465, 16.9x -> 0.614, strict 19.7x -> 0.647 (a = ln ratio / ln 100).
  Asymmetry recorded: Day states a direction for smaller effects (Q134); no critic quote states how the exponent
  should move with the DFE mean.  The critic-side direction below is the audit's steelman of the critic position
  (linkage, not mutation supply, drives sublinearity), labelled as such.

2. DESIGN (only the DFE mean changes; everything else is F8a's arm D)
  Model: wf_f2.sim, soft selection, M = 2000 gene copies (N = 1000 diploids), exponential beneficial DFE truncated at
  s_max = 0.1 (F8a S_MAX, unchanged), modes {line36.8 (one 36.8 M line), line1.5, clonal}, 2N*U_b in
  {0.32, 3.2, 32, 320}; T = clip(400 / k0, 2000, 60000) with k0 = 2N*U_b * E[u] (F8a's rule), 4 replicates.
  Means: 0.003 (the brief's value) and 0.03 (bracket on the other side).  Why 0.03: a one-sided move cannot tell
  "a depends monotonically on the mean" from replicate noise or from a non-monotone response; a 3x step each way
  around F8a's 0.01 is the audit's standing 3x band, fixed in advance.  0.03 cells are cheap (fast sweeps).
  Anchor: mean 0.01, line36.8, 2N*U_b {3.2, 320} only: an in-run replicate of F8a's decisive pair (new seeds), so the
  ordering a(0.003) vs a(0.01) vs a(0.03) is measured inside one run.  It is the first thing the gate drops (s6).
  Burn: 8000 at mean 0.003 (F8a's 4000 is ~6.7 sweep times 2 ln(M s)/s at s = 0.01 (600 gens); the same multiple at
  s = 0.003 (1190 gens) is 8000); 4000 at 0.01 and 0.03 (F8a's value).
  k0 per cell (E[u] from f8a.mean_u_dfe(2000, mean=m)): E[u] = 0.006025 (0.003), 0.019627 (0.01), 0.054957 (0.03).
  T: mean 0.003 -> 60000, 20746, 2074, 2000 for 2N*U_b 0.32, 3.2, 32, 320; mean 0.03 -> 22744, 2274, 2000, 2000;
  anchor 0.01 -> 6368 (3.2), 2000 (320).
  Scaling note (what the two means do and do not match).  At fixed N, map and U, lowering s raises r/s (closer to a
  human genome at s = 0.001) but lowers M*s (6 at 0.003, 20 at 0.01, 60 at 0.03; Day's Q44 has N_e*s = 10, i.e. the
  0.01 arm already matches Day's scaled selection at N = 1000 and the 0.003 arm has more drift than Day's human case).
  Neither mean reproduces the human (N s, N r, N U) triple; the arm tests the direction of the effect, not a human
  value of a.
  Metric: a = ln(rate(100x) / rate(1x)) / ln 100 with delta-method SE (f8a.exponent's formula); decisive pair per
  mean: line36.8, 2N*U_b 3.2 -> 320 (as F8a).  Secondary pairs: every mode x {0.32 -> 32, 3.2 -> 320}.

3. PREDICTIONS (each can fail; scored by score() below)
  Day side (E7#q1-q3, Q134: smaller effects "are more easily displaced by competing variants"):
    DAY-E1  a(0.003, decisive) <= 0.65 (Day's band, A-D): sublinearity holds at the smaller, more human-like mean.
    DAY-E2  direction band E-D: a(0.003) < a(0.03) beyond 2 SE (interference is stronger for smaller effects).
  Critic side (M-505 critic position; GGR-37; audit steelman for the direction, see s1):
    CRIT-E1 a(0.003, decisive) >= 0.90 (critic band, A-C).
    CRIT-E2 direction band E-C: a(0.003) > a(0.03) beyond 2 SE (with more recombination per unit of selection,
            fewer pairs interfere: the expected number of interfering established sweeps scales about as
            2N*U_b x ln(M s) x s / L, so it falls with s at fixed supply and map).
  Audit's own (numeric):
    PE1 a(0.003, line36.8, 3.2 -> 320) in [0.90, 1.02].
    PE2 d = a(0.003) - a(0.03) on the decisive pair >= 0.10.
    PE3 a(0.03, line36.8, 3.2 -> 320) in [0.55, 0.88].
    PE4 clonal: |a(0.003, 0.32 -> 32) - a(0.03, 0.32 -> 32)| <= 0.20 (without recombination the s-dependence of
        interference is only through ln(M s), so the mean matters little).
    PE5 ordering of point estimates on the decisive pair: a(0.003) > a(0.01) > a(0.03), with a(0.01) = the in-run
        anchor (or, if the gate dropped the anchor, F8a main's a; that fallback is fixed here).
    PE6 R_int(line36.8, 2N*U_b 3.2) >= 0.85 at both means (the low-supply end is near independent sites).
    PE7 a(line1.5, 3.2 -> 320) < a(line36.8, 3.2 -> 320) at both means (map length still matters at each mean).

4. BANDS (exhaustive; "2 SE" = 2 x delta-method SE)
  A. Exponent band per mean, decisive pair (f8a.band_505, unchanged): A-D a <= 0.65; A-M 0.65 < a < 0.90;
     A-C a >= 0.90; suffix "resolved" if a +- 2 SE lies inside the band, else "unresolved"; "A-? (missing)" if a
     rate is 0 or a cell is absent.  The scored arm is mean 0.003; 0.03 and the anchor are reported with it.
  E. Direction band, d = a(0.003) - a(0.03), se_d = sqrt(se1^2 + se2^2), decisive pair:
     E-D d + 2 se_d < 0 (Day direction);  E-C d - 2 se_d > 0 (critic direction);  E-0 otherwise (no direction
     resolved);  E-? if either a is missing.
  R. Robustness of F8a's M-505 band (stage `compare`, after F8a main is collected; reads f8a_analysis.json and
     asserts its keys "band_505" and exponents["line36.8 3.2->320"]): band letter (A-D/A-M/A-C, suffix ignored) at
     mean 0.003 and at 0.03 compared with F8a main's letter at 0.01.
     R-ROBUST both equal;  R-SENS-003 only 0.003 differs;  R-SENS-03 only 0.03 differs;  R-SENS-BOTH both differ;
     R-? any letter missing.  Also reported: anchor vs F8a main, z = (a_anchor - a_F8a) / sqrt(se^2 + se^2)
     (|z| < 2.5 = replicate agrees; a disagreement is reported and the anchor is not used for PE5).
  Day-band reachability, reported per mean (no band of its own): "shown" if any clonal or line1.5 pair at that mean
  has a <= 0.65, else "not shown at this mean".
  Reachability (ST-05), one line per side:
    Day: DAY-E1 is produced if R_int(320) / R_int(3.2) <= 0.2 on line36.8 at mean 0.003; the same engine gives
      a ~ 0.45 for clonal 0.32 -> 32 at 0.01 (F8a smoke), and the 0.003 grid has its own clonal/line1.5 controls.
      DAY-E2 is produced if a(0.003) < a(0.03) - 2 se_d, the mechanism Q134 names (draft on weak mutations from the
      DFE's strong tail); nothing in the engine prevents it.
    Critic: CRIT-E1 is produced if R_int(320) / R_int(3.2) >= 0.63 at 0.003, as free recombination gave (a = 1.00,
      R4-F2-A); CRIT-E2 if a(0.003) > a(0.03) + 2 se_d.

5. VERDICT MOVES: none.  F8e is a sensitivity of an audit assumption (the DFE mean), not a test of a quoted number.
  What each outcome licenses (reported to the lead; applied by nobody here):
    R-ROBUST: F8a's M-505 band may be reported for exponential beneficial DFE means 0.003-0.03 (s_max 0.1, N = 1000,
      36.8 M line), dropping the "depends on the unsourced mean 0.01" caveat within that bracket.
    R-SENS-*: F8a's M-505 band is reported as conditional on the DFE mean, with the bracket's letters beside it;
      any transfer-leg comment F8a licenses for E7/A5b/A5d carries that qualifier.
    E-D credits Day's Q134 mechanism inside the model ("Who this helps", Day); E-C credits the critics' linkage
      reading ("Who this helps", critics); E-0 credits neither.
    The bracket enters the R5 sensitivity table (X-VARLIST) as the row "beneficial DFE mean".  M-505 stays
    `blocked` (its blocker is data, compute-manifest s1); E6's open field does not move; no claim-file field moves.

6. COST AND LAUNCH (target host: builder, 8 vCPU, ~6 GB free; brief: <= 6 workers, <= 5 GB total RSS, ~8 h wall)
  Estimate from F8a's hostsmoke on na-workhorse (mean 0.01, per generation, averaged over burn 2000 + T 500):
  line36.8 0.015 / 0.023 / 0.075 / 0.45 CPU-s for 2N*U_b 0.32 / 3.2 / 32 / 320 (peak RSS 29 / 38 / 101 / 397 MB);
  line1.5 0.002 / 0.006 / 0.040 / 0.25; clonal <= 0.016.  Guess: x1.5 at mean 0.003 (segregating loci ~1.5x: longer
  sojourns), x0.8 at 0.03.  Main: ~17 CPU-h (0.003) + ~5 (0.03) + ~3.3 (anchor) = ~25 CPU-h, x1.3 = ~33 CPU-h,
  ~5.5 h wall on 6 workers; longest task 0.003 line36.8 320 (10000 gens) ~2.5 h; peak RSS guess ~600 MB/worker.
  These are guesses (past estimates were wrong by 15-600x); the hostsmoke measures them and the gate decides.
  hostsmoke: every cell, 1 replicate (2 for the two 0.003 2N*U_b = 320 cells on line36.8 and line1.5), burn 2000 +
  T 500, except mean 0.003 cells with 2N*U_b >= 32: burn 4000 + T 500 (nearer the equilibrium load, so the measured
  per-generation cost is not too low).  Expected ~1 h wall on 6 workers.
  gate (pre-registered sizing rule, no judgment): asserts every grid label is in the hostsmoke output; per label the
  max CPU-s/gen; rss = max peak RSS over all smoke tasks.  nproc = min(6, floor(5000 / (1.25 x rss))).  Projected
  task cost = 1.3 x CPU-s/gen x (burn + T), packed longest-first on nproc lanes.  Fits if nproc >= 2 and projected
  wall <= 7.0 h (leaving ~1 h of the 8 h for the smoke).  If it does not fit, drop the anchor cells (PE5 then uses
  F8a main's a(0.01)) and re-project; if it still does not fit, write fits=false and exit 3: the chain stops and the
  lead shrinks the grid in a separate post hoc commit before any main task runs.
  Files to copy: this file, f8a_m505_m604.py, wf_f2.py, wf.py, h2_hard_selection_multilocus.py (no scipy needed).
  Launch (the lead; after this commit is pushed):
    rsync -a -e 'ssh -o BatchMode=yes' research/checks/f8e_m505_dfe.py research/checks/f8a_m505_m604.py \
      research/checks/wf_f2.py research/checks/wf.py research/checks/h2_hard_selection_multilocus.py \
      builder:projects/evo-sim/research/checks/
    ssh -o BatchMode=yes builder 'cd ~/projects/evo-sim && mkdir -p research/checks/results/raw && \
      (hostname; date -u; uptime; free -m | sed -n 2p; echo "commit <sha> (F8e registration); chain hostsmoke 6 -> \
      gate -> main auto -> analyse"; md5sum research/checks/f8e_m505_dfe.py research/checks/f8a_m505_m604.py \
      research/checks/wf_f2.py research/checks/wf.py research/checks/h2_hard_selection_multilocus.py) \
      > research/checks/results/raw/f8e_chain.host && \
      setsid -f nohup sh -c "P=research/.venv/bin/python; S=research/checks/f8e_m505_dfe.py; \
      \$P -I \$S hostsmoke 6 && \$P -I \$S gate && \$P -I \$S main auto && \$P -I \$S analyse" \
      > research/checks/results/raw/f8e_chain.out 2>&1 < /dev/null'
  Check once after ~2 min (ssh -o BatchMode=yes builder 'pgrep -fc "[f]8e_m505_dfe"; free -m | sed -n 2p'), then
  once when done (~7 h): log ends with "analyse finished".
  Collect: rsync -a -e 'ssh -o BatchMode=yes' 'builder:projects/evo-sim/research/checks/results/raw/f8e_*' \
             research/checks/results/raw/
  then, once F8a main is collected too: research/.venv/bin/python -I research/checks/f8e_m505_dfe.py compare
"""
import os
import sys

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
import math
import resource
import time
import zlib
from multiprocessing import Pool

import numpy as np
import f8a_m505_m604 as f8a          # unchanged; its DFE_MEAN = 0.01 is not used for the F8e cells
import wf_f2 as w

SEED = 20261212
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "raw")
MEANS = (0.003, 0.03)
ANCHOR = 0.01
S_MAX = f8a.S_MAX
BURN = {0.003: 8000, 0.01: 4000, 0.03: 4000}
MUS = (0.32, 3.2, 32, 320)
MODES = ("line36.8", "line1.5", "clonal")
NPROC_MAX, RSS_BUDGET_MB, RSS_MARGIN, COST_MARGIN, WALL_MAX_H = 6, 5000, 1.25, 1.3, 7.0
SMOKE_2REP = {"E|line36.8|M2000|MU320|m0.003", "E|line1.5|M2000|MU320|m0.003"}
LOCAL = {"E|clonal|M2000|MU3.2|m0.003", "E|line36.8|M2000|MU0.32|m0.03", "E|line1.5|M2000|MU3.2|m0.003",
         "E|line36.8|M2000|MU3.2|m0.01"}

# F8a's arm D settings this file relies on are asserted, not assumed
assert f8a.S_MAX == 0.1 and f8a.DFE_MEAN == 0.01, (f8a.S_MAX, f8a.DFE_MEAN)
assert f8a.WF_MODE == {"line36.8": 36.8, "line1.5": 1.5, "clonal": "clonal"}, f8a.WF_MODE
assert f8a.band_505(0.5, 0.01) == "A-D resolved" and f8a.band_505(0.95, 0.01) == "A-C resolved"

_EU = {}


def eu(mean, M=2000):
    if (mean, M) not in _EU:
        _EU[(mean, M)] = f8a.mean_u_dfe(M, mean=mean, s_max=S_MAX)
    return _EU[(mean, M)]


def k0_of(c):
    return c["MU"] * eu(c["mean"], c["M"])


def label(c):
    return "E|%s|M%d|MU%g|m%g" % (c["map"], c["M"], c["MU"], c["mean"])


def cells(anchor=True):
    out = []
    for m in MEANS:
        for mp in MODES:
            for MU in MUS:
                out.append(dict(arm="E", map=mp, M=2000, MU=MU, mean=m))
    if anchor:
        for MU in (3.2, 320):
            out.append(dict(arm="E", map="line36.8", M=2000, MU=MU, mean=ANCHOR))
    for c in out:
        c["label"] = label(c)
    return out


def tasks_for(stage, anchor=True):
    tasks = []
    for c in cells(anchor):
        m = c["mean"]
        if stage == "main":
            reps, burn, T = 4, BURN[m], int(np.clip(400 / k0_of(c), 2000, 60000))
        elif stage == "hostsmoke":
            reps = 2 if c["label"] in SMOKE_2REP else 1
            burn, T = (4000, 500) if (m == 0.003 and c["MU"] >= 32) else (2000, 500)
        else:   # localsmoke: real entry point, every cell (2 reps for LOCAL), 1 process, < 1 min
            reps, burn, T = (2 if c["label"] in LOCAL else 1), 15, 15
        for rep in range(reps):
            tasks.append((c, rep, burn, T, stage))
    return tasks


def job(args):
    c, rep, burn, T, stage = args
    st = {"localsmoke": 0, "hostsmoke": 1, "main": 2}[stage]
    rng = np.random.default_rng(np.random.SeedSequence([SEED, zlib.crc32(c["label"].encode()), rep, st]))
    t0, w0 = time.process_time(), time.time()
    r = w.sim(c["M"], c["MU"] / c["M"], None, f8a.WF_MODE[c["map"]], T, burn, rng, dfe_mean=c["mean"], s_max=S_MAX)
    cpu = time.process_time() - t0
    return dict(label=c["label"], cell=c, rep=rep, burn=burn, T=T, stage=stage, res=r, cpu_s=cpu,
                wall_s=time.time() - w0, cpu_per_gen=cpu / (burn + T),
                peak_rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, host=os.uname().nodename)


def est_cost(t):
    c, rep, burn, T, stage = t
    f = (0.03 + 1e-5 * c["MU"] * c["M"] / 2000) * (0.3 if c["map"] == "clonal" else 1)
    return (burn + T) * f * (1.5 if c["mean"] == 0.003 else 1.0)


def load(stage):
    rows = []
    p = os.path.join(RAW, "f8e_%s.jsonl" % stage)
    if not os.path.exists(p):
        return rows
    with open(p) as fh:
        for line in fh:
            d = json.loads(line)
            if "label" in d:
                rows.append(d)
    return rows


def run_stage(stage, nproc):
    os.makedirs(RAW, exist_ok=True)
    anchor = True
    if stage == "main" and nproc == "auto":
        g = json.load(open(os.path.join(RAW, "f8e_gate.json")))
        assert g["fits"] is True, g
        nproc, anchor = int(g["nproc"]), bool(g["anchor"])
    nproc = int(nproc)
    tasks = tasks_for(stage, anchor)
    done = {(r["label"], r["rep"]) for r in load(stage)}        # relaunch skips finished tasks
    tasks = [t for t in tasks if (t[0]["label"], t[1]) not in done]
    tasks.sort(key=lambda t: -est_cost(t))
    print("%s: %d tasks to run (%d already done), nproc %d, anchor %s, start %s" % (
        stage, len(tasks), len(done), nproc, anchor, time.strftime("%Y-%m-%dT%H:%M:%S%z")), flush=True)
    t0 = time.time()
    with open(os.path.join(RAW, "f8e_%s.jsonl" % stage), "a") as fh:
        fh.write(json.dumps(dict(stage=stage, start=time.time(), ntasks=len(tasks), nproc=nproc, anchor=anchor)) + "\n")
        it = map(job, tasks) if nproc <= 1 else None
        pool = None
        if it is None:
            pool = Pool(nproc, maxtasksperchild=1)
            it = pool.imap_unordered(job, tasks, chunksize=1)
        for r in it:
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            print("done %s rep %d cpu %.1f s rss %.0f MB" % (r["label"], r["rep"], r["cpu_s"], r["peak_rss_mb"]),
                  flush=True)
        if pool is not None:
            pool.close()
            pool.join()
    print("%s finished in %.0f s" % (stage, time.time() - t0), flush=True)


# ------------------------------------------------------------------------------------------------------------ gate
def _project(per, nproc, anchor):
    jobs = []
    for c, rep, burn, T, _ in tasks_for("main", anchor):
        jobs.append(COST_MARGIN * per[c["label"]] * (burn + T))
    jobs.sort(reverse=True)
    lanes = [0.0] * nproc
    for j in jobs:
        lanes[lanes.index(min(lanes))] += j
    return max(lanes) / 3600, sum(jobs) / 3600, len(jobs)


def gate():
    rows = load("hostsmoke")
    labs = {r["label"] for r in rows}
    missing = sorted({c["label"] for c in cells(True)} - labs)
    if missing:
        raise SystemExit("gate: hostsmoke lacks cells %s" % missing)
    for r in rows:
        assert r["cell"]["label"] == r["label"] == label(r["cell"]), r["label"]
    per = {}
    for r in rows:
        per[r["label"]] = max(per.get(r["label"], 0.0), r["cpu_per_gen"])
    rss = max(r["peak_rss_mb"] for r in rows)
    nproc = min(NPROC_MAX, int(RSS_BUDGET_MB // (RSS_MARGIN * rss)))
    out = dict(rss_max_mb=rss, nproc=nproc, per_gen=per)
    for anchor in (True, False):
        wall, cpu, n = _project(per, max(nproc, 1), anchor)
        out.update(anchor=anchor, wall_h=wall, cpu_h=cpu, ntasks=n, fits=bool(nproc >= 2 and wall <= WALL_MAX_H))
        print("gate: anchor %s: %d tasks, CPU %.1f h, wall %.2f h on %d procs; max peak RSS %.0f MB (x%.2f x %d = %.0f"
              " MB); fits %s" % (anchor, n, cpu, wall, nproc, rss, RSS_MARGIN, nproc, RSS_MARGIN * rss * nproc,
                                 out["fits"]), flush=True)
        if out["fits"]:
            break
    json.dump(out, open(os.path.join(RAW, "f8e_gate.json"), "w"), indent=1)
    if not out["fits"]:
        raise SystemExit(3)


# -------------------------------------------------------------------------------------------------------- analysis
def summarize(rows):
    by = {}
    for r in rows:
        by.setdefault(r["label"], []).append(r)
    S = {}
    for lab, rs in by.items():
        c = rs[0]["cell"]
        assert all(x["cell"] == c for x in rs) and label(c) == lab, lab   # labels asserted, not assumed
        assert len({x["rep"] for x in rs}) == len(rs), "duplicate rep in %s" % lab
        rates = [x["res"]["rate"] for x in rs]
        m, se = w.mean_se(rates)
        k0 = k0_of(c)
        S[lab] = dict(cell=c, n=len(rs), rate=m, se=se, k0=k0, R=m / k0, R_se=se / k0,
                      n_mid=float(np.mean([x["res"]["n_mid"] for x in rs])),
                      n_seg=float(np.mean([x["res"]["n_seg"] for x in rs])),
                      cpu_s=float(np.mean([x["cpu_s"] for x in rs])), rss=max(x["peak_rss_mb"] for x in rs))
    return S


def exponent(S, mp, mean, lo, hi):
    a1 = S.get("E|%s|M2000|MU%g|m%g" % (mp, lo, mean))
    a2 = S.get("E|%s|M2000|MU%g|m%g" % (mp, hi, mean))
    if not a1 or not a2 or a1["rate"] <= 0 or a2["rate"] <= 0:
        return float("nan"), float("nan")
    a = math.log(a2["rate"] / a1["rate"]) / math.log(100)
    se = math.sqrt((a1["se"] / a1["rate"]) ** 2 + (a2["se"] / a2["rate"]) ** 2) / math.log(100)
    return a, se


def band_dir(x, y):
    (a1, s1), (a2, s2) = x, y
    if a1 != a1 or a2 != a2:
        return "E-?", float("nan"), float("nan")
    d, sd = a1 - a2, math.sqrt(s1 ** 2 + s2 ** 2)
    if d + 2 * sd < 0:
        return "E-D", d, sd
    if d - 2 * sd > 0:
        return "E-C", d, sd
    return "E-0", d, sd     # includes sd = nan (smoke, 1 replicate): no direction resolved


def score(S, a01=None):
    A = {m: exponent(S, "line36.8", m, 3.2, 320) for m in (0.003, ANCHOR, 0.03)}
    if a01 is not None:
        A[ANCHOR] = a01
    a3, a30, a10 = A[0.003][0], A[0.03][0], A[ANCHOR][0]
    eD, d, _ = band_dir(A[0.003], A[0.03])
    P = {}
    P["DAY-E1"] = a3 <= 0.65
    P["DAY-E2"] = eD == "E-D"
    P["CRIT-E1"] = a3 >= 0.90
    P["CRIT-E2"] = eD == "E-C"
    P["PE1"] = 0.90 <= a3 <= 1.02
    P["PE2"] = d >= 0.10
    P["PE3"] = 0.55 <= a30 <= 0.88
    c3, c30 = exponent(S, "clonal", 0.003, 0.32, 32)[0], exponent(S, "clonal", 0.03, 0.32, 32)[0]
    P["PE4"] = abs(c3 - c30) <= 0.20
    P["PE5"] = a3 > a10 > a30
    P["PE6"] = all(S.get("E|line36.8|M2000|MU3.2|m%g" % m, {}).get("R", float("nan")) >= 0.85 for m in MEANS)
    P["PE7"] = all(exponent(S, "line1.5", m, 3.2, 320)[0] < exponent(S, "line36.8", m, 3.2, 320)[0] for m in MEANS)
    return P


def analyse(stage="main"):
    rows = load(stage)
    S = summarize(rows)
    if stage == "main":
        hdr = [json.loads(l) for l in open(os.path.join(RAW, "f8e_main.jsonl")) if '"label"' not in l]
        anchor = all(h.get("anchor", True) for h in hdr)
        want = {c["label"] for c in cells(anchor)}
        miss = sorted(want - set(S))
        short = sorted(k for k in want & set(S) if S[k]["n"] != 4)
        extra = sorted(set(S) - want)
        print("merge: missing %d, short %d, extra %d" % (len(miss), len(short), len(extra)), miss, short, extra)
    print("| cell | n | rate | SE | k0 | R_int | SE | n_mid | n_seg | CPU-s/rep | peak MB |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for lab in sorted(S):
        v = S[lab]
        print("| %s | %d | %.4g | %.2g | %.4g | %.3f | %.3f | %.0f | %.0f | %.0f | %.0f |" % (
            lab, v["n"], v["rate"], v["se"], v["k0"], v["R"], v["R_se"], v["n_mid"], v["n_seg"], v["cpu_s"], v["rss"]))
    exps = {}
    for m in (0.003, ANCHOR, 0.03):
        for mp in MODES:
            for lo, hi in ((0.32, 32), (3.2, 320)):
                a, se = exponent(S, mp, m, lo, hi)
                if a == a or (m != ANCHOR):
                    exps["m%g %s %g->%g" % (m, mp, lo, hi)] = (a, se)
    print("\nExponents a:")
    for k, (a, se) in exps.items():
        print("  %s: a = %.3f +- %.3f (ratio %.1fx)" % (k, a, se, 100 ** a if a == a else float("nan")))
    bands = {("m%g" % m): f8a.band_505(*exponent(S, "line36.8", m, 3.2, 320)) for m in (0.003, ANCHOR, 0.03)}
    bd, d, sd = band_dir(exponent(S, "line36.8", 0.003, 3.2, 320), exponent(S, "line36.8", 0.03, 3.2, 320))
    reach = {}
    for m in MEANS:
        ok = any(exponent(S, mp, m, lo, hi)[0] <= 0.65 for mp in ("clonal", "line1.5")
                 for lo, hi in ((0.32, 32), (3.2, 320)))
        reach["m%g" % m] = "shown" if ok else "not shown at this mean"
    P = score(S)
    print("\nBANDS: A (decisive pair) %s; direction %s (d = %.3f +- %.3f); Day-band reachability %s" % (
        bands, bd, d, sd, reach))
    print("PREDICTIONS (anchor as a(0.01); `compare` re-scores PE5 if the anchor is absent or disagrees):",
          " ".join("%s=%s" % (k, "hit" if v else "miss") for k, v in P.items()))
    json.dump(dict(stage=stage, cells=S, exponents=exps, band_A=bands, band_dir=[bd, d, sd], reach=reach,
                   predictions=P), open(os.path.join(RAW, "f8e_analysis%s.json" % (
                       "" if stage == "main" else "_" + stage)), "w"), indent=1, default=str)
    print("analyse finished", flush=True)


def compare():
    fa = json.load(open(os.path.join(RAW, "f8a_analysis.json")))
    assert fa.get("stage") == "main" and "band_505" in fa and "line36.8 3.2->320" in fa["exponents"], sorted(fa)
    a8, se8 = fa["exponents"]["line36.8 3.2->320"]
    S = summarize(load("main"))
    let = lambda b: b.split()[0] if b and not b.startswith("A-?") else None   # noqa: E731
    L8 = let(fa["band_505"])
    L3 = let(f8a.band_505(*exponent(S, "line36.8", 0.003, 3.2, 320)))
    L30 = let(f8a.band_505(*exponent(S, "line36.8", 0.03, 3.2, 320)))
    if None in (L8, L3, L30):
        R = "R-?"
    elif L3 == L8 and L30 == L8:
        R = "R-ROBUST"
    elif L30 == L8:
        R = "R-SENS-003"
    elif L3 == L8:
        R = "R-SENS-03"
    else:
        R = "R-SENS-BOTH"
    aa, sa = exponent(S, "line36.8", ANCHOR, 3.2, 320)
    z = (aa - a8) / math.sqrt(sa ** 2 + se8 ** 2) if aa == aa else float("nan")
    use_anchor = aa == aa and abs(z) < 2.5
    P = score(S, None if use_anchor else (a8, se8))
    print("F8a main a(0.01) = %.3f +- %.3f (%s); F8e letters 0.003 %s, 0.03 %s -> %s" % (a8, se8, L8, L3, L30, R))
    print("anchor a(0.01) = %.3f +- %.3f, z vs F8a = %.2f -> %s" % (aa, sa, z, "agrees" if use_anchor else
                                                                 "not used for PE5"))
    print("PREDICTIONS:", " ".join("%s=%s" % (k, "hit" if v else "miss") for k, v in P.items()))
    json.dump(dict(f8a=[a8, se8, fa["band_505"]], letters=dict(m0003=L3, m001=L8, m003=L30), band_R=R,
                   anchor=[aa, sa, z, use_anchor], predictions=P),
              open(os.path.join(RAW, "f8e_compare.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "localsmoke"
    if stage in ("localsmoke", "hostsmoke", "main"):
        arg = sys.argv[2] if len(sys.argv) > 2 else ("1" if stage == "localsmoke" else "6")
        run_stage(stage, arg)
        if stage != "main":
            analyse(stage)
    elif stage == "gate":
        gate()
    elif stage == "analyse":
        analyse(sys.argv[2] if len(sys.argv) > 2 else "main")
    elif stage == "compare":
        compare()
    else:
        raise SystemExit("unknown stage " + stage)
