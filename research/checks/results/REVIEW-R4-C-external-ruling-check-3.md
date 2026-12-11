# Fresh check (D-54) of the lead's claim C external ruling against EVO-82 BLOCKER-5

Date 2026-12-11. Reviewer: a fresh reviewer instance, skill `review-correctness`, with two steelman sections of equal depth as the brief asks (`briefs/C-BLOCKER5-check.md`, 3dec429). Labels: BLOCKER / MAJOR / MINOR / NOTE. **This review sets no verdict and edits no claim file.** MA-33 is not resolved here. Where the outcome depends on it, every outcome is given.

**Independence.** I wrote none of: `R4-L5.md` or its fix passes, the L5 reviews, EVO-75, EVO-82, the lead's rulings L-R1..L-R16 or B-R11..B-R19, the unlogged-BLOCKER audit, or claim C.

**Read.** Claim C l.1-110. `REVIEW-R4-L5-C-ruling-check-2.md` (EVO-82) l.1-118. `briefs/L5-reviews-reviewer.md` l.54-288 (L-R1..L-R16). `briefs/O5-reviews-reviewer.md` l.300-374 (B-R11..B-R14). `R4-X1-verdict-rule.md` RD l.196-202. `criticality/unlogged-blockers-2026-12-11.md` l.1-12, rows 30-33, l.83-105. `METHOD-AUDIT-2026-12-11.md` MA-33 (l.252-262). `DECISIONS.md` D-28 (l.165-190) and D-54 (l.818). `R4-L5.md` §8-9 (l.270-370) and fix pass 3 (l.562-609). `quotes-day.md` Q44, Q45. `l5_adna_power.py` l.187-192 and l.217-220. Raw output `results/raw/l5_analysis.txt` (sections (ii) and (iii)). L5c is not cited (brief: its numbers are not yet citable).

**Held source text, read directly** (`sources/raw/day/`, gitignored; it is now on this workstation, which it was not for EVO-82):

| Source | File | sha256 | Check |
|---|---|---|---|
| Blog 2026-01-14 (Q55, Q275-Q278) | `blog-2026-01-14-empirically-impossible.html` | `5303e993…c025b76` | matches the hash recorded beside Q275-Q278 |
| same, text | `…empirically-impossible.txt` (12 lines) | `5c6b9cc6…52c149c5c2b` | ¶4-¶7 = l.5-8 |
| Z18167588 (Bernoulli Barrier) | `zenodo-18167588.docx` / `.txt` | `dc0fbe5a…ee75b02fb` / `ea4a51bf…a310d7a5` | docx matches EVO-82 and bib-day |
| Blog Q&A 2026-01-19 (Q44) | `blog-2026-01-19-probability-zero-qa.txt` | `64cb286a…6420679` | Q44 verbatim at l.6-12 |
| Z18165980 (MITTENS, Q09) | `zenodo-18165980.txt` | not re-hashed | l.38, l.65 read |

## Recomputation (local, stdlib, one process; not committed)

| Quantity | Record says | Recomputed |
|---|---|---|
| Concurrent sweeps, 15,556 x `4 ln(Ne s)/s` / window, Ne = 1e4 | EVO-82: 27,621 (0.05) and 42,251 (0.03) at 25 y; 22,097 and 33,801 at 20 y; 120-184x and 96-147x of 230 | **holds**, all eight figures |
| F_ii and strong class | 4.48875; 1.257; 0.0081% | **holds** |
| Deterministic floor for a <10% to >90% crossing, **L5 units** (fitness 1, 1+s/2, 1+s; script l.217-220) | EVO-82: 0.0251 in 350 gen., 0.0314 in 280 | **holds**: ln 81 / (s/2) |
| Same floor in **Day's units** (his t = (2/s) ln 9, Z18167588 l.108; t = (2/s) ln(2Ne), Q45) | not stated anywhere | **0.0126** (350), **0.0157** (280); 0.0279 at MITTENS's 157.5 |
| s implied by "~1,600 generations per fixation under strong selection" (Z18165980 l.38) through Q45 at Ne = 1e4 | EVO-82: "s ≈ 0.012 … below s\*" | 0.01238 **in Day's units = 0.0248 in L5 units** (see F-2) |
| Q44 t at s = 1e-3; Q26 transit at 0.01 | 19,807; 439.4 | holds; both use Day's convention (slope s) |
| L5 required-rate E on the zero statistics, s = 0.02 / 0.03, 20 y (raw l.60-73, l.109-122) | B10 s\* "0.03 at 20 y" (L-R7/S4) | standing 0.0435 / 57.3; hard 1.13e-6 / 10.1. So at the post's own clock s\* lies in (0.02, 0.03] in both modes |
| Mainstream model (ii), strong class (1.257 per window) moved to s = 0.05 or 0.1, x1 | R4-L5: 0.023 to 0.32 | medians: 0.023 to 0.32 (holds); **cell maximum 0.36** (hard, s = 0.1, Gazave). P(0) >= 0.70 in every cell |
| PH-2 bracket (1.4 to 25 at F = 15,556, open post hoc figure) scaled linearly to the mainstream F = 4.49 | — | 4.0e-4 to 7.2e-3 (illustration; assumes linearity in F) |

---

## 1. Is BLOCKER-5 correct?

**F-1 (BLOCKER, upheld; on the grounds of L-R11/L-R12, not on the value).** Each of its four bullets checks out against the text, with the refinements in F-4 to F-6.
- *False precedent.* L-R1 (L5 brief l.67-74) concerns registered wording narrowed after the result ("report beside it" became "withhold because of it"). It quotes no reading, no charity and no RD. L-R12's "the lead applied the first sentence against Day in L-R1 on this same check" (l.227) is false. In the same addendum, the only application of RD's first sentence ("most defensible") is L-R8 (l.147-154). It went **for** Day, on C1a reading (i).
- *B-R13 used the sentence neutrally.* O5 brief l.346-349 quotes "explicitly not the reading that is most natural, nor the one best for the speaker". It then admits S_L, "a **Day-favourable** move" (l.364), because S_L was most defensible on HL's own text. There the second sentence was not a bar.
- *L-R12 uses it as a bar.* L-R12 bullet 1 refuses R-d because the "yes" case "reasons from what Day's conclusion requires back to what his premise must have been". RD's second sentence says what the criterion is not. It does not say that a reading that happens to be best for the speaker is excluded (F-6).
- *"s >= s\* for the 15,556 is in no text" is too strong.* The post uses one word for both sides of its test (F-4).

Why BLOCKER: the proposed move (fix pass 3, 44ee590) rests on the chain L-R11 → L-R14 → L-R15. That chain needs R-d to be inadmissible, and needs "no dependence to report". Both rest on the grounds this finding and EVO-82 MAJOR-1/2 remove. Section 2 shows that the **value** `contradicted` (scoped) survives on a different, symmetric ground under most outcomes. The **grounds** as written cannot be integrated.

**F-2 (MAJOR; both sides; not raised anywhere in the record). Day's s and L5's s differ by a factor of 2.** L5 simulates additive fitnesses 1, 1+s/2, 1+s (`l5_adna_power.py` l.217-220; tfix = 4 ln(Ne s)/s, l.187). Day's formulas, t ≈ (2/s) ln(2Ne) (Q45) and t_transit ≈ (2/s) ln 9 ≈ 440 at s = 0.01 (Z18167588 l.108), have log-odds slope s, i.e. fitnesses 1, 1+s, 1+2s. The same dynamics therefore have **s_L5 = 2 s_Day**. Every comparison in the record of a Day s with L5's s\* skips this conversion: L-R11 ground 1, the R-b row ("Day's 0.01"), EVO-82 MAJOR-1 ("s ≈ 0.012 … below s\*"), and the L-R13 reopen condition ("an s at or above 0.03"). In L5 units:
- Q44 s = 0.001 → **0.002** (R-a; no change in verdict: E = 0 in every cell).
- Z18167588's s = 0.01 (l.85, for the 157,000, not the 15,556) → **0.02**. That is the "gap", not R-b. On the zero statistics the verdict does not change (≤ 9.6e-7 at 25 y; 0.0435 at 20 y). On M10 it does: Day's reported M10 excludes the required rate there (standing, 25 y: E 25.2 against 1 observed).
- "1,600 generations per fixation under strong selection", which Day applies to the 20 million (Z18165980 l.38, l.65) and later calls "extremely generous to the Modern Synthesis model" (Q&A l.12) → **0.025**. That lies inside the crossover interval (0.02, 0.03] in standing mode at both clocks, and in hard mode at 20 y. It is not "below s\*". The inversion is the audit's, at Ne = 1e4, from an E. coli figure. It is not a stated s.
- Z18167588 §7.5 (l.86-87): 0.014-0.15, 0.01-0.05 and 0.19 (a concession) → 0.028-0.3, 0.02-0.1, 0.38, if read in Day's own convention (they are literature values; their source conventions were not checked).

*Fix:* state the convention once in R4-L5 §9 and in the Readings table, and restate L-R11 ground 1 and the R-b and gap rows in L5 units. Consequence for MAJOR-7: the gap's s = 0.02 is Day's own 0.01, so admitting it is sourced, not drawn at the verdict boundary. Only the 0.03-0.05 hard-mode part of the gap remains unsourced except through §7.5 or the 1,600.

**F-3 (MAJOR; both sides; concurs with the unlogged-BLOCKER audit, l.88-93, and adds one point).** The shown value `contested` rests on "R-c governs", withdrawn by L-R2 (b4b7772), and on R-d being "extended", withdrawn by L-R14 (44ee590). Claim C l.16 and l.103 say so. In the current record, `contested` is reachable only by D-28's "records every plausible reading … and lets none of them set the field". No ruling has taken that route for claim C. **So the displayed value has no live stated ground.** Nothing wrong has been integrated, because EVO-82's gate held. *Fix:* the lead's answer to this check names the route that sets the field, from section 2.

**F-4 (MINOR; refines BLOCKER-5 bullet 4, for both sides).** EVO-82 says the post's crossing test "entails" s near s\*. The entailment holds only if Day's test is presumed valid for the comparator. That is the same "what the argument needs" step L-R12 refused, so on its own it does not escape L-R12. The textual hook is stronger than EVO-82 states it. The post calls the measured quantity a fixation: "The observed fixation count was zero. Not a single allele in 1.2 million crossed from rare (<10% frequency) to fixed (>90% frequency) in seven thousand years" (l.6). It calls the comparator "approximately 15,500 **fixations** per 7,000-year period" (l.5), joined by "To test these competing predictions" (l.5). Read with a consistent sense of "fixation", the 15,556 are within-window crossings (call it R-d′). Read with two senses, the post equivocates (R-e plus the existing internal `non-sequitur`). Both readings have text, so R-d′ is source-supplied in the B-R12 sense (Q157's own paragraph naming its inputs). *Fix:* state R-d′ this way. Its floor is s_L5 ≥ 0.025 at the post's 350 generations.

**F-5 (MINOR; against EVO-82's wording).** EVO-82 l.77 says L-R1 "ruled against the audit's withholding, not against Day". In effect L-R1 disfavoured Day: it struck a reason for withholding a critic-favourable flip. The precedent claim is still false, because L-R1 applied no part of RD. *Fix:* "L-R1 applied no reading rule; its effect went against Day, but not through RD."

**F-6 (MINOR; partly for the lead).** L-R12 bullet 1 is right about one argument. "A reading on which his argument works is the one a charitable reader should take" (l.216-219) is the best-verdict criterion that RD's second sentence names as not the test. The error is the next step: that argument for R-d fails, but that does not refute R-d. RD then requires the first-sentence test, applied to the quoted statements under R-d. L-R12 did not run it. Section 2 runs it.

**F-7 (MAJOR; the ground the record has not stated, and it decides most outcomes; helps critics on the value and Day on the process).** EVO-82 NOTE-6 can be made stronger. Q276 says "decisively favors the MITTENS prediction **over the Modern Synthesis expectation**". Against the mainstream model's own expectation on the zero statistics, Q276 fails **under every reading of the 15,556**. That expectation is at most 4.7e-31 as mapped. With the strong class moved to s = 0.05 or 0.1 it is 0.023 to 0.32 (medians), at most 0.36 in any cell, so P(0) ≥ 0.70. With the open PH-2 bracket scaled to F = 4.49 it is at most 7.2e-3. Under R-d, R-d′ or the 1,600 reading, Q276 is true only against the comparator **as Day attributes it**. Read that way, Q275 becomes a claim that the Modern Synthesis requires about 15,500 strong within-window crossings per 7,000 years. The mainstream model does not hold that: its strong coding class is about 1.26 per window. The genome-wide strong class is not in the repo (EVO-82 MINOR-4). *Fix:* state this as the RD ground in place of L-R12 bullet 1.

**F-8 (MINOR).** Claim C's Statement block (l.19-37) quotes Q55, Q52, Q53 and the MITTENS prediction. **It does not quote Q275 or Q276.** EVO-82 l.83 ("claim C's Statement carries both Q275 and Q276") is not true of the file. R4-L5 l.506-514 files them for integration ("For claim C's Statement (rule S1)"). Under rule S the field cannot be set on Q276 until that is done. *Fix:* integration adds Q275 and Q276 to the Statement before it writes the field.

**F-9 (MINOR).** The scope line gives s\* for 25 y only (0.03-0.05 on B10). The post's own clock is 350 generations ("three hundred fifty generations", l.6), i.e. 20 y. There s\* lies in (0.02, 0.03] in both modes (raw l.60-73, l.109-122). R-d′'s floor of 0.025 falls inside that interval, so the 20-y figures must be stated. *Fix:* give both clocks.

**F-10 (NOTE, Day side).** Under R-e the same defect is scored twice. Comparing a substitution total with a panel crossing count is already the internal `non-sequitur` (claim C l.12). L-R4 also scores it externally as `contradicted`, "not merely a non-sequitur". That is defensible, because the external fact (mainstream expectation ≈ 0) is independent evidence. But the scope line should say that the external and internal verdicts share one root.

**F-11 (NOTE).** The raw Day corpus is now on the workstation. Z18167588 l.85 ("assumes a uniform selection coefficient of s = 0.01 for illustrative purposes") and l.108 are verbatim. That settles fix pass 3's reservation 2 (the Q26 note can now be filed verbatim) and EVO-82 NOTE-9's "not on this workstation". The html hash `5303e993…` matches quotes-day. EVO-82's fresh copy (`5a90f2e7…`) differs, but its quoted text is identical.

**F-12 (NOTE).** R-a/R-b `contradicted` are "not settled by stage 1" (R4-L5b, claim C l.105), and L5c is not citable. **The recommendation below does not rest on R-a or R-b.** If L5c were to confirm PH-2-size counts at weak s, R-a/R-b would move toward `supported` (scoped). They would then sit with R-d under the F-7 analysis (Q276 true only against the attributed comparator, and Q275 false as an attribution), and the field route would not change.

## 2. Under RD as written: values and grounds

**Admissibility first** (L-R7/S5; EVO-82 MAJOR-1/7 ask for one test applied once). Three candidate tests:
- **T1, asserted for the Modern Synthesis's fixations** (EVO-82's recommended test). Admits R-e (literal object, L-R3) and R-a (Q44: "existing scientific consensus … rate of fixations in humans", Q&A l.6). R-b is admitted only through the ASSUMED mainstream mapping. The 1,600 counts as a concession ("extremely generous", Q&A l.12). **R-d/R-d′ are out.** Every admitted reading returns `contradicted` (scoped), so the field is **`contradicted`, not reading-dependent** (the count falls by one; fix pass 3 reservation 4). MA-33 does not arise.
- **T2, any s Day gives, in any context** (S5 as worded). Admits R-a, the gap (Day's 0.01 = 0.02, F-2), the 1,600 reading (0.025), and R-d through §7.5. RD then decides.
- **T3, source-supplied, including the post's own usage** (B-R12 symmetry). Admits R-d′ (F-4). RD then decides.

**RD's first sentence under T2/T3**, applied to the quoted pair (Q275 is the referent of Q276's "the Modern Synthesis expectation", so the two are not separable):

| Reading | Q275 under it | Q276 under it | Textual support |
|---|---|---|---|
| R-e (substitution total) | true (20,000,000 / 9e6 x 7,000 = 15,556; Formal statement l.58) | false: the mainstream expectation on the zero statistics ≈ 0 (F-7) | strongest: the derivation's object; no s in the post; Q&A gives the MS's fixations s = 0.001 |
| R-a / R-b / gap (s_L5 ≤ 0.02) | false as an attribution (the MS does not hold 15,500 sweeps per window at those s); unattainable in Day's own frame (L-R9) | false: the required rate itself predicts ≈ 0 (provisional, F-12) | Q44; Z18167588 0.01 (for the 157,000) |
| 1,600 reading (s_L5 ≈ 0.025) | false as an attribution | not computed: between grid points (20 y standing 0.0435 → 57.3) | Z18165980 l.38, l.65; a concession |
| R-d / R-d′ (s ≥ s\*; within-window crossings) | false as an attribution (F-7) | true against the attributed comparator; false against the mainstream expectation (F-7) | R-d′: the post's single word "fixation" (F-4); R-d: §7.5 (concessive, other object) |

Outcomes (MA-33: "closest to literally true" vs "best supported"; precedence unstated):
1. **"Best supported" governs**, or is the tie-break. R-e has the strongest textual support → **`contradicted`, scoped**.
2. **"Closest to literally true" governs, and Q276 is scored against the mainstream expectation** (its words). R-e is (true, false). Every other reading is (false, false) → **`contradicted`, scoped**.
3. **"Closest to literally true" governs, and Q276 is scored against Day's own attributed comparator.** R-e (true, false) ties with R-d′ (false, true).
   - 3a. Tie broken by the other RD criterion → R-e → **`contradicted`, scoped**.
   - 3b. MA-33 resolved as "always record both and let neither set the field" (MA-33's remedy option; D-28's standing rule) → **no reading sets the field**. Under RD l.198 ("other scopes are recorded as contested") the value is **`contested`**, reading-dependent. This is the only route to the value now shown, and it needs T2 or T3.
4. **Q276 scored alone, against the attributed comparator, and Q275 not scored** → R-d → `supported`, scoped. I record it as required. It is the weakest route: it gives Q275's attribution the benefit of the doubt without testing it, which is the best-verdict selection RD's second sentence names.

Under every outcome R-d stays in the Readings table with its verdict (`supported` against the attributed comparator). Under T2/T3 the field is **reading-dependent**, so the count stays at +1. That reverses fix pass 3's "-1" and L-R15's "no dependence".

## 3. Day-side steelman

The strongest honest case that the field should not be `contradicted`, or that the ruling's grounds wronged Day:
1. **The post means one thing by "fixation".** Its measured quantity is a within-window crossing it calls a "fixation count". Its comparator is "15,500 fixations per 7,000-year period", tied to the measurement by "To test these competing predictions" (l.5-6). The consistent-sense reading R-d′ is in the source's own text, as S_L was in HL's (B-R12). L-R12's "in no text" is wrong (F-1, F-4).
2. **The audit compared Day's s in the wrong units (F-2).** In L5's units, the fixation time Day applies to the 20 million "under strong selection" corresponds to about 0.025, inside the crossover interval at the post's own clock. It is not "below s\*". L-R13's first reopen condition ("an s at or above 0.03 attached to the comparator") is therefore nearly met by a figure Day attaches to the comparator itself, once the units are matched. The match needs the audit's inversion at Ne = 1e4.
3. **Day's other s values are higher than the record said.** §7.5's 0.014-0.19 are, in L5 units, 0.028-0.38 (MAJOR-1; F-2).
4. **Ground 3 was circular** (EVO-82 MAJOR-2, which I confirm). A required count above Day's own capacity cap is his thesis. It is not evidence about how he reads the comparator.
5. **The precedent was false, and the asymmetry was real** (F-1). The one application of "most defensible" in Addendum 1 favoured Day (L-R8). L-R12 then cited a non-existent application against him.
6. **Double counting under R-e (F-10).** The equivocation is already the internal `non-sequitur`. Adding `contradicted` to the external field for the same root doubles the penalty.
7. **On his reported non-zero statistic Day's data bite.** At Day's own 0.01 (L5 0.02, standing, 25 y), M10 expects 25.2 against 1 observed (P(≤ 1) = 3e-10). Claim C's title carries those Zenodo counts.
8. **The shown value has no live ground (F-3).** If it must move, it must move on stated, symmetric grounds, not by default to the critic-favourable candidate.

*What this case does not reach:* it does not make Q275 true under R-d′. The comparator as attributed (about 15,500 strong within-window crossings) is not what the mainstream model expects (F-7). Point 7 is outside Q276's scope.

## 4. Critic-side steelman

The strongest honest case for `contradicted`, and against reading the BLOCKER as a reason to keep `contested`:
1. **Q276 fails against the actual Modern Synthesis expectation under every reading (F-7).** The mainstream model expects zero on these statistics: ≤ 4.7e-31 as mapped, ≤ 0.36 with its strong class moved to s = 0.1, ≤ 7.2e-3 with the open PH-2 bracket. How the 15,556 are read changes what Day attributes, not what the mainstream predicts. Only one route reaches a non-`contradicted` value without leaving Q275 untested: 3b, which needs MA-33 resolved one particular way.
2. **R-d′ buys Q276 by giving up Q275.** As a within-window strong-crossing count, the comparator is a misattribution: the coding strong class is about 1.26 per window, against 15,556. That is the symmetric RD ground NOTE-6 offered, and it does not depend on L-R12.
3. **Day's own s for the Modern Synthesis is 0.001.** He calls it the "existing scientific consensus" for "the rate of fixations in humans" and treats the 1,600 as "extremely generous" (Q&A l.6, l.12). The concessive values (1,600; §7.5's 0.19, "even granting") are not his reading of what the MS requires. Under T1 R-d is out and the field is `contradicted` with no reading-dependence.
4. **Day's own pipeline model says his test cannot see the sweeps he models.** Z18167588 puts the required sweeps at s = 0.01 with a 440-generation transit (l.85, l.108), longer than the post's 350 generations. In L5 units (0.02), E on the zero statistics is ≤ 0.0435 at 20 y. On Day's own model, the zero is what the required sweeps predict.
5. **The 1,600 reading lands between grid points.** It is not computed, and it cannot set the field (outcome table). Its Q275 attribution fails as R-d's does.
6. **R-d′'s entailment presumes the test valid (F-4).** On the floor argument alone, that is the "argument needs it" move RD's second sentence names. Only the single-word textual hook makes it source-supplied.
7. **`contested` is not a neutral default.** L-R2's point survives in a narrower form. Under T1 a `contested` field carries the verdict of a reading that fails admissibility. Even under T2/T3, `contested` follows only from outcome 3b.

*What this case does not reach:* it does not rescue L-R11/L-R12's grounds (F-1, F-2, MAJOR-2). Under T2/T3 the field is reading-dependent, so the "-1" in the count is wrong.

## 5. Recommendation

**Field value: `contradicted`, scoped.** This holds under T1 and under T2/T3 in outcomes 1, 2 and 3a. Under T2/T3 the verdict is reading-dependent. **It depends on MA-33 only in outcome 3b**: if MA-33 is resolved as "record both, neither sets the field" and Q276 is scored against Day's attributed comparator, the value is `contested` (reading-dependent). Outcome 4 (`supported`) is recorded but not recommended. I recommend T3 for admissibility (B-R12 symmetry), which keeps C external in the reading-dependent count.

**Scope line (proposed):**
> `contradicted`, scoped: the inference from the blog's zero (B10; Q276) that the zero "decisively favors" MITTENS over the Modern Synthesis expectation fails against that expectation on every reading of the comparator: under the literal reading R-e (a substitution total, Q275) the mainstream model expects about zero on the zero-reported statistics (≤ 4.7e-31; ≤ 0.36 with its strong class at s = 0.1); under R-a, R-b and the gap (s_L5 ≤ 0.02, which includes Day's s = 0.001 and 0.01 in the model's units; provisional, L5b/L5c) the required rate itself predicts zero; under R-d′ (the 15,556 as within-window crossings, the post's own sense of "fixation"; s_L5 ≥ 0.025 at 350 generations, s\* in (0.02, 0.03] at 20 y and 0.03-0.05 on B10 at 25 y) the zero does exclude the comparator, but only as Day attributes it, and Q275 then fails as an attribution. Shares its root with the internal `non-sequitur`. The observation stands. Day's reported M10 is outside this scope and bites at s_L5 = 0.02 (standing, 25 y) and 0.01 (standing, const, 20 y). reading-dependent: R-e / R-a / R-b / gap → contradicted; R-d′ → supported against the attributed comparator; MA-33 open (under "neither criterion sets the field": contested).

## 6. Counts and wrong numbers

1 BLOCKER (F-1, upholding EVO-82 BLOCKER-5), 3 MAJOR (F-2, F-3, F-7), 5 MINOR (F-4, F-5, F-6, F-8, F-9), 3 NOTE (F-10, F-11, F-12).

**Wrong numbers (old -> right):**
- EVO-82 l.43 and l.107: "s ≈ 0.012 … below s\*" -> 0.0124 in Day's units = **0.025 in L5's**, inside the crossover interval (0.02, 0.03] (standing, both clocks; hard, 20 y).
- L-R11 ground 1 / R-b row: "Day's 0.01" as an R-b value -> **0.02 in L5 units** (the gap).
- L-R13 reopen threshold "s at or above 0.03" -> 0.015 in Day's units.
- Deterministic crossing floor in Day's units (not stated in the record): 0.0126 (350 gen.), 0.0157 (280).
- R4-L5 mainstream strong-class remap "0.023 to 0.32" -> medians, correct; **cell maximum 0.36**.

## Who this helps

*Day:* BLOCKER-5 is upheld. The unit error (F-2) moves his "strong selection" figure from "below s\*" to the crossover. R-d′ is shown to be source-supplied, and the field stays reading-dependent under T2/T3. *Critics:* the value `contradicted` survives on a symmetric ground (F-7) under all but one MA-33 outcome, and it rests on R-e, which L5c cannot disturb. *Both / the audit's own errors:* the factor-2 convention was never checked across five rulings and two reviews. The shown value has carried withdrawn grounds for eight weeks. EVO-82 misdescribed claim C's Statement block (F-8).
