"""F8a: M-505 (mutator sublinearity exponent a, human-map arm, DFE) and M-604 (R_int at n_mid >= 230 under a
realistic map, soft and hard selection).  THROWAWAY research code.  D-45, brief research/checks/briefs/owner-D45-team.md
(F8a); specs in docs/research/math/compute-manifest.md sections 1-2.

Engine: imports wf_f2.sim (soft selection, validated against fwdpy11 in R4-F2-A) and h2_hard_selection_multilocus.run
(hard selection, free recombination, R4-H2-hard) WITHOUT editing either.  The hard arm needs a genetic map, which H2
does not have, so this file adds hard_map_run(): a line-for-line copy of H2.run's infinite-supply hard branch whose
only change is the recombination mask (map_mask below).  It is validated against H2.run before it is scored (VH).

Run (python -I, one BLAS thread per process; set at import below):
  research/.venv/bin/python -I research/checks/f8a_m505_m604.py localsmoke          # workstation, 1 process, < 1 min
  research/.venv/bin/python -I research/checks/f8a_m505_m604.py hostsmoke 4         # na-workhorse, real pool
  research/.venv/bin/python -I research/checks/f8a_m505_m604.py project             # reads hostsmoke output
  research/.venv/bin/python -I research/checks/f8a_m505_m604.py main 4              # na-workhorse
  research/.venv/bin/python -I research/checks/f8a_m505_m604.py analyse             # reads main output
Outputs: research/checks/results/raw/f8a_<stage>.jsonl (one JSON line per finished task, appended as tasks finish,
so a partial run is readable), f8a_analysis.json.  Seeds: SeedSequence([SEED, crc32(cell label), rep, stage]).

=====================================================================================================================
1. TARGET CLAIMS (verbatim; ids as in objects.yaml `sources`)
  F2#q1 (Z18167588, The Bernoulli Barrier, 2026-01-04, para 6): "the "active zone" of intermediate-frequency alleles
        imposes a hard limit on pipeline capacity of approximately 230 simultaneous sweeps."
  F2#q2 (Good et al. 2017, Nature 551:45, Abstract; the critic-side citation in the same claim file): "molecular
        evolution continues to be characterized by signatures of rapid adaptation, with multiple beneficial variants
        simultaneously competing for dominance in each population"
  F2 claim file, l.32 (the audit's registered falsifier, 2026-10): "R >= 0.5 at human-like parameters falsifies a
        binding cap of order 230 for the neutral-plus-beneficial count; R << 0.5 with r = 0.5 and soft selection
        would support Day."
  E7#q1 (Z23020792, 2026-09-28, s2.1): "a 100-fold increase in mutation rate produces only an average 12.75-fold
        increase in fixation rate (in the range 8-17x, depending on the exact measurement window and counting
        methodology)"
  E7#q2 (Z23003785, MITTENS 3.0, 2026-09-28, s5.1): "The headline result: a 100-fold increase in mutation rate
        produces only an approximately 8.5-fold increase in fixation throughput by clone-pair analysis at 50K (from
        893 gen/fix to 104.7 gen/fix), or a 17-fold increase by metagenomics at 60K (from 1,322 gen/fix to 78
        gen/fix)."
  E7#q3 (Z23020792, s2.1): "Fixation is bottlenecked not by mutation supply but by sweep dynamics: beneficial
        mutations compete with each other for fixation (clonal interference), and elevated mutation rates exacerbate
        this interference rather than overcoming it."
  Exponents implied: 8.5x -> a = 0.465, 16.9x -> 0.614, strict 19.7x -> 0.647 (a = ln ratio / ln 100).
  Not tested here: whether the LTEE numbers themselves are right (E5/E6; a data question, compute-manifest s1).

2. MODEL AND GRID (N = 1000 diploids = M 2000 gene copies, haploid-equivalent genic selection, as R4-F2-A)
  Map.  The realistic map is 36.8 Morgans (parameters.yaml genetic_map_morgans.human_w_b_regime, verified: false).
  wf_f2.sim offers one linear map of R Morgans, not 23 linkage groups.  The soft arm therefore uses ONE 36.8 M line
  ("line36.8").  It has the same density of close pairs as 23 groups (fraction of pairs within distance x is 2x/L in
  both); it differs only at 22 junctions, where it adds linkage (an approximation that, if anything, favours the
  Day-side band).  The hard arm runs both line36.8 and true 23 equal groups ("g23", 1.6 M each, independent
  assortment between groups) and so tests the approximation (P9).  "line1.5" (one 1.5 M group, F2's pessimistic
  bound) is a positive control: it shows the Day band is reachable by the engine.
  Soft (wf_f2.sim, burn 4000, T = clip(400/k0, 2000, 60000), 4 replicates; k0 = independent-sites rate M*U*E[u]):
    S1  M-604 single s = 0.01, line36.8, 2N*U_b in {32, 64, 128, 512, 1024}
    S2  positive control: single s = 0.01, line1.5, 2N*U_b = 64
    S3  N check: M = 5000 (N = 2500), single s = 0.01, line36.8, 2N*U_b = 64
    D   M-505: exponential DFE, mean 0.01, truncated at s_max = 0.1 (an audit assumption: no sourced beneficial DFE,
        variables_missing in objects.yaml); modes {line36.8, line1.5, clonal} x 2N*U_b {0.32, 3.2, 32, 320}.
        Mutator pairs (1x -> 100x): 0.32 -> 32 and 3.2 -> 320.  Decisive pair: line36.8, 3.2 -> 320.
  Hard (hard_map_run, M = 1000, s = 0.01, Haldane setting = infinite supply as H2, burn 2000, gens 3000, 4 reps):
    H   maps {free, line36.8, g23, line1.5} x (lam, R) in {(0.2, 10), (0.4, 10), (0.4, 20), (0.8, 100)}.
        R = 100 is above any human reproductive excess; it is there only to reach ~500 open loci.
    VH  validation: H2.run (free) vs hard_map_run(free) at (0.2, 10) and (0.4, 10), 4 reps each.
  Metrics.  Soft: R_int = rate / k0, n_mid = time-averaged loci with 0.1 < p < 0.9 (as R4-F2-A).
  Hard: R_int = k_obs / lam; n_open = open (= segregating) loci; extinct replicates keep k over the generations
  survived (as H2).  Exponent a = ln(rate(100x) / rate(1x)) / ln 100, SE by the delta method from replicate SEs.

3. PREDICTIONS (each can fail)
  Day side (F2#q1, E7#q1-q3; the hard cap and sublinearity are claimed generally, not for bacteria only):
    DAY-604  R_int < 0.5 at n_mid >= 230 (n_open >= 230 hard) under the realistic map, soft and hard.
    DAY-505  a in the observed mutator range, a <= 0.65 (100x supply gives <= 20x), in the recombining human-map arm.
  Critic side (F2#q2; objects.yaml M-505/M-604 critic positions; F2 l.32 falsifier):
    CRIT-604 R_int >= 0.5 at n_mid >= 230 under the realistic map (parallelism with interference, no cap near 230).
    CRIT-505 a near 1 (a >= 0.90) in the recombining human-map arm; sublinearity is a property of linkage/clonality.
  Audit's own (numeric; scored by score_predictions below):
    P1  S1 R_int >= 0.85 at 2N*U_b = 32 and 64.
    P2  S1 R_int(1024) in [0.30, 0.85] and R_int(1024) < R_int(32).
    P3  S2 (line1.5, 64): R_int < 0.60.
    P4  S3 (M 5000, 64): R_int >= S1(64) - 0.05.
    P5  D line36.8 a(3.2 -> 320) in [0.88, 1.00].
    P6  D line36.8 a(0.32 -> 32) >= 0.95.
    P7  D clonal a(0.32 -> 32) in [0.45, 0.80];  P7b D line1.5 a(3.2 -> 320) <= 0.85.
    P8  Hard: at every (lam, R) where free persists (>= 3 of 4 reps not extinct), |R_int(map) - R_int(free)| <= 0.10
        for map in {line36.8, g23}.
    P9  Hard: |R_int(line36.8) - R_int(g23)| <= 0.05 wherever both persist (tests the soft arm's line approximation).
    P10 Hard line1.5 at (0.4, 10): R_int < R_int(free) - 0.10, or >= 2 of 4 reps extinct.
  Validations (a failure suspends the arm's band calls; the arm is then reported "engine invalid", no verdict move):
    VM  map_mask: recombination fraction within 0.01 of Haldane 0.5(1 - exp(-2d)) at d = 0.01, 0.1, 0.5 M on line36.8,
        and within 0.01 of 0.5 for two loci in different g23 groups (200,000 meioses each).
    VH  hard_map_run(free) vs H2.run: |z| < 2.5 for k and n_open at (0.2, 10) and (0.4, 10).

4. BANDS (exhaustive: each arm's outcome lands in exactly one band; "2 SE" = 2 x replicate SE of R_int or a)
  M-604 soft.  Window cells: S1 cells with mean n_mid in [230, 690] (230 and its 3x band, fixed in advance).
    S-D  some window cell has R_int + 2 SE < 0.5                                  -> Day band
    S-C  every window cell has R_int - 2 SE >= 0.5                                -> critic band
    S-U  no S1 cell has n_mid in the window                                        -> untested
    S-X  otherwise (a window cell within 2 SE of 0.5, none clearly below)          -> unresolved
    Reported with it (no band of its own): n_mid* = the smallest S1 n_mid with R_int < 0.5, or "none reached" with
    the largest n_mid tested.  n_mid* > 690 means interference binds, but at >= 3x Day's number.
  M-604 hard.  Window cells: line36.8 and g23 cells with mean n_open >= 230 at a (lam, R) where free persists.
    H-D  some window cell has R_int + 2 SE < 0.5, or >= 2 of 4 reps extinct where free has none -> Day band
    H-C  every window cell has R_int - 2 SE >= 0.5                                -> critic band
    H-U  no window cell                                                            -> untested
    H-X  otherwise                                                                  -> unresolved
  M-505 (decisive pair: D, line36.8, 3.2 -> 320).
    A-D  a <= 0.65  -> Day band          A-M  0.65 < a < 0.90  -> middle (neither side's band)
    A-C  a >= 0.90  -> critic band       suffix "resolved" if a +- 2 SE lies inside the band, else "unresolved".
  Reachability (ST-05), one line per side:
    Day, M-604: produced if R_int < 0.5 at n_mid 230-690 on 36.8 M.  The same engine gave 0.204 (0.1 M, n_mid 75) and
      0.572 (1.5 M, n_mid 208); S2 (line1.5) is the in-run positive control.  On 36.8 M it needs interference about
      10x stronger per Morgan than F2 measured, so it is reachable but not expected.  Hard: extinction or R_int < 0.5
      under the map where free persists (P10 shows the mechanism on line1.5).
    Critic, M-604: produced if R_int >= 0.5 there, as free recombination gave (0.975 at n_mid 272).
    Day, M-505: produced if R_int(320) / R_int(3.2) <= 0.2.  The clonal and line1.5 pairs in the same grid are expected
      to produce it (R4-F2-A clonal R_int 0.215 -> 0.088 over 2 -> 32).
    Critic, M-505: produced if R_int(320) / R_int(3.2) >= 0.63, as free recombination did (a = 1.00).

5. VERDICT MOVES (reported to the lead, never applied here; scope rule of the brief)
  S-C and H-C: F2 and Gc external stay `contested` with the 230-cap leg narrowed: no cap near 230 at N = 1000 on the
    human map, soft and hard; a candidate move of the 230-cap statement toward `contradicted` is the lead's call,
    because N = 1e4, other DFEs and epistasis remain untested.  Gd/H9 (pending): hard result reported as evidence.
  S-D or H-D: F2/Gc external toward `supported` for the realistic map; the critic reading of R4-F2-A is then limited
    to free recombination.  S-X, S-U, H-X, H-U: no move.  n_mid* > 690 credits Day's mechanism (interference binds
    on the human map) and the critics' magnitude (not near 230); recorded in both "Who this helps" sections.
  A-C: E7 external (pending) gets the transfer leg: sublinearity does not carry to a recombining human map at these
    parameters; A5b/A5d comments updated.  A-D: transfer supported, E7 external toward `supported` for the transfer
    leg.  A-M: comment only, both sides partly.  E6 does not move (its open field is a data question).

6. COST (unmeasured until hostsmoke; estimates were wrong by 15-600x before)
  Local probe (workstation, 1 BLAS thread): wf_f2 line36.8 at M = 2000 costs ~0.034 CPU-s per generation with ~130
  segregating loci; free 0.007.  Cost grows with (segregating loci) x M.  Guess for main: 10-40 CPU-h, peak RSS
  < 700 MB per process.  `hostsmoke` runs every cell once (burn 2000 + T 500; hard burn 1000 + 500) and the largest
  cells (S1 1024, S3, D line36.8 320, H g23 (0.8, 100)) and the four VH comparison cells twice, and records CPU-s,
  CPU-s per generation and the worker's peak RSS (maxtasksperchild = 1).  `project` multiplies per-generation cost by the main run's generations
  x reps x 1.3 and packs tasks on NPROC workers.  Launch only if projected wall <= 24 h and NPROC x max peak RSS <=
  3 GB (brief: <= 4 processes, <= 3 GB on na-workhorse); otherwise shrink the grid in a separate commit BEFORE launch.
  Commands (na-workhorse; rsync this file, wf_f2.py, wf.py, h2_hard_selection_multilocus.py first; check md5):
    ssh -o BatchMode=yes na-workhorse 'cd ~/projects/evo-sim && nohup research/.venv/bin/python -I \
      research/checks/f8a_m505_m604.py main 4 > research/checks/results/raw/f8a_main.out 2>&1 < /dev/null &'
  Post hoc (pre-run, after hostsmoke; see the commit message): the main run is split in two phases so that
  NPROC x peak RSS stays <= 3 GB.  Phase 1 `main 4 skip:S1|line36.8|M2000|MU1024`; phase 2, queued behind it,
  `main 2 only:S1|line36.8|M2000|MU1024`.  Both append to f8a_main.jsonl; seeds, grid, predictions and bands unchanged.
  Collect: rsync -a na-workhorse:projects/evo-sim/research/checks/results/raw/f8a_\\* research/checks/results/raw/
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
import wf_f2 as w
import h2_hard_selection_multilocus as h2

SEED = 20261210
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "raw")
S_MAX = 0.1
DFE_MEAN = 0.01
MAPS = {"free": "free", "line36.8": ("line", 36.8, 1), "g23": ("groups", 36.8, 23), "line1.5": ("line", 1.5, 1)}
WF_MODE = {"line36.8": 36.8, "line1.5": 1.5, "clonal": "clonal"}
LARGEST = {"S1|line36.8|M2000|MU1024", "S3|line36.8|M5000|MU64", "D|line36.8|M2000|MU320", "H|g23|lam0.8|R100",
           "VH|free|lam0.2|R10", "VH|free|lam0.4|R10", "H|free|lam0.2|R10", "H|free|lam0.4|R10"}   # 2 smoke reps


# ------------------------------------------------------------------------------------------------- engine additions
def map_mask(pos, mapk, J, rng):
    """(K, J) bool: True = offspring j takes locus k from parent b.  pos in [0, 1)."""
    K = len(pos)
    if mapk == "free":
        return rng.integers(0, 2, size=(K, J), dtype=np.uint8).astype(bool)
    _, L, nchr = mapk
    nb = rng.poisson(L, J)                          # crossovers per meiosis over the whole map (Haldane)
    tot = int(nb.sum())
    allpos = pos if nchr == 1 else np.concatenate([pos, np.arange(nchr) / nchr])
    n = len(allpos)
    if tot == 0:
        C = np.zeros((n, J), dtype=np.uint8)
    else:
        idx = np.repeat(np.arange(J), nb)
        x = rng.random(tot)
        order = np.argsort(allpos)
        rk = np.searchsorted(allpos[order], x)      # crossover at x precedes sorted entries rk.. (pos >= x)
        D = np.zeros((n + 1, J), dtype=np.uint8)
        np.add.at(D, (rk, idx), 1)
        Cs = np.cumsum(D, axis=0, dtype=np.uint8)[:n]   # mod-256 counts; parity is all that is used
        inv = np.empty(n, dtype=np.int64)
        inv[order] = np.arange(n)
        C = Cs[inv]
    if nchr == 1:
        return (C & 1).astype(bool)
    chrom = np.minimum((pos * nchr).astype(np.int64), nchr - 1)
    par = (C[:K] - C[K:][chrom]) & 1               # crossovers inside the locus's own group, before it
    sb = rng.integers(0, 2, size=(nchr, J), dtype=np.uint8)   # independent assortment of groups
    return (par ^ sb[chrom]).astype(bool)


def hard_map_run(M, s, lam, R, mapk, gens, burn, rng, max_open=3000, rec_every=10):
    """H2.run, infinite-supply hard branch (Haldane setting), with map_mask in place of free recombination."""
    K = M
    N = M
    G = np.zeros((0, N), dtype=np.uint8)
    pos = np.zeros(0)
    fixes_rec = 0
    acc = dict(nopen=0.0, nmid=0.0, nfrac=0.0, dead=0.0, nrec=0, nmid_n=0)
    ext = False
    overflow = False
    for t in range(burn + gens):
        if N < 20:
            ext = True
            break
        rec = t >= burn
        nnew = rng.poisson(lam)
        if nnew:
            cols = np.zeros((nnew, N), dtype=np.uint8)
            cols[np.arange(nnew), rng.integers(0, N, nnew)] = 1
            G = np.vstack([G, cols])
            pos = np.concatenate([pos, rng.random(nnew)])
        if G.shape[0] > max_open:
            overflow = True
            break
        f = min(R, K / N)
        J = int(f * N)
        J += int(rng.random() < f * N - J)
        if J < 2:
            ext = True
            break
        a = rng.integers(0, N, J)
        b = rng.integers(0, N, J)
        if G.shape[0] > 0:
            mask = map_mask(pos, mapk, J, rng)
            C = np.where(mask, G[:, b], G[:, a])
            nanc = (1 - C).sum(axis=0, dtype=np.int32)
        else:
            C = np.zeros((0, J), dtype=np.uint8)
            nanc = np.zeros(J, dtype=np.int32)
        wv = np.exp(-s * nanc)
        wbar = wv.mean()
        keep = rng.random(J) < wv
        G = C[:, keep]
        N = int(keep.sum())
        if N < 20:
            ext = True
            break
        if G.shape[0] > 0:
            cnt = G.sum(axis=1, dtype=np.int64)
            fixed = cnt == N
            lost = np.flatnonzero(cnt == 0)
            if rec:
                fixes_rec += int(fixed.sum())
            for j in lost:                              # Haldane setting: a lost copy is re-seeded (as H2)
                G[j, rng.integers(0, N)] = 1
            if fixed.any():
                G = G[~fixed]
                pos = pos[~fixed]
        if rec:
            acc["nrec"] += 1
            acc["nopen"] += G.shape[0]
            acc["nfrac"] += N / K
            acc["dead"] += 1.0 - wbar
            if (t - burn) % rec_every == 0 and G.shape[0]:
                p = G.sum(axis=1) / N
                acc["nmid"] += float(((p > 0.1) & (p < 0.9)).sum())
                acc["nmid_n"] += 1
    n = max(acc["nrec"], 1)
    return dict(ext=ext, overflow=overflow, k=fixes_rec / max(gens, 1), nopen=acc["nopen"] / n,
                n_mid=acc["nmid"] / max(acc["nmid_n"], 1), nfrac=acc["nfrac"] / n, dead=acc["dead"] / n,
                gens_run=acc["nrec"])


def mean_u_dfe(M, mean=DFE_MEAN, s_max=S_MAX):
    """E[u(s)] for s = min(Exp(mean), s_max), u as wf_f2.indep_rate (kimura_u(M // 2, s))."""
    s = np.linspace(1e-7, s_max, 200001)
    u = (1 - np.exp(-2 * s)) / (1 - np.exp(-2 * M * s))
    f = np.exp(-s / mean) / mean
    return float(np.trapezoid(u * f, s) + u[-1] * math.exp(-s_max / mean))


def k0_of(c):
    if c["arm"] == "H" or c["arm"] == "VH":
        return c["lam"]
    M, MU = c["M"], c["MU"]
    if c.get("dfe"):
        return MU * mean_u_dfe(M)
    return w.indep_rate(M, MU / M, c["s"])


# ----------------------------------------------------------------------------------------------------------- grid
def cells():
    out = []
    for MU in (32, 64, 128, 512, 1024):
        out.append(dict(arm="S1", map="line36.8", M=2000, s=0.01, MU=MU, dfe=False))
    out.append(dict(arm="S2", map="line1.5", M=2000, s=0.01, MU=64, dfe=False))
    out.append(dict(arm="S3", map="line36.8", M=5000, s=0.01, MU=64, dfe=False))
    for mp in ("line36.8", "line1.5", "clonal"):
        for MU in (0.32, 3.2, 32, 320):
            out.append(dict(arm="D", map=mp, M=2000, s=None, MU=MU, dfe=True))
    for mp in ("free", "line36.8", "g23", "line1.5"):
        for lam, R in ((0.2, 10), (0.4, 10), (0.4, 20), (0.8, 100)):
            out.append(dict(arm="H", map=mp, M=1000, s=0.01, lam=lam, R=R))
    for lam, R in ((0.2, 10), (0.4, 10)):
        out.append(dict(arm="VH", map="free", M=1000, s=0.01, lam=lam, R=R))
    for c in out:
        c["label"] = label(c)
    return out


def label(c):
    if c["arm"] in ("H", "VH"):
        return "%s|%s|lam%g|R%g" % (c["arm"], c["map"], c["lam"], c["R"])
    return "%s|%s|M%d|MU%g" % (c["arm"], c["map"], c["M"], c["MU"])


def tasks_for(stage):
    tasks = []
    for c in cells():
        hard = c["arm"] in ("H", "VH")
        if stage == "main":
            reps = 4
            if hard:
                burn, T = 2000, 3000
            else:
                burn, T = 4000, int(np.clip(400 / k0_of(c), 2000, 60000))
        elif stage == "hostsmoke":
            reps = 2 if c["label"] in LARGEST else 1
            burn, T = (1000, 500) if hard else (2000, 500)
        else:   # localsmoke: tiny, cheapest cells only
            if c["label"] not in ("S1|line36.8|M2000|MU32", "D|clonal|M2000|MU3.2", "D|line36.8|M2000|MU0.32",
                                  "H|g23|lam0.2|R10", "VH|free|lam0.2|R10", "H|free|lam0.2|R10"):
                continue
            reps, burn, T = 2, 30, 30
        for rep in range(reps):
            tasks.append((c, rep, burn, T, stage))
    return tasks


def job(args):
    c, rep, burn, T, stage = args
    st = {"localsmoke": 0, "hostsmoke": 1, "main": 2}[stage]
    rng = np.random.default_rng(np.random.SeedSequence([SEED, zlib.crc32(c["label"].encode()), rep, st]))
    t0 = time.process_time()
    w0 = time.time()
    if c["arm"] == "VH":
        r = h2.run(c["M"], c["s"], c["lam"], c["R"], None, "hard", T, burn, rng)
    elif c["arm"] == "H":
        r = hard_map_run(c["M"], c["s"], c["lam"], c["R"], MAPS[c["map"]], T, burn, rng)
    else:
        M = c["M"]
        if c["dfe"]:
            r = w.sim(M, c["MU"] / M, None, WF_MODE[c["map"]], T, burn, rng, dfe_mean=DFE_MEAN, s_max=S_MAX)
        else:
            r = w.sim(M, c["MU"] / M, c["s"], WF_MODE[c["map"]], T, burn, rng)
    cpu = time.process_time() - t0
    return dict(label=c["label"], cell=c, rep=rep, burn=burn, T=T, stage=stage, res=r, cpu_s=cpu,
                wall_s=time.time() - w0, cpu_per_gen=cpu / (burn + T),
                peak_rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, host=os.uname().nodename)


def validate_mask(n=200000):
    rng = np.random.default_rng(np.random.SeedSequence([SEED, 99]))
    out = []
    for d in (0.01, 0.1, 0.5):
        p = np.array([0.3, 0.3 + d / 36.8])
        m = map_mask(p, MAPS["line36.8"], n, rng)
        r = float((m[0] != m[1]).mean())
        out.append(("line36.8", d, r, 0.5 * (1 - math.exp(-2 * d))))
    p = np.array([0.30, 0.30 + 1.6 / 36.8 * 0.6])       # different g23 groups (indices 6 and 7)
    m = map_mask(p, MAPS["g23"], n, rng)
    out.append(("g23-between", None, float((m[0] != m[1]).mean()), 0.5))
    d = 0.1
    p = np.array([7.2 / 23, 7.2 / 23 + d / 36.8])       # same g23 group
    m = map_mask(p, MAPS["g23"], n, rng)
    out.append(("g23-within", d, float((m[0] != m[1]).mean()), 0.5 * (1 - math.exp(-2 * d))))
    ok = all(abs(r - e) <= 0.01 for _, _, r, e in out)
    return dict(VM=ok, rows=out)


def run_stage(stage, nproc, sel=None):
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "f8a_%s.jsonl" % stage)
    vm = validate_mask(20000 if stage == "localsmoke" else 200000)
    print("VM", json.dumps(vm), flush=True)
    tasks = tasks_for(stage)
    if sel:                                          # post hoc (pre-run): "only:<label>" or "skip:<label>"
        how, lab = sel.split(":", 1)
        assert how in ("only", "skip") and lab in {c["label"] for c in cells()}, sel
        tasks = [x for x in tasks if (x[0]["label"] == lab) == (how == "only")]
    tasks.sort(key=lambda t: -est_cost(t))           # heavy first
    print("%s: %d tasks, nproc %d, start %s" % (stage, len(tasks), nproc, time.strftime("%Y-%m-%dT%H:%M:%S%z")),
          flush=True)
    t0 = time.time()
    with open(path, "a") as fh:
        fh.write(json.dumps(dict(stage=stage, VM=vm, start=time.time(), ntasks=len(tasks))) + "\n")
        if nproc <= 1:
            it = map(job, tasks)
            for r in it:
                fh.write(json.dumps(r) + "\n")
                fh.flush()
                print("done %s rep %d cpu %.1f s rss %.0f MB" % (r["label"], r["rep"], r["cpu_s"], r["peak_rss_mb"]),
                      flush=True)
        else:
            with Pool(nproc, maxtasksperchild=1) as pool:
                for r in pool.imap_unordered(job, tasks, chunksize=1):
                    fh.write(json.dumps(r) + "\n")
                    fh.flush()
                    print("done %s rep %d cpu %.1f s rss %.0f MB" % (r["label"], r["rep"], r["cpu_s"],
                                                                     r["peak_rss_mb"]), flush=True)
    print("%s finished in %.0f s" % (stage, time.time() - t0), flush=True)


def est_cost(t):
    c, rep, burn, T, stage = t
    if c["arm"] in ("H", "VH"):
        return (burn + T) * c["lam"]
    return (burn + T) * (0.03 + 1e-5 * c["MU"] * c["M"] / 2000) * (0.3 if c["map"] == "clonal" else 1)


# ------------------------------------------------------------------------------------------------------- analysis
def load(stage):
    rows = []
    with open(os.path.join(RAW, "f8a_%s.jsonl" % stage)) as fh:
        for line in fh:
            d = json.loads(line)
            if "label" in d:
                rows.append(d)
    return rows


def summarize(rows):
    by = {}
    for r in rows:
        by.setdefault(r["label"], []).append(r)
    S = {}
    for lab, rs in by.items():
        c = rs[0]["cell"]
        assert all(x["cell"] == c for x in rs), lab         # labels are asserted, not assumed
        k0 = k0_of(c)
        if c["arm"] in ("H", "VH"):
            rates = [x["res"]["k"] for x in rs]
            nact = [x["res"]["nopen"] for x in rs]
            nmid = [x["res"].get("n_mid", float("nan")) for x in rs]
            ext = sum(bool(x["res"]["ext"]) or bool(x["res"].get("overflow", False)) for x in rs)
        else:
            rates = [x["res"]["rate"] for x in rs]
            nmid = [x["res"]["n_mid"] for x in rs]
            nact = nmid
            ext = 0
        m, se = w.mean_se(rates)
        S[lab] = dict(cell=c, n=len(rs), rate=m, se=se, k0=k0, R=m / k0, R_se=se / k0, n_act=float(np.mean(nact)),
                      n_mid=float(np.nanmean(nmid)) if np.isfinite(nmid).any() else float("nan"), ext=ext,
                      cpu_s=float(np.mean([x["cpu_s"] for x in rs])), rss=max(x["peak_rss_mb"] for x in rs))
    return S


def exponent(S, mp, lo, hi):
    a1, a2 = S.get("D|%s|M2000|MU%g" % (mp, lo)), S.get("D|%s|M2000|MU%g" % (mp, hi))
    if not a1 or not a2 or a1["rate"] <= 0 or a2["rate"] <= 0:
        return float("nan"), float("nan")
    a = math.log(a2["rate"] / a1["rate"]) / math.log(100)
    se = math.sqrt((a1["se"] / a1["rate"]) ** 2 + (a2["se"] / a2["rate"]) ** 2) / math.log(100)
    return a, se


def band_604_soft(S):
    s1 = [v for k, v in S.items() if k.startswith("S1|")]
    win = [v for v in s1 if 230 <= v["n_mid"] <= 690]
    below = sorted([v["n_mid"] for v in s1 if v["R"] < 0.5])
    star = below[0] if below else "none reached (max n_mid %.0f)" % max([v["n_mid"] for v in s1] or [0])
    if not win:
        return "S-U", star
    if any(v["R"] + 2 * v["R_se"] < 0.5 for v in win):
        return "S-D", star
    if all(v["R"] - 2 * v["R_se"] >= 0.5 for v in win):
        return "S-C", star
    return "S-X", star


def band_604_hard(S, vh_ok):
    if not vh_ok:
        return "engine invalid (VH failed)"
    win = []
    for (lam, R) in ((0.2, 10), (0.4, 10), (0.4, 20), (0.8, 100)):
        fr = S.get("H|free|lam%g|R%g" % (lam, R))
        if not fr or fr["n"] - fr["ext"] < 3 * fr["n"] / 4:
            continue
        for mp in ("line36.8", "g23"):
            v = S.get("H|%s|lam%g|R%g" % (mp, lam, R))
            if v and (v["n_act"] >= 230 or v["ext"] >= 2):
                win.append((v, fr))
    if not win:
        return "H-U"
    if any(v["R"] + 2 * v["R_se"] < 0.5 or (v["ext"] >= 2 and fr["ext"] == 0) for v, fr in win):
        return "H-D"
    if all(v["R"] - 2 * v["R_se"] >= 0.5 for v, _ in win):
        return "H-C"
    return "H-X"


def band_505(a, se):
    if a != a:
        return "A-? (missing)"
    b = "A-D" if a <= 0.65 else ("A-C" if a >= 0.90 else "A-M")
    lo, hi = {"A-D": (-9, 0.65), "A-M": (0.65, 0.90), "A-C": (0.90, 9)}[b]
    return b + (" resolved" if lo <= a - 2 * se and a + 2 * se <= hi else " unresolved")


def vh_check(S):
    out = []
    for lam, R in ((0.2, 10), (0.4, 10)):
        a, b = S.get("VH|free|lam%g|R%g" % (lam, R)), S.get("H|free|lam%g|R%g" % (lam, R))
        if not a or not b:
            return False, "missing"
        zk = (a["rate"] - b["rate"]) / math.sqrt(a["se"] ** 2 + b["se"] ** 2 + 1e-30)
        out.append(("lam%g R%g k" % (lam, R), zk))
    return all(abs(z) < 2.5 for _, z in out), out


def nopen_z(S, rows):
    """z for n_open between H2.run and hard_map_run(free) (needs replicate values)."""
    out = []
    for lam, R in ((0.2, 10), (0.4, 10)):
        va = [r["res"]["nopen"] for r in rows if r["label"] == "VH|free|lam%g|R%g" % (lam, R)]
        vb = [r["res"]["nopen"] for r in rows if r["label"] == "H|free|lam%g|R%g" % (lam, R)]
        if len(va) < 2 or len(vb) < 2:
            return False, "missing"
        ma, sa = w.mean_se(va)
        mb, sb = w.mean_se(vb)
        out.append(("lam%g R%g n_open" % (lam, R), (ma - mb) / math.sqrt(sa ** 2 + sb ** 2 + 1e-30)))
    return all(abs(z) < 2.5 for _, z in out), out


def g(S, lab, key="R"):
    v = S.get(lab)
    return v[key] if v else float("nan")


def score_predictions(S):
    P = {}
    P["P1"] = g(S, "S1|line36.8|M2000|MU32") >= 0.85 and g(S, "S1|line36.8|M2000|MU64") >= 0.85
    r1024, r32 = g(S, "S1|line36.8|M2000|MU1024"), g(S, "S1|line36.8|M2000|MU32")
    P["P2"] = 0.30 <= r1024 <= 0.85 and r1024 < r32
    P["P3"] = g(S, "S2|line1.5|M2000|MU64") < 0.60
    P["P4"] = g(S, "S3|line36.8|M5000|MU64") >= g(S, "S1|line36.8|M2000|MU64") - 0.05
    a5 = exponent(S, "line36.8", 3.2, 320)[0]
    P["P5"] = 0.88 <= a5 <= 1.00
    P["P6"] = exponent(S, "line36.8", 0.32, 32)[0] >= 0.95
    P["P7"] = 0.45 <= exponent(S, "clonal", 0.32, 32)[0] <= 0.80
    P["P7b"] = exponent(S, "line1.5", 3.2, 320)[0] <= 0.85
    p8, p9 = [], []
    for lam, R in ((0.2, 10), (0.4, 10), (0.4, 20), (0.8, 100)):
        fr = S.get("H|free|lam%g|R%g" % (lam, R))
        ln, gg = S.get("H|line36.8|lam%g|R%g" % (lam, R)), S.get("H|g23|lam%g|R%g" % (lam, R))
        if fr and fr["n"] - fr["ext"] >= 3 * fr["n"] / 4:
            for v in (ln, gg):
                if v:
                    p8.append(abs(v["R"] - fr["R"]) <= 0.10)
        if ln and gg and ln["ext"] < ln["n"] / 2 and gg["ext"] < gg["n"] / 2:
            p9.append(abs(ln["R"] - gg["R"]) <= 0.05)
    P["P8"] = bool(p8) and all(p8)
    P["P9"] = bool(p9) and all(p9)
    fr, l15 = S.get("H|free|lam0.4|R10"), S.get("H|line1.5|lam0.4|R10")
    P["P10"] = bool(fr and l15 and (l15["R"] < fr["R"] - 0.10 or l15["ext"] >= 2))
    return P


def analyse(stage="main"):
    rows = load(stage)
    with open(os.path.join(RAW, "f8a_%s.jsonl" % stage)) as fh:
        vm = [json.loads(l)["VM"] for l in fh if '"VM"' in l and '"label"' not in l]
    S = summarize(rows)
    print("| cell | n | rate | SE | k0 | R_int | SE | n_mid | n_active | ext | CPU-s/rep | peak MB |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for lab in sorted(S):
        v = S[lab]
        print("| %s | %d | %.4g | %.2g | %.4g | %.3f | %.3f | %.0f | %.0f | %d | %.0f | %.0f |" % (
            lab, v["n"], v["rate"], v["se"], v["k0"], v["R"], v["R_se"], v["n_mid"], v["n_act"], v["ext"],
            v["cpu_s"], v["rss"]))
    vm_ok = all(x["VM"] for x in vm) if vm else False
    vk, vkz = vh_check(S)
    vn, vnz = nopen_z(S, rows)
    vh_ok = vk and vn
    print("\nVM (mask vs Haldane):", vm_ok, vm[-1]["rows"] if vm else None)
    print("VH (hard_map_run free vs H2.run):", vh_ok, vkz, vnz)
    bs, star = band_604_soft(S)                      # soft arm uses wf_f2's own map, not map_mask
    bh = band_604_hard(S, vh_ok and vm_ok)
    exps = {}
    for mp in ("line36.8", "line1.5", "clonal"):
        for lo, hi in ((0.32, 32), (3.2, 320)):
            exps["%s %g->%g" % (mp, lo, hi)] = exponent(S, mp, lo, hi)
    print("\nExponents a (ratio):")
    for k, (a, se) in exps.items():
        print("  %s: a = %.3f +- %.3f (ratio %.1fx)" % (k, a, se, 100 ** a if a == a else float("nan")))
    ba = band_505(*exps["line36.8 3.2->320"])
    P = score_predictions(S)
    print("\nBANDS: M-604 soft %s (n_mid* = %s); M-604 hard %s; M-505 %s" % (bs, star, bh, ba))
    print("PREDICTIONS:", " ".join("%s=%s" % (k, "hit" if v else "miss") for k, v in P.items()))
    json.dump(dict(stage=stage, cells=S, VM=vm_ok, VH=[vh_ok, vkz, vnz], band_604_soft=bs, n_mid_star=star,
                   band_604_hard=bh, band_505=ba, exponents=exps, predictions=P),
              open(os.path.join(RAW, "f8a_analysis%s.json" % ("" if stage == "main" else "_" + stage)), "w"),
              indent=1, default=str)


def project(nproc=4):
    rows = load("hostsmoke")
    pg = {}
    for r in rows:
        pg.setdefault(r["label"], []).append((r["cpu_per_gen"], r["peak_rss_mb"]))
    per = {k: max(x for x, _ in v) for k, v in pg.items()}
    rss = max(y for v in pg.values() for _, y in v)
    jobs = []
    for c, rep, burn, T, _ in tasks_for("main"):
        if c["label"] not in per:
            raise SystemExit("hostsmoke lacks cell %s" % c["label"])
        jobs.append(1.3 * per[c["label"]] * (burn + T))
    jobs.sort(reverse=True)
    lanes = [0.0] * nproc
    for j in jobs:
        lanes[lanes.index(min(lanes))] += j
    wall_h, cpu_h = max(lanes) / 3600, sum(jobs) / 3600
    fits = wall_h <= 24 and nproc * rss <= 3072
    print("projection: %d tasks, CPU %.1f h, wall %.1f h on %d procs, max peak RSS %.0f MB (x%d = %.0f MB); fits: %s"
          % (len(jobs), cpu_h, wall_h, nproc, rss, nproc, nproc * rss, fits))
    for k in sorted(per, key=lambda k: -per[k])[:8]:
        print("  %s: %.4f CPU-s/gen" % (k, per[k]))


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "localsmoke"
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else (1 if stage == "localsmoke" else 4)
    if stage in ("localsmoke", "hostsmoke", "main"):
        run_stage(stage, nproc, sys.argv[3] if len(sys.argv) > 3 else None)
        if stage != "main":
            analyse(stage)
    elif stage == "analyse":
        analyse(sys.argv[2] if len(sys.argv) > 2 else "main")
    elif stage == "project":
        project(nproc)
    else:
        raise SystemExit("unknown stage " + stage)
