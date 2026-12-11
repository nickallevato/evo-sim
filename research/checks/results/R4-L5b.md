# R4 L5b (PH-2): Day's zero at weak s. Is L5's formula (~0) or L5-C1a's two-point bracket (1.4 to 25) the right expected count, and what does Day's zero then mean?

Claim C (`docs/research/claims/C-adna-zero-fixations.md`), rows R-a (s = 1e-3, Q44) and R-b (any s <= 1e-2) of its Readings table; L5-C1a's (e) is descriptive only. Statements under test (verbatim, `sources/quotes-day.md`), tagged **dialectic** as in R4-L5:
- Q53 (Z23046531 p.6, 2026-09-29): "Across 1.14 million autosomal loci and 7,000 years of European prehistory, zero alleles moved from below 50% starting frequency to regional fixation, and zero moved from below 10% to fixation, in either run."
- Q55 (blog 2026-01-14, para 5): "The observed fixation count was zero. Not a single allele in 1.2 million crossed from rare (<10% frequency) to fixed (>90% frequency) in seven thousand years."
- Q44 (blog 2026-01-19, para 5): "... s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per fixation".

The audit's own figure under test is PH-2 (R4-L5-C1a, post hoc): "Under the Day-favourable bracket, at Day's own Q44 value s = 1e-3, Day's zero-reported Z50 would carry about 1.4 to 25 expected events."

## Result in brief

1. **PH-2 is excluded.** At hard s = 1e-3 each of PH-2's four Z50 v62 bracket counts is larger than the trajectory bound TB. TB is an upper bound on the expected count under every hitchhiking law in the model. The four counts exceed it by 506x (const1e4), 8.53e9x (Gravel), 68.4x (Gazave) and 5.14e45x (Nelson). The 16 B10 blog bracket counts at s <= 3e-3 (9.2 to 3,619) exceed it by 7.9e10x to 6.17e94x. In the model, these brackets are not attainable expected counts. Under the registration this is an audit error, and it is recorded under "Both / the audit's own errors".
2. **Bands (reading Rd-S, the sample statistics as Day's code computed them):**
   - s = 1e-3: **CRITIC, SENSITIVE**. Max TB_S\* is 0.8929. Both Day-favourable sensitivities flip the band to MIXED.
   - s = 3e-3: **MIXED** (robust).
   - s = 1e-2: **NOT-EXCLUDED** (robust).

   Rd-P is CRITIC / MIXED / MIXED and Rd-F is CRITIC / CRITIC / NOT-EXCLUDED at the three s. The three readings are not ranked (MA-33 is open).
3. **Predictions.** A1, A3, A4, A5, A6 and A7 hit. A2 and A8 miss. **The Day-side and the critic-side predictions both miss.**
4. **No verdict value moves.** R-a and R-b keep `contradicted` (scoped); the C field, C1 and C1a stay as they are. Under Rd-S, stage 1 leaves every s unsettled, so stage 2 (registered in docstring s6) is needed. It is a separate registration and has not been written.
5. **Overlap caveat (Day side).** The proxy for overlapping sweeps (weighted links per panel SNP: 18.6, 22.7, 34.9) is at or above k\* (2, 1, 1) at every s. By the registered rule, the result holds for independent sweeps only.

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

**Not used:** `raw/l5b.host`, `raw/l5b_chain.sh` and `raw/l5b_smoke/` come from an earlier, **aborted** run of a different script. That was a builder re-run of L5 (`l5_adna_power.py`) under the name "l5b", marked aborted in 50344a4 as "wrong script". Nothing in this write-up comes from them.

## What was registered (summary; the docstring governs)

- **Why the two numbers differ (s2).** L5's formula and C1a's two-point bracket share sweeps, linked SNPs, panel weights, demography and sampling. They differ only in the law of a linked SNP's frequency at the three dates:
  - the formula puts every SNP at its mean;
  - the two-point law lets the whole population's SNP frequency jump by x_k |beta - p| between dates (regimes 2 and 3).
- **Object: the trajectory bound TB (s3).** For a neutral SNP linked to a focal allele, the drift per generation is at most s/8 (additive; s/4 for any dominance, sensitivity (h)), plus sub-Gaussian sampling noise. An Azuma-Hoeffding bound with Day's exact sampling gives tb per SNP. The cell total TB_cell is then built with C1a's own accounting (same sweeps, SNP count and F_DAY / n_wc). P(0) >= exp(-TB_cell) for every hitchhiking law in the model. A figure E above TB_cell is **EXCLUDED** (impossible in the model); otherwise it is ALLOWED.
- **Band per s (s5)**, on TB_S\* over the 8 main cells (four demographies, gy 25, hard and standing), exhaustive and the same form for both sides:
  - CRITIC: TB_S\* <= 1 in all 8 cells.
  - NOT-EXCLUDED: TB_S\* >= 3 in all 8 cells.
  - MIXED: anything else.
- **Sensitivities.** Day-favourable: (h) mu = 1/4; (gy20) the 20-year cells. Critic-favourable: (w) the mean weight phi; (panel) one link per panel SNP. Any change of label makes the band SENSITIVE.
- **Readings of Q53 (rule RD), not ordered:**
  - Rd-S: the sample statistics Z50 / B10.
  - Rd-P: population frequency <50% (<10%) at a Neolithic date and >90% at present.
  - Rd-F: focal (selected) sites only; PH-2 cannot arise under this reading.
- **Moves (s5).** Stage 1 moves no verdict value for either side.
  - CRITIC and not SENSITIVE at 1e-3 under the applicable reading: R-a keeps `contradicted` with an "excluded" comment.
  - Any other label, or SENSITIVE: the row keeps its value with "not settled ...; stage 2".
  - PH-2: if every figure is EXCLUDED, it goes under "Both / the audit's own errors".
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

Each band by reading (rule RD; all readings reported, none ranked). Extremes come from the recompute (post hoc, descriptive, appendix); the labels are as printed.

| s | Rd-S (sample statistics; governs the registered move form) | Rd-P (population frequency) | Rd-F (focal sites only) | Readings agree? (printed) |
|---|---|---|---|---|
| 1e-3 | CRITIC, **SENSITIVE**. Max TB_S\* 0.8929 (Gazave hard v66). (h) MIXED, max 13.13. (gy20) MIXED, max 5.998 (const1e4_gy20 hard v66). (w) CRITIC, max 0.1821. (panel) CRITIC, max 0.01055 | CRITIC (max 0.00145) | CRITIC (max 0.00206) | True (on the label; SENSITIVE is Rd-S's) |
| 3e-3 | MIXED, robust. Max 204.5 (Gazave hard v66). Under 1 in all Gravel and Nelson cells (max 0.1034) | MIXED (max 3.669) | CRITIC (max 0.290) | False |
| 1e-2 | NOT-EXCLUDED, robust. Min 5.36e6 (Nelson standing v66); the bound is loose here | MIXED (max 5.94e7, min 0.00305, Nelson) | NOT-EXCLUDED (min 1837) | False |

### PH-2 and bracket figures against TB (printed)

| Figure | Bracket | TB_cell | Ratio | Label |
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
- `Gazave hard s=0.001 v66|Z50 bracket 2.881 formula 0 TB 0.8929 TB_h 13.13`: ratio 3.226. This is the worst main cell; the v66 bracket here is excluded by only 3.2x.
- `const1e4 hard s=0.003 v62|Z50 bracket 3.5 formula 0 TB 3.575`: ratio 0.979, **ALLOWED**.
- `Gazave hard s=0.003 v62|Z50 bracket 4.308 formula 0 TB 17.22`: ratio 0.2501, **ALLOWED**.
- `Gravel hard s=0.003 v62|Z50 bracket 6.856 TB 4.496e-05` and `Nelson hard s=0.003 v62|Z50 bracket 55.97 TB 3.293e-30`: EXCLUDED.

PH-2's second sentence ("At s = 0.003 they are 3.5 to 55.97") is therefore only partly excluded. Its const1e4 and Gazave figures are within the bound; its Gravel and Nelson figures are not.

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

The mechanism of s2 is confirmed. Every bracket event at weak s comes from regimes 2 and 3: a whole-population jump of the SNP frequency of about 0.85 to 0.95 between two sampling dates. In the bracket law, a neutral linked SNP's population frequency jumps by about 0.85 to 0.95 within at most 300 generations, while the focal allele barely moves. The trajectory bound shows that the model's dynamics cannot produce that (drift per generation <= s/8 plus sampling noise).

## Predictions versus results (every registered prediction)

| Id | Registered prediction (short) | Result | Score |
|---|---|---|---|
| **Day side** | TB does not exclude PH-2 (bracket <= TB_cell in >= 3 of 4 hard cells at 1e-3), and the band at 1e-3 is not CRITIC | 0 of 4 allowed (ratios 68 to 5e45). Band CRITIC, SENSITIVE | **miss** |
| **Critic side** | CRITIC at every s <= 1e-2, not SENSITIVE, every bracket figure EXCLUDED | 1e-3 SENSITIVE; 3e-3 MIXED; 1e-2 NOT-EXCLUDED. 28 of 72 main-cell bracket figures ALLOWED (post hoc count), 12 of them at s <= 3e-3 | **miss** |
| A1 | Stage D: regimes 2 + 3 >= 90% of the D2_tp hitchhiker sum, Z50 v62 and B10 blog, every D cell with sum > 0 | 100% in all 8 scored | hit |
| A2 | Base band CRITIC at 1e-3 **and** at 3e-3 | CRITIC at 1e-3; MIXED at 3e-3 (max 204.5) | **miss** |
| A3 | SENSITIVE at 1e-3 via (h) or (gy20), through Z50 v66 | (h) MIXED 13.13; (gy20) MIXED 5.998; both v66 | hit |
| A4 | Base band at 1e-2 not CRITIC | NOT-EXCLUDED | hit |
| A5 | Every PH-2 figure and every B10 blog bracket at s <= 3e-3 EXCLUDED by >= 10x | Min ratios 68.4 (PH-2) and 7.9e10 (B10) | hit |
| A6 | S\*_TB = Z50 v66 in every main cell at s <= 3e-3 | v66 in all 16 | hit |
| A7 | Rd-P: TB_P <= 1e-2 in every main cell at 1e-3 | Max 0.00145 | hit |
| A8 | C1a (e)'s R_tp figures (hard, s <= 3e-3, S\* candidates) EXCLUDED against TB_R in every main cell | 21 of 24 EXCLUDED. ALLOWED: const1e4 3e-3 v66 (2.624 vs 15.61), Gazave 3e-3 v62 (1.643 vs 3.789), Gazave 3e-3 v66 (2.816 vs 44.98) | **miss** |

Scoring notes:
- **Day side.** The second clause reads two ways: the base label is CRITIC, and the reported band is "CRITIC, SENSITIVE". The first clause fails outright, so the miss holds under both readings.
- **Critic side.** "Every bracket figure" could mean only the A5 set (PH-2 plus B10). Under that narrower reading the third clause holds, but the first two clauses still fail, so the miss holds under both readings.
- **A8.** The script scored all three candidates (24 figures). Under the narrower reading "S\* candidates only", Gazave hard 3e-3 has S\* = v66 by C1a's own pick (R4-L5-C1a, tie-rule note: "Gazave hard 0.003 picks v66/Z50"). Its R_tp 2.816 is ALLOWED, so A8 misses under both readings (post hoc check).

## Stop: what the registration licenses (proposed moves only; the lead rules)

- **R-a (s = 1e-3).** Under Rd-S the band is SENSITIVE, which licenses "keeps its value; not settled by the bound at s = 1e-3; stage 2 registered (R4 L5b s6)". Under Rd-P and Rd-F it is CRITIC. No sensitivity is registered for those readings, so they are not SENSITIVE by the registration, which would license instead the comment "PH-2's bracket count is excluded by the trajectory bound (R4 L5b); assumes independent sweeps, as R-d". The value is **`contradicted` (scoped) under every reading**; only the comment differs. The readings are not ranked (MA-33), so the lead picks the comment under rule RD. The analyse script printed the Rd-S form.
- **R-b (s <= 1e-2).** No reading is CRITIC at all three s. It keeps `contradicted` (scoped) with "not settled by the bound at s = 1e-3, 3e-3, 1e-2; stage 2 registered (R4 L5b s6)".
- **C external field:** no move (`contested`, R-c governs). **C1, C1a:** no move.
- **R1 materiality.** No verdict value moves, so no Day or critic figure is corrected and R1 has nothing to score. The one correction is to the audit's own PH-2 figure. That figure drops from "about 1.4 to 25 expected events" to at most 4.8e-45 to 0.024 (TB_cell at 1e-3, v62, by demography) and goes the other way across E = 1. Under R1 it would be material (> 25%, and it flips), so it is an audit error and not a slip (see "Both").
- **Stage 2.** Under Rd-S, stage 1 leaves all three s unsettled, so docstring s6's explicit two-locus count is needed: positive controls at s = 0.05 and 0.1, and DAY / CRITIC / MIXED / CONFLICT bands with symmetric moves. It is a separate registration and **is not written**. If the lead adopts Rd-P or Rd-F for R-a, stage 2 is still needed for R-b (3e-3 and 1e-2).

## Consequences for other files (proposed only; the operator edits, one at a time)

- **R4-L5-C1a.md, PH-2 paragraph and "Who this helps / Day" bullet "PH-2 bears on L5".** Add a dated note: "Superseded in part by R4 L5b (2026-12-11). The four s = 1e-3 Z50 v62 bracket counts (1.428, 3.148, 1.663, 24.71) exceed the trajectory bound, an upper bound on the expected count under every hitchhiking law in the model, by 68x to 5e45x. They are not attainable counts. 'About 1.4 to 25 expected events' is withdrawn. At s = 3e-3 the const1e4 (3.5) and Gazave (4.308) figures are within the bound; Gravel and Nelson are not. The (e) R_tp figures are excluded in 21 of 24 hard cells (descriptive; V-iw still blocks any C1a move)."
- **ROADMAP B71.** Proposed status: stage 1 done (R4 L5b). PH-2's figures are excluded, so B71's Day-side line ("a zero count at s = 1e-3 may not be the clean zero ... if the expected count is above 1") loses the PH-2 support. It survives only as "the bound does not certify ~0 under any dominance or 20-y generations (A3)". The critic-side line ("L5's near-zero ... may be too low") is unresolved at 3e-3 and 1e-2. Remaining work: stage 2 registration (design-check), unless the lead's Rd ruling settles R-a.

## Who this helps

### Day side
- **The bound does not certify a zero expectation at Day's own s once dominance is unrestricted or generations are 20 y (A3 hit, registered).** TB_S\* reaches 13.13 (Gazave hard v66, (h)) and 5.998 (const1e4_gy20 hard v66), so the band at s = 1e-3 is SENSITIVE. L5's "the zero carries no information at s <= 1e-2" is not shown by this bound under those Day-favourable inputs.
- **At s = 3e-3 and 1e-2 the bound leaves room for an informative zero.** TB_S\* is up to 204.5 at 3e-3 and >= 5.3e6 in every cell at 1e-2. L5's low-s band at those s is not settled by stage 1 (A2 missed). A bound is not a count: L5's formula stays at ~0 and under TB (V-formula), so this shows that the question is open, not that Day's zero is informative.
- **Overlap (registered rule fires).** Weighted links per panel SNP (18.6 at 1e-3) exceed k\* = 2, the number of simultaneous single-sweep pushes that would lift the worst cell's TB_S\* to 1. The CRITIC result at 1e-3 therefore holds for independent sweeps only. This is the same scope R-d carries. The designer's caveat: the proxy counts weighted links, not concurrent same-direction pushes, so it overstates the overlap that would matter, but no stored quantity measures the true one. Independence is assumed equally by L5, by C1a's bracket and by TB, so this route is open to Day and unmeasured.
- **Not reached (registered).** Admixture and migration can move Holocene frequencies by large amounts, a route to events this model does not have. Genotype error and capture heterogeneity are also outside it.

### Critic side
- **PH-2's "1.4 to 25 expected events" is impossible in the model (A5 hit).** The ratios are 68 to 5e45. All 16 B10 blog brackets at s <= 3e-3 are impossible by 7.9e10 to 6e94. The bracket's events need whole-population SNP jumps of about 0.85 to 0.95 between sampling dates (stage D, A1), which a linked neutral SNP cannot make under drift <= s/8 per generation.
- **At Day's Q44 value s = 1e-3 the base band is CRITIC under all three readings and under both critic-favourable sensitivities.** Max TB_S\* is 0.8929; Rd-P max is 0.00145 (A7) and Rd-F max 0.00206. With additive dominance and 25-y generations, the zero is expected under every hitchhiking law in the model. R-a's `contradicted` (scoped) is not weakened by PH-2.
- **In the Gravel and Nelson demographies the zero is uninformative at s <= 3e-3 under every law.** Max TB_S\* is 0.1034 (Gravel hard v66, 3e-3); Nelson stays at or below 5.6e-11.
- **L5's formula is a law of the model and sits under the bound in every cell (V-formula).**

### Both / the audit's own errors
- **PH-2 read a Day-favourable bracket as an expected count (audit error, registered consequence).** L5-C1a s6 had already called the bracket "a Day-favourable bracket, not a proven bound". The post hoc PH-2 paragraph nonetheless read its figures as counts bearing on L5. The figures were then carried into a "Who this helps / Day" bullet and into ROADMAP B71. This credits neither side: it was the audit's error, and it pointed toward Day.
- **The C1a (e) sensitivity rests mostly on excluded figures (A8, descriptive).** 21 of 24 hard-cell R_tp figures at s <= 3e-3 are impossible in the model. (e)'s UP points (rho 2.2 to 2.6) contributed to C1a's SENSITIVE label. The label moves nothing (V-iw failed), but the reasoning behind it is weaker than R4-L5-C1a states.
- **Missed audit predictions: A2 and A8.** The designer's hand estimate of tb, made before A2 to A7 (non-blind), still missed A2: at 3e-3, const1e4 and Gazave TB_S\* is 50.67 to 204.5.
- **Both sides' registered predictions missed.** The result lies between them: the bracket is impossible, and the bound only partly settles the zero.
- **The bound is loose at s = 1e-2** (TB up to 4.2e7), so NOT-EXCLUDED there says little about the true count. A4 was a near-certain hit by construction, which makes it a weak test.
- **A1 was a weak test.** Regime 1 and regime 4 shares are 0 by construction at these settings (s2 argued it), so A1 could fail only through a bug.

## Open
1. **Which reading governs R-a's comment (Rd-S SENSITIVE versus Rd-P / Rd-F CRITIC):** a lead ruling under rule RD, blocked on MA-33. The value is the same either way.
2. **Stage 2 registration (s6)** for s = 3e-3 and 1e-2 (and 1e-3 under Rd-S). It is not written; it is a design-check task for the lead to scope.
3. **Sensitivities (h) and (gy20) were not registered for Rd-P and Rd-F.** Whether Rd-P / Rd-F CRITIC at 1e-3 survives mu = 1/4 is not computed. The json holds per-SNP `tbP` under `any_h` but no cell total.
4. **The true overlap k_bar is not stored.** The proxy (links per SNP) is an upper-side stand-in.

## Looked wrong (for the review to rule on)
1. **The A8 operationalisation.** The registration says "S\* candidates"; the analyse script scored all three candidates (24 figures). The miss holds under either reading (post hoc check above), but the operationalisation differs from the wording.
2. **The analyse script prints "Readings ... agree at each s: {0.001: True}" and also "R-a: ... not settled".** The registration says that when readings agree the label "applies". It does not say whether Rd-S's SENSITIVE qualifier travels with the agreed label. The script took the conservative branch. This changes a comment only.
3. **Blindness of the side predictions.** The disclosure names A2 to A7 as not blind. The Day-side and critic-side predictions sit in the same section, written after the same hand estimate of tb and after reading the bracket figures. Treat them as criterion-only, not blind.
4. **V-neutral is a weak validation.** Every L5 neutral count is exactly 0, so "0 <= bound" cannot fail. It checks code paths, not tightness.
5. **Wording of PH-2 in the registration.** It says "Day's zero-reported Z50" for a figure computed on the panel at F_DAY. That is fine, but the s = 3e-3 sentence of PH-2 (3.5 to 55.97) was not among A5's targets, and two of its four figures are ALLOWED. The proposed C1a note above says so.
6. **Host.** `l5b_ph2.host` names the workstation (na-garage). This matches the registration's "local only" (< 500 MB, < 1 min; measured 210 MB, 19 s), and no compute rule is broken. It is recorded here so that the review can confirm it.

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
