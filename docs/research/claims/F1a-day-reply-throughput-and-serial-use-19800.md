---
id: F1a
title: "Day: LTEE G_f is a throughput measurement; yet the Q&A divides by a latency-derived 19,800 \"generations per fixation\""
side: day
branch: F
parent: F1
edges: [{type: attacks, target: F1}, {type: depends-on, target: F3}]
load_bearing: true  # decides whether the serial reading is a straw man or Day's own usage
sourcing: firsthand
status: reviewed  # reviews #20, #24; fix pass 4971d70 (F1a-operator-1, 2026-11-26)
verdicts:
  internal: non-sequitur
  # weak probe (D-55): BENT per severe-testing ST-03 (docs/research/criticality/severe-testing-2026-10-12.md); severe probe pending: B37
  fidelity: n/a
  external: contested   # SCOPED, LEANING CONTRADICTED (R4 F1a-external, research/checks/results/R4-F1a-external.md, section 3; integrated 2026-12-11, lead ruling 8dbc76e, D-54 check = fresh reviewer's recommendation, review #110): for K_a read as the per-generation count of adaptive (any effect size), coding-only substitutions on the human lineage since the CHLCA, on model-inferred alpha, against Day's 19,800-divisor cap (reading R-cap: cap 3T/19,807 = 38.17 at T = 252,000). Same value and lean as A2e external (ef15e68): Uricchio 2019 lower 95% HPD (alpha 0.096) gives 1,065 on N2 (11,090), 27.9x the cap (band C), stepped down one by L3's registered combination rule (asymptotic MK, P -0.0200 [-0.0743, 48.9101], band B5). Composite route labelled POST HOC (the criterion foresaw one governing row; the two rejected single-row proposals P-1 -> `contested` no lean, P-2 -> `contradicted` are recorded in the write-up as second rankings). "Comparison fails too" is NOT carried (band C only). R-cmp (comparison with the LTEE): contested, leaning contradicted, the same as A2e. Very low certainty (M0); a reproduction (every input read before the criterion, A-R7); rests on the same WEAK probe as A2e (D-55; A12). Band D (`supported`) is not reachable on held material (needs a new source). Moves from `pending`; fidelity and internal untouched.
verdict_scope:
  external: "contested, leaning contradicted, for the per-generation any-effect-size, coding-only adaptive count on the human lineage against the 19,800-divisor cap (R-cap; K2): bias-corrected relays clear the cap 3T/19,807 = 38.17 by 27.9x (Uricchio lower HPD on N2; 6.1x at the narrowest stacked sensitivity, T = 325,000), the audit's own aMK (L3) puts the point below it (band B5); composite route post hoc; very-low certainty (M0), a reproduction"
---

## Weak probe (D-55)

2026-12-11. Owner D-55 (answers O-17): "Keep + 'weak probe' note (Recommended)". Values do not change. F1a internal `non-sequitur`. The deciding probe is F1a (row 33 of the pass): both sides' registered models predict the same counts, no outcome could change the verdict, and the `non-sequitur` rests on a reading of Day's text. B37 adds readers who have not seen the audit's reading. Label: BENT per ST-03 (docs/research/criticality/severe-testing-2026-10-12.md, section 6). A severe probe is pending: B37 (ROADMAP). Until it runs, read this field as resting on a BENT probe, which leans to the critics' side.

## Statement (verbatim)
> The MITTENS calculation does not assume sequential fixation. The LTEE rate of 1,322 gen/fix is a total throughput measurement

Source: [Day, "The Education of a Population Geneticist" (blog)](https://voxday.net/2026/10/01/the-education-of-a-population-geneticist/), 2026-10-01, ¶17 of extracted text

> The Probability Zero derivation at s = 0.001 does compute a per-fixation time, but dividing total generations by per-fixation time to get maximum achievable fixations is not an assumption of sequential processing. It is also a throughput calculation

Source: [Day, "The Education of a Population Geneticist" (blog)](https://voxday.net/2026/10/01/the-education-of-a-population-geneticist/), 2026-10-01, ¶18 of extracted text

> N_e = 10,000 (standard effective population constant) T = 22 years (generation, Gurven & Kaplan 2007) L = 51 years (lifespan based on Coale-Demeny-West life tables) s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per fixation

Source: [Day, "Probability Zero Q&A" (blog page)](https://voxday.net/2026/01/19/probability-zero-qa/), 2026-01-19 (page updated 2026-02-14 per blog), ¶5 (the formula is not printed in the Q&A)

> It probably won’t escape your attention that 19,800 > 1,600. So using the 1,600 generations rate was extremely generous to the Modern Synthesis model.

Source: [Day, "Probability Zero Q&A" (blog page)](https://voxday.net/2026/01/19/probability-zero-qa/), 2026-01-19 (page updated 2026-02-14 per blog), ¶6

> The six-fixation figure (now seven at updated parameters) comes from the beneficial fixation time at s = 0.001, not from neutral drift.

Source: [Day, "The Education of a Population Geneticist" (blog)](https://voxday.net/2026/10/01/the-education-of-a-population-geneticist/), 2026-10-01, ¶24 of extracted text


RH tag (2026-10-10 pass): dialectic (stated as a checkable claim or derivation; no rhetorical device scored).
## Formal statement
**Arithmetic audit (derived, python3 -I):** (2/0.001) × ln(2 × 10,000) = 2000 × 9.9035 = 19,807 ✓ (19,800). This is a *latency* (deterministic sweep time of one allele, F3). The Q&A calls it "generations per fixation", i.e. G_f = 19,807, a throughput of 1/19,807 = 5.05×10⁻⁵ per generation — the serial reading.
Day confirms in the Education post that the six-fixations-over-9-My figure (Mansfield quotes it) comes from this latency (quote 3). Reconstruction (derived; Day does not print the inputs): 9×10⁶ y / 32.5 y × 0.45 / 19,807 = 6.3; and 146,250 / 19,807 = 7.4 ("now seven at updated parameters"). Neither contains a parallel-width factor, so the figure is window × d ÷ latency. Other readings of the same divisor: 252,000/19,807 = 12.7; 252,000 × 0.45/19,807 = 5.7.
The Education post (quote 2) describes the division as a throughput calculation "adjusted for parallelism" but does not identify a width factor in the six/seven figure. The 2026-02-14 post: the human rate "works out to 19,800" (and 40,787 with corrections).
Z18167588 (Bernoulli) §7.8 multiplies by a parallel width instead: (300,000/440) × 230 = 157,000, where 440 ≈ (2/0.01) ln 9 = 439 is a latency and 230 is a number of simultaneous sweeps (not derived; the paper says it works backward from the constraint). That paper is branch G.
(Note: Z18441321 uses "19,800 effective generations" for a different quantity, 23,000 × 0.86; the coincidence of numbers is not related.)

## Assumptions
- Stated: G_f from the LTEE is parallelism-adjusted; the human value (19,800) is computed from consensus numbers.
- Implicit: The 19,800 figure is a per-allele sweep time at s = 0.001, Nₑ = 10⁴ and is equated with a spacing between fixations; realistic sweeps in parallel require a width factor (Bernoulli paper: 230).

## Responses
- Against: "The time it takes for one allele to get fixed is not important, it is the time BETWEEN successive fixations that is important." ([Mansfield (@brianmansfield6912), YouTube comments under Examining Origins video jDxFtCOGZ3A](https://www.youtube.com/watch?v=jDxFtCOGZ3A), comments retrieved 2026-10-07, Mansfield); RESULTS F1 (spacing 3 vs latency 847).
- In support: Camestros concedes the LTEE number is an average (CA-10 in the harvest): "He is correct that when he calculated the number it was an average."
- Weaknesses in the responses: Mansfield and Hancock (GG-01, tied to Duffy's 180-interval slide) read F_max as serial; the Education post disowns that, while also confirming that the six/seven-fixation figure and the Q&A 19,800 come from a latency. Neither side has shown whether interference (F2) makes the effective width near 1.

## Primary literature
| Cited work | What it actually says (quote) | Fidelity |
|---|---|---|
| Zeng 2021 | see F3a | verified-misread (ledger) |
| Good 2017 | "We find that the trajectories in Fig. 1 are inconsistent with a "periodic selection" model in which individual driver mutations fix in a sequence of discrete selective sweeps." | verified (ledger): the LTEE shows overlapping sweeps, i.e. parallelism in the measured G_f |

## Pre-registered prediction
No simulation check applies to this claim. The arithmetic audit was computed in this extraction pass, so the statements below are not pre-registered predictions; they state what each side's model implies.
- Under the claimant's model: LTEE G_f = 1,322 already contains parallelism; 19,800 shows humans are slower than E. coli.
- Under the opposing model: A latency of 19,807 generations is not a spacing; realistic parallel width (hundreds) puts the human spacing well below 19,807 (F1, F2).
- Result that would change a verdict: F2 (interference) with human-like parameters; or Day stating that 19,800 enters no count.

## Check
Script: none (arithmetic computed with python3 -I). Related: `research/checks/f1_throughput.py`.

R4 F1b (research/checks/results/R4-F1b.md; review #16, 2026-10-09): supports the first half (a throughput count already includes parallelism; direct measurement shows overlap), but does not clear the non-sequitur: dividing by a latency-derived 19,800 as if it were an inter-fixation time is not tested by F1b. [The sentence on independent re-review #24 moved to the R4 F1a paragraph below at F1a-external integration, 2026-12-11.] Verdicts unchanged.

R4 F1a (research/checks/results/R4-F1a.md; review #20, 2026-10-09): at Day's 4Ns = 40 (scaled) and a window of 7 latencies, fixations are 7.1, 71.9 and 702 at supply 1x, 10x and 100x the serial rate; the serial reading (7) is right only at the boundary supply, and the count is set by supply, not by the 19,800-type latency. ~~Supports the first half~~ (throughput contains parallelism) [Fix pass 4971d70, 2026-11-26: "is consistent with"; the run is an engine consistency check (count predictions fixed by construction through U_b), not independent evidence]; the non-sequitur (dividing by a latency as a spacing) stands; interference and human supply untested. Independent re-review #24 (I-MAJOR-1: near-circular design) answered in fix pass 4971d70, 2026-11-26; the k = 100 dispersion 1.53 stays unexplained. Verdicts unchanged at that time.

R4 F1a-external (research/checks/results/R4-F1a-external.md; criterion a1ea792, class `reproduction`; fix pass 88315b8; review #110, 0 BLOCKER / 1 MAJOR / 8 MINOR / 5 NOTE; integrated 2026-12-11): **`external` `pending` -> `contested`, leaning contradicted (scoped as K2, R-cap); certainty very low.** The field is A2e's value on the same rows against the same cap; the route (Uricchio row -> band C, stepped down one by L3's rule) is post hoc, ruled by the lead after the review found both single-row proposals dropped a row A2e names. *For Day:* the audit's own estimator (L3) puts the human adaptive count at or below zero, which is why the field is not `contradicted`; the qualifier "comparison fails too" is not carried (its thinnest margin is 1.22x at the narrowest stacked sensitivity); under R-cap, the most defensible reading of quotes 2, 3 and 5, a count below the cap never contradicts it; Gaya-Vidal's 0.2% gives 22.2 (N2) and 37.9 (exact sum Dn 18,936), both below the cap, though a null set aside (FI 1.00); the 72%-weakly-adaptive bullet was dropped as unsupported (review C-4); band D is not reachable on held material and the criterion's expectations E-A, E-D and E-C all missed. *For critics:* every bias-corrected estimate held (Uricchio HPD, non-VIP, Boyko lower CL at either share) sits 6.1x to 27.9x above the cap, so band C fails only if at least 83.6% of the thinnest row is model artefact; the governing count is 83.7x Day's stated 12.72 (R1 by analogy only); the interference route that could make the width near 1 is closed on held results (criterion section 0). Quote ids Q346 (quote 1), Q347 (quote 2), Q44 (quote 3), Q348 (quote 4), Q349 (quote 5). Internal `non-sequitur` and fidelity `n/a` unchanged; B37 and A12 probes open.

## Simulator variables implied
- G_f as latency or as spacing (explicit toggle)
- parallel width
