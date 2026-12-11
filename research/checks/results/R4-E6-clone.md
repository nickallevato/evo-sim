# R4 E6-clone: clone-genome validation of the strict whole-population calls

Check E6 (external), claim `docs/research/claims/E6-strict-vs-95-counts.md`. Target: Day's clone validation in Z23105291 p.4 (quotes C1-C7 in the registration docstring s1, located in the held text `sources/raw/day/zenodo-23105291.txt`, 2026-10-02). Gap row E6. Written 2026-12-11 by the analyst (skill `write-up-check`, brief `research/checks/briefs/E6-clone-write-up.md`, b181823).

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

### Mirror moves (MA-31)

- The external moves are symmetric in strength:
  - A -> `supported`.
  - C -> `contradicted`, scoped to the failing axis, with the implied correction reported.
  - B -> `contested`.
  - A0 -> stays `pending`.
- Both scope texts name what the clones can and cannot show.
- The fidelity moves are symmetric too: neither F-A nor F-C can move the field, and each writes only a scope note or a ledger entry.
- I found no asymmetry of the MA-31 kind.

### Reachability (MA-32)

- **Day's band A was reachable in the data.** It needed the clones to show what C4 and C6 report.
- **The critic bands B and C were reachable in principle.** B needed r < 0.95 (2.7 pp below Day's own 97.7%), x > 0.10 or y < 0.90; C needed r < 0.80 or x >= 0.25 or y < 0.75.
- **Reachability was shown only on fabricated data.** The selftest (s10) scored synthetic datasets with known bands A, C, A0 and B, which shows the code can reach every band. No registered pre-check showed reachability on real data for either side.
- Given Day's published 97.7%, the critic band needed his published aggregate to be wrong by more than 2.7 pp. That risk was genuine but it was one-sided in prior plausibility. Recorded here for the reviewers, not as a defect ruling.

## Candidate slip: the 2-row join swap (EXPECTED_SWAPS)

- **Where.** At p1 651703 *ybeB* and m3 4110239 *metL*, two PASS rows share position and gene: an IS150 `MOB_...` structural variant and an `indel;...`.
- **What differs.**
  - Good's sort (by position, then row tuple; `MOB_` < `indel` by byte order) puts the sv first, so the haplotype file gives state 2 to the sv and state 1 to the indel.
  - Day's workbook gives Hap state 2 and "fixed (whole population)" to the indel, and "extinct" to the sv.
- **How the test handled it.** It scored Day's set as Day lists it (the indel rows, with the indel's clone reads).
- **Classification.** This is a candidate per-mutation identity slip, 2 of 34,118 rows, for the slip ledger.
- **R1.** No count changes: one WP row each way per population, so Table 1, 5,496 and every downstream number are unchanged. It is a ledger entry, not an error, and not a verdict input.
- **Which side made the slip is not settled.** The audit's reconstruction of Good's row order rests on reading his parser as text, and Day may have joined by another key.

## Who this helps

### Day side
- **External band A under all 8 readings, not reading-dependent.** Whole-population calls fixed by 50,000 are present in the per-cell clone genomes at 96.4-99.6% across readings (98.8% primary). Day's "98% of checkable cases" (C1) is matched in rate by U2-K1 (97.8%) and U1-K0 (97.3%).
- **The discrimination test holds in every population where it is possible.** Minor clones are exactly where Day said (D3). Excluded major-only sweeps are essentially absent from the minor clone: 3.8%, 0% and 1.2% against his 3/0/1% (D4). Whole-population calls are present in it: 100%, 99.2% and 95.1%.
  - This is direct evidence, independent of the pooled-frequency HMM, for the exclusion behind 5,496 < 8,679 in those three populations.
- **The load-bearing non-mutators pass.** r = 98.7% (311 of 315). Ara-6 has a clean minor clone (m = 1.00, x = 2/52, y = 26/26).
- **His C7 concession is accurate.** The six other structured populations have two major-lineage clones.
- **His non-confirmation profile is close.** He reports 12 genuine absences; the audit's construction also finds exactly 12. The shallow share is 70% here against his 71%.
- **Proposed move: external `pending` -> `supported`** (scoped).

### Critic side
- **Day's validation figures are not reproduced.** 4,025 of 4,119 and the 67/15/12 split are not reached under any of 8 readings. The closest checkable count is 14% above his. The sheet his text cites as the source of the per-population figures is not in the held workbook. As stated, his figures go to the fidelity ledger.
- **The discrimination test, the one that tests the 37% exclusion, is available in 3 of 9 structured populations** (K3c). In the other six, and for the 8,679, the dating rule and calls after 50,000, the distinction still rests on Good's model (C7). The registered scope of `supported` says so.
  - G_f stays rule-dependent (R4-E6-external: 824 / 1,322 / 1,587 / 523). Clone presence does not settle which rate MITTENS needs.
- **Presence is necessary, not sufficient (s2).** A major-lineage sweep would also be present in two major-lineage clones, so the presence axis cannot tell a whole-population fixation from a major-lineage one in the six populations without a minor clone.
- **Day's "not concentrated in any population" (C5) is not clearly borne out.** *Post hoc, descriptive, from the json.* Each population's share of the 114 primary non-confirmations against its share of checked cases:
  - p1: 8 of 114 (7.0%) against 1.1% of cases (6.5x).
  - m5: 4.9x, on 1 case.
  - m2: 2.9x.
  - m4: 1.7x (35 of 114).
  - Counts are small, and C5 has no registered test.
- **Two small mismatches.** Day's Ara-6 "3%" is 2 of 52 = 3.85% here, which would round to 4%. The two-row identity swap is a candidate slip.

### Both / the audit's own errors
- **The audit's fidelity predictions missed.** D1, PA2 and PA3 all predicted that Day's 4,025/4,119 would reproduce under the primary reading.
  - The registered primary unit U1 (mutation, clone) pair gives 2.29 times Day's count. The mutation-level U2 readings come within 14-16%, so the primary unit was probably not Day's.
  - The external band is A under every reading, so this choice moves nothing. The primary reading stays as registered.
- **The audit-constructed critic predictions K2c and K2c+ missed** (B66). That is the audit's construction failing, not a critic's error: no critic has addressed Z23105291.
- **The first smoke failed G4 at p1** because the join on the final haplotype state did not anticipate same-position sv/indel pairs. The join was redesigned before registration and disclosed (s0, s9, s10). No clone read was scored before registration.
- **The non-confirmation classes are the audit's construction.** The DP < 10 / 0.25 boundaries are not Day's rule (his rule is not held), so D5's miss is partly a reconstruction gap.
- **No real-data reachability pre-check was made for either side** (MA-32 remedy not met; see above).

## Open
1. Fetching a later file version of Zenodo record 23105291 that may hold the "Clone Validation" sheet would let F-C be re-scored against Day's own per-population figures and rule. It is an outward action and the owner's call.
2. What unit and filter give N = 4,119? Candidates: mutation level with a stricter checkable rule, or a different 50,000 cut. Any test would be post hoc and labelled so.
3. Which of the two same-position rows (sv or indel) the clones carry at p1 651703 and m3 4110239. This would settle which side the identity slip belongs to; it is not computed here.
4. Whether Good's pipeline used the clone columns anywhere in calling. C1 and the parser (clones taken as times > 1e6) indicate they are separate, but the audit did not trace the HMM inputs. The independence claim in C1 is taken from the docstring's reading of the parser.
5. Whether the second clone's lower average depth (52-162 against 118-244 for the first) concentrates the shallow non-confirmations. This is not broken out in the outputs.

## Things that looked wrong (for the reviewers)
- **The registered primary reading may not be Day's unit.** Its N is 2.29 times his, while the U2 readings are within 14-16%. The band is unaffected, but PA2 and PA3 and the fidelity reading lean on it.
- **U1-K1's rate (0.9879) misses the 1 pp F-B tolerance by 0.07 pp.** N fails by far more, so the F-C call does not depend on this.
- **Mismatch between `WP50` and the minor clone's checkable count in two populations.** In m6, `WP50` = 27 but 26 were checkable in the minor clone. In m2, `WP50` = 94 but 81 were. Presumably these are DP = 0 pairs, but that is not broken out.
- **p1 and p3 have `MAJ50` = 0 with `MIN50` > 0.** Their structure, and so their "major, major" clone labels, rests on minor-branch sweeps only. This is consistent with the registration but worth a look.
- **The registration describes the swap direction from a reading of Good's parser, not from a run of it.** If the sort key were different, the slip would be the audit's, not Day's.
