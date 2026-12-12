# Check Results Log (THROWAWAY research checks)

Each entry lists: the script, its seed, what was predicted before the run, what came out, and the review status. A result counts only after it passes review (see `REVIEW.md`).

Run any script with:
```
research/.venv/bin/python -I research/checks/<script>.py
```
Each script adds its own directory to `sys.path`, so `-I` works from any directory. (Fixed after review #2.)

## B0 — Textbook baselines · `baseline_textbook.py` (seed 20261007) · ALL PASS
| Check | Simulated | Target | z |
|---|---|---|---|
| B0.1 neutral P_fix, N=50 | 0.009893 | 0.01 | −0.69 |
| B0.1 neutral P_fix, N=200 | 0.00246 | 0.0025 | −0.51 |
| B0.2 conditional mean t_fix / N, N=50 | 3.908 | 3.980 (diffusion at p=1/2N; exact chain 3.935) | −2.15 |
| B0.2 conditional mean t_fix / N, N=200 | 4.006 | 3.995 | +0.16 |
| SD of t_fix / N | 2.105, 2.108 | ≈2.15 (diffusion) | — |
| B0.3 Kimura u, N=100, s=0.01 | 0.019995 | 0.020171 | −0.56 |
| B0.3 Kimura u, N=500, s=0.01 | 0.019745 | 0.019801 | −0.18 |
| B0.3 Kimura u, N=1000, s=0.005 | 0.010225 | 0.009950 | +1.22 |
| B0.5 neutral k at equilibrium, N=50 | 0.05018 | U=0.05 | +0.13 |
| B0.5 neutral k at equilibrium, N=200 | 0.04964 | U=0.05 | −0.64 |

**Notes**
- Review #2 corrected the B0.2 target from a flat 4N to the diffusion value at p=1/(2N). Against the exact chain (3.935N) the N=50 z is about −0.8. Resolved.
- B0.5 holds at both N values, consistent with k = U for any N.

## B0.4 / F — Fixation time of a beneficial mutant · `beneficial_fix_time.py` (seed 7)
**Prediction:** simulated t_fix ≈ the Kimura–Ohta diffusion integral (tolerance 5%), and Day's (2/s)ln(2N) overshoots both.

**Result:** confirmed. Simulation and diffusion agree within the 5% tolerance (SE ≈ 0.4–0.7%; review #2 also checked against the exact chain). (2/s)ln(2N) overshoots by 1.6–2.2× across the tested range.

*Correction (review #2):* the stochastic asymptote is (2/s)(ln(**4**Ns)+γ), not ln(2Ns). The column below uses the corrected form.

| N | s | 2Ns | sim | diffusion | (2/s)ln2N | (2/s)(ln4Ns+γ) |
|---|---|---|---|---|---|---|
| 500 | 0.01 | 10 | 698±3 | 703 | 1382 | 715 |
| 1000 | 0.005 | 10 | 1405±9 | 1407 | 3040 | 1429 |
| 2500 | 0.01 | 50 | 1043±6 | 1033 | 1703 | 1036 |
| 5000 | 0.01 | 100 | 1177±7 | 1173 | 1842 | 1175 |
| **10⁴ (Day's)** | **0.001** | **20** | — | **8,480** | **19,807** | 8,532 |

**Interpretation**
- **Fidelity:** (2/s)ln(2N) is a standard deterministic sweep-time approximation, so Day uses it legitimately. It does, however, overstate the mean time of an allele *conditioned on fixing* by about 2.3× at his parameters.
- **Scope:** this number is a *latency*, the time for one allele to fix. Whether latency limits *throughput*, the number of fixations per unit time, is a separate question; see B1 and F1.
- **Input dispute:** separately, Day's s = 0.001 comes from Zeng 2021. Per the pass-1 fidelity ledger that paper estimates negative selection, not beneficial effects. Pending verbatim check.

## B1 — Empty vs full "pipeline" · `b1_start_state.py` (seed 11)
**Setup:** N=100, U=0.5 per generation, 60 replicates, T up to 20N.

**Predictions**
- **P1:** with an empty start, the simulation matches U∫F_X, which is Day's formula, approaching U(T−4N).
- **P2:** with an equilibrium start, the simulation matches U·T.

**Result:** both predictions confirmed at every T.

| T | U·T | Day: U∫F_X | Empty start (sim) | Equilibrium start (sim) |
|---|---|---|---|---|
| 200 | 100 | 2.6 | 2.8 ± 0.2 | 99.3 ± 1.5 |
| 400 | 200 | 41.6 | 41.3 ± 0.8 | 198.5 ± 2.0 |
| 1000 | 500 | 304.5 | 304.4 ± 1.8 | 501.0 ± 3.3 |
| 2000 | 1000 | 802.7 | 802.5 ± 3.4 | 1005.1 ± 4.3 |

**Interpretation**
- *Review #2 note:* the empty-start simulation is Poisson thinning of independent trajectories, so it matches U∫F by construction. It verifies the code, not anything deep about Day's claim. The two vacuous grid points (T ≤ 100) were removed, and burn-in was raised to 20N.
- **Internal validity of Day's E[F(T)]: HOLDS** as mathematics. For an empty starting population his formula is exact.
- **Caveat:** an empty pipeline means zero standing heterozygosity. That contradicts observed human diversity, so the empty start is a *counterfactual boundary case*, not a realistic scenario. This framing came from steelman review C1.
- **The key question is external:** was the ancestral population's pipeline empty or full at the split? The standard view is that it was full, because the ancestor was a long-standing population.
- **Day's strongest remaining argument** would be that demographic change partially emptied the pipeline. → New sub-check **B1b**: test bottleneck and expansion histories.

## B3 — N vs Nₑ · `b3_N_vs_Ne.py` (seed 13)
**Setup:** exchangeable Cannings model, M=400 gene copies, 10⁶ replicates. Nₑ is lowered by raising the variance in offspring number.

**Predictions**
- **P1:** P_fix = 1/M for every Nₑ.
- **P2:** t_fix scales with Nₑ.

**Result:** both predictions confirmed.

| Variance σ² | Nₑ | P_fix (sim) | 1/(2N) | Day: 1/(2Nₑ) | t_fix / Nₑ |
|---|---|---|---|---|---|
| 1.00 | 200 | 0.00250 | 0.00250 | 0.00249 | 3.98 |
| 1.25 | 160 | 0.00252 (z=+0.50) | 0.00250 | 0.00312 | 3.95±0.04 |
| 1.99 | 100 | 0.00257 (z=+1.34) | 0.00250 | 0.00498 | 3.97±0.04 |
| 4.94 | 40 | 0.00248 | 0.00250 | 0.01235 | 4.01 |
| 10.70 | 19 | 0.00257 | 0.00250 | 0.02676 | 4.07 |

**Interpretation**
- **Day is right on time:** Nₑ sets the *timescale* of fixation.
- *Review #2 note:* in this model P_fix = 1/M is a theorem (allele frequency is a martingale), so the simulation verifies the code and illustrates the theorem.
- **Day is wrong on probability (provisional, pending verbatim quotes and B3b):** in an exchangeable model, Nₑ does not set the fixation *probability*. So k = μN/Nₑ fails *in this model class*.

**Open fairness sub-check B3b.** Day's k = 0.743μ invokes Balloux & Lehmann 2012: fluctuating N combined with overlapping generations. That is a non-exchangeable, time-varying setting, where the neutral rate *can* differ from μ per generation. B3b must test that setting before B3 receives a final verdict.

## B2a — Hard Limits tail exp(−π²Nₑ/G) · `b2a_hard_limits_chain.py` (exact WF Markov chain, no randomness)
**Prediction:** Day's exponent is the correct leading-order short-time asymptotic. From the arcsine transform y=arccos(1−2p) (variance 1/(2N) per generation, path length π), (G/N)·ln F_cond → −π².

**Result.** The exponent is **consistent with −π²**. Review #3 took the right limit order: N → ∞ at fixed r = G/N first, then r → 0. Values of r·ln F_cond at N = 100 / 400 / 1600:

| r = G/N | N = 100 | N = 400 | N = 1600 | limit |
|---|---|---|---|---|
| 0.25 | −7.75 | −8.19 | −8.33 | ≈ −8.4 |
| 0.5 | −7.03 | −7.31 | −7.40 | ≈ −7.45 |
| 1 | −5.78 | −5.94 | −5.99 | ≈ −6.0 |

- **Fit:** ln F_cond ≈ −π²/r + 1.5·ln(1/r) + 3.9, i.e. a power-law prefactor of about 50·r^−1.5. Empirical fit, not derived analytically. Reproduced in-repo by `b2a_scaling.py` (N=1600 row: −8.33 / −7.40 / −5.99 vs fit −8.37 / −7.40 / −5.97).
- **Small-N rows:** the earlier G/N = 0.05 rows at small N (G = 10 generations) are dominated by discreteness and are disregarded.

**Numerical use depends on which probability Day means. The verbatim definition is UNVERIFIED (fetcher quote only).**
- *Reading 1: conditional on eventual fixation.* exp(−π²N/G) *understates* the true probability:

  | G/N | Exact (N=200) | Day | Exact / Day |
  |---|---|---|---|
  | 4 (his threshold) | 0.61 | 0.085 | 7× |
  | 1 | 2.8e−3 | 5.2e−5 | 54× |
  | 0.25 | 1.2e−14 | 7.2e−18 | 1.6e3× |

- *Reading 2: unconditional, per new mutation (= F_cond / 2N).* At G = 4N and N = 200: 0.61/400 = 1.5e−3, which is *smaller* than Day's 0.085. Under this reading Day overstates the probability at moderate G.
- **Fairness note:** Day presents it as an "of order" leading exponent. Judging it on prefactor accuracy, especially at G = 4Nₑ where e^(−π²/4) is not small, is harsher than its asymptotic framing warrants.

**Verdicts (provisional)**
- **Internal (exponent): HOLDS.**
- **Numerical:** depends on the reading; resolve from the verbatim text in R1p2.
- **Relevance:** whichever reading applies, it is a per-allele *latency* tail. The expected number of substitutions across all mutations is U∫F, which equals U·T at equilibrium (B1).

## F1 — Latency vs throughput · `f1_throughput.py` (seed 31)
**Setup:** N=1000, s=0.01, U_b=0.01. Independent loci, no interference, no cost of selection.

**Prediction:** the steady-state rate equals 2N·U_b·u(s), independent of latency.

**Result:**
- **Rate: confirmed.** Predicted 0.3960 per generation; simulated 0.3972 ± 0.0018.
- **Spacing vs latency:** t_fix = 847 generations, but G_f = 1/rate = 3 generations.
- **In-transit count, *computed, not measured*:** rate × t_fix ≈ 336 fixers. This is Little's law used as an identity; `track_transit` is unused. Measuring it directly is a TODO.

**Verdict.** As logic, dividing elapsed time by fixation latency is **not** a throughput bound. Without interference, many fixations are in flight at once, which is the critics' pipelining point.

**Caveats (review #3)**
- **Unrealistic regime.** The parameters (20 new beneficial mutations per generation, 0.4 substitutions per generation) are far above any realistic regime, and they dodge selective load and cost by construction. **This shows pipelining is *possible*, not that it is *feasible* at realistic parameters.** Feasibility is Day's actual argument, tested in F2 (interference) and H (cost of selection).
- **Strawman risk.** "Serial reading = T / latency" must be tied to a specific quote, from Day or from a critic's rendering of him, before it is attributed to anyone. Day explicitly says his LTEE G_f is a throughput measurement (blog 2026-10-01, per fetcher).

## B1b — Size changes from an equilibrium start · `b1b_demography.py` (seed 21; 7 min)
**Setup:** N0=500, U=0.2, 24 replicates, T = 3×4N0. Each value is window k / U.

**Predictions:**
- **Standard theory:** contraction gives a transient *excess*; expansion gives a transient *deficit* of about 4N_new generations; the long-run mean is k = U.
- **Day:** a deficit whenever N has not been constant for about 4Nₑ.

| Scenario | First window | Recovered by (approx., by eye from means) | Cumulative / U·T | Analytic 1 − 4ΔN/T |
|---|---|---|---|---|
| constant | 1.00 | — | 0.996 | 1 |
| bottleneck N0→N0/10 (N0/2 gens)→N0 | 3.82 | ~4–5 N0 | 0.999 | ≈1 (net ΔN=0) |
| contraction N0→N0/5 | 3.79 | ~1.5 N0 | 1.259 | 1.267 |
| expansion N0/5→N0 | 0.19 | ~5–6 N0 | 0.733 | 0.733 |
| expansion N0/5→5N0 | 0.03 | not within 12 N0 | 0.085 | (bound 4ΔN = 9.6 N0 > T; deficit saturates) |
| founder N0→10 (20 gens)→N0 | 2.69 | ~4–5 N0 | 0.996 | ≈1 |

**Analytic cross-check (review #3).** The cumulative excess or deficit ≈ U·4ΔN, independent of the simulation. Contraction predicts 1.267 (sim 1.259); expansion predicts 0.733 (sim 0.733).

**Interpretation**
- **Day's claim as stated is half right.**
  - *Right for expansions:* the substitution rate does lag below μ for about 4N_new generations.
  - *Wrong in sign for contractions and bottlenecks:* those produce an excess, or a net of about zero.
  - The mechanism is **standard theory**: the transient lag of the substitution rate after a size change. The pre-registration predicted it. It is not a novel result of Day's.
- **Observable caveat.** These are within-lineage *fixed substitutions*. The human–chimp *pairwise sequence divergence* is the mutations accumulated along both branches since coalescence (≈ 2μT + ancestral θ). That quantity does **not** depend on fixation latency or demography. A B1b deficit applies to fixed-difference counts only, not to raw divergence. Check **B4a** must do this accounting before B1b is applied to the human–chimp case.
- **Scale.** The net effect is bounded by 4ΔN/T. At human–chimp scales (T ≈ 250k generations, ancestral Nₑ possibly 5×10⁴–10⁵), the transient regime is *not* negligible a priori. That makes **B1c** load-bearing.
- **Open (B1c).** Use sourced Nₑ trajectories (PSMC/MSMC/ILS estimates), lineage by lineage, to determine which direction applied. Human history includes both an ancestral size change and recent growth. Nothing about direction is asserted here until B1c is sourced.

---
# R4 batch (2026-10-08) — B1c, B4a, B3b/B3c, C1, C1b, H, H2-hard, C2, F2, A-sim
Full write-ups (post-review numbers) are in `results/R4-*.md`; review #4 is summarised in `REVIEW.md`. Pre-registered predictions are in each script docstring. All numbers below are final, after review corrections.

## B1c — Sourced Nₑ histories · `b1c_ne_history.py` (seed 20261008; 150 reps; burn-in 20 N_sim) · claims B1c, B1, B1d, B5, B6
**Setup:** ancestral population at equilibrium (Yoo 2025 Nₑ,anc = 1.98e5 HCB or 1.32e5 HCG), then step histories to sourced modern Nₑ (Prado-Martinez 2013 Table 1: humans 13.1–16.2k, common chimp 30.9–61.8k, bonobo 11.9–23.8k; textbook 1e4; Takahata-like two-step). Window T = 252,000 generations. Scaling validated (N_anc_sim 500/1000/2000 agree within SE; constant controls 1.000).

**Result:** every step history gives an *excess*, K/UT = 1.9–4.0 (H1 at HCB 3.986 vs analytic 1+4ΔN/T = 3.984). The new-mutation component is 0.84 at Nₑ = 1e4, which equals Day's (T−4Nₑ)/T.

**Regime limits:** this is the B1b telescoping identity applied to step histories, not an independent empirical result. Yoo's Nₑ is a lifetime average. No PSMC trajectory was extracted (Table S5 not retrieved). K counts alleles that fix in both lineages, so it is not a difference count. Unlinked neutral sites only.

**Verdict:** the empty-start premise is contradicted, and Day withdrew it (B1d). Day's post-split formula is confirmed for new mutations.

## B4a — Two-lineage divergence · `b4a_two_lineage_ils.py` (seed 20261009; burn-in 20 N_sim) · claims B4a, B6, B6a, B6b, B5c, B5e
**Result:** d − 2μT = θ_anc within ~0.3% in every row, and msprime agrees. At T = 252k and μ = 1.2e-8:
- HCB node (1.98e5): d = 1.55–1.56%, about 25% above the observed 1.23%.
- Nₑ,anc = 1e4: d = 0.65%, about half the observed value (Day-side point).
- CSAC's 14–22% polymorphic share corresponds to the poly-but-diff column: 22–25% in config B (human 1e4 / chimp 4.6e4). No tension.
- Day's 2μ(T−4Nₑ) = 0.51% is below the simulated fixed differences (0.56–1.46%).

**Regime limits:** a 3-parameter fit (μ, T, Nₑ,anc). Yoo's own μ is not recorded, so the Nₑ,anc rescaling is open. ILS discordance and an outgroup were not run.

**Verdict:** the formula holds. The external fit is contested.

**Critic-side correction (Hancock B5c / Nesslig20 B5e):** on an SNV basis, 2 × 252,000 × 38.4 = 19.4M, which equals 2μT. So the observed ~35M ≈ 19M post-split + ~15M ancestral, and the "38M matches 35–40M" claims double-count. Hancock's retained 76 is an SV-inclusive event count. Nesslig20's basis is unstated.

## B3b / B3c — Balloux & Lehmann; RRME 0.743 · `b3b_overlap_fluctuation.py` (seeds 20261008+, 16 reps) · claims B3b, B3c, B3
**Result:**
- B&L eq. (3) was reproduced in 9 scenarios (all |z| < 1.6). Fluctuation without overlap gives k = μ.
- At human-like parameters (analytic eq. 3): symmetric cycles give −0.3% to −2%; one-way growth raises the arrival rate of eventual fixers by 1.38× (transient). The contrived range is 0.59–1.70.
- RRME's 0.743 depends on the window (0.868 at 2 cohorts → limit 0.598).
- A mutant born in cohort i fixes with probability 1/N_i (P_fix·M_i = 0.973–1.018), not 1/(2N_t). The opposite sign to B&L.

**Regime limits:** haploid model, uniform survival, no senescence. The per-generation-time normalisation is open (0.81–1.11; Lehmann 2014 not retrieved).

**Verdict:**
- B3b: the effect is real and supported qualitatively (credit to Day). Its size at human scale cannot give 0.743 or 32.3.
- B3c: mechanism falsified; 0.743 is a window artefact.

## C1 — 1240k ascertainment · `c1_ascertainment_sim.py` (exact chain; seed 20261009 for MC) · claims C, C1, C1a, C6
**Result** (Nₑ = 1e4, 280 generations):
- Expected events: from <50%, ~0; from 50–90%, 0.04 (v62) / 0.11 (v66). New-in-window fixations: 5e-151 per site.
- Sample-level newly-100% counts: 13.8k (D2) and 18.2k (D3) vs 17,806 observed (v62). v66 (3,469) is 3.8× below, unexplained.
- C1a's sign is right for the 10–90% bands (1.2–3.4× enrichment) but wrong for the ≥90% bands (5–30× suppression).
- The observed 1 and 3 completions exceed expectation at Nₑ = 1e4 (P = 2e-4) and match it at Nₑ ≈ 7k.

**Regime limits:** a single closed population, no admixture, assumed split time. The statistic is Z23046531's, **not** the 21-count (see C1b).

**Verdict:** C: the test does not discriminate. C1: supported. C1a: right in sign for its bands, immaterial.

## C1b — Day's binned 21-count · `c1b_day_binned_statistic.py` (SeedSequence 20261010; 20 reps × 13 configs × 16 readings) · claim C6
**Result:** the literal procedure gives 1.2e3–1.7e4 post-7000 BP events under neutral (Nₑ 7e3–2e4) and under Day's d = 0.45 model, against 21 observed. The model also misses Day's own bin profile: 7000–8000 BP ≈1,350 vs 4,497 observed; pre-7000 share 38–60% vs 99.86%. Admixture pulses change S by <15%.

**Regime limits:** per-bin genotyped fraction 1.0 or 0.3. Real old-bin call depth is far lower. (Corrected by C1c, 2026-10-09: measured mean depth is 49 / 62 / 282 chromosomes per site in the three oldest bins, so sparse calls are not the cause; C6 was then decided on C1d.) The reviewer's 1-replicate direction test (coverage 0.3 → 0.01: S21 6,537 → 1,204; 121 if all bins are required) moves toward Day's profile but inflates the eligible count to 72–138k.

**Verdict:** not reproducible from the published procedure; cannot adjudicate. The C6 external verdict is `untestable` pending a call-depth model. (Superseded 2026-10-09 by C1c and C1d: C6 external `contradicted` as stated.)

## H — Cost of selection · `h_cost_of_selection.py` (20261008), `h_nunney_gauss.py` (20261010), `h_nunney_gauss_lowR.py` (20261020+), `h_keightley_load.py` (20261009) · claims H, H1, H2, H5, H7, H8
**Results:**
- **Arithmetic:** 300 = 30/0.10, 487 and 41,068 all hold.
- **D values:** diploid D = 2 ln(1/p0) gives 92–278 generations for standing variation and ≈200 for a new mutation.
- **Term 3:** 0.0256/gen (1 per 39). Its same-basis ratio to Haldane + d is **17.1** (the earlier 7.7 was withdrawn).
- **Hössjer:** his 15,800 is 10.5× Haldane's own 1,500. It comes from rate scaling, not cost.
- **Nunney reconstruction** (EXPLORATORY: adjusted twice after seeing results; mutation timing fixed):
  - The M-dependence is reproduced.
  - The absolute values are not: R = 10 comes out 2–12× low; R = 2.2, M = 0.1 gives 170 vs ~300.
  - **Soft T50 exceeds hard T50 at equal supply in both models**, so "soft selection removes the cost" is not reproduced.
- **Keightley (U = 2.2):** hard selection needs ≥2e^U ≈ 18 offspring per female (extinct at Fmax ≤ 20; persists at 30 and 60). Soft selection persists throughout.

**Regime limits:** K = 500, 8–10 reps, no CI on T50, N/K not in the success criterion. Siler life tables were used.

**Verdict:**
- H: arithmetic holds; external contested.
- H1: supported (scope).
- H2: contested.
- H5: non-sequitur (cost step).
- H7: supported.
- H8: arithmetic holds.

## H2-hard — Hard-selection multilocus treadmill · `h2_hard_selection_multilocus.py` (seed 20261030) · claims H, Gc, H7, F2
**Setup:** haploid-equivalent, free recombination, imposed demand λ, ceiling fecundity f = min(R, K/N).

**Results:**
- Wherever the population persists, k = λ (R_int 0.9–1.1), up to ~260 open loci (λ = 0.4/gen, 120× 1/300).
- Selective deaths reach 46–86% in persisting populations.
- Extinction occurs when λD (+U) > ln R, with D ≈ ln M + 1 (7.0 vs 6.9).
- The flip lies 9–100× above 1/300 for R ≥ 1.3 (factor-2 brackets).

**Regime limits:**
- The tested grid has R ≥ 1.3 and haploid D ≈ 7. **Haldane's own regime (R ≈ 1.1, diploid D ≈ 20–30 → ≈1/300) is untested.**
- Ceiling regulation assumes compensatory fecundity.
- No linkage; λ is imposed.
- The pre-registration was edited after the V1 run.

**Verdict:** 10% is not a general bound; the cap is ln R / D. The literal 1/300 is *not supported* in the tested range, but it is not falsified. Extrapolated (not simulated): U = 2.2 hard load with R ≈ 10 brings the cap down to ≈1/300.

## C2 — Turnover coefficient d · `c2_overlap_vs_standard.py` (20261011), `c2_ratio_nonident.py` · claims C2, C2a, C2c, C2d, A4, A4a
**Results:**
- d = mean cumulative hazard at the age of mothers (0.789 vs 0.784).
- d·s is exact for hazard-scale s (V1, within 1.5%): a point for Day. For per-generation s the factor is 1 (V3/V4/V5 ratio 1.000).
- Day's formula gives d = −ln L for discrete generations.
- C2c's ratio is invariant for random locus pairs (an identity).
- d is not identifiable: Day's own s priors give d ∈ [0.481, 0.568].
- Table 1 is not reproduced with a Siler stand-in; the Coale-Demeny tables were not retrieved.

**Verdict:**
- A4 / C2a: hold for hazard-scale s.
- C2: non-sequitur as a fitted correction.
- C2c: contradicted.
- Externals contested, because which s scale the papers use was not retrieved.

## F2 / A-sim — Multi-locus interference; LTEE scaling · `f2_multilocus.py` (4242, crc32 seeds), `f2_fwdpy11.py` (777), `a_ltee_scaling.py` (20261008, crc32) · claims F2, F, G, Gc, A, A2, A2e, A5b, A5d, A5f
**Results** (soft selection, N = 1000, s = 0.01):
- Clonal R_int falls 0.645 → 0.088 over 2N·U_b 0.1 → 32.
- A 0.1 M map gives 0.204; one 1.5 M group gives 0.572.
- Free recombination gives 0.975 ± 0.005 at 272 active loci, linear in supply. fwdpy11 agrees.

**A-sim results** (LTEE, Nₑ = 3.3e7 **unsourced**):
- G_f ≈ 1,300 is reproducible, but U_b is underdetermined over 3 orders of magnitude.
- The asexual supply exponent is a = 0.23–0.34 per 100×.
- The free-recombination factor of 1.5–172× is an **extrapolation**.

**Regime limits:** ≤272 active loci, 2N·U_b ≤ 32, single s, soft selection, 4 reps. Human-scale active loci (~1e4–1e5) are untested.

**Verdict:**
- F2 / G / Gc: Day's cap is not reproduced in the tested regime; external contested.
- A5f: direction supported.
- A5b: linear only under free recombination.
- A5d: sublinear (asexual) confirmed.

## E — Founder hypermutation hazard; relictation · `e_founder_hazard.py`, `e4_relictation_chain.py` (exact chains; MC `SeedSequence([20261008, cfg])`) · claims E, E3, E4 · full write-up `results/R4-E.md`
**E / E3, founder hazard (N = 100, G = 50 unless stated):**
- The headline size reproduces; the route to it does not:
  - Day's P(≥2 carriers) is 0.0509, not 0.06, so his own product gives 2.00%.
  - 68% of the hazard comes from founders carrying a single copy.
  - His 39% conditional is a with-replacement Hardy–Weinberg artefact: exact 22.8% under drift, 15.9% with selection.
- **Day's model as written in the text** (selection on realized genotypes): 2.75% (second-seed MC 2.750 ± 0.037%), outside the claim file's pre-registered 2.33 ± 0.15% band. This is the falsifier firing.
- **With selection on HW-expected genotypes** (a textbook mean-field formulation): reproduces his Tables 2–5 within MC error. Exceptions: Table 2 N=500 at −4.2 SE and Table 3 N=500 at −3.1 SE. Table 8 is reproduced by neither formulation.
- **Population-level effect** (post hoc): depends on N and on the threshold. At N = 100, a mean-fitness dip below 0.99 / 0.98 / 0.97 / 0.95 is 1.15× / 6.4× / 31× / 619× rarer than ≥1 affected birth. At N = 20–30 the gap is 1–5×, because one affected birth is itself a 3–5% dip. Each hit averages about 2.5 affected births.
- **Isolate growth** (post hoc) raises the hazard from 2.75% to 9.0%.
- **6/12 LTEE mutators** confirmed in Tenaillon 2016 and Good 2017. Tenaillon reports a 7th, transposon-driven mutator.

**E4, relictation:** Day's mathematics reproduces exactly.
- His table matches to ≤ 0.0004; P_fix = 1/(2N) to 1e-13; large-N values 1.363 / 1.737 / 1.179 match.
- Growth with N needs family size ∝ N (the sweepstakes regime). For a fixed family size the excess shrinks (1.0445 → 1.0045).
- E4 changes the fixation time, never P_fix or k. It is the known multiple-merger result.
- The 10% threshold depends on N: 15% at 2N = 20, 2.5% at 2N = 1,600.
- One diploid two-parent construction (biased low) gives +2.9% where Day's one-copy chain gives +17.4%.
- keruru built the same chain on 2026-08-26.

**Predictions:** E P2, P5 and P6-split failed, as did E4 P8 equivalence and the claim file's opposing 1.2–1.3 convergence. The rest held.

**Reviews:** correctness, Day-side and critic-side steelman (`results/REVIEW-R4-E-*.md`); every MAJOR resolved in the fix pass.

**Verdict:**
- E: holds approximately; fidelity accurate; the bridge from per-event risk to a speciation hazard is untested, and Day defers it himself.
- E3: reproduces only under the mean-field formulation; "independently sufficient" and "minefields" overreach.
- E4: holds / accurate / external contested.

## G1 — Bernoulli Barrier: specific vs any outcome · `g1_specific_vs_any.py` (SeedSequence), post hoc `g1b_review_runs.py` · claims G, Ga, Gb, Gc, Gd, G1, G2*, G3*, G4* · full write-up `results/R4-G1.md`
**Arithmetic.** Every power reproduces: 0.02^(2×10⁷) = 10^−33,979,400; 0.5^157,000 = 10^−47,262; Darwillion 10^−86,020,600.
- 14.7 is 14.74 (additive) or 14.67 (log-fitness). Under the log reading, 107 is a valid ratio. The label "(1.01)^1474 ≈ 14.7×" is false as written (that power is 2.34×10⁶).
- ~230 sweeps is numerically identical to 157,000 × t_transit / T. No derivation is given.

**What each number prices.**
- 0.02^n (Ga) and the Darwillion price a *pre-specified list* of arisings. 0.5^157,000 (Gb) prices one genotype, which Day's own s7.10 says is not needed.
- p^n doesn't depend on timing, so it cannot force sequential fixation.
- Day's Gd (157,000 / 0.02 = 7.85M arisings) is itself an "any n of M" calculation.
- On the "specific" reading Day is right, even allowing recurrent mutation.

**The middle case:** functional but interchangeable, with n_f required changes each met by any of m alternatives.
- P(all achieved) jumps from ~0 to ~1 as λ = −m·ln(1−q) crosses 12.3–17.2. The 5–95% band is 4.07 wide.
- It applies only to the adaptive subset; neutral differences have no required function.
- m and the adaptive n_f are not established in the corpus. Branch D's estimates don't convert to per-site m.
- At n_f = 2×10⁷ and s = 0.001, the genome cannot supply enough alternatives for the flip (Day-favourable bound).

**Simulations** (soft selection; post-hoc parts labelled):
- **Free recombination:** joint fixation = 1.03 ± 0.02 × p², and the count is Poisson-like.
- **Linkage:** 0.84 at 0.05 M and 0.65 at 0.005 M (the pre-registered 1 M map was too loose to show it). Clonal: 0.
- **Multiplicative fitness** (Day's stated model): no cap near 230; 814 concurrent sweeps at 98% of the single-locus rate.
- **Additive fitness:** the dilution depends on an unstated convention.
  - If fixed alleles count: driven by total alleles carried, so a sequential chain is diluted more (0.40× vs 0.54× at 1,000).
  - If only segregating alleles count: concurrency-specific (0.85× at 230, 0.60× at 1,000).
  - Normalised effects: no dilution.
- **Reproductive excess:** best/mean ≈ 340 (N_eff ≈ 333) with 157,000 loci all at p = 0.5. It is ≈ 1.3 at Day's own 230-locus standing crop and 2.1 at s = 0.001.
- **Per-locus P_fix:** falls ~14% when var(ln w) is O(1).

**Predictions:** two failed. Linked-map interference did not show at 1 M, and effective parents came out at 355–432 against a predicted ~205. P6 failed as pre-registered and holds only in the post-hoc E2 run.

**Scope:** this does not test Day's current throughput argument (2026-09-30 / 10-01: parallel fixation is already inside G_f; the Barrier is moot in MITTENS 3.0).

**Reviews:** correctness, Day-side and critic-side steelman (`results/REVIEW-R4-G1-*.md`). The two steelmen's conflicts (additive dilution, reproductive excess) were settled by post-hoc runs.

**Verdict:**
- Ga and Gb: the arithmetic holds, but the event priced is not the one required. "Forces sequential" is a non-sequitur.
- G3b is an incomplete dilemma: the middle case is missing. Its "neutral ≠ functional" half is valid.
- Gc: no derivation.
- G2 / G2e / G2f hold against the serial p^n chain only, not against arithmetic built on the LTEE rate (G1).

## GAP-04 / GAP-07 / GAP-02 — Finite-map limit; indel/SV event counts; sweep detection window · `gap04_weissman_barton.py`, `gap07_event_counts.py`, `gap02_sweep_window.py` (deterministic; pre-registered at b812741), post hoc `gap04_posthoc_concurrency.py`, `gap0x_posthoc_review.py` · claims F2, A, A2e, Gc, A3, A3a, A3b, A3x, H, A6, A6a, ROOT-M · full write-up `results/R4-GAPS-04-07-02.md`
**Disclosure.** All 20 F2 cells were known before registration, so GAP-04 P1–P3 and P5 test formula forms and tolerances on known data. GAP-02's predictions are arithmetic consequences of its model. The only later change to a committed script is a cosmetic print-label fix in `gap04_weissman_barton.py`.

**GAP-04, Weissman & Barton 2012** (PLoS Genet 8:e1002740; equations read from the PDF):
- The cap is a bracket, not one number:
  - R/4 for an exponential DFE (Eq. 13);
  - R/2 for fixed s (Eq. 7);
  - simulations up to ~3R at Λ₀/R = 10³.
  - None depends on N or s. The brief's "R × log factor" is only a heuristic bound on growth above R/2.
- **F2 fit:**
  - 1.5 M map: Eq. 7 agrees within ~6–10% (c = 1.79 ± 0.03 vs 2).
  - Free recombination: Eq. 1 within 1.4 SE.
  - 0.1 M map: the form fails (observed rate 2.6 × R/2).
  - Clonal runs are out of domain.
- **Day's stated model** (MITTENS 3.0 §4.3/§8.2: every fixation sweep-carried). 17.5–20M per lineage is:
  - 3.3–4.5× over R/2 and 6.5–9.1× over R/4 (R = 35–38 M);
  - 0.54–0.76 of the simulated maximum, reachable only with a beneficial supply of order 1% to several hundred % of all new mutations (Fig. 4 read at s = 0.05; N_e- and s-dependent).
- **Critics' model:**
  - the asymptotes bind only above a 13–14% (R/4) or 25–27% (R/2) adaptive share;
  - interference costs ≤ 4.3% at K_a ≤ 10⁵ and 17–31% at 10⁶;
  - Day's own 99%-neutral 200,000 is 22–31× below R/2.
  - This is the interference leg only; the H2-hard cap (1,200–8,700) is exceeded by K_a ≥ 10⁴.
- **Magnitude:** R/2 per lineage is 1,800–25,000× MITTENS' achievable count.
- **Post hoc, concurrency:** the R/2 ceiling is 7.7–8.3×10³ concurrent active-zone sweeps at s = 0.01. At GAP-01 rates it is 1.7–1,744.

**GAP-07, event counts (k = μ):**
- Events per lineage, by route:
  - rate × time: 9.6–10.4M;
  - clock-free calibrated: 18.2–19.7M;
  - CSAC-observed basis: 20.0M (22.5M upper bound).
- 205M is ≈ 9–11× these; ≥ 8× at observation-consistent grid points; 5.3× at the extreme corner.
- CSAC's 5M indel events are a two-lineage total.
- SV base pairs under k = μ (0.35–0.92 Gb) match SDR base pairs only in order of magnitude; SDRs are mostly satellite and heterochromatin.
- A repeat-unit reading gives 21–30M at Yoo's satellite units.
- G_f counts events, so a base-pair numerator is a unit mismatch.

**GAP-02, detection window:**
- Expected detectable completed sweeps are power-1 upper bounds.
  - Day's stated 3,200 sweeps over 325,000 generations: ≈ 98 in the sourced ~10,000-generation window (Hernandez 2011).
  - Top of his own range (32,000; N_e 33,000): ~1,000–3,250.
- The cited scans are threshold-limited top-1% lists of mostly incomplete sweeps.
- Hernandez's trough test supports rarity of classic sweeps (< 10% of human-specific amino-acid substitutions strongly favoured).
- Bonobos: 326,000 selective sweeps would leave ~1.4–1.6×10⁵ detectable against Yoo's 30.

**Predictions:**
- GAP-04 P1 **failed** (strict 0.03 tolerance: 0.046 at one low-supply free cell, 1.4 SE). P2, P3, P5, P6, P7 and P8 held (P8's falsifier was set at the favourable N_e). P4 was not a test.
- GAP-07 P1–P5 held. P3's base-pair band is non-discriminating.
- GAP-02 P1–P6 held as arithmetic. P1's falsifier could not fail. P3's stated consequence ("tension with scans") is withdrawn.

**Reviews:** correctness (0 BLOCKER, 6 MAJOR, 11 MINOR), Day-side steelman (7 MAJOR, 7 MINOR) and critic-side steelman (7 MAJOR, 6 MINOR), in `results/REVIEW-R4-GAPS-*.md`. Every MAJOR was resolved in the fix pass. The main changes:
- a bracket in place of a single cap, with Day's model stated as his;
- "supply-infeasible" withdrawn;
- concurrency presented as a ceiling;
- the indel "undercount" and the "few large events" reading withdrawn;
- E_detect stated as an upper bound and scan lists marked illustrative;
- Day's full block and N_e ranges added.

The first pass's "gaps.md 4–16% should read 4–19%" was retracted (a different loss definition).

**Verdict:**
- **F2, A, A2e, Gc:** unchanged cells, new comments (two models; bracket; Gc "as a cap" vs "as a number").
- **A3x:** supported.
- **A3a:** external contested; "contradicted as an event count" is the alternative reading.
- **A3 and A3b:** magnitudes corroborated.
- **New claims:**
  - A6 (Z18452504 §4.3(4)): pending / partial / contested.
  - A6a (Z18441321 §3.1, bonobos): holds / n/a / supported, as against selective fixations.

## H3 — Cost of selection at human scale · `h3_human_scale.py` (pre-registered 0061b28), post hoc `h3_posthoc.py`, `h3_tables.py` (70d83cc, 872d8b1), `h3_fixpass.py` (e48a5af, 3688bcb; stages L/H/M/W/X on na-workhorse) · claims H, H1, H2, H5, H6, H7, H8, ROOT-M · full write-up `results/R4-H3-human.md`
**Model:** a hard-selection treadmill, where the environment makes the ancestral allele costly. Costs are log-additive across loci, with ceiling regulation, K = 1000 (4000 and 10⁴ for the load runs) and a 36.8 M map. Sustainable adaptive rate = φ·(ln R − U_hard)/D, where D ≈ 2 ln 2N (validated against K) and φ ≤ 1 is the shortfall from load fluctuations.

**Results (every one conditional):**
- **Shared budget (Day's structure, D1a): held.** Concurrent sweeps share one budget, and parallelism does not raise the total beyond it. The 10% is Haldane's assumed parameter (R ≈ 1.1); under ceiling regulation the budget is ln R.
- **R = 1.1:**
  - 10k-window λ50 = 0.00340 [0.00300, 0.00379] (≈ 1/300; circular in R by construction; needs a soft deleterious load);
  - fails over 40k;
  - long-run φ_252k = 0.30, i.e. ≈ 1/530–1/1,050 at D = 15–30 (s = 0.01). At s = 0.003 it is ≈ 1/230–1/460.
- **Long-run φ_252k** (s = 0.01): 0.30 / 0.57 / 0.59 / 0.73 at R = 1.1 / 1.5 / 2 / 3. At s = 0.003: 0.69 (R = 1.1), 0.94 (R = 2). At s = 0.001 the long run is unresolved.
- **Minimum R for K_a adaptive substitutions in 252,000 generations** (hard adaptive / soft load, D = 20, long-run φ): 1.22 (10³), 2.98 (10⁴), 5.4×10⁴ (10⁵), none (10⁶). With a whole-genome hard load (U = 2.2), multiply by ≈ 9. D = 5 (intermediate-frequency standing variation): 1.07 / 1.45 / 15 / 6.7×10¹¹.
- **Finite supply:** D ≈ 15 + 1/M at M ≤ 0.03 (39–163). At M = 0.01 even R = 2 sustains only ≈ 1/430.
- **Hard load:** U = 2.2 is incompatible with R ≤ 9 (analytic). R = 20 persists at K ≥ 4000, so the K = 1000 extinction was an artefact.
- **GAP-01 targets:**
  - Coding-only K_a (1.3×10³–1.2×10⁴) is payable at R ≈ 1.2–3.
  - a_nc ≈ 0.1% (2×10⁴) needs R ≈ 3–9.
  - a_nc ≥ 1% is unpayable at R ≤ 3–4 (the anchor range) for D ≥ 5.
  - The flip (a_nc ≈ 0.01–0.6%) is below the resolution of any α estimate, so it is **undetermined**.
- **Day's 17.5M–205M:** unpayable under any cost model, which is uninformative about A/B (branch B decides that).
- **Not modelled:** soft selection on the adaptive loci, absolute-fitness gain, truncation/synergistic epistasis.

**Predictions:**
- Held: S1, S2 (well-sampled cells), S7 (except 2Ns = 100, −23%), D1a, P-V.
- S3 is a marginal miss at R = 1.5.
- The λ50 parts of S4 could not be resolved; p_fix on the 36.8 M map failed marginally.
- S5 failed or was untestable at R = 1.5.
- S6 failed at M ≥ 0.1 and approximately held at M ≤ 0.03 (post hoc).
- D2 held in the 10k window if R = 2 is intended.
- D3 is cut to R ≤ 9.

**Reviews:** correctness (0 BLOCKER, 4 MAJOR, 11 MINOR), Day-side steelman (7 MAJOR, 5 MINOR) and critic-side steelman (6 MAJOR, 8 MINOR), in `results/REVIEW-R4-H3-*.md`. Every MAJOR was resolved in the fix pass:
- long-window runs;
- the low-M and hard-load-K runs;
- D1 split;
- R anchors;
- conditional verdicts;
- the "not modelled" table;
- credits (Hancock ×4, Nesslig20 → Matheson, keruru KR-09).

**Verdict:** every cell is unchanged, and the comments now state the condition.
- **H:** holds / partial / contested.
- **H1:** holds / n/a / supported, scoped to Term 3.
- **H2:** n/a / accurate / contested.
- **H5:** non-sequitur / pending / contested; the conditional is mechanically supported.
- **H6:** holds / partial / supported.
- **H7:** n/a / n/a / supported; these are bounding cases.
- **H8:** holds / pending / contested.
- **ROOT-M row 1:** pending / n/a / pending, now carrying its conditions.

## GAP-07b — Direct count of human–chimp divergence events from a whole-genome alignment · `gap07b_alignment_count.py` (deterministic; pre-registered 3c847b8), post hoc `gap07b_posthoc_{blocks,polarize,ladder}.py` (c1727f0), `gap07b_posthoc_review.py` (3798b92), `gap07b_posthoc_review2.py` (fbbc580) · claims A3, A3a, A3b, A3c, A3d, A3x · full write-up `results/R4-GAP07b-alignment.md`

**Data.** UCSC hg38 vs panTro6 net, chain and axtNet, and hg38 vs gorGor6 axtNet as outgroup (md5s match UCSC). Primary chromosomes only. **Not T2T**: every ratio is for this pair of assemblies, which counts both lineages plus ancestral and within-species polymorphism.

**Measured (pre-registered main run).**
- 37.77M SNVs (Ts/Tv 2.05; divergence 1.35%); 4.30M indel events (chain gaps inside the net; 40.8% 1 bp, 48.4% 2–10 bp, 0.54% > 1 kb, largest 25.2 Mb); total 42.10M events, **21.05M per lineage**.
- SNV lineage split (gorilla outgroup, 95% polarizable): 48.6% human-derived. The indel split is consistent with 50/50 for events <= 50 bp only.
- Bases outside every aligned block: 261 Mb (201 Mb without hg38 centromere models); with aligned nested sequence 521 Mb.

**Ratio.** Day's 205M per lineage = **9.7× the measured events** (pre-registered quantity). Bracket about **7–14×** (all rows post hoc): Day-favourable 7.2–9.5 (non-aligned bases as 171/32-bp repeat units, indel slippage ×2–×3, non-T2T undercount); critic-favourable 10.1–13.4 (human lineage alone, top-level fills, <2%-divergent records, CSAC's 14–22% polymorphic share). Repeat masking gives 22–24×, a unique-sequence bound. **Events are not fixations, and events are not selected**: the ratio is the unit mismatch only.

**For Day.** His SNV-only 17.5M is 83% of measured events per lineage and brackets the polymorphism-corrected fixed events (16.4–18.1M); his SNV-only shortfall rises on the measured count (99,100–110,400 at G_f 1,322). The bp magnitude of non-1:1 sequence is the same order as 410M. His first-edition "40 million" was an events figure (42.1M measured). His stated position (04-28 ¶19; 05-13 ¶4–6) is a weighting claim with a range; as a weight, 205M needs ~3,250 SNV-equivalents per event above 50 bp (untested; his own G_f counts events). The k = μ rate route undershoots the measurement ~2× (the clock question, B4a / GAP-06).

**For the critics.** The unit argument (A3x) holds by direct count. Observation-based critic estimates land within 7–19% (McCarthy 22.5M, Mansfield 25M per lineage; Nesslig20 and Hancock ~38M total, −10% of events). CSAC's "5M indels" is a two-lineage total (4.30M measured).

**Errors recorded, both sides.** CSAC's ambiguous "in each species"; the audit's own 22.5M per-lineage upper bound (retired); A3x's 1,140 six-ape inversions (453 nested inversion fills >= 10 kb in the human–chimp net); the first-published 523M row double-counted 2.75M SNVs; critic slips RF-6, MF-03, PS-01, GG-11.

**Scorecard.** Held: indel total (3.5–6.5M), CSAC 5M a total, total events (33–45M), per lineage (16–23M), L3 bp/event 7–18 under all four filters, nested inversions 200–1,500. Missed: SNV total (37.8M vs 27–35M), raw gap bp, 2–10 bp share, > 1 kb count, repeat-masking sensitivity, unaligned shares (P8). The pre-registered indel polarization was asymmetric (33% human as run; a method artefact).

**Open.** GAP-07c (polymorphic share from population frequencies) and a T2T re-run (CHM13/hs1 vs mPanTro3). Reviews: `results/REVIEW-R4-GAP07b-*.md`; resolution in the write-up §14; `REVIEW.md` review #8.

## C1c — Day's aDNA 21 with real AADR call depth and an ancestry-replacement model · `c1c_call_depth_replacement.py` (pre-registered b128110), post hoc `c1c_posthoc_mindepth.py` (ee0b725), `c1c_posthoc_variant_gate.py` (9045329), `c1c_posthoc2_fixpass.py` (d2fe788) · claims C6, C, C1, C4, C5, C5b, C7 · full write-up `results/R4-C1c.md`

**Model.** Exact frequency-level Wright-Fisher, one pooled European population per bin, Anatolian and steppe pulses (R0 none to R3 strong), real per-bin call depth from the AADR v62.0.p1 anno (mean 49 / 62 / 282 chromosomes per site in the three oldest bins), Day's E1 eligibility and T2 dating; 44 base scenarios, 4 replicates.

**Result.** No cell reproduces Day's eligible count (22,428), profile, tracked fraction (0.727) and start table together. Post-6000 count S21: 1.5k–3.9k at constant N_e 1e4 (70–190x Day's 21); about 21 only at closed N_e ~1e5–3e5 or growth/step schedules to 1e5–1e6 (15–67); replacement raises it at high N_e (to ~40x, R3). Day's d = 0.45 gives 739. S21 / eligible is the density-robust number (Day 0.129%; error-free cells 0.5–27%). Matched capture (tracked 0.72–0.74) changes S21 by at most ~1.6x; the earlier "thousands" came from a design flaw (modern bin given capture heterogeneity) and is withdrawn.

**Reading.** Model-conditional and conditional on the Holocene N_e trajectory, which is not sourced in the repo (retrieval in progress): a deficit against neutral at N_e <= ~5e4 or strong replacement (Day); neutral-compatible at closed N_e >= ~1e5 or growth (critics). The 21-class events start at >= 95%, so the intermediate-start claim (C) is untouched. Reviews: `results/REVIEW-R4-C1c-*.md`; `REVIEW.md` review #9.

## C1d — Day's aDNA statistics on the real AADR genotypes; keruru's temporal N_e · `c1d_aadr_real.py` (pre-registered c0a4071), post hoc `c1d_posthoc.py` (814f5da, 982366c), `c1d_verify.py` (d308586), `c1d_posthoc2.py` (c09b957), `c1d_posthoc3_keruru.py` (5f0ba57), `c1d_posthoc4_tp.py` (3f70039), `c1d_figure.py` (6f43473) · claims C6, C7, C, C5a, C5b, B2e, C4 · full write-up `results/R4-C1d.md`

**Data.** AADR v62.0.p1 and v66.p1 1240K genotypes (TGENO), md5-verified, downloaded and processed on na-workhorse only. Day's European sample rebuilt (8,808 vs his 8,738).

**Day's 11-bin statistic.** Literal reading (E1, T2): 62,757 eligible / 4,957 events dated 5000–6000 BP or younger (v62), 48,888 / 3,649 (v66), against 22,428 / 21; 84% of the 4,957 in 0–500 BP. 132 grid cells do not close the gap. Start table reproduces to 0.4 points on v62 (credit to Day). 97.7% of the post-6000 events are transitions; a library-type test with matched random controls shows the excess is not specific to damage-prone libraries (so not damage); transversions alone give 36–44 on autosomes (0.57% per eligible allele vs Day's 0.094%; neutral comparison open).

**Day's two-period pipeline (Z23046531).** Sample (1,377 / 683 vs 1,372 / 680) and SNP count (1,143,870 vs 1,143,671) reproduce; completions from MAF >= 10% reproduce in kind (2 and 0 vs 1 and 3); the event total does not (63,631 vs 17,814, 3.6x). No code was found (Zenodo, GitHub, OSF, the saved blog corpus); the promise is in Z23046531 and may mean on request.

**keruru (B2e, C5b).** His temporal N_e replicates within 1–8% (7,812 / 9,672 vs 8,139 / 9,835); his pseudo-haploid sampling term is half the standard one (corrected 9.7k / 10.5k; a slip-ledger item). The estimate is a lower bound on a drift N_e. Against Wright's formula: 5.9x at census 1e5, 59x at 1e6, 591x at 1e7 (break-even ~17k); composition explains 6–17% of the F. "Three orders" is not established at the unsourced 1e7; a >= 6x gap survives at any census >= 1e5. Day's N_e near 2 is excluded.

**Verdicts.** C6 external **contradicted** as stated (best Day reading "underspecified"; reopens as contested if a pipeline is documented); C7 external **contradicted** for "no allele-frequency movement" (drift attribution open); C5b holds (slip ledger) / supported; B2e contested. Reviews: `results/REVIEW-R4-C1d-*.md`; `REVIEW.md` review #10.

## D1 — Sequence-space spike: alternatives per needed change · `d1_sequence_space_spike.py` (pre-registered d72c733; ViennaRNA 2.7.2), post hoc `d1_posthoc_refine.py` (88dda5a), `d1_posthoc_gb1_snv.py`, `d1_aggregate.py`, fix-pass scripts (40d9261, e92de84) · claims D, D1a, D1b, D1d, D2c, D2h, D2i, D3, D4, D9a, D10–D12, G3b · full write-up `results/R4-D1-spike.md`

**What it measures.** G1's open number: interchangeable alternatives per needed change, against the flip λ_50 = 7–17 (λ = 0.48 m at s = 0.01, linear in s). Stand-ins: RNA folding (ViennaRNA) and 114 non-stability ProteinGym DMS sets plus the complete GB1 four-site landscape. Shown along an axis of readings (H1 Day's specific horn, H2 tolerated "neutral noise", H3 the middle case, H4 any-n-of-M).

**Result.** Exact RNA structure: m given a route 2.3 (m_all 0.05; far from S1 1.5; tRNA 1.5): λ ~1, below the flip even at s = 0.05. Within 2 bp: 3.4. Pre-registered same-shape class: 28 (a fired trigger; dominated by helix loss); without helix loss 11.8 at L >= 76. DMS: tolerated substitutions per codon 5.1 of 6.6 (H2); beneficial-proxy per codon 0.21 (λ 0.10); gene-level beneficial pool median 51 (0–1,760; 17% none), shared: P(success) 0.999 for 10 needed changes, 0.074 for 25, 4e-20 for 50 at s = 0.01. Any-n-of-M: within-gene beneficial fraction (3.6%, upper bound) 82–1,600x G1's requirement for n <= 2e5, 8–16x for n = 2e7 at p = 0.02.

**For Day.** Exact-outcome λ ~1; GB1 95% nonfunctional, 67–158 SNV-level local maxima, 30–51% reach of the best variant; "reduce or destroy" passes as worded (61% of datasets); a short locus cannot drift its way to a one-step route (36–80 neutral steps needed vs 0.03–0.06 available). **For the critics.** 71% of singles keep half of WT-like function; "destroy" alone is a minority (majority in 2% of datasets); GB1 is one connected component and 98.5% of functional variants have an uphill SNV neighbour; RNA neutral networks ~1e33. **Untouched:** per-sequence prevalence (D10–D12), cross-family connectivity, regulatory waiting times (D15).

**Verdicts.** D1d external **supported** (existence part); D2h contested (partial support as worded); others unchanged with comments; G3b's open item replaced by measured numbers. Reviews: `results/REVIEW-R4-D1-*.md`; `REVIEW.md` review #11.

## X1 — Arithmetic and internal-validity audit of every numeric critic and ally claim; one verdict rule for both sides · `x1_critic_arithmetic.py` (pre-registered fa0bc9b), post hoc `x1_posthoc_wf_convergence.py`, `x1_posthoc_missing_rows.py`, `x1_fix_posthoc.py` (77b9790), `x1_rescore.py` (11744e6, 32e2a75, f9e8291, 6eea84e, 849ec9c), `x1_rule2_posthoc.py` (4318f16) · all critic and ally numeric claims, and every Day node with an error or n/a-fidelity verdict · write-ups `results/R4-X1-critic-arithmetic.md`, `R4-X1-verdict-rule.md` (rev 2), `R4-X1-rescore.md`

**Why.** The R5 draft's balance audit found 22 of 112 Day nodes with internal error verdicts against 0 of 51 critic nodes, and only one check aimed at a critic claim. PLAN item 10 (arithmetic audit of both sides) had never been run for the critics.

**What it did.** Recomputed all 45 numeric critic and ally claims from their own stated inputs (34 clean, 9 with a flagged basis or input, 2 not reproduced in the first pass); wrote one verdict rule (materiality R1 with a symmetric slip test on the author's own stated conclusion and a 25% line; R1c no input-looseness rescue for steep outputs; scope S; self-correction SC; non-sequitur N; fidelity F; unidentified authors U; charity C); re-scored both sides under it. A blind audit of the rule's application agreed on 90% of Day calls and 100% of critic error / no-error calls, found clauses that bit one side harder, and led to rev 2.

**Result (rev 2).** Error verdicts, Day vs critics: 13/81 vs 1/20 (numeric by the author's quoted text, p = 0.29); 16/82 vs 1/31 (formal-statement numeric, p = 0.038); 18/114 vs 1/51 (all files, p = 0.008). Per 10k quoted words: 22.7 vs 10.0. Sensitivity: with the three critic tie-breaks (C5, A3d, B5f) flipped, 16/82 vs 4/31, p = 0.58; at a 10% materiality line 18/82 vs 2/31, p = 0.059. **Reading:** Day's errors are robust to reading (most fail against his own table, equation or text); the audit cannot claim critics err less per argument (critic claims are shorter, and the critic zero or near-zero rests on tie-break clauses).

**For Day.** Three earlier error verdicts withdrawn under one rule: A3a (charity: 35M + 1,140 + 2 x 187M = 409.0M, 0.24% from 410M), G (label slip; the stated 107 survives at 106.5), F (it double-counted F1a's step); A5e and G1a move to the slip ledger. Critic slips recorded: Hancock's 38M match does not follow on his own event basis (B5c, +46%); keruru's 4e-35 is about 10 orders above the exact value at his stated Nₑ; Hancock's E. coli rate is 8.9x below the measured rate; McCarthy mixes 25 y and 20 y generations (ledger).

**For the critics.** The exact identities (k = μ; P_fix = 1/(2N) using the census count) and Mansfield's "1 per generation", McCarthy's 22.5M, Matev's variance figures and a Reddit commenter's 3,840 correction all reproduce; keruru's values reproduce at his own measured Nₑ; Day's s6.4 38,400 slip gets its own Day node (A5h, arithmetic-error). The audit's own C5 figure (1.2e-46) was 41x low and is corrected.

**Verdicts.** See `R4-X1-rescore.md` (both sides, one row per node). Reviews: `results/REVIEW-R4-X1-{correctness,steelman-day,steelman-critic,rule-audit}.md` (review #12).

## GAP-07c — Share of human–chimp divergent sites still polymorphic in humans · `gap07c_polymorphic_share.py` (pre-registered 078850b), post hoc `gap07c_posthoc_toplevel.py`, `gap07c_posthoc_review.py` (ae42a91); runs on na-workhorse · claims A3, A3b, A3c, A3x · full write-up `results/R4-GAP07c.md`

**What it measures.** At GAP-07b's divergent sites, whether the chimp-matching allele is still segregating in humans (1000 Genomes phase 3 on GRCh38; NYGC 30x cross-check on chr21+22, same people, independent pipeline).

**Result.** 15.6% of human-derived divergent SNVs are polymorphic at >= 1% (14.8–16.7% per chromosome), consistent with the human half of CSAC's 14–22%. Human-lineage indels 7.4–8.7% (9.5–10.5% in mask); SVs >= 50 bp 6.8% net (n = 450; short-read, lower bound). The chimp side is not measured. Fixed events per lineage: 17.2–17.9M, so Day's 205M is 10.6–12.6x fixed events (human lineage alone 11.9); combined with GAP-07b, about **8–13x**.

**For Day.** 84.4% of human-derived differences are fixed; large variants are mostly fixed (consistent with his post-divergence remark, Q100); his own remarks on ancestral polymorphism (Q37; 04-28 ¶24) are now credited.

**For the critics.** Polymorphism is real and of CSAC's size; the unit mismatch (about 10x) is untouched. Day's 17.5M, like for like, is 9.8% above the measured fixed SNVs and 2.2% below all fixed events (two offsetting errors); his SNV-only shortfall falls about 9%.

**Verdicts.** A3 contested, A3b supported, A3c supported (status reviewed), A3x supported; comments updated. Reviews: `results/REVIEW-R4-GAP07c-{correctness,steelman}.md` (review #13).

## P1: machine-checked derivations (2026-10-09)
Pre-registered c17b44a; run on na-workhorse (34 s). All 17 identity groups (k = mu, P_fix = i/M, exchangeable low-N_e P_fix = 1/M, empty-start deficit mu E[tau], Kimura/Moran, diffusion and exact fixation times, Haldane's D) and 33 Day-arithmetic rows came out as pre-registered; Q03 (table 125 vs 281.25), Q19 (8 vs 9.13) and Q30 (printed-input rounding) are slips/discrepancies. **For Day:** 30/33 rows hold, the empty-start formula and the -pi^2 N_e/G exponent are exact at the level proved. **For the critics:** k = mu and P_fix = 1/(2N) are exact and independent of N_e (exchangeable models); D is not a constant. **Verdicts:** none changed (re-confirmation); scope limits in the Review resolution. Review: `results/REVIEW-R4-P1-combined.md` (0 MAJOR, 5 MINOR, 6 NOTE).

## B5b: Mansfield's supply with a sourced neutral fraction (2026-10-09)
Pre-registered b707415; arithmetic, na-workhorse. All predictions met. The identity is exact; at 2% the supply is 44x (450k generations) to 69x (252k) short; with f = 0.918 (Rands 2014 complement, an upper bound) and 100 per zygote it is 20.7M over 450,000 generations (20M covered by 3%) but 11.6M over 252,000 (0.66x of 17.5M); with 76.8 per zygote 0.79x and 0.51x. Combined review #15: 0 MAJOR, 5 MINOR. No verdict change. `results/R4-B5b.md`.

## F1b: in-transit fixation count measured (2026-10-09)
Pre-registered fb6aac2; na-workhorse. All predictions met (cell A not fully blind). In transit: 333.3, 17.07, 0.984 against theory 335.5, 16.8, 1.01; Poisson dispersion 0.95-1.00; weak form violated 333x and 17x, an equality at the serial boundary. Review #16: 1 MAJOR (Little's law on the same sample is an identity; wording), 1 MINOR header. F1 open item closed; verdicts unchanged; F1b external -> supported (independent loci). `results/R4-F1b.md`.

## C1e: C1c model on published Holocene N_e trajectories (2026-10-09)
Pre-registered 2c245ec; na-workhorse, 3 replicates. P1-P4, P5 central, P6 met; P5 sensitivity clauses (1.2%, 2.3%) and P7 (R2 within 2x of R0) missed. R0 S21 (Day 21): Gravel 1,127; Gazave 5,164; Coventry 5,102; Nelson 42 (R2 51); controls reproduce C1c. Review #18: 1 MAJOR (25 y vs 20 y generation mismatch, S21 high by 1.4-1.7x; bracketed, not rerun), 5 MINOR. No verdict change. `results/R4-C1e.md`. POST HOC RERUN (review MAJOR-1; script 1c7e463; 25 y clock matched to every source; 6 replicates): R0 S21 Gravel 710 (34x), Gazave 3,387 (161x), Coventry 3,279 (156x), Nelson 31 (1.5x; R2 50); all pre-registered predictions met; conclusions unchanged (see R4-C1e.md).

## G2c / B6c: standing neutral variation under parallel sweep models (2026-10-09)
Pre-registered 1ffd053; na-workhorse. Hn ratio to control 0.97-1.03 at sweep rate 1/1,322 and 1.00-1.01 at about 146 concurrent sweeps; falsifier (< 0.10) did not fire. Missed: A rep1 concurrency (0.5), B concurrency 146 vs [150, 300] (realised fixation rate 1.55x intended, unexplained). Review #17: 1 MAJOR (that account), 5 MINOR. G2c and B6c external pending -> supported as a conditional. `results/R4-G2c.md`.

## E5 / E6: LTEE fixation counts under each rule (2026-10-09)
Pre-registered 49323fd; arithmetic on the two Day papers' tables (no Good 2017 data in the repo; "-906" formula not in text, not recomputed). Non-mutator G_f: snapshot 1,322; first crossing (naive 95%) 824; strict 1,587 (+20.1%); strict plus within-lineage 523; spread 3.04x. Table 1 sums reproduce (5,496 / 7,166 / 8,679 / 723,000). Ara+5's 0 is specific to the snapshot rule (14 / 63 / 119 elsewhere). Review #19: 0 MAJOR. No verdict changes. `results/R4-E5E6.md`.

## F1a: serial use of the latency-derived 19,800 (2026-10-09)
Pre-registered 385df94; na-workhorse. Day's s and N_e scaled (4Ns = 40), W = 7 x latency. Fixations 7.10, 71.9, 702 at supply k = 1, 10, 100 times the serial rate (parallel prediction 7, 70, 700; serial reading 7 throughout). All predictions met. Dividing by the latency is right only at the serial boundary supply; understates by k elsewhere. Does not clear the non-sequitur, and does not test interference or human supply. Review #20. No verdict changes. `results/R4-F1a.md`. Post hoc (fix pass 4971d70, 2026-11-26): the count predictions were fixed by construction (supply set from the serial rate through U_b), so the run is an engine consistency check, not independent evidence; the k = 100 dispersion 1.53 is unexplained.

## B2b: ceiling X = (V_k+2) G/16 against simulated offspring variance (2026-10-09)
Pre-registered 25f14f7 (post hoc fix of an N_e/N slip). na-workhorse. Simulated N_e / Wright (4N-2)/(V_k+2) = 0.998, 1.002, 1.006, 1.022 at V_k = 1, 2, 5, 10; N_e/N 1.33, 1.00, 0.57, 0.34. The formula and the algebra for X are right; "about ten thousand" is reached only at V_k = 0 with the species window; N_e/N = 1e-3 needs V_k = 3,998. Review #21: 1 MAJOR (slip, fixed). No verdict changes. `results/R4-B2b.md`.

## XT: cross-tool replication in fwdpy11 (2026-10-09)
Pre-registered da1c178; na-workhorse; fwdpy11 0.24.7 (no SLiM). Replicated: Kimura u within 2%, beneficial t_fix 2-3x below Day's (2/s)ln2N, exact-chain F_cond, P_fix = 1/2N and t_fix scaling with Ne (not N/Ne), B1c excess 3.8-3.9. Not replicated and not localised: B1 counts (21% equilibrium deficit), B1b expansion 0.699 vs 0.733, B3b non-overlap k/U 0.95-0.96, B3c(e) cohort 0.64 (constant). The deficit rises with per-gamete U (hypothesis). No verdict change.

## G2c A_long (post hoc, 2026-10-09)
Pre-registered 19f91ff. Two 12,000-generation replicates of condition A: concurrency 0.7 and 1.2, Hn ratio 0.988, drift 1.001, zero dropped. L1-L3 met; G2c/B6c external restored to supported (conditional).

## D15: Hössjer's "far exceeds 9 My" (2026-10-10)
Pre-registered b74b6d6 (post hoc f=3 amendment 639b94b); 714-cell sweep on na-workhorse; three reviews (#26-#28) and fix pass 3b88bbb with post hoc `d15_posthoc.py`. In scope of Hössjer's stated premises (m >= 2, specific site kmult <= 1, neutral or valley intermediates; 96 cells) the prediction holds in every cell: p9 = 0, p90 <= 0.017, both N_e, both rho, 20 y and 25 y. The answer flips outside that scope: +1% per-step intermediates reach 9 My in 57-77% of replicates at N_e = 1e4 and 100% at 1e5; redundant sites (kmult >= 10); a non-specific gene set (any m of M, matters from M of order 1,000); his own Table 5 d_max = 1 rows (sites already present). The N_e = 1e5 neutral excess is the omitted ~4N_e fixation sojourn. Proposed verdicts: internal holds, fidelity accurate (critic alternative partial), external contested (provisional; no critic in the corpus engages HO-12; literature leads in gaps RG-02).

## H8 / H5: Haldane's 1/300 in Haldane's regime (2026-10-10)
Pre-registered acd3a9e, post hoc grid extension af09e77, fix pass 6d1359e; hard K = 1000 (726 jobs), Kscale, softJ, softWF; reviews #29-#31. Haldane's 1/300 is confirmed at R = 1.111, D rescaled to 30 (interval 484-673 at K = 1000, bracket 363-727; mean-field about 285-484); the budget's size is ln R (lam50 grows 16-21x from R = 1.111 to 3). Day's verbatim upper bound holds in every window. Term 3 is within R1's 25% (12-18% short) at R = e under the audit mapping. Day's premise sum s_i <= s_max is contradicted in-model under soft selection (conditional on purely relative fitness) and holds under hard selection through the death budget. Hössjer's conditional is confirmed (0.0351 payable from R about 2-2.7, hard). "Slower than 1/300" is conditional on K. Post hoc kscale16 (K = 16,000, 409378f, 60/60 jobs): K1 miss (0.0549 vs 0.072-0.078), K2 indeterminate (D = 30 interval point 546, bracket 473-631 straddles 480), K3 miss (0.571 vs 0.59-0.61), K4 hit (D 22.8, 21.4); the claim stays conditional on K (tested to 16,000), the finite-size explanation is not supported, and the optional K = 64,000 stage is not approved. Verdicts unchanged (H holds / contested; H8 holds / contested; H5 non-sequitur / contested).

## A2e: LTEE-to-human transfer sensitivity (2026-10-10)
Pre-registered 7593be2; calibration (25 combos) and human stage on na-workhorse; reviews #32-#34 (9 MAJOR) and fix pass 63e82f2 with analysis-only `a2e_posthoc.py`. Per generation, adaptive-only supply-limited model: F <= 0.104 at kappa = 1; at kappa = 93,659 (derived from Day's stated factors) uncapped F 7.3-8,970, capped F 1.98-7.1 (Term 3 to 34). The flip kappa* is 3.9-13,050 (central 217): a threshold on supply x beneficial fraction x effect size, which the check cannot set; decoupled effect sizes close the gap in 6 of 96 reviewer cells. On Day's total-throughput basis F = 50,765 per generation, conditional on k = mu (A5c, B5g). Per year is context (A2i). Verdicts: internal non-sequitur (unchanged), external contested with two dependencies; not yet contradicted.

## B3 family: reconstruction of k = 32.3 mu (2026-10-10)
Pre-registered 04f96bd (P1-P6), run locally (arithmetic and a 480-cell grid); three reviews (#40-#42) and fix pass fd9d2de with post hoc `b3_posthoc.py`. 32.3 reconstructs only from base-pair totals (205 M / 252,000 over Bergeron's 7.97e-9 x 3.1e9 = 32.93, 1.95% off; all 8 grid hits use 205e6 or 410e6). With measured events 3.38 (Bergeron mu) or 2.25 (human mu); base pairs like for like 0.39-0.56; after the ancestral term at the mandated N_anc 0.87-1.10 (human mu), 1.31-1.65 (Bergeron mu). Verdicts: B3d internal holds (Day's basis), fidelity misread (the Yoo attribution), external contradicted (per-site k/mu); "median 25 across 55 vertebrates" cites Bergeron 2023 (P6 withdrawn), fidelity and external pending, recomputation queued. The N/N_e leg is withdrawn by its author (B3g); 0.743 as scored in B3c.

## B2 / B: Hard Limits against its own text (2026-10-10)
Pre-registered 3d07343 (P1-P7), exact 2N = 200 chain run locally; three reviews (#37-#39) and fix pass 45edb6f with post hoc `b2_posthoc.py`. The definition k(T) = mu F(T), F = P(tau <= T | fixation) is found (conditional reading); Day's WF demonstration is reproduced (exact mean 396.5 vs 391; 9.3 of 3,000 expected by t = 100, Day's six inside); the asymptotic law understates the exact F by a power-law prefactor (17.8-47x), not an order-one constant; 7.8e7 decimal orders and the X algebra hold. P6 (best-case fill) and the numeric part of P7 failed in the critics' and Day's favour respectively; on HL's own 6.5 My window the H8 census fills to 0.70 (delivered 0.26), and B1d grants a full pipe. Verdicts: B2 internal holds (HL abstract, current size); B internal stays pending: the RH tag of the peroration l.453-457 (Q157) is not clear from the text (dialectic -> non-sequitur against HL's own ancestral-fill text; rhetoric -> holds). Slips S-B2-1..4 and RH-8 in the ledger.

## B3g: what Day's 2026-08-27 concession removes (2026-10-10)
Pre-registered ef6e8aa; combined review (#35, 0 MAJOR) and fix pass a8f10ab. All 11 quotes found; the withdrawn N/N_e family reproduces (30.3, 15.15, 9.09, 30.3, 800,000) and each k/mu factor falls to 1 (9.1x to 800,000x); B4's 200-580 kya returns to 6-7 My (the audit's inference from eq. (7)). 0.743 and 32.3 are not removed. Verdicts unchanged (holds / accurate / supported); credit to Day for the public self-correction.

## F3a: Zeng 2021 and s = 0.001 (2026-10-10)
Pre-registered f9c8ed9, post hoc e9d2284 (PDF control-character strip; P1 failed as pre-registered on Z4); combined review (#36, 0 MAJOR) and fix pass 30bc620. Day's latency (2/s) ln(2N_e) = 19,807 is exact and faster than 4N_e for N_e >= 4,559 (slower at his human 3,300, not carried into the verdict); Zeng's 0.001 is a mean |s| under negative selection, no measured beneficial mean; R1 materiality undetermined. Verdicts: internal pending -> holds, fidelity misread, external contested.

## H8 kscale64 (post hoc, K = 64,000; 2026-10-10)
Pre-registered 15e4941 (K1'-K4'), 60/60 jobs on na-workhorse (7,720 s); combined review #49 (2 MAJOR) and fix pass 4442c99 (`results/R4-H8.md` sections 10, 10.1). K1' miss (lam50 x D 0.0863 vs 0.050-0.068), K2' indeterminate (D = 30 interval 348 at the 10k horizon, bracket 294-368 straddles 300; the same runs give 490 at 20k), K3' hit (R = 2: 0.567), K4' hit at R = 1.111 (24.71) and a marginal miss at R = 2 (23.87). The 10k D = 30 intervals 566 / 484 / 441 / 546 / 348 at K = 500 to 64,000 are not monotone: no K trend is established and the horizon matters as much as K. R = 2 is about 5.7x faster than 1/300 at every K. "Slower than 1/300" stays conditional on K (to 64,000) and the survival horizon; Day's upper bound holds under R1.

## B3m: Day's "median 25 across 55 vertebrates" (2026-10-10)
Pre-registered 5ca5f2e, post hoc 382b580 (PH1, PH2); combined review #48 (2 MAJOR) and fix pass 4442c99 (`results/R4-B3m.md`). The median k/mu from Bergeron 2023 Table 9 reproduces (25.4, n = 55, matched per-year and per-generation; A5 rescaling 1/25.4): fidelity `accurate`. The tabulated terminal-edge (chronos lambda = 0) rates cover about 21 Myr of a 416 Myr root depth (PH1); a lineage-average k from the same tree is at least about 2x mu (PH2, a lower bound), and the 2-vs-25 gap is unexplained: external `contested`. Open: which species failed the tree match (67 of 68).

## FM: Day's "mesas" on the T2T ape alignment (2026-10-10)
Pre-registered d723064 (`fm_mesa_replication.py`), post hoc mirror `fm_mirror.py` 737648e and fix pass 2 `fm_fix2.py` 6aa9bb6 (na-workhorse); reviews #43-#47 (three at 1796620, combined re-review 43dca91 with 2 MAJOR, light review 393a1fd with 0 MAJOR); `results/R4-FM.md`. Against a heterogeneous-mu (shared-rate) null: overdispersion above 80x is window-dependent (3x to 800x) and shrinks to about 2-6; clustering is real and shared (32-53% of human-mesa windows inside chimp mesas vs 0.56-1.0% background); the pre-registered discriminating cells P3, P4, P5, P7 fall on the critics' side; human mesas hold 1.25-2.5% of human-chimp differences. Mirror test: the unmasked F0 human excess follows the reference (R 1.97 on hs1, 0.25 on the chimp reference). chrX F1 100 kb (R 3.76 / 3.39) is one orthologous centromeric-transition window (R 1.16 / 1.11 without it). Edge sharpness calibrated: indeterminate (q 0.76 / 0.63 at 10 kb). Verdicts: FM3 holds / unverifiable / supported (description); FM4 clustering supported, sharp boundaries pending; FM5 holds / unverifiable / supported (non-discriminating); FM7 contested; FM8b contradicted (SNV divergence); FM10 internal pending, external contested leaning critic. Rule-N grep: no Day text states "drift implies a uniform rate"; N2b not triggered; N2d unresolved.

## GAP-06: Yoo 2025 mu and generation times through Day's numbers (2026-10-10)
Pre-registered 49824e0; combined review #51 and post hoc fix pass (`results/R4-GAP06.md`). Yoo's mu is 4.2% above Day's and his human g equals Day's 25 y; the HCB node (24.5 y) adds 2% generations and the HCG node (21.75 y, not human-lineage) 14.9%. No propagated number moves by 25% (max 19.7% as pre-registered; 4.2% once mu is held per year). Day's printed k = 32.3 matches the 24.5 y basis. Counted vs k = mu route, using GAP-07t's 24.14 M, is 2.15-2.58: the clock tension is untouched. No verdict change.

## GAP-07t: divergence events on the T2T ape alignment (2026-10-10)
Pre-registered 547bcd5; combined review #52 and post hoc fix pass (`results/R4-GAP07t.md`). hs1 vs mPanTro3: 42.87 M SNVs, 5.40 M indel events, 24.14 M events per lineage (+14.7% vs GAP-07b; R1 not triggered); 205 M bp is 8.49x events raw, 9.2-10.9x polymorphism-corrected, 10.4x single-copy. Chimp-referenced pass 24.03 M (A5 holds), SNV lineage labels swapped in its raw report (read as swapped). For Day: the count rose again and is low-end for his ~20 M; for critics: events not bp still gives 8.5x or more. No verdict change.

## A2e-alpha: published alpha estimates against the ~191 flip (2026-10-10)
Pre-registered 49824e0; three reviews (#53-#55, 0 BLOCKER, 6 MAJOR) and fix pass e7ecda6 with post hoc `a2e_alpha_gv_acc.py` (pre-registered 164837e). A2e's survival needs about 191 human-lineage adaptive coding substitutions (alpha\* ~ 0.65-1.75%). Bias-corrected estimates all land above it: Boyko 9.3% (95% CL 5.4-12.8%; 1,031-1,691 central, 599-982 at the lower CL), Uricchio 0.135 (abstract only), Eyre-Walker conditional 40%; the lowest compounded Day-charitable row (lower CL, 25% human share) is 299 (1.57x), and A2e survives only if about 36% or more of Boyko's residual is model artefact. Gayà-Vidal's 0.2% is an uncorrected MK null in a rising sequence (FI 1.00), not a count; its 198 accelerated genes give 228 (bootstrap 112-323), 67-136 after an ascertainment correction: at the threshold. All values are model inferences; none observes fixations. Verdicts: A2e internal non-sequitur (unchanged), fidelity n/a for Day, external contested, leaning contradicted; moves to contradicted with a full-text Uricchio (or other bias-corrected human-branch alpha > ~1%).

## L1: human-chimp dN/dS on two gene sets; which method gives Day's 0.80 (2026-10-11; reviewed, fix-passed, integrated)
Pre-registered 868bb60 (post hoc: mixture 35e1755, exon 0f19eed, per-gene c04a1f8, exploratory S' df43563); three reviews (#56-#58, a352991) and fix pass 36c5b85; builder, `results/R4-L1.md`. On hg38/panTro5 codon alignments (UCSC knownCanonical, 23,183 genes) the Nei-Gojobori pooled dN/dS is 0.207 on Ensembl one2one genes (0.200 with CSAC-like filters), 0.271 on all genes and 0.447 on the non-one2one genes. Every one of 32 filter stacks gives 0.23-0.28 (the full stack keeps 13,610 genes; 258 with a terminal-stop convention). Day's 0.80 is not reproduced by any gene set, estimator or filter on a correct frame (per-gene mean 0.25-0.44, median 0.15-0.31). His own single-SNV count is estimator-free: 2.52 nonsynonymous per synonymous, against 0.85 on correctly aligned CDS, and no assembly change raises it; it points to an unidentified extraction/alignment problem (the earlier frame-error attribution is withdrawn, because Day's Q175 contradicts a gene-level mixture). "All genes" is itself syntenic-net aligned, so the complete-extraction route is open (L1b). For Day: Q176 is a valid, discriminating test; the Ensembl analogue gives ~0.21; a gene-set effect exists in his direction (+0.06, +31%, material by R1, a pipeline-level upper bound); ¶15 arithmetic and the hedges are credited. For critics: 0.23 reproduces in kind and 0.80 is not a gene-set property. Verdicts: DN1 pending/n/a/contradicted; DN2 pending/n/a/contradicted; DN3 holds/pending/contradicted (gene-list version); DN4 non-sequitur/n/a/contested (rule N from Day's own P6, P20, P21); DN5 n/a/pending/supported. Open: T2T rerun L1b, CSAC 2005 and an independent ML estimate for DN5 fidelity.

## L6: "ten of twelve" LTEE populations undoing fixations (2026-10-11; reviewed, fix-passed, integrated)
Pre-registered 0b478dd; combined review #59 (a183774) and fix pass with post hoc `l6_posthoc_absorbing.py` (10cfe1e); builder, `results/R4-L6.md`. From Good 2017's public trajectories, Day's >= 95% snapshot count falls in at least one 10K interval in 10 of 12 populations, exactly as he says (sign-only; 7 of 12 at a net fall >= 5, 6 of 12 at >= 10); 28 of 29 of his tabulated cells match. Good's HMM fixed counts never fall, but the fixed state is never left in the published paths (6,834 entries, 0 exits in 34,118), so that is a property of the calls, not a measured absence of reversals. Of 972 exits from the >= 95% set, 34% return, 62% hover, 4.6% are lost. E10: holds / partial / contested ("fixations" relabels a snapshot statistic, A2c/E6; the data cannot contradict "undone" except by definition). The audit's prediction that >= 30% would be real losses missed. Open: Good SI 5.2 and the clade-level states.

## L7: 410 M versus 35 M in Yoo 2025's SI (2026-10-11; reviewed, fix-passed, integrated)
Pre-registered 5b44f3d (sheet values seen during derivation, disclosed); combined review #60 (a183774) and fix pass with post hoc `l7_posthoc_baserate.py` (42df167); local, `results/R4-L7.md`. Mean SNV + gap divergence (SI III.14, 13.94%) x hs1 length (III.19) = 404.2 M (autosomes), 412.7 M (A+X) (medians give 82 M). The route is unconfirmed: on a primitive pool, 410 M sits at the 92nd-100th percentile of random targets (ratio 1.3-1.7), so matches near 410 M are common (the pre-registered 0.83 test is withdrawn, its pool contained the readings). 14.9% is reproduced only approximately (15.05%). Day's printed Zenodo components sum to 222 M (scored at A3a). Every reproducing reading is base pairs, about 8.5x the T2T event count (GAP-07t; different units, an upper-bound contrast). For Day: his locator is accurate and A3x1's "not-found" label was too strong. For critics: the bp-versus-events point (A3x) stands. Verdicts: A3z holds / partial / contested; A3x1 unchanged.

## B9: Q104 "infertile and gone extinct within centuries" mathed out (2026-10-11; reviewed, fix-passed, integrated)
Pre-registered e95f0d3 (exploratory reading-A numbers disclosed); combined review #61 and fix pass with post hoc `b9_posthoc_sensitivity.py` (c20c210); local, `results/R4-B9.md`. Under fully relaxed selection (Lynch 2016 per-generation declines of 0.5%, 1%, 5%; 25 y per generation) fitness halves in 3,457, 1,724 and 338 y and falls to a tenth in 11,484, 5,728 and 1,122 y (W = 0.01: 22,968-2,245 y). Day's own premise 2 (3:1 harmful, s assumed 0.1-1%) gives 12-970 y. So "centuries" is right on Lynch's upper value and on Day's premise 2, and millennia on Lynch's central and mouse values; the literal reading (harmful substitutions fixing like neutral ones, 4Ne generations) gives 1.0-1.6 million y. Owner rule: Q104 `dialectic` (central range touches 100-999 y; survives a 3x band). External `contradicted`, scoped: premises 1 and 2 as worded are false (premise 2 also against R4-L1 dN/dS ~0.21-0.27); the conditional's arithmetic is supported on reading A. Internal: reading-dependent (RD, 2026-10-11): `holds` on reading A (verdict field), `non-sequitur` on reading B (N2a). Fidelity unverifiable. GAP-05 now computed (R4 GAP05). For Day: his worry is Lynch's mainstream mutation-load concern. For critics: the antecedent never obtains.

## RHclose: the owner's RH rule on C7 (Q96) and Q157/Q158 (2026-10-11; reviewed #62, fix-passed, integrated under RD)
`results/R4-RHclose.md`; pre-registered, post hoc `rhclose_posthoc.py`. C7 tag is reading-dependent: fixation count dialectic (P <= 1e-17 from p0 = 0.5 in 280 gen; inference non-sequitur at C), strict allele-frequency drift rhetoric (F_drift 0.0070-0.0139, 23-46x the 3e-4 edge), census reading pending a sourced census (flips at about 8.2e5). Q157/Q158: rhetoric on F over 6.5 My (0.697), dialectic on D (0.256), Takahata 1e5 (0.281), S and 2 My (0.025). Verdict field = reading in which the quoted statement is most defensible (RD consistency fix, owner-approved 2026-10-11): C7 non-sequitur / contradicted (conclusion; count supported) on the fixation reading; B internal `non-sequitur` (the dialectic readings are closest to literally true), with `holds` scoped to B2 (lineage conclusion "no dialectical support offered") on F over 6.5 My recorded alongside. A2e external is SCOPED, not reading-dependent. C and B2 unchanged under every reading. For Day: the count is literally true and 'nearly empty' is true on HL's 2 My window. For critics: neither reading rescues the inference or the lineage-level closure.

## RHclose-critics: the same test on Hancock, Myers, Mansfield (2026-10-11; reviewed #63, fix-passed, integrated under RD)
`results/R4-RHclose-critics.md`. RH-15 Hancock: dialectic on H1-printed (0 of 4 overlap) and H2-excl (k = 3), rhetoric on H1-applied (2 of 4) and H2-incl (k = 4). RH-20 Myers: rhetoric on M2 (MITTENS 3.0), dialectic on M3 (Appendix A chain), M1 uninformative. RH-18 Mansfield: dialectic on existence and scaling, rhetoric on strict "only" (x100). PZ-03: 11 / 7 / 2, exact. Myers's "sequential" description of MITTENS 3.0 entered in the slip ledger with both readings (R1 error literal, slip conditional). No node verdict changes. For critics: the printed formula really has no selection term; the Appendix A chain is non-sequitur. For Day: the applied math has been run on 3-4 of Hancock's 10 classes; the post does not engage MITTENS 3.0's parallel counting.

## A2e-alpha addendum: Uricchio 2019 full text (2026-10-11; reviewed #64, fix-passed, integrated)
`results/R4-A2e-alpha.md` addendum; `a2e_alpha_uricchio.py` (7d68de9). Human-lineage, bias-corrected alpha 0.135 (HPD 0.096-0.17): 798 (4.2x the flip 191) on the most Day-charitable row, 11-21x on the paper's own base. Owner accepted the two-reading scoping: A2e external `contradicted` for the any-effect-size per-generation count; strong-only (point 455, lower HPD 0) and fitness-weighted stay `contested`. For critics: second independent full-text estimator, interval 5.5x above alpha*. For Day: model inference, 72% weak, strong-only not interval-secure, trigger set by the scorer.

## GAP05: slightly deleterious fixations from a sourced DFE (2026-10-11; reviewed #65, fix-passed, integrated)
`results/R4-GAP05.md`; local. Kim, Huber & Lohmueller 2017 DFE, Kimura fixation: about 15,000-21,000 coding slightly deleterious fixations per lineage; log-fitness decline 0.29-0.43 on the pre-registered base and about 0.8-1.1 on a divergence-calibrated base (post hoc), against ln 3 = 1.10; predicted dN/dS 0.21-0.25 matches R4-L1. GAP-05: computed on a sourced coding DFE; noncoding unsourced. For Day: the premise is supported and the calibrated base reaches ln 3 for some rows. For critics: no pre-registered row reaches ln 3 and the DFE reproduces dN/dS with no fitted parameter.

## HF: H follow-ups, soft-rate limit, truncation, synergy, intervals, GAP-05, and post hoc run ph (2026-10-11 to 2026-10-13; reviewed #66-#69, fix-passed, integrated)
`results/R4-HF.md`; na-workhorse and builder (main 1,720 jobs; `ph` 410 jobs, 454.8 CPU-h, 0 cross-host mismatches). Hard cap reproduces (PA3). Soft selection (purely relative fitness) and truncation holding N = K sustain >= 0.8-1.6 substitutions per generation at R >= 1.111 (>= 217x the hard cap), but cannot go extinct in-model and the cost per substitution is not reduced, only not charged (softWF D 16.2-16.8; about six-fold higher under noisy truncation). Mix with hard share h: boundary about 1.3-1.7x the H8 hard cap at h = 0.3 (Term 3 holds, 0.83x and 1.05x) and about 2.6-3.5x at h = 0.1 (R = 1.111 marginal on a 4-of-8 tie; R = 2 sharp 3.5x). Truncation keeps 1.6 per generation at genotypic share 0.1 (tested limit). Post hoc `ph`: softJ failures were a fill lag (80/80 long-burn pass; no K effect up to lam 1.6 on the late trace window). Quadratic synergy against an absolute optimum lowers the rate. Intervals: Day's 1/300 conservative at R = 1.111 for every K tested (PC3). GAP-05: 9-generation figure is the second horn of Day's dilemma; selection alone lowers the harmful count 4.5x; S3 2.39 is the upper-end scenario only. Verdict values unchanged (H, H8, H5 external contested); scope text added. Open: long burn at lam 0.8/1.6 for R = 1.05; more runs at the h = 0.1, R = 1.111 tie; synergy arm under relative fitness; density-compensating arm; sourced h (L2); sourced human beneficial DFE.

## L1b: T2T rerun of the human-chimp dN/dS (2026-10-13; reviewed #70-#72, fix-passed, integrated)
Pre-registered 0fe3c7f (pre-run notes 5e64f0a; post hoc `l1b_posthoc_x1_breakdown.py` 9c4a359); three reviews (3415770, e163ca2, 8c34996) and fix pass 098ac12; na-workhorse, 4 min, `results/R4-L1b.md`. GENCODE v35 CAT lifted to hs1, chimp mPanTro3, Cactus MAF, Nei-Gojobori pooled. Band **CRITIC**. Bases paired by alignment column: V0 ALL 0.271 (19,310 genes), Ensembl one2one 0.238 (0.208 with CSAC-like quality filters), syntenic 0.209, non-one2one 0.459; 0.246-0.293 under every chimp-row choice; 0.214-0.283 over all 32 filter stacks (Day: none below 0.65). All six critic-side predictions hit. The "different assembly / complete extraction" routes to 0.80 are closed for this alignment and annotation (non-one2one genes would need pN/pS 3.95; the 1,090 genes not in the set about 10). Gene-set effect in Day's direction on T2T too: ALL over one2one +0.033 (+14%), +30% over the CSAC-like set, +3% among syntenic genes (L1 on hg38: +31%); stated with all numbers, no materiality label added. Day's own table shows +0.003. Day credits: named testable assemblies; 98.8% completeness reproduced (98.87% of CDS bases); strict stack's near-empty count reproduced (9 genes) under the literal stop filter. Audit miss A4: a naive position-by-position extraction of the first chimp row (X1) reads 0.853 pooled (share 60.1%, carried by 13.7% of genes; 0.52-0.58 with a stop filter, 0.82-0.86 without), not 0.28-0.60. Post hoc breakdown: first cause an in-frame indel 55.7% of the excess, coverage hole 28.8%, frame-changing indel 8.4%, exon edge 7.1%. Recorded as "a candidate error class with a real-data instance", credited to neither side; LOCATED not licensed; his pipeline unseen. The 1.16% of codons the column pairing leaves out (129,092) are bounded only to 0.56-0.85 here (tested by L1c). Verdicts: DN1 external `contradicted` (reading-dependent: A sets the field; B reproduced in kind, identity `untestable`; C pending L1c), DN2 and DN3 `contradicted` (DN3 extended to the alignment-level version), DN5 `supported`; no verdict value changed. Open: Day's per-gene table (Q176), GENCODE v46 on hs1, an independent estimate for DN5 fidelity.

## L1c: alignment method against human-chimp dN/dS (2026-10-13; reviewed #73-#75, fix-passed, integrated)
Pre-registered 536b19b (amended post hoc, pre-run, 0e0e840; synthetic `transfer` table and post hoc `transfer-excl` 6c5d8cf, 40e4021); three reviews (3429895, 02b87c6, 8742998) and fix pass 140a69a; na-workhorse, `results/R4-L1c.md`. Band **CRITIC** on the registered and the amended rule, both source sets. The audit's protein-guided arms (in-script Gotoh aligner, BLOSUM62, applied to codons Cactus had already paired) lower pooled dN/dS by 2.3-5.8% on all genes and 1.3-3.7% on the real 2005 list (U0 0.271 and 0.219); the claim needs 71%. Direction is Day's in every arm: dropped codons are nonsynonymous-enriched (0.71-0.85 against 0.479). The strict stress arm PAF2 lowers the estimate by a third. Held CSAC 2005 Methods: the 13,454-gene set came from the BLASTZ genome alignment (Clustal W only for a 7,043-gene subset), so "the 0.23 was produced by protein-guided alignment" misreads the source; U0 on the real list reproduces both figures of Day's "Published" row with no protein step (0.219, 42.6% against 0.2300, ~40%); like for like at CSAC's site ratio about 0.265. Site-model sensitivity: 0.271 becomes 0.385 at kappa-hat. Synthetic transfer table: realistic arms return the truth at moderate clustering; near-total replacement runs show the mechanism (lenient trim and Gblocks rule 55-65% low); the register-broken extraction reads 0.81-0.83 at a truth of 0.22. No arm sees the 1.40% of codons Cactus does not align (351 genes); for them to lift the pool to 0.80 they would need pN 0.67, but a rise of order 10% is open (Reading d, not tested). Registered Reading A is "invalid as registered (BLOCKER-1)" (PF2 invalid); the amended value `contested` is the result of record. Audit misses stated (A10, N/S at kappa-hat, CSACp against ALL, UT 0.853). Verdicts (proposed, applied): DN6 external `contested` on reading b2 (mechanism and direction), b1 `contradicted`, fidelity `misread` on reading a (broad reading `partial`/`unverifiable`), both reading-dependent; internal `pending`; DN1, DN3 not moved. Open: external codon-aware aligner from an independent chimp CDS (a condition on any move past `contested`), threshold dose-response between PAF1 and PAF2, replacement density against Poisson, a registered rule for Q183, Day's per-gene table.

## FMnull: neutral-null calibration of "more than 80 times more variable" (2026-10-13; reviewed #76-#79, fix-passed, integrated)
Pre-registered 48241c7 (pre-run amendments cc5e6dd, 408ba53); na-workhorse; reviews af8a960, 5a36667, 64c2dba and fix pass 2802425 with post hoc `p45fix`, `simphase`, `fixpass`; `results/R4-FMnull.md`. **No verdict value moves.** Both sides: under R1 (variance over mean, the reading "overdispersed" names) Day's sentence is true of the held alignment at W >= 1 Mb in all ten lineage-by-masking cells (F2 at 1 Mb: H 89.4, C 89.5, B 88.3, G 85.1, DHC 253), and it is as true of chimpanzee, bonobo and gorilla as of human (phi_H / phi_C 0.97-1.04 from 1 kb to 3 Mb). Wherever it is true at W <= 1 Mb the measured index is inside or below the mechanistic neutral band (index / N_hi 0.11-0.91 over eight parameter sets; none DAY, none above N_hi; pedigree de novo mutation variation alone reaches the measured 1-Mb dispersion). Against that, the check has little power: every non-dominant planted block scenario (down to a doubling over 2% of the genome) scores CRITIC or MARGINAL-IN, no Day-side criterion could be met by a mechanism smaller than the one Q169 (b) asserts, S2 as registered cannot fire even for that one off the window grid (a defect of the audit's criteria, not counted against Day), F2 phi_HC is above the lambda_M = 0 gBGC bound at 1-10 kb (absorbed by a lineage-specific mutational share of 0.04-0.07), six cells at 3-10 Mb are above the Francioli-edge bound (none DAY), most brackets are unsourced, and only alignable sequence is measured. The dominant planted scenario does score DAY at 100 kb (masked band), and the data are 22-31x below it in phi_HC at matched exposure, so the null does not absorb everything. R2 (SD ratio > 80) is true in no measured cell; "80" at W <= 10 kb is an extended reading, UNTESTED (`unverifiable`, rule F). Audit's own errors (label bug in P4/P5, grid-phase dependence of P8 (ii), invalid phi_cov, S2 criterion) recorded under "Both". Day has released no window, statistic or code. FM3 external `supported` as a description, non-discriminating (reading-dependent, R1 sets the field); FM10 internal stays `pending` (owner decision), external `contested`, no defeater against FM10 licensed.

**L5 (ancient-DNA zero-fixation power analysis; 2026-10-13).** Pre-registered 0e6da82 (pre-run notes 5e64f0a; launch fixes 369354d, 30e1302; post hoc `l5_posthoc_v3.py` c9f3d69); combined review #80 (d7f70ec; 0 BLOCKER, 7 MAJOR, 10 MINOR); fix pass 0b0431c. Band CRITIC. At Day's required rate (15,556 completions per window, face value) the expected count of his zero-reported statistics is effectively 0 for every s <= 0.02, including Q44's 1e-3: no simulated sweep registers at s <= 0.01, and the result rests on sweep-time arithmetic (window 280 generations, a sweep about 1,000) corroborated by a direct trajectory bound; the mainstream model predicts about zero (at most 4.7e-31). At s >= 0.05 the panel registers hundreds to thousands of events (positive control passes; P(0) below 1e-69), so his zero excludes any strong-sweep rescue of the required rate; the crossover s* is 0.03 to 0.05 on B10, 0.05 on Z50, 0.1 on Z10. Day's side: the observation stands; the test could not have come out DAY at s <= 0.01 (registered arithmetic), so "not DAY" says nothing against him; Z50 and Z10 run low at strong selection because the hitchhiking formula understates monomorphy (against Day on those statistics); the panel does not hide strong sweeps (credit to the C1 mechanism's limit, but not to C1a's sign, which is untested). Critic side: a zero carries no information at s <= 0.02; no completion began below 50% at 7,500 BP. Audit's own: two launch bugs, P7 registration inconsistency, the V3 bias direction stated wrongly before the run and withdrawn, the "5.7" and "4.8" panel figures (annotated, slip S-L5-1), "15 orders" printed as a margin; six of eight predictions missed in part. **No verdict value moves:** C external stays `contested` (reading-dependent; `contradicted` (scoped) under R-a and R-b; the registered field flip is withheld), C1 `supported`, C1a `contested`. Open: C1a's sign (random-SNP comparator), D3 a partial sensitivity, which of B10 / Z50 / Z10 is primary, sizing the Z50 / Z10 understatement, sweep independence at F = 15,556 and s >= 0.05.

## Q93close: the "remotely close" test on Day's "In any population over 10,000, neutral substitution will not fixate at all" (2026-10-13; reviewed #81, fix-passed, integrated under RD)
`results/R4-Q93close.md`; pre-registered 0ee6292, 25 readings (window x meaning of 10,000 x criterion). Tag reading-dependent, value `dialectic`. Leading readings: (i) the 7,000-year window imported from Q96, 280 generations, cutoff about 70, true with large slack (the 10,000 does no work); (ii) 10,000 as N_e with Hard Limits' 2 My window and criterion, cutoff 20,000, CLOSE (2.0x). With no window the substitution rate is mu at every N (false, no cutoff); Hard Limits' census frame puts the cutoff at 35,000 to 113,750, McCarthy's 9 My at 90,000 or more, the C7 drift standard at 1.4e6 (rhetoric). Counts: TRUE 4, CLOSE 2, OFF-10x 6, OFF 13 (a row count, not a vote). Registered slip: 0.63 predicted for F(4), 0.606 actual (P6). No verdict moves; B2b gets a Readings table. For Day: the sentence is true on the window his next sentence invokes and nearly located on his own N_e frame with the 2 My window, and "the time component matters" is right (fill 0.61 within 1 My at N_e 10,000). For critics: true only for windows under about 1 My, where neutral drift predicts it at every population above a few hundred; on Hard Limits' own windows the ceiling is 35,000 to 114,000, and a hard limit at 10,000 does not follow (non-sequitur at C).

## B2f: the "closed-form" F(T) = exp(−π²Nₑ/T) added to Zenodo 22903977 on 2026-10-13 (reviewed #82, fix-passed, integrated under RD; low-stakes tier on stated conditions)
`results/R4-B2f.md`; pre-registered 4213c5e (label criterion-only: bands set by hand arithmetic, so seven of seven hits show correct arithmetic and an agreeing second route, nothing more); local, 1.4 s; fix pass de3c1a2 (post hoc: identity re-verified at 120 digits). The record was retitled "k ≠ μ: The Finite-Time Collapse of Neutral Substitution Theory" and its file replaced; the diff is the title, one paragraph of §1 and one reference, with §2-§6 and the abstract word-identical. The exact conditional law is F = (4π/x)^1.5 e^(x/16) Σ (−1)ⁿ(2n+1) exp(−π²(2n+1)²/x), x = T/Nₑ. For Day: the exponent is exact in the short-time limit (local exponent 9.795, 9.499, 8.432 at x = 0.05, 0.25, 1 against π² = 9.870); the derivation route he describes is real (the arcsine coordinate is Hard Limits' own transform; the resummed eigen-expansion has exp(−π²Nₑ/T) in its leading term, equal to the exact F to 1 part in 10⁸ for T ≤ 4Nₑ), with one wrong word, "eigenvalue"; in the stated domain the prefactor does not move the conclusion; from an empty start, the paper's stated premise, k(T) < μ at every finite T, and his 15.9% is the exact value (15.87%). For critics: as an equality the formula understates F at every T (3,997x at x = 0.05, 47x at 1, 7.2x at 4, 1.48x at 25.2) and is more than 25% off at each of the paper's three Nₑ (0.676, 0.141, 0.085 against 0.99999, 0.761, 0.606; audit substitutions, not Day's figures); it is within 25% only for T ≥ 44.2 Nₑ (ratio convention; 34.3 on the other); read as its source states it (T ≪ 4Nₑ) it applies to none of the paper's inputs; the dominant eigenvalue gives the opposite law, 1 − F ≈ 3 exp(−T/2Nₑ); from a stationary start the flux is exactly μ. Reading-dependent: A (a relay of Hard Limits' asymptote) sets B1e's fields (`holds` / `partial` / `contested` on the start state); B (literal equality) `non-sequitur` / `misread` / `contradicted`, on the paper's own F_X integral, mean and SD. No claim node B2f (it would count B2a's law twice); no verdict on B1, B1a, B2 or B moves. Ledger: slips S-B2f-1..4, RH-30 (the title), versions row extended.

**O5 revert (D-21, 2026-10-13, EVO-58; no run).** B `verdicts.internal` `non-sequitur` and A2e `verdicts.external` `contradicted` (scoped) went back to `pending` because each moved a load-bearing field on one review where three are required (MA-03). The superseded reasoning stays in each field comment, marked SUPERSEDED. This is not a finding that either value was wrong, for Day or for the critics; both fields wait for three reviews each. New tallies: internal 132 holds, 18 non-sequitur, 2 arithmetic error, 52 pending; external 34 supported, 116 contested, 17 contradicted, 6 untestable, 48 pending. **Tally trace (2026-12-11, no field edited):** the difference from milestone 14's totals line (internal 131/19/2/52; external 34/115/18/6/48, HANDOFF at `20bcecf`) is fully explained by one claim, B1e (`B1e-chalub-2022-reading.md`), whose `internal` went `pending` -> `holds` and `external` `pending` -> `contested` in `1d0bf6c` (integrate B2f, review #82), which lies between `20bcecf` and the revert `2740ded`. Arithmetic: internal holds 131+1 = 132, non-sequitur 19-1 = 18 (B reverted), pending 52-1+1 = 52; external contested 115+1 = 116, contradicted 18-1 = 17 (A2e reverted), pending 48-1+1 = 48. No other claim-file verdict field changed in that range, and no field looks wrong.

## VID-01-score: scoring the Gutsick Gibbon panel (video AqC1ZM4icms) against MITTENS 3.0 and branch G (2026-10-14; reviewed #83-#85, ruling check #86, fix-passed, integrated)
`results/R4-VID-01-score.md`; registered e857d1f (predictions committed and pushed before the text was fetched; byte-identical since); a scoring pass over a committed record, no simulation; re-fetched MITTENS 3.0 sha256-matched. Three-review tier (D-23); lead rulings R-8..R-15 (9699aa9); fix pass 88c444d, post hoc band 3d 83f4f4d. **One verdict field moved: Ge `internal` `pending` -> `holds`** (band 4a: "Bernoulli" occurs once in 3.0, a rhetorical clause, undefined and underived; "Averaging", "averaging problem", "law of large numbers" and "polygenic" occur 0 times; the addendum's "These are not averages" answers an objection rather than retaining the Averaging Problem). **A4d `holds` and A5h `arithmetic-error` / `pending` were tested and did not move**: A4d is verified against the re-fetched text (3.0 has no `d` term and applies no d multiplier to its generation count; an overlap correction survives by citation inside the section 8.6 rate, in Bio-Cycle "effective generations"), is SCOPED, not reading-dependent, and the panel's GGR-13 is scored `partial` under the governing reading (c): accurate core, inaccurate elaboration (252,000/27,600 = 9.13 against a printed 8). **Credit to the critics:** the panel's recombination answer is on point against a premise 3.0 states in section 2 (with R4-G1's free-recombination 1.029 +/- 0.022 behind it, and the pre-registered linkage row failing), and the infinitesimal-model answer is the top of "on point" against GGR-19, a different angle from G5, not a weaker one. **Credit to Day:** the Barrier is absent from 3.0, so branch G's attacks do not reach the current headline argument; the panel splits about 3.0 itself; the d = 1 choice is recorded by the panel as a concession. **The audit's own errors:** the pass found three standing audit errors against the critics from this source (the last: "clean of the d coefficient"), corrected its own headline, and booked one pre-registration miss and two registration defects (a non-exhaustive Q1 band table; an RD instruction the rule did not license). Open: Ge external `contested` (proposed, not applied); C2 line 8 (own three-review task); MA-08 vocabulary (batch 15).

## L2: a sourced hardness h for humans, two routes (2026-10-14; reviewed #87-#89, fix-passed, integrated; load-bearing tier)
`results/R4-L2.md`; registered ade0542 (criterion-only), run 1d9a32f on the workstation (stdlib arithmetic, under the trivial-check allowance), fix pass EVO-46 with post hoc `l2_fixpass_posthoc.py` (b13aab3). Both routes yield sourced statistics that are **proxies for h** under the audit's mappings A1 and M-b1 (neither recovers h when applied to the HF mix model): route (a), one population-regulation estimate (Madsen, Robertson and Ye 2019, working paper) gives [0.125, 0.256]; route (b), ten Crow-index and episode records from pre-transition populations gives [0.284, 0.641]. The routes are DISJOINT (gap 0.256 to 0.284), which may mean the mappings measure different quantities. Governing hull [0.125, 0.641], band **B-MH: no verdict value moves** on H, H5 or H8 (all stay `contested`); no registered or review-added reading reaches B-HH or B-LL on its own. Scores: Day PD miss, PD-w hit (reading-dependent: miss under R-a2/R-a3); critics PC and PC-w miss; audit 4 of 5 (PA-2 vacuous, Byars 2010 not retrievable). All side predictions are audit constructions (rule S). **Credit to Day:** on the registered readings no eligible record on either route gives a proxy below 0.1; the same source reaches high as well as low h (Table 4 median about 0.70-0.74); the in-model cost exists at every h > 0. **Credit to the critics:** no sourced support for h > 0.3 on route (a) and the audit's prior 0.1-0.3 is met only by route (a); route (b) uses female-only indices that may bias h upward; the mapping validity point (SD-1) cuts against route (a)'s low end. **Audit's own limits:** R-E2 dropped the registered mortality conjunct; h stays a declared bracket, proxies recorded beside it. Open: tool validation of A1 and M-b1 on the mix model (Open 7, low-stakes); R unsourced (V17); Stearns/Byars texts (owner list).

## B1e-Q2: B1e's second Statement quote (the 1/(2N) blog sentence) and the Kimura (1955) link (reviewed #90-#92, fix-passed, integrated 2026-10-18 as bookkeeping; lead rulings B-R31..B-R35 closed, no verdict value moved)
`results/R4-B1e-Q2.md`; pre-registered 68fcefb (label criterion-only: both texts were read and the algebra done before registration); local, under 5 s; post hoc P7 diagnosis `b1e_q2_posthoc_p7.py` (56c6847); fix pass 3c9df34. 10 of 11 registered items HIT; P7 MISS, band X, traced post hoc to the audit's float x grid against an exact-decimal x on B2f's side (coef_err 0.0; with matched arguments Chalub's b(t; x0)/x0 equals B2f's eigen-series to 68-160 digits). P8 band U: Kimura (1955) primary text not held, so the link stays `unverifiable`. **Credit to Day:** probability conservation alone does not fix the fixation/loss split if mass leaving one end may be booked at the other (P5, an identity); Chalub adds the two laws to (7) from outside and says they come from the discrete process (C1, C2, C13); the classical solution alone decays (C5). **Credit to the critics:** "1/(2N)" is nowhere in Chalub and he never calls the laws an assumption; the second constraint is the classical solution's own boundary flux (P4, identity, 5e-64); P_fix = 1/M holds in Wright-Fisher, Moran and a beta-binomial chain (P6b); Chalub's second law is conservation of ϕ and holds with selection. **Audit's own limits:** the P7 miss is the audit's bug, credited to neither side; P4 and P6b are identities that could fail only through a bug. **No verdict value is set.** Registered R-A values equal B1e's current ones (`partial` / `holds` / `contested`) and were set by B2f for the Zenodo sentence only. **Rulings closed 2026-10-18** (`docs/research/DECISIONS.md`, lead rulings B-R31..B-R34, re-ruled by B-R35 after EVO-94's fresh-reviewer check `results/REVIEW-R4-B1e-Q2-ruling-check.md`): R-A stays a plausible reading of QB (B-R31); QB's external under R-A is `contested`, the registered value (B-R35 accepting RC-1, replacing B-R32's `contradicted`), with `supported` barred on P3 with P4; the conjunction rule for two Statement quotes in one field is B-R33 with RC-5's corrections; P7's value item is ruled mis-specified, option (b), so the registered X move does not fire (B-R34). **No verdict value moves anywhere in B1e** (external `contested`, fidelity `partial`, internal `holds`). Still open: Kimura (1955) primary text, an owner decision on outside input (P8 stays band U).

## L3: asymptotic-MK alpha on the human lineage against the A2e flip (2026-10-19 run; reviewed #93-#95, fix-passed e5e1a7d, integrated 2026-11-01; no verdict field moves)
`results/R4-L3.md`; registered f5b7e5e (`l3_amk.py`, md5 `ae4a764e...`), run on na-workhorse 2026-10-19 (AFR 661 samples, upper-case AA, window [0.1, 0.9], 19,504 transcripts; Dn 28,565, Ds 39,192); input provenance of the hand-patched `sites.vcf.gz` recorded at 8a55574. All seven gates pass. Governing asymptotic alpha **P = -0.0200**, interval [-0.0743, 48.9101] (bootstrap upper bound 0.0921; the MC upper tail above 1 is registered behaviour), against h = 0.0175 and l = 0.00556: band **B5**, move row B5, licensed value **`contested`**; no sensitivity row S1-S5 reaches l. Score: DS and DS+ hit, CS and CS+ miss, the audit's own Q1-Q9 5 of 9 (Q1, Q2, Q5, Q8 miss). **Credit to Day:** the audit's bias-corrected human coding alpha is about zero (every S1-S5 point below l), it agrees with Gaya-Vidal's DAF >= 60% value (0.002), and the "aMK baseline 0.076, 4.4x" line in the superseded `contradicted` basis is struck as registered (0.076 is not reproduced as a point; it lies inside the bootstrap interval). B5 was the best outcome the design could realistically give Day (B6 needed P about -0.107). **Credit to the critics:** the interval reaches 0.092 (5.3x h), above the flip; the registration capped even B6 at a lean (HM7 underestimation); the weakly adaptive component that aMK leaves uncorrected is what the any-effect-size reading counts (Uricchio: alpha 0.135, 72% weakly adaptive; ABC-MK 0.135 against aMK 0.076 on the same samples); the correction from the classic MK (-0.8423) is very large; pipeline choices move aMK by up to 0.096, more than the whole alpha* band. The outcome is also what the critics' neutral-theory position predicts, so it does not separate Day's ceiling from that position. **No verdict field moves:** A2e external is `pending` (D-21) and L3 licenses no move against `pending` by itself; internal and fidelity untouched. Open: the AA README quote (needs a fetch), and section 6's proposal for each value F the D-21 chain yields (waits on the owner, O-17).

## A2e-fidelity: how the "LTEE as ceiling" passage uses its sources (reviewed #96, fix-passed da89938, integrated 2026-11-01; A2e fidelity `pending` -> `unverifiable`, owner approval stage)
`results/R4-A2e-fidelity.md`; criterion-only pre-registration 0fd4581, write-up 0f8f64a; non-computational (no script, host or fetch); held MITTENS 3.0 main text (sha256 `0287f54b...`). Twelve uses scored under rule F: 1 `unverifiable` (U6, LTEE Ne ~ 3 x 10^7, a non-standard number stated without citation; `ltee.Ne_effective` verified: false), 0 `misread`, 0 `partial`, 0 `accurate`, 8 `n/a`, 3 not scored (Gerrish & Lenski 1998, Couce et al. 2024, Blount et al. 2012: cited, not held). Reading fixed by the formal statement (A2e is SCOPED, not reading-dependent); R-attributed recorded as `n/a`. **Credit to Day:** no held use is misread or partial; the ceiling is presented as his own inference from listed properties; his 3e7 is within about 10% of the audit's own (also unsourced) 3.3e7 and the LTEE-versus-human ordering holds across R4-A2e's 3.3e6-1e8 sweep, so `unverifiable` is a citation gap, not an error. **Credit to the critics:** the load-bearing advantage list cites nothing; the held Good 2017 text (many variants competing, serial-sweep model rejected) cuts against "no recombination overhead" as an advantage (an external point, A5f). Lead ruling: Lenski 2023 sits in Day's reference list with no in-text call and is not a citation under rule F; the `pending` reading is recorded, not taken. Open: fetch Gerrish & Lenski 1998 (first: does it report interference observed in the LTEE or model it?), Couce 2024, Blount 2012; a source for LTEE Ne (Lenski 2023 first); reading them can move the value. Audit's own errors recorded: the claim table's "verified" rows are quote checks, not scored Day uses; "Fidelity n/a unchanged" lost its scope.

## B3-internal: rule RD on the B3 umbrella's internal verdict (reviewed #97, fix-passed 4360f38, integrated 2026-11-26; no field moves)
`results/R4-B3-internal.md`; non-computational (no script, host or fetch); nothing pre-registered, no prediction scored. B3 quotes three statements: B3-1 (19- to 46-fold, no k/mu and no Q-id), B3-2 (0.743, B3c `non-sequitur`) and B3-3 (32.3, B3d `holds`). Read as convergent (some route follows) the umbrella would hold on B3d alone; read as conjunctive (each follows) it fails on B3c. RD ranks readings of one quote, not joinings of an umbrella's quotes (a defensibility ranking over joinings would always hand the speaker the best of his quoted children), so no rule sets the field: internal stays `pending`, B3 is neither reading-dependent nor scoped. Day side: `pending` is no verdict against him and withholds a credit his own arithmetic earned (32.3, 1.95% off); 0.743 is not charged twice. Critic side: `pending` is not `holds`; the one holding route is externally `contradicted`; B3-1 as quoted carries no k/mu. Open: an umbrella aggregation rule (owner; ROADMAP B5 related).

## E5-external: external verdict on E5's artefact claim (reviewed #98, fix-passed 3269481, integrated 2026-11-26; E5 external `pending` -> `supported`, scoped)
`results/R4-E5-external.md`; registered `e5_external.py` (4cfe7e5), run on na-workhorse (raw 0bfdfbf), bands A2 | G5 -> `supported`. The -906 is the n = 2 clone-pair correction, not a fixation count: Ara-2 is positive under every rule on record (708 at 50K and 730 at 60K by s3.2, Good HMM 939 / 977, Day's Z23105291 strict 94), and Ara+5's 0 at 60K lies beyond the last sample (57,500, F95 14). Day side: the correction is right in kind for an unstructured sample, his data handling reproduces every measured cell, and Ara-2's sub-population structure is real (94 whole-population against 1,816 within-lineage; the pair is likely cross-clade), so this is not a finding that the structure is an artefact. Critic side: RE-10 and RE-03 hold (the negative value comes from the correction); RE-04 is right about the cell, but the zero is a non-measurement, the audit's diagnosis. Open: the Tenaillon 2016 `.gd` files (owner-approved fetch only).

## F8d: M-126, gene flow as "a structural hindrance to the pace of fixation" (reviewed #99, fix-passed 49ee161, integrated 2026-12-11; no verdict field moves)
`results/R4-F8d.md`; registered `f8d_m126_island.py` (adb7838), run on builder (raw e00bf70): 10-deme island WF, soft additive selection, conservative migration, no extinction, 4nm 0.2-20 and panmixia. Engine bands passed. Rate: r_P 0.981-1.048, 15/15 invariant (Maruyama; critic hit under the R-rate reading, scoped to that domain; Day's first clause "gene flow doesn't help" holds, the second "structural hindrance" fails). Latency: r_T 1.76-1.87 at 4nm 1, 4.53-5.49 at 4nm 0.2, about 1/(1 - F_ST); under the field reading L-a Day's direction is supported inside the model, material under R1 only when 4nm < ~0.6 with an empty start (M-201), real structure unknown (conditional, not a win for either side; the critic reply that Ne 1e4 may already be structured is recorded beside it). Literal reading L-b: contradicted, more gene flow speeds fixation (z -31 to -92), and a rule N candidate on Day's step I -> C (too little gene flow is the obstacle, the conclusion names the remedy). Untested: hard selection, extinction-recolonization, unequal demes, K4 post-split flow. The gene-flow quote is not re-checked against held text. Reading-dependent: one (M-126 object, no claim file).

## F8b: M-506, can serial sweeps of new mutations finish inside E2's window at s < 0.01? (reviewed #100, fix-passed 738e54b, integrated 2026-12-10; no verdict field moves)
`results/R4-F8b.md`; registered `f8b_m506_reachability.py` (836ab5c, raw d76be26), analytic, 180-cell grid. Reachability pre-check: the upper bound on P(all K_new sweeps done by T) at s < 0.01, K_new >= 10, is 3.64e-05 (8.23e-05 at the open edge s -> 0.01; 2.49e-14 at mu_b 1e-7), so the critic band (0.05) is unreachable and no simulation is registered (a valid stop). Day side: he ranked supply first ("Most importantly, it assumes that the beneficial mutation is available the moment the previous sweep completes. It is not."), and his floor claim is settled by arithmetic a fortiori; the paper's own arithmetic holds. Critic side: no critic engaged E2; the result is driven by the inputs Day chose (new mutations only, Ne <= 500, mu_b <= 1e-6 per locus), the margin is about 3x in supply units (14-26x at T 5,000), not three orders, and size of P and K_total, standing variation and target size are untested; E2 external stays `pending` for that reason. Audit's finding, no side credit: at the same inputs Scenario 1 completes with probability <= 0.00127, so neither horn of Day's dilemma is feasible in the model. Day's waiting-time term omits the establishment probability u (50.5x at s 0.01): slip S-F8b-1, author-favourable, ledger not error (lead ruling). M-506: resolved by arithmetic within E2's model only (scope attached). Reading-dependent: none in the verdict (both readings of the waiting time give the same verdict).

## F8c: M-105, is the overlapping-generations fixation time the discrete time divided by d, or the Ne-scaled diffusion time? (reviewed #101, fix-passed 5aef84f, integrated 2026-12-11; no verdict field moves)
`results/R4-F8c.md`; registered `f8c_m105_overlap_sweep.py` (bd1ff93, raw c3338be), age-structured haploid Wright-Fisher on the Siler e0 = 32 table. Per-generation s (V3, three cells): the time is the discrete diffusion time at the measured Ne to within 2.1% (rho_obs 0.979-1.011), so dividing by d overstates it by 25-29% (corrected base); the Day-side prediction (band D) missed by 20-40 SE; overlap is absorbed by measuring Ne in generations, as Hancock's GG-18 says. Hazard-scale s (V1): at Day's own 2Ns = 3 rho_obs is 1.0926 against his 1.2674 (overstates 16.0%), yet the conversion s_gen = 0.7783 s is Day's d acting on s to within 1.4%, and Ne scaling alone (rho = 1) misses all three V1 cells, so the critic credit there is for the diffusion form only; the strong-selection cells (1.215, 1.241 against 1.267) are non-discriminating and make Duffy's "about 25 generations" approximately right under the hazard reading, by extrapolation. Critic side also pays: the neutral half (40,000 to 50,000) measures 1.0224 not 1.25, with the caveat that Ne_hat is calibrated in the same model. Reading-dependent (RD, lead ruling): the evo005 sentence takes per-generation s (Day derives s from Tataru's N_e s about 12 over N_e), hazard recorded beside it; Duffy's slide takes the hazard reading, per-generation beside it; same band on both for the evo005 sentence. R1: on Day's stated 0.80 the "/ d" step moves 18,310 by 20.0% (21.1% at d 0.789), under 25%: slip ledger, not an error; no A4c field moves. M-105 evidence R4-F8c (T4). Scope: haploid clonal model, diffusion transfer to Ne 1e4. Post hoc pointer: Day's 14,648 is the deterministic sweep time; the 2Ns = 3 conditional diffusion time is 28,898 (M-103 / M-601, both ways, no move).

## L5-C1a: M-301, does the ascertained 1240k panel raise (Day, C1a) or lower (critics, C1) the expected count of detectable recent fixations against a random-SNP panel? (reviewed #102, fix-passed 0f017db, integrated 2026-12-11; no verdict field moves)
`results/R4-L5-C1a.md`; registered `l5_c1a_randsnp.py` (1c6e983). Registered band CRITIC, reported SENSITIVE: on the governing comparison (D2 against random panel R, B10, 25-y cells) all six informative (s, mode) points are DOWN, rho 0.21 to 0.72 at s >= 0.03 (hard s = 0.03 is near 0: median 3.6e-7, range 0-0.033), every 95% upper limit below 1, the whole drop coming from the spectrum shift (the panel under-weights low-frequency sites), not the post-split dropping of C1 point 1. Validation V-iw FAILED (L5's own D2 missed in all four standing s = 0.05 cells), so the comparator is not validated and the registration licenses no move; V-rep passed (8,748 numbers, 0 mismatches). Day side: the sign depends on the statistic and the hitchhiking model (on Z50, Day's own statistic, the panel gives more events at hard s = 0.1 and, post hoc under the two-point bracket, at s >= 0.05; labels not computed), and under Rd-2, Day's own wording ("polymorphic in modern Europeans"), the band is MIXED with UP at s = 0.03. Critic side: rho < 1 in every formula-based Rd-1 variant at s >= 0.03 (maximum 0.926); v62/N100 gives 33 to 42 times fewer events than R post hoc. The sensitivity set was tilted against a CRITIC band (K2). Row (iv) of the C1a Readings table is `pending` under both readings of "such bias" (rule RD; lead rulings L1, D1); C1a external stays `contested`, C1 stays `supported`. Four of ten audit predictions missed. Cost: builder, 4 workers, 4.57 h task time.

## F8e: M-505, is F8a's mutator exponent a robust to the unsourced beneficial DFE mean? (reviewed #103, fix-passed 2b86193, integrated 2026-12-11; no verdict field moves)
`results/R4-F8e.md`; registered `f8e_m505_dfe.py` (33f744e), post hoc relative to F8a; N = 1000, s_max 0.1, exponential DFE, 26 cells x n = 4 on builder. Decisive a (3.2 -> 320 on the 36.8 M line) = 0.966 +- 0.002 (85.5x) at mean 0.003 (band A-C), 0.868 +- 0.005 (54.5x) at 0.01 (A-M), 0.719 +- 0.007 at 0.03 (A-M). Direction E-C: smaller mean, less sublinear, the opposite of the cross-DFE reading of Q134 (DAY-E2 missed); not attributed to recombination (clonal controls carry about 70% of the decisive size post hoc). Day side: his 8-17x band is reached on a 1.5 M map at mean 0.03 (11.5x) and the anchor (N s = 10, Q44-matched) is A-M. Critic side: A-C is reached at mean 0.003, which has more drift than Day's case (N s = 3). Block R = R-SENS-003 (anchor z -0.52 against F8a main; PE5 unchanged): F8a's M-505 band is reported as conditional on the DFE mean. No human value of a is settled; M-505 stays blocked.

## F8a: M-505 and M-604, the mutator exponent on a human map with a DFE and R_int at n_mid >= 230 (reviewed #104, fix-passed c76ee7f, integrated 2026-12-11; no verdict field moves)
`results/R4-F8a.md`; registered `f8a_m505_m604.py` (2e902fa; pre-run post hoc 7827def), 148 tasks on na-workhorse, N = 1000, one 36.8 M line for the soft arm. Soft arm: R_int 0.943 at n_mid 267 and 0.900 at 526 (s = 0.01), falling to 0.426 at 4791; the crossing of 0.5 is between 3006 and 4791. Band S-C under reading (a), n_mid, the quote's own words; under reading (b), n_seg (761-15,623, no cell in 230-690), it is S-U, leaning critic (reading-dependent). Hard arm: H-U, not a test of the 230 cap, because the hard R_int is pinned to 1 by the engine bookkeeping (it is mechanically H-C under reading (b)); only permitted wording: under reading (b), at R >= 10, linkage on a human-length map did not change persistence or load. M-505: decisive a = 0.875 +- 0.012 (56x per 100x), band A-M, conditional on the unsourced DFE mean (R-SENS-003: A-C at 0.003, A-M at 0.01 and 0.03). P5 (a >= 0.88) and P10 (hard-arm positive control) miss; 9 of 11 audit predictions hit. Day side: interference binds on the human map at high load (R_int 0.426 at n_mid 4791; 0.443 at n_mid 338 if the whole supply sat on one 1.5 M group), a < 1 everywhere as E7#q3 says, and DAY-505 and CRIT-505 both miss. Critic side: no throughput cap near 230 at N = 1000 (the audit's own falsifier is met); the model's crossing is 13-21x Day's 230. The 230-cap statement stays `contested`: N = 1e4, other DFEs and epistasis are untested.

## L5b: PH-2, is L5's formula (about 0) or L5-C1a's two-point bracket (1.4 to 25) the right expected count of Day's Z50 zero at weak s? (reviewed #105, fix-passed 2e92382, integrated 2026-12-11; no verdict field moves)
`results/R4-L5b.md`; registered `l5b_ph2_weak_s.py` (7f56d86), stage 1 only. As computed, the bands rest on a single-link trajectory bound TB: Rd-S at s = 1e-3 CRITIC, SENSITIVE; Rd-P CRITIC / MIXED / MIXED as run and MIXED / MIXED / NOT-EXCLUDED as worded (> 90%); Rd-F CRITIC / CRITIC / NOT-EXCLUDED. Review C-1 (BLOCKER, accepted): TB is not valid for counts summed over kept sweeps (conditioned tails 0.920 / 0.781 / 0.398 against the bound 0.819 / 0.449 / 0.165), so the PH-2 counts (68x to 5e45x above TB) are not excluded and PH-2 is an open post hoc figure; stage 1 is inconclusive. Predictions: A1, A3 to A7 hit as computed, A2 and A8 miss; those scored on TB lose their basis. Day side: the bracket is not ruled out; overlap may raise linked moves. Critic side: post hoc, bracket events need population jumps of 0.85 to 0.95 against kept focal net changes of at most 0.26 (evidence, not a bound). No verdict value moves; stage 2 needs a replaced validation before registration.

## F8f Arm L: hard selection, how many simultaneous sweeps can the Haldane demand model sustain, and does a human-length map lower the cap? (reviewed #106, fix-passed ce46d2b, integrated record-only 2026-12-11; no verdict field moves)
`results/R4-F8f-L.md`; registered `f8f_m604_scale_load.py` (c2a8853), N = 1000, s = 0.01, haploid genic, ceiling regulation, one 36.8 M line with 22 junctions against free recombination. All 13 series fail within the ladder (a cap exists and binds). The human map's capacity equals or exceeds free recombination's in all six pairs (d = 0 or -1, mean -0.5): MAP band L-N, so the "active zone lowers the hard cap" leg has no material support here (about one rung of resolution); the clonal control reaches d = 3, so L-I was reachable in the metric. Counts at the cap on line36.8: reading (a) n_mid* 39-121, 17-53% of Day's 230; reading (b) n_seg* 95-284, reaching 230 only at R = e^2 (post hoc: 230 sits at s_max about 1.6-1.8 under the multiplicative reading, inside Day's 1-2). The count tracks ln R (the cost of selection), not a fixed 230. Day's s6.1 100-200 agrees within 0.74-1.42x (low severity). Engine limit: Arm L tests capacity (load), not throughput interference (throughput / demand 0.94-1.02). Helps Day: 230 is reachable under (b) inside his s_max range. Helps the critics: the cap is the cost of selection, not linkage, and the map neither lowers nor sets it; "no fixed 230" is supported at this scope. Held: the L-N move toward `contradicted` (reach run L_map previewed it; D1) until Arm S is written up; F2 / Gc decided once for F8f.

**FMnull-S4 (criterion S4 of FMnull, tree-incongruent sharing above the ILS rate; run post hoc; 2026-12-11).** Registered 48241c7, operationalised 75743af (`fmnull_s4.py`), guard 45f814d; reviews #107 (c2ae429, 9cf7521, 2ff3719), fix pass add0ba6. Governing aggregate **S4-MARGINAL** (F2, also F3, F0), resting on one scored cell: S4-R (`phi_R`) at 1000 kb, 15.925 against a FULL-band upper edge 13.770, which is 2.55 combined SE above the edge corner (3.93 on F3) and 0.39 of the DAY threshold (41.31). **Critics:** S4-A (asymmetry between the two incongruent topologies) is CRITIC from 30 kb up, and the criterion's cited source (Scally 2012) reports no significant difference between ((H,G),C) and ((C,G),H); most other F2 cells are CRITIC, MARGINAL-IN or BELOW-NEAR. **Day:** the 1000 kb cell lies above the neutral band, and Scally also reports ILS varying beyond a genome-wide neutral model at 1 Mbp; the audit's own miss on P4 (pairing not realised) is booked against the audit. Both sides' predictions are the audit's construction (no critic or Day text mentions tree incongruence); S4 has no measured power against the one-lineage block mechanism, and post hoc readings of both sides are descriptive only. **No verdict value moves:** FM10 internal `pending` (D-09), external `contested`; FM3 untouched; no defeater. Lead rulings on a load-bearing field have had no fresh check (O-34 open).

## Claim C external: D-54 check of the lead's ruling, fix pass 3e5786e (reviewed #108, integrated 2026-12-11; value moves `contested` -> `contradicted`, scoped, reading-dependent)
`results/R4-C-external-resolution-2026-12-11.md`; no script, no new run. **Moves against Day.** The fresh check upheld EVO-82 BLOCKER-5 (1 BLOCKER, 3 MAJOR, 5 MINOR, 3 NOTE): the grounds of L-R11 and L-R12 are withdrawn and L-R1 is no precedent for reading-dependence; the value stands instead on D-54 F-7: Q276 ("decisively favors the MITTENS prediction over the Modern Synthesis expectation") fails because the mainstream expectation on the zero statistics is about zero under every reading of the 15,556 (at most 4.7e-31 as mapped; at most 0.36 with the strong class at s = 0.1). **Critics:** the value holds under every admissibility test and does not rest on L5c. **Day:** the unit correction (s_L5 = 2 s_Day, R4-L5 9a) moves his "~1,600 generations per fixation under strong selection" to about 0.025, inside the crossover interval, and R-d' (the 15,556 as within-window crossings, the post's own sense of "fixation") is source-supplied; there the zero does exclude the comparator as Day attributes it, which makes Q275 fail as an attribution. C stays reading-dependent (T3). Alternative under MA-33 "record both": `contested`. Q343-Q345 filed; d500, d501.


## B internal `holds` (scoped) and A2e external `contested`, leaning contradicted: integration (D-56, reviewed EVO-83 and EVO-74, #109, 2026-12-11)
`results/B-A2e-integration-plan.md`; no script, no new run. Two field moves. **B internal `pending` -> `holds`, scoped, reading-dependent (favours Day).** Q157 on its own words, governing reading S_L: at the current census the neutral pipe cannot fill inside HL's lineage duration (stated at l.167-169, l.251-253, l.437-438; X about 114,000, 72,000 times over the enlarged ceiling). **Critics:** the value is true of a counterfactual census held about 400 generations and does not support the lineage conclusion (RH3); under the lineage-actual reading C, HL's own criterion makes the clause false at 6.5 My (`non-sequitur`), and HL's drainage concession stands. It reverses D-15's recorded effect (noted under D-15). **A2e external `pending` -> `contested`, leaning contradicted, very-low certainty (scoped).** **Day:** the audit's own aMK point (L3, P -0.020) is below the flip and the relays are model-based, post hoc and few; the aMK 0.076 line is struck; the step down from A-R5's `contradicted` follows L3's rule registered beforehand. **Critics:** the bias-corrected relays clear the flip of 191 by 5.6x (1.57x at the narrowest stacked sensitivity), aMK is documented to underestimate and 72% of human alpha is weakly adaptive, so the lean travels in the scope.

## F1a external: the 19,800-divisor cap scored on held material (R4-F1a-external; 2026-12-11)
No script, no run; criterion a1ea792 (`reproduction`, A-R7: every input read first); reviewed #110 (0/1/8/5), fix-passed 88315b8, integrated. **F1a `external` `pending` -> `contested`, leaning contradicted (scoped as K2, R-cap; very low certainty).** Cap 3T/19,807 = 38.17 (T = 252,000), 49.23 (325,000). Uricchio lower HPD 1,065 on N2 = 27.9x the cap (band C); L3 (asymptotic MK, P -222 [-824, 542,413]) is band M2; A2e's own route (C stepped down one by L3's rule) gives the value, labelled post hoc after the review found both single-row proposals dropped a row A2e names. **For Day:** the audit's own estimator keeps the field off `contradicted`; "comparison fails too" is not carried (1.22x at the thinnest row); Gaya-Vidal 22.2 / 37.9 are below the cap (a null, set aside); band D is out of reach on held material and E-A, E-D, E-C all missed. **For critics:** every bias-corrected row is 6.1x to 27.9x above the cap, and band C fails only if at least 83.6% of the thinnest row is artefact; the governing count is 83.7x Day's 12.72 (R1 by analogy). Internal `non-sequitur` unchanged (B37 open).

## H5 fidelity: the Hössjer PDF against the claim file (R4-H5-fidelity; reviewed #111, integrated 2026-12-11)
No script, no run; held PDF sha256 9d9c8699...d7e463; D-54 check 0/1/4/3, spot check 3/3. **H5 `fidelity` `pending` -> `unverifiable` (rule F, closed list; owner D-62).** Day / ally side: the three Statement quotes are verbatim, the numbers reproduce, Day's formula and inputs match the held corpus, and eq. (3) is labelled a bound, which is compatible with Haldane's 1,500; the one uncited input (mu_E.coli about 1e-10) is 12% from the relayed 8.9e-11 and immaterial under R1, a citation gap and not an error. Critic side: that input alone sets the factor 125 behind the quoted cost step, is not on rule F's list, and A2e was scored the same way a day earlier; the full HO-06 sentence ties his agreement to the mutation-rate-only bound. Claim-file corrections: HO-06 truncation marked, title "near 15,800" softened to a bound, "conceded" narrowed (neutral fixations only), Wright fn 6 (the audit's own error). Internal and external unchanged.

## E6 external: strict LTEE fixation counts re-derived from Good 2017's clade-HMM calls (R4-E6-external; reviewed #112, integrated 2026-12-11)
`e6_strict_count.py` 208d6d4 (registered), run 77aa933, local, < 1 s; post hoc `e6_strict_posthoc.py` on the three remaining haplotype files; D-54 combined review 0/1/9/9. **E6 `fidelity` `unverifiable` -> `accurate`, scoped (final-state counts); `external` stays `pending`.** Band A under S2: all 12 populations exact, strict 5,496, within-lineage 7,166, N5 189, 1,587 gen/fix. **For Day:** the count reproduces exactly from Good 2017's calls, as his p.4 says, and his PASS counts, endpoints and extinction dates match; the Ara+1/Ara+3 addition follows his published 1% rule and runs against his thesis. **For critics:** that addition (1,022) and the 1% cut are his rule (2.5% would give 6,371), G_f stays rule-dependent, reproducing 1,587 does not settle which rate MITTENS needs, and the count is Good's model output, which Day concedes; the audit's critic band missed. Audit's own errors: the "not held" text statements and L6's two-of-three-files fetch. Untested: dating rule, clone validation (4,025 of 4,119), naive 8,679.

## E6 external: clone-genome validation of the strict whole-population calls (R4-E6-clone; reviewed #113, integrated 2026-12-11)
`e6_clone_validation.py` 492e13b (registered), raw 8329485 (builder); D-54 combined review 0/3/6/10; fix pass a4e80eb. **E6 `external` `pending` -> `supported`, scoped to the minor-clone test; `fidelity` stays `accurate` (scoped).** Band A under all 8 readings, r = 0.9879 (primary), D hi; not reading-dependent. **For Day:** whole-population calls are present in the per-cell clone genomes at 96.4-99.6% across readings; minor clones sit exactly where he said (Ara-6, Ara+6, Ara-2); the excluded major-only sweeps are essentially absent from them (3.85% / 0% / 1.18% against his 3/0/1%); his validation count reproduces within 2 on a post hoc per-mutation reading without the promotions; the two-row swap is a label slip with true calls. **For critics:** the registered 8-reading grid does not reproduce his 4,025 of 4,119 or the 67/15/12 split (F-C); the reproducing set leaves out the 669 promotions without saying so; presence at 50,000 was largely implied by pooled frequencies (98.4%), so the discriminating evidence is the minor-clone test, available in 3 of 9 populations; zero-read blocks in the Ara-2 and Ara+6 minor clones give band B in 2 of 8 readings under a post hoc K0 sensitivity (value stays A, not a reading); C5 "not concentrated" is not borne out for Ara-4; G_f stays rule-dependent. Not tested: calls after 50,000, the 8,679, the dating rule. Audit's misses: D1, PA2, PA3, K2c, K2c+, the grid's missing status dimension.

## H8 fidelity: unverifiable (2026-12-11, owner D-63)
No review (lookup). The works H8 cites (Wallace 1975, Maynard Smith 1968, Crow and Kimura 1970, Charlesworth 1994, Lynch 2010/2016, Haldane 1957) are not held and open copies could not be fetched by script (07026b0); `fidelity` `pending` -> `unverifiable`, recorded inaccessible for X-GAPS. No other value moves.

## A24: A5a fidelity under the closed rule F list (2026-12-11)
No script, no run. A5a `fidelity` `n/a` -> `unverifiable` (owner D-62; H5 precedent). The one uncited input, mu_E.coli "about 10^-10", is confirmed uncited in the held PDF; citation gap, immaterial under R1. Nothing else moved.

## A25: H5 internal under the bound reading (2026-12-11)
No script, no run (reading re-score plus arithmetic, all values reproduce). H5 `internal` `non-sequitur` -> `holds`, scoped, reading-dependent: under R-bound (eq. (3) read as the upper bound it is labelled) the selected count on the cost cap, 1,500 (675 with d), sits inside "at most 15,800" and 6,878x below eq. (4); under R-estimate and R-order the `non-sequitur` stands (N2d gap 10.5x). Day's ally: the old 10.5x rationale compared a bound with a cap, and every cost figure in the record is at or below 15,800. Critics: Hössjer uses the estimate sense in section 3, computes no cost, and the L-versus-mu gap in eq. (2.4) leaves eq. (3) without a cost warrant. Fidelity and external unchanged.

## L5c: PH-2 stage 2, does a bound valid under kept-sweep conditioning exclude Day's zero-reported statistics at weak s? (reviewed #115 and #116, fix-passed 0aa31b7 and 8bc0239, integrated 2026-12-12; no verdict value moves)
`results/R4-L5c.md`; registered a8ce294; the headline is the post hoc two-date rerun (fix dc15167, outputs 08a22bf; the registered one-date bound was not a bound, review C-1). s in L5 units, s_L5 = 2 s_Day. All 38 cells, V-pos PASS. **s_L5 1e-3 (s_Day 5e-4): settled CRITIC for independent sweeps** (U_B max 0.0275 / 2.2e-5 / 0.0134 under Rd-S / Rd-P-fix / Rd-P-90; explicit count 0); **3e-3: unsettled** (Rd-P-90 MIXED, Rd-S CRITIC by 1.3% and SENSITIVE); **1e-2: settled MIXED** (not distinguishable from about one event). Q44's own s (s_L5 2e-3) is not in the grid. PH-2's four bracket figures exceed U_B by 1,865x to 5.9e47x under the model's LD law; a law-free bound excludes Gravel and Nelson only. **Day side:** the first bound was invalid in the critics' favour; the corrected bound leaves 3e-3 unsettled and 1e-2 MIXED; the Day-side miss is not tallied where DAY was unreachable (MA-32); every CRITIC label holds for independent sweeps only (k* 2). **Critic side:** at 1e-3 every reading is far below 1 (margins 36x, 4.5e4x, 75x); under s6 any settlement at 3e-3 would move R-b to `contested`. K-3 (MIXED -> `contested`): the registered mapping governs; both objections recorded, not ruled. **Both:** one-date bound, unregistered x3 factor, PH-2 read a bracket as a count. R-a and R-b stay `contradicted` (scoped); C, C1, C1a do not move. L5d (Day's own s) pending.

## L5d: claim C rows R-a and R-b at Day's own s (s_L5 2e-3), explicit two-locus count and two-date bound (reviewed #117, fix-passed 83c96a6, integrated 2026-12-12; no verdict value moves)
`results/R4-L5d.md`; registered `l5d_day_s.py` (b360c92). s in L5 units, s_L5 = 2 s_Day, so 2e-3 is Q44's s_Day 1e-3. All 14 cells present, V-pos PASS. **s_L5 2e-3 is not settled:** base (gy 25, ci95) CRITIC under all three agreement readings, and under ci99; under the gy20 sensitivity Rd-S and Rd-P-90 are MIXED (U_B 1.698 and 1.928), Rd-P-fix CRITIC (7.29e-3); Rd-F CRITIC (U_B 4.9e-63). No event anywhere in the explicit count (L_X 0; E_X at most 1.67e-40); the MIXED labels come from the bound, not from events. Rd-S's gy20 breach is at the Monte Carlo upper limit (point estimate 0.80); Rd-P-90's is in the bound itself (1.44). P1 to P9 all hit; Day-side line (audit's construction) hit; critic-side line MISS; DAY unreachable (Nelson hard PCB 3.08e-13, MA-32). **Day side:** at Q44's s the audit cannot certify the zero as the expectation; the cell nearest Day's own parameters (N_e 1e4, 20 y) breaks settlement under two readings; Rd-P-90's breach is robust; R-b stays `contradicted` only because 3e-3 is unsettled. **Critic side:** every base and ci99 label is CRITIC under every reading (margins 8.7x, 1.4e4x, 14x); no simulated event; the explicit count and C1a's formula are about 0 at Q44's s (P4, P9). **Both:** projections were 2.3x to 100x too high at cell level; the bound is loose, so neither side should read MIXED as events or CRITIC margins as tight; the write-up attributed both breaches to bound slack until the fix pass. R-a and R-b stay `contradicted` (scoped); C, C1, C1a, PH-2 do not move.

## F8f Arm S: soft selection at N = 1e4, F8a's M-604 window test at three s values and the exponential DFE (reviewed #118, fix-passed ff52527; F2/Gc ruling checked #119, decided under D-71; integrated 2026-12-12; no verdict value moves)
`results/R4-F8f-S.md`; registered `f8f_m604_scale_load.py` (c2a8853), N = 1e4, soft, haploid genic, one 36.8 M line, s = 0.003, 0.01, 0.03 and the DFE (mean 0.01, truncated at 0.1, an unsourced audit assumption). Every family S-C under both count readings, (a) n_mid and (b) n_seg; SUM-C under both; CC-C; crossing X-same (n_mid* 3526, between 2939 and 4692, 12.8-20.4x Day's 230). PS1-PS8 all hit; DAY-S(a) and DAY-S(b) miss, CRIT-S(a) and CRIT-S(b) hit. SP reached the Day band (1.5 M control, R_int 0.419 at n_mid 323) and SN the critic band (0.902), so the test could fail under (a). Lowest R_int - 2 SE in any window 0.645 (a), 0.860 (b). **Day side:** interference is real on the human-length map and grows with load and with s (0.653 at s 0.03, MU 64, the lowest window value); N 1000 to N 1e4 lowers R_int by 0.7-3.3% in the window (5.5% on the 1.5 M control), Day-ward and not material under R1; the Day band exists on a short map. **Critic side:** no collapse to half the independent rate in any window, so the audit's own falsifier (F2 l.32) is met at the N closest to human; reading (b), S-U at N 1000, is now S-C; no count cap; no plateau in absolute throughput (post hoc). **Both:** the CRIT-S hit is the audit's construction, not Good et al. 2017's (review C6); AR-17b727 is a relay (rule U); under (b) the Day band was not shown reachable in-run (MA-32; review K1, D1), so move 2 is comment-only. **F2 and Gc external stay `contested`, reading-dependent:** reading (a) would license a move toward `contradicted` at scope, (b) none; the two RD criteria disagree (MA-33), so under owner decision D-71 both are recorded and neither sets the field. Open: a registered (b) Day-band control at N 1e4.
