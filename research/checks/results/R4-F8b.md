# R4 F8b / M-506: can serial sweeps of new mutations finish inside E2's window at s < 0.01? (reachability pre-check, stop)

Status: write-up, awaiting the combined review (D-40). Gap: owner (D-45 brief `owner-D45-team.md` F8b; D-50 plan item 1). No claim file, ledger, `objects.yaml` or other shared file is edited here; integration is later.

## Files
- Script and registration: `research/checks/f8b_m506_reachability.py`, commit `836ab5c` (2026-12-10 17:31:08 -0700), md5 `ab01c551…`. Docstring = bands, model of the bound, threshold, prediction. No later commit touches it.
- Raw: `research/checks/results/raw/f8b_m506_reachability.out`, commit `d76be26` (17:31:18 -0700, ten seconds later), md5 `54b759b2…`. Run locally (analytic, under 1 s). The lead re-ran it (compute-manifest, update 2026-12-10); this write-up re-ran it too and `diff` against the committed file is empty.
- Record: `docs/research/math/records/M-506.py` and `.json` (this commit). It re-implements the bound, asserts the printed lines against the committed `.out`, checks 11 quotes verbatim against the held text of Z23034852 (sha256 `94cc90f4…26dee`), and holds the post hoc numbers below.
- Target: object M-506 (`objects.yaml`, status `blocked`, resolution `simulation`), claim E2 (`E2-strong-selection-zones.md`, all three verdicts `pending`). Spec: `docs/research/math/compute-manifest.md` §7.
- Quotes (Day, "Strong Selection and the Improbability of Punctuated Equilibrium", Zenodo 23034852, 2026-09-29, §2.1; held text l.80-96), each checked by the record:
  - E2 q2: "s_min = 2K × ln(2N_e) / T"
  - E2 q3: "This is a floor, not a ceiling. It assumes perfect efficiency — no clonal interference, no deleterious hitchhiking, no competition between simultaneously segregating alleles."
  - §2.1, derivation of q3: "The expected waiting time for a beneficial mutation at a specific locus in a population of N_e is approximately 1/(2N_e × μ_b) generations, where μ_b is the beneficial mutation rate per locus per generation. At N_e = 500 and μ_b = 10⁻⁸ (a typical per-locus rate), the waiting time is approximately 100,000 generations — longer than the entire punctuation window. Even at a generously high μ_b = 10⁻⁶, the waiting time is 1,000 generations, consuming a significant fraction of the available time." and "The actual time required is sweep time plus waiting time for each of K_new mutations, making the real s_min higher than the formula reports."
  - RH tag (E2, 2026-10-10 pass): dialectic. The waiting-time passage is also read here as dialectic (a stated calculation).

## What was registered
Bands (manifest §7, copied into the docstring):
- Day-side: simulated completion of K_new sweeps exceeds T at s < 0.01 for K_new ≥ 10.
- Critic-side: completion falls below T at s < 0.01 for K_new of 10-30.

Before any simulation, the registered pre-check computes an upper bound on P(all K_new loci complete by T): Poisson supply of 2 Ne mu_b new copies per locus per generation, Kimura fixation probability u, independent loci (full parallelism, free recombination). Bound A sets sweep time to zero; bound B subtracts the stochastic conditional sweep time (2/s)(ln 4Ns + γ). The grid is E2's own ranges crossed: Ne {500, 200}, T {5,000, 3,333, 25,000}, mu_b {1e-8, 1e-7, 1e-6}, s {0.005, 0.009, 0.01, 0.05, 0.1}, K {10, 30}.

Registered reading: "Critic band reachable iff, for some (Ne, T, mu_b) in range, s < 0.01 and K_new >= 10, bound A gives P(all complete) >= 0.05 ... Otherwise unreachable, and the Day band is the predetermined outcome." Prediction: "unreachable; the largest bound-A value at s < 0.01, K_new = 10 is below 1e-3."

## Results (REGISTERED, lines as printed)
```
# max bound-A P(all K_new done by T) at s < 0.01, K_new >= 10: 3.64e-05 at (Ne, T, mu_b, s, K) = (500, 25000, 1e-06, 0.009, 10)
# critic band reachable (threshold 0.05): False
# prediction (max < 1e-3): hit
```
Selected rows (columns `Ne T mu_b s u_fix t_c P_locus_A P_locus_B K E_done_A P_all_A P_all_B`), as printed:
```
500 5000 1e-06 0.009 0.01784 771 0.08533 0.07267 10 0.853 2.05e-11 4.11e-12
500 5000 1e-06 0.1 0.18127 118 0.596 0.5873 10 5.96 0.00566 0.00488
500 25000 1e-06 0.009 0.01784 771 0.3598 0.3509 10 3.6 3.64e-05 2.83e-05
500 25000 1e-06 0.01 0.01980 715 0.3904 0.3818 10 3.9 8.23e-05 6.58e-05
500 25000 1e-06 0.05 0.09516 207 0.9074 0.9055 10 9.07 0.378 0.371
500 25000 1e-06 0.05 0.09516 207 0.9074 0.9055 30 27.2 0.0541 0.0509
500 25000 1e-06 0.1 0.18127 118 0.9892 0.989 10 9.89 0.897 0.895
500 25000 1e-06 0.1 0.18127 118 0.9892 0.989 30 29.7 0.723 0.718
200 25000 1e-06 0.1 0.18127 99 0.8368 0.8356 10 8.37 0.168 0.166
```
At Table 1b's own setting (Ne 500, T 5,000) bound A at s < 0.01 is at most 2.05e-11. Only five of the 180 grid cells reach 0.05, all at T = 25,000, mu_b = 1e-6 and s ≥ 0.05 (the five rows above with P_all_A ≥ 0.05; the record asserts the set).

## Predictions versus results (every registered prediction)
| # | Prediction (registered) | Result | Call |
|---|---|---|---|
| P1 | Critic band unreachable: max bound A at s < 0.01, K_new ≥ 10 below the threshold 0.05 | 3.64e-05; "reachable: False" | hit (audit) |
| P2 | That max is below 1e-3 | 3.64e-05 | hit (audit) |
| Day band | Completion exceeds T at s < 0.01, K_new ≥ 10 | Forced by the bound: P(all done by T) ≤ 3.64e-05 on the grid | borne out, but **predetermined**; no severe-test credit (ST-05) |
| Critic band | Completion below T at s < 0.01, K_new 10-30 | Unreachable inside E2's ranges | not borne out; **not reachable**, so not a test the critic side could pass |

Context predictions written earlier in claim file E2 (not this script's; scored because they bear on the same quantity):
| E2 "Pre-registered prediction" | Result | Call |
|---|---|---|
| Claimant's model: "for K_new >= 10 and T = 5,000 generations at Ne = 500 the minimum s is >= 0.03" | s_min(K_new = 10) = 13.8155 × 10 / 5,000 = 0.0276; ≥ 0.03 only from K_new = 11 (0.0304) | **miss** (the audit's own arithmetic; see "Both") |
| Claimant's model: simulated completion "does not fall below the s_min formula" | Not simulated. The bound shows completion by T is improbable wherever the formula says it is feasible at s < 0.01 (e.g. Ne 500, T 25,000, s 0.009: formula time 10 × 1,535 = 15,350 < T, yet P(all) ≤ 3.64e-05) | consistent; not a time comparison |
| Opposing model: required s lower by the B0.4 factor; with realistic parallelism the DANGER zone is not forced | B0.4 factor real on sweep time (deterministic 1,382 against stochastic 715 at Ne 500, s 0.01: 1.93x). But with full parallelism and zero sweep time the band is still not reached: the binding term is supply | not borne out inside E2's ranges |
| Verdict-changing result: completion below T at s < 0.01 for K_new 10-30 at mu_b = 1e-7 | At mu_b = 1e-7 the grid max at s < 0.01 is 2.49e-14 (Ne 500, T 25,000, s 0.009) | could not occur; the claim file's own spec was non-discriminating |

## The stop decision and what it licenses
The registered threshold was not met, so per the brief ("If they cannot both be reached, stop and report; that is a valid result") no M-506 simulation is registered or run. `f8b_m506.py` does not exist and should not.

Robustness of the stop (post hoc, asserted in the record): bound A rises with s, mu_b and T and falls with K, so the grid maximum is the maximum over E2's ranges except at the open edge s → 0.01, where it is 8.23e-05 (the printed s = 0.01 row). Still below 1e-3. A 20-replicate run at the threshold 0.05 would see at least one completion with probability 0.64.

It licenses:
- No simulation of M-506 inside E2's own model (new mutations only, Ne 200-500, mu_b ≤ 1e-6, T ≤ 25,000): the outcome is fixed in advance, so the run could not fail for either side.
- Stating that within that model completing K_new ≥ 10 sweeps by T at s < 0.01 has probability at most 8.23e-05, even with full parallelism and zero sweep time.
- Moving M-506 from `blocked` (resolution `simulation`) to settled by arithmetic, through the record (proposal; integration edits `objects.yaml`).

It does not license:
- Any E2 verdict move. The docstring registers none. The manifest's decisive output (completion time against T and the formula) was not produced.
- `supported` for E2's external verdict. The bound shows that E2's inputs (Ne 500 isolate, hard sweeps of new mutations only, per-locus mu_b ≤ 1e-6, K_new 10-30) make completion improbable. It does not test whether those inputs describe real speciation. Standing variation, soft sweeps, polygenic shifts, larger Ne and the size of P and K_total are not tested. The paper excludes standing variation by construction ("the model is no longer explaining speciation", E2 Assumptions).
- Any statement about the zone boundaries (0.01, 0.10) or the LTEE transfer to mammals.
- Any statement about linkage or clonal interference: the bound assumes independent loci, which only raises completion.

## Post hoc, descriptive only (record `M-506.json`; no band or verdict depends on these)
1. **Day's waiting time counts arising copies, not fixing ones.** 1/(2 Ne mu_b) is the expected wait for a new copy to arise at a locus. Most such copies are lost by drift. The wait for a copy that goes on to fix is 1/(2 Ne mu_b u). At Ne 500 and mu_b 1e-6: 100,496 (s 0.005), 56,057 (0.009), 50,502 (0.01), 10,508 (0.05), 5,517 (0.1) generations, against Day's 1,000. The factor is 1/u, within 11% of 1/(2s) on this grid. At the "typical" mu_b 1e-8 and s 0.01 it is about 5.05 million generations against Day's 100,000. Day's arithmetic on his own expression holds exactly (100,000 and 1,000).
2. **Scenario 1 at its own inputs** (K_new 2, Ne 200, T 25,000, s = its s_min 0.001): P(both loci done by T) about 0.00127 at mu_b 1e-6 and 1.3e-07 at 1e-8 (upper bounds). Day calls this scenario "well inside the SAFE zone" and says it "has retreated from PE's explanatory claims". The bound says that, counting supply, it does not complete either.
3. **In E2's model the s zones do not decide feasibility.** At T 5,000 even s = 0.1, the DANGER/IMPOSSIBLE boundary, completes K_new = 10 with probability at most 0.00566. Only T 25,000 with mu_b 1e-6 and s ≥ 0.05 crosses 0.05.

## The possible Day slip (waiting time): rules R1, C and RD
- **What.** An omitted term (the establishment probability u ≈ 2s) in the derivation that supports E2 q3 ("This is a floor"). In scope under S: it is part of q3's derivation.
- **Rule C, readings.**
  - Reading A (most defensible): "waiting time for a beneficial mutation" is the wait for one to arise. Its arithmetic is correct. The passage argues only that waiting adds to sweep time, "making the real s_min higher", which is a lower-bound claim that the omission loosens but does not falsify. Verdict on the passage: holds; the omission is a ledger slip.
  - Reading B: 1,000 generations is offered as the actual gap before the next sweep can start. Then it is too short by 1/u (50.5x at s 0.01; 5.5x at s 0.1).
- **R1 on the author's own basis (both readings).** (i) The stated conclusions keep their direction. "longer than the entire punctuation window" becomes more so. "consuming a significant fraction of the available time" becomes more than the whole window at every s < 0.1 (5,517 to 100,496 against T 5,000). Nothing flips: "a significant fraction" is understated, not contradicted. "the real s_min higher than the formula reports" is strengthened. (ii) No downstream number in Z23034852 uses the waiting time. The text says "The throughput formula counts only sweep time", and Table 1b and the scenarios use the sweep-time formula only (grep of the held text: the term appears only at l.90-95). So the passage is **not an error under R1. Proposed: a slip-ledger entry** (omitted term; the correction helps the author's own conclusion).
- **RD.** Both readings give the same verdict (no move), so the node is not reading-dependent in its verdict. Both readings are recorded for the ledger entry. The 1,000 moves by more than 25% under Reading B. It is not a headline figure, and no stated conclusion moves against the author, so R1(i) is not met. The review should rule on this (see "Looked wrong").
- The lead's phrase "about 1/(2s) too short" is right in direction and size: the exact factor is 1/u, 50.5 against 1/(2s) = 50 at s 0.01.

## Proposed verdict moves (only what the docstring licenses; the lead and review rule)
- E2 internal, fidelity, external: **no move from this check** (docstring registers none).
- M-506: `status: resolved`, `resolved_by: docs/research/math/records/M-506.json`, resolution by arithmetic rather than simulation; `blocked_on` cleared (integration).
- Slip ledger: the waiting-time omitted term, as above, credited as a slip that runs in the author's favour.
- E2 claim file: an "R4 F8b" paragraph saying that its own verdict-changing spec (mu_b 1e-7) cannot be met inside the paper's ranges (max 2.49e-14), so E2's external verdict cannot be moved by that simulation.

## Who this helps
**Day side**
- §2.1's caveat holds: s_min is a floor, not a sufficient condition. Inside his ranges no s < 0.01 completes K_new ≥ 10 sweeps by T with probability above 8.23e-05, even granting full parallelism and zero sweep time.
- His claim that waiting time makes "the real s_min higher than the formula reports" is right, and he understates it: the correct wait is 1/u (about 1/(2s)) times his figure. The slip helps his conclusion.
- The paper's own arithmetic (13.8 K/T, Table 1b, scenarios, sweep times) holds; the record reproduces it.
- The parallelism and pipelining objection (P, F1) and the B0.4 factor do not rescue completion in his model: sweep time is not the binding term there.

**Critic side**
- No named critic engaged E2 (claim file, Responses). The critic band was the audit's construction from B0.4 and F1. Its unreachability is not a miss by any critic.
- The result is driven by inputs Day chose: an Ne 500 isolate, hard sweeps of new mutations only (standing variation excluded by definition of K_new), per-locus mu_b ≤ 1e-6. The objection the claim file records, to the sizes of P, K_total, F_sv and to the new-mutation framing, is left untouched. The pre-check cannot address it.
- In Day's own model the s zones do not carry the conclusion; supply does. Even s = 0.1 completes K_new = 10 by T 5,000 with probability ≤ 0.00566, so the paper's sweep-time zones do not separate feasible from infeasible. The dilemma's force comes from the supply inputs above, which is where the critic side would contest it. (Under the necessity reading of q1, "PE must occupy" the DANGER zone, q1 is not contradicted.)
- The B0.4 factor still applies to the sweep-time part: the deterministic sweep time overstates the stochastic conditional time 1.93x at Ne 500, s 0.01, so the printed zone boundaries are about 2x too high as sweep-time thresholds.
- Day's waiting-time passage omits the establishment probability, a modelling slip (ledger, in his favour).

**Both / the audit's own errors**
- The claim file's "Pre-registered prediction" for the claimant's model ("minimum s is >= 0.03" for K_new ≥ 10 at T 5,000, Ne 500) is wrong at K_new = 10 (0.0276). It holds from K_new = 11.
- The claim file's own verdict-changing simulation (mu_b 1e-7) and the manifest's 2 CPU-h plan were non-discriminating from the start (max 2.49e-14 at mu_b 1e-7). The reachability pre-check (ST-05) caught this before any compute was spent, as designed.
- The pre-check's prediction was low-risk. The manifest had already estimated a mean wait of 50,000 to 5,000 generations against T 5,000. The script and output commits are ten seconds apart, so git cannot show the numbers were unseen when the docstring was committed. The script is deterministic and two independent re-runs matched.
- The brief suggested a standing-variation arm as a route to reachability. The registration did not try one, because it lies outside E2's K_new by construction. Whether to try it is for the lead (Open).
- E2's R2 recompute prints 0.0747 for K = 27. The value is 0.0746 (13.8155 × 27 / 5,000). This is rounding (under 5%), not ledgered.

## Open
- Whether an out-of-model arm (standing variation, soft sweeps, larger Ne) should be registered as a separate external check on E2. It would test the critic side's real objection, but not M-506 as stated. This is the lead's call.
- Whether E2 internal can now be set from the R2 recompute plus this record. This check does not license it.

## Looked wrong (for the review to rule on)
- Under Reading B the 1,000 moves about 50x, which is more than R1's 25%. This write-up treats it as not an error because it is no headline figure, no stated conclusion moves against the author and no downstream number uses it. A reviewer may read R1(i) more strictly.
- The grid crosses ranges from different scenarios (Ne 500 with T 25,000; Scenario 1 itself uses Ne 200). This is generous to the critic side, so it cannot have hidden reachability. But the maximum (500, 25,000) is not a parameter set the paper uses.
- The bound treats Ne as the census size for supply (2 Ne mu_b) and uses Kimura's u at Ne = N. With census N > Ne the product supply × u is about 4 Ne s mu_b either way, so the bound should not move. This is not checked numerically.
- s < 0.01 has only two grid points (0.005, 0.009). The monotonicity asserts in the record cover the gap.
