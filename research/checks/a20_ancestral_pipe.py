"""A20 (ST-03, ST-04): ancestral-pipeline probe for B6: can an EMPTY ancestral pipe produce the published share of
incomplete lineage sorting among human, chimpanzee and gorilla? D-72 inline run, 2026-12-12.

PRE-REGISTERED: committed and pushed before any run. Host: na-workhorse (msprime 1.4.4; not on builder), one
process, < 1 GB, about 1-3 min.
  research/.venv/bin/python -I research/checks/a20_ancestral_pipe.py > research/checks/results/raw/a20_ancestral_pipe.out
Output: research/checks/results/raw/a20_ancestral_pipe.json.

TARGET. B6 external `supported` ("full pipe gives k = mu and d = 2 mu T + theta_anc (forward sim)"), marked BENT
by ST-03: the deciding step was model-only. B6's quote (claim file l.23): "The ‘pipeline’ would have been full from
the X generations preceding that point in time." Day's side (B1/B6a family, empty-start reading): fixations on each
lineage start from the split, as if the ancestral pipe were empty. A20's ROADMAP text: "bands for an empty and a full
ancestral pipe; msprime with and without ancestral diversity through the same counting code as controls; reproduce
the published discordance share."

DATA (held text, not re-fetched): Scally et al. 2012, Nature 483:169, Europe PMC full text
sources/raw/pmc-scally2012-epmc-2026-12-11/ft.txt (sha256 dd957f9d816d7ec82feb0c7b21bc5e0905590e6ba3b7c9dd526ccba4360c5381):
  "Across the genome we find 30% of bases exhibiting ILS, with no significant difference between the number sorting
   as ((H,G),C) and ((C,G),H)."  Also, abstract: "In 30% of the genome, gorilla is closer to human or chimpanzee
   than the latter are to each other".
  Speciation times used here: THC about 6 and THCG about 10 Mya (Scally's synthesis, same text: "placing the
  human-chimpanzee and human-chimpanzee-gorilla speciation events at approximately 6 and 10 million years ago").
  The 30% is a CoalHMM inference from alignments: a measured quantity behind a model, not a raw count.

MODEL (msprime 1.4.4, Hudson coalescent with recombination). One haploid genome per species (H, C, G), sequence
length 10 Mb, recombination 1e-8 per bp per generation, generation time 25 y (Day's/B4a's), so the HC split is at
240,000 and the HCG split at 400,000 generations. Extant sizes 1e4 (H, C) and 2e4 (G); none of them matters to the
topology except through the time spent in the ancestors. Ancestral HC size N_HC varies; HCG ancestor 1e5. Counting
code (the same for every arm): a site is ILS if the tree's first coalescence among {H, C, G} is not H with C
(measured as a span-weighted fraction over the trees). Analytic check: P(ILS) = (2/3) exp(-(T_HCG - T_HC)/(2 N_HC)).
Arms (3 reps each, seeds 20261212 + 100 x arm index + rep):
  FULL-x   N_HC in {5.7e4 (Day's B1d implied), 1.0e5, 1.32e5 (Yoo 2025 HCG, parameters.yaml), 2.0e5}
  EMPTY    the HC ancestor is reduced to N = 100 for its whole span (no ancestral polymorphism to carry across the
           HC split; the pipe is empty when the lineages separate)
  SHORT    N_HC 1e5, but THCG - THC only 1 My (THCG 7 Mya), a sensitivity for the spacing

PREDICTIONS
  P1  Every FULL arm's simulated ILS lies within 2 percentage points of the analytic value.
  P2  EMPTY: ILS < 1%.
  P3  The published 30% lies inside the simulated FULL range (min to max over N_HC 5.7e4-2.0e5) and more than 25
      points above EMPTY: an empty ancestral pipe cannot produce the observed discordance; a full one can.
  P4  N_HC 1.32e5 (Yoo) gives ILS within 30 +- 8%.
BANDS: FULL-band if 30% is in the FULL range and EMPTY < 1% (B6's full pipe is consistent with data, an empty pipe is
not). EMPTY-band if 30% were below 5% (an empty pipe fits). Both were reachable before the data was compared: the
EMPTY arm shows what an empty pipe gives, and the published number could in principle have been near zero.
VERDICT MOVES: none in this run (review pending, D-72). Under FULL-band, B6's external basis changes from model-only to
"model plus a published data share", which answers ST-03's BENT label. The selection caveat is Scally's own: ILS is
rarer near genes, so local N_e varies. That cuts toward variance across the genome, not toward an empty pipe.
"""
# POST HOC (2026-12-12, after the registered run 50338d7 was seen: band OTHER, P1/P3/P4 miss). Diagnosis: the
# registered run sampled haploid genomes (ploidy=1), whose pair coalescence rate in msprime is 1/N, while the
# registered analytic formula and the N_HC labels use the diploid rate 1/(2N). Simulated values match
# (2/3) exp(-dT/N) (e.g. 29.69% vs 29.95% at N 2e5). Flag --diploid reruns the same arms with ploidy=2 samples (one
# genome drawn per species), so the labels mean diploid N_HC as registered. Labelled post hoc; it does not re-score
# the registered predictions. Output a20_ancestral_pipe_diploid.json.
import json
import math
import os
import sys

import msprime
import numpy as np

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "raw")
G = 25.0
L = 10_000_000
RREC = 1e-8


PLOIDY = 2 if "--diploid" in sys.argv else 1


def run(N_HC, t_hc_y, t_hcg_y, seed, N_HCG=1e5):
    t1, t2 = t_hc_y / G, t_hcg_y / G
    d = msprime.Demography()
    d.add_population(name="H", initial_size=1e4)
    d.add_population(name="C", initial_size=1e4)
    d.add_population(name="G", initial_size=2e4)
    d.add_population(name="HC", initial_size=N_HC)
    d.add_population(name="HCG", initial_size=N_HCG)
    d.add_population_split(time=t1, derived=["H", "C"], ancestral="HC")
    d.add_population_split(time=t2, derived=["HC", "G"], ancestral="HCG")
    ts = msprime.sim_ancestry(samples={"H": 1, "C": 1, "G": 1}, ploidy=PLOIDY, demography=d, sequence_length=L,
                              recombination_rate=RREC, random_seed=seed)
    h, c, g = (0, 2, 4) if PLOIDY == 2 else (0, 1, 2)
    ils = 0.0
    for tr in ts.trees():
        t_hc = tr.time(tr.mrca(h, c))
        t_hg = tr.time(tr.mrca(h, g))
        t_cg = tr.time(tr.mrca(c, g))
        if not (t_hc < t_hg and t_hc < t_cg):
            ils += tr.span
    return ils / L, ts.num_trees, (t2 - t1)


def main():
    arms = [("FULL-5.7e4", 5.7e4, 6e6, 10e6), ("FULL-1.0e5", 1.0e5, 6e6, 10e6), ("FULL-1.32e5", 1.32e5, 6e6, 10e6),
            ("FULL-2.0e5", 2.0e5, 6e6, 10e6), ("EMPTY", 100.0, 6e6, 10e6), ("SHORT", 1.0e5, 6e6, 7e6)]
    out = {}
    print(f"msprime {msprime.__version__}; L {L}; r {RREC}; g {G} y")
    for ai, (name, N, a, b) in enumerate(arms):
        vals, trees = [], []
        for rep in range(3):
            f, nt, dt = run(N, a, b, 20261212 + 100 * ai + rep)
            vals.append(f)
            trees.append(nt)
        ana = (2 / 3) * math.exp(-dt / (2 * N))
        out[name] = dict(N_HC=N, sim=float(np.mean(vals)), reps=vals, analytic=ana, trees=trees)
        print(f"{name:12s} N_HC {N:9.3g}  dT {dt:8.0f} gens  ILS sim {np.mean(vals)*100:6.2f}% "
              f"(reps {', '.join('%.2f' % (v * 100) for v in vals)})  analytic {ana*100:6.2f}%  trees {trees}")
    full = [out[k]["sim"] for k in out if k.startswith("FULL")]
    p1 = all(abs(out[k]["sim"] - out[k]["analytic"]) <= 0.02 for k in out if k.startswith("FULL"))
    p2 = out["EMPTY"]["sim"] < 0.01
    p3 = min(full) <= 0.30 <= max(full) and 0.30 - out["EMPTY"]["sim"] > 0.25
    p4 = abs(out["FULL-1.32e5"]["sim"] - 0.30) <= 0.08
    band = "FULL-band" if (p3 and p2) else ("EMPTY-band" if 0.30 < 0.05 else "OTHER")
    print(f"FULL range {min(full)*100:.2f}-{max(full)*100:.2f}%; published 30%; EMPTY {out['EMPTY']['sim']*100:.3f}%")
    print("PREDICTIONS: P1=%s P2=%s P3=%s P4=%s" % tuple("hit" if x else "miss" for x in (p1, p2, p3, p4)))
    print("BAND:", band)
    json.dump(dict(arms=out, P=dict(P1=p1, P2=p2, P3=p3, P4=p4), band=band), open(os.path.join(RAW, "a20_ancestral_pipe%s.json" % ("_diploid" if PLOIDY == 2 else "")), "w"),
              indent=1)


if __name__ == "__main__":
    main()
