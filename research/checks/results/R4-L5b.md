# R4 L5b (PH-2): Day's zero at weak s. Is L5's formula (~0) or L5-C1a's two-point bracket (1.4 to 25) the right expected count, and what does Day's zero then mean?

Claim C (`docs/research/claims/C-adna-zero-fixations.md`), rows R-a (s = 1e-3, Q44) and R-b (any s <= 1e-2) of its Readings table; L5-C1a's (e) is descriptive only. Statements under test (verbatim, `sources/quotes-day.md`), tagged **dialectic** as in R4-L5:
- Q53 (Z23046531 p.6, 2026-09-29): "Across 1.14 million autosomal loci and 7,000 years of European prehistory, zero alleles moved from below 50% starting frequency to regional fixation, and zero moved from below 10% to fixation, in either run."
- Q55 (blog 2026-01-14, para 5): "The observed fixation count was zero. Not a single allele in 1.2 million crossed from rare (<10% frequency) to fixed (>90% frequency) in seven thousand years."
- Q44 (blog 2026-01-19, para 5): "... s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per fixation".

The audit's own figure under test is PH-2 (R4-L5-C1a, post hoc): "Under the Day-favourable bracket, at Day's own Q44 value s = 1e-3, Day's zero-reported Z50 would carry about 1.4 to 25 expected events."

## Result in brief

*Revised in the fix pass (2026-12-11; review C-1 BLOCKER and C-2 MAJOR accepted by the lead). The registered printout is unchanged below; what changed is what it licenses.*

1. **PH-2 is not excluded by TB, because TB is not a valid bound for kept-sweep counts (review C-1).** TB bounds a single linked SNP's law without conditioning on the focal allele's future. The counts it was compared with sum over **kept** sweeps (focal x >= 0.8 at present), and that selection is positively correlated with large linked-SNP moves. Post hoc (`l5b_posthoc_fixpass.py`): in V-MC's own Wright-Fisher setting, the tails conditioned on the kept focal are 0.920 / 0.781 / 0.398 against the bound 0.819 / 0.449 / 0.165. As computed, the script prints the four PH-2 counts above TB by 506x (const1e4), 8.53e9x (Gravel), 68.4x (Gazave) and 5.14e45x (Nelson), and the 16 B10 blog brackets at s <= 3e-3 above it by 7.9e10x to 6.17e94x. Those ratios are reported, but they exclude nothing. **PH-2 ("about 1.4 to 25 expected events") returns to an open post hoc figure.** It is an audit figure that pointed toward Day; Day's own statements are unaffected (review D-4). It was computed for independent sweeps; with delta multiplied by k, the PH-2 figures are within TB at k = 3 (const1e4, Gazave), 6 (Gravel) and 9 (Nelson) (review C-6, reproduced).
2. **Mechanism (post hoc, descriptive, not a bound; review K-1).** Every bracket event at weak s comes from a whole-population jump of the linked SNP's frequency of about 0.85 to 0.95 between two sampling dates (stage D, A1, registered). The largest net change of a kept focal allele between any two dates is 0.123 (hard 1e-3), 0.193 (standing 1e-3), 0.230 (hard 3e-3) and 0.258 (standing 3e-3). This is evidence against the bracket's mechanism. It does not bound the count.
3. **Bands (as computed; bound not valid for these counts; band not established).** Every band below rests on TB.
   - Rd-S (sample statistics): s = 1e-3 CRITIC, SENSITIVE (max TB_S\* 0.8929; both Day-favourable sensitivities give MIXED); s = 3e-3 MIXED; s = 1e-2 NOT-EXCLUDED.
   - Rd-P has two readings (review C-2, rule RD, not ranked). As run (fixation at 1.0, rise 0.5): CRITIC / MIXED / MIXED. As worded in the registration and in Day's Q55 (> 90%, rise 0.4; post hoc): **MIXED (max 28.6) / MIXED / NOT-EXCLUDED**.
   - Rd-F: CRITIC / CRITIC / NOT-EXCLUDED.
   - The readings are not ranked (MA-33 is open).
4. **Predictions (registered scores, as printed; not rescored).** A1, A3, A4, A5, A6 and A7 hit; A2 and A8 miss; the Day-side and critic-side predictions both miss. A2 to A8 and both side predictions were scored on TB, so their basis failed (C-1). A7 is a hit as computed and would miss under the worded Rd-P (max 28.6 > 1e-2). Two misses were near-certain by design: A5 predicted the Day clause would miss, and A4 predicted the critic clause would miss at 1e-2 (review C-5, K-2).
5. **No verdict value moves.** R-a and R-b keep `contradicted` (scoped); the C field, C1 and C1a stay as they are. Stage 1 is **inconclusive** at every s. Stage 2 (docstring s6) is needed, and its registered validation "E <= TB_cell" is invalid for the same reason: it must be replaced (a bound valid under conditioning on the kept focal, or an explicit-simulation check without TB) before stage 2 is registered. Stage 2 is not written.
6. **Overlap (both sides).** The proxy for overlapping sweeps (weighted links per panel SNP: 18.6, 22.7, 34.9) is at or above k\* (2, 1, 1) at every s, so by the registered rule the result holds for independent sweeps only. Overlap can raise linked-SNP moves (Day side) and also brings interference between sweeps that lowers hitchhiking (critic side, review K-4).

## Files

| What | Path | md5 (checked 2026-12-11; all match `raw/l5b_ph2.host`) |
|---|---|---|
| Registration (docstring governs) | `research/checks/l5b_ph2_weak_s.py`, commit 7f56d86 (only commit touching it) | `0f801f2f11a3c1ca467a0f76936998a3` |
| Main json | `research/checks/results/raw/l5b_ph2/l5b_ph2_main.json` | `00dbb06c14165842615bcb92e2a450b7` |
| Main stdout | `research/checks/results/raw/l5b_ph2_main.out` | `721f42aefcaaf0a0885b039df51051bf` |
| Analyse stdout | `research/checks/results/raw/l5b_ph2_analysis.txt` | `48c81b7a14557f5f60b1386dfaf2421b` |
| Gate stdout | `research/checks/results/raw/l5b_ph2_gate.out` | `88fdc6ac9ab4f3f1ef9d8b7f62cd3377` |
| Host record | `research/checks/results/raw/l5b_ph2.host` (workstation, local arithmetic as registered; gate 11.5 s / 210 MB, main 19.4 s / 203 MB, analyse exit 0) | |

Outputs committed in ef316ef. The lead ran stage 1 locally.

Fix pass (post hoc, 2026-12-11): script `research/checks/l5b_posthoc_fixpass.py` (committed and pushed before the run, 6f35926; md5 `82542b6d0db9e84bae0dd64c8ad3f872`), output `research/checks/results/raw/l5b_posthoc_fixpass.json` (md5 `637299e7a9471fde7688f37e5e8451c5`). Workstation, one process, 16.3 s, 157 MB max RSS. It imports the registered script unchanged and reads its committed json; no registered output is rewritten.

**Not used:** `raw/l5b.host`, `raw/l5b_chain.sh` and `raw/l5b_smoke/` come from an earlier, **aborted** run of a different script. That was a builder re-run of L5 (`l5_adna_power.py`) under the name "l5b", marked aborted in 50344a4 as "wrong script". Nothing in this write-up comes from them.

## What was registered (summary; the docstring governs)

- **Why the two numbers differ (s2).** L5's formula and C1a's two-point bracket share sweeps, linked SNPs, panel weights, demography and sampling. They differ only in the law of a linked SNP's frequency at the three dates:
  - the formula puts every SNP at its mean;
  - the two-point law lets the whole population's SNP frequency jump by x_k |beta - p| between dates (regimes 2 and 3).
- **Object: the trajectory bound TB (s3).** For a neutral SNP linked to a focal allele, the drift per generation is at most s/8 (additive; s/4 for any dominance, sensitivity (h)), plus sub-Gaussian sampling noise. An Azuma-Hoeffding bound with Day's exact sampling gives tb per SNP. The cell total TB_cell is then built with C1a's own accounting (same sweeps, SNP count and F_DAY / n_wc). P(0) >= exp(-TB_cell) for every hitchhiking law in the model. A figure E above TB_cell is **EXCLUDED** (impossible in the model); otherwise it is ALLOWED. *(Fix pass: this is the registered claim. Review C-1, accepted: the bound is shown for the unconditioned single-link law only, and C1a's accounting sums over kept sweeps, so "EXCLUDED" is not established for these counts.)*
- **Band per s (s5)**, on TB_S\* over the 8 main cells (four demographies, gy 25, hard and standing), exhaustive and the same form for both sides:
  - CRITIC: TB_S\* <= 1 in all 8 cells.
  - NOT-EXCLUDED: TB_S\* >= 3 in all 8 cells.
  - MIXED: anything else.
- **Sensitivities.** Day-favourable: (h) mu = 1/4; (gy20) the 20-year cells. Critic-favourable: (w) the mean weight phi; (panel) one link per panel SNP. Any change of label makes the band SENSITIVE.
- **Readings of Q53 (rule RD), not ordered:**
  - Rd-S: the sample statistics Z50 / B10.
  - Rd-P: population frequency <50% (<10%) at a Neolithic date and >90% at present. *(Fix pass, review C-2: the code computes the Z50 form with a rise of 0.5, i.e. fixation at 1.0, not >90%; the B10 rise 0.8 follows the wording. Both forms are reported below. This is the audit's own registration slip.)*
  - Rd-F: focal (selected) sites only; PH-2 cannot arise under this reading.
- **Moves (s5).** Stage 1 moves no verdict value for either side.
  - CRITIC and not SENSITIVE at 1e-3 under the applicable reading: R-a keeps `contradicted` with an "excluded" comment.
  - Any other label, or SENSITIVE: the row keeps its value with "not settled ...; stage 2".
  - PH-2: if every figure is EXCLUDED, it goes under "Both / the audit's own errors". *(Fix pass: not applied; EXCLUDED is not established under C-1, lead ruling 2.)*
  - The C field, C1 and C1a do not move under any band.
- **Blindness (s7 disclosure).** Before writing the docstring, the designer read the bracket figures, D2_iw, n_wc, n_kept and V7 per demography, and estimated the order of tb by hand. **A2 to A7 are not blind.** No TB value on real inputs and no stage-D number was computed before the registration.

## Validations (REGISTERED; all PASS)

| Validation | Printed result |
|---|---|
| V-keys | PASS |
| V-rep (PH-2's four figures within 0.1%) | 1.4279 / 3.1484 / 1.6625 / 24.713 vs printed 1.428 / 3.148 / 1.663 / 24.71: PASS |
| V-MC (explicit two-class Wright-Fisher run under the drift bound, 8 points) | all 8 empirical tails below the bound; largest empirical / bound 0.248 (u0 = 0.3, z = 0.05: 0.2359 vs 0.9512): PASS |
| V-neutral (L5 neutral counts <= npanel x tb at delta = 0, 18 rows) | all L5 neutral counts 0, all bounds >= 0: PASS (weak test; see "Looked wrong" 4) |
| V-mono | PASS |
| V-copy (stage-D copy of comp_events) | hard s = 0.003 n_kept 685 ok; standing s = 0.003 n_kept 1012 ok: PASS |
| V-formula (E_L5 <= TB_cell everywhere) | PASS |

## Results (REGISTERED, lines as printed)

### Bands per s (`l5b_ph2_analysis.txt`)

```
s=0.001  Rd-S base CRITIC       sens {'h': 'MIXED', 'gy20': 'MIXED', 'w': 'CRITIC', 'panel': 'CRITIC'} -> SENSITIVE; Rd-P CRITIC; Rd-F CRITIC; S*_TB ['v66|Z50']; max TB_S* 0.8929
s=0.003  Rd-S base MIXED        sens {'h': 'MIXED', 'gy20': 'MIXED', 'w': 'MIXED', 'panel': 'MIXED'} -> robust; Rd-P MIXED; Rd-F CRITIC; S*_TB ['v66|Z50']; max TB_S* 204.5
s=0.01   Rd-S base NOT-EXCLUDED sens {'h': 'NOT-EXCLUDED', 'gy20': 'NOT-EXCLUDED', 'w': 'NOT-EXCLUDED', 'panel': 'NOT-EXCLUDED'} -> robust; Rd-P MIXED; Rd-F NOT-EXCLUDED; S*_TB ['v66|Z50']; max TB_S* 4.234e+07
```

Each band by reading (rule RD; all readings reported, none ranked). Extremes come from the recompute (post hoc, descriptive, appendix); the labels are as printed, except the Rd-P (> 90%) column and the (h) / (gy20) entries for Rd-P and Rd-F, which are post hoc (fix pass, `raw/l5b_posthoc_fixpass.json`). **Every label in this table rests on TB: bound not valid for these counts; band not established (review C-1).**

| s | Rd-S (sample statistics; governs the registered move form) | Rd-P, fixation at 1.0 (as run) | Rd-P, > 90% (as worded; post hoc) | Rd-F (focal sites only) | Readings agree? (printed) |
|---|---|---|---|---|---|
| 1e-3 | CRITIC, **SENSITIVE**. Max TB_S\* 0.8929 (Gazave hard v66). (h) MIXED, max 13.13. (gy20) MIXED, max 5.998 (const1e4_gy20 hard v66). (w) CRITIC, max 0.1821. (panel) CRITIC, max 0.01055 | CRITIC (max 0.00145); (h) CRITIC 0.0781; (gy20) CRITIC 0.0472 | **MIXED (max 28.6)**; (h) MIXED 629; (gy20) MIXED 271 | CRITIC (max 0.00206); (h) CRITIC 0.0302; (gy20) CRITIC 0.0160 | True on the three printed labels (SENSITIVE is Rd-S's); False with the > 90% Rd-P |
| 3e-3 | MIXED, robust. Max 204.5 (Gazave hard v66). Under 1 in all Gravel and Nelson cells (max 0.1034) | MIXED (max 3.669); (h) MIXED; (gy20) MIXED | MIXED (max 1.21e4) | CRITIC (max 0.290); **(h) MIXED 155; (gy20) MIXED 3.61** | False |
| 1e-2 | NOT-EXCLUDED, robust. Min 5.36e6 (Nelson standing v66); the bound is loose here | MIXED (max 5.94e7, min 0.00305, Nelson); (h) NOT-EXCLUDED; (gy20) MIXED | NOT-EXCLUDED (min 1.78e8) | NOT-EXCLUDED (min 1837); (h), (gy20) NOT-EXCLUDED | False |

Reading-dependent (rule RD, review C-2): Rd-P has two forms. The computed one (fixation at 1.0) was scored (A7 hit as run). The worded one (> 90%, Day's own Q55 threshold) gives MIXED at 1e-3, and A7 would miss under it. Neither is ranked (MA-33 open).

### PH-2 and bracket figures against TB (printed)

The labels are as printed. "EXCLUDED" here means "above TB"; TB is not a valid bound for these kept-sweep counts, so no figure is excluded by it (review C-1).

| Figure | Bracket | TB_cell | Ratio | Label (printed) |
|---|---|---|---|---|
| PH-2 const1e4 hard 1e-3 Z50 v62 | 1.428 | 0.002819 | 506 | EXCLUDED |
| PH-2 Gravel | 3.148 | 3.69e-10 | 8.53e9 | EXCLUDED |
| PH-2 Gazave | 1.663 | 0.02429 | 68.4 | EXCLUDED |
| PH-2 Nelson | 24.71 | 4.807e-45 | 5.14e45 | EXCLUDED |
| B10 blog bracket, 16 main cells, s <= 3e-3 | 9.2 to 3,619 | | min 7.9e10, max 6.17e94 | 16 of 16 EXCLUDED |
| C1a (e) R_tp vs TB_R, hard, s <= 3e-3 | | | | 21 of 24 EXCLUDED |

### Per-cell lines

Lines with a bearing on the reading are quoted verbatim from `l5b_ph2_main.out` (columns cut after TB_h and links/SNP):
- `const1e4 hard s=0.001 v66|Z50 bracket 2.513 formula 0 TB 0.2105 TB_h 3.743`: ratio 11.94.
- `Gazave hard s=0.001 v66|Z50 bracket 2.881 formula 0 TB 0.8929 TB_h 13.13`: ratio 3.226. This is the worst main cell; the v66 bracket here lies above TB by only 3.2x.
- `const1e4 hard s=0.003 v62|Z50 bracket 3.5 formula 0 TB 3.575`: ratio 0.979, **ALLOWED**.
- `Gazave hard s=0.003 v62|Z50 bracket 4.308 formula 0 TB 17.22`: ratio 0.2501, **ALLOWED**.
- `Gravel hard s=0.003 v62|Z50 bracket 6.856 TB 4.496e-05` and `Nelson hard s=0.003 v62|Z50 bracket 55.97 TB 3.293e-30`: EXCLUDED.

PH-2's second sentence ("At s = 0.003 they are 3.5 to 55.97") has its const1e4 and Gazave figures within TB and its Gravel and Nelson figures above it. With C-1, neither part is excluded.

### Overlap (printed)

```
s=0.001 Gazave hard v66|Z50 k*=2 links/SNP=18.6
s=0.003 Gazave hard v66|Z50 k*=1 links/SNP=22.7
s=0.01  Gazave hard v66|Z50 k*=1 links/SNP=34.9
```

### Stage D (reduced size, const1e4 gy 25; shares of the D2_tp hitchhiker sum by regime 1-4; printed)

| Cell | Candidate | Sum | Regime 2 + 3 share | Mean jump |
|---|---|---|---|---|
| hard 1e-3 | v62 / v66 / B10 | 0.001333 / 0.002415 / 0.1115 | 1.000 / 1.000 / 1.000 (regime 3: 0.964 / 0.932 / 1.000) | 0.909 / 0.907 / 0.882 |
| hard 3e-3 | v62 / v66 / B10 | 0.02263 / 0.03327 / 1.049 | 1.000 / 1.000 / 1.000 | 0.850 / 0.852 / 0.887 |
| standing 1e-3 | v62 / v66 / B10 | 5.782e-07 / 7.229e-06 / 0.004687 | 1.000 / 1.000 / 1.000 | 0.846 / 0.845 / 0.851 |
| standing 3e-3 | v62 / v66 / B10 | 4.081e-07 / 3.425e-06 / 0.02633 | 1.000 / 1.000 / 1.000 (regime 2: 0.194 / 0.164 / 0) | 0.947 / 0.939 / 0.849 |

The mechanism of s2 is confirmed. Every bracket event at weak s comes from regimes 2 and 3: a whole-population jump of the SNP frequency of about 0.85 to 0.95 between two sampling dates. In the bracket law, a neutral linked SNP's population frequency jumps by about 0.85 to 0.95 within at most 300 generations, while the focal allele barely moves. ~~The trajectory bound shows that the model's dynamics cannot produce that (drift per generation <= s/8 plus sampling noise).~~ *(Withdrawn in the fix pass, review C-1: the bound does not cover kept-sweep conditioning.)*

**Post hoc (fix pass; `l5b_posthoc_fixpass.py`, same stage-D seeds, key 71).** The kept focal paths in the same four D cells:

| D cell | n_kept | largest focal net change between any two dates | abs(x0 - x7) / delta7, 90th percentile | maximum | share >= 2 delta7 |
|---|---|---|---|---|---|
| hard 1e-3 | 323 | 0.123 | 1.63 | 3.29 | 5.3% |
| hard 3e-3 | 681 | 0.230 | 0.77 | 2.05 | 0.1% |
| standing 1e-3 | 452 | 0.193 | 2.27 | 5.14 | 13.7% |
| standing 3e-3 | 960 | 0.258 | 1.04 | 2.30 | 0.1% |

A linked neutral SNP's path-conditional mean change is the focal step times the linkage term, so the 0.85 to 0.95 jumps the bracket needs are three to seven times any kept focal net change. That is evidence against the bracket's mechanism (review K-1), **not a bound**. The same table shows why TB fails: in up to 13.7% of kept sweeps the focal path alone moves two or more delta7 (review C-1(b)).

## Predictions versus results (every registered prediction)

The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32).

Scores are as the script printed them and are not rescored (lead ruling). A2 to A8 and both side predictions were scored against TB, whose validity for these counts failed (review C-1), so those scores stand on a failed basis. All side predictions and A2 to A7 are criterion-only, not blind (review C-5).

| Id | Registered prediction (short) | Result | Score |
|---|---|---|---|
| **Day side** (audit's construction; not a Day quote) | TB does not exclude PH-2 (bracket <= TB_cell in >= 3 of 4 hard cells at 1e-3), and the band at 1e-3 is not CRITIC | 0 of 4 allowed (ratios 68 to 5e45). Band CRITIC, SENSITIVE | **miss** |
| **Critic side** (audit's construction) | CRITIC at every s <= 1e-2, not SENSITIVE, every bracket figure EXCLUDED | 1e-3 SENSITIVE; 3e-3 MIXED; 1e-2 NOT-EXCLUDED. 28 of 72 main-cell bracket figures ALLOWED (post hoc count), 12 of them at s <= 3e-3 | **miss** |
| A1 | Stage D: regimes 2 + 3 >= 90% of the D2_tp hitchhiker sum, Z50 v62 and B10 blog, every D cell with sum > 0 | 100% in all 8 scored | hit |
| A2 | Base band CRITIC at 1e-3 **and** at 3e-3 | CRITIC at 1e-3; MIXED at 3e-3 (max 204.5) | **miss** |
| A3 | SENSITIVE at 1e-3 via (h) or (gy20), through Z50 v66 | (h) MIXED 13.13; (gy20) MIXED 5.998; both v66 | hit |
| A4 | Base band at 1e-2 not CRITIC | NOT-EXCLUDED | hit |
| A5 | Every PH-2 figure and every B10 blog bracket at s <= 3e-3 EXCLUDED by >= 10x | Min ratios 68.4 (PH-2) and 7.9e10 (B10) | hit |
| A6 | S\*_TB = Z50 v66 in every main cell at s <= 3e-3 | v66 in all 16 | hit |
| A7 | Rd-P: TB_P <= 1e-2 in every main cell at 1e-3 | Max 0.00145 (fixation at 1.0, as run). Post hoc, under the worded > 90%: max 28.6 (review C-2) | hit (as run); would miss as worded |
| A8 | C1a (e)'s R_tp figures (hard, s <= 3e-3, S\* candidates) EXCLUDED against TB_R in every main cell | 21 of 24 EXCLUDED (all three candidates, as scored). **7 of 8 on the registered S\* set** (post hoc, review C-4). ALLOWED: const1e4 3e-3 v66 (2.624 vs 15.61), Gazave 3e-3 v62 (1.643 vs 3.789), Gazave 3e-3 v66 (2.816 vs 44.98; in the S\* set) | **miss** |

Scoring notes:
- **Day side.** The second clause reads two ways: the base label is CRITIC, and the reported band is "CRITIC, SENSITIVE". The first clause fails outright, so the miss holds under both readings.
- **Critic side.** "Every bracket figure" could mean only the A5 set (PH-2 plus B10). Under that narrower reading the third clause holds, but the first two clauses still fail, so the miss holds under both readings.
- **A8.** The script scored all three candidates (24 figures). Under the narrower reading "S\* candidates only", Gazave hard 3e-3 has S\* = v66 by C1a's own pick (R4-L5-C1a, tie-rule note: "Gazave hard 0.003 picks v66/Z50"). Its R_tp 2.816 is ALLOWED, so A8 misses under both readings (post hoc check).

## Stop: what the registration licenses (proposed moves only; the lead rules)

*Revised in the fix pass (review C-1, C-2, C-3; lead rulings).*

- **R-a (s = 1e-3).** Every band rests on TB, which is not valid for these counts, so no band is established. Proposed: keeps `contradicted` (scoped) with "not settled by stage 1 (R4 L5b: the trajectory bound is not valid for kept-sweep counts); stage 2 needed". The earlier alternative comment ("PH-2's bracket count is excluded by the trajectory bound") is **withdrawn**. For the record, as computed: Rd-S CRITIC, SENSITIVE; Rd-P(fixation) CRITIC and Rd-F CRITIC, both unchanged under (h) and (gy20) (post hoc, C-3); Rd-P(> 90%) MIXED. "Same rule" in s5 plausibly includes the sensitivities for Rd-P and Rd-F (C-3). The registered trigger is "CRITIC (not SENSITIVE)", and the readings do not agree on it, so the analyse script's conservative branch was right (C-3).
- **R-b (s <= 1e-2).** Keeps `contradicted` (scoped) with "not settled by stage 1 at s = 1e-3, 3e-3, 1e-2 (R4 L5b); stage 2 needed".
- **C external field:** no move (`contested`, R-c governs). **C1, C1a:** no move.
- **R1 materiality.** No verdict value moves, and no Day or critic figure is corrected, so R1 has nothing to score. ~~The one correction is to the audit's own PH-2 figure ... so it is an audit error and not a slip.~~ *Withdrawn (lead ruling, C-1): TB does not bound the PH-2 counts, so PH-2 is not corrected; it returns to an open post hoc figure.*
- **Stage 2.** Stage 1 leaves all three s unsettled under every reading, so docstring s6's explicit two-locus count is needed: positive controls at s = 0.05 and 0.1, and DAY / CRITIC / MIXED / CONFLICT bands with symmetric moves. **Its registered validation "E_F and E_TP <= TB_cell in every cell" is invalid** for the reason in C-1: a correct stage 2 could fail it spuriously. It must be replaced, by a bound valid under conditioning on the kept focal or by an explicit-simulation check without TB, before stage 2 is registered. Stage 2 is a separate registration and **is not written**.

## Consequences for other files (proposed only; the operator edits, one at a time)

*Revised in the fix pass (review C-1, lead ruling).*

- **R4-L5-C1a.md, PH-2 paragraph and "Who this helps / Day" bullet "PH-2 bears on L5".** Proposed dated note: "R4 L5b (2026-12-11): stage 1 is inconclusive on PH-2. The four s = 1e-3 Z50 v62 bracket counts (1.428, 3.148, 1.663, 24.71) lie above the single-link trajectory bound by 68x to 5e45x, but that bound is not valid for counts summed over kept sweeps (conditioning on the kept focal path), so they are not excluded. PH-2 stays an open post hoc figure for independent sweeps. Post hoc mechanism evidence against the bracket: its events need population jumps of 0.85 to 0.95 between dates, against kept focal net changes of at most 0.26 (R4 L5b, stage D). Stage 2 decides."
- **ROADMAP B71.** Proposed status: "open; L5b stage 1 inconclusive (bound invalid under conditioning)". Remaining work: stage 2 registration (design-check) with its validation replaced (above).

## Who this helps

*Revised in the fix pass (2026-12-11). Every TB-based statement below is "as computed; bound not valid for these counts" (review C-1).*

### Day side
- **TB does not exclude PH-2 (review C-1, accepted).** The registered argument bounds a single link's unconditioned law; the compared counts are conditioned on kept sweeps. Under that conditioning the bound fails in the model's own Wright-Fisher dynamics (post hoc: kept tails 0.920 / 0.781 / 0.398 against the bound 0.819 / 0.449 / 0.165). The "about 1.4 to 25 expected events" figure is therefore not refuted by stage 1. It stays open.
- **At Day's own s = 1e-3 the margin is thin.** The worst-cell TB_S\* is 0.893 against 1 and needs k\* = 2 independent pushes to reach 1. The const1e4 and Gazave PH-2 figures are within TB at k = 3 (TB 2.89 and 14.1; post hoc, reproduced; review C-6, lead ruling 5).
- **Under Day's own > 90% threshold, Rd-P at s = 1e-3 is MIXED (max 28.6; 629 under (h)).** The registration worded Rd-P as "> 90% at present" and computed it at fixation 1.0; the computed form gave CRITIC (review C-2 / D-1). Both forms are reported, neither ranked.
- **The bound does not certify a zero expectation at s = 1e-3 once dominance is unrestricted or generations are 20 y (A3 hit, registered).** TB_S\* reaches 13.13 ((h)) and 5.998 ((gy20)). This is support from the bound's looseness, not a count (review K-3), and with C-1 the bound itself is not established for these counts.
- **At s = 3e-3 and 1e-2 the question is open.** TB_S\* is up to 204.5 at 3e-3 and >= 5.3e6 in every cell at 1e-2. A bound is not a count: L5's formula stays at ~0.
- **Overlap (registered rule fires).** Weighted links per panel SNP (18.6 at 1e-3) exceed k\* = 2, so the result holds for independent sweeps only, the same scope R-d carries. Post hoc arithmetic (review D-3): if `rmax = 8/I0` binds, 1/8 of the links have r·I0 <= 1, about 18.6 / 8 = 2.3 tightly linked kept sweeps per panel SNP at 1e-3, at or above k\* = 2. F_DAY is Day's own rate, so under his premise the independence assumption is strained at exactly the s he cites (conditional on that branch of `rmax`).
- **Not reached (registered).** Admixture and migration can move Holocene frequencies by large amounts, a route to events this model does not have. Genotype error and capture heterogeneity are also outside it.

### Critic side
- **The bracket's mechanism does not match the model's kept paths (post hoc, review K-1).** Every bracket event at weak s needs a whole-population SNP jump of about 0.85 to 0.95 between sampling dates (stage D, A1, registered). The largest kept focal net change between any two dates is 0.123 (hard 1e-3), 0.193 (standing 1e-3) and at most 0.258 in any D cell (reproduced). A linked neutral SNP's path-conditional mean change is the focal step times the linkage term. This is a second, independent leg against reading PH-2 as a count. It is evidence, not a bound.
- **Rd-F and Rd-P(fixation) at s = 1e-3 are CRITIC as computed, with margins of about 500x, and stay CRITIC under both Day-favourable sensitivities** ((h) 0.0302 and 0.0781; (gy20) 0.0160 and 0.0472; post hoc, review C-3). As computed only: band not established (C-1).
- **In the Gravel and Nelson demographies TB is far below 1 at s <= 3e-3** (max TB_S\* 0.1034; Nelson <= 5.6e-11). Their PH-2 figures need k = 6 and 9 pushes, above the largest measured kept-path move of 5.1 delta7 (post hoc). As computed only (C-1).
- **Overlap cuts both ways (review K-4).** At F_DAY, about 17 to 19 kept sweeps per panel SNP also means strong interference between sweeps (Hill-Robertson), which lowers sweep efficacy and hitchhiking. The bracket figures were computed under the same independence, so overlap does not revive PH-2 as a count of that model.
- **L5's formula is a law of the model** and sits under TB in every cell (V-formula; a weak check, C-7).

### Both / the audit's own errors
- **The registration claimed a bound it had not shown (review C-1, BLOCKER; audit's own error).** s3 placed a single-link, unconditioned bound into an accounting conditioned on kept sweeps and called figures above it "impossible in the model". The write-up repeated that in its headline, its critic bullets, its proposed C1a note and its R1 paragraph. All are withdrawn in this fix pass. V-MC tested only the unconditioned law and could not catch it (C-7).
- **The recording of PH-2 as the audit's own error is withdrawn (lead ruling 2).** It rested on TB excluding the figures. PH-2 returns to an open post hoc figure. The review's alternative (keep the entry because PH-2 read a bracket that C1a s6 called "not a proven bound" as a count; C-1 fix 2) was not adopted by the lead.
- **Rd-P's computed threshold did not match its registered wording (review C-2; audit's own registration slip).** Rd-P was worded "> 90% at present" and computed at fixation 1.0. Both are now reported.
- **The C1a (e) sensitivity and A8.** 21 of 24 hard-cell R_tp figures at s <= 3e-3 lie above TB_R (7 of 8 on the registered S\* set; review C-4). With C-1 this excludes none of them, so the earlier statement that (e)'s sensitivity "rests mostly on excluded figures" is withdrawn.
- **Missed audit predictions: A2 and A8.** The designer's hand estimate of tb (about 5e-10 for v66) was about 18x below the computed 9.23e-9 (Gazave v66, 1e-3), which accounts for the A2 miss (review C-5).
- **Both sides' registered predictions missed, but not alike (review K-2, C-5).** Both were criterion-only and written against the designer's own audit predictions: A5 predicted the Day clause would miss, and A4 predicted the critic clause would miss at 1e-2. The critic clause's miss was near-certain by construction (CRITIC required at 1e-2, where the bound is loose). The Day clause's miss carried more information (68x to 5e45x above TB), but with C-1 that information is not a bound. The registered target, PH-2, is now open: it went neither side's way at stage 1.
- **The bound is loose at s = 1e-2** (TB up to 4.2e7), so A4 was a near-certain hit by construction.
- **A1 was a weak test.** Regime 1 and regime 4 shares are 0 by construction at these settings (s2 argued it), so A1 could fail only through a bug.
- **Validations were weak (review C-7).** V-neutral cannot fail (all L5 neutral counts are 0); V-formula cannot fail at weak s (E_L5 is 0 or < 1e-45, on L5's own subset); V-MC checks only the unconditioned law.

## Open
1. **How much C-1 moves the true counts is not computed.** The real event also needs f_tau < 0.5 with x_tau >= 0.55, which works against high LD, so the counts are probably far below TB; that is not shown.
2. **Stage 2 registration (s6)** for all three s, with its TB validation replaced (above). It is not written; it is a design-check task for the lead to scope.
3. **Which reading governs R-a's comment:** now four readings (Rd-S, Rd-P fixation, Rd-P > 90%, Rd-F); blocked on MA-33. With C-1 none is established, so the proposed comment is the same under each.
4. **The true overlap k_bar is not stored.** The proxy (links per SNP) is an upper-side stand-in (review D-3 adds a conditional lower-side figure, 2.3).
5. *(Answered in the fix pass.)* Rd-P and Rd-F under (h) and (gy20): computed post hoc (C-3; table above).

## Looked wrong (for the review to rule on)
1. **The A8 operationalisation.** The registration says "S\* candidates"; the analyse script scored all three candidates (24 figures). The miss holds under either reading (post hoc check above), but the operationalisation differs from the wording. *Ruled (C-4): 7 of 8 on the registered set; the miss holds.*
2. **The analyse script prints "Readings ... agree at each s: {0.001: True}" and also "R-a: ... not settled".** The registration says that when readings agree the label "applies". It does not say whether Rd-S's SENSITIVE qualifier travels with the agreed label. The script took the conservative branch. This changes a comment only. *Ruled (C-3): the conservative branch is correct.*
3. **Blindness of the side predictions.** The disclosure names A2 to A7 as not blind. The Day-side and critic-side predictions sit in the same section, written after the same hand estimate of tb and after reading the bracket figures. Treat them as criterion-only, not blind. *Ruled (C-5): agreed; criterion-only.*
4. **V-neutral is a weak validation.** Every L5 neutral count is exactly 0, so "0 <= bound" cannot fail. It checks code paths, not tightness. *Ruled (C-7): agreed; V-formula and V-MC are weak too.*
5. **Wording of PH-2 in the registration.** It says "Day's zero-reported Z50" for a figure computed on the panel at F_DAY. That is fine, but the s = 3e-3 sentence of PH-2 (3.5 to 55.97) was not among A5's targets, and two of its four figures are ALLOWED. The proposed C1a note above says so. *Fix pass: with C-1 none of the PH-2 figures is excluded.*
6. **Host.** `l5b_ph2.host` names the workstation (na-garage). This matches the registration's "local only" (< 500 MB, < 1 min; measured 210 MB, 19 s), and no compute rule is broken. It is recorded here so that the review can confirm it. *Review integrity: accepted as disclosed.*

## Appendix: post hoc recompute (descriptive; the analyst, 2026-12-11)

One local process, 12 MB, 0.02 s, `research/.venv/bin/python -I` on the committed json. The script was kept outside the repository (the only path allowed for this task is this file); its logic is below in full. It reproduced every printed band label at all three s, including each sensitivity and Rd-P / Rd-F, S\*_TB = v66 everywhere at s <= 3e-3, the four PH-2 ratios (506.5, 8.533e9, 68.43, 5.141e45), the B10 range (7.9e10 to 6.171e94, 16 of 16 >= 10x) and A8's 21 of 24 with the three ALLOWED cells named above. Rd-F gives the same label whether TB_F is taken at S\*_TB or as the maximum over candidates.

```python
d = json.load(open('.../l5b_ph2_main.json')); cells = d['cells']; MAIN = ['const1e4','Gravel','Gazave','Nelson']
band = lambda v: 'CRITIC' if all(x <= 1 for x in v) else 'NOT-EXCLUDED' if all(x >= 3 for x in v) else 'MIXED'
# per s: S* = argmax_cand TB in each of 8 main cells (4 demogs x hard/standing); base on TB, (h) TB_h, (w) TB_w,
# (panel) TB_panel at S*; (gy20) TB with const1e4/Gravel replaced by *_gy20; Rd-P on max_cand TB_P; Rd-F on TB_F.
# PH-2 ratio = cand['v62|Z50']['bracket'] / cand['v62|Z50']['TB'] at hard s = 1e-3; B10 likewise over 16 cells;
# A8: R_tp > TB_R for each (demog, hard, s <= 3e-3, cand).
```

### Fix-pass post hoc computations (`l5b_posthoc_fixpass.py`, 2026-12-11)

The script reproduces as code the numbers the reviewer computed outside the repo. What had been seen and what each side expected are in its docstring (committed before the run). Everything here is post hoc.

| Item | Reviewer's figure | Fix-pass figure | Agreement |
|---|---|---|---|
| C-2 Rd-P, rise 0.4, 1e-3: base / (h) | MIXED 28.6 / 629 | MIXED 28.57 / 628.6; (gy20) MIXED 270.8 | reproduced |
| C-2 Rd-P, rise 0.4, 3e-3 / 1e-2 | MIXED 1.21e4 / NOT-EXCLUDED | MIXED 1.209e4 / NOT-EXCLUDED (min 1.775e8) | reproduced |
| C-3 Rd-P(fix), 1e-3, (h) / (gy20) | 0.0781 / 0.0472 | 0.07813 / 0.04718, both CRITIC | reproduced |
| C-3 Rd-F, 1e-3, (h) / (gy20) | 0.0302 / 0.016 | 0.03025 / 0.01596, both CRITIC | reproduced |
| C-3 Rd-F, 3e-3, (h) / (gy20) | MIXED 155 / MIXED 3.61 | MIXED 154.8 / MIXED 3.611 | reproduced |
| C-3 (new) Rd-P(fix) under (h) / (gy20) | | 3e-3 MIXED / MIXED; 1e-2 NOT-EXCLUDED / MIXED | new |
| C-4 A8 on the S\* set | 7 of 8; Gazave hard 3e-3 v66 2.816 vs 44.98 ALLOWED | same | reproduced |
| C-6 k per PH-2 figure | 3 / 6 / 3 / 9; TB 2.89, 14.1 | 3 / 6 / 3 / 9; TB(k) 2.892 / 40.5 / 14.1 / 30.75 | reproduced |
| C-1(a) kept tails, 2N = 400, z = 0.1 / 0.2 / 0.3 (bound 0.819 / 0.449 / 0.165) | 0.936 / 0.815 / 0.474 | 0.920 / 0.781 / 0.398 (497 kept of 2e5; unconditioned 0.155 / 0.044 / 0.005) | **differs** by 0.016 / 0.034 / 0.076 (the last about 3.5 SE). Different seed and possibly a different kept set; every kept tail is still above the bound, so the conclusion holds |
| C-1(a) second setting (bound 0.027) | 1 | 1.000, but only 6 of 2e5 replicates kept (unconditioned 0.0002) | reproduced; weak (n = 6) |
| C-1(b) abs(x0 - x7) / delta7, p90 / max, hard and standing 1e-3 | 1.63 / 3.29; 2.27 / 5.14 | 1.626 / 3.287; 2.273 / 5.137 | reproduced |
| C-1(b) "1 to 10% of kept sweeps move 2 to 5 delta" | 1 to 10% | 5.3% (hard 1e-3), **13.7%** (standing 1e-3), 0.1% at 3e-3 | **differs** at standing 1e-3 (13.7%, above the review's range) |
| K-1 largest kept focal net change | 0.12 / 0.19 / <= 0.26 | 0.123 / 0.193 / 0.258 (hard 3e-3 0.230) | reproduced |

## Review resolution (fix pass, 2026-12-11)

Review: `REVIEW-R4-L5b-combined.md` (c83044d). Lead rulings: `briefs/L5b-fix-pass.md` (f094553). No verdict value changes; every move above is a proposal for integration. Registered scores are not rescored.

| Id | Severity | Resolution | What changed |
|---|---|---|---|
| C-1 | BLOCKER | **Accepted in full** (lead ruling). TB is shown only for an unconditioned single link; the counts are conditioned on kept sweeps. Reproduced post hoc (appendix; one difference in the conditioned tail values, same conclusion). | Every "excluded" / "impossible in the model" / "not attainable" statement for PH-2, the B10 bracket and C1a (e) withdrawn (Result in brief, What was registered note, PH-2 table note, stage D paragraph, Stop, Consequences, Who this helps). Bands kept as computed and marked "bound not valid for these counts; band not established". Stage D's mechanism kept as descriptive post hoc evidence (Result 2, stage D table). Registered scores unchanged with a note that their basis failed. PH-2 audit-error entry withdrawn; PH-2 is an open post hoc figure (lead ruling 2; the review's fix 2, to keep it as an audit error on other grounds, not adopted). Stage 2: its validation "E <= TB_cell" recorded as invalid and to be replaced before registration (lead); stage 2 not written. |
| C-2 | MAJOR | **Accepted** (lead ruling). The audit's own registration slip. | Both Rd-P forms reported (Result 3, readings table with a new column, RD note); A7 scored as run (hit), with "would miss as worded"; Critic bullet "CRITIC under all three readings" removed. |
| C-3 | MINOR | **Accepted.** | Conservative branch recorded as correct (Stop, Looked wrong 2); "No sensitivity is registered ... not SENSITIVE" replaced by the post hoc (h) / (gy20) values for Rd-P and Rd-F (readings table, Stop); Open 3 of the write-up answered. |
| C-4 | MINOR | **Accepted.** | "7 of 8 (registered set)" beside "21 of 24" in the A8 row and in "Both". |
| C-5 | MINOR | **Accepted.** | Criterion-only noted above the predictions table; A5 / A4 built-in misses and the 18x hand-estimate gap in "Both". PREREG-STATUS is the operator's file: proposed entry "L5b: A1 blind; A2 to A8 and both side predictions criterion-only". |
| C-6 | MINOR | **Accepted.** | "Independent sweeps" scope and k = 3 / 6 / 3 / 9 in Result 1, the C1a note and the Day bullets. |
| C-7 | NOTE | Accepted. | Weak validations listed in "Both". |
| C-8 | NOTE | Noted; no change (precision adequate; moot under C-1). | none |
| C-9 | NOTE | Noted. Stage 1 still moves nothing for either side; the one asymmetric comment ("excluded", critic side only) is withdrawn under C-1, so no asymmetry remains. | Stop |
| D-1 | MAJOR | **Accepted** (= C-2). | As C-2; Day bullet 3. |
| D-2 | MAJOR | **Accepted** (from C-1). | Critic bullets reworded; "the zero is expected under every hitchhiking law in the model" removed; Day bullet 2 gives the 0.893 margin and k = 3. |
| D-3 | MINOR | **Accepted.** | Day overlap bullet carries the 2.3 tightly linked kept sweeps per panel SNP, with the `rmax` conditional; Open 4. |
| D-4 | MINOR | **Accepted.** | Result 1: "an audit figure that pointed toward Day; Day's own statements are unaffected". |
| D-5 | NOTE | Noted. | A3 bullet kept, with the K-3 qualifier. |
| K-1 | MAJOR | **Accepted** (lead ruling 3: descriptive, post hoc, evidence against the mechanism, not a bound). Reproduced. | Result 2; stage D post hoc table; Critic bullet 1. |
| K-2 | MINOR | **Accepted.** | Result 4 and "Both": which misses were near-certain by design; the target's outcome stated. With C-1 the target PH-2 is open, so "went the critics' way" (scoped) is not written; it went neither way at stage 1. |
| K-3 | MINOR | **In part.** The B71 proposal uses the lead's text ("open; L5b stage 1 inconclusive (bound invalid under conditioning)"), which supersedes the review's wording. Its substance is kept. | Day A3 bullet: "support from the bound's looseness, not a count"; with C-1 the bound itself is not established. |
| K-4 | MINOR | **Accepted.** | Critic bullet "Overlap cuts both ways"; Result 6. |
| K-5 | NOTE | Accepted, scoped by C-1. | Critic bullets 2 and 3 (as computed only). |

Review's "What the evidence costs Day" and "Findings against the critic side" are reflected in the Critic and Day bullets respectively. Two of its items depend on TB being a bound ("PH-2 support for B71's Day line is gone, whether or not TB is rigorous"; "the v62 PH-2 figures stay excluded even under (h)"); under the lead's C-1 ruling the first is kept only as the mechanism argument (K-1) and the second is withdrawn.
