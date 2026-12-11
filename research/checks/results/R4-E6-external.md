# R4 E6 external: strict LTEE fixation counts re-derived from Good 2017's clade-HMM calls (draft)

**Brief** `briefs/E6-regate.md` (3b3a765; D-58). Analyst, 2026-12-11. **Registered** `research/checks/e6_strict_count.py`, 208d6d4 (pushed before the main run; smoke was shape-only). **Run** local workstation (na-garage), one process, < 1 s, 63 MB; script md5 and input sha256 checks in `raw/e6_strict/e6_strict.out`; JSON in `raw/e6_strict/e6_strict.json`. Replaces the failed gate `R4-E6-external-feasibility.md` (cf577ae). Status: draft for the combined review (D-40).

## Inputs
- 9 `<pop>_haplotype_timecourse.txt` files (Ara+1, +3, +5, +6, Ara-1, -2, -4, -5, -6), fetched 2026-12-11 from github.com/benjaminhgood/LTEE-metagenomic `data_files/` (hashes in `docs/research/sources/fetch-2026-12-11-H5-E6-H8.md`, asserted at run time).
- Ara+2, Ara+4, Ara-3: the clade files exist in the repo but were not fetched. The well-mixed state files held since 2026-10-11 (copied from builder; sha256 match `raw/l6_data.sha256`) stand in for them. All three have zero clades (Table 1 within-lineage 0). The substitution is flagged and validated (V3).
- Nothing fetched was executed. The wrapper and `parse_file.py` were read as text.

## What "state 2" is (brief item 1)
`calculate_clade_hmm_wrapper.py` l.135-158 writes each haplotype file in this order: times, fmajor, fminor, six count rows (states 0, 5-8, 1, 2, 3, 4), then one decoded state path `Ls` per PASS mutation. `parse_file.py` l.974 has `clade_hmm_states = {'A':0,'E':1,'FB':2,'FM':3,'Fm':4,'PB':5,'PM':6,'Pm':7,'PB*':8}`, and l.979 has `ANCESTRAL_FIXED = FB`. **State 2 is FB:** fixed on the basal branch, so carried by both lineages. Good's own wider "fixed" set (l.986) is {FB, FM, Fm, PB*}.

## Validation (pre-registered gate; all pass)
| test | result |
|---|---|
| V0 shape (12 files) | pass |
| V1 the count rows match a recount of the state paths at every time point (12 files) | pass |
| V2 FB at final: Ara-5 / Ara-6 / Ara+5 = 9 / 27 / 14 | 9 / 27 / 14, exact |
| V3 well-mixed F at final: Ara+2 / Ara+4 = 66 / 73 | 66 / 73, exact |

Smoke observations (not scored). The 12 last sample times sum to 723,000, which is Q56's population-generations. Ara+2 has 174 mutation rows ending at 60,500, which matches Q59's PASS count and endpoint.

## Results (primary reading S2: FB at final, plus FM at final in Ara+1 and Ara+3)
| pop | S1 (FB only) | **S2** | Table 1 strict | W (within-lineage) | Table 1 within | S3 (Good's fixed set) |
|---|---|---|---|---|---|---|
| Ara+2* | 66 | 66 | 66 | 0 | 0 | 66 |
| Ara+4* | 73 | 73 | 73 | 0 | 0 | 73 |
| Ara+5 | 14 | 14 | 14 | 105 | 105 | 119 |
| Ara-5 | 9 | 9 | 9 | 173 | 173 | 182 |
| Ara-6 | 27 | 27 | 27 | 107 | 107 | 134 |
| Ara+1 | 55 | 98 | 98 | 50 | 50 | 148 |
| Ara+3 | 593 | 1,572 | 1,572 | 447 | 447 | 2,019 |
| Ara+6 | 1,601 | 1,601 | 1,601 | 1,756 | 1,756 | 3,357 |
| Ara-1 | 268 | 268 | 268 | 1,692 | 1,692 | 1,960 |
| Ara-2 | 94 | 94 | 94 | 1,816 | 1,816 | 1,910 |
| Ara-3* | 796 | 796 | 796 | 0 | 0 | 796 |
| Ara-4 | 878 | 878 | 878 | 1,020 | 1,020 | 1,898 |
| **total** | 4,474 | **5,496** | 5,496 | 7,166 | 7,166 | 12,662 |

\* well-mixed substitute. Non-mutator sum N5 = 189, which is Table 1's figure, so the 1,587 gen/fix strict G_f is reproduced. **Band A under S2** (all 12 exact). S1 is in band C (dev 0.186). Both within-lineage readings, W1 and W2, give 7,166 and match Table 1 exactly in all 12 populations. S3 = strict + within-lineage exactly.

## Predictions
| who | prediction | result |
|---|---|---|
| Day | band A under S2 | **hit** |
| Critic (audit's steelman) | band C or D under S2 | **miss** |
| Critic, descriptive | S3 ≥ 6,870 | hit (12,662) |
| PA1-PA6 (audit) | V0/V1 pass; V2/V3 exact; band A; S1 < S2 with S1 in band B/C/D; S3 ≥ 6,870; W2 within 6,449-7,883 | all hit |

## Proposed moves (the lead rules; fields move only at integration)
E6 fidelity goes from `unverifiable` to **`accurate`**. Scope: the strict and within-lineage columns of Table 1 reproduce exactly from Good 2017's published state calls. For Ara+2, Ara+4 and Ara-3 the well-mixed substitute was used. External stays **`pending`**: the naive 8,679 was not recounted, and the HMM calls themselves were not tested.

## Post hoc observation (not registered; read with `sed` from row 3 of the files)
The final minor-clade frequency is 0.004 in Ara+1 and 0.001 in Ara+3. These are the two populations where FM is added. Elsewhere it is 0.025 (Ara-2), 0.054 (Ara-5), 0.070 (Ara+6), 0.089 (Ara-6), 0.277 (Ara-4), 0.363 (Ara+5) and 0.391 (Ara-1).

## Who this helps
- **Day.** Z23105291's strict count (5,496), its within-lineage count (7,166) and the non-mutator sum (189 → 1,587 gen/fix) come exactly from the cited public data, population by population. His description of the method holds. His self-correction away from the earlier ≥95% figure (Z23003785) rests on calls that reproduce.
- **Critics.** The strict count is one definition among several that the source supports, which Z23105291's abstract itself says. Good's own fixed set gives 12,662. "State 2" alone gives 4,474 (−18.6%). The headline 5,496 depends on the author adding 1,022 major-branch mutations in Ara+1 and Ara+3 (979 of Ara+3's 1,572). The cut that makes a clade "extinct" is the author's own. Ara+1 and Ara+3 (minor clade ≤ 0.4%) are treated as extinct. Ara-2 (minor clade 2.5%) is not, and its 875 FM-final mutations stay within-lineage. G_f is therefore rule-dependent, as A2c/E6 already record.
- **Both / the audit's own errors.** The gate failed on 2026-11-26 because L6 (2026-10-11) fetched only two of the three files per population from the same repo directory. The clade-aware calls were there all along, and the gap cost about two months. The feasibility note's claim that the well-mixed F "cannot stand in" was right for clade populations. For the three zero-clade populations V3 confirms the stand-in exactly.

## Caveats for the reviewer
1. The Z23105291 text is not held, so the S2 definition is taken from the claim file's Formal statement and not from the paper.
2. Ara+2, Ara+4 and Ara-3 use well-mixed F, not clade FB. Fetching the three clade files would close this.
3. The repo commit hash was not recorded at fetch.
