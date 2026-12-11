# R4 H5-internal-bound: H5's internal verdict under each reading of HO-03

**Node:** H5 (`docs/research/claims/H5-hossjer-cost-step.md`), field `internal` (now `non-sequitur`, rationale "15,800 is a rate scaling, not a cost computation (10.5x Haldane's 1,500)"). **Brief:** `research/checks/briefs/A24-A25.md`, section A25 (3846a39); ROADMAP A25. **Gap:** owner. **Inputs:** `R4-H5-fidelity.md` sections 4 and 6 (1b25ea4); `REVIEW-R4-H5-fidelity-check.md` section 3 (f86763a); `R4-X1-verdict-rule.md` (rules 0, C, R1, N, RD); `R4-H-C2.md` l.53-55 and l.106; `R4-X1-rescore.md` l.49. **This file proposes a value and scope text. It edits no field and touches no shared file.** It gets a D-54 check next session (brief).

**Held material.** `sources/raw/H5-2026-12-11/hossjer.pdf`, sha256 `9d9c8699153bffcb0c0ada26df6b07bb15f1168a6b4e868356df5a8fe4d7e463` (re-hashed 2026-12-11; equal to the HO-1 pin). A fresh read-only `pdftotext -layout` extraction into the scratchpad has sha256 `b623f4d6…7c7aa321`, the same as the fidelity write-up's and the D-54 check's, so every `l.` below is the same line in all three files. PDF date: 2026-09-14 (Dembski's post); the file has no date of its own.

**Pre-registration status: none.** This is a reading re-score plus arithmetic, not a run. Before writing, the analyst had read the PDF passage, the fidelity write-up and its check. The criterion is the verdict rule as written (sections 0, C, R1, N, RD); nothing here was predicted in advance. All numbers in section 4 are **post hoc and descriptive**. They were computed in one local process (`research/.venv/bin/python -I -c …`) from inputs already in the claim file or in Hössjer's text.

## 1. What is scored

Rule S1 scores the Statement quotes and the Formal-statement chain. The load-bearing quote is HO-03 (p.3 §2, l.120-123):

> "In context of the MITTENS equation, it implies that the number of fixations with a selective advantage along the supposed human lineage is far less than what equation (4) predicts, perhaps more in line with equation (3)."

Its conclusion is HO-06 (p.3 §2, l.127-129, printed as found):

> "I agree with this conclusion, also after adjusting the MITTENS equation for the different mutation rates of humans and E. coli. according to equation (3)."

The premise is q1 (l.115-117), together with l.118-120:

> "Vox Day convincingly argues that if many nucleotides at which fixation takes place have a selective advantage (so that natural selection acts on all these mutations) there is a reproductive cost of having many fixations going on in parallel. Consequently, a larger genome does not necessarily imply a correspondingly larger number of fixations. This cost argument is an instance of Haldane's dilemma, formulated by the well-known population geneticist J.B.S Haldane in 1957.3"

Footnote 3 (l.140) cites "Haldane, J.B.S. (1957). The Cost of Natural Selection. Journal of Genetics 55, 511–524." The primary is not held. The audit's 1/300 figure comes from the Nunney 2003 relay (claim H).

**Rule text applied** (`R4-X1-verdict-rule.md`):
- Definition 0: "**Author's own inputs and premises** = what the quoted source states, plus text the claim itself cites."
- N: "A conclusion is a `non-sequitur` if, with the author's stated premises and model: … **N2d** it is stronger than the premises support". N1: "A disagreement about whether a premise is true is external, not a non-sequitur."
- R1: the slip is an error "if, and only if, the correction: (i) moves the stated conclusion by more than 25%, or flips it (a sign, an inequality, a match that becomes a mismatch)". Definition 0 lists "a bound" as one kind of stated conclusion.
- RD: "The claim file's verdict field takes the value under the **most charitable reading** … defined as the reading under which the speaker's *quoted statement* is most defensible (closest to literally true, best supported) … It is **not** the reading that yields the best verdict for the speaker."

**The current basis.** X1 scored H5 under N2d: "15,800 is a rate scaling, not a cost computation (stays)". The "Charitable reading tried" column says "attempted: no ambiguous referent" (`R4-X1-rescore.md` l.49). R4 H wrote: "15,800 is 10.5x Haldane's own 1,500 … so the cost step is unsupported by the Haldane arithmetic" (`R4-H-C2.md` l.55).

## 2. The text that bears on "(3)": bound or estimate

| For R-bound (eq. (3) is an upper bound) | For R-estimate (eq. (3) is the expected count) |
|---|---|
| l.47-49: "is far less that the required 20 million. This is achieved by introducing an upper bound 𝐹max (the maximum number of fixations) of 𝐹" | l.122-123: "far less than what equation (4) predicts". This treats an 𝐹max output as a prediction. |
| l.64: "would be an upper bound for 𝐹"; l.68: "Day multiplies the upper bound of 𝐹 with the turnover rate 𝑑" | l.179-180: "very close to the second extended MITTENS equation (4). Can we explain the similar values of 𝐹 obtained from equations (4) and (5)?" |
| l.92: eq. (2.3), his "(3)", is written "𝐹max = … = 15, 800" | l.202-204: "the similar output of the two equations indicates that the empirically determined fixation rate of 𝐸. 𝑐𝑜𝑙𝑖 agrees quite well with what the neutral theory would predict". Here eq. (4) is used as an estimate and matched against the neutral count. |
| l.99: "This is a lot larger than the previous upper bound 127 of 𝐹" | l.123: "perhaps more in line with". "In line with" is a closeness phrase, not a bound phrase. |

The text uses both senses: the label is a bound throughout §2, and the §3 use treats the outputs as estimates. Both readings are plausible. The fidelity write-up and the D-54 check both judged R-bound the more defensible reading of HO-03 (check §3: "l.48, l.92 and l.99 all call 𝐹max a bound").

## 3. Readings and the internal verdict under each

| Reading | What HO-03's second clause asserts | Verdict | Basis |
|---|---|---|---|
| **R-bound** | The selected count is at most of the order of eq. (3), 15,800, rather than bounded only by eq. (4), 10.3 million | **`holds`** (scoped) | On the cited basis (definition 0: Haldane 1957, 1/300 via the Nunney relay) the count is ≤ 1,500 (675 with d). That satisfies "≤ 15,800" and is far below 10.3 million. The bound is looser than what the cited premise gives, so it is not "stronger than the premises support" (N2d is not met). R1: correcting 15,800 toward 1,500 tightens a true bound in the author's favour and flips no inequality. HO-06's conclusion follows (15,800 is 1,266x below 20 million; 1,500 is further below). |
| **R-estimate** | The selected count is about 15,800 | **`non-sequitur`** (N2d; the current value) | The figure comes from a mutation-rate scaling (eq. 2.3, factor 125). No cost step produces it. The cited Haldane gives 1,500, so 15,800 is 10.5x that (23.4x against 675). R1 epsilon is 9.53 (953%), far over 25%. The final HO-06 conclusion does not flip under this reading: it holds a fortiori, because 1,500 is further below 20 million than 15,800. The error is in the intermediate figure HO-03 states. |
| R-order (sensitivity; a looser R-estimate) | The count is of the order 1e4. This is the claim file's own "Pre-registered prediction" line: "of the order 1e4, between 1,500 and 15,800". | `non-sequitur` | On the RH6-style 3x band fixed here (5,267 to 47,400), Haldane's 1,500 and 675 fall outside. Day's Term 3 (H1) at 450,000 generations, 11,512, falls inside, but Hössjer does not cite Term 3. Against Term 3, epsilon is 37%, which is still over 25% (section 4). |
| R-hedge (on the force of "perhaps", not on what "(3)" refers to) | Only "far less than equation (4)" is asserted; the "(3)" clause is a flagged conjecture (N4: scored on its arithmetic only) | `holds` | 1,500 is 6,878x below 10.3 million; 127 x 125 = 15,875 reproduces. This reading probably fails R1d's bar ("marked unresolved at the number itself"; "a general disclaimer … does not count"), so it is reported and does not set the field. It gives the same verdict as R-bound. |

**Which reading sets the field (RD).** HO-03 is closest to literally true under R-bound, where every cost-based figure in the record satisfies it (section 4). Under R-estimate it is off by 10.5x. RD therefore puts R-bound's verdict in the field. This is not a choice of the best verdict for Hössjer: the two criteria coincide here, and the textual support for R-bound (section 2, left column) is independent of the verdict.

## 4. Arithmetic (post hoc, descriptive; one local process)

| Quantity | Value |
|---|---|
| eq. (2.2) 9e6 x 0.45 / (20 x 1,600) | 126.56 |
| eq. (2.3) x 1.25e-8 / 1e-10 | 15,820 (printed 15,800) |
| eq. (2.4) x 3e9 / 4.6e6 | 10.32 million |
| Haldane over 450,000 generations at 1/300; with d = 0.45 | 1,500; 675 |
| same over 325,000 generations (Day's papers); with d | 1,083; 487.5 |
| Term 3, 0.45 / (2 ln 6600) per generation (H1), over 260,000 and 450,000 generations | 6,652; 11,512 |
| 15,800 / 1,500; 15,800 / 675; R1 epsilon against 1,500 | 10.53; 23.41; 9.53 |
| 15,800 / 11,512 (Term 3 at 450k); epsilon | 1.372; 0.372 |
| 10.32 million / 1,500; / 675 | 6,878; 15,285 |
| eq. (3) across human mu 1.1e-8 to 1.5e-8 and E. coli mu 1e-10 or 8.9e-11 | 13,922 to 21,331 |
| 3x band around 15,800 | 5,267 to 47,400 |

**R-bound robustness.** Every cost-based selected-count figure in the record is ≤ 15,800: 487.5, 675, 1,083, 1,500, 6,652 and 11,512. So is the lowest eq. (3) value across the input ranges, 13,922. The R-bound verdict therefore does not depend on which cost figure is used, and it does not depend on the uncited E. coli rate (rule F's issue, already scored in `fidelity`). **R-estimate robustness.** No cost figure in the record is within 25% of 15,800. The nearest is Day's own Term 3 at 450,000 generations, 37% below. Hössjer does not cite it, and it uses s_max = 1 and Ne = 3,300 (H1).

## 5. Proposed value and scope (no field edit)

```
internal: "holds"   # reading-dependent: R-bound (most defensible; eq. (3) is labelled F_max, "upper bound", l.48, l.64, l.92, l.99) -> holds: on the cited Haldane 1957 (1/300 via Nunney relay; primary not held) the selected count is <= 1,500 (675 with d), inside "<= 15,800" and far below 10.3M; a loose bound is not stronger than its premises (N2d not met); R1 no flip. R-estimate (count ~ 15,800; "what equation (4) predicts", l.122; section 3 uses F_max outputs as estimates) -> non-sequitur (N2d; 15,800 is a rate scaling, 10.5x Haldane's 1,500, epsilon 953%). R-order (1e4) -> non-sequitur; R-hedge -> holds (R1d bar likely not met). Hössjer's text has no cost computation. R4 H5-internal-bound.
verdict_scope:
  internal: "under R-bound (eq. (3) read as the upper bound it is labelled); the magnitude rests on the cited Haldane 1957, not held, relayed 1/300; Hössjer computes no cost"
```

If the D-54 check or the owner rejects R-bound as the most defensible reading, the field stays `non-sequitur` and gains the `reading-dependent:` comment with the same table. Either way H5 becomes a reading-dependent verdict, which RD counts separately. The counts are the operator's job and are not touched here. The external verdict (`contested`, conditional on h, R, K and horizon) is unaffected: whether hard selection held in the human lineage is N1, external.

## 6. Steelman sections

### 6.1 Day / ally side (Hössjer)

The strongest case for `holds` starts from the text. Hössjer introduces every MITTENS quantity as a bound: "an upper bound 𝐹max (the maximum number of fixations)" (l.48), "the upper bound of 𝐹" (l.68), eq. (2.3) written "𝐹max" (l.92), and "the previous upper bound 127" (l.99). A reader who takes "(3)" to mean 15,800 fixations as an expected count reads a symbol the author never used for an estimate. On that text, HO-03 says that selected fixations respect the mutation-rate-adjusted bound and not the genome-adjusted one, for the reason given in the same paragraph (l.118-119). Every cost figure the audit holds sits under that bound: Haldane's 1,500, Haldane + d's 675, Day's 487 and 1,083, and Day's Term 3 at 6,652 or 11,512. A true bound that is looser than the premise needs is the opposite of N2d: the conclusion is weaker than its premises support, not stronger. R1 agrees. Replacing 15,800 by 1,500 tightens the bound in Hössjer's favour and flips nothing, and his stated conclusion (HO-06, MITTENS stands for selected fixations) holds under every figure. Keeping the mutation-rate scaling while denying the genome-length scaling also works against him: it loosens his bound 125-fold toward McCarthy's objection, which is a conservative move, not a convenient one. "Perhaps" marks the clause as tentative, as R4 H3 already recorded ("'Perhaps' is a hedge, not a target"). The 10.5x rationale was written when the claim title said "near 15,800", a point-value paraphrase that the fidelity check found to be the audit's own error (A5). The X1 rescore recorded "no ambiguous referent" without trying the bound reading. The current verdict therefore rests on the audit's paraphrase, not on Hössjer's text, and rule C exists to stop exactly that. Concession: under R-estimate the `non-sequitur` is fair, and his text contains no cost computation at all.

### 6.2 Critic side

The strongest case for keeping `non-sequitur` is that R-estimate is not a strained reading: Hössjer uses it himself. In the same sentence, eq. (4) is "what equation (4) predicts" (l.122-123). In §3 he compares the outputs of eq. (4) and eq. (5) as "similar values of 𝐹" (l.180) and draws an empirical conclusion from their agreement (l.202-204), which only makes sense if 𝐹max outputs are estimates. "Perhaps more in line with" is a closeness phrase. A count 10.5x below 15,800 is not "in line with" it, and under a 3x band fixed in advance (5,267 to 47,400) Haldane's 1,500 is outside. R-bound also comes close to emptying the clause: any count from zero to 15,800 satisfies it. Charity that turns a quantitative statement into a near-tautology is not obviously "best supported". Second, the bound's own warrant fails on his model. The cost argument at l.118-119 blocks scaling by genome length because more targets do not mean more parallel selected fixations. Mutation rate is the other factor of the same supply: his own eq. (3.1) multiplies 𝐿 and 𝜇 together. The cost logic that removes 𝐿 removes 𝜇 just as well, and that leaves eq. (2.2)'s 127, which Haldane's 1,500 exceeds. So "(3)" has no cost warrant as a bound for selected fixations: a true conclusion reached by a step that does not follow is still a gap in the argument. Third, under R-bound the verdict `holds` exists only because the audit imports a number Hössjer never writes (1/300) from a primary nobody has read (Haldane 1957, relayed through Nunney). Definition 0 lets cited text count, but here the cited text is not in hand, and an internal `holds` resting on an unheld relay is weaker than the comment admits. Concession: under R-bound the specific rationale "10.5x Haldane's 1,500" shows nothing, because 1,500 satisfies the bound. The case for `non-sequitur` under R-bound would have to rest on the 𝐿-versus-𝜇 asymmetry, which the current rationale does not state.

## 7. Who this helps

**Day / ally side.** Under the reading the rule says sets the field, Hössjer's cost step holds on his cited basis. The 10.5x comparison that carried the verdict since R4 H compared Haldane's figure with a bound, and the X1 charity column missed the referent. His final conclusion (HO-06) holds under every reading, including R-estimate.

**Critic side.** Under R-estimate and R-order the `non-sequitur` stands at 953% (37% even against Day's own Term 3). Hössjer uses the estimate sense himself in §3. His text contains no cost computation. The 𝐿-versus-𝜇 asymmetry is a gap in the warrant for "(3)" under either reading, and it is new in this file. Under R-bound the verdict leans on the unheld Haldane 1957.

**Both / the audit's own errors.** (1) X1 (`R4-X1-rescore.md` l.49) recorded "attempted: no ambiguous referent" for H5. "(3)" has two plausible referents, so rule C was not applied. (2) The rationale "15,800 is 10.5x Haldane's 1,500" and "unsupported by the Haldane arithmetic" (`R4-H-C2.md` l.55) assume R-estimate without saying so. Under R-bound the Haldane arithmetic supports the bound. (3) The claim file's "Pre-registered prediction" line ("of the order 1e4, between 1,500 and 15,800") builds R-order into the audit's own framing. (4) H5 is not yet counted as reading-dependent.

## 8. Open

- The D-54 check: is R-bound the most defensible reading given l.122 and l.179-204 (section 2, right column)?
- Should the 𝐿-versus-𝜇 asymmetry (section 6.2) be scored? It is an argument about the warrant for "(3)". Under R-bound it does not change the stated bound's truth. Whether a true conclusion with a failed warrant is N2d is not settled by the rule text.
- If R-bound is adopted: the claim file's Check paragraph, the R4 H line 106 summary and the "Pre-registered prediction" line need wording updates; the argmap needs a defeater for each reading, both sides (RD). That is operator work.

## 9. Things that looked wrong (for the check to rule on)

- R-hedge's status under R1d and N4: "perhaps" qualifies the clause, not a number. This file treats R-hedge as reported but not field-setting.
- Term 3 in R-order and R-estimate is scaled to 450,000 generations by this file (post hoc). H1 states it over 260,000. Hössjer does not cite it.
- RD's text puts the most-defensible reading in the field even when it relies on an unheld cited source. Whether that should be `holds` or `pending` (cited primary not held) is not addressed by RD or N; this file proposes `holds` with the scope text saying so.
