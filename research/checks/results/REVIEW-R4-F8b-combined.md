# REVIEW R4 F8b / M-506: combined review (D-40)

Reviewer: fresh reviewer agent (did none of the F8b work), 2026-12-10. Gap: owner.
Inputs: write-up `research/checks/results/R4-F8b.md` (5bf6337, on `research` at 49ee161); registration `research/checks/f8b_m506_reachability.py` (836ab5c); raw `results/raw/f8b_m506_reachability.out` (d76be26); record `docs/research/math/records/M-506.py` / `.json`; `compute-manifest.md` §7; brief `research/checks/briefs/owner-D45-team.md` (F8b); claim file `E2-strong-selection-zones.md`; `objects.yaml` M-506; rule `R4-X1-verdict-rule.md` R1; held text `sources/raw/day/zenodo-23034852.txt` (grep and line reads only).
Method: re-ran the registered script locally (analytic, one process, under 1 s, under 50 MB) and the record; a scratch script (not committed) recomputed every other number in the write-up. All my own numbers below are **post hoc** and descriptive; none moves a band.

**Verdict: changes requested.** 3 MAJOR (one Day-side, two critic-side), 0 in correctness. Every registered number, hit/miss call and the stop decision are right. The MAJORs are about what the write-up says the result means and how big its margin is. Ruling on the open R1 question: **not an error; slip ledger** (section 1.3).

## Part 1. Correctness

### 1.1 Run integrity (recomputed)
| Item | Write-up | Recomputed | OK |
|---|---|---|---|
| Script md5 | `ab01c551…` | `ab01c55148319a8069fe1a6747db1ec5` | yes |
| Output md5 | `54b759b2…` | `54b759b287e7212a46d6b60d0c7c810a` | yes |
| Commit order | script 17:31:08, output 17:31:18 (-0700) | same; only 836ab5c touches the script | yes |
| Re-run | `diff` empty | my re-run: byte-identical | yes |
| Record | asserts pass, 11 raw quotes | `M-506: all asserts pass; raw quotes checked 11, unchecked 0`; held-text sha256 `94cc90f4…26dee` matches | yes |
| Grid | 180 cells | 2 x 3 x 3 x 5 x 2 = 180 | yes |

### 1.2 Registered statistics and calls
| Quantity | Write-up | Recomputed | Call |
|---|---|---|---|
| max bound A, s < 0.01, K ≥ 10 | 3.64e-05 at (500, 25,000, 1e-6, 0.009, 10) | same | P1 hit (< 0.05), P2 hit (< 1e-3): both right against the docstring wording |
| reachable (threshold 0.05) | False | False | stop is what the docstring licenses ("Otherwise unreachable, and the Day band is the predetermined outcome") |
| cells ≥ 0.05 | five, all T 25,000, mu_b 1e-6, s ≥ 0.05 | same five (0.378, 0.0541, 0.897, 0.723, 0.168) | right |
| Table 1b setting max (500, 5,000, s < 0.01) | 2.05e-11 | same | right |
| mu_b 1e-7 max, s < 0.01 | 2.49e-14 | same | right |
| s → 0.01 edge | 8.23e-05 | 8.2346e-05 (s = 0.00999999) | right |
| 1 - 0.95^20 | 0.64 | 0.6415 | right |
| s_min K 10 / 11, T 5,000 | 0.0276 / 0.0304 | 0.02763 / 0.03039 | claim-file prediction "≥ 0.03": **miss**, correctly called |
| s_min K 27 | 0.0746 (E2 prints 0.0747) | 0.07460 | right |
| formula time, 10 sweeps, s 0.009 | 15,350 | 15,350.6 | right |
| t_c and B0.4 ratio, Ne 500, s 0.01 | 715; 1.93x | 714.6; 1.933 | right |
| wait for a fixing copy, Ne 500, mu 1e-6 | 100,496; 56,057; 50,502; 10,508; 5,517 | same | right |
| 1/u against 1/(2s) | within 11% | 1.005 to 1.103 | right |
| typical mu 1e-8, s 0.01 | about 5.05M | 5,050,167 | right |
| Scenario 1 bound | 0.00127; 1.3e-07 | 0.0012697; 1.316e-07 | right |

The model is faithful to the manifest (§7: "new beneficial mutations at mu_b per locus per generation", Ne 500, K_new independent loci) and to the brief ("If they cannot both be reached, stop and report"). The pre-check widens the manifest's T = 5,000 to E2's 3,333 and 25,000 and adds Ne 200: generous, disclosed.

### 1.3 Ruling on the open question: does the ~50x shift in the 1,000 count under R1(i)?
**Ruling: no. The waiting-time passage is not an error under R1. Slip ledger, with both readings.**
1. Reading A (1/(2 Ne mu_b) = the wait for a copy to *arise*) is the most defensible reading, and under it nothing moves: 100,000 and 1,000 are exact. RD sets the field from this reading.
2. Under Reading B, the 1,000 moves 50.5x. But the 1,000 is not the stated conclusion and not a headline total ("a figure that is itself the stated conclusion"). It is a premise figure inside a caveat. R1(ii) needs a downstream number in the same source, and there is none: grep of the held text finds the waiting-time term only at l.90-95. Table 1b, the scenarios and §3 (which reuses the 1,382 sweep time) use sweep time only.
3. The passage's stated conclusions are one-sided: "longer than the entire punctuation window" (kept); "making the real s_min higher than the formula reports" (kept, strengthened). The only candidate flip is "consuming a significant fraction of the available time": if "fraction" is read strictly as below T, the corrected 50,502 (s 0.01) exceeds T = 5,000. I rule this is not a flip under R1(i). The sentence's job is a lower bound ("even at a generous rate, waiting is not negligible"), and the corrected value meets it a fortiori. R1's label for an omitted-term error is `non-sequitur`, "the conclusion does not follow from the author's own basis once the omitted term is counted". That cannot apply when the corrected premise makes the conclusion follow more strongly.
4. Symmetry. The same reading must apply to any side's omitted term that only strengthens that author's one-sided conclusion. Ledger tag: "omitted term (establishment probability u), author-favourable; understates his own case". R1's text does not say which direction counts; this ruling reads it through the N-label definition. If the lead wants it fixed as a precedent, that is the lead's or owner's call (one line, not a rule change here).

### 1.4 Findings
**C1 (MINOR). K_new is Day's serial count *after* dividing by P; the bound counts it a second time as parallel loci.** Held text l.156-157: "The effective number of serial hard sweeps is then: K_new = (1 − F_sv) × K_total / P"; `objects.yaml` M-506 states the same. The bound treats K_new as loci sweeping fully in parallel. The real count of new-mutation loci is P·K_new (P 2-10), all of which must complete. So the bound is generous twice over. The write-up's "independent loci (full parallelism…)" and its Day-side bullet "The parallelism and pipelining objection (P, F1) … do not rescue completion" do not say that P was already granted inside K_new. Post hoc: at P = 2 (20 loci) the argmax value falls from 3.64e-05 to 1.32e-09. *Fix:* one sentence in "What was registered" or "Robustness", with this number labelled post hoc.

**C2 (MINOR). The proposed M-506 move needs its scope attached (B-R21/B-R28: value and scope together).** M-506's statement includes the three zones (SAFE < 0.01, DANGER 0.01-0.10, IMPOSSIBLE > 0.10). The write-up itself says the check licenses nothing about the zone boundaries or the LTEE transfer. A bare `status: resolved` would overreach. *Fix:* propose `resolved` with a scope note: "within E2's model (new mutations only, Ne ≤ 500, mu_b ≤ 1e-6, T ≤ 25,000): arithmetic holds; multi-locus completion bounded; zone boundaries (external) and out-of-model supply not resolved".

**C3 (NOTE). The robustness claim also depends on monotonicity in Ne, which the record does not assert.** The claim is "the grid maximum is the maximum over E2's ranges". Ne·u at s 0.009 rises 3.57, 5.35, 7.14, 8.92 for Ne 200, 300, 400, 500, so the claim holds. *Fix (optional):* one assert in the record.

**C4 (NOTE). Wording.** "more than the whole window at every s < 0.1 (5,517 to 100,496 against T 5,000)": 5,517 is the s = 0.1 value, and it also exceeds 5,000. *Fix:* "at every s ≤ 0.1 on the grid". The record's `or s == 0.1` exemption is unneeded.

**C5 (NOTE). The u convention is the generous one.** Kimura u with heterozygote advantage s (u ≈ 2s) matches Day's (2/s) ln(2N) sweep convention. Under the u ≈ s convention the argmax falls to 1.06e-07 (post hoc). This supports "generous to the critic side". The write-up's Looked-wrong point 3 (census N against Ne) argues the same way and is sound.

**C6 (NOTE). Pre-registration strength.** The script and output commits are ten seconds apart. The write-up discloses this and calls the prediction low-risk (the manifest had already estimated waits of 50,000 to 5,000). That is correct and enough.

## Part 2. Day-side steelman
**D1 (MAJOR). Day's own ranking of the binding term is not quoted, and the check's central result is filed against him.** Held text l.87-88: "Most importantly, it assumes that the beneficial mutation is available the moment the previous sweep completes. It is not." Day names supply, not sweep time, as the formula's most important omission. The bound confirms exactly that: with sweep time set to zero and full parallelism, completion at s < 0.01 is ≤ 8.23e-05. Yet the write-up's critic-side bullet ("In Day's own model the s zones do not carry the conclusion; supply does … the paper's sweep-time zones do not separate feasible from infeasible") reads as a weakness Day missed. He stated it, ranked it first and called the zones a floor. Hard rule 1 requires the confirmation to be as prominent as the slip, which gets its own section. *Fix:* add this quote to the Quotes list (it is in q3's derivation, so it is in scope under S). Add a Day-side bullet: "Day identified supply as the most important omission; the bound confirms it". Reword the critic bullet so it does not imply he missed it (the remaining critic point is in K1).

**D2 (MINOR). The slip is listed as helping the critics.** The critic-side list ends with "Day's waiting-time passage omits the establishment probability, a modelling slip (ledger, in his favour)". A slip that understates his own case helps no critic argument. *Fix:* move it to "Both" or drop it from the critic list, keeping the slip-ledger entry.

**D3 (MINOR). "Predetermined; no severe-test credit" can be misread as "no credit".** Inside E2's model, Day's floor claim (q3, "real s_min higher") is now settled by arithmetic, a fortiori. That is stronger support than a simulation pass, though it earns no severe-test credit (ST-05). *Fix:* say this in the Day band row and in Open item 2. Item 2 should also state that nothing in-model remains to test for E2 internal: the R2 recompute, the record and this bound cover it. Whether the field moves stays the lead's call.

**D4 (NOTE). Credit already given, rightly.** At the paper's own Table 1b setting the bound is ≤ 2.05e-11. The grid's best case for the critics (Ne 500 with T 25,000) is not a combination the paper uses. The write-up says both.

**What the evidence costs Day.** (a) His SAFE label for Scenario 1 does not mean feasible: counting supply, its two new sweeps complete with probability ≤ 0.00127. Day can reply that SAFE is measured against the floor he called a floor. (b) The zones he draws from sweep time do not separate feasible from infeasible in his own model. (c) The ledger slip. (d) Above all, see K1: the in-model result is only as strong as his supply inputs, and they make even what he calls ordinary adaptation fail.

## Part 3. Critic-side steelman
**K1 (MAJOR). The strongest critic reading of post hoc items 2 and 3 is not drawn: with Day's supply inputs the model rules out what Day himself accepts as ordinary.** Day calls Scenario 1 "a population adjusting its coat color", says "The scenario is safe because it has retreated from PE's explanatory claims" (l.225-226), and calls low-K_new settings "ordinary population genetics in a small population" (l.209). His dilemma (l.213-215) offers two horns: K_new large, so the constraint bites; or K_new small, so the model no longer explains speciation. The bound shows the second horn also fails in his model: Scenario 1 completes with probability ≤ 0.00127 at mu_b 1e-6 and ≤ 1.3e-07 at the "typical" 1e-8. A model that makes two new sweeps in 25,000 generations improbable proves too much, which points at its inputs (per-specific-locus mu_b, hard sweeps only, Ne 200-500) rather than at PE. The write-up states the number ("it does not complete either") but not this inference. *Fix:* add a critic-side bullet, labelled post hoc and external (no verdict move): "with E2's supply inputs neither horn of the dilemma is feasible, so the in-model improbability is a property of the inputs; this is where the critic objection lies". Say the same in "does not license".

**K2 (MAJOR). The margin is reported on the probability scale, where it looks like three orders of magnitude. In input units it is a factor of about 3.** P(all) = P_locus^K is steep in supply. Post hoc: the per-locus supply λ = 2 Ne mu_b u T needed for P(all) ≥ 0.05 is 1.351 at K = 10 and 2.354 at K = 30. At the argmax (500, 25,000, 1e-6, 0.009), λ = 0.446, so a **3.0x** increase in beneficial supply per adaptive step makes the critic band reachable (2.7x at the s → 0.01 edge; 5.3x at K = 30). At the paper's own T = 5,000 it takes 15x (K 10) to 26x (K 30). A 3x rise could come from mu_b just above Day's "generously high" 1e-6, or from mutational target size (several sites or loci able to supply each adaptive step). Target size is missing from the write-up's "does not license" list, which names only standing variation, soft sweeps, polygenic shifts, larger Ne, P and K_total. *Fix:* state the margin in supply units next to 3.64e-05 (labelled post hoc), add target size to "does not license", and keep "unreachable" scoped to "inside E2's stated mu_b and per-specific-locus framing". This matters for downstream summaries: "max 3.6e-05 against 0.05" will be read as a wide margin.

**K3 (MINOR). The non-licensing of `supported` should name its reason in the critics' terms.** The write-up correctly refuses `supported` for E2 external. It should say once, plainly, that the binding inputs are the ones the claim file's critic position contests (M-506 critic: "the objection is the size of P and K_total, not seriality"), together with supply per adaptive step (K2). So E2 external stays `pending` for a reason, not for lack of compute. *Fix:* one sentence in "does not license".

**K4 (NOTE). Credit to the critics' side, rightly given.** No named critic engaged E2. The unreachable band was the audit's construction, and its failure is no critic's miss. The B0.4 factor (1.93x at Ne 500, s 0.01) still lowers the zone boundaries as sweep-time thresholds. The write-up says all three.

**Against the critics' own side.** Where supply binds, the pipelining and B0.4 arguments (F1, B0.4) do not change in-model completion: they are sweep-time arguments, and setting sweep time to zero leaves P(all) ≤ 8.23e-05. Any critic rebuttal of E2 has to contest the supply inputs, not the sweep formula.

## Counts
| Severity | Correctness | Day-side | Critic-side | Total |
|---|---|---|---|---|
| BLOCKER | 0 | 0 | 0 | 0 |
| MAJOR | 0 | 1 (D1) | 2 (K1, K2) | 3 |
| MINOR | 2 (C1, C2) | 2 (D2, D3) | 1 (K3) | 5 |
| NOTE | 4 (C3-C6) | 1 (D4) | 1 (K4) | 6 |


## Wrong numbers (old -> right)
None. Every number in the write-up reproduces. One wording fix: C4 ("every s < 0.1" -> "every s ≤ 0.1 on the grid").
