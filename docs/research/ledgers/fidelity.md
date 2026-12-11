# Citation-Fidelity Ledger

This ledger records whether each cited source actually says what it is cited for. It applies to both sides.

Status legend:
- **verified-accurate:** the cited use matches the source.
- **verified-partial:** the source supports the use only in part.
- **verified-misread:** the source does not support the use.
- **unverified:** we could not read enough of the source to judge.
- **not-found:** we could not locate the source, or the cited figure is absent from it.

Evidence is in `sources/quotes-literature.md`. Every quote there was machine-checked as an exact match to the extracted text.

## R1 pass 2 (2026-10-07) — supersedes the pass-1 ledger in PLAN.md
| Source | Cited for (by) | Status | Evidence / note |
|---|---|---|---|
| Kimura 1962 | fixation prob ≈ 2s (Day, Bowers) | **verified-accurate** | p.716: "the probability of ultimate survival of an advantageous mutant gene is approximately twice the selection coefficient". |
| Kimura 1962 | neutral fixation prob = 1/(2Nₑ) (Day, B3) | **verified-misread** | p.716: the formula is applied "by putting p = 1/(2N)", and "if we let s → 0 … we obtain U = 1/2N, the result known for a neutral gene". The paper's N is "the number of reproducing individuals" (not strictly census). It is distinct from Nₑ, which enters the selection exponent. The critics' general case rests on the martingale property (B3 check), not on this paper alone. (Correction from R2 B/F agent.) |
| Kimura & Ohta 1969 | t̄ = 4Nₑ (Day) | **verified-accurate** | Eq. 15 and Summary: "takes about 4Nₑ generations until fixation in a population of effective size Nₑ". |
| Kimura & Ohta 1969 | SD ≈ 2.15Nₑ (Day) | **not-found in this paper** | Only the first moment is derived here; the paper says higher moments can be obtained "step by step". The SD figure must come from a later source. Our B0.2 simulation gives SD ≈ 2.1N. |
| Kimura & Ohta 1969 | neutral fixation fraction (B3/B7) | verified, **supports critics** | p.769: "the remaining minority (fraction 1/2N) spread over the entire population (i.e. reach fixation)", alongside Nₑ for the time. |
| Kimura & Ohta 1969 | "fixation time does not depend on recombination" (Day, Bernoulli and Haldane papers) | **verified-misread (misattribution)** | The word "recombination" appears 0 times in the paper. It is a single-locus model. |
| Haldane 1957 | ~1 substitution / 300 gens (Day) | **verified-accurate, via Nunney 2003 only** | Primary text not retrieved. |
| Nunney 2003 | cost of selection | verified | Cost "substantially less" than Haldane's for M > 1/2; soft selection "eliminates" it. This is the only H-branch rebuttal in the corpus. |
| Chalub 2022 | k = μ is a misapplied steady-state identity (Day) | **verified-partial** | Math correct. The model is neutral, two alleles, "without mutation or selection", so it says nothing about the substitution rate k. That limits its relevance to B1. |
| "Chalub 2012" | Kimura's followers ignored time (Day) | **not-found** | The nearest are Chalub & Souza 2009, 2014 and 2017. |
| Balloux & Lehmann 2012 | k ≠ μ; 0.743μ (Day) | **verified-partial** | N-dependence arises only with overlapping generations *plus* fluctuating N. Under non-overlapping generations, fluctuations "do not affect substitution rates at neutral loci". 0.743 and 32.3 are not in the paper. → Defines B3b precisely. |
| Zeng 2021 | s = 0.001 for beneficial mutations (Day) | **verified-misread** | ~0.001 is the mean coefficient of *negative* selection on complex traits. |
| Yoo 2025 | 410 Mb, ~205M required fixations (Day) | **not-found** (figure) | SDRs average 327 Mb per lineage. 1,140 inversions is a six-ape count. Neither 410 nor 187 Mb appears anywhere. |
| Yoo 2025 | 6.3 My split (Day) | **verified-accurate** | 5.5–6.3 My (min–max). |
| Yoo 2025 | ancestral Nₑ | verified | 198k (HCB ancestor), 132k (HCG ancestor). Our placeholder 5e4–1e5 is superseded. Relevant to B1b/B1c. |
| Yoo 2025 internal | SNV divergence | discrepancy | SI text says 0.15–0.16%; Table III.14 says 1.46%. Unresolved. |
| CSAC 2005 | ~35M SNV, 5M indel (both sides) | **verified-partial** | One genome per species, including polymorphism; polymorphism is 14–22% of divergence. Fixed divergence ≤1.06% vs 1.23% total. |
| Langergraber 2012 | 6–7 My via fossils (Day, Bio-Cycle paper) | **verified-misread** | Says "at least 7–8 million years", independent of fossil calibration. |
| Bergeron 2023 | 40× variation in mutation rate | verified-accurate | Human value is in SI Table 8 (not retrieved). |
| Keightley 2012 | μ ≈ 1.1e-8 | verified-partial | Abstract only. |
| Good 2017 | ≥95% fixation rule (Day MITTENS 3.0) | **unverified** | Not in the main text; SI not retrieved. Good reports clade coexistence and rejects sweep-by-sweep models. |
| Tenaillon 2016 | neutral accumulation constant | verified | "neutral mutations accumulate at a constant rate" in non-mutators. |
| Mathieson 2015 | LCT/SLC24A5 s values (Day) | unverified | Not in main text or ED legends. SLC24A5 rise attributed "mostly" to migration. |
| Mathieson 2015 / Fu 2015 / Mallick 2024 | 1240k panel design (C1) | verified | Targets array SNPs (Human Origins, 610-Quad) plus functional SNPs, i.e. ascertained on present-day variation. Supports the C1 check premise. |
| Wistar 1967 | Eden 10^325 vs 10^52 (Day) | verified-accurate | p.7. Ulam (pp.21–22) says the random-construction framing "is not the problem at all". Wright (p.118) rebuts. Schützenberger argues a "gap", not a probability. |
| "Weasel 540,000 gens" | (Day) | n/a | Day's own calculation (blog 2026-09-12), not from Wistar. |

## R4 (2026-10-08) citation verdicts from checks
| Source | Cited for (by) | Status | Evidence / note |
|---|---|---|---|
| Balloux & Lehmann 2012 | "RRME confirm[s] Balloux and Lehmann's finding" (Day, Z18525262) | **verified-misread** (changed from partial for this use) | B&L eq. (3) was reproduced by simulation (B3b). For realistic growth the B&L effect is an *acceleration* (B&L: "the effect will generally translate into an acceleration"). RRME predicts a decrease (0.743). 0.743 does not appear in B&L. The general k≠μ citation (B3b) stays verified-partial. |
| Nunney 2003 | soft selection "eliminates" the cost (critics' use) | verified quote; **not reproduced** | The quote is accurate, but in a reconstructed model (Eq. 3 and 5 lost in extraction) soft selection did not reduce the cost at equal mutation supply. Nunney's absolute values were not reproduced (2–12× low at R = 10). This is a model-reproduction gap, not a misquote. |
| Prado-Martinez 2013 | human/chimp Nₑ (B1c) | **verified-accurate** (Table 1) | Θw-based Nₑ, μ = 1e-9–0.5e-9/yr, g = 25 (footnote d). The PSMC trajectory is graphical only (Fig. 3), and Suppl. Table S5 was not retrieved. The "Humans" row (13.1–16.2k) is not a 2× range, unlike every other row (unresolved). |
| Takahata, Satta & Klein 1995 | human Nₑ ≈ 1e4; ancestral ~10× larger | unverified (partial) | Quoted from a search snippet and a publisher summary. The abstract PDF was not read. |
| Charlesworth 2009 | human Nₑ 1–2e4 | unverified | Via search summary. |
| LTEE Nₑ = 3.3e7 | A-sim calibration (audit) | **not sourced** | An audit assumption (≈N0·log2 100). Needs Lenski 1991 / Wiser 2013 or similar. |
| LTEE Nₑ ≈ 3 × 10⁷ (U6) | stated as fact, uncited, MITTENS 3.0 s1 and s2 (Day; Q312, Q313; R4 A2e-fidelity, 2026-11-01) | **unverifiable** (rule F) | A non-standard numeric input with no citation; `parameters.yaml` `ltee.Ne_effective` verified: false. Lenski 2023 is in Day's reference list with no in-text call: not a citation under rule F (lead ruling, brief A2e-analyst-4). Day's 3e7 is within about 10% of the audit's own unsourced 3.3e7 above. |
| Gerrish & Lenski 1998 (U3) | clonal interference "documented by" (Day, MITTENS 3.0 s2; Q314) | not scored (not held) | Cited, not retrieved; nobody has tried (not `unverifiable`). First fetch: does it report interference observed in the LTEE or model it? Open in R4 A2e-fidelity. |
| Couce et al. 2024 (U4) | epistasis "documented by" (Day, MITTENS 3.0 s2; Q315) | not scored (not held) | Cited, not retrieved. Open. |
| Blount et al. 2012 (U5) | citrate clade in Ara-3 (Day, MITTENS 3.0 s2; Q316) | not scored (not held) | Cited, not retrieved. Open. |
| Z23046531 §2.4 | definition of fixation ("an allele reaching 100% frequency in the modern period") | used as quoted in R4 C1 | The 21-count of Z18525185 is a different statistic (first-passage in time bins). |
| Haak 2015 | 1240k discovery "as heterozygous in a Yoruba male" (C1 design D2) | quoted in R4 C1 | Haak's panel design is still on the manual-download to-do list (below), so it has not been re-verified against the PDF. |
| Coale-Demeny West life tables | Day's Table 1 d values (C2a) | **unverified** | Not retrieved. A Siler stand-in gives 0.79/0.93 vs Day's 0.53 at e0 = 32. This is an unresolved gap of 1.5–14×, not a refutation. |
| Axe 2004 | 1 in 10^77 functional | verified-accurate (abstract) | One β-lactamase domain, extrapolated. Counter-estimates (Taylor 2001, Keefe & Szostak 2001) are abstract-only and not directly comparable. |
| Frankham 1995, Maruyama 1970/74, Cannings 1974, Crow & Kimura 1970, Kimura 1983, ReMine 2005, Wright Nₑ | various | unverified | Record only. |

## Manual downloads (user, 2026-10-07)
All six blocked papers were downloaded by the user into `sources/raw/sources/manual/`: Kimura 1962, Kimura & Ohta 1969, Keightley 2012, Haak 2015, Prado-Martinez 2013, Taylor 2001.

- **Done:** the Kimura items above are verified against the full text.
- **Still to do:** checking the mutation rate in Keightley 2012 (its numbers use characters the text grep didn't match), Haak 2015's panel design, Taylor 2001, and extracting the Prado-Martinez PSMC Nₑ histories for B1c (R4: Table 1 extracted and verified; PSMC numeric curve not available, Table S5 not retrieved).

## R2 additions (2026-10-07): Wistar 1967 quotations in *Probability Zero* 2nd ed., ch. 6
**Primary text:** ch. 6 is appended to the Dembski interview (`sources/raw/critics/dembski-interview.json`).

**Searched copy:** the Wistar volume via its PDF text layer plus OCR. This is the 1985 Liss reprint scan, so its pagination may differ from the 1967 edition.

| Day's quotation or attribution | Status | Volume says |
|---|---|---|
| Ulam: "What I am going to do will come to Eden's conclusions" | **not-found** | pp.22–23: his probabilities "will not come to be as fantastically small as in Professor Eden's conclusions" (pp.24–25 do support the direction) |
| Lewontin "quasi-continuity … I don't know" exchange | **not-found** | The nearest is Schützenberger, "That's a good question…" (p.79) |
| "The topology is itself a product of evolution" (Lewontin) | **misattributed** | Levins, p.79 |
| Mayr: "The very fact that we have this conference…" | **not-found** | Mayr: "We are comforted by knowing that evolution has occurred" (p.30) |
| A remark attributed to Eden | **misattributed** | Bossert, p.40, about his own model's R² |
| Eden: hemoglobin conversion "vastly exceeds the time available" | **misread** | Eden printed 2.7M generations, "a little large but not implausible" |
| Schützenberger "gap" | **partial** | A paraphrase presented inside quotation marks |
| Waddington summary | **partial (omission)** | Also concedes the meaningful space is "a minute fraction of the total nucleotide space" |
| Wald (p.19), Crosby (p.17) | verified-accurate | |
| Eden 10^52 | arithmetic | Eden's own p.7 inputs give 10^55; his working paper says "less than 10^55" (p.110). Immaterial against 10^325. |
| Wright's twenty-questions passage | page fix | p.117, not p.118 |

**Critic side, for balance:** the Rosenhouse ch.4 and ch.6 claims are known only secondhand (Felsenstein's TOC, Day's transcriptions). We have not read the book, so its fidelity is unverified.

## Audit's own fidelity (2026-10-14, EVO-78 / QM-01..QM-04)

Four argmap quotes did not match any committed source. All three distinct strings date to `9a2148b` (the original argmap build) and had never matched. These are the audit's own fidelity entries, scored by the same standard applied to both sides.

| id | node | Audit's cited use | Status | Resolution (2026-10-14) |
|---|---|---|---|---|
| QM-01 | `d176` | Bowers, "Multiple mutational paths can lead to similar phenotypes." | **verified-accurate** (one spurious terminal period) | Period dropped. The sentence is attested in `G3b:32` and `R4-G1.md:292`; still unfiled in `quotes-critics.md` BOW (`BO-01`..`BO-04`) — file as `BO-05` at the next refresh. |
| QM-02 | `L-adna-630-21-2026` | Day, Z18525185: a single quotation welding "The clock predicts ~630 fixations per 350 generations" to "We observe 21.", located at §9 | **verified-misread** (composite, first half reworded, wrong section) | `quote:` repointed at the sentence C6 files from §5.3 ("The molecular clock predicts approximately 630 fixations per 350 generations (based on k = μ for neutral sites; see Appendix A).") and `locator:` corrected §9 → §5.3. The "21 observed" half remains in `label:`/`fate_locator:`, where it is prose, not quotation. Node was already `fate: dormant` (2026-09-29); no verdict field moves. |
| QM-03 | `L-dembski-scaling-reply-2026` | Day to Dembski, "The scaling element doesn't apply at all…" | **verified-accurate** (filing gap, now closed) | Re-fetched read-only 2026-10-14 (owner-authorised on EVO-78) and machine-checked: verbatim, para 66 sentence 2, Day's answer to DE-01. Filed as **Q296** in `quotes-day.md`; locator refined on both nodes. The defect was hard rule 2 (no committed quotation behind the locator), not misquotation. |
| QM-04 | `d129` | same string as QM-03 | same | same; `A5`/P2 defeater stands, `audit_status: partly` unchanged. |

Diagnosis note: `docs/research/criticality/QUOTE-MISSES-2026-10-14.md`. After these four, `argmap_check.py` reports 0 errors, 0 warnings.

## D-49 F5 literature checks, failed items (2026-12-10, D-50 task 4a)

Source: `docs/research/math/annotations/params-F5.yaml` `literature_check` (L1b, L1c, L4, L7b), run against the held text of Kong 2012, Keightley 2012 and Tenaillon 2016. Of 18 checks, 4 failed; they are entered here, each attributed to whoever made the claim, with R1 materiality and rule C. "Failed" means the figure was not found in the held paper, not that the speaker is wrong. Both sides and the audit's own ranges are scored by the same standard. Values are in `parameters.yaml` (notes updated; `verified:` stays false or partial).

| Check | Source | Cited for (by) | Status | Evidence / note |
|---|---|---|---|---|
| L1c | Kong 2012; Keightley 2012 | mu range upper bound 1.5e-8, `mutation.mu_per_site_per_gen.pedigree_human` range [1.1e-8, 1.5e-8], source field "Kong2012" (the **audit**; set in the R0 scaffold, 2026-10-07, `ab115bb`. The files of record do not say who chose 1.5e-8 or why; it is not attributed to Day or a critic) | **verified-partial** (central 1.2e-8 and lower end 1.1e-8 supported; upper end not found) | Kong Abstract: "the average de novo mutation rate is 1.20×10−8 per nucleotide per generation". Keightley Table 1 (1e-8 units): Roach 1.1, Awadalla 1.4, 1000 Genomes 1.2 and 1.0, weighted average 1.1; Xue 3.0 (chr Y only). Held texts support about 1.0 to 1.4e-8. **R1: slip (ledger only):** replacing 1.5 by 1.4 moves the range top by 6.7%, well under 25%, and the central 1.2e-8 drives the checks. **Rule C:** the 1.5e-8 may be a deliberate sensitivity allowance beyond the observed pedigree spread; nothing in the files says so, so it is recorded as unsourced, not as an error. The range feeds `R5-draft.md` (driver mu 1.1 to 1.5e-8) and M-917's 17.74M to 24.19M count; both need the proposed [1.0e-8, 1.4e-8] or another source for 1.5. |
| L4 | Kong 2012; Keightley 2012 | new mutations per genome, range [60, 100], `mutation.new_mutations_per_genome.common_citation`, source field "Kong2012; critics" (the **audit's** attribution. As a quoted figure the range is the **critic** McCarthy, MC-06, para 60: "Every newborn averages 60 to 100 de novo mutations." uncited) | **verified-partial** (70 supported by Keightley; endpoints 60 and 100 in neither held paper) | Keightley abstract: "an average of 70 new mutations arise in the human diploid genome per generation". Kong gives 4933 de novo mutations over 78 trios and a mean rate; 60 to 100 is at best a reading of the per-proband spread, not a quoted range. **Fidelity of the audit's source field:** the "Kong2012" attribution is unsupported and should read Keightley2012 (70); 60-100 McCarthy, uncited. **Fidelity of McCarthy:** uncited, so not scorable under rule F as unverifiable-by-citation; **rule C:** it is a standard-order figure (Kong's 1.2e-8 over 6.4e9 diploid bases is 76.8, inside the range), so charitably an approximate textbook range, not an error. **R1: slip (ledger only):** 70 to 77 lies inside [60, 100]; no stated conclusion moves. A separate point, already in claim A5: the count is diploid per newborn while the E. coli figure is haploid per division. |
| L1b | Kong 2012; Keightley 2012 (Nachman and Crowell 2000 not held) | Rimmer's kappa = 2e-8, "cites Kong 2012 and Nachman and Crowell 2000" (**critic** Paul Rimmer, `paul@L18`, M-912, M-923) | **unverifiable** as cited (held half does not support 2e-8; the other half is not held) | Kong's rate is 1.20e-8, Keightley's weighted average 1.1e-8; 2e-8 is in neither. Nachman and Crowell 2.5e-8 (pseudogene human-chimpanzee divergence on a 5 My split) is known only as Day's description (M-923) and is not held. **Rule C:** Rimmer says "depending on how you count"; a divergence-derived rate of about 2e-8 to 2.5e-8 is a different quantity (long-run substitution per generation) from the pedigree rate, so 2e-8 is a reading, not a misquote of Kong. **Day-side point (recorded as prominently):** 2e-8 is "half circular" because a divergence-derived rate assumes the split time the model tests (M-923). **R1:** setting 1.2e-8 for 2e-8 moves a linear D(n) by -40% (+67% the other way), above 25%, so the input choice is **material to Rimmer's tables if the rate is wrong**; but it is an input choice and not a slip, so it is not scored as an arithmetic error; the status stays open (M-923). Not examined: a Kong table entry or site-class rate that might give 2e-8. |
| L7b | Tenaillon 2016 | Ara+1 "an IS-element mutator about 5x" (**Day**, Z23003785 section 5.1 table, as relayed in claims E-hypermutation-hazard and E7; the object M-502 repeats it) | **unverifiable** against Tenaillon 2016 (5x not found; the held text gives 31.8% vs 12.3%); Day's own section 5.1 table not re-read in this check | Tenaillon: "In population Ara+1, 31.8% of all mutations through 50,000 generations were IS150 insertions, compared with 12.3% for the other populations that never evolved elevated point-mutation rates." The ratio of shares is 2.6, and a share is not a rate multiplier; no "five-fold" or "about 5x" is in the held text. It is not shown that Day attributes the 5x to Tenaillon; the files cite it to his own Z23003785 table, so this is a cross-check that finds no independent support, not a misreading by Day. **Rule C:** a multiplier computed from a rate (not the share) in Day's own data would not conflict with Tenaillon's shares. **R1: slip (ledger only):** the 5x is a parenthetical in the six-versus-seven mutator discussion and is not an input to the E7 ratio R (8.5x, 16.9x, 19.7x are for the point mutators). |

Critic-side and Day-side balance of this block: one range is the audit's own (L1c), one is a critic's uncited figure with an audit misattribution (L4), one is a critic's input with a half-held citation (L1b), one is a Day figure with no independent support in the paper he is read against (L7b). None moves a verdict field; `verified:` in `parameters.yaml` stays false or partial for all four.
| S4-Scally | Scally 2012 (PMC3303130) | FMnull S4 criterion cites it for "the ILS rate" (audit-registered criterion, `48241c7`) | **accurate** (as a description of what the source reports, not a Day or critic claim) | Source reports "no significant difference" between ((H,G),C) and ((C,G),H) and ILS varying "by more than expected under a model of genome-wide neutral evolution" at 1 Mbp (SCAL-1..3, checked against Europe PMC text 2026-12-11; local copy identical). Statistic is a CoalHMM ILS fraction, not phi_R: match is qualitative. No verdict moves. |

## E6 clone validation (R4 E6-clone, 2026-12-11; review #113)

| Check | Source | Cited for (by) | Status | Evidence / note |
|---|---|---|---|---|
| E6-clone | Z23105291 p.4 (clone validation; C1, C4, C5) | 4,025 of 4,119 confirmed, split 67/15/12 (**Day**, E6 claim) | no field move (rule S: C1-C7 are not Statement quotes of E6); `verdicts.fidelity` stays `accurate`, scoped | Clone-validation figures (C4, C5): registered readings do not reproduce (8-reading grid, F-C; Clone Validation sheet not held); a post hoc per-mutation reading excluding promotions does, within 2 (reviewer PH-1: N 4,119 = 4,119; confirmed 4,027 vs 4,025; split 68/16/8 vs 67/15/12). The reproducing set leaves out the 669 Ara+1/Ara+3 promotions, which C1 and C4 do not mention and the clones cannot test. Favours Day on the count, with a minor scope point against. |
