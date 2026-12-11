---
id: A5d
title: "Hypermutators: a 100x mutation rate gives only 8.5x–17x faster fixation, so fixation is not bottlenecked by mutation supply"
side: day
branch: A
parent: A5
edges: [{type: attacks, target: A5b}]
load_bearing: false
sourcing: firsthand
status: reviewed
verdicts:
  internal: non-sequitur
  fidelity: accurate   # R4 X1 rule rev 2 (was n/a): rule F (uncited/unretrievable input) or S/U; see R4-X1-rescore.md
  external: "contested"   # sublinear confirmed for asexual; not for free recombination in F2's tested regime
---

## Statement (verbatim)
> Supermutation does not scale linearly with mutation rate. It cannot, because fixation is not bottlenecked by mutation supply. It is bottlenecked by the dynamics of sweeps:

Source: [MITTENS 3.0, Zenodo 23003785](https://zenodo.org/records/23003785) (key Z23003785), 2026-09-28 (modified 2026-10-04), p.8 (s5.1). The headline result is "a 100-fold increase in mutation rate produces only an approximately 8.5-fold increase in fixation throughput by clone-pair analysis at 50K (from 893 gen/fix to 104.7 gen/fix), or a 17-fold increase by metagenomics at 60K (from 1,322 gen/fix to 78 gen/fix)".


RH tag (2026-10-10 pass): dialectic (stated as a checkable claim or derivation; no rhetorical device scored).
## Formal statement
response f = G_f(non-mutator)/G_f(mutator): 893/104.7 = 8.53 (clone-pair); 1,322/78 = 16.95 (metagenomic); 1,322/105 = 12.6 (the 105 used in s7.3). Exponent a = ln f/ln 100 = 0.47 (clone-pair), 0.61 (metagenomic). `derived:` (python3 -I) a < 1 (sublinear) is supported by the paper's own table; a = 0 (no dependence on supply) is not: f > 8 for 100x supply. Also: Ara-2 (−906) is a failure mode (A2c); the mutator average row ("Average (all 7)": 477.6 fixations, 104.7 gen/fix) includes it.
A related s5.3 table shows mutator advantage rising from 7.6x at 10K to ~20x at 40–50K and 16.9x at 60K (non-mutator: 794 → 1,322).

## Assumptions
- Stated: sweep dynamics, clonal interference, and finite carrying capacity of the selective environment bottleneck fixation; "More mutations … produce more competition between mutations, most of which cancel each other out."
- Implicit: the mutator populations' response (asexual, deleterious load) generalises to the response of a recombining genome to a 94,000x supply increase.

## Responses
- Against: the response is positive and large (8.5x–17x); "not bottlenecked by mutation supply" does not follow from a positive sublinear response. A2h: the paper's s6.4 supermutator arithmetic contains a tenfold slip. Recombination (A5f) is a mechanism by which supply-limited and interference-limited regimes differ.
- In support: the KITTENS author flags linear scaling as an illustration (RE-09), consistent with sublinearity; Day's s6 argues a mutator allele in a sexual organism cannot hitchhike with its beneficial products.
- Weaknesses in the responses: the critics (A5b) do not use Day's exponent; Day does not apply his own exponent to a 94,000x supply difference (which gives 206–1,136x, A5b), so the data are consistent with both a large and a small gap.

## Primary literature
| Cited work | What it actually says (quote) | Fidelity |
|---|---|---|
| Tenaillon et al. 2016 | "six populations (…) had 96.5% of the point mutations, having evolved hypermutable phenotypes" | verified |

## Pre-registered prediction
Pre-registered in A (A-sim): measured exponent a of fixation rate versus supply in a simulated asexual vs recombining population.
- Under Day: a ≈ 0.5 in both; supply-limited regime never reached.
- Under critics: a → 1 in the recombining case at low supply, falling below 1 only at high supply.

## Check
Arithmetic audit (python3 -I, scratch). Review: pending.

R4 A-sim (research/checks/results/R4-F2-A.md): sublinear response confirmed for an asexual genome (simulated 100x supply gives 2.9-4.8x, a = 0.23-0.34, more sublinear than Day's 0.47-0.61; the model lacks a DFE, so the exponent comparison is qualitative). Day's mechanism (sweep dynamics) is right for linked loci; for unlinked loci F2 gives a = 1.00 in its tested range. Credit to Day: sublinearity is real. Review: `research/checks/REVIEW.md` (review #4, 2026-10-08)

R4 X1 (research/checks/results/R4-X1-rescore.md; rule research/checks/results/R4-X1-verdict-rule.md rev 2; review #12, 2026-10-09): under the single both-sides rule this node is non-sequitur / accurate. N2d: 'not bottlenecked' is stronger than a sublinear positive response (a = 0.47-0.61); Tenaillon 96.5% verified Charitable reading tried: tried 'not solely supply-limited' (would hold): the quoted conclusion is 'not bottlenecked'; kept.

R4 F8e (research/checks/results/R4-F8e.md; review #103, 2026-12-11; registered f8e_m505_dfe.py 33f744e, post hoc relative to F8a, whose own write-up is in progress): in the audit's model (N = 1000, s_max 0.1, exponential beneficial DFE, 36.8 M recombining line) the decisive exponent a is 0.966 / 0.868 / 0.719 at DFE mean 0.003 / 0.01 / 0.03 (bands A-C / A-M / A-M); the DFE mean is an unsourced audit input, so F8a's M-505 band is conditional on it (Block R R-SENS-003). Day side: his 8-17x band is reached with a 1.5 M map at mean 0.03 (11.5x), and the cell matched to his scaled selection (mean 0.01, N s = 10) is A-M. Critic side: the critic band is reached only at mean 0.003, which has more drift than Day's case; the direction (smaller effects, less sublinear) is not attributed to recombination (clonal controls show about 70% of it). No human value of a is settled. **No verdict field moves** (registration s5).

R4 F8a (research/checks/results/R4-F8a.md; review #104, 2026-12-11; registered f8a_m505_m604.py 2e902fa, fix pass c76ee7f; the pre-registration rests on local-only worktree commits, R4-F8a ruling 3): M-505 transfer leg (with the F8e qualifier). On a 36.8 M recombining line with an exponential beneficial DFE (mean 0.01, N = 1000, s_max 0.1), 100x supply gives a = 0.875 +- 0.012 (56x), band A-M; 0.968 (86x) on the lower-supply pair. The band is conditional on the unsourced DFE mean (R4-F8e Block R, R-SENS-003): A-C at mean 0.003, A-M at 0.01 and 0.03. Day side: sublinearity holds in every pair (a < 1 everywhere), as E7#q3 says qualitatively; on a single 1.5 M group the high-supply pair gives 19.1x, near his 17x. Critic side: the 36.8 M line gives the highest a of the three modes, consistent with sublinearity depending on linkage; DAY-505 (8.5-17x on the human map) missed, and so did CRIT-505 (a >= 0.90, upper 2 SE bound 0.898). No human value of a is settled; the LTEE numbers (E5/E6) are a data question. **No verdict field moves**; M-505 stays blocked on owner data (Good 2017).

## Simulator variables implied
- Fixation rate vs supply curve for asexual vs recombining populations (output of A-sim).
