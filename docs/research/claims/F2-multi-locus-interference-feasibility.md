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
  external: "contested"   # reading-dependent; neither reading sets the field (owner D-71, 2026-12-12, MA-33: record both, neither); Readings table below. R4 F8f Arm S (soft selection, N = 1e4; review #118; ruling check #119): on one 36.8 M line every family (s = 0.003, 0.01, 0.03 and the exponential DFE) gives S-C under reading (a) n_mid and under (b) n_seg: no collapse to half the independent-sites throughput (R_int < 0.5, the audit's F2 l.32 falsifier, not Day's) in any window; lowest R_int - 2 SE 0.645. The Day band was reached in-run on the 1.5 M control (R_int 0.419 at n_mid 323), so under (a) the test could fail; under (b) the critic band was observed but the Day band was not shown reachable in-run (MA-32), so the (b) move is comment-only. Reading (a) would license a move toward `contradicted` for the 230-cap leg at this scope (R1: the crossing sits at 12.8-20.4x 230); reading (b) licenses none; the two RD criteria pick different readings, so under D-71 the value is not moved. Interference is real and grows with load and s: R_int 0.65-0.99 in the (a) window, below 0.5 only between n_mid 2939 and 4692; N 1000 to 1e4 lowers it by 0.7-3.3% (Day-ward, null inside the window). Arm L (hard selection, N 1000): MAP L-N toward `contradicted`, low severity, held; LOC and S61 comment-only; under (b) the count support favours Day (count at the cap C-in at all four R, 95-283; n_seg* 296-302 at N 1e4; S61 within 3x; the one N 1e4 MAP pair d = +1), from the cost of selection (branch H), not the throughput mechanism F2#q1 names. The CRIT-S hit is the audit's construction (B66), not Good et al. 2017's; AR-17b727 is a relay (rule U). Earlier (R4 F8a, N = 1000, superseded in scope by the above): S-C under (a), S-U leaning critic under (b); value unchanged; no collapse to 272 active loci with free recombination (soft) or below ln R/D (hard); R4 GAP-04: W&B asymptotes R/4-R/2 = 8.75-19 per generation at R = 35-38 M bound the interference leg for adaptive shares below ~13-27% (loss <= 4.3% at K_a <= 1e5, <= 31% at 1e6); Day's all-fixations requirement is 3.3-9x above the asymptotes, inside W&B's simulated range only at a beneficial supply of order 1% to several hundred % of all mutations; hard selection with linkage untested; tight linkage supports Day
verdict_scope:
  external: "Scope: R4 F8a (review #104) + F8f Arm S (N 1e4, s 0.003/0.01/0.03 and exponential DFE, one 36.8 M line, soft, haploid) + F8f Arm L (hard selection, N 1000; N 1e4 addendum post hoc, unscored); reading (a) S-C at both N, both bands reached in-run; reading (b) S-C, Day band not shown reachable in-run; neither reading sets the field (owner D-71); value held `contested`; diploidy, epistasis, other DFEs untested"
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

Readings (R4 F8a, extended by R4 F8f; rule RD): F2#q1 ("the 'active zone' of intermediate-frequency alleles ... approximately 230 simultaneous sweeps", inner quote marks single) is read two ways.

| reading | soft arm, N 1000 (F8a) | soft arm, N 1e4 (F8f Arm S) | hard selection (F8a, F8f Arm L) | licenses |
|---|---|---|---|---|
| (a) count of intermediate-frequency loci, n_mid (the quote's own words) | S-C (no cap near 230) | S-C in every family; SUM-C; both bands reached in-run (proposed move 1, not applied) | F8a H-U (no hard cell reaches n_mid 230; max 168); Arm L count under (a) 39-121 at the cap | a move toward `contradicted` for the 230-cap leg, at scope (R1 >1000%) |
| (b) count of open segregating loci, n_open / n_seg | S-U, leaning critic (n_seg 761-15,623, no S1 cell in 230-690) | S-C in every family; critic band observed, Day band not shown reachable in-run (MA-32; review K1, D1): move 2 comment-only | F8a H-C mechanically (R_int pinned to 1, not a test of the cap); Arm L count at the cap C-in at all four R (95-283), n_seg* 296-302 at N 1e4 (comment-only, low severity) | no move; count support under (b) favours Day, via the cost of selection (branch H) |
| (d) count cap (n_mid linear in supply) | not tested | CC-C, low severity (proposed move 3, not applied) | not tested | a low-severity move toward `contradicted`, not applied |
| hard selection, linkage reading (Arm L) | n/a | n/a | MAP L-N toward `contradicted`, low severity, held (Arm L ruling D1); LOC and S61 comment-only | none applied |

Field: held `contested` (reading-dependent). (a) and (b) disagree, so under owner decision D-71 (2026-12-12, MA-33, "Record both, neither") neither sets the field. The earlier "in the field" marker on (a) (F8a C-1) is withdrawn; F8a C-1 is re-checked at the next pass over this claim. Open item: a registered reading-(b) Day-band control at N 1e4 (n_seg in [230, 690]) could bring (a) and (b) into agreement.

R4 F8f (research/checks/results/R4-F8f-S.md, fix pass ff52527; R4-F8f-L.md, ce46d2b; review #118 and D-54 ruling check #119, 2026-12-12; registered f8f_m604_scale_load.py c2a8853): Arm S, soft selection at N = 1e4 on one 36.8 M line, gives S-C in every family under both count readings, with the Day band reached in-run on the 1.5 M control (R_int 0.419 at n_mid 323) and the critic band on the free-recombination control (0.902). **Day side:** interference is real on the human-length map and grows with load and s (R_int 0.983 to 0.412 over n_mid 69 to 4692; 0.653 at s 0.03); N 1e4 lowers R_int by 0.7-3.3% (5.5% on the 1.5 M control), Day-ward though not material under R1; the Day band exists on a short map; under (b) the Arm L count support favours him (count at the cap C-in at all four R; S61 within 3x; hard-selection cap of order 230 exists, from the cost of selection). R_int < 0.5 is the audit's F2 l.32 falsifier, not Day's. **Critic side:** the audit's own falsifier is met at the N closest to human; reading (b), S-U at N 1000, is S-C at N 1e4; no count cap; no plateau in absolute throughput (post hoc). **Both:** the CRIT-S hit is the audit's construction (B66), not Good et al. 2017's (AR-17b727 is a relay, rule U). **No verdict field moves** (D-71: neither reading sets the field).



## Simulator variables implied
- number of loci
- recombination rate
- soft vs hard selection
- selection coefficient distribution
- U_b
