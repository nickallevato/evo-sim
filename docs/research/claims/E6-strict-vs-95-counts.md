---
id: E6
title: "LTEE whole-population fixations are 5,496 by a strict lineage-aware definition against 8,679 by the naive ≥95% first-crossing rule; the later data paper says fixation events and intervals are not well-defined"
side: day
branch: E
parent: A2
edges: [{type: revises, target: A2}]  # supersedes the Z23003785 (2026-09-28) figure of 1,322 gen/fix, which the later paper does not restate
load_bearing: true  # Changes G_f for MITTENS: 1,322 (≥95% snapshot, Z23003785) to about 1,587 (strict non-mutator, derived). If the strict counts are right, the headline LTEE rate used in the shortfall slows by ~20%.
sourcing: firsthand
status: reviewed   # reviews #19, #23 (VERIFY-operator-1, 2026-11-01)
verdicts:
  internal: holds
  fidelity: accurate   # R4 E6-external (band A under S2, registration s8; REVIEW-R4-E6-external-combined 59d9efa; fix pass 156c1dc, 9dde4b2; review #112); was unverifiable; scoped, see verdict_scope; not reading-dependent
  external: supported   # R4 E6-clone (band A under all 8 readings, r = 0.9879, registration 492e13b, raw 8329485, write-up 77af0bd, fix pass a4e80eb; REVIEW-R4-E6-clone-combined 9466d9e; review #113); was pending; scoped to the minor-clone test, see verdict_scope; not reading-dependent (the K0 sensitivity is an evidence variant, lead ruling 99121b5, not a reading of a quoted statement)
verdict_scope:
  fidelity: "Scope: the final-state per-population strict and within-lineage counts of Table 1 (Z23105291) and N5 = 189 (so 1,587 gen/fix), re-derived from Good 2017's haplotype state files, all 12 populations exact (S2 = 5,496; W = 7,166). In the registered run 9 of 12 populations (4,561 strict) came from the haplotype files Day cites and Ara+2, Ara+4, Ara-3 (935, 17.0%) from Good's well-mixed calls as a stand-in; a post hoc run on their haplotype files gives the same counts. Not tested: the dating rule (first generation of the final contiguous run), the clone-genome validation (4,025 of 4,119, p.4), the naive 8,679, the event and interval section, and per-mutation identities. Update 2026-12-11 (lead, no value change): the clone validation listed above as untested has since been tested for the external field (review #113, R4-E6-clone.md); Day's 4,025/4,119 reproduces within 2 only under a post hoc per-mutation reading excluding the Ara+1/Ara+3 promotions (registered readings do not)."
  external: "Scope: whole-population calls fixed by 50,000 present in both 50,000 clones at rate r [0.9879]; the whole-population vs single-lineage distinction confirmed by a minor-lineage clone in the D-eligible populations only [m6, p6, m2]; in the others it rests on Good's model (C7); calls after 50,000, the 8,679, and the dating rule not tested. Post hoc: presence at 50,000 was largely implied by pooled frequencies (98.4% of calls at pooled f >= 0.9 at 50,000), so the discriminating evidence is the minor-clone test in Ara-6, Ara+6 and Ara-2 (1,720 of 4,788 calls, 35.9%); the Ara+1/Ara+3 promotions are present in both major clones, but their promotion (minor extinction) is not tested by the clones; post hoc evidence sensitivity: the minor clones of Ara-2 and Ara+6 have no reads in 20-40 kb blocks (13 of 94 and 12 of 1,599 `WP50` sites), possibly deletions; counting those sites as absent gives Ara-2 y = 77/94 = 0.819 and band B in 2 of 8 readings (U1-K0, U2-K0); this is not a reading of a quoted statement, so the value stays at the registered A."
---

## Statement (verbatim)
> "By this strict definition the twelve populations contain 5,496 whole-population fixations across 723,000 population-generations. A naive rule that counts the first time a mutation's pooled frequency reaches 95% — the method of most quick analyses, including an earlier draft of our own — returns 8,679."

Source: [Fixation in the LTEE](https://zenodo.org/records/23105291), Z23105291, 2026-10-02, Abstract (Q56, Q57).

> "The 37% difference is almost entirely composed of within-lineage sweeps: mutations fixed within one of two coexisting lineages, which read as ≥95% of pooled sequencing reads without ever being carried by the whole population."

Source: Z23105291, Abstract.

> "In a second section we show that the number of fixation events and the interval between them are not well-defined quantities in this system: because sweeps overlap and nest under clonal interference, every reasonable rule for grouping fixations into events yields a different count (a 2–3× range)."

Source: Z23105291, Abstract.

> "The average across all five non-mutator populations at 60,000 generations is 45.4 fixations, yielding a cumulative rate of 1,322 generations per fixation."

Source: [MITTENS 3.0](https://zenodo.org/records/23003785), Z23003785, 2026-09-28 (modified 2026-10-04), §4.1, p.6 (Q58). This is the superseded figure; the later paper does not restate 1,322.


RH tag (2026-10-10 pass): dialectic (stated as a checkable claim or derivation; no rhetorical device scored).
## Formal statement
Counting rules: (i) strict whole-population: the authors' lineage-aware haplotype state 2 at the final time point (plus major-branch fixations in Ara+1 and Ara+3 dated from minor-branch extinction); (ii) naive first-crossing: first sample with pooled frequency ≥95%, no depth filter, no confirmation; (iii) Z23003785's snapshot count of mutations at ≥95% at each 10K timepoint.

Table 1 (Z23105291), strict / within-lineage / first-crossing by population: Ara+2 66/0/66; Ara+4 73/0/80; Ara+5 14/105/63; Ara-5 9/173/96; Ara-6 27/107/59 (non-mutators); Ara+1 98/50/115; Ara+3 1,572/447/1,838; Ara+6 1,601/1,756/2,594; Ara-1 268/1,692/621; Ara-2 94/1,816/1,094; Ara-3 796/0/820; Ara-4 878/1,020/1,233. Totals 5,496 / 7,166 / 8,679; "inflation removed" 3,183.

derived (R2 recompute, python3):
- Column sums: strict 5,496; within-lineage 7,166; first-crossing 8,679; difference 3,183; generation sum 723,000 (all hold).
- (8,679 - 5,496)/8,679 = 36.7% (the paper's "37% difference" is the share of the naive count removed). Relative to the strict count the naive rule overcounts by 8,679/5,496 - 1 = 57.9%. The parameters.yaml / ledger wording "the ≥95% rule inflates counts 37%" is therefore the share removed, not the inflation (note for the ledger; not changed here).
- Non-mutators (5): strict total 189, mean 37.8, 60,000/37.8 = 1,587 gen/fix (parameters.yaml `ltee.gens_per_fixation.day_23105291_strict_nonmutator`; holds); first-crossing total 364, mean 72.8, 60,000/72.8 = 824; Z23003785 snapshot: mean 45.4, 1,322. Three rules, three rates: 824, 1,322, 1,587 gen/fix.
- Z23105291's own cross-check rule differs from Z23003785's: it "is known to miss genuine whole-population fixations whose pooled frequency dips below 95% after fixing" (in Ara-3 it misses 111 of 796).
- Mutators (7): strict total 5,307 over 424,500 population-generations = 0.0125 per generation; non-mutators 189 over 298,500 = 0.000633; ratio 19.7 (E7).
- whole_pop_fixations_lineage_aware in `parameters.yaml` (5,496 over 723,000) is verified to the Table 1 sums.

## Assumptions
- Stated: state 2 is "the authors' lineage-aware inference that every cell carries the mutation, not a direct per-cell observation"; validated against clone genomes ("present in sequenced clones in 98% of checkable cases").
- Implicit: that Good et al.'s state calls are right (the Good SI was not retrieved by the repo; fidelity ledger: "unverified"); that the 12 populations at unequal endpoints (57,500-63,500) can be summed ("not strictly on a common footing", Z23105291).

## Responses
- Against: none yet (this is Day's own correction). Mansfield/Hancock-type critics would note the paper concedes the G_f measurement problem.
- In support: the critics' point E5 (Ara-2, Ara+5) is consistent with the corrected counts.
- Weaknesses in the responses: no outside review of Z23105291.

## Primary literature
| Cited work | What it actually says (quote) | Fidelity |
|---|---|---|
| Good 2017 | "This striking separation of timescales between inter- and intra-clade fixations cannot be explained by clonal interference" | consistent with the data paper's separation of whole-population fixations from within-lineage sweeps; the ≥95% rule itself not in the main text (ledger) |

## Pre-registered prediction
- Under the claimant's model (Z23105291): strict whole-population counts total 5,496; mutator/non-mutator ratio is sublinear (about 20x for a ~100x rate; E7).
- Under the opposing model (Z23003785's ≥95% snapshot): 1,322 gen/fix.
- Result that would change a verdict: re-derivation of the strict counts from the Good 2017 repository files (not available in the repo's raw set) that reproduces Table 1 exactly (then fidelity: accurate), or fails (then the strict count is not reproducible).

## Check
Script: none yet (spec: `research/checks/e6_ltee_counts.py`, planned; read `LTEE-metagenomic` data_files, apply state 2 and ≥95% rules, compare with Table 1). · Result: not run (the Table 1 sums above are arithmetic on the paper's own table) · Review: pending

R4 E5/E6 (research/checks/results/R4-E5E6.md; review #19, 2026-10-09): Table 1 sums and all derived figures reproduce from the raw text. Non-mutator G_f is 1,322 (snapshot), 824 (first crossing), 1,587 (strict, +20.1% on 1,322) and 523 (strict plus within-lineage); a 3.04x spread, which bears out the abstract's own statement that counts are rule-dependent. No Good 2017 files in the repo, so the state calls are not re-derived (fidelity stays unverifiable; external pending). Verdicts unchanged.

R4 F8e (research/checks/results/R4-F8e.md; review #103, 2026-12-11; registered f8e_m505_dfe.py 33f744e, post hoc relative to F8a): in the audit's model (N = 1000, s_max 0.1, exponential beneficial DFE, 36.8 M recombining line) the decisive exponent a is 0.966 / 0.868 / 0.719 at DFE mean 0.003 / 0.01 / 0.03 (bands A-C / A-M / A-M); the DFE mean is an unsourced audit input, so F8a's M-505 band is conditional on it (Block R R-SENS-003). Day side: his 8-17x band is reached with a 1.5 M map at mean 0.03 (11.5x), and the cell matched to his scaled selection (mean 0.01, N s = 10) is A-M. Critic side: the critic band is reached only at mean 0.003, which has more drift than Day's case; the direction (smaller effects, less sublinear) is not attributed to recombination (clonal controls show about 70% of it). No human value of a is settled. **No verdict field moves** (registration s5).

R4 F8a (research/checks/results/R4-F8a.md; review #104, 2026-12-11; registered f8a_m505_m604.py 2e902fa, fix pass c76ee7f; the pre-registration rests on local-only worktree commits, R4-F8a ruling 3): M-505, with the F8e qualifier. On a 36.8 M recombining line with an exponential beneficial DFE (mean 0.01, N = 1000, s_max 0.1), 100x supply gives a = 0.875 +- 0.012 (56x), band A-M; 0.968 (86x) on the lower-supply pair. The band is conditional on the unsourced DFE mean (R4-F8e Block R, R-SENS-003): A-C at mean 0.003, A-M at 0.01 and 0.03. Day side: sublinearity holds in every pair (a < 1 everywhere), as E7#q3 says qualitatively; on a single 1.5 M group the high-supply pair gives 19.1x, near his 17x. Critic side: the 36.8 M line gives the highest a of the three modes, consistent with sublinearity depending on linkage; DAY-505 (8.5-17x on the human map) missed, and so did CRIT-505 (a >= 0.90, upper 2 SE bound 0.898). No human value of a is settled; the LTEE numbers (E5/E6) are a data question. **No verdict field moves**; M-505 stays blocked on owner data (Good 2017).

R4 E6-external (research/checks/results/R4-E6-external.md; review #112, combined, D-40, REVIEW-R4-E6-external-combined 59d9efa; registration e6_strict_count.py 208d6d4, run 77aa933, fix pass 156c1dc and 9dde4b2 with post hoc e6_strict_posthoc.py; 2026-12-11): fidelity `unverifiable` -> `accurate`, scoped (see `verdict_scope`; not reading-dependent); external stays `pending`. Band A under S2 (registration s8): all 12 populations exact, strict 5,496, within-lineage 7,166, N5 = 189, 1,587 gen/fix; V0-V3 pass. Day side: the count reproduces exactly from Good 2017's calls (Q350, Q351, Q355), his PASS counts (34,118) and endpoints (723,000) match, his two extinction dates match Good's fminor series, and the Ara+1/Ara+3 addition follows a rule he published (Q353) and runs against his own thesis. Critic side: the 1,022 major-branch mutations added in Ara+1 and Ara+3 and the 1% extinction cut are Day's own rule (a 2.5% cut would also bring in Ara-2: S2 6,371, +15.9%, reviewer's post hoc), and G_f remains rule-dependent (824 / 1,322 / 1,587 / 523); reproducing 1,587 does not settle which rate MITTENS needs; 5,496 is the output of Good's model, as Day concedes (Q352), so external stays `pending`. The audit's critic band (C or D) missed. The audit's own errors: it recorded the Z23105291 text as "not held" when it had been held since 2026-10-07, and L6 fetched two of the three files per population, which cost about two months. No fidelity claim beyond the scope above.

R4 E6-clone (research/checks/results/R4-E6-clone.md; review #113, combined, D-40, REVIEW-R4-E6-clone-combined 9466d9e; registration e6_clone_validation.py 492e13b, raw 8329485, write-up 77af0bd, fix pass a4e80eb, lead rulings 99121b5; 2026-12-11): external `pending` -> `supported`, scoped to the minor-clone test (see `verdict_scope.external`; not reading-dependent); fidelity stays `accurate`, scoped. Band A under all 8 registered readings (r = 0.9879 primary, D hi). Day side: the strict whole-population calls are present in the per-cell clone genomes at 96.4-99.6% across readings; minor clones sit exactly where he said (m6, p6, m2); the excluded major-only sweeps are essentially absent from them (3.85% / 0.00% / 1.18% against his 3/0/1%); his N = 4,119 and 4,027 confirmed (against 4,025) reproduce within 2 on a post hoc per-mutation reading without the Ara+1/Ara+3 promotions (reviewer PH-1); the two-row swap is a label slip with the calls true (R1 immaterial). Critic side: his figures are not reproduced under the 8 registered readings (F-C, closest +14.1% on N); the reproducing set leaves out the 669 promotions without saying so; presence at 50,000 was largely implied by pooled frequencies (98.4%), so the discriminating evidence is the minor-clone test, available in 3 of 9 structured populations; the minor clones of Ara-2 and Ara+6 have 20-40 kb zero-read blocks (Ara-2 y 0.819, band B in 2 of 8 readings under the K0 sensitivity); "not concentrated in any population" (C5) is not borne out for Ara-4 (34 of 92, P = 0.0016). G_f stays rule-dependent. Not tested: calls after 50,000, the 8,679, the dating rule. The audit's own misses are recorded: the fidelity predictions (D1, PA2, PA3), K2c and K2c+, the grid's missing status dimension (DS-1), no real-data reachability pre-check.

## Simulator variables implied
Counting rule, endpoints per population, lineage structure, mutator classification.
