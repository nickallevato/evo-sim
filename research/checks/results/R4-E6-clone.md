# R4 E6-clone: clone-genome validation of the strict whole-population calls

Check E6 (external), claim `docs/research/claims/E6-strict-vs-95-counts.md`. Target: Day's clone validation in Z23105291 p.4 (quotes C1-C7 in the registration docstring s1, located in the held text `sources/raw/day/zenodo-23105291.txt`, 2026-10-02). Gap row E6. Written 2026-12-11 by the analyst (skill `write-up-check`, brief `research/checks/briefs/E6-clone-write-up.md`, b181823). Fix pass 2026-12-11 by the analyst (skill `fix-pass`, brief `research/checks/briefs/E6-clone-fix-pass.md`, 99121b5, with lead rulings) against `REVIEW-R4-E6-clone-combined.md` (9466d9e; 0 BLOCKER, 3 MAJOR, 6 MINOR, 10 NOTE); every finding is answered by id in "Review resolution" at the end.

## Registration and run

| Item | Value |
|---|---|
| Registration | `research/checks/e6_clone_validation.py`, commit 492e13b (2026-12-11 21:47:34 UTC, on `origin/research`) |
| Script at run | sha256 `d8e9f3e1...f069` (printed by the run) = the file at HEAD; md5 `7ff47c65...` in `raw/e6_clone.host`; no diff since 492e13b |
| Host | builder.allevato.io, 2026-12-11 21:48:00 UTC, load 6.09; wall 1.3 s, max RSS 69 MB |
| Raw | `research/checks/results/raw/e6_clone/e6_clone.out`, `e6_clone.json`, `e6_clone.log`, `e6_clone.host` (commit 8329485) |
| Smoke (before registration) | `raw/e6_clone/e6_clone_smoke.out`, `.json`: gates only, no clone read scored (docstring s10) |
| Inputs | 12 annotated + 12 haplotype files of Good et al. 2017 (sha256 constants, gate G0); Day's per-mutation rows from `sources/raw/day/zenodo-23105291-f2.xlsx` via the local `extract` stage (TSV sha256 `6202c693...`) |

Everything under "Results" is REGISTERED (printed by the registered script). Numbers marked *post hoc, descriptive* were computed by me from `e6_clone.json` in one local process (<1 s) and move nothing. Nothing is AMENDED.

Fix pass: numbers marked *post hoc (reviewer, PH-n)* were computed by the reviewer (PH-1 to PH-4 in the review) with the registered functions on the registered inputs. The fix pass did not rerun them, because `e6_clone.json` holds no per-mutation rows. It checked their arithmetic (ratios, rates, Poisson tails, counts implied by the printed `WP50`, `MAJ50`, xN and yN) in one local process. They move nothing.

## What was tested (registration s2, s4)

- **T-P presence:** every whole-population call Day dates at or before 50,000 (`WP50`) must be present (f = AC/DP >= 0.5) in both generation-50,000 clones (Good's clone columns 1050000, 1050100), which are per-cell genotypes outside the pooled-frequency HMM.
- **T-D discrimination:** in populations where one clone is from the minor lineage, `WP50` must be in it (share y) and Day's major-lineage-only sweeps `MAJ50` must not (share x). This tests the exclusion that makes 5,496 smaller than 8,679.
- Clone lineage was classified on `MIN50` only (no circularity with x).
- "Checkable case" (C4) has 8 readings: unit U1 (mutation, clone) pair [primary] or U2 mutation; depth floor K0 (none), K1 DP >= 1 [primary], K5, K10.

## Results

### Gates (G0-G4): pass in all 12 populations

- Tie groups: 5 (p4 1, m5 2, m6 1, p3 1); material 0 (limit 3).
- G4 swaps exactly `EXPECTED_SWAPS`: at p1 651703 *ybeB* and m3 4110239 *metL*, Day's Hap state differs from Good's file order (see "Candidate slip" below).
- PA1 hit.

### Presence (T-P), by reading (D-axis computed at K1 = hi throughout)

| Reading | N checkable | confirmed | rate | band | N vs Day's 4,119 *(post hoc)* | rate vs Day's 0.97718 *(post hoc)* |
|---|---|---|---|---|---|---|
| U1-K0 | 9,576 | 9,313 | 0.9725 | A | +5,457 (+132.5%) | -0.0046 |
| **U1-K1 (primary)** | **9,427** | **9,313** | **0.9879** | **A** | +5,308 (+128.9%) | +0.0107 |
| U1-K5 | 9,336 | 9,296 | 0.9957 | A | +5,217 (+126.7%) | +0.0185 |
| U1-K10 | 9,327 | 9,293 | 0.9964 | A | +5,208 (+126.4%) | +0.0192 |
| U2-K0 | 4,788 | 4,615 | 0.9639 | A | +669 (+16.2%) | -0.0133 |
| U2-K1 | 4,749 | 4,646 | 0.9783 | A | +630 (+15.3%) | +0.0011 |
| U2-K5 | 4,701 | 4,666 | 0.9926 | A | +582 (+14.1%) | +0.0154 |
| U2-K10 | 4,698 | 4,668 | 0.9936 | A | +579 (+14.1%) | +0.0164 |
| Day (C4) | 4,119 | 4,025 | 0.9772 | | | |

I recomputed the primary row from the per-population rows of the json: sum N = 9,427, sum confirmed = 9,313, 114 non-confirmations. The sum of `WP50` over the 12 populations is 4,788 (= U2-K0 N).

### Per population (primary U1-K1, as printed)

| Pop | WP50 | MAJ50 | MIN50 | N | conf | rate | z | clones |
|---|---|---|---|---|---|---|---|---|
| p2 Ara+2 | 57 | 0 | 0 | 114 | 114 | 1.0000 | n/a | unstructured |
| p4 Ara+4 | 53 | 0 | 0 | 104 | 102 | 0.9808 | n/a | unstructured |
| p5 Ara+5 | 14 | 51 | 43 | 28 | 28 | 1.0000 | 0.0000 | major, major |
| m5 Ara-5 | 9 | 72 | 72 | 17 | 16 | 0.9412 | 0.0000 | major, major |
| m6 Ara-6 | 27 | 52 | 36 | 52 | 51 | 0.9808 | 0.0000 | major (1050000), **minor (1050100, m = 1.00)** |
| p1 Ara+1 | 54 | 0 | 50 | 102 | 94 | 0.9216 | 0.0000 | major, major |
| p3 Ara+3 | 1,228 | 0 | 447 | 2,425 | 2,405 | 0.9918 | 0.0011 | major, major |
| p6 Ara+6 | 1,599 | 626 | 776 | 3,182 | 3,155 | 0.9915 | 0.0000 | **minor (1050000, m = 0.9987)**, major |
| m1 Ara-1 | 267 | 725 | 459 | 534 | 532 | 0.9963 | 0.0000 | major, major |
| m2 Ara-2 | 94 | 850 | 929 | 174 | 168 | 0.9655 | 0.0032 | major, **minor (1050100, m = 0.9763)** |
| m3 Ara-3 | 514 | 0 | 0 | 980 | 968 | 0.9878 | n/a | unstructured |
| m4 Ara-4 | 872 | 259 | 325 | 1,715 | 1,680 | 0.9796 | 0.0062 | major, major |
| five non-mutators (p2, p4, p5, m5, m6) | | | | 315 | 311 | 0.9873 | | |

Nine populations are structured and three are unstructured (p2, p4, m3). That matches C6 + C7: three populations with a minor clone and six with two major clones.

### Discrimination (T-D), minor clones (as printed)

| Clone | x (MAJ50 present) | y (WP50 present) | eligible | implied_add (x * MAJ50) |
|---|---|---|---|---|
| m6:1050100 | 0.0385 (2 of 52) | 1.0000 (26 of 26) | yes | 2.0 |
| p6:1050000 | 0.0000 (0 of 624) | 0.9924 (1,575 of 1,587) | yes | 0.0 |
| m2:1050100 | 0.0118 (10 of 848) | 0.9506 (77 of 81) | yes | 10.0 |

D-axis **hi**: every x <= 0.10 and every y >= 0.90. Day's C6 figures: 3%, 0% and 1%. I derived the counts in parentheses from x*xN and y*yN *(post hoc)*. The implied_add total of about 12 mutations is printed for information only, because no population is D-lo; it is 0.2% of 5,496 *(post hoc)*.

### Non-confirmations (primary; classes are the audit's construction of C5)

| | shallow (DP < 10) | borderline (DP >= 10, 0.25 <= f < 0.5) | genuine (DP >= 10, f < 0.25) | total |
|---|---|---|---|---|
| Audit U1-K1 | 80 (70.2%) | 22 (19.3%) | 12 (10.5%) | 114 |
| Day (C5) | 67 (71%) | 15 (16%) | 12 | 94 |

### Bands (as printed)

`BANDS: fidelity F-C; external A (P r=0.9879, D hi); reading-dependent False`. The external band is A under all 8 readings (`band_by_reading`).

## What F-C means

- **F-A failed.** The primary reading (U1-K1) gives N = 9,427 and confirmed = 9,313, not 4,119 and 4,025. Its N is 2.29 times Day's. Its rate, 0.9879, is 1.07 pp above his 0.9772.
- **F-B failed.** No reading in the 8-reading grid has N within 5% of 4,119.
  - The closest N comes from U2-K10 (4,698, +14.1%) and U2-K5 (4,701, +14.1%). Neither is within 1 pp on rate (+1.6 and +1.5 pp).
  - Rate alone is matched within 1 pp by U2-K1 (0.9783, +0.11 pp) and U1-K0 (0.9725, -0.46 pp). Their N is still off by +15.3% and +132.5%.
  - **No reading reproduces Day's pair (4,025, 4,119).** F-C is driven by the count N. The rate does not drive it.
- **Day's per-population source is not held.** p.4 points to a "Clone Validation sheet of the accompanying workbook". The held workbook (`zenodo-23105291-f2.xlsx`) has no such sheet; its sheets are Summary, 12 population tabs, Definitions & Methods and Throughput (docstring s0). Day's clone-calling rule (depth floor, unit of "case", the 0.5 rule) is therefore reconstructed, not read. A later file version of record 23105291 may hold the sheet. Fetching it is an outward action and the owner's call.
- **Post hoc, descriptive.** Day's N = 4,119 is 86% of the 4,788 `WP50` mutations and 87% of the 4,749 checkable at U2-K1. A mutation-level unit with a stricter "checkable" rule, or a different 50,000 cut, could reproduce it. None was registered and none was run.
- **Fix pass (DS-1): that guess is not borne out; a status subset is.** A per-mutation unit at DP >= 1 with the 669 Ara+1/Ara+3 promotions left out gives N = 4,119 exactly and 4,027 confirmed against Day's 4,025 *(post hoc, reviewer, PH-1)*. The cut and stricter-floor candidates do not reach 4,119. See "Post hoc: Day's unit" below. The registered F-C stands, because the registered grid had no status dimension.

## Post hoc (fix pass; reviewer's computations PH-1 to PH-4; move nothing)

### Day's unit reproduces (DS-1, PH-1)

Unit U2 (per mutation) at floor K1 (DP >= 1), on `WP50` minus Day's status "fixed whole-pop (major branch, counted from minor extinction)", i.e. without the 669 Ara+1/Ara+3 promotions (4,788 - 669 = 4,119). Non-confirmed mutations are classed by their lowest-depth failing clone read with the registered DP < 10 / f 0.25 classes.

| Quantity | Post hoc PH-1 | Day C4/C5 |
|---|---|---|
| N checkable | **4,119** | 4,119 |
| confirmed | 4,027 (rate 0.97766) | 4,025 (rate 0.97718) |
| confirmed, strict f > 0.5 | 4,026 (0.97742) | 4,025 |
| non-confirmations | 92 | 94 |
| shallow / borderline / genuine | 68 / 16 / 8 | 67 / 15 / 12 |
| median DP of shallow cases | 2 | 3 |

- **Day's count reproduces per mutation, within 2 confirmed.** This favours Day: his 4,025 of 4,119 is what his own data give on his apparent unit. The split is within 1 on shallow and borderline. On genuine absences he reports 12 against 8, so that figure errs against himself by 4.
- Other candidates the reviewer tried do not reach 4,119: cut < 50,000, N 4,748; cut 45,000, N 4,478; cut 40,000, N 4,176; both clones required (U3), N 4,629-4,678.
- **The promotions are outside Day's validation and untestable by the clones (CS-3).** Their rate in the audit's run is 619/630 = 0.983 (= U2-K1 minus PH-1), so leaving them out barely moves the rate (0.9783 with them, 0.9777 without). But in Ara+1 and Ara+3 both clones are major-lineage, so presence in them cannot test the minor-lineage extinction the promotion rests on. C1 and C4 do not mention the exclusion.

### Concentration of non-confirmations (DS-3, CS-4; C5 "not concentrated in any population")

On Day's unit (PH-1: 92 non-confirmations in 4,119 cases); Poisson tail for the one population, then the chance of at least one such population among 12 (1 - (1 - P)^12):

| Pop | non-conf | cases | expected | ratio | P(X >= k) | across 12 |
|---|---|---|---|---|---|---|
| **m4 Ara-4** | **34** | 867 | 19.4 | 1.76x | **0.0016** | **0.019** |
| p1 Ara+1 | 5 | 53 | 1.18 | 4.2x | 0.0073 | 0.085 |

- **m4: C5's "not concentrated" is not borne out.** On the audit's unit 30 of m4's 35 non-confirmations are in one clone (1050000, average depth 244), which fits sub-clade structure that a two-clade model does not hold better than it fits read noise spread over both clones. The class split for m4 alone was not computed. C5 has no registered test, so this is a ledger point, not a verdict input.
- **p1: the 6.5x figure (audit's unit, swap rows included) is not significant on Day's unit** (4.2x, about 0.09 across 12 populations). Swap-corrected on the audit's unit it is 5.0x (6 of 110 against 102 of 9,427).

### Per-clone split of the primary non-confirmations (CR-3)

Of the 114 primary non-confirmations, 76 are in clone 1050000 and 38 in clone 1050100 *(post hoc, reviewer)*. The lower-depth second clone (average depth 52-243; first clone 118-244) does not concentrate them; m4 (30 vs 5) and p3 (17 vs 3) drive the first clone's excess.

### Presence was largely implied by the pooled data (CS-2, PH-4)

- 4,651 of the 4,727 `WP50` calls with a pooled read at 50,000 (98.4%) already had pooled f >= 0.9 at that time point; 61 had no pooled read.
- So the presence axis could hardly fail on real data: P lo (r < 0.80) needed clone and pool to disagree wholesale. The audit held the pooled column before registration and did not check this (see "Both / the audit's own errors").
- **The discriminating evidence is the minor-clone test (T-D) in Ara-6, Ara+6 and Ara-2**: 1,720 of 4,788 `WP50` calls (35.9%). In the six two-major populations and for every promotion, the whole-population vs major-lineage distinction rests on Good's model or Day's rule.

### DP = 0 blocks in the minor clones: an evidence sensitivity (CS-1, PH-3)

- In Ara-2 the minor clone (1050100, average depth 243) has DP = 0 at 13 of the 94 `WP50` sites (94 - 81 = 13, as printed). The major clone has f about 1.0 at depth about 220 at 12 of them. They fall in two blocks, about 557-579 kb (6 sites) and about 3,005-3,043 kb (6 sites), plus one sv at 3,898,517 with no reads in either clone.
- In Ara+6 the minor clone (1050000) has the same at 592-617 kb (8 sites) and about 2,100-2,121 kb (4 sites): 1,599 - 1,587 = 12.
- In Ara-6 the one DP = 0 site (2121303, indel; 27 - 26) is isolated, not a block.
- Zero reads over a 20-40 kb block in a clone sequenced at depth 243 look like a deletion in the minor lineage, not missing data. A mechanism (hypothesis, not tested): if the minor clade lacks a region, pooled reads there come only from major-clade cells, a major-only mutation there shows pooled f about 1, and the HMM can call it whole-population. The Ara-2 dates (wp_gen 23,500-43,000, while two clades coexist) fit it.
- As registered, D is computed at K1 in every reading ("D always at K1", s6), so the band is A under all 8. If DP = 0 counts as absent on the D-axis too (K0 floor), the arithmetic from the printed counts gives:

| Clone | x at K0 | y at K0 | D |
|---|---|---|---|
| m6:1050100 | 2/52 = 0.0385 | 26/27 = 0.963 | hi |
| p6:1050000 | 0/626 = 0 | 1,575/1,599 = 0.985 | hi |
| m2:1050100 | 10/850 = 0.0118 | **77/94 = 0.819** | **mid** |

  D is mid and the band is B for U1-K0 and U2-K0 (2 of 8); the other six stay A.
- **Lead ruling (99121b5): this is a post hoc evidence sensitivity, not a reading of a quoted statement.** Rule RD is not used to pick evidence variants (as in the F1a ruling, 8dbc76e). The field stays as registered, the sensitivity goes into the scope text verbatim (see "Proposed texts after the fix pass"), and there is no `reading-dependent:` comment. At most about 26 strict calls are touched (about 0.5% of 5,496), none in Ara-6 (DS-5).

## Predictions (every registered prediction, as printed)

| Id | Side | Prediction | Result | Number |
|---|---|---|---|---|
| D1 | Day (his terms, C4) | fidelity F-A | **miss** | primary N 9,427 / conf 9,313 vs 4,119 / 4,025 |
| D2 | Day | external band A | **hit** | r = 0.9879 (P hi), D hi |
| D3 | Day (C6, C7) | minor clones exactly in m6, p6, m2, one minor and one major each; two major clones elsewhere | **hit** | minor: m6:1050100, p6:1050000, m2:1050100; the other six structured populations have two major clones |
| D4 | Day (C6) | x within 0.03 of 3% / 0% / 1% | **hit** | 3.85% / 0.00% / 1.18% |
| D5 | Day (C5) | split within 5 of 67/15/12 | **miss** | 80/22/12 (shallow +13, borderline +7, genuine 0) |
| K1c | critics (audit's construction, B66) | fidelity F-C | **hit** | no reading within 5% on N; closest +14.1% |
| K2c | critics (audit's construction, B66) | external band B or C | **miss** | band A |
| K2c+ | critics (audit's construction, B66) | external band C | **miss** | band A; min r over readings 0.9639; max x 0.0385; min y 0.9506 |
| K3c | critics (audit's construction, B66; scope) | <= 3 D-eligible populations | **hit** | 3 of 9 structured |
| PA1 | audit | gates pass | hit | G0-G4 pass, 0 material ties |
| PA2 | audit | primary within 5% / 1 pp | **miss** | N +128.9%, rate +1.07 pp |
| PA3 | audit | F-A | **miss** | F-C |
| PA4 | audit | = D3 | hit | as D3 |
| PA5 | audit | band A, not reading-dependent | hit | A under all 8 |
| PA6 | audit | shallow >= 50% of non-confirmations | hit | 80/114 = 70.2% |
| PA7 | audit | r(U1-K10) >= r(U1-K1) | hit | 0.9964 >= 0.9879 |
| PA8 | audit | z <= 0.10 in every structured population | hit | max z 0.0062 (m4) |

Day: 3 hits, 2 misses (D1 and D5, both on his own reported figures). Audit-constructed critic predictions: 2 hits (K1c, K3c), 2 misses (K2c, K2c+). Audit: 6 hits, 2 misses (PA2, PA3).

## Proposed moves (exactly as registered, s8; the lead rules; fields move only at integration)

- **External, band A: `pending` -> `supported`.** Scope as registered: "whole-population calls fixed by 50,000 present in both 50,000 clones at rate r [0.9879]; the whole-population vs single-lineage distinction confirmed by a minor-lineage clone in the D-eligible populations only [m6, p6, m2]; in the others it rests on Good's model (C7); calls after 50,000, the 8,679, and the dating rule not tested." The verdict is not reading-dependent (band A under all 8 readings), so no `reading-dependent:` comment and no Readings table are needed.
- **Fidelity, F-C: no field move** (rule S: C1-C7 are not Statement quotes of E6). The field stays `accurate`, scoped. As registered: "scope note unchanged; fidelity ledger entry 'clone-validation figures not reproduced under 8 readings (Clone Validation sheet not held)'".
- **load_bearing (s8), reported as required:**
  - The five non-mutators have r = 311/315 = 0.9873.
  - m6 T-D: x = 0.0385 (2 of 52), y = 1.0000 (26 of 26).
  - No C band on m6, so N5 = 189 (G_f 1,587) is not flagged.

### Proposed texts after the fix pass (post hoc additions; lead rulings 99121b5; no value changes)

The registered texts above stay as registered. The lead proposed these additions for integration; the values do not change.
- **External: `supported`, scoped to the minor-clone test.** Add to the registered scope: "post hoc: presence at 50,000 was largely implied by pooled frequencies (98.4% of calls at pooled f >= 0.9 at 50,000), so the discriminating evidence is the minor-clone test in Ara-6, Ara+6 and Ara-2 (1,720 of 4,788 calls, 35.9%); the Ara+1/Ara+3 promotions are present in both major clones, but their promotion (minor extinction) is not tested by the clones; post hoc evidence sensitivity: the minor clones of Ara-2 and Ara+6 have no reads in 20-40 kb blocks (13 of 94 and 12 of 1,599 `WP50` sites), possibly deletions; counting those sites as absent gives Ara-2 y = 77/94 = 0.819 and band B in 2 of 8 readings (U1-K0, U2-K0); this is not a reading of a quoted statement, so the value stays at the registered A."
- **Fidelity: no field move; ledger line.** "Clone-validation figures (C4, C5): registered readings do not reproduce (8-reading grid, F-C; Clone Validation sheet not held); a post hoc per-mutation reading excluding promotions does, within 2 (reviewer PH-1: N 4,119 = 4,119; confirmed 4,027 vs 4,025; split 68/16/8 vs 67/15/12). The reproducing set leaves out the 669 Ara+1/Ara+3 promotions, which C1 and C4 do not mention and the clones cannot test." Favours Day on the count, with a minor scope point against.
- **Slip ledger, Day: the 2-row identity swap** (p1 651703, m3 4110239; see "Candidate slip"). R1: no count changes. Credit next to it: the clones confirm the whole-population mutation at both positions; only the label is wrong (DS-2).
- **Slip ledger or fidelity note, Day: C5 "not concentrated in any population" is not borne out for Ara-4** (34 of 92 on his unit, P = 0.0016 for the one population, about 0.02 across 12). No registered test; not a verdict input.

### Mirror moves (MA-31)

- The external moves are symmetric in strength:
  - A -> `supported`.
  - C -> `contradicted`, scoped to the failing axis, with the implied correction reported.
  - B -> `contested`.
  - A0 -> stays `pending`.
- Both scope texts name what the clones can and cannot show.
- The fidelity moves are symmetric too: neither F-A nor F-C can move the field, and each writes only a scope note or a ledger entry.
- I found no asymmetry of the MA-31 kind.
- **Fix pass (CS-5): there is one, in the registration's wording.** D lo fires on x >= 0.25 *or* y < 0.75, but the registered C scope text names only the x direction (the strict count omits whole-population fixations). A y failure is the over-count direction (whole-population calls absent from the minor clone; see the DP = 0 blocks above) and had no registered wording. It did not bite (band A). This is the audit's own registration gap, recorded for the criticality pass; no move.

### Reachability (MA-32)

- **Day's band A was reachable in the data.** It needed the clones to show what C4 and C6 report.
- **The critic bands B and C were reachable in principle.** B needed r < 0.95 (2.7 pp below Day's own 97.7%), x > 0.10 or y < 0.90; C needed r < 0.80 or x >= 0.25 or y < 0.75.
- **Reachability was shown only on fabricated data.** The selftest (s10) scored synthetic datasets with known bands A, C, A0 and B, which shows the code can reach every band. No registered pre-check showed reachability on real data for either side.
- Given Day's published 97.7%, the critic band needed his published aggregate to be wrong by more than 2.7 pp. That risk was genuine but it was one-sided in prior plausibility. Recorded here for the reviewers, not as a defect ruling.
- **Fix pass (CS-2): on real data the presence axis was close to unfailable.** 98.4% of the calls already had pooled f >= 0.9 at 50,000 *(post hoc, reviewer, PH-4)*. The audit held that column before registration and could have shown this. Only T-D could separate the sides on the whole-population vs major-lineage question.

## Candidate slip: the 2-row join swap (EXPECTED_SWAPS)

- **Where.** At p1 651703 *ybeB* and m3 4110239 *metL*, two PASS rows share position and gene: an IS150 `MOB_...` structural variant and an `indel;...`.
- **What differs.**
  - Good's sort (by position, then row tuple; `MOB_` < `indel` by byte order) puts the sv first, so the haplotype file gives state 2 to the sv and state 1 to the indel.
  - Day's workbook gives Hap state 2 and "fixed (whole population)" to the indel, and "extinct" to the sv.
- **How the test handled it.** It scored Day's set as Day lists it (the indel rows, with the indel's clone reads).
- **Classification.** This is a candidate per-mutation identity slip, 2 of 34,118 rows, for the slip ledger.
- **R1.** No count changes: one WP row each way per population, so Table 1, 5,496 and every downstream number are unchanged. It is a ledger entry, not an error, and not a verdict input.
- **Which side made the slip is not settled.** The audit's reconstruction of Good's row order rests on reading his parser as text, and Day may have joined by another key.
- **Fix pass (CR-4): settled post hoc; the slip is Day's.** Clone reads *(post hoc, reviewer, PH-2; AC/DP)*:

| Row | Clone 1050000 | Clone 1050100 |
|---|---|---|
| p1 651703 indel `+GA;-1;+G;+GG` | 0/201 | 0/148 |
| p1 651703 sv `MOB_..._IS150_-1` | 181.6/183.5 | 136/136 |
| m3 4110239 indel `-1;-2` | 0/44 | 0/68 |
| m3 4110239 sv `MOB_..._IS150_-1` | 287.8/289.8 | 267/267 |

  - Both clones carry the IS150 insertion and lack the indel, which is what Good's file order gives (state 2 to the sv, state 1, extinct, to the indel). Day's workbook gives "fixed (whole population)" to the indel and "extinct" to the sv, so his row-to-state join mislabelled the identity.
  - The 4 primary non-confirmations from these rows (p1 2, m3 2) are all in the "genuine" class (DP >= 44, f = 0), so 8 of the audit's 12 genuine absences remain after the swap. Swap-corrected primary r = 9,317/9,427 = 0.9883. Counts and bands are unchanged.
  - In Day's favour (DS-2): the whole-population call at each position is true and confirmed by both clones; only the label on the row is wrong. Under PH-1, 2 of the 92 non-confirmations on his unit are this label slip.
  - Slip ledger, Day: per-mutation identity slip, 2 of 34,118 rows; R1 immaterial.

## Who this helps

### Day side
- **External band A under all 8 registered readings, not reading-dependent.** Whole-population calls fixed by 50,000 are present in the per-cell clone genomes at 96.4-99.6% across readings (98.8% primary). Day's "98% of checkable cases" (C1) is matched in rate within 1 pp by U2-K1 (97.8%) and U1-K0 (97.3%).
- **His validation count reproduces on his apparent unit** *(post hoc, reviewer, PH-1)*. Per mutation at DP >= 1, without the Ara+1/Ara+3 promotions, N = 4,119 exactly and 4,027 confirmed against his 4,025; the split is 68/16/8 against his 67/15/12. The registered grid did not contain this reading, so the registered F-C stands, but the proposed ledger line says the figures reproduce within 2 under it. This is as prominent as the F-C call below.
- **The discrimination test holds in every population where it is possible.** Minor clones are exactly where Day said (D3). Excluded major-only sweeps are essentially absent from the minor clone: 3.8%, 0% and 1.2% against his 3/0/1% (D4). Whole-population calls are present in it: 100%, 99.2% and 95.1%.
  - This is direct evidence, independent of the pooled-frequency HMM, for the exclusion behind 5,496 < 8,679 in those three populations. The clones are not HMM inputs: `calculate_clade_hmm_wrapper.py` l.37 unpacks the clone arrays and never uses them (CR-5).
- **The load-bearing non-mutators pass.** r = 98.7% (311 of 315). Ara-6 has a clean minor clone (m = 1.00, x = 2/52, y = 26/26), and the DP = 0 sensitivity does not touch it.
- **His C7 concession is accurate.** The six other structured populations have two major-lineage clones.
- **His non-confirmation profile is close.** On the audit's unit the classes give exactly 12 genuine absences, as he reports, and a 70% shallow share against his 71%. On his unit (PH-1) they give 8 genuine, so his 12 errs against himself by 4.
- **The calls behind his identity slip are true** (DS-2). At both swap positions the clones carry the mutation that is whole-population; only the row label is wrong, and no count changes.
- **Proposed move: external `pending` -> `supported`** (scoped; see "Proposed texts after the fix pass").

### Critic side
- **Day's validation figures are not reproduced under the 8 registered readings.** 4,025 of 4,119 and the 67/15/12 split are not reached; the closest registered checkable count is 14% above his. The sheet his text cites is not in the held workbook. *Fix pass:* this is narrower than "not reproduced": a post hoc per-mutation reading excluding the promotions does reproduce them within 2 (see the Day side).
- **His reproducing set leaves out the promotions without saying so (CS-3).** The 669 Ara+1/Ara+3 promotions, the contested part of 5,496, are outside his validation. C1 and C4 ("We further validate the whole-population calls") do not mention it, and in those two populations both clones are major-lineage, so the clones cannot test the minor-lineage extinction the promotion rests on. The rate barely changes (0.9783 with them, 0.9777 without), so this is a scope point, not an error.
- **The presence test could hardly fail (CS-2).** 98.4% of the calls had pooled f >= 0.9 at 50,000, the same time point *(post hoc, reviewer, PH-4)*. The discriminating evidence is the minor-clone test in Ara-6, Ara+6 and Ara-2, which covers 35.9% of the calls; the proposed `supported` is scoped to that.
- **The discrimination test, the one that tests the 37% exclusion, is available in 3 of 9 structured populations** (K3c). In the other six, and for the 8,679, the dating rule and calls after 50,000, the distinction still rests on Good's model (C7). The registered scope of `supported` says so.
  - G_f stays rule-dependent (R4-E6-external: 824 / 1,322 / 1,587 / 523). Clone presence does not settle which rate MITTENS needs.
- **Presence is necessary, not sufficient (s2).** A major-lineage sweep would also be present in two major-lineage clones, so the presence axis cannot tell a whole-population fixation from a major-lineage one in the six populations without a minor clone.
- **The minor clones of Ara-2 and Ara+6 show no reads in 20-40 kb blocks (CS-1).** These may be deletions in the minor lineage, which could let the HMM call major-only mutations whole-population. Counting those sites as absent gives Ara-2 y = 0.819 and band B in 2 of 8 readings. By lead ruling this is an evidence sensitivity, reported in the scope text; the value stays A. At most about 26 calls (0.5% of 5,496) are touched.
- **Day's "not concentrated in any population" (C5) is not borne out for Ara-4** *(post hoc, reviewer, PH-1)*: 34 of 92 non-confirmations on his unit against 19.4 expected (P = 0.0016; about 0.02 across 12 populations). On the audit's unit 30 of m4's 35 are in one clone, which fits unmodelled sub-clade structure better than read noise. C5 has no registered test; ledger point.
  - The p1 figure printed at first (8 of 114 against 1.1% of cases, 6.5x, audit's unit) includes the 2 swap pairs: 5.0x swap-corrected, and 4.2x on Day's unit (5 of 92 against 53 of 4,119; P = 0.0073, about 0.09 across 12, not significant). m5: 4.9x on 1 case; m2: 2.9x.
- **The two-row identity swap is Day's slip** (CR-4; R1 immaterial). Day's Ara-6 "3%" is 2 of 52 = 3.85%, which rounds to 4%: a rounding slip of at most 1 pp, R1-immaterial (DS-4).

### Both / the audit's own errors
- **The audit's fidelity predictions missed.** D1, PA2 and PA3 all predicted that Day's 4,025/4,119 would reproduce under the primary reading.
  - The registered primary unit U1 (mutation, clone) pair gives 2.29 times Day's count. The mutation-level U2 readings come within 14-16%, so the primary unit was probably not Day's.
  - The external band is A under every reading, so this choice moves nothing. The primary reading stays as registered.
- **The registered grid omitted a status dimension (DS-1).** Day's figures reproduce under a per-mutation reading without the promotions, which the grid could not express. The registered F-C is therefore partly the audit's grid, not Day's figures; the write-up's first guess (stricter floor or another cut) was also wrong.
- **The audit-constructed critic predictions K2c and K2c+ missed** (B66). That is the audit's construction failing, not a critic's error: no critic has addressed Z23105291.
- **The first smoke failed G4 at p1** because the join on the final haplotype state did not anticipate same-position sv/indel pairs. The join was redesigned before registration and disclosed (s0, s9, s10). No clone read was scored before registration.
- **The non-confirmation classes are the audit's construction.** The DP < 10 / 0.25 boundaries are not Day's rule (his rule is not held), so D5's miss is partly a reconstruction gap. On his unit the same classes come within 1 on shallow and borderline (PH-1).
- **No real-data reachability pre-check was made for either side** (MA-32 remedy not met). The pooled column was held before registration and would have shown that presence could hardly fail (CS-2).
- **The registered C scope text has no wording for a y failure** (MA-31 gap, CS-5): the over-count direction, the one the DP = 0 blocks point to, had no registered text. Recorded for the criticality pass.
- **D was fixed at K1 in every reading** ("D always at K1", s6) while r used every floor; at K0 on both axes the band would be B in 2 of 8 (CS-1). The registration did not say why the two axes differ.
- **The write-up overstated two things**: "Day's validation figures are not reproduced" (now scoped to the registered grid) and a "6.5x" p1 concentration that is not significant on Day's unit; it also put p1 before m4, the population where C5 fails.

## Open
1. Fetching a later file version of Zenodo record 23105291 that may hold the "Clone Validation" sheet would let F-C be re-scored against Day's own per-population figures and rule. It is an outward action and the owner's call.
2. *Closed in the fix pass (DS-1):* per mutation at DP >= 1 without the 669 Ara+1/Ara+3 promotions gives N = 4,119 (post hoc, reviewer, PH-1).
3. *Closed in the fix pass (CR-4):* both clones carry the IS150 sv and lack the indel at p1 651703 and m3 4110239; the slip is Day's (post hoc, reviewer, PH-2).
4. *Closed in the fix pass (CR-5):* `calculate_clade_hmm_wrapper.py` l.37 unpacks `clone_times, clone_alts, clone_depths` but never uses them; the HMM inputs A and D (l.39-60) are built only from the population arrays. `clade_model.infer_hmm` is not held, but it receives only A and D.
5. *Closed in the fix pass (CR-3):* the second clone's average depth runs 52-243 (m2's 1050100 is 243), not 52-162. Of the 114 primary non-confirmations, 76 are in clone 1050000 and 38 in 1050100, so the lower-depth second clone does not concentrate them (post hoc, reviewer).
6. *New (CS-1):* whether the DP = 0 blocks in the minor clones of Ara-2 and Ara+6 are deletions, and whether pooled frequencies in those regions let the HMM call major-only mutations whole-population. Not tested.
7. *New (CS-4):* what sub-clade structure, if any, explains Ara-4's one-clone excess of non-confirmations (30 of 35 in clone 1050000). Not tested.

## Things that looked wrong (for the reviewers)
- **The registered primary reading may not be Day's unit.** Its N is 2.29 times his, while the U2 readings are within 14-16%. The band is unaffected, but PA2 and PA3 and the fidelity reading lean on it. *Fix pass:* confirmed; his unit is per mutation without the promotions (DS-1).
- **U1-K1's rate (0.9879) misses the 1 pp F-B tolerance by 0.07 pp.** N fails by far more, so the F-C call does not depend on this.
- **Mismatch between `WP50` and the minor clone's checkable count in two populations.** In m6, `WP50` = 27 but 26 were checkable in the minor clone. In m2, `WP50` = 94 but 81 were. Presumably these are DP = 0 pairs, but that is not broken out. *Fix pass:* they are DP = 0 sites; in m2 they form blocks (CS-1, PH-3).
- **p1 and p3 have `MAJ50` = 0 with `MIN50` > 0.** Their structure, and so their "major, major" clone labels, rests on minor-branch sweeps only. This is consistent with the registration but worth a look. *Fix pass (CR-6):* in those two populations Day reclassifies the major-branch fixations as whole-population ("counted from minor extinction", Q353), which leaves `MAJ50` empty by construction.
- **The registration describes the swap direction from a reading of Good's parser, not from a run of it.** If the sort key were different, the slip would be the audit's, not Day's. *Fix pass:* settled by the clone reads; the slip is Day's (CR-4); the join agrees with Good's parser (CR-1).

## Review resolution (fix pass, 2026-12-11)

Against `REVIEW-R4-E6-clone-combined.md` (9466d9e). Lead rulings in `research/checks/briefs/E6-clone-fix-pass.md` (99121b5). No new computation was run: the reviewer's PH-1 to PH-4 numbers are reported as the reviewer's, and only their arithmetic was checked here (all agree). No verdict value changes; the texts above are proposals for integration.

| Id | Severity | Resolution | What changed |
|---|---|---|---|
| CR-1 | NOTE | Accepted. | Noted in "Things that looked wrong" (join agrees with Good's parser). |
| CR-2 | NOTE | Accepted. | None; the registered moves stand, with the scope and ledger additions from DS-1, CS-1, CS-2 and CS-3. |
| CR-3 | MINOR | Accepted. | Open 5: "52-162" -> 52-243; closed with the per-clone split 76 / 38 (post hoc, reviewer); new section "Per-clone split". |
| CR-4 | MINOR | Accepted (lead ruling 4). | "Candidate slip": clone reads table, the slip is Day's; swap-corrected r 0.9883 and p1 5.0x; 8 of 12 genuine remain; slip-ledger candidate, R1 no count change. Open 3 closed. |
| CR-5 | NOTE | Accepted. | Open 4 closed with the wrapper locator; cited in the Day side. |
| CR-6 | NOTE | Accepted. | One line in "Things that looked wrong". |
| CR-7 | NOTE | Accepted. | Day side: "matched in rate within 1 pp". |
| DS-1 | MAJOR | Accepted (lead ruling 1). | New section "Day's unit reproduces" with the PH-1 table, labelled post hoc (reviewer). F-C stands as registered. Proposed fidelity ledger line: "registered readings do not reproduce; a post hoc per-mutation reading excluding promotions does, within 2". Day-side bullet of equal prominence; critic-side "not reproduced" narrowed; "Both" records the grid's missing status dimension; Open 2 closed. |
| DS-2 | MINOR | Accepted. | Credit next to the slip entry and on the Day side (calls true, label wrong; his 12 genuine errs against himself by 4 on his unit). |
| DS-3 | MINOR | Accepted. | p1 reported on Day's unit with the test (4.2x, P 0.0073, about 0.09 across 12, not significant) and swap-corrected (5.0x); "6.5x" kept only as the first figure, qualified. |
| DS-4 | NOTE | Accepted. | Ara-6 "3%" recorded as a rounding slip of at most 1 pp, R1-immaterial; Ara-2 "1%" holds at K1 and K10. |
| DS-5 | NOTE | Accepted in part. | The size (about 26 calls, 0.5%; Ara-6 untouched) is recorded. Its RD route is not used: by lead ruling 2 the K0 D variant is an evidence sensitivity, not a reading, so the field stays as registered without RD. |
| DS-6 | NOTE | Accepted. | Each cost is recorded on the critic side (promotions, swap, sheet not held, presence implied). |
| CS-1 | MAJOR | Accepted in part (lead ruling 2). | New section "DP = 0 blocks" with the K0 D sensitivity table (m2 y 0.819, band B in 2 of 8), labelled post hoc; verbatim in the proposed scope text; mechanism in Open 6. Not accepted: a Readings table and a `reading-dependent:` comment, since RD does not pick evidence variants (as in the F1a ruling, 8dbc76e). The field stays as registered. |
| CS-2 | MAJOR | Accepted (lead ruling 3). | Proposed scope text says the discriminating evidence is the minor-clone test in Ara-6, Ara+6 and Ara-2 (35.9% of calls) and that presence was largely implied by pooled frequencies (98.4%); proposed value `supported`, scoped to that. Reachability and "Both" sections updated. |
| CS-3 | MINOR | Accepted (lead ruling 1). | Scope text: promotions present in both major clones, promotion not tested; fidelity ledger line: the reproducing set leaves them out, undisclosed in C1 and C4. |
| CS-4 | MINOR | Accepted (lead ruling 4). | m4 now leads the concentration evidence (34/92, P 0.0016, about 0.02 across 12; 30 of 35 in one clone); C5 "not concentrated" recorded as not borne out for m4, a ledger point, not a verdict input. Open 7. |
| CS-5 | NOTE | Accepted (lead ruling 4). | Recorded under "Mirror moves" and "Both" as the audit's own registration gap (no y-failure wording in the C scope text), for the criticality pass. No move. |
| CS-6 | NOTE | Accepted. | Already in the write-up (K2c, K2c+ missed; implied addition 12, 0.2%); the shallow and borderline loss Day reports is confirmed by PH-1 (84 of 4,119). |

Wrong numbers corrected: "52-162" -> 52-243 (Open 5); "matched in rate by ... U1-K0 (97.3%)" -> "within 1 pp". Superseded by post hoc evidence, original kept and qualified: "which side made the slip is not settled" (CR-4); "stricter checkable rule, or a different 50,000 cut" (DS-1); p1 "6.5x" (DS-3).
