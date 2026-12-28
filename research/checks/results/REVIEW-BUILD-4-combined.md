# REVIEW-BUILD-4-combined: the guide scene

Reviewer: fresh reviewer instance (Paperclip EVOA-165), 2026-12-28. Brief: `research/checks/briefs/BUILD-4-reviewer-1.md` (d536f34). Build item 3a, step 1 (`docs/research/BUILD-LIST.md`; owner, D-77). Moves no verdict field. One combined review (D-40).

Reviewed: `docs/guide/scene.html` and `docs/guide/math.js` at 84e093f (branch head 36c48cb). Tools: Google Chrome 148 headless (`--dump-dom` and `--screenshot`, one process at a time, each under a minute) at 1366x768 and 390x844, using every shortcut in the brief and all seven "Make it work" ways on both settings of "Finished only". Arithmetic was done with `research/.venv/bin/python -I` (one line, under a second). **Limit:** in a headless capture the jar beads are still falling, because the resize resets them and animation frames do not advance. So the fill levels are judged from the page text and the code, not from the pictures. Only layout that does not move is reported from the screenshots.

**Overall:** the scene is good. It is clear, and fair in most places. Its story numbers are right. "What breaks?" is a strong idea, and most of its ticks and crosses are right. One part is wrong: **"Finished only"**. Its formula has the right *shape*. It is the coalescent expectation for differences fixed in both species, and it is right to keep all of the older variation. But it takes 2.73 million unfinished changes out of the prediction and 4.84 million out of the target. Those two numbers measure the same thing, so they must be equal. Because they are not, every fill is about 7 points too high. The button is offered as *Day's* reply, yet it raises the critics' fill (74.5% → 77.4% at 65,000 ancestors). It also gives the critics a cross for a view they do not hold, and its colour key does not add up to its headline (67% against 77%). Fix that and the scene is close.

| Severity | Count | Ids |
|---|---|---|
| BLOCKER | 0 | |
| MAJOR | 4 | B4-01 to B4-04 |
| MINOR | 15 | B4-05 to B4-19 |
| NIT | 4 | B4-20 to B4-23 |

Shorthand used below: μL = 1.2e-8 × 2.8455e9 = **34.146** new changes per copy per generation. L = 35e6 / 0.0123 compared letters, the same as `comparedLetters()` in `math.js`. T = 252,000 generations.

---

## 1. Correctness

### 1.1 Question 1: "Finished only"

**What the scene computes** (l.51-54): new and finished = 2 × μL × (T − 40,000), with the lag fixed at 4 × POP and POP = 10,000 on both sides. Older variation is all kept, at 4·N·μL. The target is 0.0106 × L = **30.16 million** (M-010).

**Derivation.** Take one human copy and one chimp copy. On the coalescent, the expected number of differences per letter is D = 2μT + 4N_anc·μ (M-219; B6 forward simulation "within ~0.3%"). Now look at *all* humans. Their common ancestor lies t_H generations back, with E[t_H] ≈ 4·Ne_human (1 − 1/n). Likewise t_C for chimps. A mutation on the sampled human branch below t_H is still varying among humans. Every mutation above t_H, both those on the line up to the split and those on the ancestral segment, is a difference fixed between the species. So:

  expected fixed differences = 2μT + 4N_anc·μ − μ(t_H + t_C) ≈ 2μ(T − 4Ne) + 4N_anc·μ  (with Ne_human = Ne_chimp = Ne).

That is the scene's formula. The M-201 "empty pipe" lag (μL(T − 4Ne), mean fixation time 4Ne, M-203) and the present-day within-species variation are **the same quantity**. Two conditions apply: t_H and t_C must be below T, and Ne must be the post-split species size, not the ancestral one.

- **Keeping all the older variation: right.** The ancestral segment lies above both species' common ancestors, so all of it is fixed difference. The M-219 record says the same of CSAC: "CSAC's 14-22% 'polymorphism' corrects for present-day within-species coalescence, not for the ancestral t2 term: the 1.06% 'fixed' still contains ancestral sorting" (`docs/research/math/records/M-219.json`, reproduce_notes).
- **Lowering the target: right in principle.** If unfinished changes leave the prediction, they must leave the count too. CSAC 2005 is explicit that the count contains them: "The differences between one copy of the human genome and one copy of the chimpanzee genome include both the sites of fixed divergence between the species and some polymorphic sites within each species" (CSAC 2005, Nature 437:69, main text, "Nucleotide divergence"; `quotes-literature.md`). The same goes for "Single-nucleotide substitutions occur at a mean rate of 1.23% … with 1.06% or less corresponding to fixed divergence between the species" (ibid., introduction).
- **But the two subtractions differ.** The model removes 2 × 34.146 × 40,000 = **2.73 million**. The target removes 35 − 30.16 = **4.84 million**. Under the derivation they are one quantity, so the gap of 2.11 million, or 7.0% of the 30.2 million line, is an error that always favours the critics' fill (B4-01). At μ = 1.2e-8, CSAC's lower share (14%) means Ne_human + Ne_chimp ≈ 4.84e6 / (4 × 34.146) = **35,400**, a lag of about 70,800 generations a side. Its upper share (22%; fixed 27.3 million) means about 56,400.
- **What 10,000 on the chimps' side does.** It is the main reason the subtraction is too small. Prado-Martinez 2013 Table 1 (`parameters.yaml` `Ne_histories`) gives chimpanzee Ne at the low-μ end of 1.95e4 for western, 4.87e4 for central and 6.18e4 for common chimpanzees, against 1.62e4 for humans. That is about 4% more at 1.2e-8. A chimp-side lag of 4 × 10,000 is therefore 2 to 6 times too short. At the common-chimpanzee value, 4Ne ≈ 257,600 > T, so the condition t_C < T fails and "finished on the chimp side" is close to nothing. That is a fair Day-side caution (§2). The cure is not a second slider. Take the unfinished count from the data the target already uses, so both sides of the comparison use one number (B4-01).
- **What Day would object to.** See §2. In short: his own comparison removes the lag from the prediction only and keeps 35 million (Z22903977 §3, claim B6a). At 65,000 ancestors that gives **66.7%**, and the scene never shows it. His blog's "full, but much shorter" pipe of 228,000 generations (B1d; `parameters.yaml` `day_b1d_implied`, verified: false) would leave only 1.64 million new finished changes. The critics' answer to both is in the record. Pairwise divergence is not reduced by the empty-pipe term (M-201 critic position; R4 B1c/B4a). Also, today's diversity caps the lag: a 228,000-generation lag on both sides would mean 15.6 million unfinished changes, against 4.8 to 7.7 million seen.

**Fill at each ancestor size** (python -I; "consistent" means the same 4.84 million is taken from both prediction and target):

| Ancestors | Every difference (vs 35M) | Scene, finished only (vs 30.2M) | Consistent finished (vs 30.2M) | Day's way (finished model vs 35M) |
|---|---|---|---|---|
| 10,000 | 18.58M, 53.1% | 15.84M, 52.5% | 13.74M, 45.5% | 45.3% |
| 65,000 | 26.09M, 74.5% | 23.36M, **77.4%** | 21.25M, **70.5%** | 66.7% |
| 132,000 | 35.24M, 100.7% "matches" | 32.51M, 107.8% **"too many"** | 30.40M, 100.8% "matches" | 92.9% |
| 198,000 | 44.25M, 126.4% | 41.52M, 137.7% | 39.42M, 130.7% | 118.6% |

When the subtraction is consistent, **the gap in beads is the same in both modes** (8.91 million at 65,000). Only the percentage changes. "Make it work → more ancestors" then needs 130,000 in both modes. The scene asks for 130,000 and 115,000. That is the honest lesson of "Finished only": it moves the critics' percentage down by about 4 points, toward Day, but it does not close or open the gap.

### 1.2 Question 3: "What breaks?" at the default and for every way

Read back from the page (headless dump). A cross or tick in **bold** is one this review disputes.

| State | Day | Critics | Published studies |
|---|---|---|---|
| Day default (1,322; 205M) | ✔ | ✘ reject a bacteria pace | **✔ allow this much time** (B4-14) |
| Day way 1 (813 per gen.; 205M) | ✘ 1.1 million times faster | ✘ | ✘ imply about 34 per generation (right, but see B4-05) |
| Day way 2 (69 per gen.; 17.5M) | ✘ 92,000 times faster | ✘ | ✘ (right: 69 > 34) |
| Day way 3 (6.8 trillion years) | ✘ 6.3 My | ✘ pace; 6.3 My | ✘ 490 × age of the universe (right) |
| Critics default (65,000; every difference) | ✘ 10,000; would not finish | ✔ | ✔ |
| Critics default, finished only | ✘ 10,000 | **✘ "say a difference counts whether or not it finished spreading"** (B4-03) | ✔ |
| Crit way 1, more ancestors (130,000 / 115,000 fin.) | ✘ | **✔ "none of their numbers broken"** (B4-07) | ✔ |
| Crit way 2, more time (9.56 My / 8.79 My fin.) | ✘ | ✘ 6.3 My | ✘ 5.5 to 8 My |
| Crit way 3, faster mutation (103 / 99 per baby) | **no cross for μ** (B4-06) | ✘ about 75 | ✘ 64 to 90 |
| Crit way 4, 8 My and 95,000 (34.8M; 32.1M fin.) | ✘ | ✘ 6.3 My | ✔ |

**Code-read faults the shortcuts do not reach:**

- The "published" cross on the Day side fires whenever the pace is faster than one per generation (l.221 `p.pace<1`). It even fires at 2 to 34 per generation, which is inside the rate it cites (B4-05).
- Day's pace band is 909 to 1,587 (`ltee.gens_per_fixation`: `day_ara_plus2` 909, `day_23105291_strict_nonmutator` 1,587). Setting his own 2019 figure of 1,600 crosses Day out (B4-08).

**Bands sourced?**

- 5.5 to 8 My: yes (M-002: Yoo 2025 5.5 to 6.3; Scally 2012 5.5 to 7; Langergraber 2012 "at least 7-8").
- 64 to 90 per baby: yes, as Keightley 2012 Table 1 (1.0 to 1.4e-8, `parameters.yaml` `pedigree_human` note) × 6.4e9 = 64.0 to 89.6.
- 35,000 to 198,000 ancestors: half sourced. 35,000 is Hobolth's lower bound (M-219 record) and 198,000 is Yoo's HCB value. But Yoo's values have not had the ×1.042 rate conversion the record has held since 2026-12-27, which turns 198,000 into 206,000 (B4-09).
- The "about 75" band (67 to 84) and the 4% "same" tolerance are the page's own choices. They are not labelled as such (B4-22).

### 1.3 Question 6: numbers, recomputed

| Shown | Recomputed | OK |
|---|---|---|
| 252,000 / 1,322 = 191 changes; "one every 33,000 years" | 190.62; 1,322 × 25 = 33,050 | ✔ |
| 205 million needed, "1.1 million times too few" | 205e6 / 190.62 = 1,075,445 | ✔ |
| Single letters 17.5M, "92,000 times" | 91,806 (Day prints 91,600 from 191) | ✔ |
| 1 bead = 293,000 (Day) / 50,000 | 205e6 / 700 = 292,857 | ✔ |
| Chance alone: 17.2 million of 35 million, "half full" | 2 × 34.146 × 252,000 = 17.21M; 49.2% | ✔ |
| Maths tab: "2 sides × 34 per generation × 212,000 = 14.5 million" | 14.48M | ✔ |
| "4 × 65,000 ancestors × 34 = 8.9 million" | 8.878M | ✔ |
| Critics' default 26.1M, 75% / finished 23.4M, 77%; "2.7 million unfinished" | as §1.1 | ✔ as arithmetic; the 77% is B4-01 |
| Key at finished only: 25% + 21% + 21% | of 35M, not of the 30.2M line: sums to 67%, beside "77%" | ✘ B4-02 |
| Key at 10,000: 4% + 25% + 25% | 3.9 + 24.6 + 24.6 = 53.1%, but the rounded parts sum to 54% | NIT B4-20 |
| Way 1 (critics) 130,000; way 2 9.56 My; way 3 103 per baby; way 4 34.8M | 130,250 → 130,000; 382,500 gen. × 25; 76.8 × 1.3416; 21.85 + 12.98 | ✔ |
| Day way 3: 490 × age of the universe | 6.775e12 / 13.8e9 = 491 | ✔ |
| "Only 1 new change in 20,000 ever spreads" | 1/(2 × 10,000) | ✔ (tied to POP = 10,000) |

Compared with `math.js`, L, μ, 1,322, 205M, 17.5M, 6.3 My and 25 all match. The differences:

- `math.js` gives the critics N_anc = 132,000. The scene uses 65,000 and now calls 132,000 "the gorilla one" (B4-19).
- The `math.js` note on N_anc says Yoo's rate is one "which the audit has not recorded". That has been out of date since 2026-12-27 (`yoo_2025_mu_rescaling` 1.042).
- `math.js` has no finished-only function. Step 3 must add one, with the fix in B4-01.

### 1.4 Question 5: links

| Where | Link | Fits? |
|---|---|---|
| Part 2 note "The maths" | M-001 (252,000 / 1,322 = 190.6) | ✔ |
| Part 2 note "The count" | M-009 (composition of 410M / 205M) | ✔ for 205M. The 17.5M in the same note is M-008 and is not linked (B4-12) |
| Part 4 note "The maths"; crit maths rows | M-219 (D = 2μT + θ_anc) | ✔ |
| Part 4 note **"The 10,000"**; Ancestors knob | **M-211**: "Circularity of Ne = 10,000: it comes from theta = 4 Ne mu, which presupposes k = mu" (used by B3h, C5) | ✘ A different argument. Day's 10,000 as the *ancestral* size is in M-219 ("Day: 4 x 1e4 x 1.2e-8 x 3e9 = 1.44M") and claim B6a (B4-12) |
| Pace knob | M-003 (G_f provenance, 1,322 among others) | ✔ |
| Count knob | M-009 | ✔ (M-008 for the 17.5M choice) |
| Years, generation | M-002 | ✔ |
| Baby knob | M-212 (Hancock 76.8; Nesslig20 75) | ✔ |
| Day maths: needed | M-009 / M-008 by count | ✔ |
| Day maths: dispute | M-103, M-713 | ✔ |
| Crit maths: new (every / finished) | M-219, M-212 / M-201, M-203 | ✔ |
| Crit maths: already there | M-219, M-202 (start state) | ✔ |
| Found today | M-010 (1.23%, ≤1.06%, 35M) | ✔ |
| 1 in 20,000 | M-209 (fixation probability 1/(2N)) | ✔ |

All fifteen ids exist in `tree.html`, and `tree.html` opens the node named in the hash (l.435-438).

---

## 2. Day-side steelman

The strongest honest case for Day against this scene:

1. **"Finished only" is billed as his reply and then turned against him.** The critics' tab says "Day replies: in limited time, many would not finish spreading (try 'Finished only')". A visitor who tries it sees the critics' jar *rise* (74.5% → 77.4%), and at 132,000 it goes from "matches" to "too many". Both results come from the mismatched subtraction (B4-01), not from Day's argument. Done right, his point moves the percentage his way, by about 4 points at 65,000.
2. **His own comparison is never shown.** Day & Athos remove the lag from the prediction and compare with every difference: "At Nₑ = 10,000 and μ = 1.2 × 10⁻⁸, this yields approximately 1.44 million differences across the genome, less than half of the 2.4 million fixations the empty-pipe correction removes from the naive prediction" (Z22903977, Day & Athos, 2026-09-22, p.3 §3; claim B6a). The audit scores that sentence as an arithmetic error (B6a internal). But the *comparison* deserves to be on screen, with the critics' reply next to it (§3, point 2). At 65,000 it gives 66.7%.
3. **Ancestor size is the critics' free variable.** At Day's 10,000 the model gives about half the count. The record credits this to him: "at Ne = 1e4 the model gives d = 0.65%, about half the observed 1.23%, so the reconciliation depends on a large Ne_anc" (B6a, R4 B4a). No critic has given a number: "The critics' side has not computed the θ term from Yoo's Ne in print" (B6a, Responses). Yet "What breaks?" gives the critics a tick at any ancestor size, including the 130,000 that "Make it work" picks to fill the jar (B4-07).
4. **The published ancestor sizes come with their own split times and rates.** "Hobolth also reports a younger split (4.1 My) than CSAC's 6-7 My, and the papers' parameters are not mutually calibrated" (M-219 record). The scene's "they come from different studies" says this, but only in "What breaks?". Part 4's "It fits" at 132,000 does not (B4-10).
5. **The best-sourced human-chimp ancestor overshoots.** Yoo's 198,000 gives 126% (130% after the ×1.042 conversion). The critics' simple sum does not fit at the study's own human-chimp value. The scene says "overfills". It could say plainly that this counts against taking the sum at face value, for both sides.
6. **The chimp lag is Day's best technical point here.** Chimpanzee Ne is larger than human Ne (Prado-Martinez 2013 Table 1). At the pedigree rate the common-chimpanzee 4Ne is about 257,600 generations, longer than T. So "finished on the chimp side" may be near zero. The scene's 4 × 10,000 hides this. Anchoring the unfinished count to CSAC's measured share (B4-01) is the fair way to handle it, and it should say so.
7. **His case on the Day tab is not the one he makes.** "1,322 was measured in a real experiment, and already includes changes that overlap" is M-713's reading. His headline argument is the ceiling: "Whatever number the LTEE produces, it is the empirical ceiling on what evolution can accomplish when every tool in its kit is deployed simultaneously under ideal conditions" (MITTENS 3.0, Z23003785, 2026-09-28, p.2; claim A2e). It is missing (B4-11).
8. **His own pace readings are crossed out.** 1,600 (2019) gets "Day ✘ measured 1 per 1,322" (B4-08).
9. **Part 4's "Day replies" is about finishing, not ancestors.** His reply on ancestors is the B6a line: "The ancestral polymorphism objection is not merely trivial. It is a rounding error." (Z22903977 p.3 §3). It is short and quotable (B4-15).

## 3. Critic-side steelman

The strongest honest case for the critics against this scene:

1. **They are given a cross for a view they do not hold.** "✘ Critics say a difference counts whether or not it finished spreading" (finished-only mode). It is a critic who raises the fixed-versus-all point: "since they use one (or a few) reference genomes, not all of the differences they identified between genomes are actually fixed in either the human or chimp populations" (Nesslig20, PS-03, post 1, retrieved 2026-10-05). They object to subtracting unfinished changes *from the prediction only*. A like-for-like finished comparison breaks none of their numbers (B4-03).
2. **Their answer to "would not finish" is missing.** In every-difference mode Day gets a cross for "says many changes would not finish in time", but the reason is not given. Unfinished changes are still differences between one human and one chimp copy, so pairwise divergence is not reduced by the empty-pipe term (M-201 critic position; R4 B1c/B4a; B6 external `supported`, forward simulation within ~0.3%). That one sentence is the critics' strongest reply in this scene.
3. **"What breaks?" gives Day a tick he has not earned.**
   - In way 3, faster mutation, the critics are crossed for 103 per baby, but Day is not, though he states μ = 1.2e-8 (B6a statement) (B4-06).
   - On the Day side, "Published studies ✔ allow this much time" sits beside a pace about 45,000 times slower than the published neutral rate of about 34 per generation. The row checks time only (B4-14).
   - The published cross fires at 2 to 34 per generation, inside that rate (B4-05).
4. **Their case on the Day tab lacks its numbers.** "Bacteria are the wrong guide" is a slogan. The record has the numbers. Neutral changes fix at the mutation rate, k = μ (M-212 critic position), about 34 a generation here. The human mutation supply per generation is about 93,659 times the LTEE's on Day's own stated factors (A2e formal statement, derived). Recombination lets many changes spread at once (A2e R4 GAP-04). A2e's external field is `contested, leaning contradicted`. The page could show the word "contested" (B4-11).
5. **Their case on the ancestors tab lacks the full-pipe statement.** "The 'pipeline' would have been full from the X generations preceding that point in time" (Mansfield, YouTube comment, terminus ante quem 2026-10-01; claim B6). Day's later concession is "The pipeline was full, but it was much shorter" (B1d). The scene's "Some are older than the split" is a thin version of both (B4-15).
6. **The yardstick switch makes the critics look worse than they are.** Part 2 ends on "205 million" per side and Part 3 says "17.2 million of the 35 million". A visitor who sets 17.2 against 205 sees a 12-fold gap that does not exist. The like-for-like figures are 8.6 million against Day's own 17.5 million single letters per side (B4-13).

Where both sides' steelmen conflict, it is over **finished only**. Day wants the unfinished changes out of the prediction. The critics want them out of both the prediction and the count, or out of neither. The record supports the critics on the method (M-219 record; CSAC quote above). It supports Day on the size of the effect in percent: a few points his way, not a reversal. The fix in B4-01 and B4-02 shows both.

---

## 4. Question 4: the 132,000 near-match

The labels are now correct (84e093f): the chip reads "Older, with gorillas: 132,000", and the note says 198,000 "overfills" and 132,000 is "an older ancestor, shared with gorillas too". But the headline is still **"It fits"**, in large type. Its body text ("It matches, but that is not proof. Pick a different number of ancestors and it stops matching.") gives a weak reason. The real reason is that 132,000 belongs to a different, older ancestor. A visitor will remember "It fits". The phone layout makes it worse, because the jar label "Line: 35 million we find today" sits over the second line of that text (390x844 screenshot). Fix: B4-10.

## 5. Question 7: as a visitor

- **Good:** the walk, the pull-back to 205 million and the jar are memorable and honest. "What breaks?" is the best idea on the page: it makes the visitor see that every fix costs someone a number. Day and critics are given matching phrases ("Day replies", "Critics reply") in most places.
- **Confusing:**
  - The yardstick switch from 205 million per side to 35 million both sides (B4-13).
  - "New changes per baby about 77" next to "2 sides × 34 per generation" in the maths tab, with no bridge between them (B4-16).
  - The key that does not add up to the headline (B4-02).
  - "Day replies:" followed on the next line by the study figures, which then read as Day's (B4-15).
- **Slanted:** "Finished only" is pro-critic as built (B4-01 to B4-03). The Day tab's case is thinner than the critics' tab's case (B4-11). The ticks noted in §3.3 lean the other way, toward Day. Net: slightly toward the critics, almost all of it from finished-only.
- **Dull:** nothing. Part 3's "Walk again" is the one place where the visitor repeats the walk without new information until the beads arrive. That is acceptable.

---

## 6. Findings

### MAJOR

**B4-01. Finished only takes different amounts out of the prediction and the target.** The prediction loses 2 × 34.146 × 40,000 = 2.73M; the target loses 35 − 30.16 = 4.84M. Every fill is about 7 points too high (table in §1.1), and 132,000 flips from "matches" to "too many". *Replace* l.53-54 so that the unfinished count comes from the same data as the target:
```js
const POLY=SEEN-SEENFIN;               // 4.84M: today's within-species variation in the one-copy count (CSAC 2005: 1.23% vs ≤1.06%; M-010)
let fin=false;const LAG=()=>POLY/(2*MU*L); // generations a side whose changes have not finished: 70,833 at 1.2e-8 (Ne human + chimp ≈ 35,400)
const doneL=u=>MU*L*(fin?Math.max(0,T*u-LAG()):T*u),pendL=u=>fin?MU*L*Math.min(T*u,LAG()):0;
```
In `ways()` use `lag=f?LAG():0`, computed with the default μ. In `maths()` replace "(the last 40,000 have not finished)" with `'(the last '+n(LAG())+' have not finished: today\'s variation, CSAC 2005)'`, linking M-010 with M-201. The "1 in 20,000" line can stay, as Day's 10,000 illustration, but label it "with 10,000 ancestors". Expected result: 70.5% at 65,000; "more ancestors" gives 130,000 in both modes.

**B4-02. The colour key in finished-only does not add up to the headline.** `keyText` divides by `SEEN` (35M), so it shows 25% + 21% + 21% = 67% beside "this gives 77%". *Replace* in l.243 `pc=v=>Math.round(v/SEEN*100)+'%'` with `pc=v=>Math.round(v/goal*100)+'%'`.

**B4-03. "What breaks?" crosses out the critics for a view they do not hold.** *Replace* l.215:
```js
if(!same(p.N,1e4))D0.push('uses 10,000 ancestors, not '+n(p.N));
if(!p.fin)D0.push('says unfinished changes should not count (critics: they are in today’s count too, so take them out of both or neither)');
```
Delete the `else C0.push('say a difference counts …')` branch. If B4-01 is not fixed, the honest cross for finished-only is on the **Published studies** row instead: "imply more unfinished changes than 10,000 ancestors a side give (CSAC 2005: at least 14% of today's count)".

**B4-04. Day's reply is wired to a button that, as built, argues against him, and his own comparison is not shown.** *Replace* the critics' tab text (ARG.crit, l.195):
> **Critics say:** most changes spread by luck, many at once, on both sides. Some are older than the split, so the two sides did not start out identical.
> **Day replies:** in limited time, many would not finish spreading. Take them out and only 67% fill (at 65,000).
> **Critics reply:** unfinished changes are in today's 35 million too. Take them out of both (try "Finished only") and the gap stays 8.9 million; the jar fills 71%.

The numbers 67%, 8.9 million and 71% are for 65,000 ancestors. Compute them live if the tab should follow the slider. Under the "Finished only" button add one line: `<small>Takes today's unfinished changes out of both the jar and the line.</small>`

### MINOR

**B4-05. The published cross fires inside the published rate.** l.221 `else if(p.pace<1)`. *Replace* with `else if(1/p.pace>1.04*1.2e-8*L)`, and the text with `'imply about 34 chance single-letter changes per generation on our side; this needs '+n(1/p.pace)`.

**B4-06. Day's μ is never checked on the critics' side.** *Add* after l.215: `if(!same(p.baby,76.8))D0.push('uses 1.2 × 10⁻⁸ per letter, about 77 per baby, not '+n(p.baby))` (B6a statement).

**B4-07. The critics are never checked on ancestor size.** They give none (`math.js` `Nanc.critics`: "Our reading, not a critic's figure"; B6a Responses). *Add* a third state, a grey "–" row: `if(side=='crit'&&!same(p.N,DEF.crit.N))` → "– **Critics** give no number for ancestors; this one is not theirs." For way 1, append to the way label: "(130,000 is the number that fills the jar, not a measured one)".

**B4-08. Day is crossed out at his own 2019 pace.** l.213 band 909 to 1,587. *Replace* with `p.pace<909||p.pace>1600`, and the text with "measured 909 to 1,600 generations per change (1,322 in MITTENS 3.0)". His blog's 4,615 is a natural-selection-only reading (`day_ns_only_parallel_max`) and can stay outside the band.

**B4-09. Yoo's ancestor sizes are not converted to this page's mutation rate.** The factor is ×1.042 (`parameters.yaml` `yoo_2025_mu_rescaling`, filled 2026-12-27): 198,000 → 206,000 (129.6%) and 132,000 → 137,500 (102.8%). The slider stops at 200,000. *Replace* the chips and labels with 137,500 and 206,000, and set the slider max to 220,000. Hobolth's 65,000 comes with a 4.1 My split (M-219 record) and its rate has not been checked. Add "(with its own split time)" to its title. Also fix the stale sentence in `math.js` `Nanc.note`.

**B4-10. "It fits" at 132,000 is still the takeaway.** *Replace* in l.167 the headline for 0.93 ≤ f < 1.07 with `N==132e3?'It fits, with the wrong ancestor':'It fits'`. Replace the body with: "It matches, but not as proof. 132,000 is the older ancestor shared with gorillas; the study's ancestor of humans and chimps is 198,000, which overfills the jar. Each study also has its own split time." On phones, move the jar label below the jar or hide it while `#txt` overlaps it.

**B4-11. The Day tab gives Day's case and the critics' reply thinly.** *Replace* ARG.day (l.194):
> **Day says:** 1,322 was measured in a real experiment: bacteria with huge populations, short lives and strong selection. That is a best case, so humans should be slower, not faster.
> **Critics reply:** most changes are neutral and spread at the rate they arise, about 34 a generation here, not one per 1,322. Humans get about 94,000 times more new mutations per generation than the bacteria, and sex lets many changes spread at once. Contested.

Link A2e's objects M-103 and M-713, plus M-212 for k = μ.

**B4-12. Two links are wrong or missing.** *Replace* `ml('M-211','The 10,000')` (l.170) and `REF.N='M-211'` (l.205) with M-219. Day's 10,000 as the ancestral size is in M-219's statement and in B6a; M-211 is the circularity argument (B3h, C5). In the Part 2 note (l.169), *add* `ml('M-008','17.5 million')`.

**B4-13. The yardstick switch is not said.** *Replace* the start of the Part 3 "Half full" text (l.166) with: "Critics count single letters, both sides together: 35 million, which is Day's own 17.5 million a side, doubled. Chance alone gives 17.2 million of them."

**B4-14. The Published tick on the Day side reads as support.** *Replace* `'allow this much time.'` (l.223) with `'allow this much time. They measure no human pace from bacteria: that is the dispute.'`

**B4-15. Part 4's "Day replies" is off topic and runs into the study figures.** *Replace* the note in l.170 with:
> **Day replies:** use 10,000, today's figure. Then the older differences are "a rounding error".
> **The studies:** the 2025 study puts our ancestor with chimps at 198,000, which overfills the jar. Its 132,000 is an older ancestor, shared with gorillas too.

The quotation is from Z22903977 p.3 §3 (B6a). In Part 3's last screen, add the critics' full-pipe line ("Mansfield: the pipeline was already full at the split", B6) only if there is room. The ancestors tab (B4-04) carries it otherwise.

**B4-16. "About 77 per baby" and "34 per generation" are never connected.** *Add* to the maths row (l.209): `'(77 per baby ÷ 2 copies, on the 2.85 billion letters compared = 34)'`.

**B4-17. Day's "would not finish" cross appears with no answer.** In every-difference mode, B4-03's new wording carries the critics' reply. If B4-03 is not taken, add the reply as a hover title on the row.

**B4-18. On phones, the jar and its label overlap the story text in Part 4** (390x844). Seen in the static capture only. Bead positions could not be judged (see the limit at the top).

**B4-19. `math.js` and the scene disagree on the critics' ancestor default.** `math.js` uses 132,000; the scene uses 65,000. Step 3 should take 65,000 (Hobolth, sourced, the human-chimp ancestor), or no default at all, since no critic gives one. It should not take 132,000, which the scene itself now calls the gorilla ancestor.

### NIT

**B4-20.** The key's rounded parts sum to 54% beside a headline of 53% at 10,000. Show one decimal, or round so that the parts sum to the total.
**B4-21.** The pace slider cannot return to 1,322 by hand (steps give 1,307 and 1,327). Add a "Day: 1,322" chip, as the ancestor knob has.
**B4-22.** The "about 75" band (67 to 84) and the 4% tolerance are the page's choices. Say "within about 10%" in the cross text.
**B4-23.** Critics' way 4, "each number at its published limit", uses 95,000 (Hobolth's upper bound) while the page's own band goes to 198,000. Name it: "Hobolth's upper 95,000 and Langergraber's 8 million years".

## 7. Next step

One owner or Claude pass on `scene.html` for B4-01 to B4-04. They are one change of about ten lines plus three text swaps. The MINORs follow in the same pass. Then step 3 (`math.js` + tests) should test the finished-only identity: with the consistent subtraction, the gap is the same in both modes.
