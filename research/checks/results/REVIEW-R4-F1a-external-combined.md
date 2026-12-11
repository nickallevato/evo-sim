# Combined review: R4 F1a-external (D-40)

**Reviewed:** `research/checks/results/R4-F1a-external.md` (240169a) against the criterion `R4-F1a-external-criterion.md` (a1ea792, `reproduction`, A-R7), the A2e claim file as integrated (ef15e68, D-56: field l.14, Readings l.82, integration paragraph l.89), `R4-A2e-alpha.md` (Boyko/Uricchio/GV rows), `R4-L3.md` and `l3_amk.py` l.200-224 (combination rule), the F1a claim file and gap row F1a. Brief: `research/checks/briefs/F1a-external-review.md` (53e6cd9). Reviewer: one fresh reviewer, no part in the work. Skills: review-correctness (section A), review-steelman, Day side (B) and critic side (C), in one file (D-40). Every number below marked *post hoc* is the reviewer's own arithmetic (one local `python3 -I -c`, under a second).

## A. Correctness

### A.0 Recompute (all match)

Run integrity: there was no run. The criterion a1ea792 (2026-11-26) predates the write-up 240169a (2026-12-11), and the criterion file has no later commit. All inputs were held before registration, so the class is `reproduction`, as the write-up says.

| Quantity | Write-up | Recomputed |
|---|---|---|
| K_D, K_C at 252,000 | 38.17, 190.62 | 38.168, 190.620 |
| at 325,000 | 49.23, 245.84 | 49.225, 245.840 |
| at 257,143 | 38.95, 194.51 | 38.947, 194.511 |
| alpha at K_D (N2; Dn; N2 at 325k) | 0.344%, 0.134%, 0.444% | 0.3442%, 0.1336%, 0.4439% |
| Uricchio P / L / U on N2 | 1,497 / 1,065 / 1,885 | 1,497.2 / 1,064.6 / 1,885.3 |
| L3 P / L / U / bootstrap U on N2 | -222 / -824 / 542,413 / 1,021 | -221.8 / -824.0 / 542,413 / 1,021.4 |
| non-VIP, aMK, unsourced cut, strong-only, GV (N2) | 998, 843, 798, 455, 22.2 | 998.1, 842.8, 798.5, 454.7, 22.2 |
| Boyko lower CL x 22,180 x 50% / 25% | 599 / 299 | 598.9 / 299.4 |
| Ratios: 1,065/K_D, 1,065/K_C, 1,065/K_D(325k), 1,065/K_C(325k), 299/K_C(325k), 299/K_D | 27.9, 5.59, 21.6, 4.33, 1.22, 7.8 | 27.90, 5.59, 21.64, 4.33, 1.216, 7.83 |
| On Dn: L3 P, L, U, bootstrap; Uricchio L | -571, -2,122, 1,397,117, 2,631; 2,742 | same |
| R1: 1,065 / 12.72 | 84x | 83.7x |

Bands recomputed from K4: Uricchio L > K_D at both T, so C, and L ≥ K_C, so "comparison fails too". L3 P ≤ K_D ≤ U with either upper bound, so M2. The strong-only row has P > K_D ≥ L = 0, so M1, outside K2. Every sensitivity row is C at both T. X is not reached. No held U is below K_D, so D is not reachable. **No wrong numbers.**

### A.1 Findings

**MAJOR-1. The P-1 / P-2 dichotomy misdescribes A2e's basis. Each proposal drops a row that A2e names, which is the second ranking section 2 forbids.**
Evidence: the A2e field (l.14) is "Set by L3's registered combination rule ... applied to the value the D-21 chain yields (A-R5 `contradicted`)". A-R5's value comes from the Uricchio lower-HPD row. So **neither row sets A2e's value alone.** L3's own licensed value is B5 `contested` with no lean (`l3_amk.py` l.207). A2e's value is that value stepped down from the Uricchio row's `contradicted`. "L3 sets the value, Uricchio carries the lean" (write-up section 3) is therefore inexact, and so is P-1's label "the row that sets A2e's value".

Three consequences, each checkable:
- (a) **R-cmp disagrees with A2e under both proposals.** R-cmp (count against K_C = 190.6) is the same comparison as A2e's formal statement (count against the flip 190.6), on the same rows and the same N2. P-1 would report R-cmp as "not contradicted" (K4, row M2), and P-2 as "contradicted". A2e's integrated value for that identical comparison is `contested, leaning contradicted`. Either proposal therefore re-ranks A2e's evidence inside F1a's own Readings table.
- (b) **P-1 breaks monotonicity.** F1a's R-cap edge K_D = 38.17 is lower than A2e's 190.6. On identical count evidence, F1a's cap is easier to contradict than A2e's flip. A bare P-1 (`contested` with no lean) would give F1a a verdict more favourable to Day than A2e's on a weaker threshold. P-2 respects monotonicity but discards L3, which A2e explicitly used to refuse `contradicted`.
- (c) **The registered text points to the composite.** When two scorings disagree, the criterion's only registered rule is the robustness rule: "the move row is the more central band (C → M1, D → M2)". Section 3 also says "The F1a outcome therefore follows the owner's O-17 choice for A2e". Applying L3's step-down to F1a's C, as A2e did to A-R5, gives band M1's registered label, `contested (lean contradicted)`. The write-up's "not licensed" third label is the only one of the three that equals A2e's integrated value and does no re-ranking.

Recommendation, for the lead to rule: take the value **`contested`**, scoped as K2, R-cap. This value is common to P-1 and the composite. Store **"leaning contradicted"** in the comment, exactly as A2e stores its lean. Report R-cmp as A2e's value (`contested, leaning contradicted`). Label the route **post hoc: an unregistered composite rule (the criterion did not foresee a two-row basis), ruled by the lead**. Do not carry "comparison fails too", which belongs to band C only. P-2 is defensible on monotonicity alone but needs a ruling that sets L3 aside, which is outside F1a's remit. RD does not decide the question. RD governs readings of the quoted statement, which K3 fixed as R-cap. Applying it by analogy to choose an evidence row would pick the row with the best verdict for the speaker, which is the selection RD rules out.
Fix: in section 3, add P-3 (the composite) with the reasoning in (a)-(c). Replace "the row that sets A2e's value" with "L3's own licensed band (B5, no lean)". Keep P-1 and P-2 as alternatives.

**MINOR-2. E-A "could not miss" is not right, and section 4 has no composite column.** E-A was conditional on the basis being *either* the fix-pass row *or* L3. The integrated basis is a third thing that the expectation did not foresee. Under the composite, E-A, E-D ("M2 or D") and E-C ("C") all miss. Fix: add a composite column to section 4 and reword the E-A line as "conditional on a single-row basis; the actual basis was neither (miss under P-3)".

**MINOR-3. The source of the Gayà-Vidal "29-49" is imprecise.** It is 0.002 x N1's rounded range 14,678-24,463 (R4-A2e-alpha l.14, l.21), not "other denominators" in general. *Post hoc:* on GV's exact human-branch Dn 18,936 (A2e-alpha l.80) it is 37.9, which is below K_D 38.17. On N2 it is 22.2, and on Dn 28,565 it is 57.1. So the criterion's "straddles K_D" is true only across the rounded N1 range. Fix: say so in sections 2 and 9. The row stays set aside (A-R4, a null).

**MINOR-4. The wording of L3's upper bound is off.** The write-up says 542,413 is "more than T". The binding bound is alpha ≤ 1, that is, K_a ≤ N2 = 11,090. Capping U there, or using the bootstrap 1,021, leaves M2 unchanged. Fix: one clause.

**MINOR-5. R1 is applied outside its domain.** R1 classifies slips in an author's own derivation. Day's 252,000 / 19,807 = 12.7 is correct arithmetic; F1a internal is a `non-sequitur` on the serial reading. "Material, not a slip" (section 6) therefore treats an external disagreement as a correction of Day's source. Fix: report the governing row's count against Day's stated count (83.7x under C; under L3's point, no difference that moves a cap). State that R1 is applied by analogy and that the external band already encodes materiality through the 3x band. Under the composite, this record follows the lean row (material) with the value's qualifier.

**NOTE-6.** MA-32 is correctly recorded and was stated at criterion time. It is structural, not only a matter of what is held. D needs alpha_U < 0.344% on N2, while the narrowest held human interval (L3 bootstrap) spans about 17 points of alpha. Count data can contradict a cap but can hardly ever support one at this precision. The asymmetry lies partly in what the claim is (a cap near zero) and partly in the band design.

**NOTE-7.** The `python3 -I -c` line in section 6 is described but not recorded verbatim. `PREREG-STATUS.md` has no F1a-external row yet. That is integration work (the gap row says "file as `reproduction`").

## B. Day-side steelman

The strongest case for Day, followed by what the evidence costs him.

**D-1 (folded into MAJOR-1; not counted again). P-2 discards the audit's own estimator.** L3 is the only pre-registered estimate on this question that the audit computed itself. Its point (-222 on N2) is below K_D at both T, and A2e declined `contradicted` because of it. Taking P-2 would let F1a reach `contradicted` on a Uricchio row that A2e itself was not allowed to rest a `contradicted` on. That is a second ranking against Day. Day's case is at its strongest against P-2.

**D-2 MINOR. The critic bullet overstates HM7.** "Its point is not evidence of a low count, because aMK is documented to underestimate" goes too far. HM7 says aMK *tends* low, which makes a low point weak evidence, not no evidence. `l3_amk.py` l.209-212 states the asymmetry as a cap on how far L3 can move the field, not as a reason to give L3 zero weight. Fix: "is weak evidence of a low count (HM7)".

**D-3 NOTE. Gayà-Vidal on the governing denominator.** The only human-branch-polarised MK estimate gives 22.2 on N2 and 37.9 on its own exact Dn (*post hoc*). Both are below K_D. The criterion's "straddles" understated this. It remains a null that is set aside (FI 1.00), so it moves no band. It does deserve the one-line credit the write-up half gives it.

**D-4 NOTE. Credit is placed with due prominence.** Quote 1 is undisputed and not banded. R-cap is the most defensible reading, and under it a count below the cap never contradicts it. The 3x band is generous. Day's best band on held material is M2, and it was registered in advance as reachable. The certainty is very low: all model-inferred, two data sets, one model family, a WEAK probe. Day's G_f comparator is itself HMM-inferred (A-R8). The write-up states all of this. The 72%-weakly-adaptive bullet is not sound credit (see C-4).

**What it costs Day.** Every bias-corrected row is above the cap by 7.8x (299) to 27.9x (1,065) at 252,000 generations, and by 6.1x to 21.6x at 325,000. For band C to fail at the lower HPD, 96.4% of Uricchio's count, or 87.3% of the compounded Boyko row, would have to be model artefact (*post hoc*). The most Day can reach is `contested`.

## C. Critic-side steelman

**C-1 (folded into MAJOR-1; not counted again). A bare P-1 hedges more than the like-for-like result.** A2e, tested against the harder edge (190.6), carries "leaning contradicted". F1a, tested against 38.17 on the same rows, would carry no lean under P-1. The write-up's "descriptive note" under P-1 is not a field comment. If P-1 is taken, the lean must be in the stored comment, as A2e's is.

**C-2 MINOR. The governing margin is not stated as an artefact share.** A2e's field carries "survives only if at least 82% ... is model artefact". The F1a equivalent is stronger and is missing: *post hoc*, 1 - 38.17/1,065 = 96.4% (95.4% at 325,000), and 87.3% (83.6%) at the narrowest stacked row, 299. Fix: add this line to section 2 and to the critic bullets.

**C-3 MINOR. The "1.22x" in the Day credit confuses the qualifier's margin with the band's margin.** 299 / 245.84 = 1.22 bears only on the qualifier "comparison fails too" (K_C). The C band is set by K_D, where the thinnest margin is 299 / 49.23 = 6.1x (*post hoc*). Fix: "the qualifier's margin is 1.22x; the band's margin is 6.1x".

**C-4 MINOR. The 72%-weak-adaptive Day bullet has no support and may cut the other way.** K2's scope is any effect size (D-12), so the bullet argues against the registered scope. Day's own latency uses s = 0.001 and Ne = 10⁴ (claim file l.46), so 2Ns = 20. The held text does not give Uricchio's threshold for the weak class (A2e-alpha l.137 has none), so it is not on record whether Day's own beneficial fixations fall in the 72%. Fix: drop the bullet, or label it "other scope; whether s = 0.001 is in Uricchio's weak class is not on record".

**C-5 NOTE. M2 here means "wide", not "Day-leaning".** L3's interval (-824 to 1,021 bootstrap on N2) runs from impossible negative counts to roughly Uricchio's lower HPD. A negative alpha point is the known signature of residual bias from slightly deleterious variants (classic MK gives -0.84). L3 does not separate C from D, as R4-L3 says itself ("B5 does not separate").

**Against the critics (recorded).** The counts are model inferences with in-model intervals. The support is two data sets in one model family. Boyko is pooled over both lineages, and the Uricchio alpha is transferred to N2 by assumption. There was no search strategy (AR-05), and the probe is WEAK (D-55, A12). None of this changes a band at these margins, but it caps certainty at very low.

## Counts

| | BLOCKER | MAJOR | MINOR | NOTE |
|---|---|---|---|---|
| A. Correctness | 0 | 1 | 4 | 2 |
| B. Day side | 0 | 0 (D-1 in MAJOR-1) | 1 | 2 |
| C. Critic side | 0 | 0 (C-1 in MAJOR-1) | 3 | 1 |
| **Total** | **0** | **1** | **8** | **5** |

Wrong numbers (old -> right): none. Wording corrections: GV "other denominators" -> "N1's rounded range 14,678-24,463"; "542,413, more than T" -> "alpha > 1, more than N2 11,090"; "thinnest margin 1.22x" -> "qualifier margin 1.22x; band margin 6.1x".

**Recommendation on the key question** (the lead rules): `contested`, scoped as K2, with "leaning contradicted" in the comment and R-cmp reported as A2e's value. Route labelled post hoc (composite basis, not foreseen by the criterion). Certainty very low.
