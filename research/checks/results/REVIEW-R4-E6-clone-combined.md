# REVIEW R4-E6-clone (combined, D-40)

Reviewer: fresh reviewer agent; did none of the design, run or write-up. 2026-12-11. Brief `research/checks/briefs/E6-clone-review.md` (eb045e7). Skills: `review-correctness` and `review-steelman` (both sides, one file, per D-40).
Inputs: registration `research/checks/e6_clone_validation.py` (492e13b); raw outputs (8329485); write-up `R4-E6-clone.md` (77af0bd); claim `docs/research/claims/E6-strict-vs-95-counts.md`; R4-E6-external and its combined review (#112, clone mentions only).
Severity labels: BLOCKER / MAJOR / MINOR / NOTE.

## Post hoc computations by this reviewer (all labelled post hoc, descriptive)

All four ran on builder.allevato.io (load 6.1, each < 2 s, < 100 MB). Each was a scratch script outside the repo and outside every data directory. Each imported the registered script read-only (md5 `7ff47c65...` on builder, = the registration) and called its `load_and_join` (gates G0-G4 pass again), `presence`, `checkable` and `present`. The inputs were the same files and hashes as the run. Nothing in the repo was changed. One `awk` read the two swap positions in the p1 and m3 annotated files.
- **PH-1 Day's unit.** Unit U2 (per mutation) at floor K1. The set is `WP50` minus Day's status "fixed whole-pop (major branch, counted from minor extinction)", i.e. without the Ara+1/Ara+3 promotions. Non-confirmed mutations are classed by their lowest-depth failing clone read, using the registered DP < 10 / f 0.25 classes.
- **PH-2 Swap rows.** Clone reads at p1 651703 and m3 4110239.
- **PH-3 DP = 0 in the minor clones.** `WP50` and `MAJ50` rows in m6, p6 and m2 with DP = 0 in the minor clone.
- **PH-4 Pooled frequency at 50,000.** The pooled AC/DP at time 50,000 for every `WP50` row.

## Run integrity and recomputation

| Item | Check | Result |
|---|---|---|
| Registration before run | 492e13b committed 14:47:34 -0700; `origin/research` reflog: pushed 14:47:35; run `utc=21:48:00` | in order |
| Script at run = registration | run-printed sha256 `d8e9f3e1...f069` = `git show 492e13b:` sha256; md5 `7ff47c65...` = `raw/e6_clone.host` | match |
| Raw files | md5 of `e6_clone.json`, `.out`, smoke files = `e6_clone.host`; `e6_clone.log` = `e6_clone.out` byte for byte | match |
| Primary from per-population rows | sum N 9,427, conf 9,313, r 0.98791; `WP50` sum 4,788 = U2-K0 N; `MAJ50` 2,635; `MIN50` 3,137 | match |
| Bands | U1-K1 r 0.9879 -> P hi; D: m6 x 0.0385 / y 1.0, p6 0 / 0.9924, m2 0.0118 / 0.9506 -> hi; band A; all 8 `band_by_reading` A; F-C (no reading within 5% on N) | match |
| 17 predictions | re-scored against the registered wording in s7 and the code | all as printed; Day 3/5, critics 2/4, audit 6/8 |
| Write-up post hoc numbers | N and rate deltas, x and y counts (2/52, 0/624, 10/848; 26/26, 1,575/1,587, 77/81), implied_add 12.02 = 0.22% of 5,496, concentration ratios p1 6.49, m5 4.86, m2 2.85, m4 1.69 | correct, except CR-3 |
| Proposed moves | external A -> `supported` with the s8 scope text, verbatim; fidelity F-C -> no field move plus ledger entry; load_bearing reported (non-mutators 311/315; m6 T-D) | exactly what s8 licenses |

## Correctness findings

**CR-1 (NOTE). Run integrity and every registered number hold.** See the table. The join logic agrees with Good's parser. `parse_file.py.txt` l.969-971 sorts with `sorted(zip(keys, mutations))`, so ties on position break on the tuple (location, gene, allele, var_type, ...). That is the order of the script's `rows.sort(key=lambda r: r[:6])` over columns 0-5, and l.920-925 maps columns 0-3 to location, gene, allele and var_type. The haplotype wrapper writes one row per entry of that list, in order. Fix: none.

**CR-2 (NOTE). The verdict moves are exactly what the registration licenses.** Band A gives external `pending` -> `supported` with the s8 scope text, and the write-up quotes that text verbatim. F-C gives no field move under rule S, plus a ledger entry. Nothing is AMENDED. Fix: none; see CS-1, CS-2 and DS-1 for what the scope and ledger texts should add.

**CR-3 (MINOR). Open 5 has a wrong range, and the question it asks can be answered from the json.**
- The second clone's average depths run 52-243, not "52-162": m2's 1050100 is 243.
- The per-clone split of the 114 primary non-confirmations (PH-1 run) is 76 in clone 1050000 and 38 in 1050100. The lower-depth second clone does *not* concentrate them. m4 (30 vs 5) and p3 (17 vs 3) drive the first clone's excess.
- Fix: correct the range and close Open 5 with these counts, labelled post hoc.

**CR-4 (MINOR). The swap's direction is settled post hoc: the slip is Day's.**
PH-2 clone reads (AC, DP in clone 1050000, then 1050100):

| Row | Clone 1050000 | Clone 1050100 |
|---|---|---|
| p1 651703 indel `+GA;-1;+G;+GG` | 0/201 | 0/148 |
| p1 651703 sv `MOB_..._IS150_-1` | 181.6/183.5 | 136/136 |
| m3 4110239 indel `-1;-2` | 0/44 | 0/68 |
| m3 4110239 sv `MOB_..._IS150_-1` | 287.8/289.8 | 267/267 |

- Both clones carry the IS150 insertion and lack the indel. That is what Good's file order gives: state 2 (FB) to the sv and 1 (E, extinct; `clade_hmm_states` l.974) to the indel.
- Day's workbook puts "fixed (whole population)" (wp_gen 2,000 and 8,000) on the indel rows and "extinct" on the sv rows. His row-to-state join mislabelled the identity.
- Consequences:
  - 4 of the 114 primary non-confirmations come from these rows (p1 2, m3 2). All 4 are in the "genuine" class (DP >= 44, f = 0).
  - So 8 of the audit's 12 "genuine" absences remain after the swap.
  - Swap-corrected primary r = 9,317/9,427 = 0.9883. The swap-corrected p1 concentration is 5.0x, not 6.5x.
  - Counts and bands are unchanged.
- Fix:
  - Replace "Which side made the slip is not settled" (l.160) and Open 3 with these reads, labelled post hoc.
  - The slip-ledger entry is Day's: a per-mutation identity slip, 2 of 34,118 rows, R1-immaterial.

**CR-5 (NOTE). Open 4 can be closed from text already held.** `calculate_clade_hmm_wrapper.py` l.37 unpacks `clone_times, clone_alts, clone_depths` but never uses them. The HMM inputs A and D (l.39-60) are built only from the masked population `times, alts, depths`. So the clones are not HMM inputs, as C1 says. `clade_model.infer_hmm` is not held, but it receives only A and D. Fix: close Open 4 with this locator.

**CR-6 (NOTE). "p1 and p3 have `MAJ50` = 0 with `MIN50` > 0" (l.206) is explained.** In those two populations Day reclassifies the major-branch fixations as whole-population ("counted from minor extinction", Q353). That leaves `MAJ50` empty by construction. Fix: one line.

**CR-7 (NOTE). Wording in "Who this helps", Day side (l.165).** It says C1's "98%" is "matched in rate by ... U1-K0 (97.3%)", but 97.3% rounds to 97%. Fix: say "within 1 pp".

## Day-side steelman

**DS-1 (MAJOR). Day's 4,119 is reproduced exactly under a reading the grid omitted. F-C must not be reported as "not reproduced" without saying so.**
PH-1 uses unit U2-K1 (per mutation, DP >= 1), with the 669 Ara+1/Ara+3 promotions removed from `WP50`:

| Quantity | Post hoc PH-1 | Day C4/C5 |
|---|---|---|
| N checkable | **4,119** | 4,119 |
| confirmed | 4,027 (rate 0.97766) | 4,025 (rate 0.97718) |
| confirmed, strict f > 0.5 | 4,026 (rate 0.97742) | 4,025 |
| non-confirmations | 92 | 94 |
| shallow / borderline / genuine | 68 / 16 / 8 | 67 / 15 / 12 |
| median DP of shallow cases | 2 | 3 |

- Other candidates were also tried post hoc, and none reaches 4,119:
  - cut < 50,000: N 4,748;
  - cut 45,000: N 4,478;
  - cut 40,000: N 4,176;
  - both clones required (U3): N 4,629-4,678.
- The write-up's guess (l.98: "stricter checkable rule, or a different 50,000 cut") is therefore not borne out. A status subset is.
- The registered F-C stands as scored: the registration's grid had no status dimension, and post hoc numbers move nothing. But the registered ledger text "clone-validation figures not reproduced under 8 readings" would mislead without this.
- The write-up's critic bullet "Day's validation figures are not reproduced" (l.174) is stated more broadly than what was tested.
- D1 and PA3 missed because of the audit's unit choice (U1), which the write-up concedes.
- Fix:
  - Add a post hoc section with this table.
  - Ledger text: "registered 8-reading grid F-C; post hoc, U2-K1 excluding the Ara+1/Ara+3 promotions reproduces N = 4,119 exactly and confirmed within 2 (4,027 vs 4,025), split 68/16/8 vs 67/15/12".
  - Give it equal prominence with the F-C call in "Who this helps".

**DS-2 (MINOR). The calls behind Day's own slip are confirmed by the clones.** At both swap positions the clones carry the mutation Good's HMM put in state 2 (CR-4). So the whole-population call itself is true there; only the label is wrong.
- Under PH-1, 2 of his 92 non-confirmations are this label slip.
- Day reports 12 "genuine" absences; PH-1 finds 8, so his figure errs against himself by 4.
- Fix: credit both points next to the slip entry.

**DS-3 (MINOR). The 6.5x p1 "concentration" is on the audit's unit.**
- It counts per clone and includes the 2 swap pairs. On Day's unit (PH-1), p1 has 5 of 92 non-confirmations against 53 of 4,119 cases: 4.2x, expected 1.18.
- Poisson P(X >= 5) = 0.0073 for one population. Across 12 populations that is about 0.09, which is not significant.
- So on p1, C5's "not concentrated" survives a plain test. (m4 is a different matter: CS-4.)
- Fix: report the p1 figure on Day's unit with the test, labelled post hoc, or drop "6.5x" from the critic bullet.

**DS-4 (NOTE). Rounding.**
- Ara-6's "3%" is 2/52 = 3.85% (D4 hit). That is a rounding slip worth at most 1 pp and R1-immaterial.
- Ara-2's "1%" holds at K1 (1.18%) and K10 (7/845 = 0.83%) (PH-1 run).
- Fix: none beyond the existing ledger note.

**DS-5 (NOTE). CS-1's deletion signal is small and stays off the load-bearing populations.**
- At most about 26 strict calls are affected (m2 12-13, p6 about 12, m6 1 isolated indel): about 0.5% of 5,496 and R1-immaterial.
- m6's single DP = 0 site (2121303, indel) is isolated, not a block. N5 = 189 is untouched.
- Under rule RD the field takes the reading under which C6 is most defensible. That is K1, where a clone with no read is not checked, which gives band A and `supported`.
- Fix: weigh this in the CS-1 ruling.

**DS-6 (NOTE). What the evidence costs Day.**
- His validation silently excludes the promotions (CS-3).
- The identity swap is his slip (CR-4).
- His per-population sheet is not in the held file.
- On the presence axis his test is largely implied by the pooled data his calls came from (CS-2).

## Critic-side steelman

**CS-1 (MAJOR). DP = 0 blocks in the minor clones look like deletions. Counting them as absent turns the D-axis to mid and the band to B under K0.**
PH-3:
- In m2 the minor clone (1050100, average depth 243) has DP = 0 at 13 of the 94 `WP50` sites. The major clone has f of about 1.0 at depth about 220 at 12 of them.
- They fall in two blocks, about 557-579 kb (6 sites) and about 3,005-3,043 kb (6 sites), plus one sv at 3,898,517 with no reads in either clone.
- p6's minor clone (1050000) shows the same at 592-617 kb (8 sites) and about 2,100-2,121 kb (4 sites).
- Zero reads across a 20-40 kb block in a clone sequenced at depth 243 is an observation that the region is absent, not missing data.
- Mechanism (a hypothesis, not tested):
  - If the minor clade lacks a region, pooled reads there come only from major-clade cells.
  - A major-only mutation in that region then shows a pooled f of about 1, and the HMM can call it whole-population.
  - The m2 dates (wp_gen 23,500-43,000, while two clades coexist) fit that.
- The registration applies K0 to r but fixes D at K1 ("D always at K1", s6), so as registered the band is A in all 8 readings.
- With D at the same floor as r, K0 gives m2 y = 77/94 = 0.819 < 0.90, so D is mid and the band is B for U1-K0 and U2-K0 (2 of 8).
- This touches MA-33 / rule RD: the grid already counts K0 as a plausible reading of "checkable".
- Fix:
  - Report PH-3 post hoc, with a Readings table (D at each floor).
  - The lead rules whether the move carries a `reading-dependent:` comment. The field stays at the primary or most defensible reading (DS-5), so `supported` would remain.
  - Name the mechanism in the scope text and in Open.

**CS-2 (MAJOR). The presence axis was close to unfailable on real data (MA-32). `supported` should say it rests on T-D.**
- PH-4: 4,651 of the 4,727 `WP50` calls with a pooled read at 50,000 (98.4%) already had pooled f >= 0.9 at that same time point; 61 had no pooled read.
- Clone presence was therefore nearly implied by the HMM's own input. P lo (r < 0.80) would have needed clone and pool to disagree wholesale.
- The audit held the pooled column before registration and could have shown this reachability on real data. It did not (the write-up concedes no real-data pre-check).
- For "whole-population vs major-lineage", only T-D tests the call. T-D covers m6, p6 and m2: 1,720 of 4,788 `WP50` (35.9%). The six two-major populations and every promotion stay on Good's model or Day's rule.
- The registered scope already says the distinction is confirmed "in the D-eligible populations only". It does not say that the presence rate was largely predictable.
- Fix: add to the scope text "presence at 50,000 was largely implied by pooled frequencies (98.4% of calls at f >= 0.9 at 50,000, post hoc); the discriminating evidence is T-D in Ara-6, Ara+6, Ara-2".
- The move itself is licensed by the registration (CR-2).

**CS-3 (MINOR). Day's validation does not cover the promotions, the contested part of 5,496.**
- DS-1 shows Day's 4,119 excludes the 669 promoted Ara+1/Ara+3 calls fixed by 50,000. #112 records the 1,022 promotions as "Day's own rule".
- C1 and C4 ("We further validate the whole-population calls", "whole-population fixations that had fixed by generation 50,000") do not disclose the exclusion. That is a fidelity or scope point for C4, not an error, since the rate with them is 0.9783 against 0.9777 without.
- The audit's run includes them (U2-K1 rate 619/630 = 0.983). But in p1 and p3 both clones are major, so the clones cannot test the minor extinction the promotion rests on.
- Fix:
  - Add to the scope text "the Ara+1/Ara+3 promotions are present in both major clones; their promotion (minor extinction) is not tested by the clones".
  - Add the undisclosed exclusion to the fidelity ledger entry.

**CS-4 (MINOR). C5 "not concentrated in any population" fails for m4.**
- On Day's unit (PH-1), m4 has 34 of 92 non-confirmations (37%) against 867 of 4,119 cases (21%), with 19.4 expected.
- Poisson P(X >= 34) = 0.0016; across 12 populations that is about 0.02.
- On the audit's unit, 30 of m4's 35 are in one clone (1050000, average depth 244). The class split for m4 alone was not computed.
- One clone missing about 3.4% of m4's whole-population calls fits sub-clade structure that a two-clade model does not hold. It does not fit read noise spread over both clones.
- The write-up lists m4 at 1.7x but puts p1 first.
- Fix: lead with m4 and its one-clone pattern, labelled post hoc. Record C5's "not concentrated" as not borne out for m4. That is a ledger point, not a verdict input, since C5 has no registered test.

**CS-5 (NOTE). There is an MA-31 gap in the registered C scope text.**
- D lo fires on x >= 0.25 *or* y < 0.75. But the C scope text names only the x direction ("the excluded within-lineage sweeps are carried by the minor-lineage clone ... the strict count omits whole-population fixations").
- A y failure is the over-count direction (calls absent from the minor clone; see CS-1). It would have had no registered wording.
- It did not bite (band A). The write-up says "I found no asymmetry of the MA-31 kind".
- Fix: record this in the MA-31 paragraph for the criticality pass. No move.

**CS-6 (NOTE). Findings against the critics' side.**
- The under-count direction that K2c/K2c+ built for the critics is refuted where it can be tested. x is 2/52, 0/624 and 10/848, and the implied addition is 12 mutations (0.2% of 5,496).
- The 2.3% of shallow and borderline loss Day reports is real and comes out close (PH-1: 84 of 4,119).
- These were the audit's constructions (B66), not a critic's claim, as the write-up says.
- Fix: none.

## Counts and wrong numbers

| Severity | Correctness | Day side | Critic side | Total |
|---|---|---|---|---|
| BLOCKER | 0 | 0 | 0 | 0 |
| MAJOR | 0 | 1 (DS-1) | 2 (CS-1, CS-2) | 3 |
| MINOR | 2 (CR-3, CR-4) | 2 (DS-2, DS-3) | 2 (CS-3, CS-4) | 6 |
| NOTE | 5 | 3 | 2 | 10 |

Wrong numbers (old -> right):
- Open 5, second-clone average depth: "52-162" -> 52-243.
- l.165, "matched in rate by ... U1-K0 (97.3%)" -> "within 1 pp" (97.3% is not 98%).

Superseded by post hoc evidence, not wrong as registered:
- l.160 / Open 3, "which side made the slip is not settled": the slip is Day's (CR-4).
- l.98, "stricter checkable rule, or a different 50,000 cut": the status subset gives 4,119 exactly (DS-1).
- p1 "6.5x": 5.0x swap-corrected, 4.2x on Day's unit (DS-3).

The registered verdict moves are licensed as proposed. The fix pass should answer DS-1, CS-1 and CS-2 before integration, and the lead should rule on CS-1 (RD comment).
