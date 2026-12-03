# Review: three Pharyngula posts on MITTENS 3.0 (P.Z. Myers, freethoughtblogs.com, 2026-10-02 to 2026-10-04)

_Not an audit check; no claim file, verdict or count changed._ <!-- D-41: one neutral review per source; both sides at equal depth (hard rule 1) -->

**Sources.** P.Z. Myers (byline of the Pharyngula blog), three public posts, dates from the URLs:
- **PM-1**, "Vox Day’s amazing ego, and Bill Dembski don’t care", [freethoughtblogs.com/pharyngula/2026/10/02/vox-days-amazing-ego-and-bill-dembski-dont-care](https://freethoughtblogs.com/pharyngula/2026/10/02/vox-days-amazing-ego-and-bill-dembski-dont-care/), 2026-10-02, 1,686 words, 30 comments. `pm1.html` sha256 `b4f3aef776cfeef03c58e531b383c8d69f164dfac9fc98ea38bce6b08b05e5e5`.
- **PM-2**, "Can we be done with Vox Day now?", [freethoughtblogs.com/pharyngula/2026/10/03/can-we-be-done-with-vox-day-now](https://freethoughtblogs.com/pharyngula/2026/10/03/can-we-be-done-with-vox-day-now/), 2026-10-03, 172 words, 8 comments; it embeds GG-1 (the Gutsick Gibbon and Zach Hancock video, 3:30:28). `pm2.html` sha256 `9851c6251db98d1a132500271bfc25bc4c3ceb770249711a7c02bd7c84dc4be3`.
- **PM-3**, "Vox Day responds to my criticism of his refutation of evolution", [freethoughtblogs.com/pharyngula/2026/10/04/vox-day-responds-to-my-criticism-of-his-refutation-of-evolution](https://freethoughtblogs.com/pharyngula/2026/10/04/vox-day-responds-to-my-criticism-of-his-refutation-of-evolution/), 2026-10-04, 185 words, 33 comments. `pm3.html` sha256 `55b04545c75da857660543c472d0923e0453c3dcf17c62c562d300edb53223ee`.

Fetched read-only 2026-12-03 into gitignored `sources/raw/pm-2026-12-03/`. All three hashes differ from the bibliography rows (`456fdcd9…`, `43fd2696…`, `10366af4…`): the site re-serves each page with its theme and the comments posted since. The seven quotes on file (PZ-01, PZ-02, PZ-03 and TI-02 in PM-1; PZ-04 and PZ-06 in PM-2; PZ-05 in PM-3) are exact substrings of the paragraphs the quote file names. Bibliography keys PM-1..PM-3; source map [`myers-pm.md`](../research/math/sources/myers-pm.md); arithmetic and lookups no earlier record held are in record M-931. The two images (PM-1's header, PM-3's photo with the caption "Ted Beale and the books he hasn’t read") were not examined; the caption is scored as text.

**What each post argues against.** PM-1 quotes MITTENS 3.0 (Z23003785 v1, read from VID-01's sha256-matched copy; `3.0 s<n>` below) and Dembski's interview of Day (bib DM-1b, held, sha256 `d84dc78b…`; `dm1` below). Every interview passage Myers quotes matches `dm1` word for word, apart from an italic tag's spacing and "..." against "…". PM-3 answers Day's reply "PZ on PZ" (2026-10-03, bib-day B2026-10-03-pz-on-pz). That post is in the bibliography, but its raw copy is on neither the workstation nor na-workhorse. So PM-3's Day text is a relay (rule U), checked only against PM-3. The only held words of "PZ on PZ" are its pingback under PM-1 (#2313387).

**Comments.** The map holds 10 rows from 8 of the 71 comments: those with a number or a point bearing on MITTENS, the one Day-side comment (pleasedebunkthis, #2313404), Myers's own replies and Day's pingback. The rest are about Day's politics, money and creed, Pascal's Wager, the video's length, and Will Duffy. Locators: `p<n>` is paragraph n of a post (PM-1's opening image is p1; PM-3's image and caption are p1), `#<id>` a comment.

---

## 1. The argument

**PM-1** quotes 3.0's s7.2 headline, says the method is serial, and gives the rest of its length to Day's education, his use of AI, Tipler's endorsement and 3.0's reference list.

> "The numbers are clear. At the non-mutator rate, 191 fixations can be accomplished in 252,000 generations. The requirement is 205 million. The shortfall is 1,075,000-fold." (PM-1 p4, Day, relayed from 3.0 s7.2)

> "He looks at the rate for a single mutation to go to fixation, divides the number of generations (252,000) by that rate, and concludes that there has only been time to accumulate 191 mutations. That’s true, if each trait has to wait for the previous mutation to go to fixation before it can be selected/drift to fixation itself." (PM-1 p5)

> "This is not how evolution works. Evolution is a property of populations and involves massively parallel action on multiple traits and individuals at once." (PM-1 p5, PZ-01)

> "Even worse, 7 of those citations are to the LTEE, and contradict his conclusions, and 2 are to ape genome sequencing papers" (PM-1 p23, PZ-03)

**PM-2** sends readers to GG-1 and claims priority: "I debunked Vox Day’s stupid evolution “disproof” in one fairly short written post." (p1, PZ-04). **PM-3** restates PM-1 and says Day's reply did not engage it: "My criticism was that his math was invalid and that he thinks evolution is a simple serial process (the same thing Zach Hancock pointed out)" (p2, PZ-05). It then quotes Day's closing admonition about Jesus Christ (p4).

PM-1 argues against the primary texts (3.0 and the interview) and relays both accurately. PM-3 argues against an unheld post.

## 2. The maths, located and rebuilt

**Model.** Myers has no model. The posts' one inferential step is PM-1 p5: Day's 191 is read as the 252,000 generations divided by the time one allele takes to fix, a serial count. The rest is lookups (the reference list, the video's runtime) and two commenters' arithmetic.

| Step | Equation (author's) | Inputs | Library object | Check |
|---|---|---|---|---|
| 3.0's headline (relayed, p4) | F = T / G_f; shortfall = R / F | T = 252,000 (6.3e6 y / 25 y), G_f = 1,322 (60,000 / 45.4), R = 205e6 (3.0 s7.1-7.2) | M-901 | holds: 190.62 (printed 191) and 1,075,438 (printed 1,075,000) |
| Myers's reading (p5) | N = T / t_fix, t_fix = one allele's fixation time | 252,000 | M-706 | misread of G_f: s8.1 calls 1,322 "not a sequential rate"; it is generations per observed fixation over overlapping sweeps |
| The serial count 3.0 does make (s8.2; Myers does not quote it) | N = T / 2Nₑ | Nₑ 10,000-33,000 | M-916, M-212 | 4-13 neutral fixations: serial, and wrong as a neutral count (G2, 9.68M at k = μ) |
| Requirement Myers names (p3) | none | "35 million single-nucleotide variation" | M-008, M-009 | the s7.3 SNV-only figure (17.5M per lineage, 91,600×), not the 205M headline quoted at p4: slip |
| Reference list (p23) | count | 3.0 References | M-929, M-931 | 11 = 6 LTEE-population + Gerrish & Lenski 1998 + 2 ape-genome + 2 Day; Myers's 11 / 7 / 2 / 2 exact |
| Parody (#2313304, imback) | t = 2.1e9 s / 3e13 cells | as stated | M-931 | 7.0e-5 s, reproduces the stated 0.00007 |
| New mutations per person (#2313318, zetopan) | none | "about 100" | M-212, M-213, M-931 | 1.30× 3.0's own 2 × 38.4 = 76.8 |

**Numbers, recomputed** from the authors' inputs only:
- 252,000 / 1,322 = 190.62; 205e6 / 190.62 = 1,075,438 (M-901).
- 17.5e6 / 191 = 91,623, printed 91,600 (M-008).
- 252,000 / 66,000 = 3.8 and 252,000 / 20,000 = 12.6, the "4-13" of s8.2 (M-916).
- 6 + 1 + 2 + 2 = 11 references; 6 + 1 = 7 "to the LTEE" (M-931).
- 2.1e9 / 3e13 = 7.0e-5 s; 2.1e9 s = 66.5 years (M-931).
- 100 / 76.8 = 1.30; 3:30:28 = 3.508 h ("3½ hour"); 2026 − 1859 = 167 (M-931).

Every stated number reproduces, on both sides. The dispute is about what 3.0's 191 measures, not about arithmetic.

## 3. What holds

**For the critics.**
- **The parallel premise (PZ-01).** Fixations overlap in real populations, and 3.0's own source shows it: s8.1 cites "overlapping sweeps at dozens of loci" from Good 2017. As a statement about biology, PZ-01 is right.
- **The serial charge holds where 3.0 makes a serial count.** s8.2 divides 252,000 generations by one neutral fixation's 2Nₑ, which gives 4-13 (M-916), and Appendix A's chain is `non-sequitur` (G2g). Myers's conditional ("That’s true, if each trait has to wait …", p5) is exactly the error in those two places.
- **The reference count is exact.** 11 entries; 7 with Lenski or the LTEE (6 LTEE-population papers plus Gerrish & Lenski 1998); 2 ape-genome papers; 2 by Day V and Athos C (M-931). R4 RHclose-critics found the same in October.
- **The process facts are true.** 3.0 is a Zenodo deposit, not peer-reviewed (PZ-02). Day says "AI did all the calculations and wrote the first draft of everything" (p15, relayed accurately).
- **Myers quotes fairly.** Eight interview passages (five answers by Day, three questions by Dembski) and the s7.2 headline match the held texts word for word, and PZ-05's "the same thing Zach Hancock pointed out" is accurate (gg1@01:32:47: "these mutations must arise and fix sequentially").
- **PM-2's "3½ hour video"** is exact (3:30:28).

**For Day.**
- **The headline arithmetic reproduces** from 3.0's stated inputs (M-901). Myers does not dispute it.
- **3.0 answers the serial objection in its own text.** "The 1,322 gen/fix rate is not a sequential rate that needs to be divided by a parallelism factor. It is the total throughput" (3.0 s8.1). Day said so on his blog the day before PM-1 (2026-10-01, G2e "Responses").
- **The interview Myers links puts his objection to Day, and Day answers it.** Dembski asks: "Population-genetic critics may also object that evolution is not a serial search: many variants arise in parallel, recombination brings them together, and adaptation can draw on standing variation." Day replies: "every single one of these mechanisms has already been incorporated into the core analysis" (`dm1`). At least seven of the interview's 68 questions are on MITTENS's maths (M-931).
- **The one Day-side commenter is right on the point.** pleasedebunkthis (#2313404): "The number derived from the bacterial experiment was a measurement – it has parallel fixation baked in". That holds for G_f (M-706). Myers's reply (#2313407) does not address it.
- **Day's account of review contradicts "no critical assessment" on its face.** The same post relays a four-model "Red Team" and "about ten volunteer readers, who ranged from a world-class physicist to a number of mathematicians with PhDs" (p19). That is not peer review, but it is assessment.

## 4. What fails

### Errors (rule R1: correcting it moves the stated conclusion by >25% or flips it)
- **Myers, PM-1 p5, the description of 3.0's method** ("He looks at the rate for a single mutation to go to fixation, divides the number of generations (252,000) by that rate"). This is ledger S-G2e-1, reading-dependent, and it is not re-scored here. *Literal reading:* 3.0's 1,322 is an aggregate (s8.1), so the 191 is not T / t_fix. Correcting the description removes the post's only argument against the 1,075,000. The conclusion "It’s ridiculous" (p5) and PM-2's "debunked" lose their support: they flip, an R1 error. *Conditional reading* ("That’s true, if …"): a true conditional about serial counting, which 3.0 makes only in s8.2 and Appendix A: a slip. The field takes the conditional reading (§7).
- **No error on Day's side in these posts.** The relayed numbers reproduce. Day's interview answer cites "4,615 generations per fixation" for the selection-only rate, a figure 3.0 does not hold (3.0 s8.2 gives about 1,408; `quotes-day.md` row 7). PM-1 does not quote that answer, so it is out of scope here (rule S).

### Non-sequiturs and hidden premises (rules N, U)
- **"nor does he bother to dig into the mathematics of Vox’s “disproof,”" (PM-1 p6).** This misreads the linked interview. Dembski asks the serial question in nearly Myers's words, and six other maths questions (M-931). "dig into" is fair only in the weak sense that Dembski asks and does not press.
- **"Then he confirms it: Vox Day was a slacker who learned nothing in college." (p10).** The premise relayed at p12 says Day "was doing fine academically" and was moved to independent studies. Missing step: skipping class does not show that he learned nothing. Non-sequitur against Myers's own quoted material (rule N).
- **"Apparently the proper way to use AI is to hammer its outputs through multiple iterations until it tells you the answer you want to hear." (p17) and "Nope, he has no colleagues. He has more AI." (p18).** The relayed text says the reverse: unguided AI will "convince you that you’re wrong" (p15), and the models are "instructed to take a hard oppositional stance" (p19). The next paragraph names human readers. Misread on the literal reading. The real core is in §6.
- **"My criticism was that his math was invalid" (PM-3 p2, PZ-05).** PM-1 recomputes nothing; "invalid" rests on the p5 description alone. *Implicit:* 3.0's G_f is a serial rate. That premise is what s8.1 denies.
- **"but he ignores that" (PM-3 p2).** A relay of an unheld post (rule U): `unverifiable`. Day did address the serial charge elsewhere, before PM-1 (3.0 s8.1, his blog of 2026-10-01, `dm1`).
- **pleasedebunkthis, "and any theory of genetic change you think might be operating" (#2313404).** Overreach. The LTEE is clonal, so recombination and standing variation are not in its rate (A5f external `supported`, M-103). The same comment's "taking into account effective population actually strengthens the main argument" gives no number (rule F) and depends on which quantity is meant (§7).
- **Rule F inputs.** Tipler "writes for the Discovery Institute" (p20); "a couple of biased dorks from the Discovery Institute" (p24, unnamed); zetopan's "about 100" (#2313318); the charge against Duffy (PM-2 p2). Each is `unverifiable` here.

## 5. Slips (rules R1, SC; ledger level)
- **Myers, PM-1 p3: "documented mutation rates in E. coli" and "the 35 million single-nucleotide variation".** 3.0 uses fixation throughput, not mutation rates, and its headline requirement is 205M; the 35M is the s7.3 concession (M-008). Check: no number in Myers's posts derives from either phrase, and p4 quotes the 205M correctly. No move; slip.
- **Myers, p5: "time to accumulate 191 mutations"** for fixations. No move.
- **Myers, p23: "7 of those citations are to the LTEE".** Strictly, six are LTEE papers; the seventh, Gerrish & Lenski 1998, is clonal-interference theory with Lenski as co-author. Within band (R4 RHclose-critics).
- **Myers, PM-2 p2: "I’m on of those people"**: a typo.
- **Day, relayed, p15: "It also provided about 750 of the 20 effective criticisms that improved the paper."** A count of 750 inside a count of 20 is incoherent as written. `dm1` has the same words, so this is Day's slip, not Myers's. The likely reading is 750 criticisms, of which 20 were effective. No move.
- **The audit's own.** The bib row for PM-3 says "Mostly block-quotes of Day plus a short reply"; the post holds one Day paragraph of four sentences. The quote file's note on PZ-03 still reads "not independently checked here", although R4 RHclose-critics checked it on 2026-10-11 (claim G2e records the closure). Both are candidates for the operator; this page edits neither.

## 6. Rhetoric (rule RH)

| Quote (locator) | Device | Audience | Function | Dialectical core | Better answer (aimed at the move, never at the person) |
|---|---|---|---|---|---|
| "Vox is using the typical simple-minded sequential estimations that simple-minded creationists have been using for decades" (Myers, PM-1 p5) | genre label | Pharyngula readers | dismiss by class | the serial charge, which holds for s8.2 and Appendix A only | "3.0 s8.1 says its rate is aggregate. Its s8.2 drift count is serial, and that is where it fails." |
| "I debunked Vox Day’s stupid evolution “disproof” in one fairly short written post." (Myers, PM-2 p1, PZ-04) | dismissive label, brevity as proof | his readers | claim priority | reading-dependent (ledger RH-20) | "Name the step that fails: s8.2's 252,000 / 2Nₑ." |
| "Then he confirms it: Vox Day was a slacker who learned nothing in college." (p10); "unqualified buffoon" (p24) | ad hominem on schooling | his readers | discredit before the maths | none; a credential decides no number (M-909) | "Leave the transcript out. The division in s8.2 can be checked by anyone." |
| "notorious crank Frank J. Tipler" (p20) | poisoning the well | his readers | cancel an endorsement | an endorsement by a physicist bears on arithmetic, not on population genetics (M-909) | "Tipler's field is not population genetics, so his endorsement cannot settle the biology. Neither can his critics' fields." |
| "He has donned the armor of impenetrable narcissism." (PM-3 p2); "Ted Beale and the books he hasn’t read" (PM-3 p1); "And he has a flaming sword." (PM-1 p27) | character diagnosis, mockery | his readers | contempt | none | "The serial count is in s8.2; quote it." |
| "The people who do have a background in math and genetics are telling you that he is wrong" (Myers, #2313407) | appeal to experts' standing | a commenter | close the question | none; the commenter's point (G_f is a measurement) goes unanswered | "You are right that G_f is aggregate; the problem is s8.2 and the transfer to humans (A2e)." The same answer serves Day's "more than 10 math PhDs" (gg3@L9). |
| "I consider academic credentials to be a pointless waste of time." (Day, relayed, PM-1 p12) | dismissal of credentials | Dembski's readers | pre-empt the credential objection | consistent with Dembski's "No one’s credentials decide whether a mathematical result is correct." (`dm1`) | Fair as a rule. It also cuts against "mathematicians with PhDs" as support (p19). |
| "a world-class genius of historic levels, far more significant in the course of human intellectual development than sweet St. Darwin himself" (Day, relayed or paraphrased, PM-3 p2) | self-aggrandisement | Day's readers | claim standing | none | "The claim stands or falls on s7.2 and s8.2, not on rank." (Relay; the post is not held.) |
| "But if he was wrong about Jesus Christ, on the other hand, that’s a much more serious problem." (Day, relayed, PM-3 p4) | wager-type admonition | Myers and Day's readers | move from the maths to the reader's soul | none on MITTENS | "Settle the count first; faith is not a parameter in s7.2." |
| "it’s the unholy marriage of William Dembski and myself. Which is really a terribly dramatic way to describe an interview" (Day, pingback #2313387) | turns Myers's phrase into melodrama | Day's readers | mock the critic's framing | fair: an interview is not a marriage | Fair as a rebuttal of p2's insult; it says nothing about p5. |
| "That means each cell must have developed in about 0.00007 seconds, which is impossibly fast without a god. QED!" (imback, #2313304) | parody (reductio) | Pharyngula readers | mock the serial division | fair against a serial count; not against an aggregate rate measured over parallel events | Fair against s8.2. Against 3.0's G_f the better parody would target the transfer from E. coli to humans. |

Rhetoric changes no verdict. Myers's insults and Day's self-praise and wager are held to one standard: neither touches a number. The two fair pieces are the parody and Day's pingback, and each answers only the other side's rhetoric.

## 7. Verdicts under the audit's rule (informal; not entered in any claim file)

| Statement (locator) | Reading | Internal | Fidelity | External | Note |
|---|---|---|---|---|---|
| "This is not how evolution works. Evolution is a property of populations and involves massively parallel action" (PM-1 p5, PZ-01), with the p5 description | as biology, and as a charge against s8.2 and Appendix A | holds | partial | contested | **reading-dependent**; field value; matches claim G2e (holds / partial / contested) |
| | as a description of 3.0's G_f headline (p5 literal) | holds (as a conditional) | misread | n/a | S-G2e-1: R1 error on this reading |
| "There was no peer review, but just a dump of his assertions to an archive with no critical assessment." (p3, PZ-02) | "no peer review" | holds | accurate | n/a | process point |
| | "no critical assessment" | n/a | partial | n/a | p19 relays a Red Team and ten readers |
| "asking whether documented mutation rates in E. coli are sufficient to account for the 35 million single-nucleotide variation" (p3) | as stated | n/a | partial | n/a | slip (§5) |
| "nor does he bother to dig into the mathematics" (p6) | as stated | n/a | misread | n/a | at least 7 of 68 questions are on the maths (M-931) |
| | as "asks but does not press" | n/a | partial | n/a | evaluative |
| "Even worse, 7 of those citations are to the LTEE, and contradict his conclusions, and 2 are to ape genome sequencing papers" (p23, PZ-03) | the counts | holds | accurate | n/a | 11 / 7 / 2 exact (M-931) |
| | "contradict his conclusions" | n/a | unverifiable | n/a | evaluative; the papers draw no human-lineage inference |
| "they’re both also written by Vox Day" (p23) | as stated | holds | accurate | n/a | Day V, Athos C |
| "I debunked Vox Day’s stupid evolution “disproof”" (PM-2 p1, PZ-04) | per ledger RH-20 | n/a | n/a | n/a | rhetoric on the in-scope reading; dialectic on the Appendix A reading |
| "a 3½ hour video that makes the same criticisms at greater length and with more math" (PM-2 p1) | runtime | holds | accurate | n/a | 3.508 h |
| | "the same criticisms" | n/a | partial | n/a | GG-1 makes many more (M-212, M-213, A2e) |
| "My criticism was that his math was invalid and that he thinks evolution is a simple serial process" (PM-3 p2, PZ-05) | as a summary of PM-1 | holds | accurate | n/a | Hancock relay accurate |
| | as a claim about 3.0 | as PZ-01 | as PZ-01 | as PZ-01 | **reading-dependent** |
| "but he ignores that" (PM-3 p2) | as stated | n/a | unverifiable | n/a | relay of an unheld post (rule U) |
| "according to Vox, we are born with at most 1 mutation" (Myers, #2313319) | literal | n/a | misread | n/a | 3.0 s6.4: 38.4 per genome; tagged rhetoric |
| | as a caricature of the serial count | n/a | partial | n/a | as S-G2e-1 |
| "it has parallel fixation baked in" (pleasedebunkthis, #2313404) | of G_f | holds | accurate | n/a | 3.0 s8.1, M-706 |
| | "and any theory of genetic change" | n/a | partial | contested | recombination is absent from a clonal rate (A5f) |
| "taking into account effective population actually strengthens the main argument" (#2313404) | neutral rate | n/a | n/a | contradicted | Nₑ cancels in k = μ (M-209) |
| | conditional fixation time | n/a | n/a | supported | 4Nₑ grows with Nₑ (M-203) |
| | as stated (no quantity named) | n/a | unverifiable | n/a | field value; rule F |
| "Every person born has about 100 mutations that neither of their parents had." (zetopan, #2313318) | as stated | n/a | unverifiable | n/a | rule F; 1.30× 3.0's 76.8 |
| "AI did all the calculations and wrote the first draft of everything." (Day, relayed, p15) | as stated | n/a | unverifiable | n/a | process; the library recomputes the maths regardless |

Rule RD: where the verdict depends on the reading, every plausible reading is listed, and the field value takes the reading under which the statement is most defensible. Four statements here are reading-dependent (PZ-01, PZ-05, #2313319, #2313404 on Nₑ).

## 8. Day-side steelman

Strip the insults and PM-1 has one argument against MITTENS 3.0: that Day "looks at the rate for a single mutation to go to fixation" and divides. 3.0 says the opposite in a section headed for that objection: "The 1,322 gen/fix rate is not a sequential rate that needs to be divided by a parallelism factor. It is the total throughput" (s8.1). Day said the same on his blog the day before PM-1. Myers also linked an interview in which Dembski put the parallel objection in nearly Myers's words, and Day answered it there. So the post's "nor does he bother to dig into the mathematics" fails on the text it cites. At least seven of Dembski's 68 questions are on the maths: the transfer from bacteria, neutral theory, Nₑ, a proposed multilocus simulation. On the in-scope reading, then, "debunked" (PM-2) rests on a description that the paper, the blog and the interview each contradict (S-G2e-1, M-706). The audit's own test gives 0 of 2 adverse on that reading (RH-20). The one commenter who argued Day's side made the right point: the LTEE rate "was a measurement – it has parallel fixation baked in". Myers answered with the commenter's lack of credentials. That is the move Myers attacks in Day, and by his own account (PZ-06) Myers is not a population geneticist either. The rest of PM-1 concerns Day's schooling, his use of AI, Tipler's reputation and the length of a reference list. Of these, only the reference count is checkable, and it bears on scholarship, not on any number. Even "no critical assessment" sits beside Myers's own quote of Day's Red Team and ten pre-release readers. Every number Myers relays from 3.0 reproduces.

## 9. Critic-side steelman

Myers's objection is the right one aimed at the right family of errors, and the paper itself commits that error twice. 3.0's reply to neutral theory (s8.2) divides 252,000 generations by one neutral fixation's 2Nₑ and gets 4-13, which is exactly the "wait for the previous mutation" model PM-1 describes. At 3.0's own inputs the neutral count is 9.68M (M-212, M-916). Appendix A's chain, "fixation must be sequential", is `non-sequitur` in the audit's own scoring (G2g). Myers's conditional ("That’s true, if each trait has to wait …") is a correct statement of what goes wrong in those places, and Hancock made the same point independently (gg1@01:32:47). Even 3.0's aggregate G_f carries only what a clonal flask can show. Recombination and standing variation are absent from it, and the commenter's "any theory of genetic change" overreaches (A5f `supported`). Myers's checkable claims are accurate. 3.0 has 11 references, 7 of them LTEE-related, 2 on ape genomes and 2 by Day (M-931). It was not peer-reviewed. By Day's own account, "AI did all the calculations and wrote the first draft of everything", and its human readers were physicists and mathematicians, not population geneticists (M-909). Myers quotes Day fairly: all eight interview passages match the held text word for word. Day's side of the exchange is also rhetoric: a genius claim, a wager about Jesus Christ, and an interview answer that cites a 4,615 the paper does not contain. Myers's slips (35 million, "mutation rates") change none of his conclusions.

## 10. Bottom line

The three posts contain almost no maths. The one argument is PM-1's serial description of 3.0's method, and every number they relay reproduces (M-901, M-931). That description misreads the G_f headline Myers quotes, which 3.0 s8.1, Day's blog and the linked interview all call aggregate. It does describe 3.0's s8.2 drift count and Appendix A, where the serial error is real (G2, G2g). Myers's lookups are exact (11 / 7 / 2 / 2; "3½ hour"), and his relays are faithful. His charge that Dembski did not engage the mathematics is not: the interview asks his own question. Neither side's rhetoric (schooling, "crank", "narcissism", a genius claim, a wager) bears on a number. New to the dispute: the interview already contained the serial objection and Day's answer, and the quote file and bib carry two stale notes on PM-3 and PZ-03. Each side may fairly take this: critics, that the serial count in s8.2 and Appendix A fails as Myers says; Day, that the headline Myers quoted is not that count.
