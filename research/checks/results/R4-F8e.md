# R4 F8e / M-505: does the mutator exponent a on the human map depend on the beneficial DFE mean?

Status: write-up, 2026-12-11, not yet reviewed. No verdict value changes here (registration s5: "VERDICT MOVES: none"); everything under "Proposed" is a proposal for the lead and the review. Gap: owner (D-45/D-49/D-50; brief `research/checks/briefs/F8e-write-up.md`). No claim file, ledger, argmap or `objects.yaml` is edited here. Block R (robustness against F8a main) is **pending (F8a main running on na-workhorse)**.

**Post hoc status relative to F8a.** F8e is a sensitivity arm of an input F8a fixed in its own registration (`2e902fa`, `f8a_m505_m604.py` l.162 `DFE_MEAN = 0.01`, "an audit assumption: no sourced beneficial DFE, variables_missing in objects.yaml", F8a s2 arm D). Relative to F8a it is post hoc: it was designed after F8a was registered, and after its author had read F8a's committed host smoke (a = 0.866 at mean 0.01, 1 replicate), which the docstring says "informed PE1 and PE3". F8e's own registration (`33f744e`) comes before its own run (see Files), and was written while F8a main was running and before any F8a main output existed (docstring "BLINDNESS"; no `f8a_main*` or `f8a_analysis.json` is in `raw/` today either). So F8e's side bands are pre-registered. Its numeric PE1/PE3 predictions are criterion-only against a smoke the author had seen.

## Files
- Script and registration: `research/checks/f8e_m505_dfe.py`, commit `33f744e` (author 2026-12-10T23:53:26-07:00, committer 23:53:41-07:00 = 06:53:41 UTC). The host record starts at 06:53:50 UTC, 9 s later. No later commit touches the script. md5 `eafb38ee…` matches the host record, and so do the md5s of the imported engines `f8a_m505_m604.py` `a772c6d8…` (last commit `7827def`, before F8e), `wf_f2.py` `a5f41748…`, `wf.py` `fd3967f5…` and `h2_hard_selection_multilocus.py` `6c9f320f…`.
- Raw (`research/checks/results/raw/`): `f8e_main.jsonl` (header plus 104 task lines, md5 `2cf7ca7f…`), `f8e_analysis.json` (`0ad9871c…`), `f8e_chain.out` (`88411055…`), `f8e_gate.json` (`fdf484ff…`), `f8e_chain.host`, `f8e_hostsmoke.jsonl` and `f8e_analysis_hostsmoke.json`. Collected in `6837319`. All four md5s checked match `f8e_chain.host`.
- Target object: M-505 (`docs/research/math/objects.yaml` l.1516, `status: blocked`). Quotes as registered in s1. Re-checked against held text for this write-up (whitespace-normalised grep):
  - E7#q3 (Z23020792 s2.1, `sources/raw/day/zenodo-23020792.txt`): exact. "Fixation is bottlenecked not by mutation supply but by sweep dynamics: beneficial mutations compete with each other for fixation (clonal interference), and elevated mutation rates exacerbate this interference rather than overcoming it."
  - E7#q1: the held text reads "(in the range 8–17×, …)", with an en dash and a multiplication sign. The registration transliterates this as "8-17x". Otherwise exact.
  - Q134 (Z23003785 s4.2 p.7; RH tag dialectic per `quotes-day.md` l.952): exact. "As those are exhausted, the remaining beneficial mutations have smaller effects, take longer to sweep, and are more easily displaced by competing variants."
  - Q44 and GGR-37: taken as registered and not re-grepped here (no number from them enters a score).

## Run disclosures (resources only)
- Host `builder.allevato.io` with 6 workers, as registered (s6 "target host: builder"). Chain: hostsmoke 6 -> gate -> main auto -> analyse. The log ends "analyse finished". `merge: missing 0, short 0, extra 0`, and every one of the 26 cells has n = 4.
- Gate: anchor kept, 104 tasks, projected 19.4 CPU-h and 3.23 h wall on 6 processes, smoke peak RSS 488 MB, `fits True`. Actual main run: 9626 s wall (2.67 h) and 16.0 CPU-h (summed over the 104 `done` lines). Peak RSS was 584 MB (line36.8 320 at mean 0.003), 20% above the smoke peak the gate used. 6 x 584 = 3.5 GB, which is under the 5 GB cap. The registration's own guess was about 33 CPU-h and 5.5 h wall, so it was about 2x high.
- Seeds come from `SeedSequence([20261212, crc32(label), rep, stage])`, keyed by label, so worker count and finishing order do not enter the results.

## Host smoke (`f8e_chain.out` l.1–77, 1 replicate per cell, not scored)
These lines are as printed. The smoke prints its own prediction line (DAY-E1=miss DAY-E2=miss CRIT-E1=hit CRIT-E2=miss PE1=hit PE2=hit PE3=hit PE4=miss PE5=hit PE6=miss PE7=hit) with SE = nan, because there is one replicate. It is a sizing run only. Its PE4, PE6 and CRIT-E2 differ from main because with one replicate there is no SE, so no direction can resolve (E-0), and its clonal 0.32 cell at mean 0.003 is noisy (rate 0.004, R_int 2.075, 4 fixations).

## Results (main run, REGISTERED analysis, lines as printed in `f8e_chain.out`)
Exponents (decisive pair in bold; a = ln(rate ratio)/ln 100, delta-method SE):

| mean | map | 0.32 -> 32 | 3.2 -> 320 |
|---|---|---|---|
| 0.003 | line36.8 | 0.992 +- 0.012 (96.5x) | **0.966 +- 0.002 (85.5x)** |
| 0.003 | line1.5 | 0.939 +- 0.017 (75.5x) | 0.801 +- 0.005 (40.1x) |
| 0.003 | clonal | 0.731 +- 0.032 (28.9x) | 0.804 +- 0.017 (40.5x) |
| 0.01 (anchor) | line36.8 | n/a (not in grid) | **0.868 +- 0.005 (54.5x)** |
| 0.03 | line36.8 | 0.924 +- 0.007 (70.4x) | **0.719 +- 0.007 (27.4x)** |
| 0.03 | line1.5 | 0.747 +- 0.006 (31.2x) | 0.531 +- 0.005 (11.5x) |
| 0.03 | clonal | 0.552 +- 0.009 (12.7x) | 0.634 +- 0.007 (18.6x) |

Bands as printed: `A (decisive pair) {'m0.003': 'A-C resolved', 'm0.01': 'A-M resolved', 'm0.03': 'A-M resolved'}; direction E-C (d = 0.247 +- 0.007); Day-band reachability {'m0.003': 'not shown at this mean', 'm0.03': 'shown'}`.

R_int (rate / k0) on the 36.8 M line, as printed: at mean 0.003 it is 0.975 / 1.004 / 0.941 / 0.858 for 2N*U_b 0.32 / 3.2 / 32 / 320. At mean 0.03 it is 1.020 / 0.978 / 0.718 / 0.268. The anchor (mean 0.01) gives 1.019 at 3.2 and 0.555 at 320. The full cell table (rate, SE, k0, n_mid, n_seg, CPU and RSS) is at `f8e_chain.out` l.186–213; exponents, bands and predictions at l.215–232.

**Independent recomputation** (my own script, outside the repo, reading `f8e_main.jsonl` only, without importing the check script; SE = sample sd / sqrt(4)). Every exponent and SE above is reproduced to the printed 3 decimals. Decisive pair: a(0.003) = 0.9659 +- 0.0021, a(0.01) = 0.8682 +- 0.0050, a(0.03) = 0.7186 +- 0.0068. d = 0.2473, se_d = 0.0071, d - 2 se_d = 0.2331 > 0, so E-C is confirmed. PE4 |difference| = 0.1787.

## Predictions versus results (every registered prediction; scored by `score()`, anchor as a(0.01))

| id | side | registered | result | score |
|---|---|---|---|---|
| DAY-E1 | Day | a(0.003, decisive) <= 0.65 | 0.966 +- 0.002 | **miss** |
| DAY-E2 | Day | E-D: a(0.003) < a(0.03) beyond 2 SE | d = +0.247 +- 0.007 (E-C) | **miss** |
| CRIT-E1 | critic | a(0.003, decisive) >= 0.90 | 0.966 +- 0.002 (A-C resolved) | **hit** |
| CRIT-E2 | critic (audit steelman of direction) | E-C: a(0.003) > a(0.03) beyond 2 SE | d - 2 se_d = 0.233 > 0 | **hit** |
| PE1 | audit | a(0.003) in [0.90, 1.02] | 0.966 | hit |
| PE2 | audit | d >= 0.10 | 0.247 | hit |
| PE3 | audit | a(0.03) in [0.55, 0.88] | 0.719 | hit |
| PE4 | audit | clonal 0.32->32: \|a(0.003) - a(0.03)\| <= 0.20 | 0.179 (0.731 vs 0.552) | hit (margin 0.021; SE of the difference 0.033) |
| PE5 | audit | a(0.003) > a(0.01) > a(0.03) | 0.966 > 0.868 > 0.719 | hit, scored on the in-run anchor; may be re-scored by `compare` (below) |
| PE6 | audit | R_int(line36.8, 3.2) >= 0.85 at both means | 1.004 (0.003), 0.978 (0.03) | hit |
| PE7 | audit | a(line1.5) < a(line36.8), 3.2->320, both means | 0.801 < 0.966; 0.531 < 0.719 | hit |

Tally: Day 0/2, critics 2/2, audit 7/7. My scoring agrees with the script's on every line.

Reachability (ST-05) as observed. The DAY-E1 criterion R_int(320)/R_int(3.2) <= 0.2 at mean 0.003 came out 0.858/1.004 = 0.855. The CRIT-E1 criterion (>= 0.63) is met. At mean 0.003 no clonal or line1.5 pair reaches a <= 0.65 (the lowest is clonal 0.32->32, 0.731). The registration expected "the 0.003 grid has its own clonal/line1.5 controls". The controls ran, but none of them shows Day's band at that mean (see "Looked wrong").

## Block R: robustness of F8a's M-505 band, and anchor vs F8a z
**Status: pending (F8a main running on na-workhorse).** `f8a_analysis.json` is not collected, so `compare` has not run and no R letter or z is given here.

The registered rule already fixes one point without any F8a number. F8e's letters are A-C at 0.003 and A-M at 0.03, and they differ, so `compare` cannot return R-ROBUST whatever F8a's letter is. The possible outcomes are R-SENS-003 (if F8a main is A-M), R-SENS-03 (if A-C), R-SENS-BOTH (if A-D) or R-? (if missing). This is the rule applied to known inputs. It is not a forecast of F8a. PE5 is scored above on the in-run anchor, as `score()` does. If `compare` finds |z| >= 2.5, PE5 is re-scored with F8a main's a(0.01) and holds iff 0.719 < a_F8a < 0.966.

## Post hoc, descriptive only (computed from the printed cell table; no band or verdict depends on these)
- **Per-replicate decisive a**, pairing replicate i at the low end with replicate i at the high end: 0.960–0.970 at mean 0.003, 0.860–0.878 at 0.01, 0.701–0.727 at 0.03. The three ranges do not overlap, so the ordering does not rest on the delta-method SE from n = 4.
- **Matched establishment rate.** At fixed 2N*U_b, mean 0.003 has about 9x fewer established sweeps (k0) than mean 0.03. Cells with nearly equal k0 can be compared instead. On line36.8, k0 ≈ 0.18–0.19 gives R_int 0.941 (0.003, 2N*U_b 32) against 0.978 (0.03, 3.2). At k0 ≈ 1.8–1.9 it gives 0.858 (0.003, 320) against 0.718 (0.03, 32). Clonal at k0 ≈ 1.8–1.9 gives 0.119 against 0.049. At high k0, smaller effects still interfere less at the same establishment rate, so the E-C direction is not only "fewer sweeps per generation". At low k0 the 0.003 cell is the lower of the two (0.941 against 0.978), by about 1.4 combined SE.
- **Fold ratio vs exponent (R1 framing).** Each 3x step of the DFE mean moves the decisive exponent by -17% / +11% relative to the anchor (0.719 and 0.966 against 0.868). The fold ratio Day states as "8–17×" moves -50% / +57% (27.4x and 85.5x against 54.5x). Under R1, any downstream number stated as a fold ratio from F8a's arm D would move by more than 25% across the 3x bracket.

## Proposed (only what s5 licenses; the lead and the review rule)
- **No claim-file field moves** (s5). M-505 stays `blocked` and E6's open field does not move.
- **E-C** licenses crediting "the critics' linkage reading" in "Who this helps". This credit is inside the model (N = 1000, s_max 0.1, exponential DFE), not at human scale.
- The bracket enters the R5 sensitivity table (X-VARLIST) as the row "beneficial DFE mean": decisive a = 0.966 / 0.868 / 0.719 at 0.003 / 0.01 / 0.03, letters A-C / A-M / A-M.
- R-SENS-* follows from s5 once `compare` has run. F8a's M-505 band would then be "reported as conditional on the DFE mean, with the bracket's letters beside it", and any transfer-leg comment F8a licenses for E7/A5b/A5d would carry that qualifier. Pending.
- **R1:** no verdict move is proposed, so R1 is not triggered for any verdict. It is triggered for the audit's own numbers: F8a's arm D exponent is material to an unsourced input, as shown in the fold-ratio line above.

## Readings (RD) of the quotes F8e scores against
| quote | reading | what F8e says under it |
|---|---|---|
| Q134 | **R1, cross-DFE:** a population whose beneficial DFE has smaller effects suffers more interference, so its fixation throughput responds less to supply. Plausible from Day's own use: the quotes-day note reads it as the reason "the human beneficial-effect ratio could be below the LTEE's". | Contradicted inside the model. Smaller mean gives a higher a (E-C, d = +0.247). The registration's DAY-E2 encodes this reading. |
| Q134 | **R2, temporal / within one DFE:** as an adaptive walk exhausts large-effect mutations, the remaining smaller-effect ones fix more slowly and are more often lost to stronger competitors. This is closest to the sentence's own "As those are exhausted". | Not tested. F8e's DFE is stationary (no exhaustion), and it measures the throughput exponent, not per-mutation loss by effect size. Standard interference theory agrees with R2's per-mutation clause. |
| E7#q3 | Read as a general law ("elevated mutation rates exacerbate this interference"). | Sublinear (a < 1) in every cell. Strongly so (Day's band) only at mean 0.03 on the short map or clonally. Near linear at mean 0.003 on the 36.8 M line. |

The most defensible reading of Q134 is R2. Under R2, F8e neither credits nor counts against Q134, so DAY-E2's miss bears on R1 only. This is recorded for the review. No field moves on it.

## What this does and does not settle
It settles that, at N = 1000 with s_max 0.1 and an exponential beneficial DFE on a 36.8 M line, F8a's decisive exponent is not robust to a 3x change of the unsourced DFE mean. It runs from A-C (0.966) at 0.003 to A-M (0.719) at 0.03. Smaller effects give a less sublinear response, the opposite of the cross-DFE reading of Q134.

It does not settle a human value of a. As s2 says, neither mean reproduces the human (N s, N r, N U) triple. Mean 0.003 has M s = 6, which is more drift than Q44's N_e s = 10. It also does not settle the LTEE transfer question that M-505 is blocked on, which needs data.

## Who this helps
**Day side**
- Day's numeric band (8–17×, a ≈ 0.47–0.61) is reachable in a *recombining* model. At mean 0.03, line1.5 3.2->320 gives a = 0.531 (11.5x, inside Day's quoted 8–17×). The clonal pairs give 0.552 and 0.634. Larger effects on a short map give LTEE-like sublinearity without a clonal population.
- Qualitative sublinearity (a < 1) holds in every cell of the grid, as E7#q3 says. What varies is how much.
- The audit's own human-map exponent (F8a arm D) depends on an input the audit has no source for. Across the 3x bracket the fold ratio runs from 27x to 85x, so any audit statement of "a on a human map" carries an unsourced-input qualifier. Block R cannot come out R-ROBUST.
- DAY-E1's miss is weak evidence against E7's transfer. At mean 0.003 even the clonal control gives 0.731 and 0.804, so this N = 1000 setup does not reproduce the LTEE regime that E7's number comes from.
- Under Q134's most defensible reading (R2) F8e does not test Day's statement at all.

**Critic side**
- CRIT-E1 hit, A-C resolved. At the smaller and more human-like effect-to-recombination ratio (mean 0.003), the 36.8 M line gives a = 0.966 +- 0.002 (85.5x per 100x supply), close to linear. This is the critics' "does not transfer to sexual vertebrates" position (M-505 critic summary) at the mean that is more human-like in r/s.
- CRIT-E2 hit (E-C, d = 0.247 +- 0.007, about 35 se_d from 0). Interference falls as effects shrink on a recombining map, which is the linkage mechanism the audit steelmanned for the critics. The post hoc matched-k0 comparison shows it is not only fewer sweeps per generation.
- GGR-37's point that each mutation's fixation depends "on where it falls in that distribution of fitness effects" is borne out at the aggregate level: the supply exponent depends on the DFE, so a single 8–17× figure is not a property of supply alone.
- PE7: map length matters at both means (line1.5 below line36.8). Recombination, not supply, sets the sublinearity.

**Both / the audit's own errors**
- **PE1 and PE3 are not severe tests.** The docstring says F8a's smoke (a = 0.866) informed them. Their hits show the author's calibration, not a risky prediction.
- **PE4 hit narrowly.** The margin is 0.021 against an SE of the difference of 0.033, so a replicate draw could have flipped it.
- **The ST-05 reachability claim for DAY-E1 was not demonstrated at the scored mean.** s4 cites the 0.003 grid's "own clonal/line1.5 controls", but none of them reached a <= 0.65 at 0.003. The Day prediction was scored at a mean where this engine at N = 1000 shows no Day-band cell in any mode.
- **The registration attaches Q134 to its cross-DFE reading (R1)** without recording R2, the more defensible reading (RD rule).
- **Transliteration of E7#q1:** "8-17x" in s1 against "8–17×" in the held text. The meaning is unchanged.
- **The resource estimates were off.** The registration guessed about 33 CPU-h and the run used 16.0. The main peak RSS of 584 MB exceeded the smoke peak of 488 MB the gate sized on. It stayed within the cap.

## Open
1. Block R and the anchor-vs-F8a z: run `compare` once F8a main is collected. Re-score PE5 if |z| >= 2.5.
2. Burn-in adequacy at mean 0.003 (8000 gens, about 6.7 sweep times by s2's rule). No equilibration check is registered, and the R_int trend over T is not examined.
3. Whether a Day-band cell exists at mean 0.003 at larger N or a shorter map. This is not in the registration, so a design question for the lead.
4. The human-scale value of a: blocked on data (M-505 `blocked_on`).

## Looked wrong (for the review to rule on)
- s4 reachability for DAY-E1 at mean 0.003 is asserted but not met by the grid (above). Does DAY-E1's miss carry its full registered weight?
- R_int slightly above 1 in three cells: 1.020 (line36.8 0.32, 0.03), 1.019 (anchor 3.2) and 1.004. Each is within about 1 SE. This is consistent with k0 = 2N U_b E[u] being an approximation, but the review may want the normalisation stated.
- The host record starts 9 s after the registration commit. The brief order is "after this commit is pushed", and the push time is not recorded, so it cannot be confirmed that the push came before the launch.
- The registration labels CRIT-E2 as a critic prediction while s1 says no critic quote states a direction ("audit's steelman"). The credit in "Who this helps" is therefore to the audit's steelman of the critics' linkage position, not to a quoted critic claim.
