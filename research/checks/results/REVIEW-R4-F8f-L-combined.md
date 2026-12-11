# Combined review: R4-F8f-L (Arm L, hard-selection capacity), D-40

Reviewer: one fresh reviewer agent, 2026-12-11; did not author the registration, the run or the write-up. Brief `research/checks/briefs/F8f-L-review.md` (a8e0f49). Gap: owner.
Inputs: `results/R4-F8f-L.md` (b6ab2f9); registration `f8f_m604_scale_load.py` at c2a8853 (read in full where it bears on Arm L: s0-s7, `hard_cap_run`, `summarize_l`, `capacity`, `analyse_l`, `score`); post hoc commits 943e7e8 and 3e0079b (diffs read); raw `results/raw/f8f_L_*` as committed in 2909ac4.
Method: a scratch re-implementation of `summarize_l` / `capacity` / the band rules, run on `f8f_L_main.jsonl` (one local process, 15 MB RSS, under 1 s). Every number labelled "post hoc" below is my arithmetic on the committed raw files; none is a registered quantity.

Severity counts: correctness 1 MAJOR, 4 MINOR, 6 NOTE; Day-side 1 MAJOR, 2 MINOR, 2 NOTE; critic-side 0 MAJOR, 3 MINOR, 2 NOTE. No BLOCKER. **Wrong numbers: none.** One wrong locator (K6).

## Part 1. Correctness (review-correctness)

### Integrity, recomputed
- Script at c2a8853 md5 `0ce68724…` = host record; the four imported engines at c2a8853 match the host record (`a772c6d8`, `a5f41748`, `fd3967f5`, `6c9f320f`). The six raw files match the md5s in `f8f_L_chain.host`.
- Order: registration commit 15:13:28Z; host record 15:14:36Z; hostsmoke start 15:15:00Z (`chain.out` l.2, -0500); main start 15:24:58Z (header `start` 1797002698.24 = 15:24:58Z; l.69); main 5802 s (l.746), so it ended about 17:01:40Z; 943e7e8 (Arm S cap) 16:30:07Z, during the Arm L main run, and it does not touch Arm L code paths; collection commit 2909ac4 17:11:38Z; write-up b6ab2f9; 3e0079b 17:16:31Z. The run is blind to every post hoc change.
- Validations VS1, VS2 (2.2e-15), VL0 `true` in the main header.

### Every number, recomputed
All 13 capacity rows (k*, status, lam*, n_mid*, n_seg*, n_open*, L, minfrac), the six d values, ctrl d = 3, the four LOC cells under (a) and (b), the four rho values, the ratios to 230, the e^2/2 ratios (3.09 and 3.00), and every post hoc line in the write-up (12/24 vs 7/24 at free's first failing rung; clonal rung 0 L 0.890 vs 0.309; clonal N/Ncap 0.745 -> 0.537 from k4 to k7; L / ln R on line36.8 0.92, 0.89, 0.91, 0.97; l = 0.0067-0.0069; Re2 k8 L 1.830 vs 1.727 and n_seg 268 vs 256; minfrac < 0.95 in 11 of 13 series) agree with my recompute to the printed precision. All series are `in` and monotone. No replicate overflowed `max_open`.

### Every hit or miss, against the registered wording (s4)
DAY-L miss (MAP is L-N), DAY-61 hit (H6-D), CRIT-L hit (L-N and 121.0 / 39.2 = 3.09 >= 2), CRIT-61 not scored, PL1 hit, PL2 hit (8 - 5 = 3 >= 2), PL3 hit (8 >= 3 + 3), PL4 hit, PL5 hit, PL6 hit (2 <= 3, 8 <= 8, 3 <= 4, 8 <= 9), PL7 miss. All agree with `score()` (l.763) and with the write-up.

### Is the proposed move licensed? (the brief's main question)
**Yes, as registered, and only in the form the write-up states.** s6 (c2a8853) says verbatim: "L-N -> toward `contradicted` for that mechanism under hard selection at that scope (the hard cap is the cost of selection, branch H, not the active zone). Low severity (PL1 predicts it), stated in the comment." MA-31 is met: L-I carries the mirror move ("toward `supported`") in the same form. MA-32 is met in the registered sense: the Day band L-I is reachable *in the metric* through an in-run control (clonal, PL2 hit, ctrl d = 3 >= 2), and the registration says so in s5.
What MA-32 does not give, and the write-up must not imply: L-I was never shown reachable *for a human-length map*, and the reach run `L_map` (s4b, before registration) already showed line36.8 matching free (L 1.18 vs 1.19 at lam 0.20; 1.72 vs 1.80 at 0.30). So the outcome was previewed at small N before the run. This makes L-N a low-severity result of about the same weight as S61's H6-D, which the registration treats as "no move" (H6-C unreachable). The difference in treatment is registered and defensible (L-I reachable in the metric; H6-C unreachable by arithmetic), so I do not overrule it, but see Day-side D1 for what the claim comment must carry. H6-C's unreachability does not touch the MAP move: they are separate bands.
The move is about the mechanism ("linkage on the human map lowering the sustainable sweep load"), not Day's 230. The write-up's R1 paragraph keeps that separation correctly.

### Does `hard_cap_run` avoid F8a's defects? (brief)
- **Pinned R_int:** avoided in the *metric*, not in the *engine*. Recomputed fixation rate over demand at k*: k / lam* = 0.94-1.02 in all 13 series, both supply modes. In both modes a demanded locus closes only by fixing (supply inf re-seeds a lost copy; supply sv sends it back to "waiting"), so throughput equals demand until the population fails, exactly as s0 says. Arm L measures the largest sustainable demand, so the pinning does not bias it. Reading (c) is correctly reported as untestable.
- **Ceiling regulation:** partly fixes F8a's C-2. Realised N at k* is 0.58-1.00 of Ncap (F8a: 0.07-0.30), but PL7 missed (see K9).
- **Finite supply:** not a supply limit in the critics' sense. A waiting locus charges exp(-s) to every individual (`wv = exp(-s * (nanc + len(wpos)))`), more than a segregating locus costs on average, so sv 0.5 must add load (K4).
- **VL0:** passes, but it checks only the `regulation="K"` branch, and in both rows k = 0 (no fixation in 200 + 200 generations). The ceiling cull and the sv branch have no reference test. I read both (`hard_cap_run` l.438-545): they do what s0 describes. NOTE, no change to any number.

### Findings
**K1 MAJOR: the queued N 1e4 extension (3e0079b) would overwrite the scored raw files.** `run_stage` appends to `f8f_L_main.jsonl` (md5 `6f9bb59f`); `analyse L` rewrites `f8f_L_analysis.json` (`507f943d`), and it would then print a MAP band that includes the post hoc N 1e4 pair. The registered launch line redirects `> f8f_L_chain.out` and `> f8f_L_chain.host`, which truncates the file the write-up cites for every scored line (l.747-763). The comment in 3e0079b says nothing already scored is re-scored, but the code does not enforce that. *Fix (lead, before launch):* copy the six scored files to `f8f_L_*_drop1.*` (or name commit 2909ac4 as the file of record) and record the md5s. Run the extension with output going to new files, not through the chain redirect. Report the extension's MAP pair beside the drop-1 analysis, never merged into it. *Fix (write-up):* in Files, cite the raw files "as committed in 2909ac4".

**K2 MINOR: the Files section is stale.** It says "The only later commit to the script, `943e7e8`…". 3e0079b now also changes the script (`WALL_MAX_H_ARM["L"]` 5.0 -> 15.5, post hoc, not blind). The current file's md5 is no longer the run's. *Fix:* add 3e0079b, its time (17:16:31Z, after the write-up) and its scope (gate cap only; no band, prediction or engine change).

**K3 MINOR: "bounds any Day-direction map effect below one rung" (caveat 3, R1 paragraph) overstates the resolution of any single pair.** Replicate noise at the margin rung is itself one rung: three pairs came out d = -1, in the direction neither side predicted. The bound holds for the pooled pairs: no d >= 1 in six, mean d = -0.5. At free's first failing rung, line36.8 had 12/24 persisting and free 7/24 (Fisher two-sided p = 0.24, post hoc; the pairs share no replicates but are not exchangeable). *Fix:* "no pair shows d >= 1 and the six pairs average d = -0.5; per pair, the resolution is about one rung".

**K4 MINOR: PL6 is close to built in.** Under sv 0.5, waiting loci charge exp(-s) to every individual and lost copies return to waiting, so finite supply can only add load. *Fix:* mark PL6 "low severity (built into the sv bookkeeping)" in the predictions table. Add "finite supply = delay plus Haldane charge on waiting loci" to caveat 4.

**K5 MINOR: Proposed 1's scope omits the persistence definition.** k* means N >= 20 throughout 3000 + 3000 generations in at least 3 of 4 replicates. That is finite-horizon survival in a model where demand is imposed and unmet demand kills, not long-run sustainability. *Fix:* add it, plus "supply inf or sv 0.5; haploid genic; one 36.8 M line, 22 junctions", to the scope in Proposed 1 (caveat 4 already has most of this).

**K6 NOTE (locator):** the N 1e4 `None` rows are `chain.out` l.754 and l.761, not l.753 and l.760.

**K7 NOTE: Open 3 (does PL7's miss qualify LOC and S61?)** Not materially. Post hoc: L / lam* at k* is 6.5-7.3 on every line36.8 and free series checked, close to ln Ncap = 6.9 (Haldane's cost per substitution). The count at the cap follows n_seg ~ ln R / l, and l depends on N only through ln N. A 20% shortfall in N changes ln N by about 3%. State this as post hoc.

**K8 NOTE: comment timestamps in the post hoc commits.** 943e7e8's comment says 16:35 UTC; the commit is 16:30:07Z. 3e0079b's comment says "~18:00 UTC"; the commit is 17:16:31Z. 3e0079b also leaves the 943e7e8 comment "for Arm S only… Arm L is unchanged" directly above a dict that now lifts L. These are errors in the audit's own record only.

**K9 NOTE: PL7 miss confirmed.** Only free Re2 inf and free R2 sv0.5 reach 1.000. See ruling 5 for the clonal question.

**K10 NOTE:** the hostsmoke `PREDICTIONS` line (l.65) is correctly excluded from scoring.

**K11 NOTE:** the gate over-costed Arm L as the docstring warned: main took 1.61 h against 3.00 h projected. Rough post hoc estimate: at the same ratio, drop level 0 (8.43 h) would have been about 4.5 h, under the 5.0 h cap. So the N 1e4 pair was dropped by the gate's conservative cost rule, not by anything in either side's case.

### Rulings on "Looked wrong" 1-5
1. **Timing note:** confirmed wrong, and the write-up is right. The 3e0079b correction line in `f8f_L_chain.host` (main 15:24:58Z + 5802 s = 17:01:40Z) is correct. The run is unaffected.
2. **Asymmetric gate handling:** Arm L followed s7 as written (it fit at drop level 1, so the N 1e4 pair was dropped). The deviation was Arm S's. Its gate exited 3, and s7's remedy is "the lead shrinks the grid", not "lift the cap". 943e7e8 is labelled post hoc and pre-main, so it is acceptable. 3e0079b restores symmetry only as a non-blind extension, which is acceptable if K1's fix is applied and the pair is reported as post hoc, with both possible outcomes stated now: if the N 1e4 pair gives d >= 2, the claim comment must say a map effect appeared at N 1e4 (post hoc) and that L-N stands at N 1000 only.
3. **"One rung = 20%":** the docstring gives the downward step. One rung up is +25%, which is not "> 25%" under R1, so the registration's conclusion (one rung is not material) stands. Change the docstring's wording in the claim comment, not the band.
4. **L-N with negative d:** the band was applied as written. The claim comment must say "the human map's capacity equals or exceeds free recombination's (d = 0 or -1)", not "no difference".
5. **Clonal in PL7:** the registered wording "every persisting replicate at its series' rung k*" covers every series, clonal included, and so does the code. Without clonal, 10 of the remaining 12 series still miss. The miss stands under either reading.

## Part 2. Day-side steelman (review-steelman)

Day's position here, at its strongest: under hard selection there is a cap on simultaneous sweeps, set by the reproductive ceiling, of order s_max / s, and Day's 230 is that order.

**D1 MAJOR: L-N carries a registered move while the equally previewed S61 agreement carries none; the claim comment must record that.** Both outcomes were seen at small N before registration: `L_map` showed line36.8 = free, and `L_loc` gave rho about 0.8-1.1. The audit predicted both (PL1, PL5). The registration gives the critic-favourable one (L-N) a move "toward `contradicted`" and the Day-favourable one (H6-D) "no move". The stated reason is real: L-I was reachable in the metric through clonal, while H6-C is unreachable by arithmetic. But the practical severity of the two tests is about the same, and the write-up's caveat 1 says so without drawing the consequence. *Fix (write-up, Proposed 1):* add "the L-N outcome was previewed by reach `L_map` before registration, so its severity is comparable to S61's; the registration licenses the move only because L-I was reachable in the metric (clonal), not for a human-length map". *For the lead:* when combining with Arm S, give L-N weight no greater than its preview allows, and say in the F2/Gc comment that it alone would not move the field.

**D2 MINOR: the mechanism scored is the audit's operationalisation, and the move's wording should say so where it is applied.** F2#q1 names "the 'active zone' of intermediate-frequency alleles". Q26 gives the mechanism as "the Bernoulli Barrier compresses variance below the threshold required for effective selection". Neither says "linkage on the human map lowers the sustainable sweep load"; that reading is the audit's (F2 claim file l.38, "Implicit"). The write-up labels DAY-L "audit's construction" in the predictions table, but Proposed 1 and "Who this helps (critics)" ("the mechanism F2#q1 names (the active zone, i.e. linkage interference on the human map)") present the "i.e." as Day's. *Fix:* in both places write "the audit's hard-selection linkage reading of the active-zone mechanism".

**D3 MINOR: "Day's 230 is reached … only at R = e^2" is a grid statement; on a continuous R it sits inside Day's own range.** Post hoc, using the observed load identity (l = 0.0067-0.0069 on line36.8): n_seg = 230 at the cap needs ln R of about 230 x 0.0068 = 1.55-1.58. Under reading (i) that is s_max of about 1.57, inside s6.1's "1.0–2.0". Under (ii) it needs R of about 4.8 (s_max 3.8), outside. Under (a) it needs ln R of about 3.6, outside both. *Fix:* in the count section and "Who this helps (Day)", add one post hoc line: "under (b) with reading (i), the load identity puts 230 at s_max ≈ 1.6, inside Day's stated range; under (ii) and under (a) it lies outside".

**D4 NOTE:** the N 1e4 pair, the one test closest to Day's human N, was lost to the gate's conservative over-cost (K11), not to Day's case. "Says nothing about N-scaling" is the right wording. The extension should run, with K1's fix.

**D5 NOTE:** DAY-L is a prediction the audit built for Day from a quote that says nothing about hard selection. A "Day 1/2" tally charges its miss to him. The write-up's sentence that neither tally shows a side "winning" covers this. Better: give the tally per prediction with its label rather than as a fraction.

**What the evidence costs Day (recorded, not hidden):** at N 1000 the human map never lowers the hard cap (d = 0 or -1 in all six pairs), so the active zone, read as linkage, adds nothing here. The cap that does bind is Haldane's cost (post hoc: L / lam* of about ln N), which his critics already accept. Under reading (a), the quote's own words, the count at the cap is 39-121, below 230 at every R in his range.

## Part 3. Critic-side steelman (review-steelman)

The critics' position here, at its strongest: under hard selection the only cap is the cost of selection (which H2a#q1 concedes), recombination does not make it worse, and there is no fixed 230.

**C1 MINOR: the first Day credit in "Who this helps" is a point the critics concede.** "A hard-selection capacity cap is real in this model … That is the cost-of-selection limit Day's s6.1 invokes." H2a#q1 says the cost of selection applies under hard selection, and the model makes all selection hard and imposes demand exogenously. *Fix:* add "(conceded by the critics under hard selection, H2a#q1; in the Haldane demand model, where demand is imposed and unmet demand kills)".

**C2 MINOR: the clonal credit to Day is misallocated.** "The clonal control shows recombination is what lifts the cap … consistent with Day's general emphasis on linkage as a constraint" rests on the audit's control and a non-human map. It is at least as much the relayed critic point (AR-17b727: "recombination does accelerate the rate of beneficial mutations"). *Fix:* move it to "Both", worded as "recombination lifts the hard cap about 2x in demand (clonal vs free); the human map gets the full benefit at N 1000".

**C3 MINOR: under supply inf, the reading (b) count includes loci kept at one or a few copies by the re-seeding rule.** A lost copy is re-seeded at once, so a demanded locus counts as "segregating" from demand to fixation, including any loss and re-seed cycles at 1/N. n_mid / n_seg at k* is 0.41-0.43 on line36.8 (clonal 0.18). Under (b), the 283 at R = e^2, the only grid cell that reaches 230, partly counts the Haldane demand queue and not visible sweeps. *Fix:* where (b) is credited (count section, LOC proposal, "Who this helps (Day)"), add "(b) counts every demanded locus not yet fixed, including loci held at low copy number by re-seeding".

**C4 NOTE: the write-up undersells its strongest critic-side fact.** Post hoc: L / lam* is 6.5-7.3 against ln 1000 = 6.9 on the line36.8 and free series. So the cap measured is Haldane's cost per substitution times demand, to within about 6%: branch H exactly, with nothing left over for an active zone. One line in "Who this helps (critics)" would state it.

**C5 NOTE:** the hedge on d = -1 ("not shown to be more than replicate noise") is fair (p = 0.24, K3). A like-for-like Day result (d = +1 in three pairs) would deserve the same hedge, so no change.

**Findings against the critics' own side (recorded):**
- CRIT-L rests on a relay (rule U) and on a concession. Its ratio clause is near-guaranteed by the load identity (ln e^2 / ln 2 = 2.89).
- "No fixed 230" is a weak point at this scope. Under (b), the count is 95-283, within 3x of 230 at every R. By the identity, 230 sits inside Day's s_max range under reading (i) (D3). A critic who denies any cap of order 10^2 concurrent sweeps under hard selection loses here.
- The hard cap exists and binds at every R (all series `in`).

## Closing
Counts: correctness MAJOR 1 (K1), MINOR 4 (K2-K5), NOTE 6 (K6-K11); Day-side MAJOR 1 (D1), MINOR 2, NOTE 2; critic-side MINOR 3, NOTE 2. No BLOCKER.
Wrong numbers (old -> right): none. Wrong locators: `chain.out` l.753 -> l.754, l.760 -> l.761 (N 1e4 `None` rows).
Verdict: MAP L-N, LOC, S61 H6-D and the scoring stand. The move "toward `contradicted` for the 230-cap leg's mechanism under hard selection" is licensed by s6 as written, at low severity, with D1's and D2's wording. Fix pass: K2-K5, D1-D3, C1-C3. Before the extension launches: K1 (the lead).
