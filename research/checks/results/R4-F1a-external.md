# R4 F1a-external: scoring the 19,800-divisor criterion on held material

**Node:** F1a (`docs/research/claims/F1a-day-reply-throughput-and-serial-use-19800.md`), field `external` (now `pending`). **Criterion:** `research/checks/results/R4-F1a-external-criterion.md` (a1ea792; PREREG class `reproduction`, A-R7: every input was read before the criterion was written). **Brief:** `research/checks/briefs/F1a-external-score.md` (3d9d686). **Gap:** F1a (trailer `Gap: owner` as the brief sets it). Arithmetic only: no script, no host, no fetch. One local `python3 -I -c` line for the products below, under a second, recorded in section 6. **This file scores and proposes; it moves no field.**

**Fix pass 2026-12-11** (brief `research/checks/briefs/F1a-external-fix-pass.md`, 8dbc76e; review `REVIEW-R4-F1a-external-combined.md`, 4fbe6cc, 0/1/8/5, no wrong numbers). Every MAJOR, MINOR and NOTE is answered in section 10. The lead's ruling on MAJOR-1 is applied in section 3: proposal **`contested`** (scoped as K2, R-cap), comment "leaning contradicted", by a composite route labelled **post hoc**. Wording corrections are made in place; post hoc numbers are labelled.

Inputs, all held and already reviewed:
- **A2e external as integrated** (ef15e68, D-56): `contested`, leaning contradicted, very-low certainty. The value is set by L3's registered combination rule (`research/checks/l3_amk.py` l.215-224, f5b7e5e) applied to A-R5's `contradicted`. A-R5's value comes from the Uricchio 2019 lower 95% HPD on N2; L3 is band B5, so the field steps down one. Neither row sets the value alone (fix pass, MAJOR-1). Weak-probe note (D-55): WEAK, severe probe A12.
- **Uricchio 2019 (ABC-MK), human lineage:** alpha 0.135, 95% HPD 0.096-0.17; non-VIP lower HPD 0.09 (R4-A2e-alpha addendum, script 7d68de9).
- **Boyko 2008:** 9.3%, 95% CL 5.4-12.8%, pooled over both lineages (R4-A2e-alpha).
- **L3 (asymptotic MK, the audit's own):** P -0.0200, registered interval [-0.0743, 48.9101], bootstrap upper bound 0.0921, Dn 28,565 (R4-L3, f5b7e5e).
- **Denominator:** N2 = 11,090 (A-R3); the other denominators are reported only.

## 1. Edges (REGISTERED, criterion K2 and the robustness line)

| T (generations) | K_D = 3T/19,807 | K_C = T/1,322 | Day's T/19,807 | alpha at K_D on N2 | alpha at K_D on Dn 28,565 |
|---|---|---|---|---|---|
| 252,000 (governing) | **38.17** | **190.62** | 12.72 | 0.344% | 0.134% |
| 325,000 (robustness) | 49.23 | 245.84 | 16.41 | 0.444% | (reported only) |
| 257,143 (Yoo, reported only) | 38.95 | 194.51 | 12.98 | | |

All edges match the criterion's printed values (38.17, 190.6, 49.2, 245.8, 38.9, 0.344%, 0.444%, 0.134%).

## 2. Cells scored (REGISTERED bands, K4; reading R-cap governs, R-cmp reported)

K_a = alpha x 11,090 (N2). Bands use the governing row's point P and interval [L, U].

| Cell | Governing row (P; [L, U]) on N2 | Band at T = 252,000 | Band at T = 325,000 | Robust? | R-cap value (field) | R-cmp (reported) |
|---|---|---|---|---|---|---|
| **C** | Uricchio 2019: 1,497; [**1,065**, 1,885] | **C**: L 1,065 > K_D 38.17 by 27.9x; L ≥ K_C (5.59x) | C: L > 49.23 (21.6x); L ≥ 245.84 (4.33x) | yes | `contradicted` (scoped as K2), qualifier **"comparison fails too"** | contradicted (L ≥ K_C) |
| **M2** | L3: **-222**; [-824, 542,413] (bootstrap upper 1,021) | **M2**: P ≤ 38.17 ≤ U (with either upper bound) | M2: P ≤ 49.23 ≤ U | yes | `contested` | not contradicted |
| **X** | owner ruling that no MK-family estimate can carry an external value | **not reached**: no such ruling exists | same | n/a | (would be `untestable`) | same |
| **D** | needs U < 38.17, i.e. a governing alpha upper bound < 0.344% on N2 | **not reachable on held material**: no held row has U below K_D (L3 bootstrap upper 1,021; Uricchio upper 1,885). This needs a new source, which is a fetch and out of scope | | | (would be `supported` / `contested, leaning supported`) | |

Sensitivity rows under the C basis (as named in A2e's field; each is a row, not a new ranking): non-VIP lower HPD 998; aMK 0.076 is 843 (struck by L3 from any `contradicted` basis, listed for completeness); unsourced further 25% cut 798; Boyko lower CL 599 at a 50% human share; Boyko lower CL **299** at a 25% human share (the narrowest on record). Every one has L > K_D and L ≥ K_C at both T, so all are band C with "comparison fails too". The band is set by K_D: its thinnest margin is 299 against K_D 49.23 at T = 325,000, **6.1x** (post hoc). The thinnest margin of the qualifier "comparison fails too" (K_C) is 299 against 245.84 at T = 325,000, **1.22x**.

**Artefact share needed to reach K_D** (post hoc, fix pass C-2; the F1a analogue of A2e's "survives only if at least 82% ... is model artefact"): for band C to fail at the governing lower bound, 1 - 38.17/1,065 = **96.4%** of Uricchio's lower-HPD count (95.4% at T = 325,000), or 1 - 38.17/299 = **87.3%** of the narrowest stacked row (83.6% at T = 325,000), would have to be model artefact.

Reported only (K3, other scopes):
- **R-all** (all fixations, 17.5 M): far above every edge. This is the least defensible reading, so no value is taken from it.
- **Strong-effect-only** (alpha_S 0.041; point 455, lower HPD 0.0 on N2; outside the K2 scope): P > K_D ≥ L, so it would be **M1** (`contested`, lean contradicted). It does not reach C.
- **Gayà-Vidal 0.2%:** set aside (A-R4, a null, FI 1.00). The criterion's "29-49" is A2e-alpha's withdrawn mapping: 0.002 x N1's rounded range 14,678-24,463 (R4-A2e-alpha l.14, l.21). Post hoc, descriptive: on N2, 0.002 x 11,090 = 22.2; on GV's own exact ΣDn 18,936 (R4-A2e-alpha l.80, l.89), 37.9; on Dn 28,565, 57.1. The first two are below K_D 38.17, so the criterion's "straddles K_D" is true only across N1's rounded range. It has no interval, so it enters no band. See section 9.

## 3. Which row governs (criterion section 2), and the proposal

Section 2 says F1a takes "the estimate, interval and denominator that the A2e external basis names" and does not rank the evidence again. A2e's integrated field names **two** rows, and neither sets its value alone (fix pass, MAJOR-1):
- Uricchio's lower HPD on N2 gives A-R5's `contradicted` (the D-21 chain); in F1a it is band C.
- L3, by its registered combination rule, steps that value down one; L3's own licensed band is B5, `contested` with no lean (`l3_amk.py` l.207); in F1a it is band M2.

The criterion assumed one governing row and has no rule for a composite basis. Picking one row would be the second ranking that section 2 forbids.

**Proposals as written (both rejected at the fix pass as second rankings, criterion section 2; kept for the record):**
- **P-1:** take L3's own licensed band (B5, no lean). That is band **M2**: F1a external **`contested`** with no lean (R-cmp not contradicted). Rejected: it drops the Uricchio row that A2e names, and on the lower edge K_D 38.17 it would give F1a a value more favourable to Day than A2e carries against the harder edge 190.6 on the same rows (review MAJOR-1 (b), C-1).
- **P-2:** take the Uricchio row alone. That is band **C**: F1a external **`contradicted`** (scoped as K2), "comparison fails too". Rejected: it drops L3, which A2e explicitly used to refuse `contradicted`; reaching `contradicted` on a row A2e itself was not allowed to rest `contradicted` on is a second ranking against Day (review MAJOR-1, D-1).

**P-3, the proposal (post hoc; lead ruling 2026-12-11, brief 8dbc76e, following the fresh reviewer's recommendation, which serves as the D-54 check of that ruling):** apply A2e's own route to F1a. The Uricchio row gives band C; L3's registered one-step-down rule, as A2e applied it to A-R5, steps it to band M1's registered label. Proposal: F1a external **`contested`**, scoped as K2 (R-cap), with **"leaning contradicted"** in the stored comment, exactly as A2e carries it. R-cmp is reported as A2e's value, `contested, leaning contradicted` (the same comparison on the same rows against the same 190.6). "Comparison fails too" is **not** carried: it belongs to band C only. The route is **post hoc**: the criterion did not foresee a two-row basis. Its nearest registered rule, the robustness rule ("the move row is the more central band", C -> M1), points the same way. No single row meets M1's condition (P > K_D ≥ L); the label comes from the composite, not from one row. RD is not used to pick an evidence row: RD governs readings of the quoted statement (fixed by K3 as R-cap), and choosing a row by it would select the row with the best verdict for the speaker, which RD rules out.

Under every proposal: certainty is very low (inherited from A2e, M0). It is a reproduction, not a test (A-R7). The field rests on the same WEAK probe as A2e (D-55; A12). F1a internal (BENT, B37) is not touched.

## 4. Predictions and expectations, scored (misses as prominent as hits)

The criterion labels its side expectations "not tests". They are scored anyway. The Day-side and critic-side lines are **the audit's construction** (B66): neither is taken from a Day or critic quote.

The last column (fix pass, MINOR-2) scores each line under the composite basis P-3, the one the lead ruled; the P-1 / P-2 column is kept as first written.

| # | Registered line | Result | Score under P-1 / P-2 (as written) | Score under P-3 (composite, ruled) |
|---|---|---|---|---|
| E-D | Day-side reader (audit's construction): M2 or D | M2 under the L3 row; C under the Uricchio row; D not reachable | hit under P-1, miss under P-2 | **miss** (M1 label, not M2 or D) |
| E-C | Critic-side reader (audit's construction): C, "every bias-corrected estimate on record is far above 38" | all bias-corrected rows ≥ 299 (7.8x K_D) | hit under P-2, miss under P-1; the factual clause is a hit either way | **miss** on the band (M1 label, not C); the factual clause is a hit |
| E-A | Analyst: C ("comparison fails too") under the A2e fix-pass basis; M2 under an L3 basis | the actual basis is neither single row | conditional on a single-row basis | **miss**: the actual basis was neither single row (MINOR-2) |
| R-C | Section 3: C reachable by the Uricchio lower HPD (alpha_L > 0.344%) | 9.6% > 0.344% | hit | hit |
| R-D | Section 3: no held result reaches D | none does | hit | hit |
| R-M2 | Section 3: L3 reaches M2 | yes | hit | hit |
| R-X | Section 3: X only by an owner ruling | no ruling; not reached | hit (as stated) | hit (as stated) |
| Rob | Same band at T = 252,000 and 325,000 | yes, for every row | hit (no C -> M1 demotion triggered) | hit |
| S2 | "Contradicted, comparison fails too" needs A2e's basis to clear 190.6 | 1,065 clears | condition met | condition met, but not used: the proposal is not `contradicted` |

All three side expectations (E-D, E-C, E-A) miss under the ruled basis. The criterion's reachability lines (R-*) hit, but they are reproductions (A-R7).

## 5. Reachability of both sides' bands (MA-32)

| Side | Best band | Reachable on held material? | Band that avoids its loss | Reachable? |
|---|---|---|---|---|
| Day | D (`supported`) | **No**: it needs a new bias-corrected estimate with an upper bound below 0.344% (N2) | M2 (`contested`) | yes (L3) |
| Critics | C (`contradicted`, comparison fails too) | yes (Uricchio, Boyko) | n/a | |

The asymmetry was stated at criterion time (section 3). It is recorded as an MA-32 instance under "Both / the audit's own errors". It is structural, not only a matter of what is held (fix pass, NOTE-6): D needs alpha_U < 0.344% on N2, while the narrowest held human interval (L3 bootstrap) spans about 17 points of alpha. At this precision count data can contradict a cap near zero but can hardly ever support one; the asymmetry lies partly in the claim (a cap near zero) and partly in the band design.

## 6. R1 materiality and arithmetic record

- **Governing count against Day's stated count** (restated in the fix pass, MINOR-5). Day's stated count is T/19,807: 12.7 at 252,000, or the six/seven of quotes 3 and 5 (claim file l.47). Day's 252,000 / 19,807 = 12.7 is correct arithmetic; F1a internal is a `non-sequitur` on the serial reading, and this is an external disagreement, not a slip in Day's own derivation. R1 classifies slips in an author's derivation, so it applies here **by analogy only**; the external band already encodes materiality through the 3x band. Under the Uricchio row (band C) the lower bound 1,065 is 83.7x Day's 12.72 (28x even after the 3x band). Under L3's point (≤ 0), a count below a cap does not move the cap (R-cap), so no difference moves a cap. Under the composite P-3 this record follows the lean row (a large difference) with the value's qualifier: `contested`, leaning contradicted.
- **Products** (one local `python3 -I -c`, post hoc only in the sense of being computed now; every input is printed in the files cited above): 3T/19,807 and T/1,322 at the three T; alpha x 11,090 and alpha x 28,565 for each row listed. On Dn 28,565 (reported only), L3 is -571 [-2,122, 1,397,117] with bootstrap upper 2,631, and Uricchio's lower HPD is 2,742. The bands are unchanged. The original line was not kept verbatim (NOTE-7). The fix-pass line, recorded verbatim, recomputes the edges and every post hoc number added in the fix pass:

```
python3 -I -c "
KD=3*252000/19807;KC=252000/1322;KD3=3*325000/19807;KC3=325000/1322
print(KD,KC,KD3,KC3)
print(0.002*18936,0.002*14678,0.002*24463,0.002*11090,0.002*28565)
print(1-KD/1064.6,1-KD3/1064.6,1-KD/299.4,1-KD3/299.4)
print(299.4/KD3,299.4/KC3,1064.6/(252000/19807))
"
```
Output: 38.168 190.620 49.225 245.840 / 37.872 29.356 48.926 22.18 57.13 / 0.9641 0.9538 0.8725 0.8356 / 6.082 1.218 83.68.

## 7. Who this helps

The side lines below are the audit's arguments for each side, not quotes from Day or his critics; the side expectations they are scored against are the audit's construction (B66).

**Day side**
- The audit's own estimator (L3, asymptotic MK on 1000 Genomes AFR) puts the human adaptive coding count at or below zero. A2e refused `contradicted` because of it, and so does the proposal here: F1a is `contested`, not `contradicted`, and quote 4's comparison with the LTEE (R-cmp) is not `contradicted` either (A2e's value, `contested`, leaning contradicted).
- Under R-cap, the most defensible reading of quotes 2, 3 and 5, a count below the cap never contradicts the cap. The 3x band (K_D 38.17) is generous to the cap.
- The qualifier "comparison fails too" is thin at its edge: the narrowest stacked sensitivity (Boyko lower CL, 25% share) is 299, only 1.22x K_C at T = 325,000, and the proposal does not carry the qualifier. (The band margin itself, against K_D, is 6.1x.) The strong-effect-only scope has lower HPD 0.0 (band M1, not C).
- The only human-branch-polarised MK estimate held (Gayà-Vidal 0.2%) gives 22.2 on N2 and 37.9 on its own exact ΣDn 18,936 (post hoc), both below K_D. It is a null set aside (FI 1.00) and moves no band, but the criterion's "straddles K_D" understated it.
- Quote 1 (the LTEE G_f is a throughput) is undisputed and was not banded (K1). Day's G_f comparator and every count here are model-inferred (A-R8); certainty is very low.

**Critic side**
- Every bias-corrected estimate the audit holds (Uricchio HPD, non-VIP, Boyko CL at either share) puts the lower bound above both K_D and K_C at both T: the human lineage shows more adaptive coding substitutions in 252,000 generations than the 19,807 spacing allows even with a 3x allowance. The lean in the proposal rests on this.
- For band C to fail at the governing lower bound, 96.4% of Uricchio's lower-HPD count (95.4% at 325,000), or 87.3% of the narrowest stacked row 299 (83.6%), would have to be model artefact (post hoc). The band margin is 7.8x to 27.9x at 252,000 and 6.1x to 21.6x at 325,000.
- L3's registered interval reaches 0.092 (bootstrap), 1,021 on N2. Its point is weak evidence of a low count, because aMK tends to underestimate (HM7), and the registration capped any Day-favourable L3 result at a lean. L3's interval runs from negative counts to about Uricchio's lower HPD, so M2 here means "wide", not "Day-leaning" (R4-L3: "B5 does not separate").
- The interference route that would make the width about 1 is closed on held results (criterion section 0: W&B loss about 3x10⁻⁶; asymptote about 3.5x10⁵ times the serial rate).
- Under the Uricchio row the governing count is 83.7x Day's stated 12.72 (R1 by analogy only; section 6).

**Both / the audit's own errors**
- **The criterion did not foresee a composite basis.** Section 2 assumed A2e would name one governing row; D-56 integrated a value that neither row sets alone (Uricchio's `contradicted` stepped down by L3). The F1a proposal therefore rests on a post hoc composite route ruled by the lead (section 3), the ruling the criterion was written to avoid.
- **The write-up's first draft misdescribed A2e's basis** ("L3 sets the value, Uricchio carries the lean") and offered two single-row proposals, each a second ranking (review MAJOR-1). It also called the composite label "not licensed" although it was the only one equal to A2e's value.
- **MA-32 asymmetry:** Day's `supported` (D) cannot be reached without a new source, and is structurally near-unreachable at this precision (section 5). The critics' best band can be reached.
- **E-A, E-D and E-C all miss under the ruled basis.** E-A was conditional on a single-row basis; the actual basis was neither. R-C, R-D and R-M2 hit, but every value had been read in advance (A-R7, `reproduction`): they are reproductions, not tests.
- The side expectations E-D and E-C are the audit's construction (B66), not either side's stated prediction.
- **L3's registered upper bound** 48.9101 is alpha > 1, so 542,413 on N2 exceeds N2 = 11,090, the binding bound alpha ≤ 1. It is used as printed; capping U at 11,090 or using the bootstrap upper bound (0.0921, 1,021) gives the same band M2.
- The **Gayà-Vidal** figure in the criterion (29-49) is 0.002 x N1's rounded range; on N2 it is 22.2 and on GV's exact ΣDn 37.9, both below K_D.
- R1 was first applied outside its domain (an external disagreement treated as a slip correction; review MINOR-5). The record is now stated by analogy (section 6).
- A first-draft Day bullet ("Uricchio attributes 72% of alpha to weakly adaptive variants, which an s = 0.001 reading may not count") had no support on record and argued against the registered K2 scope (any effect size, D-12); it was removed (review C-4).

## 8. Open

1. ~~Which row governs (section 3).~~ Ruled by the lead at the fix pass (8dbc76e): P-3, `contested` scoped as K2, comment "leaning contradicted", R-cmp as A2e's value, route post hoc. The review's recommendation serves as the D-54 check of that ruling. Integration sets the field; this file moves none.
5. `PREREG-STATUS.md` has no F1a-external row yet; the gap row says "file as `reproduction`" (integration work, NOTE-7).
2. At integration (gap row): move the #24 sentence from the claim file's R4 F1b paragraph to R4 F1a. The operator may add Q ids for claim-file quotes 1, 2, 4 and 5.
3. Severe probes: A12 (whether L3 counts as one is not ruled) and B37 (F1a internal). RG-03 (structured search, non-coding) could move both A2e and F1a.
4. Band D needs a new human-lineage bias-corrected alpha with an upper bound below 0.344% on N2. That is a fetch, so it is an owner matter.

## 9. Things that looked wrong (for the review)

1. Criterion section 2, a single governing row, against A2e's two-row field (section 3 above).
2. Criterion section 3 says Gayà-Vidal "read as a count ... 29-49, which straddles K_D". On N2 its 0.002 gives 22.2, and on GV's exact ΣDn 18,936 it gives 37.9 (post hoc); both are below K_D. The 29-49 is 0.002 x N1's rounded range 14,678-24,463 (A2e-alpha's withdrawn mapping), so "straddles" holds only across that rounded range. The row is set aside either way.
3. L3's interval upper bound 48.9101 is alpha > 1, beyond the binding bound alpha ≤ 1 (K_a ≤ N2 = 11,090). The band does not depend on it.
4. A2e's field cites the D-21 chain's A-R5 value as `contradicted` "on N2" at 1,065. The criterion calls this the "fix-pass basis". It is the same row; the wording differs.
5. The brief's trailer is `Gap: owner`, while the gap row id is F1a. The trailer was used as briefed.

## 10. Review resolution (fix pass, 2026-12-11)

Review: `REVIEW-R4-F1a-external-combined.md` (4fbe6cc; 0 BLOCKER / 1 MAJOR / 8 MINOR / 5 NOTE; no wrong numbers). Brief: `research/checks/briefs/F1a-external-fix-pass.md` (8dbc76e). No run, no script, no host; one local `python3 -I -c` line (section 6). No registered wording was changed; new numbers are labelled post hoc. No verdict field moves here: the value below is a proposal for integration.

| Id | Finding | Response | What changed |
|---|---|---|---|
| MAJOR-1 (with D-1, C-1) | P-1 / P-2 misdescribe A2e's basis; each drops a row A2e names | **Accepted; lead ruling applied.** The lead ruled once, following the fresh reviewer's recommendation, which serves as the D-54 check of the ruling: F1a external `contested`, scoped as K2 (R-cap), comment "leaning contradicted" exactly as A2e carries it; R-cmp reported as A2e's value (same comparison, same result); route labelled post hoc (the criterion did not foresee a two-row basis; its robustness rule "more central band" is the nearest registered rule and points the same way). P-1 and P-2 both recorded and both rejected as second rankings (criterion section 2). "Comparison fails too" not carried. RD not used to pick an evidence row. | Inputs bullet and section 3 rewritten (A2e's basis restated; P-1 label now "L3's own licensed band (B5, no lean)"; P-3 added; P-1/P-2 kept as rejected alternatives); section 8 item 1 closed; section 7 Day and Both bullets updated |
| MINOR-2 | E-A "could not miss" is wrong; section 4 has no composite column | **Accepted.** Under the composite basis E-A, E-D and E-C all miss. | Section 4: P-3 column added; E-A reworded "conditional on a single-row basis; the actual basis was neither (miss under P-3)"; Both bullet rewritten |
| MINOR-3 (with D-3) | GV "29-49" source imprecise | **Accepted.** It is 0.002 x N1's rounded range 14,678-24,463 (A2e-alpha l.14, l.21). Post hoc: 37.9 on GV's exact ΣDn 18,936 (A2e-alpha l.80, l.89), 22.2 on N2, 57.1 on Dn 28,565. "Straddles K_D" holds only across N1's rounded range. Row stays set aside (A-R4, null). | Sections 2, 7 (Day credit line added, per D-3; Both line), 9 item 2 |
| MINOR-4 | L3 upper bound wording ("more than T") | **Accepted.** The binding bound is alpha ≤ 1, K_a ≤ N2 = 11,090; capping U there or using the bootstrap 1,021 leaves M2 unchanged. | Section 7 Both bullet; section 9 item 3 |
| MINOR-5 | R1 applied outside its domain | **Accepted.** Restated: governing count against Day's stated count (83.7x under the Uricchio row; under L3's point no difference that moves a cap); R1 by analogy only; the external band encodes materiality through the 3x band; under P-3 the record follows the lean row with the value's qualifier. "Material, not a slip" removed. | Section 6 first bullet; section 7 critic bullet; Both bullet |
| D-2 | "Not evidence of a low count" overstates HM7 | **Accepted.** Now "weak evidence of a low count, because aMK tends to underestimate (HM7)". | Section 7 critic bullet |
| C-2 | Margin not stated as artefact share | **Accepted.** Post hoc: 96.4% of Uricchio's lower-HPD count (95.4% at 325,000), 87.3% of the 299 row (83.6%). | Section 2 (new paragraph); section 7 critic bullet |
| C-3 | 1.22x confuses qualifier margin with band margin | **Accepted.** Qualifier margin 1.22x (299 / K_C 245.84); band margin 6.1x (299 / K_D 49.23), both at T = 325,000. | Section 2 sensitivity paragraph; section 7 Day bullet |
| C-4 | 72%-weakly-adaptive Day bullet unsupported, argues against K2 scope | **Accepted; bullet removed** (brief). Whether s = 0.001 falls in Uricchio's weak class is not on record (A2e-alpha l.137). The removal is recorded under the audit's own errors. | Section 7 Day side; Both bullet |
| NOTE-6 | MA-32 is structural | **Accepted.** MA-32 stays under the audit's own errors; the structural reading (D needs alpha_U < 0.344% against a narrowest held interval about 17 points wide) is added. | Section 5; section 7 Both bullet |
| NOTE-7 | `python3 -I -c` line not verbatim; no PREREG-STATUS row | **Accepted in part.** The original line was not kept; the fix-pass line and its output are recorded verbatim in section 6. The PREREG-STATUS row is integration work (shared file, not edited here). | Section 6; section 8 item 5 |
| D-4 | Credit placed with due prominence | Noted; the Day credit lines are kept, with the unsupported bullet removed and the GV line added. | Section 7 |
| C-5 | M2 means "wide", not "Day-leaning" | **Accepted.** | Section 7 critic bullet |

**Balance after the fix pass.** Day side: the proposal is `contested`, not `contradicted`, because the audit's own estimator is kept in the basis, and the qualifier "comparison fails too" is dropped. Critic side: the lean is stored in the comment, every bias-corrected row sits 6.1x to 27.9x above K_D, and band C fails only if at least 83.6% of the thinnest row is artefact. Both sides' side expectations miss under the ruled basis. The composite route is post hoc and ruled by the lead, not registered.
