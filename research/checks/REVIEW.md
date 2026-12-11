# Review Log

## 2026-10-07 — Steelman review #1 (Sonnet; both sides) of B0.4, B1, B3
Quotes came through a summarizing fetcher and must be re-verified against PDFs in R1 pass 2.

### Day's side: tests and claims the checks do not yet address
| # | Claim | Critique | Action |
|---|---|---|---|
| D1 | B1 | His real claim, quoted from 22129121: "k=μ holds only after a population has held one size for the roughly 4Nₑ generations". That claim is about size changes, which the empty/equilibrium extremes don't test. | **B1b**: equilibrium start, then bottleneck, expansion, founder event. Report per-window k/U. |
| D2 | B2 | No check exists for exp(−π²Nₑ/G) or the ceiling X. | **B2a**: exact WF Markov chain, fit the exponent. **B2b**: expected fixation count across all mutations. |
| D3 | B3 | The exchangeable Cannings model is not his target. The real argument concerns structured or non-exchangeable populations (census/Nₑ 19–46×, sexual species, Nₑ/N ~0.1). | **B3b-i…v**: overlapping generations + fluctuating N; reproductive value; source–sink; sweepstakes; linked selection. |
| D4 | F | He uses sweep time as latency and makes a separate throughput argument (LTEE 1,322 = throughput). His best version is interference or cost capping throughput. | **F2**: multi-locus sweeps with r=0 vs r>0, clonal interference. |
| D5 | A | Window arithmetic. | Full-scale lineage count (G≈252k, N=10⁴, μ=1.2e-8, L=3e9) vs ~35M SNVs; separate out the effect of counting basis in 32.3μ. |

### Critics' side: places the checks are too generous to Day, or miss cases
| # | Claim | Critique | Action |
|---|---|---|---|
| C1 | B1 | "Exact for an empty start" must be framed as a counterfactual boundary. An empty pipeline means zero heterozygosity, which contradicts observed human π. | Add a data-consistency panel (π=4Nμ vs observed; implied θ_anc). **RESULTS wording updated.** |
| C2 | B1/B4 | No two-lineage or ancestral-polymorphism accounting. | **B4a**: two-population split; d = 2μT + 2N_aμ; fixed vs polymorphic; ILS with outgroup. |
| C3 | F | The latency table distracts from throughput; F1 hasn't been run. | **F1**: Poisson arrivals × P_fix; Little's law. |
| C4 | B3 | Day himself states 1/(2N) (Hard Limits paper; blog 2026-10-01: "1/2N is the fixation probability"). | Record as an internal-contradiction ledger item (text check). Also vary N at fixed variance in the Cannings model. |
| C5 | C | No check yet on aDNA panel ascertainment. | **C1**: panel ascertained at MAF>5% today gives ~0 fixations by construction. |
| C6 | general | B1 used only 60 reps. The N=50 z=−2.75 needs an exact-chain check (E4). G has no check. | Exact chain added in B2a; G queued. |

## 2026-10-07 — Correctness review #2 (Sonnet), on B0–B3
No simulation-code bugs. Findings and their resolution:
1. **BLOCKER:** `-I` broke the `wf` import. → Each script now inserts its own directory into `sys.path`. FIXED.
2. **MAJOR:** B0.2 target was a flat 4N. → Now the diffusion value at p=1/(2N). N=50 z = −2.15 (≈ −0.8 against the exact chain). FIXED.
3. **MINOR:** the stochastic sweep-time formula should use ln(4Ns), not ln(2Ns). FIXED in all scripts and in RESULTS.
4. **MINOR:** "within 1%" was not supported. → SEs added; claim restated against the 5% tolerance. FIXED.
5. **MINOR:** B1 matches by construction, its T ≤ 100 grid points were vacuous, and the prediction's noise was ignored. → Grid points removed, caveat added, burn-in raised to 20N. Multiplicity correction: NOT DONE (noted).
6. **MINOR:** a 10N burn-in leaves about a 2% flux deficit. → Raised to 20N in B1. FIXED.
7. **MINOR:** B3 had no z-scores and was missing the α=4 row. → z and SE now printed; row added; "provisional" hedge added. FIXED.
8. **MINOR:** kimura_u is a diffusion approximation (about 0.4% gap from the exact chain). Noted; SEs cannot distinguish them at current replicate counts.

Reviewer's independent verification: an exact WF Markov chain (in session scratchpad, not committed). It confirmed `single_locus`, `diffusion_cond_fix_time` (within 0.2% for 4Ns ≥ 20), and the Cannings BetaBinomial marginal.

## 2026-10-07 — Review #3 (Sonnet, correctness + two-sided steelman) of B1b, B2a, F1
The code is correct; the numbers reproduced, including a 4-replicate rerun of B1b. All changes were to wording and framing:
- **B2a (major):** the exponent was evaluated with the wrong limit order. → Replaced with N-convergence at fixed r (reviewer's runs; a script to commit is TODO).
- **B2a (major):** conditional vs unconditional reading. → Both shown; flagged pending the verbatim quote.
- **B2a (minor):** the G=4N comparison is harsh for an "of order" claim. → Fairness note added.
- **F1 (major):** Little's law was computed, not measured. → Relabeled. Measuring in-transit counts is a TODO.
- **F1 (major):** unrealistic regime, and the serial reading needs a quote. → Caveats added.
- **B1b (major):** "credit to Day" overcredited him, since this is standard theory and wrong in sign for contractions. → Reworded.
- **B1b (major):** "standard estimate ancestral Nₑ > modern" was unsourced. → Removed; deferred to B1c.
- **B1b (major):** pairwise divergence is a different observable from fixed substitutions. → Caveat added; B4a required.
- **B1b (minor):** recovery times were eyeballed. → Marked approximate. Analytic 4ΔN cross-check column added.

## 2026-10-08 — Review #4 (R4 batch): correctness, Day-side steelman, critic-side steelman, new-checks review
Reviews: `results/REVIEW-R4-correctness.md`, `results/REVIEW-R4-steelman-day.md`, and `results/REVIEW-R4-steelman-critic.md` cover H/C2, B3b/C1, B1c/B4a and F2/A. `results/REVIEW-R4-new.md` covers H2-hard and C1b. The correctness review re-ran most non-IBM scripts in scratch. There were **no BLOCKERs**. Every MAJOR is listed below with its resolution.

### Correctness review: MAJORs
| # | Item | Resolution |
|---|---|---|
| 1 | H IBM mutation-supply confound: mutations were applied to J juveniles, which inflated M by about R/2 under soft selection. | FIXED in `wf_hc.py` (mutation rate u·K/J). H scans rerun. "Soft is worse" survives and strengthens. "Soft within 15% of hard" withdrawn. Hard M=0.1, R=2.2: 285 → 170. |
| 2 | Post-hoc tuning toward Nunney's 300 (Model 2 adjusted twice). | Labelled EXPLORATORY. The "300 appears only at…" sentences were removed from the verdict text. |
| 3 | B4a: the CSAC 14–22% was compared with θ_anc/d, producing a spurious "tension" and an invalid T = 400–440k alternative. | FIXED. The comparison now uses poly-but-diff/d (config B 22–25%). The tension and the alternative were deleted. |
| 4 | B4a: the "supported" verdict used the wrong node (HCG). | FIXED. Moved to the HCB node (1.98e5), which overshoots by ~25%. Restated as a 3-parameter fit; the Yoo μ rescaling is open. |
| 5 | B1c: "every sourced history gives an excess" holds by construction. | Reframed as the B1b telescoping identity under step histories. K is not a difference count. |
| 6 | F2/A: extrapolations were stated as simulations (1.5–172×). | Labelled EXTRAPOLATION. "Contradicted at r = 1/2" softened to "not reproduced in the tested regime". |
| 7 | `hash()` seeds were not reproducible (f2_multilocus, a_ltee_scaling). | FIXED with `zlib.crc32`. Both rerun; numbers moved within noise. |
| 8 | C6/C1: "does not rescue Day" compared against a count the model does not simulate. | Withdrawn in R4-B3b-C1.md. The 21-count was then simulated in C1b (see below). |

MINORs, all applied:
- B1c/B4a burn-in raised 10N → 20N. This explains the 1.3% bias; controls now read 1.000.
- 17.1 vs 7.7 corrected in H1/H8, and the ratio between them is 2.2× (= 1/d).
- IBM size is 200k per type.
- Day's d·s is 20–22% below the exact value; d·s matches "within 1.5%" rather than "exactly".
- The paper's 0.49 is ~2% above the exact recursion.
- The B&L r = 0.039 row label is fixed, and the direction of the B3c limit is corrected.
- RRME 1/(2N_t) is now marked as a reconstruction.
- The C1 panel denominator omits African-private mutations, so counts are a slight upper bound.
- LTEE Nₑ = 3.3e7 is marked unsourced.
- The single-s calibration conflates neutral and adaptive fixations.
- The B4a "8Ne docstring" item was a mislabel: no such remark exists.

Not done:
- CIs on T50, and N/K in the success criterion (both stated as caveats).

### Day-side steelman: main points and how they were handled
- **Day's current position is narrower than the R4 headlines.** He has retracted the cost-on-total-k argument (H1), conceded a full pipe (B1d) and dropped d (A4d). → Verdicts now say "premise withdrawn by Day" where relevant (B1c). H's residual adaptive claim is recorded as open.
- **No check tests hard selection at human parameters.** → H2-hard was added. Haldane's regime (R≈1.1, D≈20–30) is still untested, and that is now queued.
- **B1c excess is not a difference count, and the human step is the most contraction-heavy.** → Reframed accordingly. Credit is given for (T−4Nₑ)/T = 0.84 on new mutations.
- **B4a at Day's Nₑ = 1e4 gives half the observed d; the fit has 3 parameters; Yoo's μ is unrecorded.** → Recorded in B4a/B6a. The Yoo μ rescaling is queued.
- **F2 is soft-selection only, and human-scale active loci (~1e4–1e5) are untested.** → The F2/G/Gc externals are now `contested`, not `contradicted`.
- **H's "fails vs 20M" should read as a scope concession.** → H internal is now `holds` (arithmetic), with the scope noted under external. For new mutations, D≈20 gives ≈200, the same order as 300.
- **C2: d·s is exact for hazard-scale s, and "fails as stated" overreaches.** → A4/C2a internal `holds for hazard-scale s`. C2 stays `non-sequitur` only for the fitted-d inference (identifiability).
- **C1a is right in sign for the bands it addresses; C6 binning was not modelled.** → C1a internal `holds`. C1b was run.

### Critic-side steelman: main points and how they were handled
- **Several checks test arguments no critic made** (Nunney, Euler–Lotka d, ancestral Nₑ). → The balance ledger credits the audit or the literature, not the critics, for these.
- **"Soft selection removes the cost" is not reproduced.** → Recorded against the critics in H and H2. Critics are not entitled to call H refuted.
- **Hancock 38M / Nesslig20 37.8M double count.** → On an SNV basis, 19.4M = 2μT, and observed ≈ 19M + ~15M ancestral. Recorded in B5c (external `contradicted` as an SNV match) and B5e (`contested`, basis unstated).
- **Asexual saturation was predicted by the critics too.** → Credit to Day is narrowed to sublinearity and to interference under linkage (A2e, A5d).
- **KITTENS linearity is not established at 94,000×.** → A5b external remains `contested`.
- **Observed 1 and 3 completions are faster than neutral at Nₑ = 1e4.** → Recorded in C, alongside the Day-side Nₑ-sensitivity reading.

### New-checks review (REVIEW-R4-new)
- **H2-hard, MAJOR (framing):** "literal 1/300 falsified" overreached.
  - FIXED to: "10% is not a general bound; the cap is ln R / D. Haldane's regime (R≈1.1, diploid D≈20–30 → ≈1/300) is untested."
  - Ceiling regulation is noted as the critics' compensatory-fecundity premise.
- **H2-hard, MINORs:**
  - λD < ln R is partly an identity; the real test is D ≈ ln M + 1.
  - The pre-registration was edited after V1.
  - Brackets use factor-2 spacing; the R=10 prediction miss is noted.
  - All applied.
- **C1b, MAJOR:** the "massive deficit vs neutral" and "sign stands" wording was REMOVED. The verdict is "not reproducible; cannot adjudicate". The reviewer's per-site call-depth hypothesis was added, with its 1-replicate numbers labelled direction only.
- **Code:** no bug found in either script.

## 2026-10-08 — Review #5 (Sonnet): correctness + Day-side and critic-side steelman of E and G1; fact-check of the gap ledger
Files: `results/REVIEW-R4-E-{correctness,steelman-day,steelman-critic}.md`, `results/REVIEW-R4-G1-{correctness,steelman-day,steelman-critic}.md`, `docs/research/ledgers/gaps-review.md`. Each write-up ends with a "Review resolution" table that maps every item to its change.

**E**
- **Correctness:** no bugs. Every number re-derived independently (founder chain against brute force to 1e-15; second MC sampler).
- **MAJORs:**
  - The population-level "600×" rested on one threshold. It is now a threshold sweep, and the conclusion is conditional and N-dependent.
  - The E3 falsifier fired under the literal model (2.75%). This is now stated, and the mean-field formulation is described as a model choice, not an artefact.
- **Day-side:** "non-sequitur" was aimed at a step paper E explicitly leaves to future modelling. The verdict is split: E is an untested bridge, and the overreach is in E3's wording.
- **Critic-side:** keruru's 2026-08-26 chain had been missed ("none located" was wrong). "Keeps growing with N" needs family size ∝ N. E4 changes t̄, never P_fix or k.

**G1**
- **Correctness:** reproduced bit-for-bit. 14.7 is also 1474·ln 1.01, so the "mixed scales" framing was withdrawn. λ = −m·ln(1−q). The "reverse-engineered 230" wording dropped its claim about intent.
- **Steelman conflict:** the two sides disagreed on additive dilution and on the 335× reproductive excess. Post-hoc runs settled both:
  - Dilution depends on an unstated fitness convention.
  - The excess is ≈ 340× only with all 157,000 loci at p = 0.5, and ≈ 1.3× at Day's own 230-locus crop.
- Scope box added: this check does not test Day's current G_f throughput argument.
- Missing critic credits added (Nesslig20, Bowers, a Reddit commenter, KITTENS, Camestros).

**Gap ledger**
- No BLOCKERs.
- Nunney 2003 was restated to the K values actually simulated.
- Murphy 2023 was cut back to what its abstract supports.
- GAP-01 now brackets the unmeasured noncoding adaptive share instead of letting a coding-only α stand for the genome.
- Matheson 2025's own caveat was added.

**Process note:** the check scripts were uncommitted at run time, so pre-registration can't be proven from git. From now on, commit the script with its predictions before the main run.

## 2026-10-08 — Review #6 (Sonnet): correctness + Day-side and critic-side steelman of GAP-04, GAP-07, GAP-02
Files: `results/REVIEW-R4-GAPS-{correctness,steelman-day,steelman-critic}.md`. The write-up `results/R4-GAPS-04-07-02.md` ends with a "Review resolution" table. Pre-registration commit `b812741` (scripts only, before the main run), verified byte-identical by the correctness review.

- **Correctness:** 0 BLOCKER, 6 MAJOR, 11 MINOR. Every headline number reproduced independently, and the W&B equations match the PDF. The MAJORs were overreach and disclosure:
  - E_detect is an upper bound (power 1).
  - The "1.2–13.5× undercount" mixed bases.
  - The SV bp comparison with Yoo's SDRs carries no weight.
  - All 20 F2 cells were known before the predictions, so P1–P3 and P5 test formula forms, not blind outcomes.
  - "Supply-infeasible" rested on one Fig. 4 reading at s = 0.05.
  - The concurrency figure is a ceiling, not an implication.
- **Steelman conflict on GAP-04:**
  - Day-side wanted the R/4 cap (exponential DFE) carried to human scale.
  - Critic-side noted that R/2 is an asymptote that W&B's own simulations exceed, at about 3R.
  - **Resolved:** report the bracket R/4 – R/2 – simulated max. Day's 17.5–20M is 6.5–9.1× / 3.3–4.5× / 0.54–0.76 of these.
- **Day-side:** the all-fixations reading is Day's stated model (MITTENS 3.0 §4.3, §8.2), not a side reading. Both models are now shown side by side, and branch B decides between them. Critic credits are scoped to the interference leg only. Day's full 3,200–32,000 sweep range is used.
- **Critic-side:**
  - Scan candidate lists are threshold-limited, so the 722/5,110 comparison is now illustrative only.
  - CSAC 5M is resolved as a total; the first-pass fidelity flag against A3/A3x is withdrawn.
  - Missed credits added: McCarthy, Fun-Friendship4898, Nesslig20/Neukamm, Mansfield, justatest90/Wrevellyn, DarwinZDF42, KITTENS.
- **Numbers that moved:**
  - GAP-07 headline 9–21× → ~9–11× (≥ 8× on observation-consistent points).
  - GAP-02 "K_a ≥ 10⁵ in tension with scans" withdrawn.
  - The agent's own "4–16% → 4–19%" correction to gaps.md retracted (different definitions).
- **Integrated:** verdict comments on F2, A, A2e, Gc, A3, A3a, A3b, A3x and H. New Day claims A6 (sweep signatures absent) and A6a (bonobo sweep mosaic). gaps.md R4 blocks; defeaters d246–d258.

## 2026-10-09 — Review #7 (Sonnet): correctness + Day-side and critic-side steelman of H3 (H at human scale)
Files: `results/REVIEW-R4-H3-{correctness,steelman-day,steelman-critic}.md`. The write-up `results/R4-H3-human.md` ends with a "Review resolution" table (§9). Pre-registration commit `0061b28` (script only, before any main run), verified byte-identical by the correctness review. Post hoc scripts: `70d83cc` (tables, P runs) and `e48a5af` (fix pass, committed before any fix-pass run; `3688bcb` speed-only rewrite of the packet model before it produced output; `872d8b1` logistic λ50 in the table builder). Fix-pass stages L, H, M, W, X ran on na-workhorse (12 workers); hosts and md5s in `raw/h3fp.host` and `raw/h3_fx.host`.

- **Correctness:** 0 BLOCKER, 4 MAJOR, 11 MINOR.
  - M1: the 10k-generation window had been read as a lifetime rate. Stage L (100k generations) gives long-run φ_252k = 0.30 / 0.57 / 0.59 / 0.73 at R = 1.1 / 1.5 / 2 / 3 (10k window: 0.54 / 0.69 / 0.76 / 0.76). The R_min tables were rebuilt and are now higher.
  - M2: φ ≈ 1 at s = 0.003 was promoted without a long run. Stage W gives 0.69 (R = 1.1) and 0.94 (R = 2); stage X (s = 0.001) is unresolved over the long run (2Ns = 2).
  - M3: only favourable mutation supplies had been run. Stage M gives D ≈ 15 + 1/M at M ≤ 0.03 (39–163), and at M = 0.01 even R = 2 sustains only ≈ 1/430. Listed as Day-favourable.
  - M4: the hard-load extinction at K = 1000 was an artefact. At K = 4000 / 10⁴, U = 2.2 with R = 20 persists. The Day-favourable list is cut to R ≤ 9 (analytic), and the H2-hard comparison is withdrawn (its load was not heritable).
- **Day-side steelman** (7 MAJOR, 5 MINOR):
  - Day never claimed R-independence. D1 is split: **D1a "parallelism does not raise the total beyond the shared budget" held**; D1b "the budget is 10%" is a parameter (R ≈ 1.1).
  - R anchors added: Haldane 1.1 (Matheson 2025, k = 1.1), Day's s_max ≈ "twice as many descendants" (R ≈ 2), and Day's own total fertility 6–8 (R ≤ 3–4 before mortality).
  - H1 is scoped to Term 3 (Z19984826) only; Z18168236 §5.1 has its own scope reply.
  - The 17.5M–205M failure holds for any cost model and is **uninformative about A/B**.
  - The a_nc flip threshold (≈ 0.01–0.6%) is below the resolution of any α estimate, so "coding-only fits" is **undetermined**, not a critic win.
  - Hössjer's conditional is mechanically confirmed. A headline box was added.
- **Critic-side steelman** (6 MAJOR, 8 MINOR):
  - Every verdict is now conditional (hard/soft adaptive × hard/soft load). The hybrid H3 tests is the audit's construction.
  - Named but not modelled, with the direction of each: soft selection (Wallace/Nunney), absolute-fitness gain, truncation/synergistic epistasis.
  - D = 5 rows and a break-even D table were added, for Hancock's intermediate-frequency point.
  - The hard-load rows are labelled bounding cases (Keightley, PA-16/17).
  - Credits fixed: Hancock (four timestamped points), Nesslig20 → Matheson, keruru KR-09.
- **Steelman conflict on what "1/300" means:**
  - Day-side: the rate is reproduced at R = 1.1.
  - Critic-side: R = 1.1 is Haldane's assumption, so the match is circular, and it needs a soft deleterious load.
  - **Resolved:** stated as a consistency check at Haldane's chosen R, within a factor of about 1–3 of ln R/D. 10k λ50 = 0.00340 [0.00300, 0.00379]; it fails over 40k; long run ≈ 1/530–1/1,050 (s = 0.01).
- **Numbers that moved:**
  - φ(R = 1.1): 0.53 → 0.30 (long run).
  - R_min for K_a = 10⁴ (T = 252k, D = 20): ≈ 2.7 → 2.98.
  - Hard U = 2.2 at R = 20: "extinct" → persists at K ≥ 4000.
  - Finite-supply D: 6.5–22 → 6.5–163.
  - Single-locus total cost at 2Ns = 2,000: 16.8 → 15.8.
  - Term 3's 0.0296 at R = 2: sustained in 10k only.
- **Not run (with reason):** the soft-adaptive variant. In H3's model soft selection has no demographic cap by construction; the soft-selection rate-limit question stays with R4-H-C2.
- **Integrated:** verdict comments on H, H1, H2, H5, H6, H7, H8 and ROOT-M row 1; RESULTS.md H3 entry; gaps.md GAP-01 R4 block; defeaters from d259.

## 2026-10-09 — Review #8 (Sonnet): correctness + Day-side and critic-side steelman of GAP-07b (direct alignment event count)
Files: `results/REVIEW-R4-GAP07b-{correctness,steelman-day,steelman-critic}.md` (committed f8625f6). The write-up `results/R4-GAP07b-alignment.md` ends with a "Review resolution" section (§14). Pre-registration commit `3c847b8` (script and predictions P1–P8 before the main run; unchanged since, verified by the correctness review; main run started 12 s after the commit). Post hoc: `c1727f0` (first pass), `3798b92` and `fbbc580` (fix pass, each committed before it ran); fix-pass note and outputs `56b6023`. Data: UCSC hg38 vs panTro6 net/chain/axtNet and hg38 vs gorGor6 axtNet (md5s in the note); all runs local, `nice -n 19`, one process.

- **Correctness** (0 BLOCKER, 3 MAJOR, 10 MINOR). An independent re-implementation reproduced the headline exactly: 37,767,396 SNVs, 4,301,652 chain gaps, 42.1M events, 205M/21.05M = 9.74; Day's 410M is a two-lineage total and 205M its half, so the comparison is like for like.
  - M1: the post hoc symmetric indel polarization cannot see events > ~100 bp (axt records break there). Indel lineage claims are now restricted to <= 50 bp (97.4% of indel events); effect on per-lineage totals <= 0.27%.
  - M2: the §7 per-lineage figures came from the flawed pre-registered rule. Recomputed: human 20.07–20.63M, chimp 21.46–22.0M; 205M / human lineage 9.9–10.2.
  - M3: the N filter is event-level (327 Mb flagged, 40–45 Mb N), chimp-only gaps are never flagged, and a constant 80 Mb unaligned term is 41% of F3; the masked 22–24× rows are a unique-sequence bound, not "the ratio stays".
  - MINORs applied: the SNV-only omission is ~10–12%, not ~20%; the headline uses the main-run 42,102,514; every post hoc number tagged (the <2% threshold was chosen after the miss against CSAC's 35M); P6/P8 sub-predictions added. qDup overcount noted but not quantified.
- **Day-side steelman** (4 MAJOR, 6 MINOR):
  - Day's stated rationale was missing: 04-28 ¶19 (one large SV fixes "as a single low-probability event"; bp counting "is generous to the standard model") and 05-13 ¶4–6 (SNV-only and bp brackets; "the conclusion holds either way"). Added as Q97–Q103; A3x's "Day has not defended" is superseded. Tested: as a weight, 205M needs ~3,250 SNV-equivalents per event above 50 bp, against Day's own event-counting G_f.
  - hg38 vs panTro6 is not T2T, while Day's figure rests on T2T data: labelled everywhere; repeat-unit and slippage sensitivities give the Day-favourable side of the bracket (7.2–9.5).
  - "What survives for Day" box: SNV-only 17.5M is 83% of measured events and brackets the polymorphism-corrected fixed events (16.4–18.1M); the SNV-only shortfall rises on the measured count (99,100–110,400 at 1,322); the bp magnitude of non-1:1 sequence is the same order as 410M; his first-edition "40 million" was an events figure (42.1M measured).
- **Critic-side steelman** (6 MAJOR, 6 MINOR):
  - 9.7× is the lowest ratio the note's numbers support: human lineage 10.1, top-level fills 10.4, <2% 10.8, polymorphism 11.1–12.5, combined 12.3–13.4 (critic-favourable side of the bracket, all post hoc).
  - "SNV-only is a floor" contradicted the data and was removed. The 523M "Yoo-style" row counted aligned nested sequence and double-counted 2.75M SNVs (corrected to 521M; 491M without syntenic fills); the 261M row contains 59.5 Mb of centromere models.
  - The critics' independent numbers are now graded: McCarthy 22.5M +7%, Mansfield 25M +19% (per lineage assumed), Nesslig20/Hancock ~38M −10% of events; the k = μ rate route (9.7M) is ~2× low. Errors attributed on both sides: CSAC's ambiguous "5M in each species" (a total), the audit's own 22.5M upper bound (retired), A3x's 1,140 six-ape inversions (453 in the net), critic slips RF-6, MF-03, PS-01, GG-11.
- **Steelman conflict on the headline:** Day-side 7–10× (non-T2T, between-bp-and-events readings), critic-side 10–14× (lineage, fill and polymorphism corrections). **Resolved:** the pre-registered raw 9.7× stays as one point in a stated bracket of about 7–14×, each row labelled with its assumption and direction; "events are not fixations, and events are not selected" sits beside the headline.
- **Not run (with reason):** the population-frequency measurement of polymorphism (GAP-07c; new data set) and a T2T re-run (CHM13/hs1 vs mPanTro3); both queued.
- **Integrated:** verdicts A3 (holds / partial / contested), A3a (arithmetic-error / misread / **contested**, not contradicted: contradicted only as an event count; Day's weighting reading untested), A3b (holds / partial / **supported**), A3x (holds / **partial** / supported); check paragraphs on A3c and A3d; RESULTS.md GAP-07b entry; gaps.md GAP-07 R4 2026-10-09 block; quotes PS-05, RE-14, RE-15; defeaters d270–d278.

## 2026-10-09 — Corpus refresh integration (not a check; no review)
Memo `docs/research/sources/refresh-2026-10-09.md` (commit 0bd548e). Eight claim files created from items with verbatim quotes in `quotes-*.md`, four per side:
- Critic: A2i (Matev, LTEE G_f units), B2e (keruru Zenodo draft, measured N_e vs Wright's formula; `untested`, replication queued), B3i (Matev, 1/(2N_e) per copy sums to N/N_e > 1), G5 (Matev, CV falls while variance rises). Matev's arithmetic was checked: all three numeric points hold; his additive-vs-multiplicative and binomial-tail points carry no numbers and are recorded as proposals.
- Day: A2j (2nd-edition 1,400 / 1,139,000× and his 2026-10-03 adoption of 1,587), H10 (selection ceased ~1800; no parameters), B9 (drift would cause extinction "within centuries"; internal non-sequitur on his own premise, Q105), C7 ("no drift in 7000 years"; internal non-sequitur, as for C).
- Also: Q104–Q105 added (Day's 2026-09-15 comment, verified against the saved text; Q105 restates 1/(2Nₑ) after the 08-27 concession, noted in `ledgers/versions.md`); B3e gained Matev's RF-3 as a second source. Defeaters d266–d269, d274–d275.
- Not made into claims: Hilbert (EES; no model or number), Day's "Reverse-MITTENS"/new disproof (unpublished), the 1,017-per-generation book quote (book not accessible), keruru's rs35619459 non-reproduction (C1d; needs the unnamed source).

## 2026-10-09 — Review #9 (Sonnet): correctness + Day-side and critic-side steelman of C1c (Day's aDNA 21 with real call depth and ancestry replacement)
Files: `results/REVIEW-R4-C1c-{correctness,steelman-day,steelman-critic}.md` (committed e5e4b15). Write-up `results/R4-C1c.md`, "Review resolution" §10. Pre-registration `b128110` (script, depth table and P1–P8 before the main run). Post hoc, each committed before its run: `ee0b725`, `9045329`, `d2fe788` (fix pass); results `f6fdc50`, revised note `04ae7e9`. All runs local (`nice -n 19`, 4 processes).

- **Correctness** (0 BLOCKER, 2 MAJOR, 6 MINOR, 1 NIT). Independent re-parse of the AADR v62.0.p1 anno reproduced the depth table (8,808 individuals); `selftest` passed; a fresh seed reproduced the grid; a closed-form N_e → ∞ integral matched the statistic code.
  - M1: capture heterogeneity was applied to the modern bin too (82% high-coverage diploid); 95–99% of the "inflation" sat in 0–500 BP. Rerun with ancient-only heterogeneity: S21 moves x0.5–x1.7. "Strongest lever", "tracked fraction only with S21 in thousands" and the P7 outcome withdrawn or re-scored.
  - M2: the 10000+ bin was placed at 10,500 BP; its AADR dates have median 15.5 kBP. At real dates the all-bin profile distance falls 0.69 → 0.25 (R0 N_e 1e5); bins 1–10 stay unexplained.
  - MINORs applied: T1 excluded deductively; v62.0.p1 labelled; tuned European filter and 101 rescaled moderns disclosed; 4 replicates support factor-of-2 statements, not a point N_e*; post hoc gate criteria labelled.
- **Day-side steelman** (8 MAJOR, 5 MINOR): matched capture (tracked 0.72–0.74) gives S21 50 (R0 N_e 1e5) and 26 (R2 N_e 1e6), not thousands; the textbook-N_e error cell (R2, N_e 1e4, eps 1e-3) reproduces Day's eligible count and start table; "literature Holocene N_e well above 1e4" was unsourced and is removed (retrieval gap recorded); stasis is Day's stated model and is the N_e → ∞ edge (S21 ≈ 2–5); S21 / eligible is the density-robust comparison (Day 0.129%).
- **Critic-side steelman** (6 MAJOR, 6 MINOR): growth schedules (1e4 → 1e6: S21 15–35; step 1e4/1e5/1e6: 32) were left out of the summary; keruru's own downward-bias caveat (up to fivefold) was ignored; the error-rate result was the one pre-registered prediction that broke the critics' way; the 21-class events start at ≥ 95%, so the intermediate-start claim (C) is untouched; critic errors are now attributed (keruru 1e-29 vs 1e-46; ratio stated three ways).
- **Integrated:** see review #10 (C6 and C-branch verdicts set on C1c + C1d together). Holocene-N_e retrieval gap recorded in `ledgers/gaps.md`.

## 2026-10-09 — Review #10 (Sonnet): correctness + Day-side and critic-side steelman of C1d (Day's aDNA statistics on the real AADR genotypes; keruru's temporal N_e)
Files: `results/REVIEW-R4-C1d-{correctness,steelman-day,steelman-critic}.md` (committed 43cb710, 0674221). Write-up `results/R4-C1d.md`, "Review resolution" §10. Pre-registration `c0a4071` (P1–P16 before the main run). Post hoc, each committed before its run: `814f5da` (+ bug fix `982366c` before its first successful run), `d308586`, `c09b957` (fix pass: library/damage, two-period pipeline, m-grid, modern-bin variants), `5f0ba57`, `3f70039`; figure `6f43473`; results `0c696f9`, revised note `ab04785` (with quotes-day Q106–Q117). Genotypes (AADR v62.0.p1 and v66.p1 1240K, md5-verified) downloaded and processed on na-workhorse only (host and md5s in `raw/c1d.host`).

- **Correctness** (0 BLOCKER, 3 MAJOR, 10 MINOR). Independent decode confirmed TGENO layout and bit order (SLC24A5, SLC45A2, LCT), the sample (8,808), ploidy labels, the statistic on named SNPs, keruru's replication and the factor of 2.
  - M1: Day's documented two-period pipeline (Z23046531) was skipped → run in the fix pass: sample 1,377 / 683 (his 1,372 / 680), SNPs 1,143,870 (his 1,143,671), completions from MAF ≥ 10% 2 and 0 (his 1 and 3), events 63,631 vs 17,814 (3.6x).
  - M2: the regional-composition caveat on keruru was asserted → computed: 6–17% of the BA-to-Medieval F; within-region N_e (3.4k–14.6k) points away from composition.
  - M3: "no setting gives tracked 0.65–0.80" was false (m = 40 gives 0.755, m = 45 0.671; S21 still ~3.9k). P9 held on v62.
- **Day-side steelman** (4 MAJOR, 6 MINOR): no damage/library dimension → library-type test run (matched random controls): the transition excess is not specific to damage-prone libraries, so damage is not the missing piece; "scripts do not exist" → "not found in the Zenodo records searched; the promise is in Z23046531 and may mean on request" (GitHub, OSF and the blog corpus also searched, read-only); the transversion comparison was left open in both bullets and the "~900 expected" figure withdrawn; Day's wins (start table to 0.4 points; 98.8% near-fixation; transversion pre-7000 share 0.98–0.99) moved into the brief.
- **Critic-side steelman** (5 MAJOR, 4 MINOR): "transversions same order as 21" re-stated per eligible allele (0.57% vs Day 0.094%) and per site (31x autosomes, v62); "untestable" is wrong for a tested statistic; B2e scored separately for RF-12 (not established at 1e7) and RF-13 (partly supported; ≥ 6x at any census ≥ 1e5); the composition point is now computed; keruru's factor of 2 is an error (his code comments) but small and disclosed.
- **Integrated (C1c + C1d):** C6 external untestable → **contradicted** (as stated; best Day reading "underspecified"; reopens as contested if a pipeline is documented); C7 external pending → **contradicted** for "no allele-frequency movement" (drift attribution open); C unchanged (contested; C1c/C1d do not address the intermediate-start statistic; completions reproduce in kind); C5b internal pending → **holds** with a slip-ledger note (halved pseudo-haploid correction, 7–19% on the headline windows; under the X1 25%/no-flip rule this is ledgered, not an error) and external pending → **supported** (lower-bound variance N_e; replicates within 4%); B2e external pending → **contested**; comments on C1, C1a, C4, C5a (N_e near 2 excluded); B2, B2b unchanged. Defeaters d279–d286, d292–d297.

## 2026-10-09 — Review #11 (Sonnet): correctness + Day-side and critic-side steelman of D1 (sequence-space spike)
Files: `results/REVIEW-R4-D1-{correctness,steelman-day,steelman-critic}.md` (committed 43cb710). Write-up `results/R4-D1-spike.md` (first version `e70363d`), "Review resolution" at the end. Pre-registration `d72c733` (ViennaRNA 2.7.2 pinned; predictions before the main run). Post hoc: `582428a` (summarizer only), `88dda5a`, fix pass `40d9261` and `e92de84` (each committed before its run), outputs `8b4acfd`, `a4c640d`, revised note `5f82925`. RNA runs on na-workhorse; DMS (ProteinGym; URL, date and sha256 in §1) and GB1 local.

- **Correctness** (0 BLOCKER, 4 MAJOR, 10 MINOR). Shape level, neutral-network estimator (exact enumeration of 10-mers), the m → λ mapping (λ_alt = 0.48 at s = 0.01), DMS counts and GB1 maxima all reproduced independently.
  - M1: two pre-registered "would change the reading" triggers fired unacknowledged (E2 m 24–37 at L 30–50; DMS majority-destroyed 2%) → acknowledged in §0.4; "below the flip for every single-genotype definition" withdrawn for the pre-registered lenient class (λ 13.4).
  - M2: pooled counts ignore the 1/K split → withdrawn as supply; a first-passage run replaces them (median 36–80 neutral steps to a one-step route vs 0.03–0.06 available per locus).
  - M3: GB1 "strictly uphill" used an unstated 0.1 margin → margin table 0–0.3 (SNV-level maxima 67–158; reach 51–30%).
  - M4: the walk sampler under-mixed (0.55 L vs 0.73 L uniform) → reach inflated ~1.25–1.3x; m given reach unaffected.
- **Day-side steelman** (7 MAJOR, 8 MINOR): tolerance rows are Day's "neutral noise" horn, not alternatives → tagged H2; the needed-change analogue (beneficial-proxy per codon 0.21, λ 0.10) added; "Day's m ≈ 1" came from the docstring → removed; the gene pool is shared → Table C (k = 10: 0.999; k = 25: 0.074; k = 50: 4e-20 at s = 0.01); D2h scored as worded ("reduce or destroy" passes in 61%); GB1 SNV-level ruggedness shown robust to margin.
- **Critic-side steelman** (6 MAJOR, 8 MINOR): exact-structure-per-locus is Day's horn by construction → axis of readings (H1–H4) with H4 named as untested by per-requirement rows; the pre-registered P10 comparison now reported (Table B: within-gene beneficial fraction 82–1,600x G1's requirement for n ≤ 2e5, 8–16x for n = 2e7 at p = 0.02); s-sweep to 0.05 (one-codon tolerance reaches the flip near s 0.03–0.04); critic-favourable facts moved into §0; the unsourced "critics' strong form" removed and Camestros/McCarthy quoted.
- **Integrated:** D1d external pending → **supported** (existence part); D2h external contested with the as-worded comment; D, D1, D1a, D1b, D1c, D2c, D2i, D3, D4, D9a, D10–D12 external unchanged (contested) with D1 comments; G3b's open item replaced by the measured per-locus λ, Table C and Table B. Defeaters d287–d291, d298–d300; lineage L-audit-d1-first-2026 (retracted first-pass wording) and L-audit-d1-2026.
- **Also this round:** A3 marked load-bearing (ROOT P1 and A P4 rest on the required-fixation count; full standard form added).

## 2026-10-09 — Review #12 (Sonnet): correctness + Day-side and critic-side steelman of X1 (critic arithmetic), plus a blind audit of the verdict rule
Files: `results/REVIEW-R4-X1-{correctness,steelman-day,steelman-critic}.md` (43cb710, dcca246), `results/REVIEW-R4-X1-rule-audit.md` (0301f12). Write-up `results/R4-X1-critic-arithmetic.md`; rule `results/R4-X1-verdict-rule.md` (rev 2, with section 9 "Rule audit resolution"); re-score `results/R4-X1-rescore.md`. Pre-registration `fa0bc9b`; post hoc scripts `77b9790`, `11744e6`, `32e2a75`, `4318f16`, `f9e8291`, `6eea84e`, `849ec9c`, each committed before its run. **Why X1 existed:** the R5 draft's balance audit found 22 of 112 Day nodes with internal error verdicts against 0 of 51 critic nodes, and only one check aimed at a critic claim.

- **Correctness** (0 BLOCKER, 3 MAJOR, 7 MINOR). Every recomputation reproduced independently (keruru's exact WF value 5.12e-45 at p = 0.5; the repo's 1.2e-46 is 41x low; McCarthy's 25 y / 20 y mix; Hancock's 407 vs 813 and the 8.9e-11 rate). M1: keruru's values reproduce at Nₑ of about 8k (his own C5b), so "arithmetic-error from his own inputs" was fragile → C5 `pending` / `unverifiable` (rule R1c). M2: the "event-basis 38M is fine" rescue of Hancock was asserted → computed and withdrawn. M3: no stated tolerance between `holds` and `arithmetic-error` → the rule.
- **Day-side steelman** (6 MAJOR, 4 MINOR): the strict standard was applied to two critic slips only; the non-sequitur test was never run on critics; "34 of 45 clean" was arithmetic-only; Day's s6.4 38,400 slip had no Day node → rule rev 1, a non-sequitur test on the critic candidates, new node A5h.
- **Critic-side steelman** (5 MAJOR, 4 MINOR): B5a scored from a comment; C5 scored on an unretrieved, steep method; tolerance not uniform (1.75x error vs 2.2x immaterial); Hancock judged against the wrong text; uncited inputs marked down for critics but not for Day → rule scope S, R1c, F applied to both sides.
- **Blind rule audit** (agreement 90% on Day calls, 100% on critic error / no-error calls; gap survived its own scoring, 17/82 vs 0/31, p = 0.003): found clauses that bite one side harder (an omitted-term escape that printed-number slips lacked; R1c rescuing steep outputs; N2b's exposure to authors who wrote more; a denominator regex counting the audit's own `derived:` lines), plus the A3a charity reading, F double-counting F1a, and a misattribution (B5f) → rule rev 2 (lead's decisions: one symmetric slip test on the author's own stated conclusion; R1c only for roughly linear outputs; charity tried and recorded on every node; N2b kept and its exposure reported per 10k quoted words; quote-based denominators).
- **Result (rule rev 2):** error verdicts Day 13/81 vs critics 1/20 (quoted-text numeric, p = 0.29); 16/82 vs 1/31 (formal-statement, p = 0.038); 18/114 vs 1/51 (all files, p = 0.008); per 10k quoted words 22.7 vs 10.0. If the three critic tie-breaks flipped, 16/82 vs 4/31, p = 0.58. Reading: Day's errors are robust to reading; the audit cannot claim critics err less per argument.
- **Integrated:** Day: A3a, G, F, A5e, G1a → `holds` (+ ledger where a slip); C6 internal `non-sequitur` (was arithmetic-error; external stays `contradicted`); B6a stays `arithmetic-error` on Day's own table basis; bases corrected for B3c, B9, C2 (d = 1 point moved to C2a), D9a; Gc made unconditional; fidelity n/a → `unverifiable` on 11 Day nodes, H1 `partial`, B1d `unverifiable`, A5d `accurate`; new node **A5h** (s6.4 38,400 for 3,840; `arithmetic-error`). Critics: B5c → `non-sequitur` (event basis); C5 `pending` / `unverifiable`; A3d `holds` / `unverifiable`; B5d `n/a` / `unverifiable` (rule U); B5e, B4g, B6c, E5, G2c `holds`; B5f `holds` with the attribution corrected (justatest90, comment pcug1j0; RE-16 to RE-18); fidelity changes A5c, B5c, B5e `unverifiable`, B5a, B5f `accurate`, G2c `partial`. The repo's 1.2e-46 corrected in claims/C5 and with dated notes in `R4-C1c.md` and its critic review. C2b gained its ¶9 Statement quote; G lost its withdrawn "hundreds of orders" sentence; E1 excluded from the numeric denominators. Defeater statuses resting on the withdrawn Day errors updated (d101, d104, d156, d177, d184, d202 → partly; d269 basis).

## 2026-10-09 — Review #13 (Sonnet): correctness + combined two-sided steelman of GAP-07c (polymorphic share)
Files: `results/REVIEW-R4-GAP07c-{correctness,steelman}.md` (346520c, 0301f12). Write-up `results/R4-GAP07c.md` with §10 "Review resolution". Pre-registration `078850b`; post hoc `gap07c_posthoc_toplevel.py`, `gap07c_posthoc_review.py` (ae42a91), each committed before its run. Two reviews, not three, because GAP-07c is a small follow-up to GAP-07b, which had full three-way review.

- **Correctness** (0 BLOCKER, 2 MAJOR, 8 MINOR). The chr21 site list, gorilla bases, VCF join and every ratio row reproduced independently. M1: the indel lineage split reused GAP-07b's withdrawn polarization rule → symmetric rule (human-lineage indel share 7.4–8.7%; ratio moves 0.02 at most). M2: the 1.7% SV share pooled both lineages → like-for-like human-lineage 6.9% (6.8% net, n = 450), about 2.3x below SNVs, not 9x; "supports Q100" → "consistent with".
- **Steelman (both sides)** (Day side 1 MAJOR, 5 MINOR; critic side 4 MAJOR, 2 MINOR): a single central ratio rested on the chimp assumption → bracket table marking which rows assume it; "within 2%" compared unlike counts → like-for-like (17.5M is 9.8% above fixed SNVs, 2.2% below all fixed events); A3c's "none in the Day corpus addresses polymorphism" was stale (Q37; 04-28 ¶24) → replaced; critic credits quoted with locators.
- **Integrated:** A3c status → reviewed, Check paragraph, external comment, Day's Q37 and 04-28 ¶24 quoted; A3b external stays supported with the like-for-like correction; A3x and A3 comments (fixed events 17.2–17.9M per lineage; 205M is 10.6–12.6x fixed events; combined bracket about 8–13x); gaps.md GAP-07 block. Defeaters d334–d336.

## 2026-10-09 — Mapping and Holocene-Nₑ retrieval integration (not checks; no review)
- **Mapping** (`docs/research/argmap/mapping-proposals-2026-10-09.md`, 19d0c55): applied as d301–d327, 11 flipped edges, 13 + 3 mini-forms, registry row x:eden-p9-caveat, 5 lineage nodes, 32 caption quotes (GG-17 onward, verified verbatim). G2c recorded as an alias of B6c. "Mapped" ratified (argmap/NOTES.md judgement call 12); G1b, G1c, ROOT-DE carry a "no attack warranted" note. Three unverified Hancock slips entered as `untested` rows (d328–d330). Exit criterion 2 (every critic and ally argument mapped) is **met** under that definition; the new claims stay `pending` until reviewed.
- **Holocene Nₑ** (`docs/research/sources/holocene-ne.md`, e746eb7): RG-01 → retrieved; decision pending **C1e** (rerun the C1c model on the published trajectories).

## 2026-10-09 - Review #14 (Sonnet, combined, low-stakes tier): P1 (machine-checked derivations)
File: `results/REVIEW-R4-P1-combined.md`. Write-up `results/R4-P1.md` ("Review resolution"). Pre-registration c17b44a. 0 MAJOR, 5 MINOR (Q03 labelling, Q33 2% tolerance, textbook Haldane definition, A3 exchangeable scope, critic-column wording), 6 NOTE. All fixed in wording; no new run. Integrated: Check paragraphs in B2a, B7, B3a, H, A5e; no verdict changed; registry ids chk:P1, rev:R4-P1-combined; no defeaters (no new attack warranted: a re-confirmation). Milestone post and board patch deferred to the next milestone.

## 2026-10-09 - Review #15 (combined, low-stakes tier): B5b (Mansfield supply, sourced neutral fraction)
File: `results/REVIEW-R4-B5b-combined.md`. Write-up `results/R4-B5b.md` ("Review resolution"). Pre-registration b707415. 0 MAJOR, 5 MINOR (f = 0.918 is an upper bound; uniform mutability; 450k match is the 2019 count; per-lineage basis; Mansfield's 2% was an illustration). Wording fixes only. Integrated: B5b Check paragraph, no verdict change; d348, d352; chk:B5b, L-audit-b5b-2026.

## 2026-10-09 - Review #16 (combined, low-stakes tier): F1b (in-transit count measured)
File: `results/REVIEW-R4-F1b-combined.md`. Write-up `results/R4-F1b.md`. Pre-registration fb6aac2. 1 MAJOR (Little's law on the same sample is an identity, so the 0.1% agreement is not a test; the tests are theory agreement 0.7-2.6% and Poisson dispersion), 4 MINOR. Escalation checked: F1 and F1a are load-bearing but no verdict moves, so no three-review tier. Integrated: F1 open item closed; F1b external contested -> supported (independent loci, no interference); F1a note (non-sequitur untouched); d347, d351; chk:F1b.

## 2026-10-09 - Review #17 (combined, low-stakes tier): G2c / B6c (standing variation)
File: `results/REVIEW-R4-G2c-combined.md`. Write-up `results/R4-G2c.md`. ADDENDUM (post hoc, 2026-10-09): the MAJOR is diagnosed as an accounting error (cumulative fixation counter vs window; true rate 0.99x intended) and the supported verdict was reverted to pending; rerun with B2 (228 concurrent sweeps) met R1/R2/R4 but missed the A-concurrency clause (0.6 vs [0.8, 2.5]), so external stays pending. Pre-registration 1ffd053. 1 MAJOR (the realised sweep rate in B is 1.55x the intended and unexplained; concurrency 146, not 230), 5 MINOR. Integrated: G2c and B6c external pending -> supported as a conditional; d345, d346, d350; chk:G2c.

## 2026-10-09 - Review #18 (combined, low-stakes tier): C1e (Holocene trajectories)
File: `results/REVIEW-R4-C1e-combined.md`. Write-up `results/R4-C1e.md`. ADDENDUM (post hoc, 2026-10-09): MAJOR-1 answered by a measured rerun at 25 y (6 replicates): R0 S21 Gravel 710, Gazave 3,387, Coventry 3,279, Nelson 31; all predictions met; no verdict change. Pre-registration 2c245ec. 1 MAJOR (trajectories are 25 y per generation, engine steps 20 y: S21 high by 1.4-1.7x; bracket applied, not rerun), 5 MINOR. Pre-registered misses disclosed (P5 sensitivities, P7). No verdict change (C4 pending, C6 contradicted, C unchanged); d343, d344, d349; chk:C1e. Follow-up: corrected-clock rerun (post hoc).

## 2026-10-09 - Review #19 (combined, low-stakes tier): E5/E6 (LTEE counts under each rule)
File: `results/REVIEW-R4-E5E6-combined.md`. Write-up `results/R4-E5E6.md`. Pre-registration 49323fd. 0 MAJOR, 4 MINOR (predictions made after reading the tables; docstring (d) 521 vs 523; "-906" not recomputable; Day's correction not to be read as an indictment). Same-agent review. Integrated: E5 and E6 Check paragraphs, d353, d354, chk:E5E6. No verdict change.

## 2026-10-09 - Review #20 (combined, low-stakes tier): F1a (serial use of 19,800 vs parallel sweeps)
File: `results/REVIEW-R4-F1a-combined.md`. Write-up `results/R4-F1a.md`. Pre-registration 385df94. 0 MAJOR, 4 MINOR (near-duplicate of F1b design; in-transit column approximate; six/seven width factor not testable; supply above the boundary not shown for humans). Integrated: F1a Check paragraph, d355, chk:F1a. No verdict change.

## 2026-10-09 - Review #21 (combined, low-stakes tier): B2b (ceiling x V_k x G / 16)
File: `results/REVIEW-R4-B2b-combined.md`. Write-up `results/R4-B2b.md`. Pre-registration 25f14f7. 1 MAJOR (N_e/N = 2/(V_k+2) slip in the docstring expectations and the V_k threshold printout; fixed in a labelled post hoc commit, rerun identical), 4 MINOR. Integrated: B2b Check paragraph, d356, chk:B2b. No verdict change.

## 2026-10-09 - Review #22 (combined, low-stakes tier): XT (cross-tool replication, fwdpy11)
File: `results/REVIEW-R4-XT-combined.md`. Write-up `results/R4-XT.md`. Pre-registration da1c178 (post hoc size edit before the run). 1 MAJOR (many pre-registered clauses fail; scored as misses, not rescued), 4 MINOR. Qualitative results replicate (1/2N, Ne sets time, B1c excess, Kimura u, t_fix); numeric k/U-type rows show a U-dependent deficit (0.7% to 36%), unlocalised. Integrated: Check paragraphs in B1, B3, B3c, B2a. No verdict change. Argmap registry/defeaters deferred to the daytime session.

## 2026-10-09 - Addendum to review #17: G2c A_long (post hoc, pre-registered L1-L3)
All of L1 (concurrency 0.7, 1.2), L2 (Hn ratio 0.988), L3 (drift 1.0004-1.0015, 0 dropped) met; G2c/B6c external restored to supported (as a conditional). Claim comments updated. See `results/R4-G2c.md`.

## 2026-10-09 - Independent re-reviews #23-#25: E5/E6, F1a, B2b
Files: `results/REVIEW-R4-{E5E6,F1a,B2b}-independent.md` (fresh Sonnet agent; the originals #19-#21 were self-reviews). E5/E6: transcription and arithmetic confirmed against the raw text; 5 MINOR (the "no negative Ara-2" comparison is not like for like; rules b-d come from the correcting paper; Ara+5 zero has two explanations). F1a: numbers confirmed; **1 MAJOR** (design near-circular: supply set from Kimura's rate, so "predictions met" is by construction; engine check, not a test of Day's reading), 1 dispersion MINOR (1.53 is ~2.5 SE above 1). B2b: quotes and algebra confirmed; MINOR that the Vk=10 +2.2% is systematic (variable total offspring, monotone in Vk), not heavy-tail noise. No verdict changes.

## 2026-10-10 - Review #26 (correctness, load-bearing tier): D15 (Hössjer regulatory waiting time)
File: `results/REVIEW-R4-D15-correctness.md`. Write-up `results/R4-D15.md`. 0 BLOCKER, 2 MAJOR, 9 MINOR, 6 NOTE. MAJOR 1: the "5-11x" chain-vs-simulation gap for Fin cells at N_e = 1e4 was a censoring artefact (finished-only mean); the MLE gives agreement (0.82-1.25) at 1e4 and 1.4-5.4x at 1e5. MAJOR 2: the N_e = 1e5 neutral excess is the omitted ~4N_e fixation sojourn, not an f = 10 artefact (sim - chain = 4N_e in 41/41 complete neutral cells). Fix pass 3b88bbb answers every MAJOR and MINOR; new numbers from `d15_posthoc.py` (post hoc, analysis only). Integrated 2026-10-10: D15 internal holds / fidelity accurate / external contested (provisional); `load_bearing: false` kept (D15 is not among R5-draft's 30 load-bearing nodes).

## 2026-10-10 - Review #27 (steelman-day, load-bearing tier): D15 (Hössjer regulatory waiting time)
File: `results/REVIEW-R4-D15-steelman-day.md`. 0 BLOCKER, 2 MAJOR, 6 MINOR, 3 NOTE. MAJOR 1: the 470-hold / 192-fail scorecard mixes in cells outside Hössjer's stated premises; the in-scope set (m >= 2, kmult <= 1, neutral or valley intermediates, 96 cells) is 96 exceed, 0 fail, 96 far exceed; the full grid is re-presented as an assumption map. MAJOR 2: "contested" rests on parameter values no participant supplied; kept as `contested` but worded "supported under the claimant's premises; contested by sensitivity of the audit's grid", provisional (option (a) `supported (conditional)` not adopted). Credits: the 4N_e sojourn to the Day side; HO-12 tagged dialectic.

## 2026-10-10 - Review #28 (steelman-critic, load-bearing tier): D15 (Hössjer regulatory waiting time)
File: `results/REVIEW-R4-D15-steelman-critic.md`. 0 BLOCKER, 3 MAJOR, 5 MINOR, 2 NOTE. MAJOR 1: "which genes" is a third input (any m of M; closed form: matters from M of order 1,000; G3 / G3b cross-reference). MAJOR 2: Hössjer's own Tables 5 and 9 at d_max = 1 give sub-9-My times; added, with the answer that those are sites already present (114-172 My from an absent start); internal stays `holds` with the new-site comment, fidelity `accurate` with `partial` recorded. MAJOR 3: "neither side has measured" reworded to "no source in this audit's corpus"; five literature leads (unverified titles) logged as gaps RG-02. MINOR 3 (`n/a` under strict S1) not adopted, alternative recorded.

## 2026-10-10 - Review #29 (correctness, load-bearing tier): H8/H5 (Haldane's 1/300 in Haldane's regime)
File: `results/REVIEW-R4-H8-correctness.md`. Write-up `results/R4-H8.md`. 0 BLOCKER, 3 MAJOR, 4 MINOR, 4 NOTE. MAJOR 1: the post hoc grid extension changed a scored outcome (R = 1.05 rests wholly on it); pre-registered-only column added, P1 rescored. MAJOR 2: borderline scores straddle the one-step bracket; bracket rule adopted (PD1 40k, PC2 R = 2 10k, P3, P6 are indeterminate). MAJOR 3: the "10-25%" D = 30 correction is unsupported; "slower than 1/300" qualified "at K = 1000" throughout; a K = 16,000 Kscale run is proposed, awaiting the user's approval (not launched). Fix pass 6d1359e answers all; computations in `h8_posthoc.py`.

## 2026-10-10 - Review #30 (steelman-day, load-bearing tier): H8/H5 (Haldane's 1/300 in Haldane's regime)
File: `results/REVIEW-R4-H8-steelman-day.md`. 0 BLOCKER, 4 MAJOR, 3 MINOR, 2 NOTE. Day's statement is an upper bound and holds in every window; PD2 relabelled as the audit's gloss (Day's verbatim shared-budget sentence holds); PD3 split ((a) s_max order unity holds; (b) rate capped near the hard cap refuted conditional on purely relative fitness); Term 3 at R = e is 12-18% short, inside R1's 25%, so it holds. All accepted; Term 3 shortfall moved to "favours Day's conclusion". RH: the "misunderstands Haldane's argument" preface is framing (ledger RH-3).

## 2026-10-10 - Review #31 (steelman-critic, load-bearing tier): H8/H5 (Haldane's 1/300 in Haldane's regime)
File: `results/REVIEW-R4-H8-steelman-critic.md`. 0 BLOCKER, 2 MAJOR, 5 MINOR, 3 NOTE. MAJOR 1: "slower than 1/300" is a K = 1000 effect, not shown where D = 30 (mean-field about 285); accepted, supports the K = 16,000 run. MAJOR 2: the data contradict Day's premise sum s_i <= s_max under soft selection (about 249 open loci, sum s_i 2.5-5 at softWF lam = 0.2); accepted with the qualification that under hard selection the bound holds via the death budget; whether this is a rule-N non-sequitur awaits the verbatim section 3.3 premise locator. H5: Hössjer's conditional confirmed (0.0351 payable from R about 2-2.7, hard).

## 2026-10-10 - Review #32 (correctness, load-bearing tier): A2e (LTEE-to-human transfer sensitivity)
File: `results/REVIEW-R4-A2e-correctness.md`. Write-up `results/R4-A2e.md`. 0 BLOCKER, 3 MAJOR, 10 MINOR, 7 NOTE. MAJOR 1: supply is not the only input that flips the verdict (effect size is coupled); "decided by one input" removed, closed form for kappa* added. MAJOR 2: the per-year reading is not the Statement's basis (rule S); moved to context, credited to A2i. MAJOR 3: Day never states 38.4 or forms a supply ratio; 93,659 relabelled "derived from Day's stated factors". Fix pass 63e82f2; `a2e_posthoc.py` analysis only.

## 2026-10-10 - Review #33 (steelman-day, load-bearing tier): A2e (LTEE-to-human transfer sensitivity)
File: `results/REVIEW-R4-A2e-steelman-day.md`. 0 BLOCKER, 3 MAJOR, 4 MINOR, 2 NOTE. D1: the decisive inputs (beneficial fraction, effect size) are assumed in the critic-favourable direction; decoupled-s table added (32,260 at central with s_h 0.001; 6/96 reviewer cells above 93,659). D2: magnitudes were uncapped; capped F is 1.98-7.1 (Term 3 to 34), about 2-7x. D3: F > 1 is a model prediction of a supply-limited model Day rejects; verdict stays `contested`, not "leaning contradicted". Formula One analogy: rhetoric (ledger RH-4).

## 2026-10-10 - Review #34 (steelman-critic, load-bearing tier): A2e (LTEE-to-human transfer sensitivity)
File: `results/REVIEW-R4-A2e-steelman-critic.md`. 0 BLOCKER, 3 MAJOR, 5 MINOR, 2 NOTE. C1: on Day's own total-throughput basis the per-generation comparison is F = 50,765 (60,941 at 1,587), reported only per year before; added to the verdict, dependent on A5c / B5g. C2: per-year "support" credited Day with a claim he does not make; dropped. C3: the beneficial-fraction flag is two-directional and convertible to a count (about 191 adaptive substitutions per lineage); literature test deferred to gaps RG-03. Calling A2e `contradicted` now: not accepted (waits on A5c).

## 2026-10-10 - Review #35 (combined, low-stakes tier): B3g (Day's 2026-08-27 concession)
File: `results/REVIEW-R4-B3g-combined.md` (at 2c48e3d). Write-up `results/R4-B3g.md`. 0 BLOCKER, 0 MAJOR, 6 MINOR, 5 NOTE. Wording fixes: the docstring's "15x" low end was wrong (chimp-low gives 9.1x); the census/N_e claim itself is untouched, only its use as a k/mu factor is removed; P4 stays a classification; "unrevised" dated to the local copies (fetched 2026-10-07); the B4 reversal is the audit's inference from eq. (7). All accepted (fix pass a8f10ab). No verdict change (B3g holds / accurate / supported).

## 2026-10-10 - Review #36 (combined, low-stakes tier): F3a (Zeng 2021 s = 0.001)
File: `results/REVIEW-R4-F3a-combined.md` (at 2c48e3d). Write-up `results/R4-F3a.md`. 0 BLOCKER, 0 MAJOR, 6 MINOR, 4 NOTE. The post hoc control-character strip is global and disclosed; the P2 scan has a `pos and not neg` blind spot (the review's grep of eight positive/beneficial mentions found none with a measured value); label versus number kept apart; the N_e = 3,300 failure mixes two Day texts and is not carried into the verdict; sign first in the critic bullet. All accepted (fix pass 30bc620). Verdicts: internal pending -> holds, fidelity misread, external contested.

## 2026-10-10 - Review #37 (correctness, load-bearing tier): B2 / B (Hard Limits internal check, rule N)
File: `results/REVIEW-R4-B2-correctness.md` (at f55e1ca). Write-up `results/R4-B2.md`. 0 BLOCKER, 3 MAJOR, 7 MINOR, 1 NOTE (counts from the file's headers). MAJOR 1: the provisional non-sequitur for B scored a paraphrase, not a verbatim Statement (rule S1). MAJOR 2: the "fill" numbers are the end-of-window flux F(T), not the delivered count (1/T)int F that "rescue the shortfall" needs. MAJOR 3: HL's own accepted 6.5 My lineage window was missing and with it the "H7 vs H8" conflict goes away. Fix pass 45edb6f; post hoc `b2_posthoc.py`.

## 2026-10-10 - Review #38 (steelman-day, load-bearing tier): B2 / B
File: `results/REVIEW-R4-B2-steelman-day.md` (at f55e1ca). 0 BLOCKER, 2 MAJOR, 5 MINOR. D1: HL's verbatim B sentence holds and the Feb quote is not answerable to HL (N2b); D2: "the N_e HL itself cites (1e4)" misattributes an endorsement, since HL rejects the coalescent N_e by name (l.101-118). Also the charitable reading of "best case" (static, full span). All accepted.

## 2026-10-10 - Review #39 (steelman-critic, load-bearing tier): B2 / B
File: `results/REVIEW-R4-B2-steelman-critic.md` (at f55e1ca). 0 BLOCKER, 2 MAJOR, 5 MINOR. F1: "best-case fill 3%" rests on two premises Day abandons (the 2 My window, the empty start; B1d grants a full pipe). F2: rule N should be retargeted to a verbatim HL sentence (l.453-457). Accepted; the RH tag of that sentence is left open at integration with both readings recorded, so B internal stays `pending`.

## 2026-10-10 - Review #40 (correctness, load-bearing tier): B3 family (32.3 reconstruction)
File: `results/REVIEW-R4-B3-correctness.md` (at 33e190a). Write-up `results/R4-B3.md`. 0 BLOCKER, 4 MAJOR, 8 MINOR, 1 NOTE (counts from the file's headers). MAJOR 1: "arithmetic-error (conditional)" applied R1 on the scorer's basis, not the author's. MAJOR 2: the ancestral residual did not use the mandated N_anc (1.32e5 / 1.98e5). MAJOR 3: the fixed-events row double-corrected for polymorphism. MAJOR 10: P6's "no source" is wrong, since Day cites Bergeron 2023 for the 55 species in the same post. Fix pass fd9d2de; post hoc `b3_posthoc.py`.

## 2026-10-10 - Review #41 (steelman-day, load-bearing tier): B3 family
File: `results/REVIEW-R4-B3-steelman-day.md` (at 33e190a). 0 BLOCKER, 2 MAJOR, 4 MINOR, 1 NOTE. D1: every input is Day's own, so 32.3 is scored on his basis (internal holds; the unit dispute is external); D2: the "median 25" has a cited source. Bergeron-mu column added throughout. All accepted.

## 2026-10-10 - Review #42 (steelman-critic, load-bearing tier): B3 family
File: `results/REVIEW-R4-B3-steelman-critic.md` (at 33e190a). 0 BLOCKER, 2 MAJOR, 5 MINOR, 1 NOTE. K1: a like-for-like base-pair row (205 M over 9.4 M + 357-517 M = 0.39-0.56) was missing. K2: Langergraber 2012 (7-8 My, verified in parameters.yaml) moves the residual to 0.97-1.04. Rhetoric: the wrapper "Brian doesn't know the related literature..." gets ledger entry RH-5. All accepted.

## 2026-10-10 - Review #43 (correctness, load-bearing tier): FM mesa replication
File: `results/REVIEW-R4-FM-correctness.md` (at 87ace0b). Write-up `results/R4-FM.md`. 0 BLOCKER, 2 MAJOR, 9 MINOR, 3 NOTE. MAJOR 1: the hs1 reference projection is asymmetric and predicts the human-heavy F0 pattern (answered by the chimp-referenced mirror test, M1); MAJOR 2: the chrX F0 and F1 rows were omitted although chrX F1 100 kb crosses Day's P3 threshold (added; mirror M3 and fix pass 2 T2-T4). Both accepted.

## 2026-10-10 - Review #44 (steelman-day, load-bearing tier): FM mesa replication
File: `results/REVIEW-R4-FM-steelman-day.md` (at 87ace0b). 0 BLOCKER, 4 MAJOR, 3 MINOR, 2 NOTE. D1: rule S, FM5's sentence contains no inference, so FM5 is `holds` (literal) and the non-sequitur moves to FM10; D4: the shared-rate null is descriptive and leaves a residual; Day-favourable cells added; the invitation to replicate credited. All accepted.

## 2026-10-10 - Review #45 (steelman-critic, load-bearing tier): FM mesa replication
File: `results/REVIEW-R4-FM-steelman-critic.md` (at 87ace0b). 0 BLOCKER, 2 MAJOR, 5 MINOR, 2 NOTE. K3: phi_res 2.3-2.7 is an upper bound under a better-specified null; K7: the rule-N route for FM10 (N2b vs N2d by a Day-corpus grep, done at integration: N2b not triggered, N2d unresolved, internal stays pending). Accepted.

## 2026-10-10 - Review #46 (combined re-review (correctness + both steelmen), load-bearing tier): FM fix pass, post hoc follow-ups and mirror test
File: `results/REVIEW-R4-FM-mirror-combined.md` (at 5f05791). 0 BLOCKER, 2 MAJOR, 11 MINOR, 6 NOTE. D-1: E1 does not measure absolute sharpness (calibration against a perfect step); D-2: FM10 "autosomal route contradicted" reopened D4. Answered by fix pass 2 (post hoc `fm_fix2.py`, pre-registered 6aa9bb6): FM4 "sharp boundaries" `pending`, FM10 wording replaced, "soft at 100 kb" withdrawn.

## 2026-10-10 - Review #47 (light review, low-stakes tier): FM fix pass 2 (`fm_fix2.py`)
File: `results/REVIEW-R4-FM-fix2-light.md` (at 393a1fd). 0 BLOCKER, 0 MAJOR, 2 MINOR, 2 NOTE. Pre-registration precedes the run (17:04:53 vs 17:05:00), numbers match `raw/fm_fix2_*`, scoring follows the docstring, post hoc labels present. MINORs: q is meaningless in the unresolved 100-kb cells; the T4 satellite overlap says what the region is, not the cause. Answered at integration.

## 2026-10-10 - Review #48 (combined, low-stakes tier): B3m (Day's "median 25", Bergeron 2023)
File: `results/REVIEW-R4-B3m-combined.md` (at b30137d). 0 BLOCKER, 2 MAJOR, 4 MINOR. MAJOR-1: the A5 rescaling factor was promised and not reported (now 1/25.4); MAJOR-2: "leaning against falsified" rests on PH2 (k/mu about 1.9), a lower bound from saturating root-to-tip distances, not an estimate. Accepted; fix pass 4442c99. Fidelity `accurate`, external `contested` stand.

## 2026-10-10 - Review #49 (combined, low-stakes tier): H8 kscale64 (post hoc, K = 64,000)
File: `results/REVIEW-R4-H8-kscale64-combined.md` (at b30137d). 0 BLOCKER, 2 MAJOR, 6 MINOR. MAJOR-1: "gains some support" overstated a K trend (no trend is established; the horizon matters as much as K); MAJOR-2 horizon dependence (348 at 10k vs 490 at 20k on the same runs; the indeterminate call rests on a 2% edge, 294 vs 300). Accepted; fix pass 4442c99.

## 2026-10-10 - Review #50 (combined, low-stakes tier): the 12 mapping claims
File: `results/REVIEW-mapping-12-combined.md`. 0 BLOCKER, 0 MAJOR, 2 MINOR (A4e/A4g rest on the speaker's recalled citations; B5j "factor of two" remark unchecked). All quotes found in the auto-caption transcript. Verdicts applied to claim files; no external verdict is set where the literature is unretrieved.

## Queue
Moved to [`QUEUE.md`](QUEUE.md) (2026-10-09).

## 2026-10-10 - Review #51 (combined, low-stakes tier): GAP-06 (Yoo 2025 mu and generation times)
File: `results/REVIEW-R4-GAP06-combined.md`. 0 BLOCKER, 0 MAJOR, 6 MINOR. Arithmetic reproduces; max move 19.7% < R1 25%. MINORs: B4a Ne column labels reversed (fixed), Day's printed 32.3 matches the 24.5 y basis not his 25 y (noted), per-year vs per-generation mu mixing in the k = mu route (recomputed: per-year-consistent move +4.2%), stale 21.05 M in G4 (now 24.14 M, ratio 2.15-2.58), Day-side and critic-side steelman additions (RE-06 9.7 M). All answered post hoc in the write-up's Review resolution. No verdict change.

## 2026-10-10 - Review #52 (combined, low-stakes tier): GAP-07t (T2T event count)
File: `results/REVIEW-R4-GAP07t-combined.md`. 0 BLOCKER, 0 MAJOR, 5 MINOR. 24.14 M per lineage, +14.7%, reproduces; R1 not triggered. MINORs: chimp-pass label swap also affects strict SNV figures and the raw report (disclosed, raw not edited), F1-vs-unfiltered comparison not like-for-like (reworded to "consistent with"), host record gaps (chimp MAF md5 bc332f33... and pass times added), Day-side and critic-side steelman additions (ratio range 8.49-10.9). All answered post hoc. No verdict change.

## 2026-10-10 - Review #53 (correctness, load-bearing tier): A2e-alpha (published alpha estimates mapped to the ~191 flip)
File: `results/REVIEW-R4-A2e-alpha-correctness.md`. Write-up `results/R4-A2e-alpha.md`. 0 BLOCKER, 1 MAJOR, 8 MINOR, 5 NOTE. M1: Gayà-Vidal's alpha = 0.002 (DAF >= 60%) is a null in a rising sequence (-0.361, -0.142, -0.059, 0.002; FI 1.00), not a count; the 29-49 row and "Day side by 4-7x" withdrawn. MINORs: Boyko 36,138 vs 22,180 (stated, 9.3% kept on 22,180), Boyko CL row added (599 / 982), locators, Uricchio scope, EK/Galtier qualifiers. Fix pass e7ecda6 (post hoc `a2e_alpha_gv_acc.py`, pre-registered 164837e).

## 2026-10-10 - Review #54 (steelman-day, load-bearing tier): A2e-alpha
File: `results/REVIEW-R4-A2e-alpha-steelman-day.md`. 0 BLOCKER, 2 MAJOR, 4 MINOR, 2 NOTE. D1: Boyko's full-text number is a ~9.3% model residual (95% CL 5.4-12.8%); A2e survives if 81.5% (N2) to 88.7% (N3) of it is artefact; framing accepted, no side change. D2: pooled human-chimp alpha and the 50/50 lineage split lean critic; sensitivity rows added (25% share 516 / 845; compounded with lower CL 299 / 491, all above 191, flip needs ~36% artefact). D4/D6: non-coding adaptation uncounted vs weakly adaptive fixations counted; all estimates are model inferences. Day-side prediction re-scored as failed as worded.

## 2026-10-10 - Review #55 (steelman-critic, load-bearing tier): A2e-alpha
File: `results/REVIEW-R4-A2e-alpha-steelman-critic.md`. 0 BLOCKER, 3 MAJOR, 4 MINOR, 1 NOTE. C1: the GV "estimate" is the downward-biased MK null. C2: GV's accelerated genes (alpha 0.405) mapped post hoc: 228 (bootstrap 112-323) at the uncorrected point estimate, 67-136 after a Day-charitable ascertainment correction; straddles 191. C3: the "100-fold disagreement" framing is false balance; withdrawn (bias-corrected estimators all above alpha* ~ 1%). Verdict: A2e external stays `contested`, leaning `contradicted`; flips to `contradicted` with a full-text Uricchio or another bias-corrected human-branch alpha above ~1%, or a count above 191 with an interval excluding it.

## 2026-10-11 - Review #56 (correctness, load-bearing tier): L1 (human-chimp dN/dS on two gene sets)
File: `results/REVIEW-R4-L1-correctness.md` (a352991). 0 BLOCKER, 3 MAJOR, 5 MINOR, 4 NOTE. C1: the single-SNV share is not an independent match for the post hoc mixture ("independent" withdrawn). C2: Day's Q175 (filter minimum above 0.65, near-empty stack) contradicts a gene-level frame-error mixture, which leaves thousands of intact genes; confirmed exactly by the rerun (filter minimum 0.236-0.250); the frame-error attribution is withdrawn and replaced by "an unidentified extraction/alignment problem". C3: per-gene rerun, done post hoc (c04a1f8). Record discrepancy resolved from the raw output: per-gene mean/median are 0.15-0.44 on a correct frame, not 0.70-0.91 (that range is raw Nd/Sd).

## 2026-10-11 - Review #57 (steelman-day, load-bearing tier): L1
File: `results/REVIEW-R4-L1-steelman-day.md` (a352991). 0 BLOCKER, 3 MAJOR, 3 MINOR, 2 NOTE. D1: the terminal-stop reading of "10 genes" was tested (S', exploratory df43563); the Day-side prediction missed on a correct extraction (258-861 genes, not ~10), so the sentence tying misframed sequence to 10 genes is deleted. D2: "all genes" is already syntenic-net aligned, so DN3's external verdict is scoped to the gene-list version and the complete-extraction route stays open (L1b). D3: the gene-set effect is real and material by R1 (+31%, pipeline-level upper bound) against the +0.57 needed; credited in DN3. Day credits added (Q176 design, estimator-free single-SNV count, hedges, arithmetic).

## 2026-10-11 - Review #58 (steelman-critic, load-bearing tier): L1
File: `results/REVIEW-R4-L1-steelman-critic.md` (a352991). 0 BLOCKER, 2 MAJOR, 3 MINOR, 2 NOTE. K1: Day's own estimator-free single-SNV count (2.52 nonsyn per syn vs 0.85 on correct CDS) is the decisive datum and no assembly change can raise it; now the lead Interpretation bullet. K2: DN4 is decidable from Day's own text now (rule N2d, own source P6, P20, P21): internal non-sequitur; the audit does not mark DN4 external `contradicted` merely because DN1 is (departs from two reviewers). K3 (independent estimates for DN5 fidelity) not done: queued. Verdicts: DN1 pending/n/a/contradicted; DN2 pending/n/a/contradicted; DN3 holds/pending/contradicted (gene-list version); DN4 non-sequitur/n/a/contested; DN5 n/a/pending/supported. Integrated 2026-10-11.

## 2026-10-11 - Review #59 (combined, low-stakes tier): L6 (LTEE "undone fixations")
File: `results/REVIEW-R4-L6-combined.md` (a183774). 0 BLOCKER, 2 MAJOR, 7 MINOR. MAJOR-1: "0 of 12" for Good's HMM is a property of the calls; checked post hoc (`l6_posthoc_absorbing.py`, 10cfe1e): 6,834 entries into F and 0 exits in 34,118 mutation paths; whether F is absorbing by design is in Good SI 5.2 (not fetched); headline reworded. MAJOR-2: threshold sensitivity reported (10 of 12 sign-only; 7 at a net fall >= 5; 6 at >= 10). Verdicts: E10 holds/partial/contested (not contradicted). Open: Good SI 5.2 and the clade-level states.

## 2026-10-11 - Review #60 (combined, low-stakes tier): L7 (410 M vs 35 M in Yoo 2025's SI)
File: `results/REVIEW-R4-L7-combined.md` (a183774). 0 BLOCKER, 3 MAJOR, 8 MINOR. MAJOR-1: the Zenodo s7.1 components sum to 222 M, not 410 M; scored at A3a (rule C, already `holds` with the literal sum recorded), not re-scored at A3z (rule S). MAJOR-2: hit counts rescored (R1 informed, R2 definitional, R3 h2 only). MAJOR-3: the R5 base-rate test is withdrawn as specified (pool contained the readings) and replaced post hoc on a primitive pool (`l7_posthoc_baserate.py`, 42df167): 410 M sits at the 92nd-100th percentile of random targets (ratio 1.3-1.7), so matches near 410 M are common. Medians give 82 M (mean gap divergence is 8x the median). Verdicts: A3z holds/partial/contested; A3x1 unchanged, its "410 Mb not found" label becomes "reconstructible as a bp total, route unconfirmed".

## 2026-10-11 - Review #61 (combined, low-stakes tier): B9 (Q104 "infertile and gone extinct within centuries")
File: `results/REVIEW-R4-B9-combined.md`. 0 BLOCKER, 3 MAJOR, 9 MINOR, 3 NOTE. Arithmetic reproduces; script unchanged since pre-registration (e95f0d3). MAJOR-1: reading A as the "most charitable" reading is a judgement call, not a rule-C referent resolution, and N2a (Day's "~one million years apiece") applies under reading B; internal is left `non-sequitur` pending an owner decision between (a) `holds` conditional on reading A (auditor recommends) and (b) keep `non-sequitur` with reading A as ledger rescue. **Resolved 2026-10-11 by the owner's RD rule: internal reading-dependent, `holds` on reading A (verdict field), `non-sequitur` on reading B.** MAJOR-2: external scoped `contradicted` (premises 1 and 2 as worded; conditional's arithmetic supported on reading A; premise 2 also against R4-L1 dN/dS ~0.21-0.27). MAJOR-3: "not hyperbole" dropped, central/mouse values stated as millennia, premise-2 rows marked "s assumed", W = 0.01 and 3x-band added post hoc (`b9_posthoc_sensitivity.py`, c20c210; tag survives). All answered in `results/R4-B9.md` Review resolution (e51ab10). RH tag dialectic (owner rule 2026-10-11); fidelity unverifiable.

## 2026-10-11 - Review #62 (combined, low-stakes tier): RHclose (owner RH rule on C7 Q96 and Q157/Q158)
File: `results/REVIEW-R4-RHclose-combined.md`. 0 BLOCKER, 3 MAJOR, 6 MINOR, 3 NOTE. MAJOR-1: C7's "rhetoric" tag holds only on the strict-drift reading (F_drift 0.0070-0.0139, 23-46x the edge); the fixation-count reading is dialectic and a census of about 8.2e5 would flip the census reading. MAJOR-2: Q157/Q158 "rhetoric" is rhetoric only on F over 6.5 My (0.697); D (0.256), Takahata 1e5 (0.281), S and 2 My (0.025) are dialectic. MAJOR-3: no bare `holds` for B (scoped to B2; lineage conclusion "no dialectical support offered"). Answered in `results/R4-RHclose.md` (fix pass 3c0dccb, post hoc `rhclose_posthoc.py`). Integrated 2026-10-11 under the owner's RD rule: C7 and B reading-dependent.

## 2026-10-11 - Review #63 (combined, low-stakes tier): RHclose-critics (symmetric RH pass on Hancock, Myers, Mansfield)
File: `results/REVIEW-R4-RHclose-critics-combined.md`. 0 BLOCKER, 2 MAJOR, 3 MINOR, 3 NOTE. MAJOR-1: the H2 Drosophila hit is a species-pair divergence test, so H2 is reported as k = 3 (excluded, dialectic) and k = 4 (included, rhetoric). MAJOR-2: H1 split into printed (overlap 0 of 4, dialectic) and applied (2 of 4, rhetoric). MINOR: M1 (0/24) uninformative, M2 carries the Myers tag; H4 added, untested; Q93 verdict dropped. Answered in `results/R4-RHclose-critics.md` (fix pass 3c0dccb). Integrated 2026-10-11 under RD: RH-15, RH-20, RH-18 reading-dependent; PZ-03 closed (count exact); S-G2e-1 entered.

## 2026-10-11 - Review #64 (combined, low-stakes tier): A2e-alpha addendum, Uricchio 2019 full text
File: `results/REVIEW-R4-A2e-uricchio-combined.md`. 0 BLOCKER, 2 MAJOR, 6 MINOR, 3 NOTE. MAJOR-1: scope the label (any-effect-size count vs strong-only and fitness-weighted). MAJOR-2: the trigger and blockers were set by the author who scored them (a judgement, not a mechanical result). Answered in the "Review resolution (Uricchio addendum)". Owner accepted the two-reading scoping (2026-10-11): A2e external `contradicted` (scoped to the any-effect-size per-generation count); strong-only and fitness-weighted stay `contested`. Integrated.

## 2026-10-11 - Review #65 (combined, low-stakes tier): GAP05 (slightly deleterious fixations from a sourced DFE)
File: `results/REVIEW-R4-GAP05-combined.md`. 0 BLOCKER, 2 MAJOR, 9 MINOR, 2 NOTE. MAJOR-1: s convention and the N = 10,000 misattribution (resolved: Reading A, Boyko/Kim Methods quotes; the 57,143 row is internally inconsistent). MAJOR-2: mu x T undershoots the observed divergence by 2.8x, so DB2 is base-dependent (post hoc `gap05_posthoc.py`, 2d134d0). Answered in `results/R4-GAP05.md` (fix pass 5601687). Integrated: GAP-05 status "computed on a sourced coding DFE; noncoding unsourced"; decline 0.29-0.43 pre-registered and about 0.8-1.1 calibrated (post hoc).

## 2026-10-11 - Reviews #66-#68 (three, load-bearing tier): HF (H follow-ups: soft-rate limit, truncation, synergy, intervals, GAP-05)
Files: `results/REVIEW-R4-HF-correctness.md` (#66), `-steelman-day.md` (#67), `-steelman-critic.md` (#68), baa7595. Together 0 BLOCKER, 10 MAJOR. Main MAJORs: mix lam50 values were log-midpoints between a 4/4 and a 0/4 grid point (C1); lam_max values below the grid top were set by max_open = 5,000 (C2); the 43x decomposed (C3: selection alone 4.5x, Day's 75% premise 9.6x); latency (H-C2) vs throughput (HF-a) reconciled (C4); soft arms cannot go extinct and the cost per substitution is not reduced, only not charged (Day-1); truncation was noise-free genotype truncation (Day-2); HF-d tests only horn two of the dilemma (Day-3); h = 0.3 numbers were floor ties (Critic-1); synergy anchored to an absolute optimum (Critic-2); S3 stacks upper-end inputs (Critic-3). Answered in `results/R4-HF.md` "Review resolution (fix pass, 2026-10-11)"; items needing data went to post hoc run `ph`. Integrated 2026-10-13: scope text in H, H8, H5; no verdict value change.

## 2026-10-13 - Review #69 (combined, low-stakes tier): HF post hoc run `ph`
File: `results/REVIEW-R4-HF-ph-combined.md` (e1d0ad0). 0 BLOCKER, 2 MAJOR, 9 MINOR, 8 NOTE. Every table number equals `raw/hf_ph_analyse.out`; no hit or miss call wrong. MAJOR D1: the h = 0.1, R = 1.111 boundary rests on a 4-of-8 tie (0.0130 registered; 0.0094 strict), so CA2 and the Day-side call are marginal there (now "2.6-3.5x, marginal"; R = 2 sharp 3.5x). MAJOR D2: the proposed H text dropped the Day-1 clause (restored: cannot go extinct; limited by sweep latency and the open-locus cap). MINOR: C2 cap produced the failure label only; PA4 scored on softJ only; verdict words reused for sub-scopes (now "does not hold in-model"); D4 Term 3 holds at h = 0.3 (0.83x, 1.05x); K1 headline 1.3-1.7x; K2 post hoc trace analysis (no K effect up to lam 1.6; fill lag). Answered in `results/R4-HF.md` "Review resolution for `ph`" (c2ac2c3). Integrated 2026-10-13; no verdict value change.

## 2026-10-13 - Review #70 (correctness, load-bearing tier): L1b (T2T rerun of human-chimp dN/dS)
File: `results/REVIEW-R4-L1b-correctness.md` (3415770). 0 BLOCKER, 1 MAJOR, 7 MINOR, 9 NOTE. Every table cell and filter value reproduced; band CRITIC and the hit/miss calls follow the registered wording; proposed moves are exactly the registered ones. C1 (MAJOR): X1's 0.853 is an honest result of the arm as registered, but what the misregistration consists of was not established (40.7% of X1's differences sit in genes missing first-row chimp bases over >1% of CDS); the post hoc X1 wording should wait for a breakdown from the segment dump. Answered by the post hoc `l1b_posthoc_x1_breakdown.py` (9c4a359): first cause in-frame indel 55.7% of the excess, hole 28.8%, frame-changing indel 8.4%, exon edge 7.1%. Also: "frame-preserving" replaced by "pairs bases by alignment column"; 73.6% labelled post hoc; the DN3 credit needs the two-pipeline wording; coverage figures separated from ALL. Fix pass 098ac12. Integrated 2026-10-13.

## 2026-10-13 - Review #71 (steelman-day, load-bearing tier): L1b
File: `results/REVIEW-R4-L1b-steelman-day.md` (e163ca2). 0 BLOCKER, 4 MAJOR, 4 MINOR, 3 NOTE. D1: DN1 needs a Readings table (A genome property, B report of an ungapped extraction, C alignment method). D2: the 73.6% single-difference share is post hoc and outcome-defined, and 72-76% is also the no-constraint share, so it identifies a class, not his pipeline. D3: the 1.16% of codons the column-paired extraction leaves out (129,092) are not bounded by L1b (0.56-0.85 if each held one or two nonsynonymous differences). D4: the gene-set credit to be stated with all numbers and no post hoc R1 label. Answered in `results/R4-L1b.md` "Review resolution"; where the two steelman reviews pulled apart the lead's rulings applied (registered wording stays registered; X1 under "Both"; no post hoc R1 grading of the credit). Integrated 2026-10-13: Day's credits (98.8% completeness, reproduced; five filters; strict-stack count reproduced under the literal stop filter) recorded.

## 2026-10-13 - Review #72 (steelman-critic, load-bearing tier): L1b
File: `results/REVIEW-R4-L1b-steelman-critic.md` (8c34996). 0 BLOCKER, 3 MAJOR, 7 MINOR, 4 NOTE. K1: the draft's post hoc narrowing of the registered CRITIC sentence is withdrawn (registered wording as written; X1 in a separate post hoc sentence). K2: X1 is the audit's own missed prediction (A4), credited to neither side. K3: the share-uniformity resemblance to Day's Q184 figures is split into whole-set and affected-gene shares (post hoc), stated at class level, with the no-constraint counterpoint; handed to L1c. Also: Q184 +0.003 gap recorded beside the DN3 credit; per-gene medians; robustness line under the tally (VS, VR, VL). Integrated 2026-10-13. Verdicts: DN1 pending/n/a/contradicted (reading-dependent, A sets the field); DN2 and DN3 contradicted; DN5 supported; no verdict value changed.

## 2026-10-13 - Review #73 (correctness, load-bearing tier): L1c (alignment method vs dN/dS)
File: `results/REVIEW-R4-L1c-correctness.md` (3429895). 0 BLOCKER, 2 MAJOR, 5 MINOR, 5 NOTE. Every table cell reproduced (179 + 143 + 270 cells by script) with two exceptions: kappa margin 0.02 is 0.015 at kappa-hat; "pN near 0.58" is about 0.60. Band CRITIC on both the registered and the amended rule; no arm broken. Rulings: 3(a) the amended `contested` is the result of record for Reading A, the registered value shown beside it ("invalid as registered (BLOCKER-1)"); 3(b) the docstring licenses `contested`, not `contradicted`, for DN6 Reading b. C1 (MAJOR): the x discriminator does not separate saturated runs from misalignment (x = 9.6 measured in the saturated cell, not <= 3); C2 (MAJOR): the indel-free bound on the clustering regime is stronger than stated for indel-free genes and nil for runs that coincide with indels. Answered by the post hoc `transfer-excl` run (6c5d8cf, 40e4021) and a rewritten regime section. Fix pass 140a69a. Integrated 2026-10-13.

## 2026-10-13 - Review #74 (steelman-day, load-bearing tier): L1c
File: `results/REVIEW-R4-L1c-steelman-day.md` (02b87c6). 0 BLOCKER, 4 MAJOR, 4 MINOR, 2 NOTE. D1: protein-guided arms re-pair Cactus-paired codons, so agreement with U0 is near automatic. D2: the genome alignment feeding U0 is itself a conservation-dependent step (new Reading d, bounded: cannot carry 0.80 or 0.65 unless the left-out 1.40% reads like unrelated sequence; a rise of order 10% open). D3: "realistic" and "stress" are the audit's labels. D4: the real genome is not shown to be outside the clustering regime where the mechanism acts. D5-D8: site-model dependence (0.271 becomes 0.385 at kappa-hat), tally, wording, fidelity in two readings. Does not claim 0.80 survives. DN6 `contested` is not to be strengthened until an external codon-aware pipeline from an independent chimp CDS is run. Reading d recorded as extended and not tested. Integrated 2026-10-13. **Note (MA-21 / MA-26 / O-26):** one agent wrote both L1c steelman reviews (#74 and #75), in sequence, Day side first, a token-saving choice by the lead; the critic-side file takes the correctness rulings as given.

## 2026-10-13 - Review #75 (steelman-critic, load-bearing tier): L1c
File: `results/REVIEW-R4-L1c-steelman-critic.md` (8742998). 0 BLOCKER, 4 MAJOR, 3 MINOR, 2 NOTE. K1: `contested` for the DN6 field rests on a reading wider than the quoted statement (b1 material `contradicted`; b2 mechanism and direction `contested`). K2: fidelity `misread` stands on the held CSAC text without simulation (BLASTZ genome alignment for the 13,454 genes, Clustal W only for 7,043) and U0 reproduces both figures of Day's "Published" row on the real list (0.219, 42.6%). K3: the size bound (2-6% on all genes, 1-4% on the real list, against 71% needed) is the headline. K4: the register-loss account is set against Day's table in its own section, "candidate" kept. K5-K7: transfer hit relabelled; audit's own coding error booked against the audit; amendment direction. Where the two steelman reviews conflicted both positions are recorded side by side as readings (RD), not put to the owner. Integrated 2026-10-13. **Note (MA-21 / MA-26 / O-26):** one agent wrote both L1c steelman reviews (#74 and #75), in sequence, Day side first, a token-saving choice by the lead; the critic-side file takes the correctness rulings as given.

## 2026-10-12 - Review #76 (pre-run design review, load-bearing tier): FMnull
File: `results/REVIEW-R4-FMnull-prerun.md` (017dea9; resolved by post hoc amendment 2, 408ba53, pre-run, no data seen). 0 BLOCKER, 10 MAJOR, 11 MINOR. Main points: the SOURCED M1 bracket is a constraint on the 1-Mb CV, not a rectangle; the 0.20 lower edge is a present-day DNM floor; Smith's slopes were applied downward only (10-Mb CVs); `score` did not take exposure or d; P4 and P5 are informed, not predictive. Accepted; amendment 2 added the AMENDED set with six calibration variants side by side and the symmetric classes. Registered numbers and P1-P8 unchanged.

## 2026-10-13 - Review #77 (correctness, load-bearing tier): FMnull
File: `results/REVIEW-R4-FMnull-correctness.md` (af8a960). Write-up `results/R4-FMnull.md`. 0 BLOCKER, 4 MAJOR, 8 MINOR, 6 NOTE. C1: the P4/P5 label bug dropped twenty cells (P5 reads 79/80 and 75/80 once fixed; registered cell set 60, not 80); C2: bounds at c = 1 were compared with measurements at exposure 0.54-0.64 (own-exposure bounds 1.32, 3.85, 21.8); C3: P8 (ii) held only because blocks and windows shared a grid (random phase 72.5 against the registered > 100); C4: R2 stated in one unit convention only. All accepted; fix pass 2802425 with post hoc `p45fix`, `simphase`, `fixpass`. No verdict value moves.

## 2026-10-13 - Review #78 (steelman-day, load-bearing tier): FMnull
File: `results/REVIEW-R4-FMnull-steelman-day.md` (5a36667). 0 BLOCKER, 6 MAJOR, 6 MINOR, 3 NOTE. D1: under R1, the most defensible reading, "more than 80" is true at W >= 1 Mb in all ten cells (it now leads the results, in the neutral Readings paragraph); D2: power of the check against block mechanisms (all eight non-dominant scenarios CRITIC or MARGINAL-IN; DAY needs 15 / 6.9 times the central index); D6: F2 phi_HC above the lambda_M = 0 bound at 1-10 kb, and S2 cannot fire for the planted models (a defect of the audit's criteria). Accepted in whole or in part; "or not at all" for the recorded description not adopted (K13).

## 2026-10-13 - Review #79 (steelman-critic, load-bearing tier): FMnull
File: `results/REVIEW-R4-FMnull-steelman-critic.md` (64c2dba). 0 BLOCKER, 7 MAJOR, 6 MINOR, 3 NOTE. K1: where the sentence is true it is never anomalous (14 cells, 112 set-cells: CRITIC 37, MARGINAL-IN 61, BELOW-NEAR 14, none above N_hi; index / N_hi 0.11-0.91); K4: lineage sharing (phi_H / phi_C 0.97-1.04 from 1 kb to 3 Mb); K3: pedigree DNM variation alone gives the measured 1-Mb dispersion; K9: six cells at 3-10 Mb above the Francioli-edge bound, which cuts against the critics' side. K11 (phi_cov result) not accepted; K7 (small-W reading is an extended reading) accepted. Where it conflicts with the Day-side review, the lead's rulings apply (rule RD; equal scrutiny).

## 2026-10-13 - Review #80 (combined, low-stakes tier by the lead's ruling, three sections; correctness, steelman-day, steelman-critic): L5
File: `results/REVIEW-R4-L5-combined.md` (d7f70ec). Write-up `results/R4-L5.md`. 0 BLOCKER, 7 MAJOR, 10 MINOR, 6 NOTE. No table number is wrong. C2: "E <= 1 at s <= 0.01" was printed as sums of exact binomial tails and "more than 15 orders of magnitude"; the simulation resolves only 24 to 184 events per cell (rule of three), so the claim rests on sweep-time arithmetic (restated, with a direct trajectory bound registered and run post hoc); C3: the stated direction of the V3 miss (bias toward Day's band) was not supported, and for the monomorphy of linked SNPs the formula runs the other way (0.90 explicit against 8.5e-5; reproduced post hoc, V3 miss itself a tail draw, 0.0093 against 0.0083 at n = 1,500); C4: the carrying sentences were not numbered quotes (now Q275-Q278; Q44 already held s = 1e-3); C5: the registered field flip to `contradicted` is withheld (weak-test caveat; reading R-c unresolved), `contested` with a Readings table; C6: the registered C1 and C1a parentheticals dropped; D5: two claim-file figures wrong by about two orders ("5.7", "4.8"; now 1,376 to 3,836 swept sites on the panel); K3: Day-side bullets that rested on the audit's own choices or errors moved to "Both" (the unreachable-band limit of the test stays on Day's side). Accepted all but a part of K3 and D6's vocabulary word (kept for R-a / R-b, never in the field). Fix pass 0b0431c; post hoc `l5_posthoc_v3.py` (c9f3d69, outputs 10dfbcb). No verdict value changes.

## 2026-10-13 - Review #81 (combined, low-stakes tier): Q93close (RH closeness test on Day's Q93)
File: `results/REVIEW-R4-Q93close-combined.md` (e5021ea). Write-up `results/R4-Q93close.md`. 0 BLOCKER, 1 MAJOR, 7 MINOR, 5 NOTE. All numbers verified, including independent recomputation of the roots and 15 cutoffs. MAJOR D1: the registered status-first selection picks W2 / Ne / Cc (cutoff 70, TRUE with slack, the "10,000" idle) over W4 / Ne / Cc (cutoff 20,000, CLOSE, located); both leading readings are now named, `dialectic` under either. MINOR: C2 W4 / Ne / Cc is Day's own N_e frame (not a stretch); C3 the proposed counter-rhetoric was false (any window under about 1 My works); C1 the docstring's 0.63 for F(4) is the audit's own slip (0.606 actual, P6 miss, script not edited); C4 the 19-of-25 row count is dominated by W4-W6; D2 the 7,000-year window is imported from Q96, licensed but not unique; K1 the window-free reading (false at every N) leads; K4 the band is on the cutoff, not on the value as in Q96. Answered in `results/R4-Q93close.md` (fix pass df9c6c6). Integrated 2026-10-13 under RD: Q93 tag reading-dependent (RH-29), value `dialectic`; no verdict moves.

## 2026-10-13 - Review #82 (combined, low-stakes tier on stated conditions): B2f (the "closed-form" F(T) = exp(−π²Nₑ/T) in the revised Zenodo 22903977)
File: `results/REVIEW-R4-B2f-combined.md` (e442d46). Write-up `results/R4-B2f.md`. 0 BLOCKER, 2 MAJOR, 11 MINOR, 7 NOTE. The diff of the old and new file and every computed value were confirmed independently (mpmath, 400 digits). MAJOR C2: the proposed claim node "B2f" duplicated B2a (one law counted twice); withdrawn, the readings go on B1e, "B2f" is the check id only. MAJOR D1: the write-up's own identity shows the derivation route Day describes is real (arcsine coordinate = Hard Limits' transform; the resummed eigen-expansion has his exponent in its leading term); credited, slip narrowed to the word "eigenvalue". MINOR: C1 B1 has three Statement quotes, not two; C3 two conventions for "within 25%" (44.2 on F/C, 34.3 on (F − C)/F; R1-basis gaps +48% / +440% / +615%); C4 `non-sequitur` under the literal reading must rest on Day's own F_X integral, not on audit-derived numbers, and the R1(i) step is a judgement; C5 external field mixed two readings; D2 no in-domain row; D3 the empty start is the paper's stated premise; D4 Day-side results to sit as high as the errors; K1 under the charitable reading the formula applies to none of the paper's inputs; K2 the new title needs an RH tag; K3 stale titles in the citing claim files; K4 the paper's own SD figure also contradicts the literal reading. Answered in `results/R4-B2f.md` (fix pass de3c1a2). Integrated 2026-10-13 under RD: B1e internal `pending` → `holds`, external `pending` → `contested`, fidelity `partial` unchanged (reading A sets the fields; B → non-sequitur / misread / contradicted); no verdict value on B1, B1a, B2 or B moves and no defeater is entered against them. Tier conditions: load-bearing (two further reviews) if such a verdict or defeater is changed on this check's strength, if Reading B is adopted as field-setting, or if Day derives a number from the formula.

## 2026-10-13 - Review #83 (correctness, three-review tier by D-23: verdict-field flip and a listed feeder of load-bearing nodes): VID-01-score
File: `results/REVIEW-R4-VID-01-score-correctness.md` (385c443). Write-up `results/R4-VID-01-score.md`. 0 BLOCKER, 4 MAJOR, 5 MINOR, 7 NOTE. C1: an attribution ("the host's own narration") the audit had struck three days earlier was asserted in the write-up, A4d and `quotes-critics.md` line 846; C2: that turn cannot corroborate reading (a) (the panellist speaks about 3.0 and GGR-13 is the reply disagreeing with him); C3: reading (a) governed A4d's headline although §RD line 202 bars an extended reading from setting the field (ruled R-9: (c) governs; moves the governing reading, so a fresh check, #86); C4: Q4 did not name which "Averaging Problem" gloss it tested (now both). MINOR-5 (1.015 for 1.03 +/- 0.02) declined under R-11: line 163 is the free row (1.029 +/- 0.022), line 164 the linked 1 M row. Lead rulings R-8..R-15 (D-24) 9699aa9; fix pass 88c444d; post hoc band 3d 83f4f4d.

## 2026-10-13 - Review #84 (steelman-day, three-review tier): VID-01-score
File: `results/REVIEW-R4-VID-01-score-steelman-day.md` (a22bd78). 0 BLOCKER, 4 MAJOR, 5 MINOR, 6 NOTE. M1/M2: score GGR-13 and GGR-14 as separate propositions (adopted; grade of (c) stays partial, regrade to `contradicted` declined, R-8) and carry every qualification on the Q3 recombination refinement (R-12: free recombination is Day's own stipulation; the one pre-registered linkage row failed; the tighter maps are post hoc; about 4,500 loci/M is an interpolation); M3: the three Open proposals all ran against Day nodes (rebalanced, R-15: A5h "In support: none located" qualified, GGR-11 entered in A4d's Responses, a Day-side defeater proposed); M4: the 1.015 citation (R-11). A4d `holds` and A5h unchanged.

## 2026-10-13 - Review #85 (steelman-critic, three-review tier): VID-01-score
File: `results/REVIEW-R4-VID-01-score-steelman-critic.md` (98b820a). 0 BLOCKER, 5 MAJOR, 5 MINOR, 6 NOTE. M1/M2: reading (c) keeps `partial` ("clean of the d coefficient" withdrawn; the "discriminates nothing" point overstated, 252,000/27,600 = 9.13 against a printed 8, a 12% gap A5e already records); M3: the audit's own third standing error against the critics from this source, recorded as such (R-13; C2's line 8 referred, not edited); M4: the stated ground for the Q3 no-move was wrong (G5 is the allele-count side, GGR-43 the fitness-variance side; GGR-43/44 placed at the top of "on point"); M5: the registered Q2 criterion is stricter than the audit's operative `contested` (MA-08; A5h external stays `pending`, Q2 not rescored, R-14). Band 3d checked post hoc (t=01:55:19, RH-34; not reached).

## 2026-10-14 - Review #86 (fresh-reviewer check of ruling R-9, narrow scope): VID-01-score
File: `results/REVIEW-R4-VID-01-score-R9-check.md` (13b0fc3). 0 BLOCKER, 0 MAJOR, 1 MINOR, 2 NOTE. R-9 is sound (the rule text and the transcript both support treating reading (a) as a different object, and the alternative construal reaches the same result; the registration's band 1b already named (c) as governing) and was applied faithfully; A4d `internal: holds` and the SCOPED finding are unchanged and the reading-dependent counts untouched. MINOR-1: stale self-locators (dropped at integration); NOTE-2: "partly accurate" is not in the fidelity vocabulary (normalised to `partial` where used as a value). Nothing blocks integration.
**Integrated 2026-10-14 (EVO-76 step 6).** One verdict field moved in the whole task: **Ge internal `pending` -> `holds`** (registered band 4a). A4d `holds` and A5h `arithmetic-error` / `pending` were tested and did not move. New critic-side node G6 (internal `pending`, no verdict).

## 2026-10-13 - Review #87 (correctness, load-bearing tier): L2
File: `results/REVIEW-R4-L2-correctness.md` (4b97637). Write-up `results/R4-L2.md`. 0 BLOCKER, 3 MAJOR, 3 MINOR, 5 NOTE. Run integrity, every h value and every score reproduced (B-MH, DISJOINT 0.256 < 0.284). MAJOR-1: PD-w ("governing lo >= 0.1") is reading-dependent (it fails if route (a) takes the authors' second baseline); readings R-a1..R-a4 added, R-a1 governs. MAJOR-2: run-time rule R-E2 dropped the registered mortality conjunct; disclosed, upward sensitivity added post hoc. MAJOR-3: the H8 placement sentence overreached between tested points; replaced ("whether Term 3 is exceeded by more than R1 anywhere inside the sourced interval is untested"). Fix pass 2026-10-14 (EVO-46): all accepted; no verdict value moves.

## 2026-10-13 - Review #88 (steelman-day, load-bearing tier): L2
File: `results/REVIEW-R4-L2-steelman-day.md` (74c5250). 0 BLOCKER, 3 MAJOR, 4 MINOR, 4 NOTE. SD-1: mapping A1 reads the audit's own hard-selection models as soft, so route (a) is not a validated estimator of h (stated in P7; the mirror weakness of M-b1 is recorded with the same weight); SD-2: critic-side credits built into the sensitivity design or post hoc withdrawn or labelled; SD-3: Day-favourable estimates in the same source (Table 4 country points, Table 5 Protestant [0.269, 0.418]) added, column 7 as reading R-a4, not governing; SD-6: side predictions relabelled as the audit's proxies (rule S). SD-7 accepted in part (PD-w in the one-line result, conditioned).

## 2026-10-14 - Review #89 (steelman-critic, load-bearing tier): L2
File: `results/REVIEW-R4-L2-steelman-critic.md` (333afc0). 0 BLOCKER, 2 MAJOR, 3 MINOR, 7 NOTE. MAJOR-1: neither mapping recovers the model's h from the model (M-b1 returns (R-1)/R at every h; A1 reads h = 1 as compensated), so L2 sourced proxies, not h: "sourced h" replaced by "sourced proxies for h" in the placement sentence and the parameters.yaml proposal. MAJOR-2: Hancock (GG-26) was scored on a premise his words do not state; readings G-a (most defensible), G-b, G-c given, L2 does not test it. MINOR: female-only indices bias M-b1 upward (opposite bound recorded); Nunney credit removed from the Day side; per-route positions added to the H8 sentence. No steelman conflict needing a lead ruling (none recorded).
**Integrated 2026-10-14 (EVO-47).** No verdict value or governing reading moved. Placement sentences added to H, H5 and H8; one reading-dependent score (PD-w), no verdict field.

## 2026-10-13 - Review #90 (correctness, three-review tier by D-23: registration carries a verdict-field flip): B1e-Q2
File: `results/REVIEW-R4-B1e-Q2-correctness.md` (4687b06). Write-up `results/R4-B1e-Q2.md`. 0 BLOCKER, 4 MAJOR, 2 MINOR, 4 NOTE. No wrong numbers. C1: tier is three reviews because the registered X line carries a flip; C2: the P7 miss (band X) traces to float x against exact-decimal x, and the registered coef_err 0.0 contradicts a mathematical difference, so ruling (b) recommended; C3: P4 is an identity (integration by parts), "severe" withdrawn; C4: the P6b clause leaves R-A's external rationale (it tests Wright-Fisher exclusivity); C5: the C12 locator is §2.1 p.3, not "Appendix"; C6: C13 added. Answered in `results/R4-B1e-Q2.md` (fix pass 3c9df34, EVO-11). Integrated 2026-10-18 (EVO-12) as bookkeeping only: no verdict value or governing reading moved.

## 2026-10-13 - Review #91 (steelman-day, three-review tier): B1e-Q2
File: `results/REVIEW-R4-B1e-Q2-steelman-day.md` (13c8961). 0 BLOCKER, 3 MAJOR, 4 MINOR, 3 NOTE. D1: R-A external proposed `supported` (P4 is an equivalence, P6b tests exclusivity); D2: X to `misread` is outside the rule's definition of `misread`, ruling (b); D3: B6's next sentence fits R-A, QB's context is at least mixed. MINOR D5 (circularity point fits Chalub's presentation), D6 (R-A fidelity basis), D7 (R-C `partial` / `supported`). The D1 / SC1 conflict is **not ruled** (lead; D-24). Answered in the fix pass 3c9df34; open rulings listed in the write-up's "Open".

## 2026-10-13 - Review #92 (steelman-critic, three-review tier): B1e-Q2
File: `results/REVIEW-R4-B1e-Q2-steelman-critic.md` (bcced0f). 0 BLOCKER, 4 MAJOR, 2 MINOR, 2 NOTE. SC1: R-A external proposed `contradicted` (the classical solution's own outflux at x = 1 integrates to the initial mean; P5's free splits need non-local booking); SC2: P5 is an identity, booking qualifier; SC3: Chalub's second law is conservation of ϕ, the diffusion's own function; SC4: QB's own paragraph puts it under R-B; concurs on ruling (b) for P7. The SC1 / D1 and SC4 / D3 conflicts are **not ruled** (lead; D-24; a ruling that moves QB's governing value needs a fresh-reviewer check before integration). Answered in the fix pass 3c9df34.

## 2026-11-01 - Review #93 (correctness, D-23 tier): L3
File: `results/REVIEW-R4-L3-correctness.md` (8432a1c). Write-up `results/R4-L3.md`. 0 BLOCKER, 0 MAJOR, 4 MINOR, 6 NOTE. Run integrity, all seven fits, every threshold, band B5, move row B5 and all 13 prediction scores reproduce to printed digits. MINOR-1: the hand-patched `sites.vcf.gz` (run stands; host provenance record incomplete, closed separately by 8a55574, EVOA-12); MINOR-2: GOV rests on the upper-case-AA = high-confidence reading and the registered README quote is not on record (S4 also gives B5); MINOR-3: the F = `pending` case was not stated in the proposal table (covered: no move by L3 alone); MINOR-4: MC upper bounds above alpha = 1 are registered behaviour (b > 0 and c < 0 together). Answered in fix pass e5e1a7d.

## 2026-11-01 - Review #94 (steelman-day, D-23 tier): L3
File: `results/REVIEW-R4-L3-steelman-day.md` (fb8b66d). 0 BLOCKER, 2 MAJOR, 5 MINOR, 8 NOTE. D1: B5 is the best outcome the design could realistically give Day (B6 needed P about -0.107), so "no band below B5" is not a critic point; D2: L3's corrected alpha lands on Gaya-Vidal's DAF >= 60% value (0.002), so the large MK correction is not a point against it (honest limit: the >= 80% class is 0.020, about h); D3: strong-effect substitutions are a subset, so the low point is consistent with the strong-only reading too (no move; weakened by HM7); D4-D7: R2 wording, strike wording, Q2/Q8 miss as a plain fact, pooled high-frequency bins. Answered in fix pass e5e1a7d. No band, move row or verdict moves.

## 2026-11-01 - Review #95 (steelman-critic, D-23 tier; serves as the critics' section under D-40): L3
File: `results/REVIEW-R4-L3-steelman-critic.md` (eb593b4). 0 BLOCKER, 2 MAJOR, 4 MINOR, 4 NOTE. SC1: B5 does not discriminate Day's ceiling from the critics' neutral-theory position, so "DS hit / CS miss" is not a Day win (resolved: non-exclusion wording); SC2: the critics' strongest case is the weakly adaptive component aMK leaves uncorrected (Uricchio: 72% of alpha 0.135; ABC-MK 0.135 against aMK 0.076 on the same samples), added to section 6 and section 8; SC3-SC6: pipeline spread (up to 0.096) weakens L3 as much as the 0.076 line; L3's Dn 28,565 against Uricchio's NS 29,925 (0.955x); the counts at the bootstrap upper bound (Dn_own 2,631, 13.8x G1); Day credit narrowed to coding sequence. Answered in fix pass e5e1a7d. Lead rulings R1-R6 in `briefs/A2e-analyst-2.md` (19abd40); no further L3 review (D-40).
**Integrated 2026-11-01 (EVOA-13).** No verdict field moved. A2e external stays `pending` (R4-L3 section 6: no move against `pending` by L3 alone); L3's licensed value on its own evidence is `contested` (B5). "aMK baseline (alpha 0.076) 4.4x" struck (B5, as registered).

## 2026-11-01 - Review #96 (combined, D-40): A2e-fidelity
File: `results/REVIEW-R4-A2e-fidelity-combined.md` (61fc014). Write-up `results/R4-A2e-fidelity.md` (criterion 0fd4581, write-up 0f8f64a). 0 BLOCKER, 2 MAJOR, 10 MINOR, 9 NOTE (correctness 1 MAJOR, 4 MINOR, 3 NOTE; Day side 1 MAJOR (the steelman of MAJOR-1), 2 MINOR, 3 NOTE; critic side 0 MAJOR, 4 MINOR, 3 NOTE). MAJOR-1: rule C was not tried against the reference list (Lenski 2023, l.732-733, no in-text call) for U6; MAJOR-2 (Day side): if that entry counts, K3's stop rule gives `pending`. Proposed `fidelity: unverifiable` licensed with changes; the critic side found no route to `partial` or `misread` on held material. Conflict 1 ruled once by the lead in `briefs/A2e-analyst-4.md` (an uncalled reference-list entry is not a citation under rule F; the `pending` reading is recorded, not taken).
**Fix pass 1 da89938 (EVOA-16, 2026-11-01):** every MAJOR and MINOR answered in section 8; value unchanged. **Integrated 2026-11-01 (EVOA-17).** A2e fidelity `pending` -> `unverifiable`, **subject to owner approval**. Owner-card lines (a)-(c) from the review are not applied.

## 2026-11-26 - Review #97 (combined, D-40): B3-internal
File: `results/REVIEW-R4-B3-internal-combined.md` (38e19ef). Write-up `results/R4-B3-internal.md` (26dabc8). 0 BLOCKER, 5 MAJOR (K-1 shares C-1's fix: 4 distinct), 4 MINOR, 4 NOTE (correctness 2 MAJOR, 2 MINOR, 1 NOTE; Day side 1 MAJOR, 1 MINOR, 2 NOTE; critic side 2 MAJOR, 2 MINOR, 1 NOTE). C-1/K-1: RD as written does not rank joinings of an umbrella's quotes, so the proposed `holds` was not licensed; `pending` is. D-1 (R-b is an extended reading, so `holds`) against C-1/K-1 ruled once by the lead in `briefs/B3-analyst-2.md` (177c68f): proposal becomes `pending`; D-1 and the SCOPED route declined.
**Fix pass 1 4360f38 (EVOA-56, 2026-11-26):** every MAJOR and MINOR answered in the write-up's Review resolution; value `pending`. **Integrated 2026-11-26 (EVOA-57).** No verdict field moved. B3 internal stays `pending`; comment and Readings table only.

## 2026-11-26 - Review #98 (combined, D-40): E5-external
File: `results/REVIEW-R4-E5-external-combined.md` (cf1fbf1). Write-up `results/R4-E5-external.md` (cbf1e5f; registration `e5_external.py` 4cfe7e5, run raw 0bfdfbf). 0 BLOCKER, 2 MAJOR, 8 MINOR, 5 NOTE (correctness 0 MAJOR, 3 MINOR, 2 NOTE; Day side 1 MAJOR, 3 MINOR, 1 NOTE; critic side 1 MAJOR, 2 MINOR, 2 NOTE). `supported` (A2 | G5) licensed with changes: scope note required. D-1 (the record favours a cross-clade pair) against K-1 (`contested` would re-score a registered band, hard rule 5) ruled once by the lead in `briefs/E5-analyst-3.md` (7899b32): `supported` as registered, with a scope note.
**Fix pass 1 3269481 (EVOA-62, 2026-11-26):** every MAJOR and MINOR answered; value `supported`. **Integrated 2026-11-26 (EVOA-63).** E5 external `pending` -> `supported`, scoped (`verdict_scope.external`).

## 2026-11-26 - Fix pass 4971d70 on R4-F1a (answers #20 and #24; F1a-operator-1)
Write-up `results/R4-F1a.md`, "Review resolution (fix pass, 2026-11-26)"; brief `briefs/F1a-analyst-1.md`; lead-approved in EVOA-65. Answers every MAJOR and MINOR of #24 (`REVIEW-R4-F1a-independent.md`) and #20 (`REVIEW-R4-F1a-combined.md`) by id. I-MAJOR-1 accepted: the run is an engine-vs-Kimura check at 4Ns = 40, with the counts fixed by U_b, so "consistent with", not "supports"; registered predictions and the "met" line stay as written. I-MINOR-1 / C-NOTE-1 (dispersion 1.53 at k = 100): the overlap explanation is withdrawn (per-replicate counts not stored; the engine's fixations are independent Poisson, so overlap does not correlate loci) and the excess is recorded as unexplained, not shown. Other MINORs accepted (in-transit column approximate, only 4Ns = 40 matched, width factor stated, human supply not shown). No rerun, no new script. **Integrated 2026-11-26 (F1a-operator-1).** F1a `status` `extracted` -> `reviewed`; no verdict value or comment moved.

## 2026-12-11 - Review #99 (combined, D-40): F8d (M-126)
File: `results/REVIEW-R4-F8d-combined.md`. Write-up `results/R4-F8d.md` (c0f99c1; registration `f8d_m126_island.py` adb7838, raw e00bf70). 0 BLOCKER, 3 MAJOR, 8 MINOR, 8 NOTE; changes requested. Day-side DS-2/DS-4 (latency reading and field reading) against critic-side CS-1/CS-3 (too little gene flow is the obstacle; Ne double-count) ruled once by the lead in `briefs/F8d-fix-pass.md`: field reading L-a, L-b contradicted with a rule N candidate, DS-2 materiality post hoc with the CS-3 reply beside it.
**Fix pass 49ee161 (2026-12-11):** every MAJOR and MINOR answered; no registered number, band or outcome changed. **Integrated 2026-12-11:** no claim node rests on M-126, so no verdict field moved; M-126 object records `evidence: [R4-F8d]` (tier T2 -> T4) and the readings.

## 2026-12-10 - Review #100 (combined, D-40): F8b (M-506)
File: `results/REVIEW-R4-F8b-combined.md`. Write-up `results/R4-F8b.md` (5bf6337; registration `f8b_m506_reachability.py` 836ab5c, raw d76be26). 0 BLOCKER, 3 MAJOR, 5 MINOR, 6 NOTE; changes requested; no wrong numbers, every registered call and the stop decision right. MAJORs: D1 (Day named supply as the most important omission), K1 (in-model improbability is a property of the inputs, Scenario 1 included; audit's finding, no side credit), K2 (margin in supply units about 3x, not three orders). The steelman sections did not conflict. Open R1(i) question ruled by the lead in `briefs/F8b-fix-pass.md`: the waiting-time omission is a slip-ledger entry, not an error.
**Fix pass 738e54b (2026-12-10):** every MAJOR and MINOR answered; no registered number, band or verdict value changed; post hoc numbers in `f8b_posthoc_fixpass.py`. **Integrated 2026-12-10:** no E2 verdict field moved; M-506 resolved by arithmetic with its scope note and `evidence: [R4-F8b]`; slip S-F8b-1; the lead's R1 precedent text is proposed only (verdict rule not edited).

## 2026-12-11 - Review #101 (combined, D-40): F8c (M-105)
File: `results/REVIEW-R4-F8c-combined.md`. Write-up `results/R4-F8c.md` (registration `f8c_m105_overlap_sweep.py` bd1ff93, raw c3338be). 0 BLOCKER, 2 MAJOR, 8 MINOR, 8 NOTE; changes requested; every registered number, band and hit/miss call reproduces. MAJORs: D1 (under the hazard reading the critic band C rests on Day's d acting on s; Ne scaling alone misses all three V1 cells, so critic credit there is for the diffusion form only), K1 (per-generation s is the field reading for the evo005 sentence, since Day derives his s from Tataru's N_e s / N_e). The two steelman sections conflicted on the reading of s; ruled once by the lead in `briefs/F8c-fix-pass.md` (D1 and K1 together, rule RD, both readings recorded). R1 wording ruled: on Day's stated 0.80 the move is 20.0%.
**Fix pass 5aef84f (2026-12-11):** every MAJOR and MINOR answered; no registered wording or verdict value changed; post hoc numbers in `f8c_posthoc_fixpass.py` (3cba873, run f748b20); evo005 re-fetched, no number downstream of 18,310. **Integrated 2026-12-11:** no A4c verdict field moved (internal `pending`, fidelity `unverifiable`, external `pending`); M-105 evidence `R4-F8c` (tier T4), readings recorded with a `reading-dependent:` note; slips S-F8c-1 and S-F8c-2; `evo005@LNone` locator replaced.

## 2026-12-11 - Review #102 (combined, D-40): L5-C1a (M-301)
File: `results/REVIEW-R4-L5-C1a-combined.md`. Write-up `results/R4-L5-C1a.md` (registration `l5_c1a_randsnp.py` 1c6e983). 0 BLOCKER, 0 MAJOR, 12 MINOR, 7 NOTE; accept after fix pass. Every registered number, band and call reproduces. Lead rulings in `briefs/L5-C1a-fix-pass.md`: L1 (row (iv) `pending`), D1 (both readings of "such bias" recorded, rule RD), C2, K1-K3, D2.
**Fix pass 0f017db (2026-12-11):** every MINOR and NOTE answered; no registered wording, band or verdict value changed; post hoc numbers in `l5_c1a_posthoc_fixpass.py` (a876c7c, output `raw/l5c1a_posthoc_fixpass.out`). **Integrated 2026-12-11:** no C1a or C1 verdict field moved (C1a external `contested`, C1 `supported`); C1a Readings row (iv) `pending` under both readings; M-301 evidence `R4-L5-C1a` (status open, not resolved); K2 (sensitivity set tilted against a CRITIC band) in the methods ledger.

## 2026-12-11 - Review #103 (combined, D-40): F8e (M-505 sensitivity)
File: `results/REVIEW-R4-F8e-combined.md` (a07473c). Write-up `results/R4-F8e.md` (registration `f8e_m505_dfe.py` 33f744e). 0 BLOCKER, 2 MAJOR, 10 MINOR, 8 NOTE; every registered number reproduces. Lead rulings in `briefs/F8e-fix-pass.md` (C-1: the E-C licence is applied to the direction only; D-1 accepted).
**Fix pass 2b86193 (2026-12-11):** every MAJOR and MINOR answered; no registered wording or score changed; post hoc numbers in `f8e_posthoc_fixpass.json`. Block R filled by the registered `compare` stage (ace3d5c, 5c7d829): R-SENS-003. **Integrated 2026-12-11:** no verdict field moved (registration s5 "VERDICT MOVES: none"); M-505 evidence `R4-F8e`, status unchanged (blocked).

## 2026-12-11 - Review #104 (combined, D-40): F8a (M-505, M-604)
File: `results/REVIEW-R4-F8a-combined.md` (1636dc3). Write-up `results/R4-F8a.md` (registration `f8a_m505_m604.py` 2e902fa; pre-run post hoc 7827def). 0 BLOCKER, 3 MAJOR, 10 MINOR, 8 NOTE. Lead rulings in `briefs/F8a-fix-pass.md` (C-1: field takes reading (a), soft S-C reading-dependent; C-3: hard arm H-U).
**Fix pass c76ee7f (2026-12-11):** every MAJOR and MINOR answered; registered scores and printed bands unchanged; post hoc numbers in `f8a_posthoc_fixpass.py` (fb07eb2, committed before its run). Note: the pre-registration claim rests on local-only worktree commits (tags `f8a-prereg-worktree-9c10abb`, `f8a-posthoc-worktree-8d572fa`; pushed to origin 2026-12-11 on owner approval; R4-F8a ruling 3); their dates are author-set, so "registered, then run" is still not independently timestamped. **Integrated 2026-12-11:** no verdict field moved (the lead declined a move of the 230-cap statement toward `contradicted`: N = 1e4, other DFEs and epistasis untested).

## 2026-12-11 - Review #105 (combined, D-40): L5b (PH-2, Day's zero at weak s)
File: `results/REVIEW-R4-L5b-combined.md` (c83044d). Write-up `results/R4-L5b.md` (registration `l5b_ph2_weak_s.py` 7f56d86; outputs ef316ef). 1 BLOCKER, 4 MAJOR, 9 MINOR, 5 NOTE (correctness 1/1/4/3; Day side 2 MAJOR restating C-1 and C-2, 2 MINOR, 1 NOTE; critic side 1 MAJOR, 3 MINOR, 1 NOTE); no wrong numbers; verdict: changes requested. **BLOCKER C-1 accepted (lead ruling): the trajectory bound TB is not valid for counts summed over kept sweeps, so PH-2 is not excluded and every band is as computed, not established; stage 1 is inconclusive.** C-2 (Rd-P worded >90% is MIXED at 1e-3) accepted, both readings recorded under rule RD. Lead rulings in `briefs/L5b-fix-pass.md` (f094553).
**Fix pass 2e92382 (2026-12-11):** every MAJOR and MINOR answered; registered scores not rescored; post hoc numbers in `l5b_posthoc_fixpass.py` (6f35926). **Integrated 2026-12-11:** no verdict field moved (C external `contested`; R-a and R-b `contradicted` (scoped), comment "not settled by stage 1; stage 2 needed (validation must change)"; C1, C1a unchanged); PH-2 back to an open post hoc figure; B71 open, stage 2 not registered.

## 2026-12-11 - Review #106 (combined, D-40): F8f Arm L (hard-selection capacity)
File: `results/REVIEW-R4-F8f-L-combined.md` (5c8b4df). Write-up `results/R4-F8f-L.md` (registration `f8f_m604_scale_load.py` c2a8853; raw files of record 2909ac4). 0 BLOCKER, 2 MAJOR, 9 MINOR, 10 NOTE (correctness 1 MAJOR, 4 MINOR, 6 NOTE; Day side 1 MAJOR, 2 MINOR, 2 NOTE; critic side 0 MAJOR, 3 MINOR, 2 NOTE); wrong numbers: none; one wrong locator (K6). K1 (MAJOR, files of record): raw files are those committed in 2909ac4; the post hoc extension 3e0079b saves `f8f_L_ext_*` and is part of no score. D1 (MAJOR, Day side): L-N was previewed by reach run `L_map`, so its severity is comparable to S61's H6-D; **the L-N move toward `contradicted` is HELD (lead ruling, applied symmetrically), not integrated, until Arm S is written up; the F2 / Gc decision is taken once for F8f as a whole.** Engine finding: Arm L tests capacity (load), not throughput interference (throughput / demand 0.94-1.02 in all 13 series). Registered scores: DAY-L miss, DAY-61 hit, CRIT-L hit, PL1 to PL6 hit, PL7 miss.
**Fix pass ce46d2b (2026-12-11):** every MAJOR and MINOR answered; no number or verdict value changed. **Integrated 2026-12-11 (record only):** no verdict field moved; F2 and Gc claim files gain a one-line pointer only; F8f F2/Gc decision pending Arm S.

## Unlogged reviews and ruling checks, entered 2026-12-11 (pass ix, MA-44; bookkeeping, no verdict set)
These 16 files existed but were not in this log. Counts are read from each file's own count line or headings. The eleven in `research/checks/` are logged at their current paths (not moved). No file below is a numbered review; the numbered log's "0 BLOCKER" statements stay true of the log only. Three BLOCKERs exist only here (B-internal reviews, EVO-73, EVO-82).

| File (path under `research/checks/`) | Date | Kind | BLOCKER | MAJOR |
|---|---|---|---|---|
| `REVIEW-R4-B-internal-correctness-2.md` | 2026-10-13 | O-5 correctness | 1 | 2 |
| `REVIEW-R4-B-internal-steelman-day.md` | 2026-10-13 | O-5 steelman, Day | 1 | 2 |
| `REVIEW-R4-B-internal-steelman-critic.md` | 2026-10-13 | O-5 steelman, critics | 0 | 2 |
| `REVIEW-R4-A2e-external-correctness-2.md` | 2026-10-13 | O-5 correctness | 0 | 2 |
| `REVIEW-R4-A2e-external-steelman-day.md` | 2026-10-13 | O-5 steelman, Day | 0 | 3 |
| `REVIEW-R4-A2e-external-steelman-critic.md` | 2026-10-13 | O-5 steelman, critics | 0 | 2 |
| `results/REVIEW-R4-L5-steelman-day.md` | 2026-10-13 | L5 D-23 steelman, Day | 0 | 1 |
| `results/REVIEW-R4-L5-steelman-critic.md` | 2026-10-13 | L5 D-23 steelman, critics | 0 | 6 |
| `REVIEW-R4-B-internal-ruling-check.md` | 2026-10-14 | ruling check (EVO-73; B-R4..) | 1 | 1 |
| `REVIEW-R4-B-internal-ruling-check-2.md` | 2026-10-14 | ruling check 2 | 0 | 6 |
| `REVIEW-R4-A2e-external-ruling-check.md` | 2026-10-14 | ruling check (A-R5) | 0 | 2 |
| `REVIEW-R4-L5-C-external-ruling-check.md` | 2026-10-14 | ruling check (L-R2, L-R5) | 0 | 3 |
| `REVIEW-R4-L5-C-ruling-check-2.md` | 2026-10-14 | ruling check 2 (EVO-82; L-R11..L-R15) | 1 | 3 |
| `results/REVIEW-R4-B1e-Q2-ruling-check.md` | 2026-10-18 | ruling check (B-R32) | 0 | 1 |
| `results/REVIEW-R4-FMnull-S4-correctness.md` | 2026-10-19 | correctness | 0 | 1 |
| `results/REVIEW-R4-FMnull-S4-steelman-day.md` | 2026-10-19 | steelman, Day | 0 | 2 |

BLOCKER/MAJOR resolution audit (2026-12-11, a8c4fab): `docs/research/criticality/unlogged-blockers-2026-12-11.md`. 3 of 4 BLOCKERs answered (B-internal x2 by 54adad7/722769f; EVO-73 by B-R11..B-R13, 722769f). **EVO-82 BLOCKER-5 open** (claim C external, value `contested`; ROADMAP B72). MAJORs (39): 24 answered, 3 provisional, 12 open (EVO-82 x3, EVO-83 x5, EVO-74 x1, FMnull-S4 x3).

Resolved 2026-12-11: the FMnull-S4 critic-side steelman exists (`2ff3719`) and the three reviews are entered together as #107 below (hard rule 1 met).


## 2026-12-11 - Review #107 (three review files, D-40 exception: the two steelmen and the correctness review were queued separately): FMnull-S4
Files: `results/REVIEW-R4-FMnull-S4-correctness.md` (c2ae429), `-steelman-day.md` (9cf7521), `-steelman-critic.md` (2ff3719). Write-up `results/R4-FMnull-S4.md` (registration `48241c7`, operationalised `75743af`, script `fmnull_s4.py`). 0 BLOCKER, 6 MAJOR, 12 MINOR, 10 NOTE (correctness 0/1/4/5; Day side 0/2/4/3; critic side 0/3/4/2). Chief findings: correctness MAJOR 1, the planned P4 pairing was not realised, so P4's direction claim is withdrawn (scored as registered); Day MAJOR 1, a wide band was used to discount the one cell above it, so the width argument is removed and the governing cell is stated both ways (2.55 combined SE above the edge corner, 3.93 on F3; 0.39 of the DAY threshold); Day MAJOR 2 and critic MAJORs 2 and 3, post hoc readings of the governing cell by both sides go in a labelled post hoc section 6 and not in the headline or verdict reasoning, and "S4 detects only half-genome blocks" is the class rule, not a data limit; critic MAJOR 1, Scally 2012 fidelity (section 6a: no significant difference between ((H,G),C) and ((C,G),H), ILS variation beyond a genome-wide neutral model at 1 Mbp). Both steelman sections have equal depth (hard rule 1). **Lead rulings 1-6** are in `briefs/FMnull-S4-fix-pass.md` (`50895ab`). **O-34 note:** these rulings were made on a load-bearing field (ROOT-FM) and no fresh check of them exists; O-34 is open. **Fix pass add0ba6 (2026-12-11):** every MAJOR and MINOR answered, no verdict value changed. **Integrated 2026-12-11:** no verdict field moved (governing S4-MARGINAL; FM10 internal `pending`, external `contested`; FM3 untouched); Scally sentences verified against the Europe PMC text and filed as SCAL-1..3.
