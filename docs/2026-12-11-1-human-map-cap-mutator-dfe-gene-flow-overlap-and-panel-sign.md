# Milestone 15: the 230 cap on a human-length map, the mutator exponent and its DFE, gene flow, overlapping generations, serial sweeps and the panel's sign
*2026-12-11 · stage: R4 (in progress) · F8d write-up `c0f99c1`, fix `49ee161`, integrate `e4801ca`; F8b write-up `5bf6337`, fix `738e54b`, integrate `ee51eb3`; F8c fix `5aef84f`, integrate `1d11257`; L5-C1a write-up `5b615ca`, fix `0f017db`, integrate `9ce268a`; F8e fix `2b86193`, Block R `5c7d829`, integrate `90fae1d`; F8a write-up `1064d28`, fix `c76ee7f`, integrate `a9ff56c`; refresh `7e3f986`; criticality pass viii `a57766a`; drift fixes `38c2c5c`; open questions and roadmap rows `362b67f`; board upd27 `c62a9fc`*

> **Update (2026-12-11, evening):** F8f Arm L has run and is reviewed (#106): a hard-selection capacity cap exists at N = 1000 but the human map adds none beyond Haldane's cost; no field moved, the F2 / Gc decision waits for Arm S ([milestone 16](2026-12-11-3-owner-answers-and-six-verdict-moves.md)).

This milestone covers the batch closed on 2026-12-11: six checks (reviews #99 to #104), the math-map work under owner decisions D-44 to D-49, the D-51 tags, the refresh of 2026-12-11 and criticality pass viii. **Not covered:** reviews #81 to #98 (Q93close, B2f, VID-01-score, L2, B1e-Q2, L3, A2e-fidelity, B3-internal, E5-external; integrated 2026-10-13 to 2026-11-26) and the weekly refreshes of 2026-10-14 to 2026-12-09 are covered by the catch-up post [milestone 15b](2026-12-11-2-catch-up-reviews-81-to-98-and-weekly-refreshes.md).

**What a reader most needs first.**
- **No verdict value moved in six checks.** Three registrations could move no field at all (F8c, F8d, F8e). F8b stopped before any simulation, by a registered pre-check. In the two checks that could move a field, the results leaned critic, and neither moved: L5-C1a's band was SENSITIVE and its comparator failed validation; F8a's move was left to the lead, who declined it.
- **Day's "hard limit … of approximately 230 simultaneous sweeps" was not found on a human-length map** (F8a, soft selection, N = 1000). Throughput per locus stays at 0.943 of the independent rate at 267 intermediate-frequency loci and 0.900 at 526, and falls below half only between 3,006 and 4,791. That is 13x to 21x Day's 230. Interference is real and grows with load, as Day says. The result is reading-dependent and untested at N = 1e4, for other DFEs and with epistasis; the claim stays `contested`.
- **Day's own numbers came out right, or his slips ran against him, more than once.** His waiting-time formula omits a factor that would strengthen his own case (F8b). His "divide by d" for overlapping generations overstates his fixation time by 20.0% on his stated number, under the 25% materiality line, so it is a slip, not an error (F8c). Gene flow slows species-wide fixation by about 1/(1 - F_ST), the mechanism he names (F8d). On his paper's own statistic the ascertained panel can give *more* events, as he says (L5-C1a, post hoc).
- **The critics' positions held where the check could separate the sides.** The substitution rate is invariant to structure in all 15 cells (F8d). With a per-generation s, dividing by d double-counts (F8c). On the governing comparison the panel gives fewer events in every informative cell (L5-C1a). At a smaller, more human-like DFE mean the exponent is close to linear (F8e).
- **The side tallies need a gloss (MA-36).** The registered side predictions came out Day 0 of 7 and critics 6 of 7. The audit wrote every one of them. In four of the six checks a Day-side outcome was unreachable or near-unreachable by the audit's own design. A miss there says nothing against Day. See "What the side tallies mean" below.
- **The method audit found three weaknesses of the audit itself** (MA-31 to MA-33): registered moves favoured Day where a field could move; Day-side outcomes were unreachable again; rule RD has two criteria and no precedence. All three are stated in full below.
- **F8f is in design, not run.** It will put the 230-cap question at N = 1e4 and give the hard-selection arm a metric that can register a cap (load). No result from it exists.

Each check had one combined review (correctness, a Day-side steelman and a critic-side steelman in one file, D-40), then a fix pass that answered every MAJOR and MINOR by id. The six reviews found 13 MAJOR items, all in interpretation, none in a registered number. **Every reviewer, and the criticality pass, was an instance of the same model that wrote the checks. Nothing here has been peer-reviewed.**

## Corrections of the audit's own errors
Each item is the audit's error, not Day's or a critic's. "Favoured" means whom the error helped before it was caught. The classification is the method audit's (section 5 of [`METHOD-AUDIT-2026-12-11.md`](research/criticality/METHOD-AUDIT-2026-12-11.md)) unless the row says otherwise. Of the 13 MAJOR write-up items, 9 favoured critics and 4 favoured Day. At the design stage the lean ran the other way (MA-36): write-ups drifted toward crediting critics, designs toward protecting Day's status quo.

| Error | Caught by | Favoured before it was caught |
|---|---|---|
| **F8a, hard arm: R_int pinned to 1.** The engine's bookkeeping makes fixations equal openings minus the change in open loci, so throughput could not fall. H-D was reachable only through extinction; P8 and P9 were near-certain hits, and P10 (the hard positive control) could not hit. The write-up first offered H-C as critic evidence. Now H-U, "not a test of the 230 cap", under both readings | review C-3, lead ruling | critics |
| **F8a, "soft: n_open = n_mid by construction".** A coding convention, not a model fact. Under reading (b) the soft arm is S-U, not S-C | review C-1 | critics |
| **F8a, realised N not reported.** The hard arm ran at a realised N of about 72 to 303 (73 to 146 in the window cells, with 85% to 93% selective death), not at N = 1000 | review C-2 | critics |
| **F8a, move asymmetry in the registration.** A Day outcome carried a direct registered move toward `supported`; the mirror critic outcome carried "the lead's call" | pass viii (MA-31); the review did not raise it | Day |
| **F8a, two misses.** P5 (a >= 0.88 on the decisive pair; got 0.875) and P10 (hard positive control) | the run | P5's prior leaned critic; P10's failure meant the hard Day band was never shown reachable |
| **F8a, wording.** "Larger N did not worsen interference" leaned critic (D-3); the two 1.5 M Day credits were worded more broadly than tested (K-3) | review | critics (D-3); Day (K-3) |
| **F8b, Day's own supply sentence not quoted.** Day had ranked supply first; the write-up credited the point to the bound | review D1 | critics |
| **F8b, margin shown on the wrong scale.** About three orders of magnitude on the probability scale; about 3x in supply units. The strongest critic inference (at E2's own inputs the "ordinary" horn fails too) was not drawn | review K2, K1 | Day |
| **F8b, claim file's prediction.** "Minimum s is >= 0.03" for K_new >= 10 at T 5,000; it is 0.0276 at K_new = 10 and holds from 11. E2's own "verdict-changing simulation" (mu_b 1e-7) could not change anything (maximum 2.49e-14) | F8b write-up; the registered pre-check | neither; the second fixed the outcome in advance |
| **F8c, V1 credited to Hancock.** The key step under the hazard reading is Day's own d acting on s, which GG-18 does not contain | review D1 | critics |
| **F8c, Day's reading of s hedged too far.** His own derivation (N_e s about 12 from Tataru, over N_e) makes his s per generation | review K1 | Day |
| **F8c, R1 measured on the wrong base.** "Exactly 25%", "at the R1 threshold". R1 measures on the stated number: 20.0% | fix pass C1, C3 | critics (this post's classification: it put Day's step at the error line) |
| **F8d, Maruyama's theorem domain dropped.** The rate cells where Day's reading was "tested" sit inside the domain of an invariance theorem the registration itself cites | review DS-1 | critics |
| **F8d, latency materiality asserted, not computed** | review DS-2 | critics |
| **F8d, latency credit inverted the sentence's subject.** What hinders fixation in the model is too little gene flow, not gene flow | review CS-1 | Day |
| **F8e, direction attributed to linkage.** The clonal controls carry about 70% of the decisive size | review C-1 | critics |
| **F8e, "Day 0/2" printed without qualifiers.** DAY-E2 encoded the audit's own cross-DFE reading of Q134; the review found the held text reads temporally (R2). DAY-E1 was scored at a mean where no cell in any mode reached Day's band | review D-1, C-3 | critics |
| **L5-C1a, sensitivity set tilted.** A CRITIC band had to survive two Day-favourable brackets; a DAY band faced one critic-favourable one | review K2 | Day |
| **L5-C1a, four of ten audit predictions missed** (A4, A5, A6, A8). A8 predicted Rd-2 DOWN at or below 0.5; it came out MIXED with UP points, in Day's direction | the run | A8 leaned critic |
| **L5-C1a, three code deviations** (an unregistered `and viw` in the escalation test, a different bootstrap seed key, an unregistered tie rule). None changes a band; with the literal seed two edge cells flip | review C2, C5, C6 | neither |
| **Drift into claim files (MA-37).** A4c's reading attributed to the wrong ruling; stale "write-up in progress" text in E6, E7, A5b, A5d; C1a and RESULTS dropped "hard s = 0.03 is near 0"; "5.6x" for 5.57. Fixed in `38c2c5c` | pass viii | the C1a range: Day (it misstated cells in the critics' disfavour); the rest: neither |
| **The lead.** "Not settled" is not in the verdict vocabulary (now `pending`); "149 tasks" for 148 | review L1; the lead, same morning | neither |

Smaller items, in the write-ups: F8d's first draft misread three numbers from its own JSON (1.023 and 1.008 for 1.021 and 1.006; 1.5% for 1.7%) and listed a correct rounding as a slip; F8e gave "about 1.4 combined SE" for about 1.0 and "all four md5s" for eleven; L5-C1a's first explanation of the failed validation was wrong (the bootstrap does carry within-sweep noise); F8a's resource guess was 700 MB against 1,121 MB observed.

## F8a: the 230 cap and the mutator exponent on a human-length map
Write-up: [`R4-F8a.md`](../research/checks/results/R4-F8a.md); review #104. Registered `f8a_m505_m604.py` (`2e902fa`; pre-run post hoc `7827def`), 148 tasks on na-workhorse, N = 1000, one 36.8 M line for the human map.

Day's statement (Z18167588): "the "active zone" of intermediate-frequency alleles imposes a hard limit on pipeline capacity of approximately 230 simultaneous sweeps." An earlier check (R4-F2-A) found no cap under free recombination. F8a puts the question on a map of human length, with linkage, and a beneficial DFE.

| Intermediate-frequency loci (n_mid) | 267 | 526 | 1,282 (DFE arm D) | 3,006 to 4,791 | 4,791 |
|---|---|---|---|---|---|
| Throughput per locus, R_int (s = 0.01) | 0.943 | 0.900 | 0.561 | crosses 0.5 here | 0.426 |

- **Soft arm: band S-C**, reading-dependent. Under reading (a), n_mid, "intermediate-frequency alleles" in the quote's own words, throughput does not collapse near 230. Under reading (b), the count of segregating sweeping loci (761 to 15,623), no cell falls in the 230 to 690 window, so the band is S-U, leaning critic. The field takes (a) (lead ruling C-1).
- **Hard arm: H-U.** Not a test of the 230 cap (see the corrections table). The only permitted wording: under reading (b), at R >= 10, linkage on a human-length map did not change persistence or load. Post hoc, hard selection caps the open count through load at about ln R / 0.0075: about 92 at R = 2, 230 at R ≈ 5.65, 306 at R = 10. That is the cost of selection, not interference, and it rises with R.
- **The mutator exponent (M-505):** 100x more beneficial supply gives 56x more fixations (a = 0.875 ± 0.012), the middle band A-M. It is conditional on an unsourced DFE mean (see F8e). Day's band (8x to 17x) and the critics' near-linearity (a >= 0.90) both missed.
- **The test could fail either way.** The same engine gave Day's band on a 1.5 M control in the same run (R_int 0.443 at n_mid 338).
- **Pre-registration evidence is weaker here.** The main run started 2 min 15 s before its registration reached any remote; the registration was committed in a local worktree. The owner had both worktree tags pushed (D-51). The md5s match, but the tag dates are set by the author, so "registered, then run" has no independent timestamp.

**For Day:** interference binds on the human map at high load (0.426 at n_mid 4,791); under the DFE it binds sooner (0.561 at 1,282, so a model cap would sit above 1,282, more than 5.5x the 230, not 13x to 21x); his band is reached if the whole beneficial supply sat on one 1.5 M linkage group; a < 1 everywhere, as E7 says; the critics' near-linearity missed. **For the critics:** the audit's own falsifier for F2 ("R >= 0.5 at human-like parameters falsifies a binding cap of order 230") is met on the soft arm with margin (R_int - 2 SE 0.916 and 0.879); the single-line map adds linkage, which favours Day, so the result cannot come from extra recombination; Day's 8x to 17x band missed.

## F8e: does the exponent depend on the DFE mean?
Write-up: [`R4-F8e.md`](../research/checks/results/R4-F8e.md); review #103. Registered `f8e_m505_dfe.py` (`33f744e`), post hoc relative to F8a in a narrow, disclosed sense (F8a's smoke value a = 0.866 informed two of its predictions). N = 1000, s_max 0.1, exponential DFE, 26 cells x 4 replicates on builder.

| Beneficial DFE mean | 0.003 | 0.01 (anchor; N s = 10, matched to Day's Q44) | 0.03 |
|---|---|---|---|
| Decisive a, 36.8 M line (3.2 -> 320) | 0.966 ± 0.002 (85.5x) | 0.868 ± 0.005 (54.5x) | 0.719 ± 0.007 |
| Band | A-C | A-M | A-M |

- **F8a's exponent is not robust to a 3x change of an unsourced input.** Block R: R-SENS-003. The anchor agrees with F8a's main run (z = -0.52). Any audit statement of "a on a human map" carries this qualifier.
- **Direction E-C:** smaller effects give a less sublinear response, the opposite of the cross-DFE reading of Day's Q134. The direction appears in every mode, clonal included (about 70% of the decisive size), so it is not a linkage effect.
- **Q134 has a more defensible reading that F8e does not test** (R2, temporal: "As those are exhausted, the remaining beneficial mutations have smaller effects …"). DAY-E2's miss bears only on the audit's reading R1.
- **Block R was filled by the lead and never reviewed as such** (MA-35). The method audit recomputed its z (-0.519) and letters and found them right. F8f's reviewer is to read it.

**For Day:** his 8x to 17x band is reached on a 1.5 M map at mean 0.03 (11.5x); the cell matched to his own scaled selection gives A-M, not A-C; the critic band appears only at mean 0.003, which has more drift than his case (N s = 3 against Q44's 10); a < 1 in every cell; the audit's own human-map number rests on an input it cannot source. **For the critics:** at the more human-like effect-to-recombination ratio the 36.8 M line is near-linear (85.5x per 100x); on the lower-supply pair it is A-C at both bracket means (post hoc); no cell on the 36.8 M map reaches a <= 0.65 at any mean (lowest 0.719); the exponent depends on the DFE, so a single 8x to 17x figure is not a property of supply alone (the audit's finding, consistent with Hancock's GGR-37).

## F8b: can serial sweeps of new mutations finish inside E2's window at s < 0.01?
Write-up: [`R4-F8b.md`](../research/checks/results/R4-F8b.md); review #100. Registered `f8b_m506_reachability.py` (`836ab5c`), analytic, 180-cell grid, deterministic.

- **A registered reachability pre-check stopped the check before any simulation, as designed.** The upper bound on completing K_new >= 10 sweeps by T at s < 0.01 is 3.64e-05 (8.23e-05 at the edge s -> 0.01; 2.49e-14 at mu_b 1e-7), against a critic threshold of 0.05. The critic band was unreachable inside E2's ranges. The method audit calls this the batch's best practice.
- **The margin is about 3x in supply units** (14x to 26x at T 5,000), not three orders of magnitude. About 3x more supply per adaptive step, for example from mutational target size, would reach the critic band at T 25,000 (post hoc).
- **Audit's finding, credited to neither side:** at the same inputs Day's Scenario 1, "ordinary population genetics" in his own framing, completes with probability at most 0.00127. Neither horn of his dilemma is feasible in the model. A model that makes two sweeps in 25,000 generations improbable proves too much; the improbability is a property of its inputs (per-locus mu_b, hard sweeps of new mutations only, Ne 200 to 500), which no one has tested.
- **Day's slip runs against him.** His waiting time omits the establishment probability (50.5x at s = 0.01). Corrected, the real s_min is higher than his formula reports, which is his own point. Slip S-F8b-1, not an error (lead ruling R1(i)). The pre-registration evidence is weak here too: script and output were pushed in one push, ten seconds apart; the script is deterministic and two re-runs matched.

**For Day:** he named supply as the formula's most important omission ("Most importantly, it assumes that the beneficial mutation is available the moment the previous sweep completes. It is not."), and the bound confirms it; his floor claim is settled by arithmetic inside his model, a fortiori; the paper's own arithmetic holds; parallelism does not rescue completion in his model. **For the critics:** no named critic engaged E2, so the unreachable band is no critic's miss; the result is driven by inputs Day chose (an Ne 500 isolate, new mutations only), and the objections to those inputs are untouched; once supply is counted, the paper's sweep-time zones, SAFE included, do not separate feasible from infeasible; E2 external stays `pending`.

## F8c: overlapping generations, divide by d or scale Ne?
Write-up: [`R4-F8c.md`](../research/checks/results/R4-F8c.md); review #101. Registered `f8c_m105_overlap_sweep.py` (`bd1ff93`), age-structured haploid Wright-Fisher on the Siler e0 = 32 table, on builder.

Day (evo005) divides a discrete-generation fixation time by d = 0.80 to account for overlapping generations; Hancock's GG-18 says overlap is absorbed by measuring Ne in generations.

| Reading of s | Result | Who it credits |
|---|---|---|
| Per generation (V3; the field reading for evo005, since Day derives s as Tataru's N_e s over N_e) | time = discrete diffusion time at the measured Ne within 2.1% (rho 0.979 to 1.011); "/ d" overstates by 25% to 29%; Day's band missed by 20 to 40 SE | critics (GG-18 is the whole account) |
| Hazard scale (V1; the field reading for Duffy's slide) | at Day's own 2Ns = 3, rho 1.0926 against his 1.2674 (16.0% over); the conversion s_gen = 0.7783 s is Day's d acting on s within 1.4%; Ne scaling alone misses all three cells | split: the diffusion form to the critics, the d x s step to Day |
| Hazard, strong selection (non-discriminating by construction) | rho 1.215 and 1.241 against 1/d = 1.267; Duffy's "about 25 generations" approximately right, by extrapolation | neither scored; a Day-side hit was unreachable here (MA-32) |

- **R1:** on Day's stated 18,310 the "/ d" step moves the number by 20.0% (21.1% at d = 0.789), under 25%. Slip ledger (S-F8c-1, S-F8c-2), not an error. No A4c field moves.
- **The neutral half** ("40,000 becomes 50,000") measures 1.0224, not 1.25 (post hoc; Ne is calibrated in the same model).
- **Post hoc, routed elsewhere:** Day's 14,648 is a deterministic sweep time; at 2Ns = 3 the conditional diffusion time is 28,898 generations. Against him, the formula is used outside its range; for him, the correction lengthens each fixation. Routed to M-103 and M-601; no move.

**For Day:** under the hazard reading overlap slows fixation in his direction in every cell; the needed conversion is his own d x s, and "there is no equivalent term in population genetics" (A4f) sits poorly with that; his error costs 16% at his 2Ns = 3 and 2% to 4% at strong selection; the slip is under R1. **For the critics:** the standard account predicted every discriminating cell (4 of 4, within 0.2 to 1.5 SE); under the most defensible reading of his own s, dividing by d is double counting; under the hazard reading his division still overstates his drift-dominated case by 16%; Duffy's slide is approximately right at strong selection under the hazard reading, by extrapolation.

## F8d: is gene flow "a structural hindrance to the pace of fixation"?
Write-up: [`R4-F8d.md`](../research/checks/results/R4-F8d.md); review #99. Registered `f8d_m126_island.py` (`adb7838`), 10-deme island Wright-Fisher on builder, soft additive selection, conservative migration, no extinction, 4Nm 0.2 to 20 and panmixia.

Day: "gene flow not only doesn't help, it is a structural hindrance to the pace of fixation by both natural selection and neutral substitution."

| Reading | Result | Verdict under it |
|---|---|---|
| Rate (substitution rate = supply x fixation probability) | r_P 0.981 to 1.048, invariant in 15 of 15 cells (Maruyama) | first clause holds; "structural hindrance" fails |
| Latency (L-a, the field reading) | time to species-wide fixation 1.76x to 1.87x at 4Nm 1, 4.53x to 5.49x at 4Nm 0.2, about 1/(1 - F_ST) | Day's direction supported inside the model; material under R1 only if 4Nm < about 0.6 with an empty start (M-201) |
| Literal (L-b: more gene flow, slower fixation) | more gene flow speeds fixation (z -31 to -92) | contradicted; a rule N candidate on Day's step from "limited gene flow adds a stage" to "gene flow is a hindrance" |

- **No claim node rests on M-126,** so no verdict field could move. The object's evidence tier went from T2 to T4.
- **The critic reply is recorded beside the latency result** (CS-3): if Ne = 1e4 was estimated from a structured population, the latency is already inside 4Ne and the extra delay is near zero. Which Ne the 1e4 is, no file records.
- **Untested:** hard selection, extinction-recolonization, unequal demes, non-additive dominance and post-split gene flow between diverging lineages (the second half of Day's position). These are the families where Day's rate reading could hold; the audit's choice of model left them out.
- **The quote was integrated before it was re-checked** against held text (hard rule 2). It was re-checked on 2026-12-11 and is verbatim in the held evolution tag page (sha256 `1f46d808…`), under "Neutral Drift and Gene Flow", page dated 2026-11-13; the source map says 2026-11-08, not yet reconciled.

**For Day:** his stated mechanism ("limited gene flow adds a stage") is confirmed in direction and close to the registered size (r_T / L 0.90 to 1.09); the lengthening is visible even at 4Nm 5 (16% to 19%); under the empty-start count it moves his number by more than 25% when 4Nm < about 0.6; "gene flow doesn't help" the rate holds. **For the critics:** the rate is invariant even at F_ST about 0.80, as Day's own B7 q1 says for the neutral case; the literal reading fails by z -31 to -92; at m = 0 species-wide fixation is impossible, so gene flow is necessary for it; the latency is a one-time transit, and may already be inside a structured Ne.

## L5-C1a: does the ascertained panel raise or lower the expected count?
Write-up: [`R4-L5-C1a.md`](../research/checks/results/R4-L5-C1a.md); review #102. Registered `l5_c1a_randsnp.py` (`1c6e983`, 2026-10-13), run 2026-12-10 on builder (host change disclosed before the run), 4.57 h task time.

Day (C1a) says the 1240k panel's ascertainment would "favor detecting" recent fixations; critics (C1) say it hides them. Milestone 14 left the sign untested. L5-C1a compares the panel with a random SNP panel of the same size.

- **Registered band CRITIC, reported SENSITIVE.** On the governing comparison (B10, 25-year cells) all six informative points are DOWN: rho = 0.21 to 0.72 at s >= 0.03, every 95% upper limit below 1. Hard s = 0.03 is near 0 (median 3.6e-7). Three of five registered sensitivities give MIXED.
- **Validation V-iw failed** in all four standing s = 0.05 cells (1.379, 0.787, 0.504, 1.462), so the comparator is not validated. Either reason alone blocks a move. V-rep passed (8,748 numbers, 0 mismatches).
- **Mechanism:** the whole drop comes from the spectrum shift (the panel under-weights low-frequency European sites). C1's own mechanism, post-split sites dropped, does almost nothing at s >= 0.05.
- **The sign depends on the statistic and the hitchhiking model (post hoc).** On Z50, Day's paper's statistic, the panel gives 1.6 to 2.1 times more events at hard s = 0.1, and under the registered two-point bracket 1.64 to 2.60 times at every s >= 0.05. Under Day's own wording of the bias ("polymorphic in modern Europeans", Rd-2) the band is MIXED with UP at s = 0.03 (rho 1.35 to 1.54).
- **Row (iv) of the C1a Readings table is `pending`** under both readings of "such bias". C1a external stays `contested`; C1 stays `supported`.

**For Day:** his sign appears on his own statistic (Z50) and under his own wording at s = 0.03; the audit predicted DOWN there and was wrong in his direction; at hard s <= 0.003, his s = 1e-3 included, the bracket gives 2.2 to 2.8 times the random panel's count on all three statistics; the swept site is on the panel more often than on a random panel for standing sweeps at weak s; nothing here licenses `contradicted` for C1a. **For the critics:** on the governing comparison the panel gives fewer events in every one of 23 informative 25-year cells; the direction holds across four demographies, both sweep modes and L5's independently drawn numerator; no Rd-1 cell is UP at s >= 0.01 under any sensitivity, including those built to favour Day; on the paper's "fixation event" statistic the panel registers about 33 to 42 times fewer events.

## What the side tallies mean (MA-36)
The write-ups' registered side predictions total **Day 0 of 7, critics 6 of 7, audit 35 of 41** (F8a Day 0/2, critics 1/2; F8b none scorable; F8c 0/1 and 1/1; F8d 0/1 and 1/1; F8e 0/2 and 2/2; L5-C1a 0/1 and 1/1). The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32).

What the tally **does not** mean: that Day's predictions failed seven tests. The audit wrote every side prediction; F8e's DAY-E2 encoded the audit's own reading of Q134, which the review found is not the most defensible one. In four checks a Day outcome was unreachable or near-unreachable by design: F8a hard (R_int pinned to 1), F8c strong selection (non-discriminating by construction, no prediction), F8d's rate cells (inside a theorem's domain the registration itself cites), F8e's DAY-E1 (no control in any mode reached Day's band at the scored mean). A "not DAY" where DAY could not occur says nothing against Day. On the critic side, F8b's band was unreachable too and is no critic's miss, since no critic engaged E2.

What it **does** mean: where the check discriminated and the method audit found no design fault blocking Day's band, the Day-side prediction missed. That is F8a's soft arm, F8c's per-generation cells (missed by 20 to 40 SE) and L5-C1a's primary comparison. Only F8a's soft arm showed Day's band reachable in the run (the 1.5 M control reached it); in the other two reachability was not demonstrated either way. Three is a small number, and each carries a qualifier: F8a and F8c are reading-dependent, and L5-C1a is SENSITIVE and moves nothing.

## Math-map work (D-44 to D-49) and the D-51 tags
Owner decisions D-44 to D-49 (2026-12-10) turned the audit's math into a referencable map: a traceability review and tool, argument ids (`AR-`) with an alias registry so old ids keep resolving, a browsable tree, a field notebook and a debate ledger with plain-language texts at several levels, 490 defeaters and 166 standard-form nodes tagged with the object each attacks (F3), a variable list (F4), 124 parameter entries merged with `verified: false` (F5), a second literature search (F6), a record-harness fix (F9), person pages with argument ids (F11) and a board panel (F12). None of it moved a verdict. The owner asked for caricatures of named critics among the per-person avatars; the lead declined under hard rule 1 and built identical neutral avatars for everyone (D-48). D-51: the owner approved pushing the two F8a worktree tags.

The method audit examined this work as process only (MA-39): seeded spot checks were run, but no sample size is stated (F3 sampled 6 of 490 items, which bounds the error rate only at about 39%), and the 396 public plain-language texts are not regenerated from claim files after integrations.

## The method audit of this batch (MA-31 to MA-40)
File: [`METHOD-AUDIT-2026-12-11.md`](research/criticality/METHOD-AUDIT-2026-12-11.md), pass viii, by a fresh same-model instance with no part in the batch. No verdict, rule or claim changed. Proposals are held back.

**Sound.** All six registered scripts and every collected output hash to their host records. Each registration was committed before its launch. Every post hoc script was committed before its recorded run. Spot recomputations agree (F8b bound, F8a fold ratios 56.2x, 86.3x and 19.1x, F8e z, C1a medians). The six reviews found 13 MAJOR items and every one was answered before integration; the reviews also corrected the lead. "Who this helps" is balanced by count (38 Day bullets, 34 critic, 53 both). The lead held back a rule change it had proposed (the R1 precedent), and declined the caricatures. R1 was applied to Day the same way as to critics: it kept Day's "/ d" and his waiting-time omission out of `arithmetic-error`.

**The audit's own weaknesses, stated plainly:**
- **MA-31 (MAJOR): registered moves favour Day.** In both checks that could move a field, a Day outcome carried a direct registered move and the mirror critic outcome carried "stays `contested`" or "the lead's call". The reasons given for caution (N = 1e4, other DFEs, epistasis) apply to both outcomes. F2 is load-bearing. Where the registrations were asymmetric, the stasis protected Day's `contested`. Remedy before F8f is registered: state each band's mirror move or argue the asymmetry (ROADMAP B62).
- **MA-32 (MAJOR): Day-side outcomes unreachable in four of six checks** (F8a hard, F8c strong selection, F8d rate, F8e DAY-E1), against two on the critic side (F8b, caught by its pre-check; L5-C1a's tilt). Reachability was shown before the run only in F8b. The `design-check` skill already asks for it; this is a compliance gap, the same one as ST-05 and MA-24 (B63). It helps critics while unremedied.
- **MA-33 (MAJOR): rule RD has two criteria and no precedence.** "Closest to literally true" and "most defensible" were used case by case: F8a soft, F8c evo005 and A4c (Duffy) on textual support; F8d on defensibility. Two of the four choices went against Day, one for him, one for a critic. No value moved. The choice will decide F2's move if F8f licenses one. Proposal (m'), held (B64).

**Other findings.** MA-34 (MINOR): pre-registration evidence is weaker for F8a and F8b (above); PREREG-STATUS was stale and has since been regenerated with the six rows (B65); owner question O-31 asks whether a worktree registration must be pushed before a host launch. MA-35 (MINOR): one lead instance wrote every brief and ruling, filled F8e's Block R, and briefed a reviewer with its own prior ruling; four review briefs (F8b, F8c, F8d, L5-C1a) are not in git and were not recoverable. MA-36 (MINOR): the error lean and the missing tally gloss (above; this post carries the gloss, B66). MA-37 (MINOR): three drifts in nine sampled claim edits, fixed in `38c2c5c`. MA-38 (MINOR): 43 of 76 cited raw directories are absent from the workstation; two quotes could not be re-checked on three hosts, one re-fetched, the other re-checked afterwards (F8d above). MA-39 (MINOR): spot-check sample sizes (above). MA-40 (COSMETIC): documents and practice disagree on how many agents run at once (AGENTS.md says 1; this batch ran about three under D-50), items in flight, the load-bearing-node rule (five of six checks were on non-load-bearing nodes, by owner authorisation), the criticality-pass cadence and the board; owner questions O-30 and O-32.

**Speed, recorded as fact.** Write-up to review took 5.5 to 14 minutes; fix pass to integration 3 to 4 minutes. The reviews were nonetheless substantive.

**Not examined by the pass:** the arithmetic beyond its recomputations, the steelman content of the reviews, the 396 plain-language texts for balance, the argmap entries, the Paperclip server and the F8f script.

## Refresh (2026-12-11)
File: [`refresh-2026-12-11.md`](research/sources/refresh-2026-12-11.md). A thin, partial walk of the window after the 2026-12-09 pass.

- **Day:** four posts since 2026-12-09, all fetched and tag-checked, none on evolution ("No Supply Chain, No Ammo", "Of Books and Music", "Shots Fired", "Stupid Question Day Returns"). "Shots Fired" (tagged rhetoric) was excluded by tag; its body was not read for evolution content. The newest evolution-tagged post is still "Naughty Science" (2026-12-06). Zenodo: 39 records, newest modification 2026-10-13, unchanged; no FM or genome release, so FM10 stays `pending`.
- **Critics:** no new text on MITTENS in the four Substack archives checked. Gutsick Gibbon posted two videos whose titles are not Day-related; they were not opened.
- **Not walked:** Reddit, Peaceful Science, Camestros Felapton, Pharyngula, Bluesky, talkpopgen, Sigma Game and AI Central. X, Gab, Telegram, Rumble and Locals remain inaccessible. Absence of a reply in those venues is not established.
- No quotes filed; nothing proposed for either side.

## Verdict changes
**None.** No verdict value moved in this batch. What changed is annotation and the math map:

| Claim or object | Before | After | Check |
|---|---|---|---|
| F2 external, Gc external | contested | contested, now reading-dependent (reading (a), n_mid, sets the field: soft S-C; reading (b): S-U leaning critic), scoped to the soft arm at N = 1000 | F8a |
| C1a Readings row (iv) | (sign untested) | `pending` under both readings of "such bias" | L5-C1a |
| A4c | values pending / unverifiable / pending | unchanged; Readings table added (per-generation for evo005, hazard for Duffy's slide) | F8c |
| Slip ledger | | S-F8b-1 (waiting time omits establishment), S-F8c-1, S-F8c-2 | F8b, F8c |
| M-126, M-506, M-105, M-301, M-505 | | evidence added; M-506 resolved by arithmetic inside E2's model only; M-301 open; M-505 blocked | all six |

The board's recount (upd27) gives 16 reading-dependent verdicts: 9 claims carry 13 reading-dependent fields, and 3 more claims a reading-dependent RH tag. F2 and Gc each gained one field. The board's earlier figure was 15 (12 fields, counted 2026-10-13); the recount does not reproduce the old 12, coming out one field below 12 + 2, and A4c's reading-dependent comment sits in its body, not on a field line, so it is not counted.

**Candidates that did not move, and why.**
- **The 230-cap statement (F2, Gc external) toward `contradicted`:** the registration left it to the lead (s5), who declined: N = 1e4, other DFEs and epistasis are untested. MA-31 notes that a Day outcome would have carried a direct registered move.
- **C1a external toward `contradicted`:** blocked twice, by the SENSITIVE band and by the failed validation.
- **A4c, Day's "/ d" as `arithmetic-error`:** R1, 20.0% on his stated number, under 25%. Slip ledger.
- **E2's waiting-time omission as an error:** R1(i), slip ledger (lead ruling; the R1 precedent text is a proposal only).
- **E2 internal:** the fix pass says nothing in-model remains to test; whether to set it is the lead's call, not licensed by F8b. **E2 external** stays `pending` (standing variation, target size and larger Ne untested).
- **E7 external toward `supported` (A-D) or the transfer leg (A-C):** the band was A-M, which licenses a comment only, and F8e makes it conditional on the DFE mean.
- **M-126 (gene flow):** no claim node exists.

## Who this helps
| Result | Helps Day | Helps the critics |
|---|---|---|
| F8a | Interference binds on the human map at high load and sooner under a DFE; a < 1 everywhere; the critics' near-linearity missed; his band appears if the whole supply sits on one 1.5 M group | No cap near 230: half-throughput only at 13x to 21x his number; the audit's own falsifier is met with margin; his 8x to 17x band missed |
| F8e | His band is reachable on a short map at mean 0.03; the cell matched to his own N s gives A-M; the critic band needs more drift than his case | At the more human-like mean the human map is near-linear; no 36.8 M cell reaches a <= 0.65; one 8x to 17x figure is not a property of supply alone |
| F8b | He named supply first; his floor claim holds a fortiori in his model; his slip understates his own case; the arithmetic holds | The result comes from inputs he chose; about 3x more supply reaches their band; his own "ordinary" scenario fails at the same inputs |
| F8c | Under the hazard reading overlap slows fixation his way and the conversion is his own d x s; the slip is under R1 | Under the most defensible reading of his s, "/ d" double-counts; the standard account hit every discriminating cell; Duffy is approximately right |
| F8d | Gene flow's latency is real (1/(1 - F_ST)), his mechanism in his direction; "doesn't help" the rate holds | The rate is invariant in all 15 cells; the literal reading fails by z -31 to -92; gene flow is necessary for species-wide fixation |
| L5-C1a | His sign appears on his paper's statistic and under his own wording at s = 0.03; no `contradicted` is licensed | Fewer events on the governing comparison in all 23 informative cells; no Rd-1 cell UP under any sensitivity; 33x to 42x fewer "fixation events" |

**Both / the audit's own errors.** The audit's design misses (F8a P10 and the pinned hard arm, F8e DAY-E2, the L5-C1a tilt, E2's non-discriminating simulation) and its finding that Day's Scenario 1 also fails at E2's inputs are credited to neither side. The audit's 35 of 41 includes two F8e predictions informed by a smoke run, which are not severe tests.

Reading across the table: in this batch Day's mechanisms (interference with load, latency under structure, an overlap factor, supply as the binding term) mostly show up in the models in the direction he states. The magnitudes he attaches to them (a cap near 230, a 1/d time factor on a per-generation s, gene flow as a hindrance to the rate) mostly do not, inside the models tested. None of the models is at human N, and the inputs that decide the size (DFE mean, migration structure, which Ne) have no source.

## What stays uncertain
- **The 230 cap at N = 1e4,** with other DFEs and epistasis, and under hard selection with a metric that can register a cap (F8f, in design).
- **The human beneficial DFE mean.** The exponent runs from A-C to A-M across a 3x bracket. M-505 waits on data, not compute.
- **Real human and chimpanzee structure:** migration rates, deme sizes, and whether Ne = 1e4 is already a structured Ne. Post-split gene flow is untested.
- **Which statistic is primary for C1a,** and the Z50 bracket at Day's s = 1e-3: under the two-point bracket, L5-C1a's numbers give Day's zero about 1.4 to 25 expected events (PH-2), against "effectively 0" in L5. Outside this check's licence; for the lead.
- **M-103 / M-601:** whether the conditional diffusion time (28,898 against Day's 14,648) is an R1 error, and whether it is rate-limiting.
- **The RD precedence** (MA-33) and the mirror-move rule (MA-31); owner questions O-30 to O-32.
- **The held raw copies** for 43 cited directories, and the date of the gene-flow post (2026-11-13 or 2026-11-08).
- **Independence.** One model family wrote, reviewed and audited all of this. No outside or non-Claude reviewer has seen it.

## Next
- **F8f** (M-604 at N = 1e4, plus a hard-selection load metric): design is under way. Its designer is to be briefed on MA-31 (mirror moves) and MA-32 (a reachability pre-check for both sides) before registration; its reviewer reads F8e's Block R.
- Owner questions O-30 (agents and items in flight after D-50), O-31 (worktree registrations) and O-32 (criticality-pass cadence).
- B67: locate the held raw copies (the Paperclip server is the likely host) and reconcile the gene-flow post's date.
- PH-2 against L5's low-s band, for the lead.
- The unposted batches #81 to #98 need either a catch-up post or a pointer in the next one.
