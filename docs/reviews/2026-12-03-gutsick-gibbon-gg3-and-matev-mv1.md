# Review: "Vox Day is Wrong on Evolution According to Every Scientist But Ten*" (Gutsick Gibbon, r/DebateEvolution) and its thread; and Matev's comments under McCarthy (Substack)

_Not an audit check; no claim file, verdict or count changed._ <!-- D-41: one neutral review per source; both sides at equal depth (hard rule 1) -->

**Sources.** Two thin sources on one page.

**GG-3.** Gutsick_Gibbon (Reddit username; the post signs "Gutsick Gibbon here"), [reddit.com/r/DebateEvolution/comments/1wv4zeg](https://www.reddit.com/r/DebateEvolution/comments/1wv4zeg/), posted 2026-10-01 17:04 UTC (`created_utc` 1790874242 in the Arctic Shift JSON), public, 359 words, with a thread of 157 comment objects (the post's `num_comments` field reads 142; the 2026-10-09 bibliography fetch had 137). Fetched read-only 2026-12-03 into gitignored `sources/raw/gg3-2026-12-03/`: `post-1wv4zeg.json` sha256 `4e4030a00d322ff4d9a899fd73edbf7052d65d6ef6d598fd378d4e21fdf0dfa6` (archived 31 s after posting, unedited), `tree-1wv4zeg.json` sha256 `b44c9f9c5bcbe685e131fc08b3868e842b04df66d5f910038ccc86aa54a3751b`. The tree hash differs from the bibliography row (`ed4b783e…`): the archive has re-serialised the tree and now holds comments up to 2026-10-17. The three quotes on file (RE-12 in the post, RE-14 and RE-15 by Fun-Friendship4898) are exact substrings of the fetch. Bibliography key GG-3; source map [`reddit-gg3.md`](../research/math/sources/reddit-gg3.md).

**MV-1.** Matev (Substack display name, handle @ns670106; no posts, no bio), seven comments under Dennis McCarthy's "Why Probability Zero is Wrong" (one, 2026-09-17) and "Vox Day Responds" (six, 2026-09-18 to 2026-11-01), public. No new fetch: the D-41 item-1 copies in `sources/raw/mccarthy-mc1-2026-11-26/` were reused, `comments.json` sha256 `e7a91ff112c935c566680858f73851763076cdb4e26a865be445d617f1dd5616` and `comments-vdr.json` sha256 `4bdd3432f791d126f36c1ac7fe3c4401eb460063963f9d5a8ee5a5a22bb8c51d`. Both differ from the MV-1 bibliography row (`cba6b15b…`, `b35ba106…`, snapshots not held), so the text was compared: RF-1 to RF-5 are exact substrings. Three of the seven comments were mapped for the [McCarthy "Vox Day Responds" review](2026-11-26-dennis-mccarthy-vox-day-responds.md) (`mccarthy-mc2.md` rows 57-59) and are linked here, not redone. Source map [`matev-mv1.md`](../research/math/sources/matev-mv1.md).

Arithmetic not held elsewhere is in record M-930. Locators: `L<n>` is line n of the GG-3 post, `#<id>` a Reddit comment, `mc1c#`/`mc2c#` a Substack comment in the MC-1 or MC-2 thread, `3.0 s<n>` a section of MITTENS 3.0 (Z23003785 v1, read from VID-01's sha256-matched copy). Day's blog posts that both sources quote (2026-02-04, 2026-09-25, 2026-09-27, 2026-10-01) are not held; every Day sentence on this page is a relay (rule U).

**Thread.** The map holds 32 of the 157 GG-3 comments: those with a point bearing on MITTENS, the Day-side ones and three on credentials or rhetoric. The rest are thanks, insults, theology, or about Will Duffy and Day as persons (one line each at the end of the map). No comment is by Day. The Day-side voices are Karl Oehking (a six-point defence relayed from Facebook, #pdaskeo), RobertByers1 (on credentials, #pdcflmf) and Lonely_Cupcake5983 (theology, a question about Nₑ). In the Substack threads no one answers any Matev comment, Day included; the first is itself a reply to Day (mc1c#337302874).

---

## 1. The argument

**GG-3** has no maths. It answers a line from Day's blog with a counter-count:

> "math which has been confirmed by every major AI system and more than 10 math PhDs is “stupid”." (L9, Day, relayed)

> "Now I am only aware of three people with doctorates who have "vetted" Day's work, and they are all associates of the Discovery Institute" (L13, RE-12)

> "If you have a bachelors, masters, or doctorate and have reviewed any of Day's work please leave a comment outlining your favorite blunder and your credentials." (L17)

The thread answers. Ten replies state a degree (one is signed "Am Major AI Model") and name an error (M-930); the one long computation is Tricky_Okra8291's (#pdbgj4h), and Fun-Friendship4898 dissects the 205M (RE-14, RE-15, already used by R4 GAP-07b). The post argues against Day's primary text where it quotes 3.0 (accurately), and against unheld blog posts elsewhere.

**MV-1** is a critic's reading of Day's Zenodo papers and blog. Its new maths is on the Bernoulli Barrier (Z18167588):

> "While this coefficient of variation does go to zero as n increases, the variance of the beneficial allele count of an individual just increases as n increases." (mc1c#338963242, RF-1)

The rest is the N/Nₑ reductio and the 8.25 critique (RF-2, RF-3), the units of G_f (RF-4), a binomial test of the 180 (RF-5), the bacterial rate (mc2c#347329000) and credentials (mc2c#345874325).

## 2. The maths, located and rebuilt

**Model.** Neither source has a model of its own. GG-3's commenters audit 3.0 with the neutral identity k = μ, Kimura's fixation probability and Yoo's SDR classes; Tricky_Okra8291 runs an LTEE thought experiment with human parameters. Matev audits Z18167588's coefficient-of-variation step and Day's blog arithmetic. None computes the adaptive count or a scaled transfer.

| Step | Equation (author's) | Inputs | Library object | Check |
|---|---|---|---|---|
| Neutral rate (oscardssmith) | supply × p_fix | "population size * 65" × 1/(2N) (#pd8up6t) | M-209, M-213, new M-930 | reading 1 (N people): 32.5 per generation, correct; reading 2 (2N copies): 65, 2× high |
| s8.2 off by orders (Sinaticus) | 2Nμ per site | #pd8us8a | M-209, M-706, M-930 | 9,676,800 against 3.0's 3.82-12.6: 10^5.89-10^6.40 |
| LTEE rate (Tricky) | 60,000 / 36.8 | #pdbgj4h | M-929, M-930 | slip: 1,630.4; 1,359 is 50,000/36.8 |
| LTEE drift time (Tricky) | 2N, haploid | N = 3×10⁷ (3.0 s2) | M-203, M-916, M-930 | holds: 6×10⁷, 1,000× the 60,000 elapsed |
| Human drift time (Tricky) | 4N | Nₑ = 10,000 | M-203, M-916 | holds: 40,000 |
| Neutral rate (Tricky) | k = μ, μ = 70 per individual | #pdbgj4h | M-213, M-930 | candidate error: k is per gamete, 35 (38.4 at 3.0's inputs) |
| LTEE with human parameters (Tricky) | 70 × 20,000; 60,000 / 1.4M | #pdbgj4h | M-930 | arithmetic holds; at the per-gamete rate 768,000 and 0.078 gen/fix (−45.1%) |
| Human count (Tricky) | 70 × 300,000 | #pdbgj4h | M-212, M-930 | 21M stated; per lineage 10.5M-11.52M, 1.52-1.67× short of 17.5M |
| Beneficial vs neutral rate (evocativename) | p_fix ∝ 1/Nₑ | #pd9atcm; M-113 | M-113, M-209, M-930 | per neutral allele, yes; beneficial rate scales with N (3,000× from 10⁴ to 3×10⁷ at s = 0.01) |
| The 410M (RE-14) | 2 × 187 Mb + 35M | #pdbyv0a | M-009 | holds as reconstruction: 409M |
| CV against variance (Matev, RF-1; Artistic-Course-1334) | K ~ Binomial(n, p) | Z18167588 via claim G | M-702 | holds: Var 39,250 rises, CV 0.252% falls |
| Fitness model (new) | Var(w)/w̄², additive; Var(ln w), multiplicative | s = 0.01, p = ½ | M-702, M-930 | additive falls 109×, multiplicative rises 157× (n = 1,000 → 157,000) |
| "Fitness ratio" (Matev) | (1.01)^1,474 printed as 14.7 | Z18167588 | M-701 | holds: 2.34×10⁶ multiplicative; 14.74 additive |
| N/Nₑ > 1 (Matev, RF-2) | 2N × 1/(2Nₑ) | mc2c#345248135 | M-209 | holds (claim B7) |
| Day's 8.25 (relayed by Matev) | 330,000 × 400,000 / 1.6×10¹⁰ | mc2c#345248135 | M-212, M-915 | 8.25 and 2,424,242 reproduce; "133x" does not; B3e `contradicted` |
| One run (Matev against Day) | SD of Binomial(M, p) | M = 4.5×10¹¹, p = 5×10⁻⁵ | M-704, M-930 | SD 4,743.3 on 22.5M, CV 2.1×10⁻⁴ |
| P(≤ 180) (Matev, RF-5) | binomial tail | mean 9,676,800 (k = μ) | M-711, M-930 | log10 P = −4,201,652.7; at Day's mean 8.25, P = 1 |
| Units (Matev RF-4; oscardssmith #pdd4pxs) | X = A × B | — | M-016 | holds (A2i internal `holds`) |

**Numbers, recomputed** from the authors' inputs only (each one asserted in the record named):
- oscardssmith: N × 65 / (2N) = 32.5, against 3.0's own per-individual 2 × 38.4 = 76.8 (M-930).
- Sinaticus_Apologia: 9,676,800 / 12.6 = 768,000 and 9,676,800 / 3.818 = 2,534,400, i.e. 10^5.89-10^6.40 (M-212, M-930).
- Tricky_Okra8291: 60,000 / 36.8 = 1,630.4; 60,000 / 45.4 = 1,321.6; 2 × 3×10⁷ = 6×10⁷ = 1,000 × 60,000; 70 / 0.001 = 70,000 and 0.001 / 4.1×10⁻⁴ = 2.44; 70 × 20,000 = 1,400,000; 60,000 / 1.4×10⁶ = 0.0429; 1/70 = 0.0143; 70 × 300,000 = 21,000,000 (M-930).
- The same at the per-gamete rate: 38.4 × 20,000 = 768,000 (−45.1%); 60,000 / 768,000 = 0.0781; 1/38.4 = 0.026; 38.4 × 300,000 = 11,520,000 and 35 × 300,000 = 10,500,000; 17.5M / those = 1.519 and 1.667. Read pairwise (both lineages), 2 × 35 × 300,000 = 21M against about 35M SNV differences: 1.667 again (M-930).
- evocativename: Kimura's P_fix at s = 0.01 is 0.0198 at N = 10⁴ and at N = 3×10⁷, so 2Nμ_b × P_fix rises 3,000×; the neutral 2Nμ × 1/(2N) = μ at both (M-113, M-930).
- RE-14: 2 × 187×10⁶ + 35×10⁶ = 409×10⁶, 0.24% from 410×10⁶ (M-009, M-930).
- Bernoulli Barrier, additive fitness w = 1 + sK: Var(w)/w̄² = 6.944×10⁻⁴ at n = 1,000 and 6.353×10⁻⁶ at n = 157,000 (109.3× lower); the per-locus relative effect s/w̄ falls from 1.667×10⁻³ to 1.272×10⁻⁵. Multiplicative fitness: Var(ln w) = 0.02475 and 3.886 (157× higher) (M-702, M-930).
- Binomial test: Poisson log10 P(X ≤ 180) = −4,201,652.7 at mean 9,676,800 and −9,770,631.8 at 22.5M; at mean 8.25, P(X > 180) < 10⁻¹⁵⁰. One run at McCarthy's inputs: 4,743.3 / 22.5×10⁶ = 2.11×10⁻⁴ (M-704, M-930).
- Artistic-Course-1334 against Matev: character similarity of three sentence pairs 0.927, 0.882, 0.853 (joined 0.882) (M-930).

The arithmetic in both sources holds as written, with two exceptions in Tricky_Okra8291's comment: a mixed-row division (a slip) and k = μ taken per individual instead of per gamete (an error at the number, §4). What is in dispute is what the numbers measure: an aggregate or a serial count, per-allele probability or substitution rate, the CV of a count or the variance of fitness.

## 3. What holds

**For the critics (the thread and Matev):**
- *s8.2's drift count is serial, and the thread says so from five directions* (Sinaticus_Apologia, Dramatic-Society-450, Wrevellyn, justatest90, Tricky_Okra8291 #pddj28v). Against the neutral count of 9.68M per lineage the 4-13 is off by 10^5.9-10^6.4 (M-212, M-930). justatest90 repeats the [RE-1](2026-12-03-reddit-dumb-and-dumber-mittens-3.md) point exactly: 3.0's own s4.3 formula at its s6.4 inputs gives 9.7M against 17.5M (M-916; claim A5c).
- *The population geneticist splits 3.0 where the library does.* "he was correct that his e. coli based rate took parallel fixation into account … he repeatedly treats the human per-site average time to fixation the same way which is just objectively wrong" (#pddj28v). That is M-706's conclusion: G_f is aggregate, s8.2 is serial. 4Nₑ = 40,000 lies inside the 60,000 LTEE generations and inside 252,000 (M-916). Even with the factor-2 correction, the LTEE run with human parameters gives 0.078 generations per fixation against 3.0's 1,359, more than four orders of magnitude (M-930).
- *The 205M.* RE-14 finds the only route to 410M (2 × 187 Mb + 35M = 409M; M-009), and RE-15 and its comment make the bases-against-events point that A3x holds `supported` (M-011; R4 GAP-07b independently finds 85% of the unaligned human sequence in centromere models).
- *The Bernoulli Barrier's CV step.* Matev's RF-1 (claim G5, internal `holds`) and its near-copy at #pdcy1fo: the variance of the allele count rises with n; only the CV falls (M-702). Under the multiplicative fitness the paper states, the log-fitness variance that sets the response rises 157× from 1,000 to 157,000 loci (M-702, M-930), and R4 G1 finds no per-locus fall. Matev also caught the additive-multiplicative mix in the "fitness ratio" (M-701) and the unargued step from "selection must discriminate" to "the extremes must exist" (M-701).
- *Day's 8.25 and the "one run" reply.* The N/Nₑ reductio (RF-2) shows Day's k = μN/Nₑ gives a probability above one (M-209; B7 `supported`). The 8.25 applies 1/(2 × 8×10⁹) to mutations 400,000 generations old (RF-3; B3e `contradicted`). Day's answer to McCarthy, that an expectation is "not a guaranteed throughput", has a number against it: at McCarthy's inputs the spread is 0.02% of the mean (M-704). These were scored in the [McCarthy "Vox Day Responds" review](2026-11-26-dennis-mccarthy-vox-day-responds.md).
- *Units.* oscardssmith's #pdd4pxs and Matev's RF-4 make the same point: a high per-year rate that comes from a short generation says nothing about generations per fixation (M-016; A2i internal `holds`).
- *Epistemics.* theresa_richter's "your math doesn't accurately model reality" (#pd8y24d) is the audit's own split between internal and external verdicts. The post asks for a named blunder with each credential, which a reader can check; Day's L9 names no endorser and no step.

**For Day:**
- *G_f is aggregate, and the critics in this thread concede it.* Tricky_Okra8291 ("He's right: those 36.8 mutations were going to fixation in parallel", #pdbgj4h), Fun-Friendship4898 ("Using his definition, then yes", #pdcdvzf), evocativename ("I mean, it does account for that", #pdc33e6) and Goldeneye0242's lay question (#ph44pwd) all grant 3.0 s8.1 for the LTEE. The thread's charges that the headline is serial (#pdc1m5n read of G_f, #ph5g3op reading 1, #pdb4bcu) misread it (M-706).
- *3.0's "larger populations … fix them more efficiently" holds.* evocativename's objection (#pd9atcm) uses the neutral per-allele probability; 3.0's sentence is about beneficial mutations, whose substitution rate rises with N (3,000× from 10⁴ to 3×10⁷ at s = 0.01; M-930). evocativename's "most traits will only fix by drift" in the LTEE is wrong on the thread's own numbers: drift needs 6×10⁷ generations there (M-930).
- *No duplicates are dropped in 3.0.* DarwinZDF42's "My guy, the duplicates still count" (#ph5g3op) and "only counted a single time substitutions that occurred in more than one population" (#ph7r6cd) do not describe 3.0, whose 45.4 and 36.8 are means of per-population counts (s4.1; M-929). They may describe a later post that is not held.
- *The thread's strongest computation overstates the neutral rate by 2×.* Tricky_Okra8291 takes k = μ with the per-individual count of about 70. k = μ is per gamete; genome-wide it is 35 at that count, 38.4 at 3.0's inputs (M-213). "that accounts for the expected ~20 million fixed differences" becomes 10.5M-11.5M per lineage, 1.5-1.7× short (M-930): the same gap RE-1, KITTENS and the library find (M-916), closed only by ancestral polymorphism (M-929). oscardssmith's "completely refutes" (#pd8up6t) skips the same gap.
- *The CV step is not empty under additive fitness.* In relative terms Fisher's rate is Var(w)/w̄², the squared CV of fitness. Under additive fitness with a large mean, that does fall with n, by 109× from 1,000 to 157,000 loci (M-930), because each locus's relative effect s/w̄ shrinks. The paper's printed 14.7 is the additive figure (M-701), so on the arithmetic the paper actually does, the falling-response claim has a real basis. Neither Matev nor the near-copy notices this. Its cause is the additive model, not parallel fixation "destroying" variance, and the paper's stated model is multiplicative.
- *Matev's binomial test restates the dispute.* P(X ≤ 180) = 10^−4.2 million holds only if the neutral count follows k = μ (M-930). Under Day's own inputs (mean 8.25) a count of 180 is certain. The test does not decide between the models; it shows how far apart they are.
- *The adaptive count and the transfer are untouched.* No one in either source computes the adaptive fixations the human lineage needs or how the LTEE rate scales with supply (A2e open). Karl Oehking's relayed demand, "give me the empirically supported replacement value, and show how much that changes the result" (#pdaskeo), is fair; the thread meets it for the neutral count only.
- *Credentials cut both ways.* The post's head count (L21) is the same form as Day's "10 math PhDs", and RobertByers1's "no degrees needed" (#pdcflmf) is the standard this page applies. Matev's charge that Day disowns "credentialism" while mocking Gutsick Gibbon's schooling (mc2c#345874325) is fair as an inconsistency; his own reading of Day's calculus history is the same move in reverse.
- *Charity from a critic.* Matev grants that Day "constantly says he is not" arguing one fixation at a time (mc2c#375583044) and offers a charitable explanation of Day's refusals (mc2c#339796317).

## 4. What fails

### Errors (rule R1: correcting it moves the stated conclusion by >25% or flips it)
- **Tricky_Okra8291, "the average rate of neutral fixations per generation (k) equals the per-individual mutation rate (k = μ)" (#pdbgj4h).** k = μ uses the per-gamete rate; the per-individual count is twice that (M-213). Correcting it moves the stated 1.4M to 768,000 (−45.1%) and the stated 21M to 10.5M-11.5M (−45% to −50%), and it flips the sentence "that accounts for the expected ~20 million fixed differences" to 1.5-1.7× short under either reading (§7). It does not flip the comment's main conclusion: 0.078 against 1,359 generations per fixation is still four orders apart (M-930).
- No error in the post (it has no numbers). None in Matev's arithmetic; his binomial test is stated, not computed.
- On Day's side, the relayed 8.25 calculation is already `contradicted` (B3e) and its "133x" does not reproduce (M-915). Nothing new.

### Non-sequiturs and hidden premises (rules N, U)
- **"which ignores that the rate of fixation of an allele is inversely proportional to the effective population size" (#pd9atcm).** Premise: per-allele neutral p_fix = 1/(2N). Conclusion: 3.0's beneficial-rate sentence is wrong. Missing step: per-allele probability is not the substitution rate; for beneficial alleles the rate rises with N (M-113, M-930).
- **"he removed duplicates that occurred on more than one population" (#ph5g3op).** Against 3.0 the premise is false (per-population means, M-929); against the later post it is a relay (rule U, `unverifiable`).
- **"He's saying that every generation one person passes on exactly one (neutral) mutation to their offspring" (#pdb4bcu).** 3.0 uses 38.4 per genome; the serial count is a time division (M-706). Misread.
- **"he can't even get basic addition and multiplication right" (#pd96ru6).** Two real slips (s6.4's 38,400, the 410M sum) do not make the main formula's arithmetic wrong (M-001). Generalisation.
- **"Ignores how selective sweeps cause many fixations, mostly for neutral variation" (#pd99y5x).** 3.0 s4.3 counts hitchhikers (M-916). Misread of 3.0; the book is not held.
- **"It is not calculable" (#pddrjbs)** and **"A smaller population will have faster fixation" (#pdauj94).** The neutral rate is calculable and independent of N (M-209); only per-allele time scales with N (M-203).
- **"But that is not the same as calculating ten successive fixation events" (Karl Oehking, relayed, #pdaskeo).** The Day-side defence frames MITTENS as successive fixations, the reading 3.0 s8.1 disowns for G_f ("not a sequential rate"). *Implicit:* "successive" means order, not timing; on that reading the point is consistent with M-706. Reading-dependent (§7).
- **Matev's binomial test (RF-5, mc2c#347329000).** *Implicit:* neutral k = μ. With it the conclusion follows; without it (Day's 8.25 model) the test says nothing (M-930).
- **Matev's "credentialism" charge (mc2c#345874325).** Its premise about Day's stated view is not held (rule F).
- **Relays (rule U).** Day's L9 line and Matev's Day quotes come from unheld blog posts; gitgud_x's drift-and-selection charge rests on two unheld blog posts (#pd9e9l9). Artistic-Course-1334's comment (#pdcy1fo) repeats Matev's mc1c#338963242 almost word for word without naming him (similarity 0.88, M-930); counted once, not as an independent check. Whether it is the same author is not known.
- **Rule F inputs.** "three people with doctorates … associates of the Discovery Institute" (L13), the "several orders of magnitude" beneficial-allele count (#pd99y5x), Yoo's "5.6 and 6.3 mya" (#pdebkr5), Bastian et al. 2026 (#pd8ukg6), the ILS "millions" (#pfh2nn2). Each is `unverifiable` here.

## 5. Slips (rules R1, SC; ledger level)

- **Tricky_Okra8291: "dividing the number of generations in the LTEE (60,000) by the number of fixed mutations (36.8)"** gives 1,630, not 1,359; 1,359 is 50,000/36.8 (3.0 s3.3), and the headline is 60,000/45.4 = 1,322 (M-930). No move: the comment's comparison is four orders wide.
- **Tricky_Okra8291: E. coli μ "~0.001"** against 3.0's 4.1×10⁻⁴ (2.44×). "Several orders of magnitude" holds either way (70,000 against 93,659). **"both Vox and his critics agree on the number"** (Nₑ 10,000, #pddn6mb): 3.0 gives 10,000-33,000, but Day's February calculation used 3,300 (mc2c#345248135). Partial.
- **oscardssmith: "the fastest possible mutation rate"** (#pdd4pxs) for fixation rate; and the phrase is not in 3.0 (it is Day's 2022 wording, as Matev quotes it).
- **evocativename: "plated bacteria"**: the LTEE is serial transfer in liquid medium (RE-07).
- **justatest90: "3.2 × 109 bp"**: a lost superscript.
- **Matev: "the Zendo paper"** (mc1c#338963242) and "it very generous" (RF-4): typos. Day, relayed: "the 1,600 per generation number" for generations per fixation (mc2c#347329000).
- **The post: "Every Scientist But Ten*"** (title) against L13's three: rhetoric, not a slip (§6).

## 6. Rhetoric (rule RH)

| Quote (locator) | Device | Audience | Function | Dialectical core | Better answer (aimed at the move, never at the person) |
|---|---|---|---|---|---|
| "math which has been confirmed by every major AI system and more than 10 math PhDs" (Day, relayed, L9) | appeal to authority; unnamed endorsers | Day's readers | borrow standing | none: no endorser, no checked step | "Name the step each one checked. s8.2's division and s6.4's product are where checks are needed." The same line in [GG-4 window 3](2026-12-03-gutsick-gibbon-roast-w3-38400-slip-neutral-count.md). |
| "Vox Day is Wrong on Evolution According to Every Scientist But Ten*" (title) | inverted head count with an asterisk | the sub, the poster's viewers | cast Day as alone against a consensus | none; L13 says three, and no count of scientists is given | "Ten unnamed PhDs prove nothing, and neither does a count of named ones. Here are the steps that fail." |
| "I'm hoping to have a nice count of "credentialed people who think Day's math … is steaming hot garbage"" (L21) | counter-authority; head count | the sub, a video audience | answer a count with a count | the blunders attached to each entry | The post's own L17 is the better version: a named blunder per entry. The count adds nothing; the ten blunders are checkable, and six hold in full or in the main (§7). |
| "another post on this loser" (L3); "this clown" (L15); "Yes Day is a dweeb" (L27) | insult | the sub | contempt | none | "Leave the person out. The s8.2 division is enough." |
| "it uses ridicule, appeals to credentials, and frames the exercise as collecting evidence that Day’s mathematics is wrong" (#pd9qqg4, relaying ChatGPT; removed by a moderator) | critique of the post's rhetoric | the poster | redirect to the steps | accurate of L15, L17, L21 | Fair as a description. Its proposed text ("Here are the claims. Here are the calculations.") is the better answer to Day's L9. |
| "Credentials: Am Major AI Model" (#pdcrd62) | parody | the sub | mock "every major AI system" | the three points above it hold (M-212, M-503, M-706) | Fair as parody; the points stand without the signature. |
| "A young woman who is still in school for biology and probably hasn’t even passed a single math exam at her fifth-rate university …" (Day, relayed, mc2c#345874325) | ad hominem on credentials and school | Day's readers | dismiss a critic before her video | none; the video's maths is in the GG-4 maps | "Score the video's numbers. The 38,400 she found is in 3.0." |
| "I don't know how to interpret the following other than as him admitting to repeatedly either failing or having to drop his calculus class." (mc2c#345874325) | tu quoque on credentials | Substack readers | turn Day's credential attack on him | the inconsistency in the same comment | "Credentials decide nothing either way. Day's k = μN/Nₑ fails on its own terms (RF-2)." |
| "Biologists are stupid and innumerate …" (Day, relayed, mc2c#347329000) | group insult | Day's readers | dismiss the field's data | none | "Show which reported count is wrong. 3.0's table uses those biologists' data." |
| "It has not been submitted to peer review for the obvious and observable reason that I have no peers." (Day, relayed, #pdcy1fo) | self-praise | Day's readers | pre-empt the peer-review objection | none | "A preprint is fine. Its numbers can be checked; most do, s6.4 and the 410M don't." |
| "It is not calculable and any attempt to do so comes from ignorance and/or dishonesty." (#pddrjbs) | overclaim; motive charge | the sub | close the question | none; k = μ is calculable (M-209) | "The neutral rate is μ; the open part is the adaptive count." |
| "The “appeal to supermutation” is therefore a massive strawman of his own creation" (#pfh2nn2) | "strawman", motive claim | the sub | dismiss 3.0 s5-s6 | uncited (rule F) | "Say who made the objection and whether 3.0 answers it." |
| "anyways in origin subjects its a contention on evidence so anyone sharp enough to keep up is equal to anyone. no degrees needed." (#pdcflmf, Day-side) | anti-credential appeal | the sub | reject the post's frame | the standard this page uses | Fair, and it applies to Day's "math PhDs" judging population genetics. |
| "The creator was always stressing that the script was reviewed by 5 phds, but when asked who they were, he couldn't answer." (#pd9ya3c) | analogy, parody | the sub | liken L9 to unnamed endorsers elsewhere | the unnamed endorsers of L9 | Fair as a parallel; it is not evidence about Day's endorsers. |

Rhetoric changes no verdict. Day's lines (endorsement counts, the attack on Gutsick Gibbon's schooling, "no peers") and the critics' lines (the title, insults, the head count, the calculus jab) are held to the same standard: a credential, named or not, is not a step.

## 7. Verdicts under the audit's rule (informal; not entered in any claim file)

| Statement (locator) | Reading | Internal | Fidelity | External | Note |
|---|---|---|---|---|---|
| "Now I am only aware of three people with doctorates who have "vetted" Day's work" (L13, RE-12) | as stated | n/a | unverifiable | n/a | no names; epistemic |
| "Probability Zero (which contains all prior errors) is still for sale" (L19) | as stated | holds | n/a | n/a | scope point (M-003, M-008) |
| "forgets to multiply by the number of mutations per generation (roughly 65 mutations per person)" (#pd8up6t) | N people × 65 × 1/(2N) | holds | partial | contested | **reading-dependent**; field value; s8.2 states k = μ but does not use it (M-706) |
| | 2N copies × 65 × 1/(2N) | n/a | partial | n/a | 2× high (M-213) |
| "this results in his math being VERY WRONG by SEVERAL orders of MAGNITUDE" (#pd8us8a) | of s8.2 | holds | accurate | contested | 10^5.9-10^6.4 (M-930); as G2 |
| "He's right: those 36.8 mutations were going to fixation in parallel" (#pdbgj4h) | as stated | holds | accurate | n/a | 3.0 s8.1; M-706 |
| "that accounts for the expected ~20 million fixed differences" (#pdbgj4h) | per lineage | arithmetic-error | n/a | contested | **reading-dependent**; 10.5M-11.5M, 1.5-1.7× short (M-930) |
| | pairwise (both lineages) | non-sequitur | n/a | contested | 21M against about 35M differences, 1.67× short; field value (the 21M itself is right) |
| "he repeatedly treats the human per-site average time to fixation the same way which is just objectively wrong" (#pddj28v) | as stated | holds | accurate | contested | G2, M-706 |
| "which ignores that the rate of fixation of an allele is inversely proportional to the effective population size" (#pd9atcm) | as stated, against 3.0 s2 | non-sequitur | misread | n/a | 3.0's sentence is about beneficial rate (M-930) |
| "If anything, plated bacteria are generally under relaxed selection, so most traits will only fix by drift." (#pd9atcm) | of the LTEE | n/a | n/a | contradicted | 2N = 6×10⁷ generations (M-930) |
| "My guy, the duplicates still count." (#ph5g3op) | of 3.0 | n/a | misread | n/a | **reading-dependent**; per-population means (M-929) |
| | of the later post (not held) | n/a | unverifiable | n/a | field value |
| "the way he actually describes his math … is serial fixation" (#ph5g3op) | of s8.2 | holds | accurate | contested | **reading-dependent**; field value (G2) |
| | of G_f | n/a | misread | n/a | 3.0 s8.1 (M-706) |
| "It seems like he (or rather, his LLM), is multiplying 187Mb by 2, then adding the 35 million SNVs onto it?" (RE-14) | as stated | holds | accurate | supported | M-009 |
| "So, the existence of these SDRs does not mean that there is 187Mb of changes that need to be accounted for." (#pdebkr5) | as stated | holds | n/a | supported | A3x |
| "That's a \~2× gap, not 91,600×" (#pdcrd62) | as stated | holds | accurate | contested | as B5f (M-916) |
| "While this coefficient of variation does go to zero as n increases, the variance … just increases as n increases." (RF-1; #pdcy1fo) | as stated | holds | n/a | n/a | G5 |
| "no explanation is given for why the standard deviation with respect to the mean decreasing would cause a problem for selection" (mc1c#338963242) | under the paper's stated multiplicative fitness | holds | n/a | contested | **reading-dependent**; field value (G external `contested`) |
| | under the additive fitness the 14.7 uses | non-sequitur | n/a | contested | relative variance falls 109× (M-930) |
| "the computation for the "fitness ratio" … is written in multiplicative form and then gives the numerical answer that would result from additive fitness" (mc1c#338963242) | as stated | holds | accurate | n/a | M-701 |
| "the probability that some allele from this set will eventually fix would be 2N/(2Nₑ) = N/Nₑ" (RF-2) | as stated | holds | accurate | supported | B7 |
| "the rate that was used was not generous at all, but way too low" (mc2c#347329000) | given neutral k = μ | holds | n/a | contested | **reading-dependent**; field value (M-930) |
| | as an independent test | non-sequitur | n/a | contested | presupposes k = μ |
| "Show me which parameter in the MITTENS calculation is empirically wrong" (Oehking, relayed, #pdaskeo) | as stated | holds | n/a | n/a | fair demand; met for the neutral count (M-212) |
| "But that is not the same as calculating ten successive fixation events." (Oehking, relayed, #pdaskeo) | "successive" = order | holds | partial | contested | **reading-dependent**; field value |
| | "successive" = one at a time | non-sequitur | misread | contested | 3.0 s8.1: "not a sequential rate" |
| "He is normally very critical of what he calls "credentialism"" (mc2c#345874325) | as stated | n/a | unverifiable | n/a | Day's statements not held |

Rule RD: seven statements are reading-dependent. Each field value takes the reading under which the statement is most defensible. No Day statement in these sources needs scoring beyond what the library holds: Day takes no part in the GG-3 thread, his relayed blog lines are rhetoric or are scored in B3e, B7 and A2i, and his 3.0 sentences are scored in their own claim files (G2, A5c, A3a, E6, A2e). **The post's list, scored.** Of the ten entries (nine people, one AI; M-930), the named blunder holds in full or in the main for six (oscardssmith, Tricky_Okra8291, Dramatic-Society-450, Artistic-Course-1334, justatest90, Wrevellyn), is mixed for three (LordUlubulu, DarwinZDF42, evocativename) and is unverifiable for one (gitgud_x). The three self-described doctorates are among the six and the three, not a separate class.

## 8. Day-side steelman

The thread was called to list Day's blunders, and its most qualified participant began by conceding the point Day has pressed for a year: the LTEE rate is aggregate. "He's right: those 36.8 mutations were going to fixation in parallel in the experiment" (#pdbgj4h). Fun-Friendship4898 and evocativename grant the same, and the comments that call the headline serial misread 3.0 s8.1 (M-706). What remains is s8.2's drift count, a reply to an objection, not the 1,075,000. The thread's one serious computation then overstates the neutral rate by two: k = μ is per gamete, so Tricky_Okra8291's 21M is 10.5M-11.5M per lineage, 1.5-1.7× short of 17.5M, and its "that accounts for the expected ~20 million" fails under either reading (M-930). That is the same gap RE-1 and KITTENS leave, and it closes only with an ancestral population near 10⁵ (M-929). oscardssmith's "completely refutes" skips it. evocativename's objection to 3.0's "larger populations … fix them more efficiently" mixes up a per-allele probability with a substitution rate; for beneficial mutations, the ones 3.0's sentence is about, the rate rises with N, 3,000× from 10⁴ to 3×10⁷ (M-930), and the claim that LTEE traits "fix by drift" fails on the commenter's own numbers (6×10⁷ generations). DarwinZDF42's dropped-duplicates charge does not fit 3.0, whose counts are per population (M-929). On the Bernoulli Barrier, the CV step has a real basis that neither Matev nor his near-copy notices: in relative terms Fisher's rate is the squared CV of fitness, and under additive fitness, the model behind the paper's printed 14.7, that falls 109× from 1,000 to 157,000 loci (M-930). The paper mixes models, as Matev says, but on the arithmetic it actually does, the falling response is not an invention. Matev's binomial test assumes the neutral model it is meant to test; under Day's own inputs a count of 180 is certain (M-930). No one in either source computes the adaptive count or a scaled transfer, so Karl Oehking's challenge, "give me the empirically supported replacement value, and show how much that changes the result", is met only for neutrals. The credential game is symmetric: the post answers ten unnamed PhDs with a head count, its list's degrees are as unverifiable as Day's endorsers, one of its entries is an AI and another repeats Matev's words without naming him. Matev's own calculus jab is the move he faults Day for. And Matev concedes Day says, repeatedly, that he does not argue one fixation at a time (mc2c#375583044).

## 9. Critic-side steelman

Asked for blunders, an anonymous thread produced, in a day and with Day's own numbers, most of what the library took weeks to settle. s8.2's 4-13 divides time by one fixation's duration; five commenters say so, and the neutral count from 3.0's own s4.3 formula is 9.68M, off from 4-13 by 10^5.9-10^6.4 (M-212, M-930). The population geneticist grants G_f for the LTEE and then shows why it cannot carry to humans: drift in the LTEE needs 6×10⁷ generations while human 4Nₑ is 40,000, inside both the 60,000 LTEE generations and the 252,000 since the split. Run with human parameters, even after the factor-2 correction, the LTEE gives 0.078 generations per fixation against 1,359, four orders of magnitude (M-930). The factor 2 is a real error, but it moves the neutral count from "accounts for" to 1.5-1.7× short, not to a million, and the library already holds the term that closes that gap (ancestral polymorphism, M-929). Fun-Friendship4898 reconstructs the 410M as 2 × 187 Mb + 35M, the only route to it (M-009), and states the bases-against-events point that A3x holds `supported`; R4 GAP-07b independently confirms the centromeric share. On the Bernoulli Barrier Matev was first and right: the variance of the allele count rises with n while only the CV falls (G5 `holds`, M-702); under the multiplicative fitness the paper states, the log-fitness variance rises 157× (M-930); its "fitness ratio" prints an additive number under a multiplicative formula (M-701); and selection does not need the all-beneficial genotype to exist (M-701). The additive reading that rescues the CV step does so only by shrinking each locus's relative effect to 1.3×10⁻⁵, which is a property of a model no one defends for 157,000 loci, not of parallel fixation. Matev's N/Nₑ reductio shows Day's k = μN/Nₑ yields a probability above one (B7 `supported`), and the 8.25 applies today's 8×10⁹ to mutations 400,000 generations old (B3e `contradicted`). Day's "one run" reply is answered by a spread of 0.02% of the mean (M-704). Matev's units point (A2i `holds`) is the one oscardssmith makes in the thread. The binomial test does presuppose k = μ, but k = μ is not a critic's assumption; it is the standard result Day himself conceded in August (M-209), so testing 180 against it is fair. On credentials, the post asks for a named error with each degree, which is checkable; Day's L9 offers an unnamed count. Of the ten entries, six hold in full or in the main and none is shown wrong in full (§7). Day, meanwhile, attacks a critic's school while disowning credentialism (mc2c#345874325), and does not answer any of Matev's seven comments.

## 10. Bottom line

GG-3 is an epistemic post with no maths; its title and head count are rhetoric of the same form as the "10 math PhDs" they answer, and its call for a named blunder per credential is the better half. The thread's maths mostly holds: s8.2's serial count, k = μ against 4-13, the 410M route, bases against events, and the LTEE run with human parameters all stand, and its population geneticist concedes that G_f itself is aggregate. Its one real error is k = μ taken per individual, which halves the neutral count and turns "accounts for ~20 million" into 1.5-1.7× short, the gap the library already knows. Matev's new maths, the Bernoulli Barrier's CV-for-variance swap and the fitness-model mix, is right under the paper's stated model; under the additive model behind the paper's own 14.7 the relative response does fall, which neither side has said before. The critics may fairly take the serial count, the 205M and the Bernoulli critique; Day may fairly take the concessions on G_f, the beneficial-rate sentence, the duplicate charge and the factor 2, and both may note that the adaptive count is still uncomputed.
