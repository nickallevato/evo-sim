# Milestone 15b (catch-up): reviews #81 to #98 and the weekly refreshes of 2026-10-14 to 2026-12-09
*2026-12-11 · stage: R4 (in progress) · Q93close review `e5021ea`, fix `df9c6c6`; B2f review `e442d46`, fix `de3c1a2`; VID-01-score registered `e857d1f`, rulings `9699aa9`, fix `88c444d`, band 3d `83f4f4d`, R-9 check `13b0fc3`; L2 reviews `4b97637`, `74c5250`, `333afc0`, post hoc `b13aab3`; B1e-Q2 post hoc `56c6847`, fix `3c9df34`; O5 revert `2740ded`; L3 registered `f5b7e5e`, reviews `8432a1c`, `fb8b66d`, `eb593b4`, fix `e5e1a7d`; A2e-fidelity criterion `0fd4581`, write-up `0f8f64a`, review `61fc014`, fix `da89938`; B3-internal write-up `26dabc8`, review `38e19ef`, fix `4360f38`; E5-external registered `4cfe7e5`, write-up `cbf1e5f`, review `cf1fbf1`, fix `3269481`; F1a fix `4971d70`*

> **Update (2026-12-11, evening):** B internal is now `holds` (scoped), A2e external and F1a external `contested`, leaning contradicted (scoped), and A2e fidelity `unverifiable` is owner-approved (D-56, D-62) ([milestone 16](2026-12-11-3-owner-answers-and-six-verdict-moves.md)).

[Milestone 15](2026-12-11-1-human-map-cap-mutator-dfe-gene-flow-overlap-and-panel-sign.md) covered reviews #99 to #104 and noted that the work between [milestone 14](2026-10-13-1-t2t-dnds-alignment-method-overdispersion-null-adna-power-and-hf-final.md) and it had no post. This is that post, kept short. It covers nine checks integrated from 2026-10-13 to 2026-11-26 (reviews #81 to #98), the owner's revert of two verdict fields on 2026-10-13 (D-21), one fix pass (F1a) and the weekly source refreshes of 2026-10-14 to 2026-12-09. Everything here comes from the files of record: `research/checks/REVIEW.md`, the `results/R4-*.md` write-ups, the claim files and `docs/research/sources/refresh-*.md`.

**What a reader most needs first.**
- **Five verdict fields moved off `pending` and two moved back to it.** E5 external `pending` -> `supported`, scoped: Day's Ara-2 "-906" is the output of his correction formula, not a fixation count (a critic point), though the lineage structure he describes is real (a Day point). Ge internal `pending` -> `holds`: the Bernoulli Barrier is absent from MITTENS 3.0, so branch G's attacks on it do not reach his current headline argument (a Day point about his own text). B1e internal `pending` -> `holds` and external `pending` -> `contested`, both reading-dependent, from the new "closed-form" F(T) in his revised Zenodo paper. A2e fidelity `pending` -> `unverifiable`, still awaiting the owner's approval. On 2026-10-13 the owner sent B internal (`non-sequitur`) and A2e external (`contradicted`, scoped) back to `pending`, because each had moved on one review where three were required.
- **Most checks moved nothing.** L2 (a sourced hardness h for humans), L3 (asymptotic-MK alpha against the A2e flip), B1e-Q2 (Chalub and Kimura) and B3-internal moved no field. L3's licensed value, `contested`, does not move A2e external off `pending` by L3 alone.
- **The audit found and corrected its own errors in both directions.** VID-01-score records its third standing error against the critics from one source. B1e-Q2's registered miss was the audit's own float bug, and it had licensed a move against Day. The question put to the owner for the D-21 revert said the reverts removed values favourable to Day; both values were unfavourable to him. All of these are listed below.
- **No new critic text on MITTENS was found in any weekly refresh.** Day posted often: a series of replies to the Gutsick Gibbon panel, a conceded input (205 M down to 199,336,636), and a reply to the "Cambridge Rate Equation" whose Table 3 does not reproduce from its own inputs.

Reviews: Q93close, B2f, A2e-fidelity, B3-internal and E5-external had one combined review each. VID-01-score, L2, B1e-Q2 and L3 had three, under the D-23 tier, and VID-01-score had a fourth narrow check of one ruling (#86). On 2026-11-01 the owner replaced the tiers with "Always one combined review" (D-40). The 18 reviews logged 0 BLOCKER items and 48 MAJOR items (47 distinct). Reviews #81, #82, #87, #90 and #93 report that every number they rechecked reproduced. **Every reviewer was an instance of the same model that wrote the checks. Nothing here has been peer-reviewed.** No criticality pass covered this window: pass vii covered the 2026-10-13 batch and pass viii the 2026-12-10/11 batch, and by D-38 the next pass runs on the R5 draft.

## Corrections of the audit's own errors
Each item is the audit's error, not Day's or a critic's. "Favoured" means whom the error helped before it was caught. The direction is the one stated in the write-up or review where it states one; otherwise the row says "neither" or gives the reason.

| Error | Caught by | Favoured before it was caught |
|---|---|---|
| **D-21 question premise.** The O-5 question to the owner said "Two results moved in Day's favour on 2026-10-11", and D-21's effect column said both reverts removed a Day-favourable value. Both moves had gone **against** Day (B internal `holds` -> `non-sequitur`, A2e external `contested` -> `contradicted`), so each revert removed a value unfavourable to him | three of the six O-5 reviews, independently; correction recorded by the lead in `DECISIONS.md` | not a verdict error; the question misstated the direction of the reverts |
| **B1e-Q2, P7.** The value item was mis-specified: float x on one side, exact decimal on the other. It produced the registered MISS, band X, and a licensed move against Day (`misread`) that the mathematics does not support | all three reviews (#90 C2, #91 D2, #92); ruling B-R34 | critics |
| **B1e-Q2, lead ruling B-R32.** It set QB's external under reading R-A to `contradicted`. A fresh-reviewer check replaced it with `contested`, the registered value (B-R35) | EVO-94 fresh-reviewer check | critics |
| **B1e-Q2, "severe".** P4 and P6b were called severe. Both are identities that could fail only through a bug; the Day-side Q1 bands were unreachable on the mathematics | #90 C3, #91 D4 | critics |
| **VID-01-score, "MITTENS 3.0 is clean of the d coefficient".** A concept claim resting on a token search. 3.0 has no `d` term, but an overlap correction survives by citation inside the section 8.6 rate. The write-up calls it "the third standing audit error against the critics from this source"; C2 line 8 carries the same wording and was routed on, not edited | #85 M3 (R-13) | Day |
| **VID-01-score, the t=01:49:52 line.** Attributed to "the host" and used as corroboration for reading (a), although the audit had struck that attribution three days earlier. In context the line is a claim about 3.0 that GGR-13 was asked to contradict | #83 C1, C2 | Day |
| **VID-01-score, reading (a) governing A4d's headline,** where rule RD bars an extended reading from setting the field. Ruled R-9: (c) governs; #86 found R-9 sound | #83 C3 | not stated |
| **VID-01-score, Open proposals.** All three ran against Day nodes. Rebalanced: A5h's "In support: none located" qualified, GGR-11 entered in A4d's Responses, a Day-side defeater proposed | #84 M3 (R-15) | critics |
| **VID-01-score, three registration defects.** The Q1 band table was not exhaustive; the registration asked for an RD comment the rule does not license (A4d is SCOPED); Q4 did not say which gloss of "the Averaging Problem" it tested (both tested now, same answer) | the registered search itself; #83 C4 | neither |
| **B2f, a duplicate claim node.** The proposed node "B2f" restated B2a's law, so one law would have been counted twice. Withdrawn; "B2f" is the check id only | #82 C2 | not stated (one law counted twice) |
| **B2f, Day's derivation route.** The audit's own identity shows the route Day describes is real (the arcsine coordinate is Hard Limits' transform; the resummed eigen-expansion has his exponent in its leading term). Credited; the slip narrowed to the word "eigenvalue" | #82 D1 | critics |
| **Q93close.** The docstring predicted 0.63 for F(4); the value is 0.606 (P6 miss). The proposed counter-rhetoric was false: any window under about 1 My makes Day's sentence true | #81 C1, C3 | neither (C1); critics (C3) |
| **L2, scope of "sourced h".** Neither mapping recovers the model's h from the model, so L2 sourced proxies for h, not h | #89 MAJOR-1 | neither |
| **L2, credits.** Critic-side credits were built into the sensitivity design (withdrawn or labelled); a Nunney credit was placed on Day's side (removed); Hancock was scored on a premise his words do not state (three readings given, not tested) | #88 SD-2; #89 | critics (SD-2); Day (Nunney); not stated (Hancock) |
| **L2, run-time rule R-E2.** It dropped the registered mortality conjunct; disclosed, and an upward sensitivity added post hoc. The H8 placement sentence overreached between tested points and was replaced | #87 MAJOR-2, MAJOR-3 | neither stated |
| **L3, provenance.** The hand-patched `sites.vcf.gz` had an incomplete host provenance record (closed by `8a55574`); the registered README quote for the ancestral-allele reading is not on record | #93 MINOR-1, MINOR-2 | neither |
| **A2e-fidelity, rule C not tried** against Day's reference list (Lenski 2023, no in-text call) for the one scored use. The lead ruled that an uncalled entry is not a citation under rule F; the `pending` reading is recorded | #96 MAJOR-1, MAJOR-2 | critics (the Day-side section's point) |
| **A2e-fidelity, bookkeeping.** The claim table's "verified" rows are quote checks, not scored Day uses; "Fidelity n/a unchanged" had lost its scope (it applied only to the alpha papers) | the write-up itself | neither |
| **B3-internal, first draft.** Proposed `holds` under an extension of RD; also a mapping error, a misapplied rule C, a double count used as a ground, and B3b left out. Corrected to `pending` | #97 C-1, K-1, C-2 to C-4, K-2 | Day |
| **E5-external, the L6 recount's Ara+4 50K cell.** The audit read a header sample with no usable coverage as 0. That is the error G5 charges against Day's Ara+5 cell; on that cell Day's table (28) is the better record. The audit's E2 range (200 to 708) also missed (820.9) | the E5 write-up (D-3); the run | critics (the Ara+4 zero); neither (E2) |
| **F1a.** "Supports" replaced by "consistent with" (an engine-vs-Kimura check at 4Ns = 40). The overlap explanation for dispersion 1.53 at k = 100 is withdrawn and the excess is recorded as unexplained | #24 I-MAJOR-1, I-MINOR-1; #20 C-NOTE-1 | not stated |

Counting the items with a direction: nine favoured critics before they were caught and four favoured Day; the rest favoured neither side or state no direction. This is a count, not a weighting.

## The D-21 revert (2026-10-13, after milestone 14)
Milestone 14 reported B internal `non-sequitur` (reading-dependent) and A2e external `contradicted` (scoped). Hours later the owner ruled, verbatim, "Put them back to `pending` until three reviews are done" (D-21; commit `2740ded`). Each value had moved a load-bearing field on one review where three were required (audit finding MA-03). The superseded reasoning stays in each field's comment. **This is not a finding that either value was wrong, for Day or for the critics.** The six O-5 reviews ran the same day. A re-ruling of B internal to a scoped `holds` (B-R11 to B-R19) is held, not integrated: no board may show a scoped value without its scope (B-R21, B-R22). A2e external is still `pending`; what L3 adds is below.

## Q93close: is "over 10,000 ... will not fixate at all" remotely close? (#81)
Q93 (Vox Day, McCarthy Substack comment 337074301, 2026-09-14): "In any population over 10,000, neutral substitution will not fixate at all." The audit's closeness test ran 25 readings (window x meaning of 10,000 x criterion): TRUE 4, CLOSE 2, OFF-10x 6, OFF 13, which is a row count, not a vote. Two readings lead. On the 7,000-year window imported from Q96, the cutoff is about 70 and the sentence is true with large slack, though the "10,000" does no work. With 10,000 as N_e and Hard Limits' 2 My window, the cutoff is 20,000 (CLOSE, 2.0x). **Result:** the tag is reading-dependent (RH-29), value `dialectic`. No verdict moves; B2b gets a Readings table.
- **For Day:** the sentence is true on the window his next sentence invokes. "The time component matters" is right: within 1 My at N_e 10,000 the fill is 0.61.
- **For critics:** with no window the substitution rate is mu at every N. On Hard Limits' own windows the cutoff is 35,000 to 114,000, and a hard limit at 10,000 does not follow.

## B2f: the "closed-form" F(T) = exp(−π²Nₑ/T) in the revised Zenodo 22903977 (#82)
The Zenodo record was retitled "k ≠ μ: The Finite-Time Collapse of Neutral Substitution Theory" on 2026-10-13. The diff is the title, one paragraph of section 1 and one reference. The audit derived the exact conditional law and checked it at 400 digits.
- **For Day:** the exponent is exact in the short-time limit (local exponent 9.795 at T/Nₑ = 0.05 against π² = 9.870). The derivation route he describes is real; only the word "eigenvalue" is wrong. From an empty start, the paper's stated premise, k(T) < μ at every finite T, and his 15.9% is the exact value (15.87%).
- **For critics:** as an equality the formula understates F at every T (3,997x at T/Nₑ = 0.05, 47x at 1). It is more than 25% off at each of the paper's three Nₑ (audit substitutions), and within 25% only for T ≥ 44.2 Nₑ on the ratio convention (34.3 on the other). Read as its source states it, it applies to none of the paper's inputs. From a stationary start the flux is exactly μ.
- **Verdicts (rule RD):** reading A (a relay of Hard Limits' asymptote) sets B1e's fields: internal `pending` -> `holds`, external `pending` -> `contested` (on the start state), fidelity `partial` unchanged. Reading B (a literal equality) gives `non-sequitur` / `misread` / `contradicted`, recorded. No value on B1, B1a, B2 or B moves.

## VID-01-score: the Gutsick Gibbon panel against MITTENS 3.0 and branch G (#83 to #86)
The panel video was scored against the re-fetched, hash-matched MITTENS 3.0. The predictions were committed before the text was fetched. **One field moved: Ge internal `pending` -> `holds`** (band 4a). "Bernoulli" occurs once in 3.0, in a rhetorical clause; "Averaging" and "law of large numbers" occur 0 times. **A4d `holds` and A5h did not move.** A4d is now verified against the text, and the panel's GGR-13 ("he's still using the de coefficient in mittens", t=01:50:52) is scored `partial` under the governing reading (c): an accurate core with an inaccurate elaboration (252,000/27,600 = 9.13 against a printed 8).
- **For Day:** the Barrier is absent from 3.0, so branch G's attacks on it do not reach his current headline argument. The panel splits about 3.0 itself, and the panel records the d = 1 choice as a concession.
- **For critics:** the panel's recombination answer is on point against a premise 3.0 states in section 2 (free recombination 1.029 +/- 0.022 in R4-G1; the registered linkage row failed). The infinitesimal-model answer is the top of "on point" against GGR-19.
- **Not applied:** Ge external `contested` (outside the registered bands).

## L2: a sourced hardness h for humans (#87 to #89)
Two routes give sourced **proxies for h**, not h. Route (a), one population-regulation estimate (Madsen, Robertson and Ye 2019, a working paper), gives [0.125, 0.256]. Route (b), ten Crow-index and episode records, gives [0.284, 0.641]. The two are disjoint, which may mean the mappings measure different things. The hull [0.125, 0.641] is band **B-MH: no value moves** on H, H5 or H8, which all stay `contested`.
- **For Day:** on the registered readings no eligible record gives a proxy below 0.1. The same source also reaches high h (its Table 4 median is about 0.70 to 0.74).
- **For critics:** route (a) gives no sourced support for h > 0.3. Route (b)'s female-only indices may bias h upward, and the mapping-validity point cuts against route (a)'s low end.
- **R1/RD:** the PD-w score is reading-dependent (a hit under R-a1, which governs; a miss under R-a2 and R-a3). It is a score, not a verdict field.

## B1e-Q2: the 1/(2N) blog sentence and the Kimura (1955) link (#90 to #92)
10 of 11 registered items hit. P7 missed (band X) through the audit's own bug (see Corrections). With matched arguments, Chalub's b(t; x0)/x0 equals B2f's eigen-series to 68 to 160 digits. P8 is band U: the Kimura (1955) primary text is not held.
- **For Day:** probability conservation alone does not fix the fixation/loss split if mass leaving one end may be booked at the other (P5). In Chalub's own framing the two laws are added to his equation (7) from outside ("had to be introduced into the model"), and he says they come from the discrete process. The classical solution alone decays.
- **For critics:** "1/(2N)" is nowhere in Chalub, and he never calls the laws an assumption. The second constraint is the classical solution's own boundary flux (P4, to 5e-64). P_fix = 1/M holds in Wright-Fisher, Moran and a beta-binomial chain.
- **No value moved anywhere in B1e.** Lead rulings B-R31 to B-R35 closed the conflicts on 2026-10-18.

## L3: asymptotic-MK alpha on the human lineage (#93 to #95)
The run used AFR, 661 samples and 19,504 transcripts (Dn 28,565, Ds 39,192). Governing asymptotic alpha **P = -0.0200**, interval [-0.0743, 48.9101] (bootstrap upper bound 0.0921), against h = 0.0175 and l = 0.00556. The band is **B5** and the licensed value is `contested`. No sensitivity row S1 to S5 reaches l.
- **For Day:** the bias-corrected human coding alpha is about zero, and it agrees with Gayà-Vidal's DAF >= 60% value (0.002). The "aMK baseline 0.076, 4.4x" line in the superseded `contradicted` basis is struck, as registered. B5 was the best outcome the design could realistically give him (B6 needed P of about -0.107).
- **For critics:** the interval reaches 0.092 (5.3x h). The weakly adaptive component that aMK leaves uncorrected is what the any-effect-size reading counts (Uricchio: alpha 0.135, 72% weakly adaptive). Pipeline choices move aMK by up to 0.096.
- **Both:** the outcome is also what the critics' neutral-theory position predicts, so it does not separate Day's ceiling from that position. **No field moves:** A2e external stays `pending` (D-21), and the decision on it waits on the owner (O-17).

## A2e-fidelity: how the "LTEE as ceiling" passage uses its sources (#96)
Twelve uses were scored under rule F: 1 `unverifiable` (U6, LTEE Ne ~ 3 x 10^7, stated without citation), 0 `misread`, 0 `partial`, 8 `n/a`, 3 not scored (cited, not held). **A2e fidelity `pending` -> `unverifiable`, subject to the owner's approval** (the claim file still says so).
- **For Day:** no held use is misread or partial. His 3e7 is within about 10% of the audit's own (also unsourced) 3.3e7, so `unverifiable` is a citation gap, not an error.
- **For critics:** the load-bearing advantage list cites nothing. The held Good 2017 text (many variants competing; the serial-sweep model rejected) cuts against "no recombination overhead" as an advantage. That is an external point, not a fidelity one.
- **Open:** fetching Gerrish & Lenski 1998, Couce 2024, Blount 2012 and Lenski 2023 can move the value either way.

## B3-internal: rule RD on the B3 umbrella (#97)
B3 quotes three statements: 19- to 46-fold (no k/mu), 0.743 (B3c `non-sequitur`) and 32.3 (B3d `holds`). Read as convergent, the umbrella holds on B3d; read as conjunctive, it fails on B3c. RD ranks readings of one quote, not joinings of an umbrella's quotes, so no rule sets the field. **B3 internal stays `pending`.**
- **For Day:** `pending` is not a verdict against him, and it withholds a credit his own arithmetic earned (32.3, 1.95% off). The 0.743 is not charged twice.
- **For critics:** `pending` is not `holds`. The one holding route is externally `contradicted`, and B3-1 as quoted carries no k/mu.
- **Open:** a rule for aggregating an umbrella's quotes (owner).

## E5-external: is Ara-2's "-906" an artefact? (#98)
Bands A2 | G5 -> **E5 external `pending` -> `supported`, scoped.** The -906 is the n = 2 clone-pair correction, not a fixation count. Ara-2 is positive under every counting rule on record (708 at 50K and 730 at 60K by Day's s3.2 rule; Good's HMM 939 and 977; Day's Z23105291 strict 94). Ara+5's 0 at 60K lies beyond the last sample (57,500, where the count is 14).
- **For Day:** the correction formula is right in kind for an unstructured sample. His data handling reproduces every measured cell. Ara-2's sub-population structure is real (94 whole-population against 1,816 within-lineage; the pair is likely cross-clade).
- **For critics:** RE-10 and RE-03 hold: the negative value comes from the correction. RE-04 is accurate to Day's table, but the zero there is a non-measurement (the audit's diagnosis, not RE-04's).
- **Note on the side tally (update 2026-12-11, MA-51):** E5's Day prediction was registered at the outcome (`contradicted`) that the same registration had declared unreachable, so the side tally scores it as a Day miss by construction, not on the evidence.
- **Ruling:** D-1 (the record favours a cross-clade pair) against K-1 (`contested` would re-score a registered band). The lead ruled once: `supported` as registered, with a scope note saying the structure is not an artefact.

## Verdict changes
**In this window (2026-10-13 to 2026-11-26).** Each row is a field whose value changed.

| Claim, field | Before | After | Source |
|---|---|---|---|
| B internal | non-sequitur, reading-dependent | **pending** (D-21) | owner revert `2740ded`, 2026-10-13 |
| A2e external | contradicted, scoped | **pending** (D-21) | owner revert `2740ded`, 2026-10-13 |
| B1e internal | pending | **holds**, reading-dependent (A sets the field; B `non-sequitur`) | B2f, 2026-10-13 |
| B1e external | pending | **contested**, reading-dependent (A; B `contradicted`) | B2f, 2026-10-13 |
| Ge internal | pending | **holds** | VID-01-score, 2026-10-14 |
| A2e fidelity | pending | **unverifiable**, pending the owner's approval | A2e-fidelity, 2026-11-01 |
| E5 external | pending | **supported**, scoped | E5-external, 2026-11-26 |

The Q93 RH tag became reading-dependent with value `dialectic` (an RH tag, not a verdict). F1a's `status` moved from `extracted` to `reviewed` with no verdict change.

**Candidates that did not move, and why.**
- **A4d `holds`, A5h `arithmetic-error` / `pending`** (VID-01-score): tested, unchanged. **Ge external to `contested`:** proposed, outside the registered bands.
- **B1, B1a, B2, B** (B2f): no value moves; a stated tier condition applies if any is later changed on B2f's strength.
- **H, H5, H8** (L2): band B-MH moves nothing.
- **B1e** (B1e-Q2): P7's registered X move did not fire (ruled mis-specified, B-R34); QB external under R-A stays `contested` (B-R35 replaced B-R32's `contradicted`).
- **A2e external** (L3): `contested` is licensed on L3's evidence, but L3 alone licenses no move off `pending`.
- **B3 internal** (B3-internal): no rule aggregates an umbrella's quotes.
- **B internal's scoped `holds`** (B-R11 to B-R19): held, not integrated.

For current totals see [milestone 15](2026-12-11-1-human-map-cap-mutator-dfe-gene-flow-overlap-and-panel-sign.md) and `docs/HANDOFF.md`. The tallies right after the revert were: internal 132 holds, 18 non-sequitur, 2 arithmetic error, 52 pending; external 34 supported, 116 contested, 17 contradicted, 6 untestable, 48 pending (`RESULTS.md`). Against milestone 14's totals line these differ by more than the two reverted fields (internal holds +1, external contested +1, pending unchanged in both columns); the difference was traced afterwards (2026-12-11): it is one claim, B1e, whose internal `holds` and external `contested` were set by the B2f integration (`1d0bf6c`) before the revert; see `RESULTS.md`.

## Who this helps
| Result | Helps Day | Helps the critics |
|---|---|---|
| D-21 | Two values that ran against him went back to `pending` until three reviews exist | No finding that either value was wrong; both may return |
| Q93close | True on the window his next sentence invokes; CLOSE on his own N_e frame with a 2 My window; the time component matters | With no window there is no cutoff; on Hard Limits' own windows the cutoff is 35,000 to 114,000 |
| B2f | The exponent is exact in the short-time limit; the derivation route is real; 15.9% is exact from an empty start | Understates F at every T; more than 25% off at all three of the paper's Nₑ; from a stationary start the flux is μ |
| VID-01-score | The Barrier is absent from 3.0; the panel is split about 3.0; Ge `holds` | The recombination and infinitesimal-model answers are on point; GGR-13's core is accurate |
| L2 | No proxy below 0.1 on the registered readings; high h is reached in the same source | No sourced support for h > 0.3 on route (a); route (b) may bias h upward |
| B1e-Q2 | Conservation alone does not fix the split; Chalub adds the laws from outside | "1/(2N)" is not in Chalub; the second law is the solution's own boundary flux |
| L3 | Bias-corrected alpha is about zero; B5 was his best realistic band | The interval reaches 5.3x h; the weakly adaptive component goes uncounted; B5 does not separate him from neutral theory |
| A2e-fidelity | No held use misread or partial; his 3e7 is close to the audit's own figure | The advantage list cites nothing; Good 2017 cuts against "no recombination overhead" |
| B3-internal | `pending`, not an error; 32.3 holds on his inputs | `pending`, not `holds`; the holding route is externally `contradicted` |
| E5-external | The formula is right in kind; his data handling reproduces; the structure is real | The -906 comes from the correction; Ara-2 is positive under every rule; the 60K zero is a non-measurement |

**Both / the audit's own errors.** Every row of the corrections table is the audit's error and is credited to neither side. B1e-Q2's P7 miss, Q93close's 0.63, E5's E2 range and L3's provenance gap are misses of the audit's own predictions or records. Of the items with a direction, more favoured critics (12) than Day (5) before they were caught. That count includes the lead's errors that only the unlogged ruling checks caught (B-R4, L-R11/L-R12 and A-R5 favoured critics; B-R12 favoured Day); the table in this post alone gives 9 and 4 (pass ix, MA-51). *Update note 2026-12-11.* All of them were found by the audit's own reviews, by the write-ups themselves, or by the run.

## Refresh (2026-10-14 to 2026-12-09, eleven passes)
- **Day, Zenodo:** 39 records throughout; no new id after the 2026-10-13 revision of 22903977. No code, per-gene table, window size or statistic was released for FM or for the genome analysis in any pass, so FM10 stays `pending`.
- **Day, blog:** replies to the Gutsick Gibbon panel ("The Evo-Avengers Strike Back!", 10-13, and "Erika and the Evo-Avengers" 001 to 009, 10-14 to 10-30). In 002 (2026-10-15) he concedes an error in the 205 M input and reports 199,336,636 from a total of 398,673,272 bp, from his own genome analysis, with no code or table. That is about 2.8% lower. Whether it enters `parameters.yaml` and `ledgers/versions.md` is held for the owner; it is in neither file yet. Further posts: "Mailvox: Gemini and the Hard Limits" (11-01); "The Secret Beneath the Smokescreen", "The pykF Anomaly" and "Neutral Drift and Gene Flow" (11-04 to 11-08); "When the Ox is Gored" (11-13, rhetoric, no number); "The Janitor's Argument" (11-25); "Response to the Cambridge Rate Equation" (11-26); "A Rebuttal" (12-03); "Naughty Science" (12-06). Nothing new in the 12-09 pass.
- **Cambridge Rate Equation (math map, not a reviewed check).** Day restates Rimmer's equation and grants it: "The math is technically correct." (voxday.net, cre@L18, 2026-11-26); the dispute is over inputs and relevance. His Table 3 does not reproduce from his own Table 1 or stated equation. The exact generation counts are 2.597 M and 4.328 M, not 3.58 M and 5.96 M (1.38x each), which is 52 My, not 72 My, at 20 years per generation (`math/sources/cre-2026-11-26.md`, objects M-921 to M-924).
- **Ally:** Hössjer, "MITTENS - Convincing Arguments Against Neo-Darwinism, Part II" (Zenodo 23421901, 2026-10-16). Not downloaded; only Day's post reproducing sections 1 and 2 was read.
- **Critics:** no new critic text on MITTENS in any pass. The Gutsick Gibbon channel's one new video in the window (from 11-15) has a title off topic for MITTENS; its earlier reply GG-1 (`_Vu0ZVVjwHc`) predates the window. McCarthy, keruru, Dembski and Tree of Woe posted nothing on Day. Not walked in any pass: Reddit, Peaceful Science, Camestros, Pharyngula and talkpopgen (Bluesky only on 10-14). X, Gab, Telegram and similar are inaccessible.
- **Both (refresh notes):** the pykF counts, if they hold against the published LTEE tables, show repeated first fixations in one gene, which a constrained landscape predicts; but the post gives no table, so they cannot be checked. The gene-flow post separates process (drift) from outcome (substitution), and its argument (M-126) is qualitative. F8d in milestone 15 tested it.

## What stays uncertain
- **A2e external** waits on the owner (O-17), and **A2e fidelity** waits on the owner's approval and on four unfetched sources.
- **B internal:** the held scoped `holds` and the D-21 `pending`.
- **B3 internal** and any other umbrella: no aggregation rule exists.
- **h for humans:** L2 found proxies, not h, and its two mappings are unvalidated on the model.
- **Kimura (1955)** primary text is not held (B1e-Q2 P8).
- **Day's 199,336,636** and his genome analysis: no code or table, and no owner decision on the parameter.
- **Critic venues not walked** (Reddit, Peaceful Science and others): the statement "no new critic text" is about the venues that were checked.
- **Independence.** No outside or non-Claude reviewer has seen any of this.

## Next
- Owner items: A2e fidelity approval (O-35 in `DECISIONS.md`: the approval stage was dropped on 2026-11-26); O-17 (A2e external, B internal and others); the 205 M -> 199,336,636 parameter question; an umbrella aggregation rule; the fetches named in A2e-fidelity and E5 (Tenaillon 2016 `.gd` files).
- C2 line 8 ("drops d"): its own task, as a load-bearing node.
- Day's Cambridge Rate Equation Table 3 and M-933 (human within-species against ape fixed differences): lookups first, as the refreshes propose.
- For the current batch and F8f, see [milestone 15](2026-12-11-1-human-map-cap-mutator-dfe-gene-flow-overlap-and-panel-sign.md).
