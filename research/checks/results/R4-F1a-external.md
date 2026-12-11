# R4 F1a-external: scoring the 19,800-divisor criterion on held material

**Node:** F1a (`docs/research/claims/F1a-day-reply-throughput-and-serial-use-19800.md`), field `external` (now `pending`). **Criterion:** `research/checks/results/R4-F1a-external-criterion.md` (a1ea792; PREREG class `reproduction`, A-R7: every input was read before the criterion was written). **Brief:** `research/checks/briefs/F1a-external-score.md` (3d9d686). **Gap:** F1a (trailer `Gap: owner` as the brief sets it). Arithmetic only: no script, no host, no fetch. One local `python3 -I -c` line for the products below, under a second, recorded in section 6. **This file scores and proposes; it moves no field.**

Inputs, all held and already reviewed:
- **A2e external as integrated** (ef15e68, D-56): `contested`, leaning contradicted, very-low certainty. The value is set by L3's registered combination rule (`research/checks/l3_amk.py` l.215-224, f5b7e5e) applied to A-R5's `contradicted`. L3 is band B5, so the field steps down one. The lean rests on the Uricchio 2019 lower 95% HPD on N2. Weak-probe note (D-55): WEAK, severe probe A12.
- **Uricchio 2019 (ABC-MK), human lineage:** alpha 0.135, 95% HPD 0.096-0.17; non-VIP lower HPD 0.09 (R4-A2e-alpha addendum, script 7d68de9).
- **Boyko 2008:** 9.3%, 95% CL 5.4-12.8%, pooled over both lineages (R4-A2e-alpha).
- **L3 (asymptotic MK, the audit's own):** P -0.0200, registered interval [-0.0743, 48.9101], bootstrap upper bound 0.0921, Dn 28,565 (R4-L3, f5b7e5e).
- **Denominator:** N2 = 11,090 (A-R3); the other denominators are reported only.

## 1. Edges (REGISTERED, criterion K2 and the robustness line)

| T (generations) | K_D = 3T/19,807 | K_C = T/1,322 | Day's T/19,807 | alpha at K_D on N2 | alpha at K_D on Dn 28,565 |
|---|---|---|---|---|---|
| 252,000 (governing) | **38.17** | **190.62** | 12.72 | 0.344% | 0.134% |
| 325,000 (robustness) | 49.23 | 245.84 | 16.41 | 0.444% | (reported only) |
| 257,143 (Yoo, reported only) | 38.95 | 194.51 | 12.98 | | |

All edges match the criterion's printed values (38.17, 190.6, 49.2, 245.8, 38.9, 0.344%, 0.444%, 0.134%).

## 2. Cells scored (REGISTERED bands, K4; reading R-cap governs, R-cmp reported)

K_a = alpha x 11,090 (N2). Bands use the governing row's point P and interval [L, U].

| Cell | Governing row (P; [L, U]) on N2 | Band at T = 252,000 | Band at T = 325,000 | Robust? | R-cap value (field) | R-cmp (reported) |
|---|---|---|---|---|---|---|
| **C** | Uricchio 2019: 1,497; [**1,065**, 1,885] | **C**: L 1,065 > K_D 38.17 by 27.9x; L ≥ K_C (5.59x) | C: L > 49.23 (21.6x); L ≥ 245.84 (4.33x) | yes | `contradicted` (scoped as K2), qualifier **"comparison fails too"** | contradicted (L ≥ K_C) |
| **M2** | L3: **-222**; [-824, 542,413] (bootstrap upper 1,021) | **M2**: P ≤ 38.17 ≤ U (with either upper bound) | M2: P ≤ 49.23 ≤ U | yes | `contested` | not contradicted |
| **X** | owner ruling that no MK-family estimate can carry an external value | **not reached**: no such ruling exists | same | n/a | (would be `untestable`) | same |
| **D** | needs U < 38.17, i.e. a governing alpha upper bound < 0.344% on N2 | **not reachable on held material**: no held row has U below K_D (L3 bootstrap upper 1,021; Uricchio upper 1,885). This needs a new source, which is a fetch and out of scope | | | (would be `supported` / `contested, leaning supported`) | |

Sensitivity rows under the C basis (as named in A2e's field; each is a row, not a new ranking): non-VIP lower HPD 998; aMK 0.076 is 843 (struck by L3 from any `contradicted` basis, listed for completeness); unsourced further 25% cut 798; Boyko lower CL 599 at a 50% human share; Boyko lower CL **299** at a 25% human share (the narrowest on record). Every one has L > K_D and L ≥ K_C at both T, so all are band C with "comparison fails too". The thinnest margin is 299 against K_C 245.84 at T = 325,000: **1.22x**.

Reported only (K3, other scopes):
- **R-all** (all fixations, 17.5 M): far above every edge. This is the least defensible reading, so no value is taken from it.
- **Strong-effect-only** (alpha_S 0.041; point 455, lower HPD 0.0 on N2; outside the K2 scope): P > K_D ≥ L, so it would be **M1** (`contested`, lean contradicted). It does not reach C.
- **Gayà-Vidal 0.2%:** set aside (A-R4, a null, FI 1.00). The criterion's "29-49" is A2e-alpha's withdrawn mapping. On N2 alone, 0.002 x 11,090 = 22.2 (post hoc, descriptive), below K_D. It has no interval, so it enters no band. See section 9.

## 3. Which row governs (criterion section 2), and the proposal

Section 2 says F1a takes "the estimate, interval and denominator that the A2e external basis names" and does not rank the evidence again. A2e's integrated field names **two** rows:
- L3, which **sets the value** (B5, one step down from A-R5); in F1a it is band M2.
- Uricchio's lower HPD on N2, which **carries the lean**; in F1a it is band C.

The criterion assumed one governing row and has no rule for a composite basis. Picking one row would be the second ranking that section 2 forbids, so the choice is put to the review (section 9, item 1).

**Proposals (licensed by K4; integration decides):**
- **P-1 (analyst's reading of section 2):** take the row that sets A2e's value. That is L3, band **M2**: F1a external **`contested`** (scoped as K2; R-cap; R-cmp not contradicted). Descriptive note, not a registered band: every bias-corrected row A2e names is in band C, which is the same split A2e records as "leaning contradicted".
- **P-2 (alternative):** take the row that carries A2e's lean. That is Uricchio's lower HPD, band **C**: F1a external **`contradicted`** (scoped as K2), "comparison fails too". The section 2 condition holds: A2e's basis clears 190.6 (1,065 = 5.59x).
- **Not licensed (post hoc, flagged):** a third label, `contested, leaning contradicted`. It is band M1's label, and it matches A2e's field. It comes from applying L3's one-step-down rule, or the criterion's own robustness rule (C -> M1, "more central band"), to the conflict between rows. Neither rule was registered for that use. No single row meets M1's condition (P > K_D ≥ L).

Under P-1 and P-2 alike: certainty is very low (inherited from A2e, M0). It is a reproduction, not a test (A-R7). The field rests on the same WEAK probe as A2e (D-55; A12). F1a internal (BENT, B37) is not touched.

## 4. Predictions and expectations, scored (misses as prominent as hits)

The criterion labels its side expectations "not tests". They are scored anyway. The Day-side and critic-side lines are **the audit's construction** (B66): neither is taken from a Day or critic quote.

| # | Registered line | Result | Score |
|---|---|---|---|
| E-D | Day-side reader (audit's construction): M2 or D | M2 under the L3 row; C under the Uricchio row; D not reachable | **hit under P-1, miss under P-2** |
| E-C | Critic-side reader (audit's construction): C, "every bias-corrected estimate on record is far above 38" | all bias-corrected rows ≥ 299 (7.8x K_D) | **hit under P-2, miss under P-1**; the factual clause is a hit either way |
| E-A | Analyst: C ("comparison fails too") under the A2e fix-pass basis; M2 under an L3 basis | exactly so | hit, but **conditional on the basis and so not able to miss** (section 9) |
| R-C | Section 3: C reachable by the Uricchio lower HPD (alpha_L > 0.344%) | 9.6% > 0.344% | hit |
| R-D | Section 3: no held result reaches D | none does | hit |
| R-M2 | Section 3: L3 reaches M2 | yes | hit |
| R-X | Section 3: X only by an owner ruling | no ruling; not reached | hit (as stated) |
| Rob | Same band at T = 252,000 and 325,000 | yes, for every row | hit (no C -> M1 demotion triggered) |
| S2 | "Contradicted, comparison fails too" needs A2e's basis to clear 190.6 | 1,065 clears | condition met |

## 5. Reachability of both sides' bands (MA-32)

| Side | Best band | Reachable on held material? | Band that avoids its loss | Reachable? |
|---|---|---|---|---|
| Day | D (`supported`) | **No**: it needs a new bias-corrected estimate with an upper bound below 0.344% (N2) | M2 (`contested`) | yes (L3) |
| Critics | C (`contradicted`, comparison fails too) | yes (Uricchio, Boyko) | n/a | |

The asymmetry was stated at criterion time (section 3). It is recorded as an MA-32 instance under "Both / the audit's own errors".

## 6. R1 materiality and arithmetic record

- **R1.** Day's stated count is T/19,807: 12.7 at 252,000, or the six/seven of quotes 3 and 5 (claim file l.47). Under band C the governing lower bound is 1,065, 84x Day's 12.72 and 28x even after the 3x band. Correcting the number moves Day's stated "maximum achievable" count far beyond 25%, so this is material, not a slip. Under L3's point (≤ 0), a count below a cap does not move the cap (R-cap), so the difference is not material. Materiality therefore follows the governing row, like the band.
- **Products** (one local `python3 -I -c`, post hoc only in the sense of being computed now; every input is printed in the files cited above): 3T/19,807 and T/1,322 at the three T; alpha x 11,090 and alpha x 28,565 for each row listed. On Dn 28,565 (reported only), L3 is -571 [-2,122, 1,397,117] with bootstrap upper 2,631, and Uricchio's lower HPD is 2,742. The bands are unchanged.

## 7. Who this helps

**Day side**
- The audit's own estimator (L3, asymptotic MK on 1000 Genomes AFR) puts the human adaptive coding count at or below zero. Under that row F1a is no worse than `contested`, and quote 4's comparison with the LTEE (R-cmp) is not contradicted.
- Under R-cap, the most defensible reading of quotes 2, 3 and 5, a count below the cap never contradicts the cap. The 3x band (K_D 38.17) is generous to the cap.
- The margins of the critic case are thinner than the headline. The narrowest stacked sensitivity (Boyko lower CL, 25% share) is 299, only 1.22x K_C at T = 325,000. The strong-effect-only scope has lower HPD 0.0 (band M1, not C). Uricchio attributes 72% of alpha to weakly adaptive variants, which an "s = 0.001 beneficial fixation" reading may not count.
- Quote 1 (the LTEE G_f is a throughput) is undisputed and was not banded (K1).

**Critic side**
- Every bias-corrected estimate the audit holds (Uricchio HPD, non-VIP, Boyko CL at either share) puts the lower bound above both K_D and K_C at both T. That is band C with "comparison fails too": the human lineage has more adaptive coding substitutions in 252,000 generations than the 19,807 spacing allows even with a 3x allowance, and more than the LTEE's own G_f would give.
- L3's registered interval reaches 0.092 (bootstrap), 1,021 on N2. Its point is not evidence of a low count, because aMK is documented to underestimate (HM7), and the registration capped any Day-favourable L3 result at a lean.
- The interference route that would make the width about 1 is closed on held results (criterion section 0: W&B loss about 3x10⁻⁶; asymptote about 3.5x10⁵ times the serial rate).
- R1: under band C the correction is 84x Day's figure, which is material.

**Both / the audit's own errors**
- **The criterion did not foresee a composite basis.** Section 2 assumed A2e would name one governing row; D-56 integrated a value set by L3 and leaning on Uricchio. The F1a band therefore depends on a ruling the criterion was written to avoid.
- **MA-32 asymmetry:** Day's `supported` (D) cannot be reached without a new source. The critics' best band can be reached.
- **E-A could not miss:** the analyst's expectation was conditional on the basis, and every value had been read in advance (A-R7, `reproduction`). The same holds for R-C, R-D and R-M2: they are reproductions, not tests.
- The side expectations E-D and E-C are the audit's construction (B66), not either side's stated prediction.
- **L3's registered upper bound** 48.9101 is alpha > 1 (542,413 on N2, more than T). It is used as printed. The bootstrap upper bound (0.0921) gives the same band.
- The **Gayà-Vidal** figure in the criterion (29-49) does not match N2 alone (22.2).

## 8. Open

1. Which row governs (section 3): P-1 (`contested`) or P-2 (`contradicted`). The label `contested, leaning contradicted` is not licensed as registered.
2. At integration (gap row): move the #24 sentence from the claim file's R4 F1b paragraph to R4 F1a. The operator may add Q ids for claim-file quotes 1, 2, 4 and 5.
3. Severe probes: A12 (whether L3 counts as one is not ruled) and B37 (F1a internal). RG-03 (structured search, non-coding) could move both A2e and F1a.
4. Band D needs a new human-lineage bias-corrected alpha with an upper bound below 0.344% on N2. That is a fetch, so it is an owner matter.

## 9. Things that looked wrong (for the review)

1. Criterion section 2, a single governing row, against A2e's two-row field (section 3 above).
2. Criterion section 3 says Gayà-Vidal "read as a count ... 29-49, which straddles K_D". On N2 its 0.002 gives 22.2, below K_D. The 29-49 comes from A2e-alpha's withdrawn mapping and other denominators. The row is set aside either way.
3. L3's interval upper bound 48.9101 is not a probability. The band does not depend on it.
4. A2e's field cites the D-21 chain's A-R5 value as `contradicted` "on N2" at 1,065. The criterion calls this the "fix-pass basis". It is the same row; the wording differs.
5. The brief's trailer is `Gap: owner`, while the gap row id is F1a. The trailer was used as briefed.
