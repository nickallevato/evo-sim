---
id: A4c
title: "Duffy (presenting Day): at 80% selection efficiency the fixation time is about 25 generations"
side: ally
branch: A
parent: A4
edges: [{type: depends-on, target: A4}]
load_bearing: false
sourcing: secondhand
status: extracted
verdicts:
  internal: pending
  fidelity: unverifiable
  external: pending
---

## Statement (verbatim)
> the actual fixation time in a population where selection operates at 80% efficiency will take approximately 25 generations.

Source: [Gutsick Gibbon, Will Duffy livestream, Human Evolution #2](https://www.youtube.com/live/6jXiwrcC5PQ), 2026-09-22, t=00:25:11 (DU-01; auto-caption). Duffy presenting Day's overlapping-generations claim; Day's own statement of it was not located.


RH tag (2026-10-10 pass): dialectic (stated as a checkable claim or derivation; no rhetorical device scored).
## Formal statement
Unclear what "25 generations" refers to; the units are not stated in the quote. Day's 2019 Gariépy follow-up has a related statement: "This rate reduced the average fixed mutation propagation time from 1,600 to 15.7 generations" (GA-02, [Whopping the floor](https://voxday.net/2019/02/11/whopping-the-floor/), 2019-02-11, ¶10; Day's minimum-viable-population model). `derived:` 1,600/15.7 = 101.9; 1,600/25 = 64. Neither reconciles with d = 0.45 (1,600 x 0.45 = 720).

## Assumptions
- Stated: selection efficiency of 80%.
- Implicit: efficiency is related to d or to the Bio-Cycle correction.

## Responses
- Against: none in corpus.
- In support: none in corpus.
- Weaknesses: secondhand; no Day equation harvested; Duffy states in Q&A that he is "not a mathematician" (DU-04).

## Primary literature
| (none cited in the claim) | n/a | n/a |

## Pre-registered prediction
No prediction: claim not formalised.

## Check
No script.

## Simulator variables implied
- None until a formulation is sourced.

<!-- reading-dependent: A4c's slide ("selection operates at 80% efficiency", a factor on s) takes the hazard-scale reading as field reading (R4 F8c, D3/K5; review D3, accepted in the fix pass, briefs/F8c-fix-pass.md; the lead ruling there covers only the evo005 sentence), per-generation s recorded beside it. No verdict field moves. -->

### Readings (rule RD; R4 F8c)
| Statement | Reading | Cell(s) | Band | "/ d" needed? | Note |
|---|---|---|---|---|---|
| evo005 sentence (M-105) | **per-generation s (field reading, K1)** | V3 x3 | C | no; "/ d" moves the stated 18,310 by 20.0% | slip S-F8c-1; under R1's 25% |
| evo005 sentence (M-105) | hazard-scale s (recorded beside it) | V1 2Ns 3 (Day's case) | C | partly; the factor belongs on s (d x s); "/ d" on the time overstates by 16.0% | slip S-F8c-2 |
| A4c (Duffy's "80% efficiency" slide) | **hazard-scale s (field reading, D3)** | V1 2Ns 30, 300 | ND-consistent | factor 1.22-1.24 against 1.27 | "approximately right under the hazard reading, by extrapolation from non-discriminating cells"; rule U keeps A4c internal unscored |
| A4c (Duffy's slide) | per-generation s (recorded beside it) | V3 x3 | C | no; about 20 generations | descriptive |

R4 F8c (research/checks/results/R4-F8c.md; review #101, `REVIEW-R4-F8c-combined.md`, fix pass 5aef84f, 2026-12-11): age-structured haploid Wright-Fisher on the Siler e0 = 32 table (registered `f8c_m105_overlap_sweep.py`, bd1ff93). **No A4c verdict field moves** (internal `pending`, fidelity `unverifiable`, external `pending`): on Day's stated 0.80 dropping "/ d" moves his 18,310 by 20.0% (21.1% at the audit's d 0.789), under R1's 25% (registered ceiling 25.0% on the corrected base, not more than 25%). Day side: overlap does slow fixation in every hazard cell (rho_obs 1.09-1.24); the hazard-to-generation conversion s_gen = 0.7783 s is his d acting on s to within 1.4%, and Ne scaling alone misses all three hazard cells (5.5-29.6 SE); at strong selection the strong-selection cells are non-discriminating by construction, his factor is within 2-4% of rho_obs, and Duffy's "about 25 generations" is approximately right under the hazard reading, by extrapolation. Critic side: Hancock's GG-18 (scale Ne for overlap) is the whole account for a per-generation s (4/4 discriminating cells in band C, within 0.2-1.5 SE; the Day-side band D missed by 20-40 SE), and under the per-generation reading, which Day's own derivation of s from Tataru's N_e s over N_e makes the most defensible for the evo005 sentence, "/ d" double counts; costs to the critics: GG-18 alone does not predict the hazard arm, A4f's "no equivalent term in population genetics" sits poorly with the d x s result, and the neutral half (40,000 to 50,000) is measured at 1.0224 with a same-model Ne caveat. Day's own case at 2Ns = 3 is overstated by 16% under the hazard reading. Slip entries S-F8c-1, S-F8c-2. Post hoc pointer only: Day's 14,648 is the deterministic sweep time; the 2Ns = 3 conditional diffusion time is 28,898 (M-103 / M-601, no move here).
