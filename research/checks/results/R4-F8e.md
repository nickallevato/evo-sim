# R4 F8e / M-505: does the mutator exponent a on the human map depend on the beneficial DFE mean?

Status: write-up, 2026-12-11; combined review `REVIEW-R4-F8e-combined.md` (a07473c, 0 BLOCKER / 2 MAJOR / 10 MINOR / 8 NOTE); fix pass 2026-12-11 (brief `research/checks/briefs/F8e-fix-pass.md`, 92aa6db), see "Review resolution" at the end. No score changes in the fix pass. No verdict value changes here (registration s5: "VERDICT MOVES: none"); everything under "Proposed" is a proposal for the lead and the review. Gap: owner (D-45/D-49/D-50; brief `research/checks/briefs/F8e-write-up.md`). No claim file, ledger, argmap or `objects.yaml` is edited here. Block R (robustness against F8a main): **R-SENS-003** (`compare`, ace3d5c); anchor agrees with F8a main (z = -0.52).

**Post hoc status relative to F8a.** F8e is a sensitivity arm of an input F8a fixed in its own registration (`2e902fa`, `f8a_m505_m604.py` l.162 `DFE_MEAN = 0.01`, "an audit assumption: no sourced beneficial DFE, variables_missing in objects.yaml", F8a s2 arm D). Relative to F8a it is post hoc: it was designed after F8a was registered, and after its author had read F8a's committed host smoke (a = 0.866 at mean 0.01, 1 replicate), which the docstring says "informed PE1 and PE3". F8e's own registration (`33f744e`) comes before its own run (see Files), and was written while F8a main was running and before any F8a main output existed (docstring "BLINDNESS"; no `f8a_main*` or `f8a_analysis.json` is in `raw/` today either). So F8e's side bands are pre-registered. Its numeric PE1/PE3 predictions are criterion-only against a smoke the author had seen.

## Files
- Script and registration: `research/checks/f8e_m505_dfe.py`, commit `33f744e` (author 2026-12-10T23:53:26-07:00, committer 23:53:41-07:00 = 06:53:41 UTC). The host record starts at 06:53:50 UTC, 9 s later. The local remote-tracking reflog records the push: `33f744e refs/remotes/origin/research@{2026-12-10 23:53:42 -0700}: update by push`, which is 06:53:42 UTC, 8 s before the host record (the client's record, not a server log; fix pass, C-6). No later commit touches the script. md5 `eafb38ee…` matches the host record, and so do the md5s of the imported engines `f8a_m505_m604.py` `a772c6d8…` (last commit `7827def`, before F8e), `wf_f2.py` `a5f41748…`, `wf.py` `fd3967f5…` and `h2_hard_selection_multilocus.py` `6c9f320f…`.
- Raw (`research/checks/results/raw/`): `f8e_main.jsonl` (header plus 104 task lines, md5 `2cf7ca7f…`), `f8e_analysis.json` (`0ad9871c…`), `f8e_chain.out` (`88411055…`), `f8e_gate.json` (`fdf484ff…`), `f8e_chain.host`, `f8e_hostsmoke.jsonl` and `f8e_analysis_hostsmoke.json`. Collected in `6837319`. All eleven md5s listed in `f8e_chain.host` (six raw files, five code files) match (corrected in the fix pass from "all four", C-7).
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
These lines are as printed. The smoke prints its own prediction line (DAY-E1=miss DAY-E2=miss CRIT-E1=hit CRIT-E2=miss PE1=hit PE2=hit PE3=hit PE4=miss PE5=hit PE6=miss PE7=hit) with SE = nan, because there is one replicate. It is a sizing run only. Its PE4, PE6 and CRIT-E2 differ from main for different reasons (corrected in the fix pass, C-3). Only CRIT-E2 misses for lack of an SE: with one replicate no direction can resolve (E-0). PE6 uses no SE; it missed on a point value, R_int(line36.8, 3.2, 0.003) = 0.830 (l.51). PE4 uses no SE either; it missed on the noisy clonal 0.32 cell at mean 0.003 (rate 0.004, R_int 2.075, 4 fixations). The same noisy cell made the smoke print Day-band reachability `'m0.003': 'shown'` (l.75); main does not reproduce it (`'not shown at this mean'`).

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

R_int (rate / k0) on the 36.8 M line, as printed. Normalisation (fix pass, C-8): k0 = 2N*U_b x E[u], with u(s) = (1 - e^{-2s}) / (1 - e^{-2Ms}) averaged over the exponential DFE truncated as min(Exp, s_max), the same as the engine (`wf_f2.py` l.91-93); R_int slightly above 1 is within 1 SE in all three cells. at mean 0.003 it is 0.975 / 1.004 / 0.941 / 0.858 for 2N*U_b 0.32 / 3.2 / 32 / 320. At mean 0.03 it is 1.020 / 0.978 / 0.718 / 0.268. The anchor (mean 0.01) gives 1.019 at 3.2 and 0.555 at 320. The full cell table (rate, SE, k0, n_mid, n_seg, CPU and RSS) is at `f8e_chain.out` l.186–213; exponents, bands and predictions at l.215–232.

**Independent recomputation** (my own script, outside the repo, reading `f8e_main.jsonl` only, without importing the check script; SE = sample sd / sqrt(4)). Every exponent and SE above is reproduced to the printed 3 decimals. Decisive pair: a(0.003) = 0.9659 +- 0.0021, a(0.01) = 0.8682 +- 0.0050, a(0.03) = 0.7186 +- 0.0068. d = 0.2473, se_d = 0.0071, d - 2 se_d = 0.2331 > 0, so E-C is confirmed. PE4 |difference| = 0.1787.

## Predictions versus results (every registered prediction; scored by `score()`, anchor as a(0.01))

| id | side | registered | result | score |
|---|---|---|---|---|
| DAY-E1 | Day | a(0.003, decisive) <= 0.65 | 0.966 +- 0.002 | **miss** (qualified: Day band not reached in any mode at this mean, lowest 0.731; the registered ST-05 reachability was not met) |
| DAY-E2 | Day (audit's construction: the audit's reading R1 of Q134, not a Day quote) | E-D: a(0.003) < a(0.03) beyond 2 SE | d = +0.247 +- 0.007 (E-C) | **miss** (qualified: scored under the audit's cross-DFE reading R1 of Q134; the temporal reading R2, the most defensible, is untested and recorded as RD) |
| CRIT-E1 | critic (audit's construction) | a(0.003, decisive) >= 0.90 | 0.966 +- 0.002 (A-C resolved) | **hit** (qualified: at this mean even clonal gives 0.804, so part of the near-linearity is the regime, not recombination; same reachability qualifier as DAY-E1) |
| CRIT-E2 | audit's steelman of the critic position (no quoted critic states a direction) | E-C: a(0.003) > a(0.03) beyond 2 SE | d - 2 se_d = 0.233 > 0 | **hit** (credited to the audit's steelman, not a quoted critic; the direction also appears clonally, see "Post hoc") |
| PE1 | audit | a(0.003) in [0.90, 1.02] | 0.966 | hit |
| PE2 | audit | d >= 0.10 | 0.247 | hit |
| PE3 | audit | a(0.03) in [0.55, 0.88] | 0.719 | hit |
| PE4 | audit | clonal 0.32->32: \|a(0.003) - a(0.03)\| <= 0.20 | 0.179 (0.731 vs 0.552) | hit (margin 0.021; SE of the difference 0.033) |
| PE5 | audit | a(0.003) > a(0.01) > a(0.03) | 0.966 > 0.868 > 0.719 | hit, scored on the in-run anchor; may be re-scored by `compare` (below) |
| PE6 | audit | R_int(line36.8, 3.2) >= 0.85 at both means | 1.004 (0.003), 0.978 (0.03) | hit |
| PE7 | audit | a(line1.5) < a(line36.8), 3.2->320, both means | 0.801 < 0.966; 0.531 < 0.719 | hit |

Tally: Day 0/2 (both qualified), critics 2/2 (CRIT-E1 qualified; CRIT-E2 is the audit's steelman), audit 7/7. The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32). My scoring agrees with the script's on every line. The scores are as registered; the qualifiers (fix pass, D-1, D-4, K-3, K-4) limit their weight as transfer evidence, equally on both sides.

Reachability (ST-05) as observed. The DAY-E1 criterion R_int(320)/R_int(3.2) <= 0.2 at mean 0.003 came out 0.858/1.004 = 0.855. The CRIT-E1 criterion (>= 0.63) is met. At mean 0.003 no clonal or line1.5 pair reaches a <= 0.65 (the lowest is clonal 0.32->32, 0.731). The registration expected "the 0.003 grid has its own clonal/line1.5 controls". The controls ran, but none of them shows Day's band at that mean (see "Looked wrong").

## Block R: robustness of F8a's M-505 band, and anchor vs F8a z
**Status: done (registered stage `compare`, run 2026-12-11 after F8a main was collected; commit ace3d5c, output `raw/f8e_compare.json`; mechanical fill by the lead, no other text changed).** F8a main: a(0.01) = 0.875 +- 0.012, A-M resolved. F8e letters: A-C at 0.003, A-M at 0.03. **Band R-SENS-003.** In-run anchor a(0.01) = 0.868 +- 0.005; z vs F8a main = -0.52, |z| < 2.5, so the replicate agrees and PE5 stays scored on the anchor (hit; unchanged by `compare`). `compare` re-scored every prediction with the same results as `analyse`.

The registered rule already fixes one point without any F8a number. F8e's letters are A-C at 0.003 and A-M at 0.03, and they differ, so `compare` cannot return R-ROBUST whatever F8a's letter is. The possible outcomes are R-SENS-003 (if F8a main is A-M), R-SENS-03 (if A-C), R-SENS-BOTH (if A-D) or R-? (if missing). This is the rule applied to known inputs. It is not a forecast of F8a. PE5 is scored above on the in-run anchor, as `score()` does. If `compare` finds |z| >= 2.5, PE5 is re-scored with F8a main's a(0.01) and holds iff 0.719 < a_F8a < 0.966.

## Post hoc, descriptive only (computed from the printed cell table; no band or verdict depends on these)
- **Per-replicate decisive a**, pairing replicate i at the low end with replicate i at the high end: 0.960–0.970 at mean 0.003, 0.860–0.878 at 0.01, 0.701–0.727 at 0.03. The three ranges do not overlap, so the ordering does not rest on the delta-method SE from n = 4.
- **Matched establishment rate.** At fixed 2N*U_b, mean 0.003 has about 9x fewer established sweeps (k0) than mean 0.03. Cells with nearly equal k0 can be compared instead. On line36.8, k0 ≈ 0.18–0.19 gives R_int 0.941 (0.003, 2N*U_b 32) against 0.978 (0.03, 3.2). At k0 ≈ 1.8–1.9 it gives 0.858 (0.003, 320) against 0.718 (0.03, 32). Clonal at k0 ≈ 1.8–1.9 gives 0.119 against 0.049. At high k0, smaller effects still interfere less at the same establishment rate, in every mode: clonal gives z = 7.95 (fix pass, `f8e_posthoc_fixpass.json`). So the matched-k0 test shows the E-C direction is not only "fewer sweeps per generation"; it does not show a linkage effect (C-1). At low k0 the 0.003 cell is the lower of the two (0.941 against 0.978), by about 1.0 combined SE (1.03 from the fix-pass script, 1.04 in the review from rounded SEs; corrected in place from "about 1.4", C-2).
- **Direction by mode (fix pass, post hoc, C-1; `f8e_posthoc_fixpass.py` 40ee33f, output `raw/f8e_posthoc_fixpass.json`).** d = a(0.003) - a(0.03), se_d = sqrt(se1^2 + se2^2):

  | mode | 0.32 -> 32 | 3.2 -> 320 (decisive) |
  |---|---|---|
  | line36.8 | 0.069 +- 0.013 | 0.247 +- 0.007 |
  | line1.5 | 0.192 +- 0.018 | 0.271 +- 0.007 |
  | clonal | 0.179 +- 0.033 | 0.169 +- 0.018 |
  | line36.8 minus clonal (the part specific to linkage) | -0.110 +- 0.035 | +0.078 +- 0.020 |

  The direction appears with no recombination at all: the clonal decisive-pair d is about 70% (0.169 / 0.247) of the line36.8 d. Linkage adds about +0.08 on the decisive pair and nothing (here -0.11) on the 0.32 -> 32 pair. At mean 0.03, line1.5 is below clonal on 3.2 -> 320 (0.531 against 0.634). The registered E-C score stands; the mechanism is not attributed to recombination.
- **Fold ratio vs exponent (R1 framing).** Each 3x step of the DFE mean moves the decisive exponent by -17% / +11% relative to the anchor (0.719 and 0.966 against 0.868). The fold ratio Day states as "8–17×" moves -50% / +57% (27.4x and 85.5x against 54.5x). Under R1, any downstream number stated as a fold ratio from F8a's arm D would move by more than 25% across the 3x bracket.

## Proposed (only what s5 licenses; the lead and the review rule)
- **No claim-file field moves** (s5). M-505 stays `blocked` and E6's open field does not move.
- **E-C** licenses crediting "the critics' linkage reading" in "Who this helps" (s5, registered wording). This credit is inside the model (N = 1000, s_max 0.1, exponential DFE), not at human scale. Fix pass (C-1, lead ruling): the licence is applied to the direction only. Post hoc, the direction appears in the clonal controls at about 70% of the decisive size, so the credit goes to the audit's steelman of the critic position for the direction, and linkage is credited only with its measured part (+0.08 on the decisive pair, none on 0.32 -> 32).
- The bracket enters the R5 sensitivity table (X-VARLIST) as the row "beneficial DFE mean": decisive a = 0.966 / 0.868 / 0.719 at 0.003 / 0.01 / 0.03, letters A-C / A-M / A-M.
- R-SENS-003 (`compare`, ace3d5c): per s5, F8a's M-505 band is "reported as conditional on the DFE mean, with the bracket's letters beside it" (A-C at 0.003, A-M at 0.01 and 0.03), and any transfer-leg comment F8a licenses for E7/A5b/A5d carries that qualifier.
- **R1:** no verdict move is proposed, so R1 is not triggered for any verdict. By the R1 25% yardstick (R1 is defined for an author's slip; C-9), F8a's arm D exponent is material to an unsourced input of the audit's own, as shown in the fold-ratio line above.

## Readings (RD) of the quotes F8e scores against
| quote | reading | what F8e says under it |
|---|---|---|
| Q134 | **R1, cross-DFE:** a population whose beneficial DFE has smaller effects suffers more interference, so its fixation throughput responds less to supply. Plausible from Day's own use: the quotes-day note reads it as the reason "the human beneficial-effect ratio could be below the LTEE's". | Contradicted inside the model. Smaller mean gives a higher a (E-C, d = +0.247). The registration's DAY-E2 encodes this reading. |
| Q134 | **R2, temporal / within one DFE:** as an adaptive walk exhausts large-effect mutations, the remaining smaller-effect ones fix more slowly and are more often lost to stronger competitors. This is closest to the sentence's own "As those are exhausted". | Not tested. F8e's DFE is stationary (no exhaustion), and it measures the throughput exponent, not per-mutation loss by effect size. Standard interference theory agrees with R2's per-mutation clause. |
| E7#q3 | Read as a general law ("elevated mutation rates exacerbate this interference"). | Sublinear (a < 1) in every cell. Strongly so (Day's band) only at mean 0.03 on the short map or clonally. Near linear at mean 0.003 on the 36.8 M line. |

The most defensible reading of Q134 is R2. Under R2, F8e neither credits nor counts against Q134, so DAY-E2's miss bears on R1 only. This is recorded for the review. No field moves on it.

## What this does and does not settle
It settles that, at N = 1000 with s_max 0.1 and an exponential beneficial DFE on a 36.8 M line, F8a's decisive exponent is not robust to a 3x change of the unsourced DFE mean. It runs from A-C (0.966) at 0.003 to A-M (0.719) at 0.03. Smaller effects give a less sublinear response, the opposite of the cross-DFE reading of Q134.

It does not settle a human value of a. As s2 says, neither mean reproduces the human (N s, N r, N U) triple. Like for like (corrected in the fix pass, C-4): mean 0.003 has N s = 3 (2N s = 6) against Q44's N_e s = 10 (2N s = 20), so it has more drift than Day's case. The anchor (mean 0.01, N s = 10) is the cell matched to Q44. The registration s2 mixes the same units. It also does not settle the LTEE transfer question that M-505 is blocked on, which needs data.

## Who this helps
**Day side**
- Day's numeric band (8–17×, a ≈ 0.47–0.61) is reachable in a recombining model with a *1.5 M map* (about 25x shorter than the 36.8 M map the check calls human). At mean 0.03, line1.5 3.2->320 gives a = 0.531 (11.5x, inside Day's quoted 8–17×). The clonal pairs give 0.552 and 0.634. Larger effects on a short map give LTEE-like sublinearity without a clonal population. Limits (fix pass, K-2): in that pair line1.5 is *more* sublinear than clonal (0.531 against 0.634), so this is not evidence that recombination fails to rescue throughput; on the 36.8 M map no cell at either mean reaches a <= 0.65 (lowest 0.719).
- The cell matched to Day's own scaled selection is the anchor (mean 0.01, N s = 10 = Q44's N_e s). It gives A-M, 0.868 +- 0.005 (54.5x), not A-C. The critic band is reached only at mean 0.003, which has more drift than Day's case (N s = 3) (fix pass, D-2).
- R1 of Q134, if it were Day's meaning, fails in every mode including clonal (clonal decisive d = 0.169 +- 0.018, about 9 se), so the miss needs no linkage argument; but the miss bears on R1 only, and R2 is untested (fix pass, D-5, post hoc).
- Qualitative sublinearity (a < 1) holds in every cell of the grid, as E7#q3 says. What varies is how much.
- The audit's own human-map exponent (F8a arm D) depends on an input the audit has no source for. Across the 3x bracket the fold ratio runs from 27x to 85x, so any audit statement of "a on a human map" carries an unsourced-input qualifier. Block R cannot come out R-ROBUST.
- DAY-E1 keeps its registered score (miss), but not its registered weight as transfer evidence. At mean 0.003 even the clonal control gives 0.731 and 0.804, so this N = 1000 setup does not reproduce the LTEE regime that E7's number comes from, and the registered ST-05 reachability was not met. The registrant chose 0.003 as the scored arm, so the score is not narrowed after the result; the same qualifier is applied to CRIT-E1 below (fix pass, D-1, K-3).
- Under Q134's most defensible reading (R2) F8e does not test Day's statement at all.

**Critic side**
- CRIT-E1 hit, A-C resolved. At the smaller and more human-like effect-to-recombination ratio (mean 0.003), the 36.8 M line gives a = 0.966 +- 0.002 (85.5x per 100x supply), close to linear. This is the critics' "does not transfer to sexual vertebrates" position (M-505 critic summary) at the mean that is more human-like in r/s. Qualifier (fix pass, D-4, the same as on DAY-E1): at mean 0.003 even clonal gives A-M (0.804), so part of the near-linearity is the regime, not recombination; the hit's weight as transfer evidence is limited as DAY-E1's miss is.
- Secondary pair (fix pass, K-1, post hoc): on the lower-supply pair 0.32 -> 32 the 36.8 M line is A-C resolved at *both* bracket means, 0.992 +- 0.012 and 0.924 +- 0.007 (0.924 - 2 x 0.0067 = 0.910 >= 0.90). Only the high-supply decisive pair (F8a's choice) drops to A-M at 0.03. The anchor was not run on this pair, so this is not a Block R statement.
- CRIT-E2 hit (E-C, d = 0.247 +- 0.007, about 35 se_d from 0), credited to the audit's steelman of the critic position, not a quoted critic. Rewritten in the fix pass (C-1, K-4): the direction appears in every mode, including clonal (clonal decisive d = 0.169, about 70% of the line36.8 d); linkage adds about +0.08 +- 0.02 on the decisive pair and nothing (-0.11 +- 0.035) on the 0.32 -> 32 pair. The matched-k0 comparison shows smaller effects interfere less at equal establishment rate in every mode, not a linkage effect.
- GGR-37's point that each mutation's fixation depends "on where it falls in that distribution of fitness effects" is consistent with the aggregate result: the supply exponent depends on the DFE, so a single 8–17× figure is not a property of supply alone. The per-mutation dependence on s is a model assumption (Kimura u(s) in the engine and in k0), not a test outcome; that the exponent depends on the DFE is the audit's finding, not GGR-37's claim (fix pass, D-3).
- PE7: map length lowers a at fixed mean (line1.5 below line36.8 at both means). The DFE mean moves a in every mode, including clonal (fix pass, C-1; replaces "Recombination, not supply, sets the sublinearity").
- Fidelity point needing no simulation (fix pass, K-5, NOTE): the M-505 critic summary cites R4-F2-A (free recombination, a = 1.00); F8e's 36.8 M line at 0.003, 0.32 -> 32, gives 0.992 +- 0.012, consistent with it.

**Both / the audit's own errors**
- **PE1 and PE3 are not severe tests.** The docstring says F8a's smoke (a = 0.866) informed them. Their hits show the author's calibration, not a risky prediction.
- **PE4 hit narrowly, and its rationale failed.** The margin is 0.021 against an SE of the difference of 0.033, so a replicate draw could have flipped it. Its stated reason ("without recombination ... the mean matters little") did not hold: the clonal d on that pair (0.179) is larger than the line36.8 d (0.069) (fix pass, C-5).
- **The write-up attributed the E-C direction to linkage** ("Recombination, not supply, sets the sublinearity"; "the linkage mechanism") although its own clonal controls show the same direction at about 70% of the decisive size. Corrected in the fix pass (C-1).
- **Wrong numbers and statements in the write-up, corrected in place:** matched-k0 low-end gap "about 1.4 combined SE" (right: about 1.0; C-2); "all four md5s" (right: eleven; C-7); the smoke explanation for PE4 and PE6 and the undisclosed smoke reachability line (C-3); M s compared with N_e s (C-4); "R1 is triggered" for the audit's own numbers (C-9).
- **The ST-05 reachability claim for DAY-E1 was not demonstrated at the scored mean.** s4 cites the 0.003 grid's "own clonal/line1.5 controls", but none of them reached a <= 0.65 at 0.003. The Day prediction was scored at a mean where this engine at N = 1000 shows no Day-band cell in any mode.
- **The registration attaches Q134 to its cross-DFE reading (R1)** without recording R2, the more defensible reading (RD rule).
- **Transliteration of E7#q1:** "8-17x" in s1 against "8–17×" in the held text. The meaning is unchanged.
- **The resource estimates were off.** The registration guessed about 33 CPU-h and the run used 16.0. The main peak RSS of 584 MB exceeded the smoke peak of 488 MB the gate sized on. It stayed within the cap.

## Open
1. Block R and the anchor-vs-F8a z: done (`compare`, ace3d5c): R-SENS-003, z = -0.52, PE5 not re-scored.
2. Burn-in adequacy at mean 0.003 (8000 gens, about 6.7 sweep times by s2's rule). No equilibration check is registered, and the R_int trend over T is not examined.
3. Whether a Day-band cell exists at mean 0.003 at larger N or a shorter map. This is not in the registration, so a design question for the lead.
4. The human-scale value of a: blocked on data (M-505 `blocked_on`).

## Looked wrong (for the review to rule on)
- s4 reachability for DAY-E1 at mean 0.003 is asserted but not met by the grid (above). Does DAY-E1's miss carry its full registered weight?
- R_int slightly above 1 in three cells: 1.020 (line36.8 0.32, 0.03), 1.019 (anchor 3.2) and 1.004. Each is within about 1 SE. This is consistent with k0 = 2N U_b E[u] being an approximation, but the review may want the normalisation stated.
- The host record starts 9 s after the registration commit. The brief order is "after this commit is pushed", and the push time is not recorded, so it cannot be confirmed that the push came before the launch.
- The registration labels CRIT-E2 as a critic prediction while s1 says no critic quote states a direction ("audit's steelman"). The credit in "Who this helps" is therefore to the audit's steelman of the critics' linkage position, not to a quoted critic claim.

Rulings (review, "Rulings on 'Looked wrong'"; applied in the fix pass): (1) DAY-E1 keeps its registered score; its weight as transfer evidence is qualified, the same as CRIT-E1's (D-1, D-4, K-3). (2) R_int > 1: no issue; normalisation now stated under Results (C-8). (3) The push came before the launch, by the client's reflog, 8 s (C-6; now in Files). (4) CRIT-E2 credit goes to the audit's steelman (K-4).

## Review resolution (fix pass, 2026-12-11)
Review `REVIEW-R4-F8e-combined.md` (a07473c). Brief `research/checks/briefs/F8e-fix-pass.md` (92aa6db) with lead rulings: C-1 accepted, D-1 accepted, the two wrong numbers fixed, the reflog push time recorded as fact. Post hoc script `research/checks/f8e_posthoc_fixpass.py` (40ee33f, committed and pushed before its run; stdlib only, reads `f8e_main.jsonl`), output `research/checks/results/raw/f8e_posthoc_fixpass.json`. It reproduces every reviewer number it covers (C-1 table, linkage parts +0.0779 +- 0.0197 and -0.110 +- 0.0354, clonal matched-k0 z = 7.95, K-1 0.9103). No score, band or verdict value changes; Block R stays pending.

| id | label | response | what changed |
|---|---|---|---|
| C-1 | MAJOR | Accepted (lead ruling). E-C stands as scored; the mechanism is not attributed to recombination. Recomputed: the direction appears in every mode, clonal at ~70% of the decisive d; linkage part +0.08 +- 0.02 decisive, -0.11 +- 0.035 on 0.32 -> 32. | New post hoc "Direction by mode" table; matched-k0 bullet now says "in every mode"; CRIT-E2 and PE7 bullets rewritten; "Recombination, not supply, sets the sublinearity" replaced; Proposed E-C bullet qualified; entry in "the audit's own errors". |
| D-1 | MAJOR | Accepted (lead ruling). Scores kept as registered. | DAY-E1 and DAY-E2 rows qualified (reachability not met; R1 only, R2 untested and recorded as RD); tally "Day 0/2 (both qualified)"; DAY-E1 bullet: score kept, weight as transfer evidence qualified. |
| C-2 | MINOR | Accepted. Wrong number. | "about 1.4 combined SE" -> about 1.0 (1.03 script, 1.04 review). |
| C-3 | MINOR | Accepted. | Smoke paragraph: PE6 missed on a point value (0.830), PE4 on the noisy clonal cell, only CRIT-E2 on the missing SE; smoke `'m0.003': 'shown'` disclosed. |
| C-4 | MINOR | Accepted. | Like-for-like units (N s = 3 vs 10; 2N s = 6 vs 20); anchor named as the Q44-matched cell; s2's unit mix noted. |
| C-5 | MINOR | Accepted. | PE4's failed rationale added to "the audit's own errors". |
| D-2 | MINOR | Accepted. | Day-side bullet: the Day-matched anchor is A-M (0.868, 54.5x). |
| D-3 | MINOR | Accepted. | GGR-37 "borne out" -> "consistent with"; per-mutation s-dependence stated as a model assumption. |
| D-4 | MINOR | Accepted (lead ruling: same qualifier on CRIT-E1). | CRIT-E1 row and bullet qualified (clonal 0.804 at 0.003). |
| K-1 | MINOR | Accepted. | Critic-side line: 0.32 -> 32 on line36.8 is A-C at both means (secondary pair, not Block R). |
| K-2 | MINOR | Accepted. | Day bullet names the 1.5 M map, notes line1.5 < clonal in that pair and that no 36.8 M cell reaches a <= 0.65 (lowest 0.719). |
| K-3 | MINOR | Accepted; consistent with D-1. | DAY-E1 not narrowed after the result; qualifier stated once and applied to CRIT-E1 too. |

NOTEs: C-6 (reflog push time cited in Files), C-7 (md5 count four -> eleven), C-8 (normalisation stated), C-9 ("by the R1 25% yardstick"), D-5 (Day-side bullet added), K-4 (CRIT-E2 credit to the audit's steelman), K-5 (fidelity bullet added) applied; C-10 (Block R statement correct) needs no change.
