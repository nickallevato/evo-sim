# REVIEW R4-L5b (PH-2, Day's zero at weak s): combined review (D-40)

Reviewer: fresh reviewer instance, 2026-12-11; did not author the registration, the run or the write-up. Brief `research/checks/briefs/L5b-review.md` (989abb4). Inputs: `R4-L5b.md` (8363591), registration `research/checks/l5b_ph2_weak_s.py` (7f56d86), raw `results/raw/l5b_ph2*` (ef316ef), context `R4-L5-C1a.md` l.198-199, 238, 281, 313, `l5_adna_power.py`, `l5_c1a_randsnp.py`.

Reviewer computations are all **post hoc**, run locally as one process each (< 160 MB, < 12 s) with `research/.venv/bin/python -I`, importing the registered module unchanged; the scripts were kept outside the repo (the only allowed path is this file) and their logic is stated with each number.

Severity: BLOCKER / MAJOR / MINOR / NOTE.

## 1. Correctness

### Integrity (checked)
- md5 of the script at 7f56d86 = working copy = `l5b_ph2.host` (`0f801f2f...`); json, main, analyse and gate md5s match the host record and the write-up table.
- 7f56d86 touches the script alone; outputs in ef316ef 68 s later; host time stamp equals the outputs commit time; gate 11.5 s + main 19.4 s fits. Local run within the local limits (< 500 MB, < 1 min). The docstring discloses a code-path dry run on real inputs with outputs discarded; seeds fixed. Accepted as disclosed.
- Every number in the write-up that I recomputed from the json reproduces. That covers the bands and all sensitivity maxima (13.13, 5.998, 0.1821, 0.01055), the per-cell 3e-3 values (50.67 to 204.5; Gravel max 0.1034; Nelson max 5.535e-11), the 1e-2 minimum 5.359e6, the Rd-F range 1837 to 1.215e4, the four PH-2 ratios, the B10 range 9.208 to 3,619, and the 28 of 72 ALLOWED (12 at s <= 3e-3). **Wrong numbers: none.**
- mu = 1/8 checked against `l5.sel` (fitnesses 1, 1+s/2, 1+s): x' - x = x(1-x)(s/2)/(1+sx) <= s/8. For any h in [0,1] the bound is <= s/4. The Hoeffding proxy 1/(4·2N) per generation, the `twoN[:T]` indexing, the pooled Neolithic tail N(min(f7, f6)) (stochastically monotone), the grid rounding (N at the left end, M at or above) and the min over a z subgrid are all valid upper-side choices. The neo/mod tables match `event_probs` (strict `< th`, `> 0.9`, `ok` on individuals).

### Findings

**C-1 BLOCKER: TB is a rigorous bound on the unconditional single-link law, not on the counts it is compared with.** The registered argument (s2) bounds E[f' | past] - f by s/8 using the past only. The accounting TB is placed in (s3, "C1a's own accounting") sums per-link event probabilities over **kept** sweeps. Those sweeps are selected on their focal future (`l5_adna_power.py` l.467: `kept = V[:, xE >= X0_KEEP]`, i.e. x >= 0.8 at the present), and each link's probability is evaluated on that kept sweep's realized x7, x6, x0 (`rmax` also uses the present I0). Given the focal path, a linked SNP's conditional drift is [(1-r)(x_{t+1}-x_t) + r(sel(x_t)-x_t)](y1-y0). That is the realized focal step, about 0.002 per generation at x = 0.9 and 2N = 2e4, roughly 17x the s/8 = 1.25e-4 used at s = 1e-3. E[1{kept}·event] <= P(kept)·tb does not follow, because events and the keep filter are positively correlated. The valid inequality E[1{kept}·event] <= tb needs the link set of every sweep alive at τ, not of the kept sweeps.

Evidence (post hoc):
- (a) V-MC's own two-class WF (2N = 400, s = 0.05, r = 0.01, T = 40, u0 = 0.3, 2e5 replicates), tails conditioned on focal x_T >= 0.9: P(f_T >= u0 + δ + z | kept) = 0.936 / 0.815 / 0.474 at z = 0.1 / 0.2 / 0.3, against the bound 0.819 / 0.449 / 0.165. A second setting (2N = 2,000, s = 0.01, r = 0, T = 100, u0 = 0.5, x_T >= 0.95) gives 1 against 0.027. Unconditioned, all tails sit under the bound, as V-MC found.
- (b) Stage D's registered seeds (key 71, D_SIZES): across kept sweeps, |x0 - x7| / δ has 90th percentile 1.63 and maximum 3.29 at hard 1e-3, and 2.27 and 5.14 at standing 1e-3. In 1 to 10% of kept sweeps the focal path alone moves 2 to 5 δ. Set that against k* = 2 for the 1e-3 band and the push multiples PH-2 needs (C-6).

What survives:
- Every registered number is computed as registered, and the labels are what the registered rules give.
- Stage D's mechanism stands. The bracket's events need whole-population jumps of 0.85 to 0.95 between dates, while the largest kept focal net change at 1e-3 is 0.12 (hard) and 0.19 (standing); the largest in any D cell is 0.26. That is a strong argument that the bracket is not a law of the model, **but it is not a bound**.
- How much C-1 moves the true counts is not computed. The real event also needs f_τ < 0.5 with x_τ >= 0.55, which works against high LD, so the counts are probably far below TB.

Fix:
- (1) Replace "upper bound on the expected count under every hitchhiking law in the model", "impossible in the model" and "not attainable counts" (Result 1, s3 summary, Critic bullets 1-2, proposed C1a note, R1 paragraph) with: "exceeds the single-link trajectory bound (unconditional per-link law; conditioning on kept focal paths and sweep overlap not covered; see C-1)".
- (2) Keep the registered labels and the registered PH-2 consequence. PH-2's error, reading a bracket that C1a s6 called "not a proven bound" as a count, stands independently of TB. Scope the "Both" entry the same way.
- (3) Flag for the stage 2 design: s6's validation "E_F and E_TP <= TB_cell in every cell" is not a valid check on path-conditional counts. A correct stage 2 could fail it spuriously, so it must be replaced, e.g. by an unconditional per-link check, before stage 2 is registered.
- (4) No verdict value is affected, because stage 1 moves none.

**C-2 MAJOR: Rd-P's computed threshold does not match its registered definition.** Docstring s5 defines Rd-P as "< 50% (< 10%) at a Neolithic date and is fixed (> 90%) at present", and write-up l.51 repeats ">90% at present". The formula and the code (`tb_pop(wins, 0.5)`) use a rise of 0.5, i.e. fixation at 1.0; the B10-type 0.8 = 0.9 - 0.1 does follow the >90% definition. Under the worded definition the Z50-type rise is 0.4. Post hoc, same cell totals, rise 0.4:

| s | Rd-P, rise 0.5 (as run) | Rd-P, rise 0.4 (as worded) | same, (h) |
|---|---|---|---|
| 1e-3 | CRITIC, max 0.00145 | **MIXED, max 28.6** | MIXED, max 629 |
| 3e-3 | MIXED, max 3.67 | MIXED, max 1.21e4 | MIXED |
| 1e-2 | MIXED, max 5.94e7 | NOT-EXCLUDED, min >= 3 | NOT-EXCLUDED |

A7 is a hit as computed but a miss under the worded definition. The readings then disagree at 1e-3, and Critic bullet 2 ("CRITIC under all three readings") is false for the worded Rd-P.

Fix: report both Rd-P(fixation = 1.0) and Rd-P(> 90%, Day's own Q55 threshold) under rule RD. Score A7 as registered (formula) with a note that it misses under the worded definition. Correct l.18, l.51, l.86, l.153 and l.174.

**C-3 MINOR: "readings agree" against "not settled" (write-up Looked wrong 2).** Ruling: the conservative branch is correct. The registered trigger is "CRITIC (not SENSITIVE)", and Rd-S at 1e-3 is SENSITIVE, so the readings do not agree on the trigger. With C-2, Rd-P(> 90%) is MIXED anyway. Open 3 answered post hoc: at 1e-3, Rd-P(fixation) stays CRITIC under (h) at 0.0781 and under (gy20) at 0.0472, and Rd-F stays CRITIC at 0.0302 and 0.016. At 3e-3, Rd-F turns SENSITIVE: (h) MIXED 155, (gy20) MIXED 3.61.

Fix: replace l.153's "No sensitivity is registered for those readings, so they are not SENSITIVE" with these post hoc values, and state that "same rule" in s5 plausibly includes the sensitivities.

**C-4 MINOR: A8 scope (Looked wrong 1).** The script scored 24 figures; the registration says "S\* candidates" behind (e)'s UP points. On C1a's own S\* (v62 by tie order, and v66 for Gazave hard 3e-3, per R4-L5-C1a l.267), the count is **7 of 8 EXCLUDED**, with Gazave hard 3e-3 v66 (2.816 against 44.98) ALLOWED, so the miss holds. Fix: give "7 of 8 (registered set)" next to "21 of 24" in the A8 row and in the "Both" bullet.

**C-5 MINOR: blindness (Looked wrong 3).** Agreed: the side predictions are criterion-only, like A2 to A7. Both side predictions were also written against the designer's own audit predictions: A5 predicted the Day clause would miss, and A4 predicted the critic clause would miss at 1e-2. Record that in PREREG-STATUS terms and in "Both". The hand estimate (tb about 5e-10 for v66) was about 18x below the computed 9.23e-9 (Gazave v66, 1e-3), which accounts for the A2 miss.

**C-6 MINOR: the overlap scope is missing from the PH-2 headline.** Post hoc, multiplying δ by k as the registered k\* does, each PH-2 figure becomes ALLOWED at k = 3 (const1e4, TB 2.89), 6 (Gravel), 3 (Gazave, TB 14.1) and 9 (Nelson). Result 1 and the proposed C1a note omit "independent sweeps", which the registered PH-2 comment carries. Fix: add the scope and these k values.

**C-7 NOTE: weak validations.**
- V-neutral cannot fail: all 18 L5 neutral counts are exactly 0.
- V-formula cannot fail at weak s: E_L5 is 0 or < 1e-45, and it is computed on L5's own sweep subset and SNP draws, not on C1a's link set.
- V-MC tests only the unconditional law, with a loose bound (largest emp/bound 0.248). It would not detect a mu error by 2x, nor C-1.

**C-8 NOTE: Monte Carlo precision.** tb for Gazave v66 at 1e-3 is 9.2316e-9 as registered. Four other call-draw seeds give 9.213e-9 to 9.2335e-9, and 1e5 draws give 9.2153e-9, a spread of about 0.2%. n_wc = 1,748 in that cell, so the cell total carries about 2.4% Poisson error. 0.893 against 1 is about 4 SE, adequate apart from C-1.

**C-9 NOTE: moves and the rules.**
- The proposed moves match s5: no value moves; R-a and R-b keep `contradicted` (scoped); C, C1 and C1a stay.
- MA-31: the value moves are symmetric. Stage 1 moves nothing for either side, and the stage 2 bands are mirror images (DAY needs E_F >= 3 in all 8 cells; CRITIC needs E_TP <= 1 in all 8). The only asymmetry is a comment: stage 1 can add the "excluded" comment only on the critic side.
- MA-33: the readings are correctly left unranked, and the comment choice goes to the lead. C-2 adds a fourth reading.

## 2. Day-side steelman

**D-1 MAJOR (= C-2): Day's own threshold gives Rd-P MIXED at his own s.** Q55 defines "fixed (>90% frequency)". Read Q53's "regional fixation" the same way, as population frequency. Then at s = 1e-3 the bound allows up to 28.6 events (Gazave), and 629 under (h). The write-up states Rd-P as ">90%" but scores it at fixation = 1.0. That is an audit choice scored against Day, and it turns the critic headline "CRITIC under all three readings" into "CRITIC under the stricter population threshold only". Fix: as C-2, with both Rd-P rows in the Readings table.

**D-2 MAJOR (from C-1): the CRITIC label at 1e-3 and the const1e4 and Gazave exclusions are not proven.**
- The 1e-3 band sits at 0.893 against 1 (k\* = 2). Kept focal paths move by 1.6 δ at the 90th percentile and up to 5.1 δ, and the per-link bound does not cover that conditioning. The "zero is expected under every hitchhiking law in the model" bullet therefore claims more than was shown.
- The const1e4 PH-2 figure (506x) and the Gazave figure (68x) need only k = 3 to be ALLOWED.
- Day's fair claim is narrow: the zero's information content at s = 1e-3 is **not settled**, which is the Rd-S move already. It is not that his zero is informative; that would need stage 2's DAY band.

Fix: word the critic bullets as C-1 (1).

**D-3 MINOR: overlap is not only an "upper-side" proxy.** If `rmax = 8/I0` binds, 1/8 of the links have r·I0 <= 1, i.e. are tightly linked. That gives about 18.6/8 = 2.3 tightly linked kept sweeps per panel SNP at 1e-3, which is at or above k\* = 2 (post hoc arithmetic, conditional on that branch of `rmax`). F_DAY is Day's own rate, so under his premise the independence assumption is strained at exactly the s he cites. Fix: add this number to Day bullet 3, with the conditional.

**D-4 MINOR: the PH-2 error is the audit's, not Day's, and this should be said where the exclusion is headlined.** Day never stated "1.4 to 25"; the "Both" section says so, but Result 1 does not. Fix: one clause in Result 1, "an audit figure that pointed toward Day; Day's own statements are unaffected".

**D-5 NOTE: credit given.** A3's hit (TB_S\* 13.13 under (h), 5.998 under gy20) is stated prominently with the right caveat, "A bound is not a count". Admixture and migration are listed as not reached.

**What the evidence costs Day (recorded, hard rule 1):**
- PH-2 support for B71's Day line is gone, whether or not TB is rigorous. The bracket's 0.85 to 0.95 population jumps exceed any kept focal net change (<= 0.26) several-fold.
- Gravel and Nelson give TB_S\* <= 0.103 at s <= 3e-3. Their PH-2 figures need k = 6 and 9 to be allowed.
- The v62 PH-2 figures stay excluded even under (h): TB_h is 0.098 for const1e4 and 0.631 for Gazave.
- Rd-F and Rd-P(fixation) at 1e-3 survive both Day-favourable sensitivities (C-3).

## 3. Critic-side steelman

**K-1 MAJOR (from C-1): the mechanism argument holds PH-2's withdrawal where the bound cannot.** If C-1 rescopes TB, the critics' strongest ground is stage D plus the kept paths. Every bracket event at weak s needs a whole-population SNP jump of 0.85 to 0.95 between sampling dates. The largest kept focal net change is 0.12 (hard 1e-3), 0.19 (standing 1e-3) and 0.26 at most in any D cell. A neutral linked SNP's path-conditional mean change is driven by the focal step times LD. The withdrawal of "about 1.4 to 25 expected events" therefore stands on two independent legs. Fix: add this argument, labelled post hoc, to Critic bullet 1 so that the withdrawal does not hang on TB's rigour alone.

**K-2 MINOR: the critic-side miss is built in, but the headline treats both misses alike.**
- The critic clause required CRITIC at s = 1e-2, where the designer's own A4 predicted the bound to be loose; the write-up itself calls A4 "a near-certain hit by construction".
- The Day clause was also predicted to miss (A5), but its miss carries information: 68x to 5e45x.
- "Both sides' registered predictions missed. The result lies between them" understates that the registered target, PH-2, went the critics' way.
- Fix: say which misses were near-certain by design (C-5), and state that the registered target's outcome favours the critics, scoped per C-1.

**K-3 MINOR: B71's surviving Day line rests on the bound's looseness.** "the bound does not certify ~0 under any dominance or 20-y generations" is support from an absence. The model is additive; (h) is a worst case over dominance, not a model, and only gy20 is a parameter choice. Fix: word B71 as "Day line: not supported by stage 1; open (A3: the bound is loose under (h) and gy20); stage 2 decides".

**K-4 MINOR: overlap is two-sided but is filed only under Day.** At F_DAY, about 17 to 19 kept sweeps per panel SNP also means strong interference between sweeps (Hill-Robertson), which lowers sweep efficacy and hitchhiking. The bracket figures were computed under the same independence, so overlap does not revive PH-2 as a count of that model. Fix: one sentence under Critic or Both.

**K-5 NOTE: credit for the critics that the bound supports.**
- At s = 1e-3, Rd-F (0.00206) and Rd-P(fixation) (0.00145) are CRITIC with margins of about 500x, and they stay CRITIC under (h) and gy20 (post hoc, C-3).
- Gravel and Nelson stay uninformative at s <= 3e-3. The Nelson figures would need k = 9 pushes; with Gravel's need of k = 6, both exceed the largest measured kept-path move (5.1 δ, post hoc C-1(b)).

**Findings against the critic side (recorded, hard rule 1):**
- C-2: under Day's own > 90% threshold, Rd-P at 1e-3 is MIXED (28.6).
- Rd-F at 3e-3 is SENSITIVE ((h) 155).
- C-1: "the zero is expected under every hitchhiking law in the model" is not established.
- The 1e-3 Rd-S margin is 11% (0.893 against 1), and the band is already SENSITIVE.
- L5's low-s band ("no information at s <= 1e-2") is unsettled at 3e-3 and 1e-2.

## Counts
- Correctness: 1 BLOCKER (C-1), 1 MAJOR (C-2), 4 MINOR (C-3 to C-6), 3 NOTE (C-7 to C-9).
- Day side: 2 MAJOR (D-1, D-2; both restate C-1 and C-2), 2 MINOR, 1 NOTE.
- Critic side: 1 MAJOR (K-1), 3 MINOR, 1 NOTE.

Wrong numbers (old -> right): none. One definitional mismatch: Rd-P's Z50 rise was 0.5 where the wording gives 0.4 (C-2).

Verdict: **changes requested.** No verdict value moves under any finding. The fix pass rewords the rigour claims (C-1), reports both Rd-P thresholds (C-2), and amends the stage 2 validation before stage 2 is registered.
