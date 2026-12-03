# Review: "Reading Vox Day So You Don't Have To 2026" [1]-[6] (Camestros Felapton, camestrosfelapton.wordpress.com, 2026-01-24 to 2026-01-31)

_Not an audit check; no claim file, verdict or count changed._ <!-- D-41: one neutral review per source; both sides at equal depth (hard rule 1) -->

**Source.** Camestros Felapton (the blog's pen name), six public posts reading the **first edition** of *Probability Zero* (January 2026) chapter by chapter, listed on the category page [camestrosfelapton.wordpress.com/category/rabids/reading-vox/probzero](https://camestrosfelapton.wordpress.com/category/rabids/reading-vox/probzero/). Dates from the URLs:

| Part | URL | Words | Comments | sha256 (`cf<k>.html`) |
|---|---|---|---|---|
| [1] | [/2026/01/24/reading-vox-day-so-you-dont-have-to-2026-1](https://camestrosfelapton.wordpress.com/2026/01/24/reading-vox-day-so-you-dont-have-to-2026-1/) | 1,769 | 73 | `3e815b105390ab5ffcf136af9d5558ce6a0df3c359ea02c7fc024454aca72e93` |
| [2] | [/2026/01/25/…-2026-2](https://camestrosfelapton.wordpress.com/2026/01/25/reading-vox-day-so-you-dont-have-to-2026-2/) | 2,534 | 22 | `5013dc0a1453f921624b2cadd690fe056458d6a3060cee76a8aff77732b82646` |
| [3] | [/2026/01/28/…-2026-3](https://camestrosfelapton.wordpress.com/2026/01/28/reading-vox-day-so-you-dont-have-to-2026-3/) | 2,301 | 30 | `8f69552b17b61f69fe08095c4c91d91f5eb3254a89aece5f30defb48cba12b68` |
| [4] | [/2026/01/29/…-2026-4](https://camestrosfelapton.wordpress.com/2026/01/29/reading-vox-day-so-you-dont-have-to-2026-4/) | 1,483 | 114 | `ddad42a6f4e97097749547438e399bd418022d27b878ebc1542a141c42b4299d` |
| [5] | [/2026/01/29/…-2026-5](https://camestrosfelapton.wordpress.com/2026/01/29/reading-vox-day-so-you-dont-have-to-2026-5/) | 1,240 | 60 | `11dadbfd85d9922a81a4a79586f4701b856e78a00ccd38471618268427a8e40d` |
| [6] | [/2026/01/31/…-2026-6](https://camestrosfelapton.wordpress.com/2026/01/31/reading-vox-day-so-you-dont-have-to-2026-6/) | 1,643 | 37 | `1d9c0e8c6a05b66cfbd1faf8ca1867a20fb767fdb57d8a60bcb8348000db8aa9` |

Word counts are of the post bodies as extracted, footnotes included. Fetched read-only 2026-12-03 into gitignored `sources/raw/cf-2026-12-03/`. The bibliography row (`CF-1..6`) holds one combined hash (`3817c193…`) over eight files of an earlier harvest that are not on disk; the site re-serves each page with its theme and later comments, so no hash can match. The fourteen quotes on file (CA-01..CA-14) are exact substrings of the paragraphs the quote file names. Source map [`camestros-cf.md`](../research/math/sources/camestros-cf.md) (107 rows); arithmetic and lookups no earlier record held are in record M-932, which re-checks every quote against the fetch. Locators: `[k] p<n>` is paragraph n of part k as served (the quote file's numbering), `#<id>` a comment.

**What the series argues against.** The book itself, first edition, Kindle. The audit does not hold it (bib-day `K-PZ-1e` blocked, `K-PZ-2e` paywalled; no paywall bypass), so every Day passage here is a relay (rule U). Two relays match independent held texts word for word: the F_max equation with its five terms ([2] p20, CA-01) is Day's own blog of 2026-02-04 (Q06), and the Darwillion passage ([4] p6) is the text McCarthy quotes from the book (MC-1). The rest of Day's words are `unverifiable` for fidelity; their arithmetic is checked on the stated inputs.

**Comments.** 336 over six pages, one page each. Thirteen comments carry maths bearing on the book and are mapped; the rest (Kant, Gould, Shakespeare, blood groups, cats) get one line per part in the map.

---

## 1. The argument

Camestros, who calls himself neither biologist nor mathematician (CA-13), reads the book "on its own terms and seeing if it does what it claims to do" ([1] p12). He grants the core arithmetic and then attacks its inputs, chiefly the 1,600 generations per fixation from the *E. coli* long-term evolution experiment (LTEE), and two later chapters he calls fallacies (the Darwillion and the "Khan Ceiling"). He ends on Day's alternative, Intelligent Genetic Manipulation, as an explanation that explains nothing.

> "Aside from whatever d is, the arithmetic itself isn’t wrong and Day appears to have taken care to pick numbers that would disadvantage his position." ([2] p43, CA-02)

> "He has one estimate for his Gf term that he claims, without demonstrating it, to be a particularly fast fixation rate." ([3] p41, CA-07)

> "The strongest part is in the introduction in which Day present an argument about the rate of mutation fixation that ostensibly shows that insufficient time has passed for humans and chimps to have diverged from a common ancestor. The book then fails to substantiate that argument but instead takes some of the claims as a given." ([6] p31)

Parts [1] and [6] are almost free of maths (scene setting; IGM and religion), as the bib row expected.

## 2. The maths, located and rebuilt

**Model.** Day's, relayed: a rate law F_max = (t_div × d) / (g_len × G_f), with G_f an empirical generations-per-fixation figure from the LTEE. Camestros rebuilds it as distance = time × speed and checks that the units work ([2] p23-p31). It has no population size, mutation rate or selection term (M-713). Camestros adds one estimate of his own, a recount of G_f from Barrick et al. 2009 ([3] p28), and two relayed LTEE lookups. Chapter 7's Darwillion is a separate calculation, p^n over 20 million fixations.

| Step | Equation (author's) | Inputs | Library object | Check |
|---|---|---|---|---|
| First-edition introduction (relayed, [2] p37-p42) | F_max = t_div × d / (g_len × G_f) | 9 My, d = 1, 20 y, 1,600; required 20M (40M / 2) | M-001, M-002, M-008 | holds: 281.25 (printed 281); 71,111-fold short (M-928) |
| Batch analogy ([2] p27, p30) | things = hours × per batch × batches/h; and its reciprocal form | 3, 5, 2; 3, 0.2, 0.5 | new M-932 | holds: 30 both ways |
| Camestros's G_f recount ([3] p28, CA-06) | G_f = generations / mutations; F = 450,000 / G_f | 15,000 gen, 35 mutations (his p26 quote says thirty-four) | M-003, new M-932 | slips: printed "1500÷35"; 428.57 → 1,050.0 (printed 1,051, which needs 428); at 34, 441.18 → 1,020 |
| Relayed LTEE counts ([3] p30, p32) | G_f = 20,000 / n | n = 10-20 beneficial; < 100 all | M-003, M-504, new M-932 | holds: 1,000-2,000 (1,600 inside, 12.5 fixations); all-cause ≥ 200 (not stated by him) |
| Relayed sweep ([3] p36) | logistic odds × e^(s·t) | s = 0.1, generations 200 → 300 | M-601, new M-932 | consistent: odds × 22,026 (5% → 99.91%) |
| Darwillion (relayed, [4] p5-p8) | P = p^n, then × 2 lineages | p = 1/20,000 = 1/(2N) at N = 10,000; n = 2e7 | M-703, M-914 | holds for a named list: 10^-86,020,600 (printed 10^-86,000,000); two lineages 10^-172,041,200 |
| Lotto ([4] p10) | 1/45 against P(some number) ≈ 1 | 45 balls | M-704, new M-932 | holds: 0.0222 |
| Ayala's paragraph (#105875, relayed) | 1 / (people × paragraphs × combinations × minutes) | 5e9, 2.5e11, 10^1061, 8e15 | M-704, new M-932 | holds: 10^-1098.0; 26^750 = 10^1061.2 |

**Numbers, recomputed** from the authors' inputs only:
- 9e6 × 1 / (20 × 1,600) = 281.25 (M-001); 20e6 / 281.25 = 71,111 (M-928).
- 3 × 5 × 2 = 30 = 3 / (0.2 × 0.5) (M-932).
- 15,000 / 35 = 428.57; 15,000 / 34 = 441.18; 450,000 / 429 = 1,048.95, / 428.57 = 1,050.0, / 428 = 1,051.4; at 34, 1,020.0; 1,051 / 281.25 = 3.74 (M-932).
- 20,000 / 20 = 1,000; 20,000 / 10 = 2,000; 20,000 / 1,600 = 12.5; 20,000 / 100 = 200 (M-932).
- e^(0.1 × 100) = 22,026; 5% at generation 200 is 99.91% at 300 (M-932).
- (1/20,000)^(2e7) = 10^-86,020,600 (M-703); × 2 lineages = 10^-172,041,200 (M-914).
- 1/45 = 0.0222; 1/200 = 0.5%; 7e9 / 8.2e9 − 1 = −14.6%; 20e6 / 15e6 = 1.333 (M-932).
- With A3c's 15.6% ancestral polymorphism removed, 20e6 × 0.844 / 281.25 = 60,018-fold (M-932).
- 0.5/(v+w) + 0.5/(v−w) = v/(v² − w²); 1.333 at v = 1, w = 0.5 (#105742; M-932).

Day's relayed arithmetic holds on its inputs, and Camestros says so. Camestros's own arithmetic carries three small slips, and none moves his conclusion by more than 3%. The dispute is about inputs and what G_f measures, not about arithmetic.

**Edition.** The series reads the first edition (9 My, 20 y, d = 1 in the introduction, G_f 1,600, 20M, 281). The 2nd edition (May 2026) uses 1,400 and 180 (M-003; GG-1 reads the same "fastest rate of mutational fixation ever observed" sentence with 1,400). MITTENS 3.0 (Z23003785) uses 6.3 My, 25 y, 1,322 from non-mutators, no d term, 205M, 191 (M-001, M-901).

| Camestros's point | Against the first edition | Against 3.0 |
|---|---|---|
| d introduced undefined, called a fudge factor, varies over time (CA-03, CA-12) | stands as a demand for the right mean (§7) | overtaken: 3.0 has no d term (M-001) |
| "Generations per fixation" reads serial (CA-05) | wording point; he concedes the average (CA-10) | overtaken in the headline: 3.0 s8.1 calls 1,322 aggregate; the serial count is in s8.2 (M-706, M-916) |
| An average called the fastest (CA-11, [3] p10) | stands (M-005) | still applies wherever "fastest" is kept; LTEE mutator populations average 43-183 (M-005) |
| One LTEE figure transferred to apes without a factor (CA-07, CA-08, [3] p13, p15) | stands (M-006) | still applies: 3.0 transfers 1,322 the same way (A2e internal `non-sequitur`) |
| Ancestral polymorphism counted as post-split (CA-04) | stands in direction, about 15% in size | still applies; 3.0's 205M counts all differences (Day: 1.44M, "a rounding error", M-219) |
| Darwillion confuses a named list with any list (CA-09) | stands for the neutral case (M-704) | the chapter is in the book, not in 3.0's paper; Day later called it "nothing more than a rhetorical absurdity" (Q70) |
| Core argument unchanged since February 2019 (CA-14) | holds on structure and three inputs (§7) | overtaken by later events; not an error when written |
| His LTEE recount (CA-06) | slips and a clone-for-population reading | overtaken: 3.0 counts 45.4 fixations per non-mutator population over 60,000 generations |

A criticism of the first edition that 3.0 later fixed is a point for the critic on that edition; for Day it is a version, not an error.

## 3. What holds

**For the critics (Camestros and his commenters).**
- **An average is not a maximum** (CA-11, [3] p10). "If the figure is an average then it includes some mutations that fixed quicker and so is not the fastest fixed mutation rate." This is the library's settled M-005 and claim A2d (external `supported`).
- **The transfer is unshown** (CA-07, CA-08, [3] p13, p15, [5] p19). The book moves a per-generation rate from an asexual bacterium in a flask to apes with no factor for recombination, supply or population structure (M-006, M-713). Camestros's conditional reading ("if humans reproduced in the way e.coli reproduce") is the same point A2e scores `non-sequitur`.
- **Ancestral polymorphism** (CA-04). Some human-chimp differences were variation in the common ancestor's population, not new mutations after the split (M-219). The audit later measured the human half at 15.6% (A3c).
- **The Darwillion confuses a named list with any list** (CA-09, [4] p13). P(this list) is tiny; P(some list of that size) is near 1 under neutral k = μ (M-704). Ayala's parody, relayed by a commenter, reproduces to the exponent (10^-1098).
- **The relayed LTEE counts bracket 1,600** ([3] p32): 10-20 beneficial fixations in 20,000 generations gives 1,000-2,000. The stronger form, which he does not draw, is that under 100 total fixations allows an all-cause spacing as short as 200 (M-504, blocked).
- **He reads the book's own example against it** ([3] p21): the 2009 population became a mutator. A mutator rate would have been faster, so it would have helped evolution; 3.0 later separates the two (1,322 against 43-183, M-005).
- **Self-correction.** "[ETA: my error–it is also defined in Chapter 13]" ([2] p32) and the hedge on his recount ("I may well be misreading it", [3] p28).

**For Day.**
- **The arithmetic is conceded, twice** (CA-02; [2] p49: "it is arithmetically sound bullshit"). 281.25 reproduces (M-001).
- **The inputs favour evolution, and the critic says so.** 9 My and 20 y are the generous ends of the held ranges (M-002), and d = 1 in the introduction is the generous end of d. "Day picking upper or lower estimates in ways that should work against his argument" ([3] p11).
- **G_f is an average, not a serial time, and the critic grants it** (CA-10, [2] p28). Day wrote on 2026-01-09 that "The 1,600 generations per fixation rate INCLUDES parallel fixation." (Q125).
- **The Darwillion's arithmetic is right for what it computes** (M-703). Independence across unlinked sites changes the product by a factor of 1.03, so Camestros's "independent events without justification" ([4] p12) is not where the Darwillion fails. The neutral 1/(2N) is the textbook value, so "There isn’t one" ([4] p11) overstates.
- **d being dimensionless** ([2] p31) is met by Day's definition (M-013), and "d varies" (CA-12) is a point Day later makes himself: d falls from 0.86 (wild chimps) to 0.015 (humanity 2026) (M-121).
- **Ancestral polymorphism is real but small against the gap.** At A3c's 15.6% the first edition's 71,111-fold shortfall becomes 60,018-fold (M-932). Camestros gives no size (rule F).
- **The founder effect and boom-bust points are qualitative.** On Day's own census series a fluctuating population moves the neutral rate by tens of percent (0.743 μ, M-210), not by orders of magnitude ([5] p18).

## 4. What fails

### Errors (rule R1: correcting it moves the stated conclusion by >25% or flips it)
- **None found on either side.** Camestros's numeric slips move his 1,051 by at most 3% (§5). Day's relayed 281 and 10^-86,000,000 hold to rounding. The failures below are of inference, not arithmetic.

### Non-sequiturs and hidden premises (rules N, U)
- **Camestros, [3] p38: "300 generations is much quicker if the mutation conveys a distinct advantage".** 300 generations is the duration of one sweep; 1,600 is the mean spacing between fixations over overlapping sweeps (M-706). A 300-generation sweep is consistent with a 1,600-generation spacing. This contradicts his own reading of G_f as an average ([2] p28, [5] p9): rule N against his own material.
- **Camestros, CA-06: "present in all the subsequent generations i.e. fixed by 15,000".** The quoted Barrick sentence says the clone's mutations "occur in clones 20K and 40K", which shows they were carried on, not that each was fixed in the population by generation 15,000. Hedged in the same paragraph; reading-dependent (§7).
- **Camestros, CA-12: d "would clearly have changed during human evolution … it doesn’t make a lot of sense."** Premise true (Day agrees, M-121). Missing step: why a varying coefficient cannot enter as a mean, when Camestros accepts exactly that for G_f ([2] p28: "something like an average speed"). What does follow is a demand for the right mean over 6-9 My, which the book's three-locus, recent-millennia 0.45 does not obviously give (M-014). Reading-dependent (§7).
- **Camestros, [1] p24 and [2] p44, dog breeding.** *Implicit:* breeders' phenotypic change means many fixed new mutations. Not shown: breeding moves standing variation (M-202), and MITTENS counts fixed differences. No number (rule F).
- **Camestros, [4] p12 and #106266, independence.** The Darwillion's independence is across sites, which holds to a factor of 1.03 (M-703). The lottery-box comment argues dependence between successive states of one lineage, which is a different independence.
- **Day (relayed), [4] p6-p8: from p^n to "zero" for evolution.** *Implicit:* evolution needed this pre-specified list of 20 million. Without that premise the calculation answers a question no one asked (M-704). Day later called the Darwillion "nothing more than a rhetorical absurdity" (Q70, 2026-09-17); §7 lists the readings.
- **Day (relayed), [2] p41: "fastest rate of mutational fixation ever observed" for an average.** An average includes faster events; mutator LTEE populations average 43-183 (M-005). *Implicit:* no faster fixation exists. Relay (rule U), but the same words reappear in a later edition (GG-1).
- **Day (relayed), [5] p11: the drift "escape route".** It answers an all-drift world; the critics' case is mixed (selection purges, neutral alleles drift; M-212, M-222). Camestros's reading ([5] p13) holds on the relayed text; the chapter is not held.
- **SteveK, #106218: "We ran 10,000 independent evolutionary trials (each individual lineage)".** Fixation is a population event; 10,000 individuals of one population are not 10,000 independent runs of 20 million fixations. Camestros's reply (#106219) holds.
- **Rule F inputs.** Camestros gives no number for his own G_f beyond the hedged recount ([3] p18: "Do I have a better number than Day’s number? No"), none for ancestral polymorphism, founder effects or breeding. Day's chapter 8 lookups (CCR5 10%, lactase 35%, 1 in 200 men) are relays the audit has not checked (M-306, blocked).

## 5. Slips (rules R1, SC; ledger level)
- **Camestros, CA-06: "1500÷35≈429".** 15,000 / 35 = 428.57; the 429 is right, the 1500 a typo. No move.
- **Camestros, CA-06: 35 against his own quoted "thirty-four" ([3] p26).** At 34, G_f = 441.18 and F = 1,020 instead of 1,051: −3%. No move.
- **Camestros, [3] p28: "1051".** 450,000 / 429 = 1,048.95 and 450,000 / 428.57 = 1,050.0; 1,051 needs 428. −0.2%. No move.
- **Camestros, [2] p37: the bullet labelled "Fmax" gives the required 20 million**, not the achievable count. No number moves.
- **Camestros, [2] p47: "7 billion people".** Day's own RRME cohort for 2025 is 8.2 billion (B3c, M-210): −14.6%. Nothing depends on it.
- **Camestros, [3] p41: "he has shown the necessary working out"** for "has not shown". Typo; the next paragraph says the opposite.
- **Camestros, [2] p32: d "not in any of the actual chapters"**: corrected in the same post (ETA; rule SC).
- **Day (relayed), [4] p6: 10^-86,000,000** for 10^-86,020,600; the exponent is 0.024% off and "zero" stands (M-703).
- **Day (relayed), [2] p42: 281** for 281.25. Rounding.
- **The audit's own.** (a) The quote file's note on CA-14 says the claim is "Contradicted by version drift (d, 205M, 1,322)", and the opponent page repeats it. Those changes came after the post (the 410M halved to 205M first appears with the 2nd edition, blog 2026-05-23; 1,322 in the audit's files first with 3.0, 2026-09-28) and cannot count against a January statement about the first edition; d is the one change before it, and Camestros names it ([5] p21). (b) The opponent page calls [2] p47 "muddled: fixation means 100% frequency at any N"; the core of p47 is that fixation time grows with N, which holds for neutral alleles (4Nₑ, M-203). (c) The bib row dates the series to 2026-01-30; part [6]'s URL is 2026-01-31. (d) The CA-06 note does not record the 34-versus-35 discrepancy. All are candidates for the operator; this page edits none of those files.

## 6. Rhetoric (rule RH)

| Quote (locator) | Device | Audience | Function | Dialectical core | Better answer (aimed at the move, never at the person) |
|---|---|---|---|---|---|
| "Day has become something of a has been." (Camestros, [1] p3); "his imaginary friend" ([1] p10) | status put-down; ridicule of the AI credit | the blog's regulars | frame the book before reading it | the AI co-authorship is a fact (Day's own account); it decides no number (M-909) | "An LLM drafted the maths; the maths can still be checked. Here is 281.25." |
| "just say that it is a fudge factor for the moment" ([2] p32); "the fudge factor d" ([5] p21) | label before definition | readers who will not open the book | lower trust in d | d is used undefined in the introduction; it is 1 there and moves nothing | "d is a ratio of allele-frequency changes, dimensionless, set to 1 in the introduction. The question is which mean to use over 6-9 My." |
| "Darwin explodes is a puff of pure logic, the Enlightenment is defeated and new era of Christian dominion etc etc." ([2] p42) | mock-heroic | the regulars | deflate the conclusion before testing it | none; the next paragraph grants the arithmetic | "The arithmetic is right; test the 1,600." |
| "it smells like obvious bullshit but … it is arithmetically sound bullshit" ([2] p49) | vulgar dismissal joined to a concession | the regulars | keep distance while conceding | arithmetic sound, inputs doubted | "Sound arithmetic on one bacterial figure: the figure is the question." |
| "he may well be a more outside-the-box thinker than other racist dipshits" ([3] p8) | insult | the regulars | answer a self-credential with contempt | none | "A 'holistic probability mind' is a claim; the Darwillion is its test, and it prices a named list." |
| "Day should personally apologise to every biologist he claimed were bad at maths" ([4] p3) | tu quoque | the regulars | turn Day's charge back | the specific-against-any error that follows | Fair in substance (M-704); the apology demand adds nothing. |
| "Pseudosciences don’t do that. Instead, they respond by discrediting challenges." ([5] p7) | demarcation label | the regulars | classify before judging | whether MITTENS changed under criticism (CA-14) | "From 2019 to January 2026 the inputs stayed and d was added; judge the d." (By 3.0 the model did change.) |
| "Ted (can I call you Ted?) look at what you wrote." ([6] p15) | familiarity as mockery (Day's legal name) | the regulars | belittle | the testability point that follows | "Angels may exist; a hypothesis that fits any genome predicts none." |
| "I don’t know if Day would go with the option of saying angels changed our genetics to make us into different races" ([6] p29) | speculative attribution, flagged as speculation | readers who know Day's politics | tie IGM to race | none in the book ([6] p28: "Day avoids in his book bringing a racial dimension") | Leave it out; the book does not say it. |
| "As for your psychological issues" (Camestros to Hunchback, #106108) | ad hominem | a Day-side commenter | dismiss the commenter | the commenter's charge (§7) partly holds | "The series grants the arithmetic and disputes the 1,600 and the transfer; that is where the maths fails." |
| "The 21st century has not been kind to the intellectuals of the Enlightenment" (Day, relayed, [2] p3) | historical sweep | the book's readers | place MITTENS in a grand narrative | none | Camestros's p5 is the right answer: the chronology does not support the thesis. |
| "I do have what might be called a holistic probability mind" (Day, relayed, [3] p6) | self-credential | the book's readers | authority for an outsider's maths | none | "Outsiders can be right; show the work for the 1,600 transfer." |
| The Darwillion as a named number (Day, relayed, [4] p8; Q70) | coinage | the book's readers | make an impossibility vivid | the p^n calculation, right for a named list | Day's own later answer serves: "a rhetorical absurdity" (Q70). The better rhetoric is a number that answers the any-list question. |
| "If you turn off natural selection to avoid MITTENS, you create a significantly more difficult problem for yourself" (Day, relayed, [5] p11) | dilemma framing ("escape route") | the book's readers | close the neutral exit | an all-drift world would accumulate harmful mutations (M-222) | "No critic turns selection off; with selection on, neutral alleles fix at k = μ (M-212)." |

Rhetoric changes no verdict. Camestros's put-downs and insults and Day's grand narrative, self-credential and coinage are held to one standard: none of them touches a number. The fair pieces are Camestros's answer to the Enlightenment framing and his "should apologise", whose core (M-704) is right.

## 7. Verdicts under the audit's rule (informal; not entered in any claim file)

| Statement (locator) | Reading | Internal | Fidelity | External | Note |
|---|---|---|---|---|---|
| "Fmax = (tdiv × d) ÷ (glen × Gf)" ([2] p20, CA-01) | relay | holds | accurate | n/a | matches Q06 term for term |
| "Aside from whatever d is, the arithmetic itself isn’t wrong and Day appears to have taken care to pick numbers that would disadvantage his position." (CA-02) | as stated | holds | accurate | supported | 281.25 (M-001); inputs at the generous ends (M-002) |
| "Day does not say in the introduction, nor does he say what it is in Chapter 1 or indeed any of the actual chapters." (CA-03) | as stated | n/a | partial | n/a | corrected in the same post (SC) |
| "So Day is treating ALL the genetic differences between chimps and humans as mutations that initially only occurred after the point of divergence" (CA-04) | some differences are ancestral | holds | unverifiable | supported | **reading-dependent**; field value; A3c 15.6% |
| | this undoes the shortfall | n/a | unverifiable | contradicted | 60,018-fold remains (M-932) |
| "“Generations per fixation” reads as if he means each fixation must occur one at a time" (CA-05) | as a wording point | holds | accurate | n/a | same paragraph reads it as an average; Q125 |
| "35 mutations in at 15,000 generation … 1500÷35≈429 generations per fixed mutation as an average?" (CA-06) | a rough per-clone spacing, hedged | holds | unverifiable | n/a | **reading-dependent**; field value; slips (§5) |
| | the 35 were fixed in the population by 15,000 | non-sequitur | unverifiable | n/a | carried on in later clones ≠ fixed by 15,000 |
| "He has one estimate for his Gf term that he claims, without demonstrating it, to be a particularly fast fixation rate." (CA-07) | as stated | holds | unverifiable | supported | M-005; A2d |
| "if humans reproduced in the way e.coli reproduce then maybe humans would never have evolved" (CA-08) | as a conditional | holds | n/a | pending | A2e external pending (scoped) |
| "the probability that SOME number is picked is close to 1" (CA-09) | the neutral case | holds | n/a | supported | M-704 |
| | the adaptive subset | holds | n/a | contested | M-704: flip at 12.3-17.2 alternatives per change |
| "He is correct that when he calculated the number it was an average." (CA-10) | as stated | holds | accurate | n/a | Q125 |
| "If the figure is an average then it includes some mutations that fixed quicker" (CA-11) | as stated | holds | n/a | supported | A2d |
| "As this figure would clearly have changed during human evolution … it doesn’t make a lot of sense." (CA-12) | so one recent estimate need not be the 6-9 My mean | holds | unverifiable | supported | **reading-dependent**; field value; M-121, M-014 |
| | so a single d is meaningless | non-sequitur | unverifiable | n/a | he accepts a mean for G_f ([2] p28) |
| "Day’s core argument hasn’t changed since February 2019" (CA-14) | structure and the three inputs | holds | accurate | n/a | **reading-dependent**; field value; 9 My, 20 y, 1,600 in both |
| | nothing changed | n/a | partial | n/a | 15M → 20M per lineage; 2019's printed 125 and 562 corrected to 281; d added |
| "300 generations is much quicker if the mutation conveys a distinct advantage" ([3] p38) | as a comparison with 1,600 | non-sequitur | n/a | n/a | duration against spacing (M-706) |
| "There isn’t one because the chance of fixation is contingent on environmental factors when the mutation is beneficial." ([4] p11) | as stated | holds (for beneficial) | n/a | contested | neutral 1/(2N) is standard (M-212) |
| "Day states these are independent events without justification." ([4] p12) | no justification given | n/a | unverifiable | n/a | **reading-dependent**; field value; book not held |
| | independence is a material flaw | n/a | n/a | contradicted | factor 1.03 (M-703) |
| "(1/20,000)20,000,000 = 10−86,000,000" (Day, relayed, [4] p6) | the probability of a named list | holds | accurate | supported | **reading-dependent**; field value; M-703; matches MC-1 |
| | the probability that evolution produced the divergence | non-sequitur | accurate | contradicted | M-704 |
| | rhetoric (Day, Q70) | n/a | accurate | n/a | not scored |
| "the “fastest rate of mutational fixation ever observed”" (Day, relayed, [2] p41) | a fast, well-measured average | holds | unverifiable | contested | **reading-dependent**; field value |
| | no faster fixation has been observed | n/a | unverifiable | contradicted | mutators 43-183 (M-005) |
| "If you turn off natural selection to avoid MITTENS, you create a significantly more difficult problem for yourself" (Day, relayed, [5] p11) | as stated | holds (as a conditional) | unverifiable | contested | M-222; answers the all-drift case |
| "It has to be present in 7 billion people" ([2] p47) | the count | n/a | n/a | n/a | slip (§5) |
| "We ran 10,000 independent evolutionary trials (each individual lineage)" (SteveK, #106218) | as stated | non-sequitur | n/a | contradicted | lineages share ancestry; fixation is population-wide |
| "The author here does not really explain where VD’s math fails, he just shotguns his book." (Hunchback, #106098) | of MITTENS's arithmetic | holds | partial | n/a | the series grants it (CA-02) |
| | of the Darwillion | n/a | misread | n/a | [4] p10 names the error (M-704) |

Rule RD: where the verdict depends on the reading, every plausible reading is listed, and the field value takes the reading under which the statement is most defensible. Seven statements here are reading-dependent (CA-04, CA-06, CA-12, CA-14, [4] p12, the Darwillion, "fastest").

## 8. Day-side steelman

The series' best critic concedes the book's centre. The arithmetic "isn’t wrong" (CA-02), the inputs were chosen "in ways that should work against his argument" ([3] p11), and G_f "was an average", not one chromosome's time (CA-10). That leaves a dispute about one input, and Camestros admits he cannot supply it: "Do I have a better number than Day’s number? No" ([3] p18). His own attempt (CA-06) prints "1500" for 15,000, uses 35 where his quoted source says thirty-four, and reads "present in later clones" as "fixed by 15,000". His other LTEE evidence brackets Day's figure. Ten to twenty fixations in 20,000 generations is 1,000-2,000, and 1,600 sits inside. His strongest-sounding counter-number, a 300-generation sweep, measures one sweep's duration against a mean spacing (M-706). That is the serial reading he warned readers against two posts earlier. The ancestral-polymorphism point is real, but at the audit's measured 15.6% it leaves the first edition 60,018-fold short (M-932). The objection that d varies over time is one Day makes himself (M-121), and a mean of a varying quantity is how Camestros accepts G_f. On the Darwillion, the arithmetic is right for a named list (M-703). "There isn’t one" probability overstates, since 1/(2N) is the textbook neutral value. The independence objection costs a factor of 1.03. Day has since called the Darwillion "a rhetorical absurdity" (Q70), which removes most of the target. Finally, "hasn’t changed since February 2019" (CA-14) is true of the three inputs, but the arithmetic did change: 2019 printed 125 and 562, and the first edition prints the correct 281. The quote file's note that later drift contradicts CA-14 is anachronistic. A Day-side commenter's charge that the series "shotguns" rather than shows where the maths fails is half right: for MITTENS proper the posts dispute inputs, not maths.

## 9. Critic-side steelman

Camestros found, from the book alone and in January 2026, the weak joint the long dispute has since confirmed. Day's case rests on one number from one bacterial experiment, called the fastest rate ever observed without a distribution. An average contains faster events (CA-11, M-005), and LTEE mutator populations average 43-183. The number is then moved from an asexual microbe in a flask to apes without any factor for recombination, supply or population structure (CA-07, CA-08; M-006, A2e `non-sequitur`). That point still applies to MITTENS 3.0's 1,322. His ancestral-polymorphism objection (CA-04) is real and measured at about 15% on the human side (A3c), and 3.0's 205M still counts every difference. The Darwillion, a whole chapter, prices a named list of 20 million fixations, not the event that happened. His lottery analogy (CA-09) is the specific-against-any distinction the library settles for the neutral case (M-704), and Ayala's parody of the same move reproduces to the exponent. Day later downgraded the Darwillion to "a rhetorical absurdity" (Q70), which concedes the point. The d coefficient is used in the introduction and defined twelve chapters later. Day's own later work says it falls from 0.86 to 0.015 (M-121), so a single 0.45 from three loci in recent millennia (M-014) is a weak stand-in for a 6-9 My mean. On the first edition, CA-14 holds: from 2019 to January 2026 the inputs stayed the same, and d was the only new term. Camestros's slips are small, hedged and partly self-corrected, and none moves his conclusions by more than 3%. Day's side of the book is also rhetoric: an Enlightenment saga, a self-described "holistic probability mind", and a coined number for an impossibility.

## 10. Bottom line

The series has little maths of its own and is right about the arithmetic: Day's 281.25 reproduces, and Camestros says so (M-001). Its main charges are about inputs and inference, and three hold up. 1,600 is an average sold as a maximum (M-005). It is transferred from bacteria to apes with no factor (M-006), which still applies to 3.0's 1,322. The Darwillion prices a named list, not any list (M-704). Its own numbers are weaker. The LTEE recount carries three slips (none >3%), the 300-generation sweep is compared with a mean spacing, the independence objection costs a factor of 1.03, and the d objection is a demand for the right mean rather than a proof of incoherence. New to the dispute: the first edition's d = 1, and the Darwillion text matches McCarthy's relay word for word. The audit's own notes call CA-14 contradicted by changes that came later. Critics may fairly take the G_f and Darwillion points; Day may fairly take that his arithmetic, his generous inputs and his averaging were all conceded by a hostile reader.
