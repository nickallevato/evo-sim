---
id: F2
title: "Feasibility of pipelining: multi-locus sweeps under linkage, interference and cost (proposed check)"
side: day
branch: F
parent: F
edges: [{type: depends-on, target: F1}, {type: depends-on, target: F1a}]
load_bearing: true  # Day's strongest remaining form of the throughput argument rests on parallel width being capped at ~230 or by cost
sourcing: firsthand
status: reviewed
verdicts:
  internal: "holds"   # interference exists (clonal R_int 0.09-0.65); W&B 2012 Eq. 7 agrees with F2 at 1.5 M within ~6-10% (R4 GAP-04)
  fidelity: n/a
  external: "contested"   # reading-dependent: R4 F8a (review #104) soft arm S-C under reading (a) n_mid, S-U leaning critic under reading (b) n_seg (Readings table below); value unchanged; no collapse to 272 active loci with free recombination (soft) or below ln R/D (hard); R4 GAP-04: W&B asymptotes R/4-R/2 = 8.75-19 per generation at R = 35-38 M bound the interference leg for adaptive shares below ~13-27% (loss <= 4.3% at K_a <= 1e5, <= 31% at 1e6); Day's all-fixations requirement is 3.3-9x above the asymptotes, inside W&B's simulated range only at a beneficial supply of order 1% to several hundred % of all mutations; hard selection with linkage untested; tight linkage supports Day
verdict_scope:
  external: "Scope: R4 F8a (review #104) soft arm only, N = 1000, s = 0.01, one 36.8 M line; reading (a), n_mid, the quote's own words, gives S-C; reading (b), n_seg, gives S-U leaning critic; the hard arm is H-U (not a test of the cap); N = 1e4, other DFEs and epistasis untested; value unchanged"
---

## Statement (verbatim)
> the "active zone" of intermediate-frequency alleles imposes a hard limit on pipeline capacity of approximately 230 simultaneous sweeps.

Source: [Z18167588, The Bernoulli Barrier (Day & Athos)](https://zenodo.org/records/18167588), Zenodo 2026-01-04 (record modified 2026-01-07), ¶6 of extracted text. abstract

> molecular evolution continues to be characterized by signatures of rapid adaptation, with multiple beneficial variants simultaneously competing for dominance in each population

Source: [Good et al. 2017, The dynamics of molecular evolution over 60,000 generations, Nature 551:45-50](https://pmc.ncbi.nlm.nih.gov/articles/PMC5788700/), 2017, Abstract


RH tag (2026-10-10 pass): dialectic (stated as a checkable claim or derivation; no rhetorical device scored).
## Formal statement
Claim: the number of simultaneous sweeps is bounded (230 in Z18167588; obtained by working backward from the constraint, no derivation shown) or capped by the cost of selection (branch H); critics: independent loci pipeline freely (F1). Good 2017 shows overlapping sweeps in the LTEE.
**Proposed check F2 (not yet run; pre-registered here):** forward Wright–Fisher with L loci, Poisson beneficial-mutation supply U_b per genome per generation, selection coefficient s, soft selection (fixed N), recombination r ∈ {0.5 (free), 0.01, 0 (asexual)}; N ∈ {1,000, 10,000}; s ∈ {0.001, 0.01}; U_b ∈ {0.001, 0.01, 0.1}. Report R = (observed substitutions/generation)/(2N·U_b·u(s)), and the time-averaged number of sweeping loci n_sw.
- Predictions: (a) r = 0.5, U_b = 0.01, N = 1000, s = 0.01: R ≈ 1 (RESULTS F1: 0.3972 vs 0.3960). (b) r = 0, and N·U_b·s large: R < 1 (clonal interference), with n_sw bounded by ≈ the number of segregating beneficial lineages. (c) With realistic human values (N ≈ 10⁴, s ≈ 0.001–0.01, U_b per genome from a stated DFE) R is the quantity that tests Day's ~230 cap and the cost-of-selection cap; no prediction is pre-registered for the cap itself because its derivation is not in the corpus.
- Would change the verdict: R ≥ 0.5 at human-like parameters falsifies a binding cap of order 230 for the neutral-plus-beneficial count; R ≪ 0.5 with r = 0.5 and soft selection would support Day.

## Assumptions
- Stated: Day: parallel width limited to ~230 sweeps.
- Implicit: Hard selection (cost) applies (H); linkage as in asexuals for the LTEE, but humans recombine.

## Responses
- Against: Camestros / Myers / Hancock (serial reading; no numbers on the cap).
- In support: Good 2017 (LTEE interference).
- Weaknesses in the responses: The LTEE is asexual and largely nonrecombining (Reddit RE-07, A5), so LTEE interference does not transfer to humans without the check.

## Primary literature
| Cited work | What it actually says (quote) | Fidelity |
|---|---|---|
| Good 2017 | "This striking separation of timescales between inter- and intra-clade fixations cannot be explained by clonal interference" | verified (ledger) |

## Pre-registered prediction
Written **before** the check runs.
- Under the claimant's model: Parallel width is capped.
- Under the opposing model: Parallel width in free-recombination populations is limited only by cost/variance, not by interference.
- Result that would change a verdict: See Formal statement.

## Check
R4 F2 (`f2_multilocus.py` seed 4242 with crc32-derived seeds, `f2_fwdpy11.py`; research/checks/results/R4-F2-A.md) and H2 (`h2_hard_selection_multilocus.py`; research/checks/results/R4-H2-hard.md). Soft selection, N = 1000, s = 0.01: clonal R_int falls 0.645 -> 0.088 as 2N*U_b goes 0.1 -> 32; a 0.1 M map gives 0.204; one 1.5 M linkage group 0.572 at 208 active loci; free recombination 0.975 +/- 0.005 at 272 active loci, linear in supply; fwdpy11 agrees. Day's cap (R < 0.5 by ~230 loci) is not reproduced for r = 1/2 in the tested regime. Hard selection (H2, free recombination, imposed demand): rate = demand until total log-load exceeds ln R; ~255 open loci persist at R >= 10, ~90 at R = 2. Untested: human-scale active loci (~1e4-1e5 by Little's law), hard selection combined with linkage, N = 1e4, DFE. Credit to Day: interference is real under tight linkage. Review: `research/checks/REVIEW.md` (review #4, 2026-10-08)
Earlier note: Script: proposed `research/checks/f2_multilocus.py` (not yet written) · Result: none. Queued in REVIEW.md.

R4 GAP-04 (research/checks/results/R4-GAPS-04-07-02.md): Weissman & Barton 2012 (PLoS Genet 8:e1002740) Eq. 7 agrees with the F2 grid at 1.5 M within ~6-10% (fitted c = 1.79 +/- 0.03 vs 2; c = 2 formally excluded at n = 4) and Eq. 1 with the free cells within 1.4 SE; the form fails at 0.1 M (R/s = 10). At human R = 35-38 M the analytic asymptotes are R/4 (exponential DFE) to R/2 = 8.75-19 per generation; simulations reach ~3R only at baseline density 1e3. Crossing adaptive share: 13-14% (R/4), 25-27% (R/2) of 17.5M. Interference costs <= 4.3% for K_a <= 1e5 and 17-31% at 1e6 (fixed supply). The 'human-scale untested' caveat is partly bounded (interference leg only); hard selection with linkage untested; the H2-hard cap (1,200-8,700 per lineage) is exceeded for K_a >= 1e4. Review: `research/checks/REVIEW.md` (review #6, 2026-10-08).

R4 F8a (research/checks/results/R4-F8a.md; review #104, 2026-12-11; registered f8a_m505_m604.py 2e902fa, fix pass c76ee7f; the pre-registration rests on local-only worktree commits, R4-F8a ruling 3): soft arm, N = 1000, s = 0.01, one 36.8 M line (human-length map, the registration's Day-favourable linkage simplification): R_int 0.943 at n_mid 267 and 0.900 at 526, so no throughput cap near 230 intermediate-frequency loci; R_int falls with load and crosses 0.5 only between n_mid 3006 and 4791 (13-21x Day's 230; above n_mid 1282, more than 5.5x, under an exponential DFE with mean 0.01). Band S-C. Day side: interference does bind on the human map at high load (R_int 0.426 at n_mid 4791), and on a single 1.5 M group R_int is 0.443 at n_mid 338, inside his window, if the whole beneficial supply sat on that one group; a hard-selection load cap near 230 exists at R about 5.65 (ln R / 0.0075, the cost of selection, not interference). Critic side: the audit's own falsifier (R >= 0.5 at human-like parameters) is met at N = 1000; the 'parallelism with interference' picture is what the soft arm shows. Hard arm H-U (not a test of the 230 cap; its R_int is pinned to 1 by the engine's bookkeeping, so the Day band was reachable only through extinction; it gives neither side credit): the only permitted wording is 'under reading (b), at R >= 10, linkage on a human-length map did not change persistence or load'. **No verdict field moves**; the lead declined to move the 230-cap statement toward `contradicted` (N = 1e4, other DFEs and epistasis untested).

Readings (R4 F8a, rule RD): F2#q1 ("the 'active zone' of intermediate-frequency alleles ... approximately 230 simultaneous sweeps", inner quote marks single) is read two ways.

| reading | soft arm | hard arm |
|---|---|---|
| (a) count of intermediate-frequency loci, n_mid (the quote's own words); **in the field** | S-C (no cap near 230) | H-U (no hard cell reaches n_mid 230; max 168) |
| (b) count of open segregating loci, n_open / n_seg | S-U, leaning critic (n_seg 761-15,623, no S1 cell in 230-690) | H-C mechanically, but R_int pinned to 1: not a test of the cap |

R4 F8f Arm L: see R4-F8f-L.md; F8f F2/Gc decision pending Arm S.

## Simulator variables implied
- number of loci
- recombination rate
- soft vs hard selection
- selection coefficient distribution
- U_b
