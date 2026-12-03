# Review: "New anti-evolution "paper" today from Vox Day" (Dumb-and-Dumber, r/DebateEvolution) and its thread

_Not an audit check; no claim file, verdict or count changed._ <!-- D-41: one neutral review per source; both sides at equal depth (hard rule 1) -->

**Source.** Dumb-and-Dumber (Reddit username), [reddit.com/r/DebateEvolution/comments/1wss2wj](https://www.reddit.com/r/DebateEvolution/comments/1wss2wj/), posted 2026-09-28 21:51 UTC, the day MITTENS 3.0 went up on Zenodo (`created_utc` 1790632265 in the Arctic Shift JSON), public, about 1,160 words, with a thread of 103 comments. Fetched read-only 2026-12-03 into gitignored `sources/raw/re1-2026-12-03/`: `post-1wss2wj.json` sha256 `d714ad4772f44b873818b98bda6b181e90d00b448576639639abaac8e85f31c1`, `tree-1wss2wj.json` sha256 `fc57f7617202c57df836576cb2d6e7b5da00dc63afb5f966931b9d01eab3f4e8` (the same hash as the 2026-10 bibliography row). Bibliography key RE-1 (`docs/research/sources/bib-critics.md`); quotes on file RE-01 to RE-07 (post), RE-13 (DarwinZDF42) and RE-16 to RE-18 (justatest90), each an exact substring of the fetch; source map [`reddit-re1.md`](../research/math/sources/reddit-re1.md); new arithmetic in record M-929. Locators: `L<n>` is line n of the post's text, `#<id>` a comment, `3.0 s<n>` a section of MITTENS 3.0 (Z23003785 v1), read from VID-01's sha256-matched copy (`main.pdf` 22bb4ef8…). Every 3.0 sentence this page scores against is in the map's second table and is checked in that text.

**Which version, and AI.** The archive caught the post 20 seconds after it went up, so this is the first version. Its first character is missing in the archive ("s an obvious response", L1), and its title has no "(MITTENS 3.0)". In the thread the poster then writes "Link corrected, AI assistance disclosed." (#pco5vxo) and "Only the deep science stuff was AI assisted." (#pct0ssh). Two commenters quote the added line, which the archived text does not have: "Disclosure: My objections were prepared with the help of AI, mainly as a fact-checking agent." (#pcoh58g, #pcs2uyd). The live post is not checked (reddit.com refuses non-browser clients). 3.0 also names an AI co-author. This page treats authorship as irrelevant to the maths for both, and it treats every uncited input under rule F.

**Thread.** Three comments have maths bearing on MITTENS: justatest90 (#pcug1j0, the longest), DarwinZDF42 (#pcovtvf) and HappiestIguana (#pco74v0, a parody and the top comment at score 51). A few others make one-line points (parallel fixation, recombination, the 205M, the authorship count, a cat-cougar parity). About 80 are banter or about Day's person. No comment is by Day, and none argues for his maths. The one Day-sympathetic comment is about moderation (#pct40c9). The comment "Paper is now gone it would seem." (#pco2kdp) is answered in the thread itself: "It's there but OP's (OP's AI actually) markdown messed up the hyperlinking." (#pco3ud3). The poster then corrected the link (#pco5vxo). This page does not check the claim further.

---

## 1. The argument

The post answers MITTENS 3.0 directly, on the day it appeared, and names its sections. Its thesis is that the million-fold shortfall comes from comparing unlike quantities. It calls s8.2's neutral-drift count the "decisive mistake", and then takes on the 410M requirement, the LTEE as a ceiling, both LTEE counting rules, the marginal series, s4.3's hitchhiker subtraction, s6.4's arithmetic and the s7.3 and s8.6 fallbacks.

> "Their millionfold “shortfall” comes from comparing unlike quantities in genuine bacterial and ape-genome research. Their own figures expose the problem." (L7)

> "The decisive mistake appears in §8.2. … That assumes the entire genome waits for one mutation to finish before another starts." (L11, RE-01)

The post argues against the primary text, not a relay. Its relays of 3.0 (s3.3, s4.1, s4.2, s4.3, s5.1, s5.2, s6.4, s7.1, s8.2, s8.6) are accurate. The one fidelity miss is the author count (§5). justatest90's comment builds the s8.2 point out of 3.0's own s4.3 formula, and quotes s8.2 and s4.3 exactly.

## 2. The maths, located and rebuilt

**Model.** The post has no model of its own. It audits 3.0's. Its one computation is the neutral identity k = μL applied over 3.0's own window (9.7M), which it calls "an illustration, not a prediction" (L13). It also gives one correction of 3.0's s6.4 product. The rest is checking 3.0's numbers against each other. justatest90 adds the 4Nₑ transient and a "full pipe" at the split. Neither the post nor the comment computes the adaptive count, the transfer exponent or ancestral polymorphism.

| Step | Equation (author's) | Inputs | Library object | Check |
|---|---|---|---|---|
| Supply ratio | 38.4 / 4.1×10⁻⁴ | L9 (3.0 s6.4, s4.3) | M-007 | holds: 93,658.5 ("roughly 94,000") |
| s8.2 drift count (3.0's) | 252,000 / t_fix, t_fix = 2Nₑ | L11 (3.0 s8.2) | M-706, M-928 | 3.82-12.6 reproduces; serial on its face (G2) |
| 2Nₑ against 4Nₑ | 4 × 10,000-33,000 | L11, #pcug1j0 | M-203, M-916, new M-929 | holds: 40,000-132,000; the serial count at 4Nₑ is 1.91-6.3 |
| Neutral count | μL × T | L13, #pcug1j0 (3.0 s4.3 formula) | M-212 | holds: 9,676,800; 17.5M / 9.68M = 1.808 (M-916) |
| The 410M | 35M + 1,140 + 187 Mb | L15 (3.0 s7.1) | M-009 | holds: 222,001,140 literally; 409M only with 187 Mb per lineage |
| Cross-validation | 56 / 36.8 | L19 (3.0 s3.3) | M-929 | holds: 1.522 ("52%") |
| Marginal series | differences of 3.0's averages | L23 (3.0 s4.1, s4.2) | M-929 | holds: 12.6, 8.8, 12.0, −3.8, 7.2, 8.6 |
| Hitchhikers (3.0's) | 4.1×10⁻⁴ × 50,000 | L23 (3.0 s4.3) | M-916, M-927 | 20.5; 56 − 20.5 = 35.5; 1,408 gen per beneficial fixation |
| s6.4 (3.0's) | 3.2×10⁹ × 1.2×10⁻⁸ × 100 | L25, RE-02 | M-015 | 3,840, not 38,400 (A5h) |
| s6.4 per individual | 3.2×10⁹ × 2 × 1.2×10⁻⁸ × 100 × 0.1 | L25 | M-929 | holds: 768 |
| SNV-only shortfall (3.0's) | 17.5M / 190.62 | L27 (3.0 s7.3) | M-008 | 91,806 (printed 91,600 at 191) |
| s8.6 (3.0's) | 252,000 / 27,600 | L27 (3.0 s8.6) | M-017 | 9.13 against the printed 8 |
| Full pipe at the split | in transit = μL × 4Nₑ | #pcug1j0 (RE-18) | M-207, M-201, M-929 | 1.536M-5.069M, equal to the empty-start deficit |
| Bank analogy | 30 years × 365 days | #pcug1j0 | M-929 | holds: 10,950 ("11,000") |
| Pregnancy parody | 200,000 y × 12 / 9 | #pco74v0 | M-706, M-929 | holds: 266,666.7 ("266.666") |

**Numbers, recomputed** from the authors' inputs and 3.0's printed tables only (each one asserted in the record named):
- 38.4 / 4.1×10⁻⁴ = 93,658.5; "roughly 94,000" is 0.4% high (M-007, M-929).
- 3.0's 4-13 is 252,000/66,000 = 3.82 to 252,000/20,000 = 12.6 (M-928). At the diploid mean of 4Nₑ = 40,000-132,000 (M-916), the same division gives 1.91-6.3 (M-929).
- 38.4 × 252,000 = 9,676,800, and 17.5M / 9,676,800 = 1.808 (M-212, M-916). Starting from an empty pipe, the count is 8,140,800-4,608,000 (M-916).
- 35M + 1,140 + 187M = 222,001,140, while 35M + 2 × 187M = 409M (M-009).
- 56 / 36.8 = 1.522; 50,000/56 = 892.9 and 50,000/36.8 = 1,358.7, which are 3.0's 893 and 1,359 (M-929).
- 3.0's s4.1 non-mutator rows sum to 63, 107, 167, 148, 184, 227. The averages are 12.6, 21.4, 33.4, 29.6, 36.8, 45.4, and their differences are the post's series. The marginal rates are 794, 1,136, 833, 1,389, 1,163 gen/fix (M-929).
- From first to last interval the series falls 31.7%. The first 30,000 generations give 33.4 and the last 30,000 give 12.0 (2.78×). With Ara+5 left out (its 60K zero is past its last sample, E5), the figures are 32.25 and 24.5 (1.32×) (M-929).
- The 30-40K change is (+14 +2 −4 −29 −2)/5 = −3.8. Ara-5's drop from 36 to 7 accounts for −29 of it. Without Ara-5 the interval is +2.5. Counts fall in 8 of the 25 population-intervals (M-929).
- 3,343/7 = 477.6, and that mean includes −906 (M-916). 3.0's "One in seven … 14%" is 1/7 = 14.3% (M-929).
- s6.4: 3,840 per haploid genome and 384 deleterious; 0.999³⁸⁴ = 0.68 and 0.99³⁸⁴ = 0.021 (M-015). Per individual (two copies) the figures are 7,680 and 768; 0.999⁷⁶⁸ = 0.464 and 0.99⁷⁶⁸ = 4.44×10⁻⁴, against 3.0's printed 0.999³⁸⁴⁰ = 0.0215 (M-929).
- Full pipe: 38.4 × 4Nₑ = 1,536,000-5,068,800 in transit at the split. That is exactly the empty-start deficit (9,676,800 − 8,140,800 and − 4,608,000), so a full pipe keeps the count at μL T = 9,676,800 and closes none of the 7,823,200 gap (M-929).
- Ancestral polymorphism, read as M-219's coalescent term: per lineage μL(T + 2N_anc) = 10,444,800 and 12,211,200 at 3.0's Nₑ of 10,000 and 33,000. Those close 9.8% and 32.4% of the gap. At the Yoo ancestral Nₑ of 132,000 and 198,000 (M-917) they give 19,814,400 and 24,883,200, past 17.5M. The gap closes at N_anc = 101,865 (M-929; claim B5f already says "if Nₑ,anc is ~10⁵").
- 3.0 s2: 60,000 generations / 6.64 per day = 24.74 years ("roughly 25 years"); 3.0 has two authors and 11 references (M-929).

The thread's own arithmetic holds throughout, and every relay of 3.0's numbers reproduces. What is in dispute is what the numbers measure: a serial or an aggregate count, fixation or ≥95% frequency, events or bases, and whether the LTEE rate transfers to humans.

## 3. What holds

**For the critics (the post and its thread):**
- *The 4-13 is a serial count, and 3.0's own s4.3 formula contradicts it.* s8.2 divides 252,000 generations by one neutral fixation's duration (M-706, claim G2). The thread's strongest move is justatest90's (#pcug1j0; the post makes it at L23). 3.0 itself writes the neutral count as μ_genome × G for the LTEE (s4.3). The same formula at 3.0's human inputs gives 9.68M, not 4-13 (M-212; claim A5c does the same). This is a non-sequitur against 3.0's own material (rule N). It was settled in the [McCarthy](2026-11-26-dennis-mccarthy-probability-zero-wrong.md), [KITTENS](2026-11-26-sparky-kittens-mittens-3.md) and [GG-4 window 3](2026-12-03-gutsick-gibbon-roast-w3-38400-slip-neutral-count.md) reviews. RE-1 is the first published source to make it against 3.0.
- *2Nₑ is the haploid figure.* For a diploid human population the conditional mean is 4Nₑ = 40,000-132,000 (M-203), which is still inside 252,000 (M-916). The post notes that the correction "cannot save the argument" (L11): at 4Nₑ the serial count falls to 1.91-6.3 (M-929).
- *The 410M does not add up.* The components 3.0 lists sum to 222,001,140. Reaching 409M needs 187 Mb counted once per lineage, which 3.0 does not say (M-009). A rearrangement is one event, not millions (RE-05; M-011; A3x external `supported`). The 1,140 inversions are Yoo's six-ape count (M-009), as the post says.
- *Generation time does not belong in a per-generation ceiling.* 3.0 s2 lists "Short generation time" among the LTEE's advantages, but the ceiling is expressed per generation (L17). Recombination relieves interference (L17; #pcug1j0 on "No recombination overhead"). That direction is the audit's own (A5f, external `supported`).
- *The counting rules.* 3.0 calls a 52% disagreement "cross-validation" and explains it as overcounting (L19). Its mutator mean of 477.6 includes the −906, and s5.2 then calls Ara-2 a population with "zero fixations" (L19; E5 `supported`, scoped). Under a true-fixation count no population's count can fall (L21). In 3.0's own table, counts fall in 8 of 25 population-intervals, and 3.0 s4.2 itself says high-frequency variants "are displaced by competing sweeps" (M-929). The −3.8 that s4.2 calls "not an artifact" is one population, Ara-5, falling from 36 to 7. Without it the interval is +2.5 (M-929).
- *s6.4.* The tenfold slip (RE-02) is settled (A5h, internal `arithmetic-error`; [GG-4 window 3](2026-12-03-gutsick-gibbon-roast-w3-38400-slip-neutral-count.md)). The post adds the per-individual count: 3.0 says "per individual", and an individual has two genome copies, so the count is 768, five times below the printed 3,840. At 3.0's "extremely conservative" s = 0.001, fitness is then 0.464, a 54% reduction, not 98% (M-929).
- *Candour.* The post calls its 9.7M "an illustration, not a prediction" (L13). It warns against reading a "precisely 1.8-fold gap" (L27), and it names ancestral polymorphism as an open term (L13, L15). The thread corrects its own errors in public: the link, the AI disclosure, and the author count (#pcopjeu).

**For Day:**
- *The marginal series does fall, on more than two points.* The post's charge is that 3.0 compares only the first and last values (L23). That is true of 3.0's text, but the halves also fall: 33.4 in the first 30,000 generations against 12.0 in the last, 2.78×. With Ara+5's past-sample zero removed the fall is 1.32× (M-929). So "fluctuating" does not cancel a slowdown. What it does cancel is the size 3.0 implies.
- *The full pipe does not close the gap.* justatest90 says the 1.8× is "much of which is solved with the CHLCA point above" (RE-17), and that point is a pipe already full at the split (RE-18). On that premise the count is μL T = 9.68M exactly. The in-transit stock (1.54M-5.07M) only cancels the empty-start deficit (M-929). Ancestral polymorphism closes the gap only at N_anc ≈ 1.0×10⁵. At 3.0's human Nₑ of 10,000-33,000 it closes 9.8-32.4% (M-929; B4a, B5f).
- *The headline does not rest on the serial confusion.* The post says the "immense ratios depend above all on confusing how long one mutation takes to fix with how many sites can change concurrently" (L29). The 1,075,000 uses G_f, an aggregate observed rate (M-706: "the critique lands on the Appendix A chain, not on G_f"), and 3.0 s8.1 says so. Its two factors are the supply ratio and the base count (M-007). The serial step is in s8.2 and s8.6, not in s7.
- *3.0's "same proportion" reply goes unanswered.* s8.2 says that removing neutrals from the requirement removes them from the throughput too (map, second table). The post's "nor is the total rate necessarily the neutral rate" (L23) comes closest, but no one in the thread computes the shares. On 3.0's own mixed basis, the beneficial-only ceiling is only 6.2% below the total (M-927).
- *"Functionally dead" survives at realistic s.* At s = 0.01, the corrected 768 still gives fitness 4.44×10⁻⁴ (M-929). The 54% applies only at s = 0.001. The post concedes that "A hundredfold mutation increase might well be harmful" (L25).
- *The "ignores" charges misread 3.0.* 3.0 s1 and s8.1 discuss parallel fixation, s2 and s6.4 discuss recombination, and s8.2 states k = μ and hitchhiking. It argues these are inside G_f or are harmful (#pco3uce, #pcovtvf; §7). The post's first thesis, read literally, is also a misread: 3.0 never divides a fixation count by a mutation rate. Its ceiling is a fixation rate (L7, §7).
- *Ara+5's zero is a data-coverage problem, not the threshold.* The 60K cell lies past the population's last sample, 57,500 (E5, the audit's diagnosis). The post's hedge allows for "data handling" (L21), but its stated reading blames the 95% rule.
- *The adaptive question is untouched,* as in KITTENS. Nothing in the thread estimates how many adaptive fixations the human lineage needs, or how the LTEE rate should scale with supply. A2e's transfer factor stays open.

## 4. What fails

### Errors (rule R1: correcting it moves the stated conclusion by >25% or flips it)
None in the post's or the thread's own arithmetic.

The post flags, and this page confirms, three errors in 3.0: s6.4's 38,400 (A5h, settled), the 410M sum (M-009, A3a), and s8.2's 2Nₑ for a diploid. Under R1 the last one moves the printed 4-13 by about −50%, to 1.91-6.3. That crosses the 25% line for the number, but it moves the stated conclusion toward Day, so the conclusion does not flip. For the LTEE (haploid), 3.0's 2Nₑ is correct.

### Non-sequiturs and hidden premises (rules N, U)
- **"much of which is solved with the CHLCA point above" (RE-17).** On the comment's own premise (RE-18, a full pipe), the count stays at μL T, so the full pipe solves none of the 1.8×. It only prevents a 2.15-3.80× gap (M-916, M-929). *Implicit:* "the CHLCA point" means ancestral polymorphism (differences that predate the split, as the post says at L13). On that reading, the parenthetical holds if N_anc ≈ 10⁵ (B4a; M-929). Reading-dependent; the field value takes the second reading (§7).
- **"Its immense ratios depend above all on confusing …" (L29).** For the headline this does not follow (G_f is aggregate; M-706). It does follow for s8.2's and s8.6's replies to neutral theory. Reading-dependent (§7).
- **"comparing unlike quantities" (L7).** *Implicit:* the transfer moves a per-genome fixation throughput across a 93,659-fold supply difference (M-006, M-007). Read as "3.0 divides by a mutation rate" it is a misread. Read as "3.0 transfers an unscaled per-genome rate" it is A2e's point, and it holds. It does not show how far a scaled transfer moves (77×-445× at 3.0's sublinear exponents; M-916).
- **"Their “supermutation” discussion addresses a problem their own faulty calculation creates" (L25).** *Implicit:* the shortfall is neutral. That holds for the neutral count (9.68M) but not for the adaptive count (A2e).
- **"With k = μ applied correctly, the million-fold gap goes away." (#pcug1j0).** For the neutral count, yes: it is 1.8×. For the headline, no answer is given to s8.2's "same proportion" or to the adaptive count (M-927, A2e). Reading-dependent (§7).
- **Rule F inputs.** "Documented shifts in particular human mutation types" (L25), most divergence is neutral (#pcovtvf), the cat-cougar parity (#pcoh58g, "I think"), and Fisher-Muller and Hill-Robertson implied at L17. Each is `unverifiable` here. None changes an arithmetic result.
- **Relays (rule U).** The thread's relays of 3.0 are exact (map, second table). The thread holds no relay of anyone else.

## 5. Slips (rules R1, SC; ledger level)

- **"Day lists himself, Athos (AI), and Claude (AI) as the authors" (L5).** 3.0 lists "Vox Day and Claude Athos" (Zenodo creators "Day, Vox" and "Athos, Claude"; M-929). That is two authors, and "Claude Athos" is one name. A commenter corrects it in the thread (#pcopjeu). It is a fidelity slip with no maths in it. It carries into L7 ("his two AI coauthors") and #pco9r0p ("2/3 of its authors are AI").
- **"roughly 94,000"** for 93,658.5 (+0.4%). **"11,000 loans"** for 10,950 (+0.5%). No move.
- **"same 12 populations" (L19).** 56 and 36.8 are averages over the five non-mutators of the twelve. No move.
- **"subtract it it" (L23).** Typo.
- **Ara+5 (L21, RE-04).** The relay of the cells (38 at 30K, 0 at 60K) is exact, and the decline before the last sample (38, 34, 14) supports the threshold point. The 60K zero is past the last sample (E5). The post hedges ("data handling"), so no move.
- **3.0, s4.2.** It compares the first and last values of the series only. On halves the decline holds (§3, For Day). This is presentation, not arithmetic.

## 6. Rhetoric (rule RH)

| Quote (locator) | Device | Audience | Function | Dialectical core | Better answer (aimed at the move, never at the person) |
|---|---|---|---|---|---|
| "New anti-evolution "paper" today from Vox Day" (title); "has "published" on Zenodo" (L1) | scare quotes | r/DebateEvolution | deny the deposit the status of a paper | L3: a DOI is not peer review | "It is a preprint. Its arithmetic can be checked like any other's, and most of it checks: what fails is the 4-13, the 410M sum and s6.4." |
| "as he is so quick to dismiss arguments with FALSE accusations of AI authorship" (L5) | tu quoque | the sub; Duffy | turn Duffy's AI charge on Day | none; the post itself was AI-assisted (#pct0ssh) | "Authorship decides nothing here, ours or theirs. The s8.2 division decides something." |
| "It exposes the absurdity of 4–13 changes genome-wide." (L13) | "absurdity" | the sub | dismiss s8.2 | 9.68M against 4-13 (M-212) | "3.0's own s4.3 formula gives 9.7M per lineage over the same window. 4-13 comes from dividing time by one fixation's duration." |
| "An arithmetic artifact becomes a biological catastrophe." (L19) | antithesis | the sub | answer 3.0's "The Ara-2 Catastrophe" | RE-03 (E5) | "The −906 is an n = 2 correction. Ara-2 is positive under every counting rule on record (E5)." |
| "The Ara-2 Catastrophe" and "The firehose produced a flood, not a river." (Day, 3.0 s5.2) | heading; metaphor | general readers | turn an estimator value into a biological event | the −906 (E5) | "Show Ara-2's count under the strict lineage-aware rule (Z23105291: 94) instead of the n = 2 artefact." |
| "not an ad hoc “polythesis.”" (L29) against "the post-Darwinian polythesis" (Day, 3.0 s1) | counter-label against coined label | both audiences | each side frames the mechanisms | priority (Kimura 1968, Hill and Robertson 1966; M-220) | "Drop the label. Name the mechanism that has a number and test the number." |
| "The math is settled." (Day, 3.0 s9; quoted at #pcoxbu5) | closure claim | general readers | end the dispute | the s7 table | "Settled maths reproduces from its printed inputs. s6.4's product and s7.1's sum don't." |
| "The authors declare the math settled without establishing any of those premises." (L29) | inversion of the above | the sub | return the closure claim | L29's list of premises | Fair as stated. Better: "Here are the four premises, each with the number that tests it." |
| "Therefore the total human population cannot be higher than 266.666 people" (#pco74v0, score 51) | reductio parody | the sub | show that duration per event does not cap the number of events | serial reading (M-706) | Exact for the serial step. Its limit: Day applies it in s8.2 and s8.6, not to G_f (M-706). |
| "A bank that writes a 30-year mortgage every day doesn't close one loan every 30 years." (#pcug1j0) | analogy | the sub | latency against throughput | Little's law; M-706 | Exact for timing. Every loan closes, while a neutral mutation fixes with chance 1/(2N); the rate still matches because supply is 2Nμ. |
| "Beale is one of the biggest fucking losers on the internet." (#pcovtvf); "vox day is such a loser lmao" (#pct9h22); "Fuck that piece of shit" (#pcsjx8e) | insult | the sub | contempt | none (DarwinZDF42 separates it from his maths in the same comment) | "Leave the person out. The serial division is enough." |
| "2/3 of its authors are AI. I think that says enough." (#pco9r0p) | dismissal by origin, built on the author-count slip | the sub | refuse to engage | none | "Two authors, one of them an AI. Check its s4.3 against its s8.2." |
| "You're honestly even less honest than Vox here. This is karma farming." (#pcs2uyd) | ad hominem at the poster | the sub | punish late AI disclosure | none; the poster disclosed within 20 minutes (#pco5vxo) | "Say which number is wrong. None of the post's is." |
| "All fake math disproofs of evolution by natural selection have fake numbers." (#pcqtlop) | sweeping generalisation | the sub | pre-judge | none | "3.0's numbers are real LTEE data. The question is what they measure." |
| "Looks like moderators are dishonestly removing and hiding comments here." (#pct40c9, the one Day-sympathetic comment) | insinuation | the sub | claim suppression | none (two removals in 103, one by Reddit) | "Two of 103 comments are removed and one of those is by Reddit's own filter. Post the maths that was lost." |
| "it's so weird bc I thought he said MITTENS 1.0 debunked evolution." (#pcpkgf0, Gutsick Gibbon) | irony on versions | the sub | mock revision | 3.0 revises the 2019 and 2025 figures (M-926) | "Revising is fine. Say what changed: 205M against 20M, 1,322 against 1,400." |

Rhetoric changes no verdict. Day's lines (the polythesis label, "settled", the Ara-2 "catastrophe") and the critics' lines (scare quotes, "absurdity", insults, the parody) are held to the same standard.

## 7. Verdicts under the audit's rule (informal; not entered in any claim file)

| Statement (locator) | Reading | Internal | Fidelity | External | Note |
|---|---|---|---|---|---|
| "Their millionfold “shortfall” comes from comparing unlike quantities" (L7) | 3.0 transfers an unscaled per-genome fixation rate across a 93,659× supply gap | holds | accurate | contested | **reading-dependent**; field value (A2e, M-006) |
| | 3.0 divides a fixation requirement by a mutation rate | n/a | misread | n/a | 3.0's ceiling is G_f |
| "That assumes the entire genome waits for one mutation to finish before another starts." (L11, RE-01) | as stated, of s8.2 | holds | accurate | contested | G2, M-706; N against 3.0 s4.3 |
| "Its estimate also uses roughly 2Ne rather than the diploid 4Ne" (L11) | as stated | holds | accurate | supported | M-203; 2Nₑ is right for the haploid LTEE only |
| "or about 9.7 million over its proposed 252,000 generations." (L13, RE-06) | as stated, "an illustration" | holds | accurate | contested | as B5f |
| "Their stated quantities do not add to 410 million" (L15) | as stated | holds | accurate | supported | M-009 (as A3a fidelity `misread`) |
| "bases affected by a rearrangement are not separate mutation events" (L15, RE-05) | as stated | holds | n/a | supported | A3x |
| "Short bacterial generation time adds nothing to a limit expressed per generation." (L17) | as stated | holds | accurate (3.0 s2) | n/a | definitional |
| "56 versus 36.8 … a 52% disagreement" (L19) | as stated | holds | accurate | n/a | M-929 |
| "they include that value in their mutator average and describe the population as having “zero fixations.”" (L19) | as stated | holds | accurate | supported | E5 (scoped) |
| "But the remaining 5% can spread and replace it." (L21) | as stated | holds | accurate (3.0 s3.2, s4.2) | supported | 8 of 25 intervals fall (M-929); E6 external stays `pending` |
| "Comparing the first and last values of this fluctuating series does not establish a sustained decline" (L23) | the two-point comparison does not establish it | holds | accurate | contested | **reading-dependent**; field value |
| | there is no decline | n/a | n/a | contradicted | halves 2.78× (1.32× without Ara+5) (M-929) |
| "Counting both genome copies and assuming 10% deleterious gives 768, not their 3,840." (L25) | as stated | holds | accurate (3.0 "per individual") | n/a | M-929; A5h's 384 is per haploid genome |
| "its 91,600-fold shortage inherits the same errors" (L27) | as stated | holds | accurate | contested | M-008, A2e |
| "repeats the same fixation-time mistake" (L27, of s8.6) | as stated | holds | unverifiable (App. D not held) | contested | A5e, M-017 |
| "Its immense ratios depend above all on confusing how long one mutation takes to fix with how many sites can change concurrently." (L29) | s8.2 and s8.6's answers to neutral theory rest on it | holds | accurate | contested | **reading-dependent**; field value |
| | the 1,075,000 headline rests on it | non-sequitur | partial | contested | G_f is aggregate (M-706); headline = supply × base count (M-007) |
| "Also note Day lists himself, Athos (AI), and Claude (AI) as the authors." (L5) | as stated | n/a | misread | n/a | slip (§5) |
| "ignores that neutral mutations fix at approximately the mutation rate" (#pcovtvf, RE-13) | 3.0 does not answer k = μ adequately | holds | accurate | contested | **reading-dependent**; field value (B5, B1) |
| | 3.0 does not mention k = μ | n/a | misread | n/a | 3.0 s8.2 states it |
| "Parallel mutations and recombination seem to always be ignored" (#pco3uce) | as stated | n/a | misread | n/a | 3.0 s1, s2, s6.4, s8.1 |
| "The gap is under a factor of two (much of which is solved with the CHLCA point above), not a factor of 91,600." (#pcug1j0, RE-17) | "CHLCA point" = ancestral polymorphism (μL × 2N_anc per lineage) | holds | n/a | contested | **reading-dependent**; field value; closes the gap at N_anc ≈ 1.0×10⁵ (M-929, B4a) |
| | "CHLCA point" = RE-18's full pipe | non-sequitur | n/a | contested | full pipe keeps the count at μL T; 0% of the gap (M-929) |
| "It needs the elapsed time to be long compared with the fixation time." (#pcug1j0, RE-16) | as stated | holds | n/a | supported | 4Nₑ < 252,000 (M-916), as B1 |
| "With k = μ applied correctly, the million-fold gap goes away." (#pcug1j0) | for the neutral count | holds | n/a | contested | **reading-dependent**; field value; 1.8× (M-916) |
| | for 3.0's headline | non-sequitur | n/a | contested | "same proportion" and the adaptive count unanswered (M-927, A2e) |
| "Therefore the total human population cannot be higher than 266.666 people" (#pco74v0) | rhetoric | n/a | n/a | n/a | RH; arithmetic exact |

Rule RD: six statements are reading-dependent. Each field value takes the reading under which the statement is most defensible. Vocabulary: AGENTS.md "Verdict rule". No Day statement in the thread needs scoring: Day does not take part, and his 3.0 sentences are scored in their own claim files (G2, A5c, A5h, A3a, E5, E6, A2e).

## 8. Day-side steelman

The thread lands its blows on 3.0's side arguments. It does not land them on the number 3.0 rests on. The 1,075,000 is the observed LTEE throughput (G_f = 1,322) carried over 252,000 generations and set against a requirement. G_f is an aggregate rate, so the serial charge does not touch it (M-706). 3.0 s8.1 says as much: the rate "is not a sequential rate that needs to be divided by a parallelism factor". The post's summary that the "immense ratios depend above all on" the serial confusion (L29) is therefore wrong for the headline. The serial step is in s8.2's drift count and in s8.6, and those are replies to objections. Where the post reaches the headline, its thesis read literally ("comparing unlike quantities", L7) misreads 3.0, which compares fixations with fixations. Its real objection is the transfer, and there the thread gives no number. KITTENS's linear scaling is not repeated, and on 3.0's own mutator exponents a scaled transfer still leaves 77×-445× (M-916). s8.2's main defence goes unanswered: removing neutral substitutions cuts both the requirement and the throughput, and nobody in the thread computes the two neutral shares (M-927). The neutral count itself is 1.8× short, and the comment's way of closing that gap fails on its own premise. A full pipe at the split (RE-18) keeps the count at exactly μL T = 9.68M. The in-transit stock of 1.54M-5.07M only cancels the empty-start deficit (M-929). Ancestral polymorphism closes the gap only at N_anc ≈ 10⁵. At the human Nₑ 3.0 uses it closes 9.8-32.4% (M-929). The LTEE deceleration is real on more than two points: the first 30,000 generations give 33.4 net high-frequency calls and the last 30,000 give 12.0, and the second half is still smaller with Ara+5 removed (1.32×; M-929). 3.0's s4.2 states openly that the net count includes displacement and argues that net counts are what species divergence measures. That is a defensible choice of comparator, not a concealed artefact. The s6.4 correction cuts both ways: at 3.0's "more realistic" s = 0.01, the post's own 768 still gives fitness 4.44×10⁻⁴, so "functionally dead" survives (M-929). Several of the thread's "ignores" charges misread a paper that devotes sections to parallel fixation, recombination, k = μ and hitchhiking. Even the authorship jab miscounts the authors. Finally, the 2Nₑ that the post corrects is the right figure for 3.0's other use of it, the haploid LTEE, and the correction for humans lowers Day's serial count further rather than raising it.

## 9. Critic-side steelman

On the day 3.0 appeared, an anonymous poster and three commenters found most of what the audit later confirmed, using 3.0's own numbers. s8.2's 4-13 divides time by one fixation's duration, and 3.0's own s4.3 writes the neutral count as μ_genome × G. Applied to 3.0's human inputs, that formula gives 9.68M per lineage, 1.8× short of the SNV-only requirement rather than 91,600× (M-212, M-916). That is a contradiction inside the paper (rule N), and the defence 3.0 gives, that human neutrals ride on sweeps, contradicts the paper's own LTEE formula, which does not depend on the number of sweeps. The 2Nₑ is the haploid figure used for a diploid species (M-203). The 410M requirement does not add up from the components 3.0 lists: 222M literally, 409M only if 187 Mb is counted twice (M-009). And bases are not events (M-011, A3x `supported`). The 1,140 inversions are a six-ape count (M-009). Generation time is irrelevant to a per-generation ceiling, yet 3.0 lists it as an advantage, and "No recombination overhead" points the wrong way (A5f `supported`). The LTEE counting rules do not survive their own table. Methods 52% apart are called cross-validation. A −906 enters the mutator mean and becomes a population with "zero fixations" (E5 `supported`). Counts that should never fall under true fixation fall in 8 of 25 population-intervals. The −3.8 that s4.2 calls "not an artifact" is one population's fall from 36 to 7, and without it the interval is +2.5 (M-929). The deceleration 3.0 draws from 12.6 against 8.6 shrinks from 2.78× to 1.32× when the past-sample zero is removed. s6.4's product is ten times its own factors, and per individual the deleterious count is 768. At 3.0's own "extremely conservative" s = 0.001, that is a 54% fitness cost, not 98% (M-929). The thread also shows how to be wrong in public. It corrects its own link, its disclosure and its author count within hours. Ancestral polymorphism, which the post names (L13, L15) and the audit already treats as the term that closes the gap at N_anc ≈ 10⁵ (B4a, B5f), is the step the commenter reached for in RE-17. The full-pipe wording was the wrong vehicle for it, but the destination is the one the coalescent gives (M-219). The adaptive count stays open, but 3.0 claims a mathematical impossibility, and an impossibility claim fails when its neutral arithmetic is 1.8×, not a million.

## 10. Bottom line

RE-1 is the first published critique of MITTENS 3.0, and its arithmetic, and its thread's, holds throughout. Every relay of 3.0's numbers reproduces. Its central point is right and internal to the paper: s8.2's 4-13 is a serial division, and 3.0's own s4.3 formula gives 9.68M neutral substitutions per lineage, within 2× of the SNV-only requirement. It also finds three of 3.0's own errors (s6.4, the 410M sum, 2Nₑ for a diploid), and it shows that the LTEE counting rules contradict their own table. It overreaches in two places: in saying that the headline ratio rests "above all" on the serial confusion (the headline uses an aggregate rate), and, in justatest90's comment, in saying that a full ancestral pipe closes "much" of the 1.8× (it closes none; ancestral polymorphism closes it at N_anc ≈ 10⁵). The critics may fairly take the internal contradiction in s8.2 and the counting-rule problems. Day may fairly take that the headline transfer, the "same proportion" reply and the adaptive count are untouched, and that the LTEE slowdown survives a half-split.
