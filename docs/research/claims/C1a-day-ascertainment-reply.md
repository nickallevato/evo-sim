---
id: C1a
title: "Day: panel ascertainment bias would favor detecting recent fixations, not obscure them"
side: day
branch: C
parent: C1
edges: [{type: attacks, target: C1}, {type: supports, target: C6}]
load_bearing: false  # Only defends the aDNA leg (C, C6); ROOT stands or falls without it.
sourcing: firsthand
status: reviewed
verdicts:
  internal: "holds"   # for the 10-90% bands (1.2-3.4x enrichment)
  fidelity: n/a
  external: "contested"   # R4 L5 (integrated 2026-10-13; no value change): sign not tested by L5 (no unascertained random-SNP comparator was computed); the panel does not hide strong sweeps. Wrong sign for >=90% bands and same-population discovery; immaterial to the ~0 headline; not tested by R4 C1c/C1d, which concern the near-fixation 21-statistic
---

## Statement (verbatim)
> "The 1240k panel was designed to capture polymorphisms informative for ancient DNA studies. This could bias toward alleles that are polymorphic in modern Europeans—but such bias would favor detecting recent fixations, not obscure them. The absence of recent fixations despite this bias strengthens our conclusion."

Source: [The Recalibration of the Molecular Clock: Ancient DNA Falsifies the Constant-Rate Hypothesis](https://zenodo.org/records/18525185), Z18525185, 2026-02-08, §9.4 "Ascertainment bias in the SNP panel" (¶261 of the odt text extraction). This is the only place in the Day corpus where ascertainment is addressed; Z23046531 (Sep 2026) does not mention it.


RH tag (2026-10-10 pass): dialectic (stated as a checkable claim or derivation; no rhetorical device scored).
## Formal statement
Claim: let P = panel; if P is enriched for sites polymorphic in modern Europeans, then P is enriched for sites with intermediate modern frequency, which are the only sites from which a completion to fixation can be observed. So an ascertainment effect increases the expected number of observed completions, and an observed count of ~0 is conservative.

The reply asserts a sign without a calculation. It is silent on (a) substitutions of new mutations (C1 point 1) and (b) the Haak 2015 design (discovery in Yoruba and San heterozygotes rather than Europeans).

## Assumptions
- Stated: the panel is biased "toward alleles that are polymorphic in modern Europeans".
- Implicit: that ascertainment tracks European modern polymorphism (Haak 2015 says Yoruba/San discovery); that expected completions rise monotonically with modern intermediate frequency (completions also need a rare allele to have been at intermediate frequency 7,000 y ago, an independent condition).

## Responses
- Against: C1 (the repo's point 1 is not addressed by this reply).
- In support: none outside Day.
- Weaknesses in the responses: no simulation in Z18525185; the claim is a plausibility argument.

## Primary literature
| Cited work | What it actually says (quote) | Fidelity |
|---|---|---|
| none cited in §9.4 | n/a | n/a |

## Pre-registered prediction
- Under the claimant's model: ascertained-panel neutral expectation of 50-90% completions is higher than for a random site sample.
- Under the opposing model: the expectation is unchanged or lower; new-mutation substitutions on the panel are ~0.
- Result that would change a verdict: the C1 simulation. If ascertained-panel completions from intermediate starts exceed the unascertained rate (even if both are ~0 in absolute terms), C1a's sign is correct for that class; verdict on C1 point 2 then moves toward C1a.

## Check
R4 L5 (research/checks/results/R4-L5.md; integrated 2026-10-13): comment only. L5 does not test the sign Day asserts here; an earlier draft credited it ("240 to 670 times") by comparing a known polymorphism with a random base pair, and that credit is withdrawn. What L5 shows is that the panel does not hide strong sweeps (swept site on the panel in 8.8% to 24.7% of standing completions). Open: the random-SNP comparator.

R4 C1 (research/checks/results/R4-B3b-C1.md): sign is right for the 10-90% start bands Day's headline uses (African discovery enriches them 1.2-3.4x): credit to Day. It is wrong for the >=90% bands (suppressed 5-30x), where most true completions occur, and for a same-population design (D1: 0). The effect on the headline is immaterial because the expectation there is ~0 either way. Review: `research/checks/REVIEW.md` (review #4, 2026-10-08)
Earlier note: Script: shared with C1 (`research/checks/c1_ascertainment_sim.py`, planned). · Result: not run · Review: pending

## Simulator variables implied
Ascertainment rule (discovery ancestry and size), start-frequency spectrum of panel sites.

<!-- reading-dependent: row (iv) of the Readings table below takes `pending` under both readings of "such bias" (R4 L5-C1a; lead rulings L1, D1). The verdict fields above do not move: external stays `contested`. -->

### Readings (rule RD; R4 L5, R4 L5-C1a)
| Reading | Comparator, statistic | Result | Status |
|---|---|---|---|
| (i) "not obscure", absolute (governing for that clause, L-R8) | not computed here (L5) | | L5: supported |
| (ii) random base pairs | rho x 252.4 | 54.9 to 182.5 at s >= 0.05 | cross-check, moves nothing |
| (iii) whole-genome data | not computed here (L5) | | L5: wrong sign |
| **(iv), Rd-1, R, S\* = B10; reading (a) of "such bias", generic ascertainment bias** | D2 vs R | CRITIC, SENSITIVE, V-iw FAIL | `pending` |
| (iv), Rd-1, R, Z50 (post hoc) | D2 vs R, Z50 | formula: DOWN at s <= 0.05, UP hard 0.1; two-point bracket: UP at s >= 0.05 | descriptive |
| (iv), Rd-2, D_EU; reading (b) of "such bias", Day's own wording and its grammatical referent ("alleles that are polymorphic in modern Europeans") | D_EU vs R | MIXED: UP at s = 0.03 (both modes), FLAT hard 0.05 and 0.1, MIXED standing 0.05, DOWN standing 0.1 | `pending` under this reading too |

Row (iv) note: "Registered band CRITIC, SENSITIVE; V-iw failed; the registration licenses no move." rho < 1 in every formula-based Rd-1 variant at s >= 0.03 (main, (a) to (d); maximum 0.926); SENSITIVE comes through magnitude thresholds ((a), (d)) and the Day-favourable two-point bracket ((e)); comparator not validated. Post hoc: on Z50 under the two-point bracket the sign is Day's at s >= 0.05 (rho 1.84 to 2.60 on v66/Z50; labels not computed). The registered mapping would have been CRITIC -> "(iv) contradicted" and MIXED -> "(iv) contested"; neither applies, because both stops (SENSITIVE, V-iw FAIL) block any move. The `pending` value is the lead's ruling L1 (the earlier "not settled" is not in the verdict vocabulary).

R4 L5-C1a (research/checks/results/R4-L5-C1a.md; review #102, `REVIEW-R4-L5-C1a-combined.md`, fix pass 0f017db, 2026-12-11): the random-SNP comparator that L5 left open ("Open: the random-SNP comparator" above), registered `l5_c1a_randsnp.py` (1c6e983). **No C1a verdict field moves** (external stays `contested`; C1 stays `supported`). Critic side: on the governing comparison (D2 against a random SNP panel R, statistic B10) all six informative (s, mode) points are DOWN, rho 0.21 to 0.72 at s >= 0.03 (hard s = 0.03 is near 0: median 3.6e-7, range 0-0.033) with every 95% upper limit below 1, and the mechanism is the spectrum shift (the panel under-weights the low-frequency sites that carry most B10 events), not the post-split dropping that C1 point 1 names. Day side: the band is reported SENSITIVE (D3, the SFS-tail and the two-point brackets give MIXED); validation V-iw failed (the importance-weighted D2 missed L5's own D2 in all four standing s = 0.05 cells), so the comparator is not validated; on Z50, the statistic of Day's paper, the panel gives more events than R in hard mode at s = 0.1 and, under the two-point bracket, at every s >= 0.05 (post hoc, labels not computed); and under Rd-2, the bias exactly as Day words it, the band is MIXED with UP at s = 0.03 in both modes (rho 1.35 to 1.54). The sensitivity set was tilted against a CRITIC band (K2, methods ledger). Because V-iw failed, the sign is not settled.
