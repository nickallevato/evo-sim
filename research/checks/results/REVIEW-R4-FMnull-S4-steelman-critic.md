Steelmanning: critics' side

# REVIEW R4-FMnull-S4: steelman, critics' side

Reviewer: fresh reviewer instance, 2026-12-11 (brief `research/checks/briefs/FMnull-S4-steelman-critic.md`, `d187bb6`; QUEUE
0-FM; pass ix MA-44). Skill: `review-steelman`, critics' side. I did none of FMnull or FMnull-S4. Under review:
`research/checks/results/R4-FMnull-S4.md` (`d0c94e2`) against the registration (`fmnull_s4.py` docstring lines 1-249 at
`45f814d`) and the lead ruling S4-R1..R8, S4-R6a, S4-R6b (`research/checks/briefs/FMnull-S4-analyst.md`). Read beside the
correctness review (`REVIEW-R4-FMnull-S4-correctness.md`, `c2ae429`). The Day-side steelman (`9cf7521`) was read only for depth
parity, as the brief directs; I do not answer it point by point, and no finding below depends on it.

Inputs: `raw/fmnull_s4_post.json` (per-corner `sims`, `bands`, `planted`); Scally et al. 2012, local text
`sources/raw/sources/txt/Scally2012.txt` (sha256 `3bc497df8eb6149bcbf66d1826ad0a4e448b7eb2ddbc61ab99ab04492092c699`; grep only)
and its XML for section titles and the date. The npz was not loaded. Local work: three `python -I` reads of the JSON, under
0.1 s and 16 MB each. **Every number of mine that `post` does not print is post hoc and descriptive.** None changes a class,
the aggregate or a verdict.

Settled and not re-opened: the governing `S4-MARGINAL`, S4-R1 (no value moves, no defeater), S4-R3's refusal to extend
`NON-DISCRIMINATING`, S4-R5 (S4 reachable for Day), S4-R6a/b. Rule RD does not apply: S4 is the audit's criterion, and no
critic has made a statement about incongruence either (finding 4).

## Findings

**1. MAJOR: the source the criterion cites for "the ILS rate" already reports both halves of what the run found. The governing
`MARGINAL-OUT` is a replication of a published, cited finding, and the write-up presents it as an unexplained post hoc pattern.
This is a fidelity finding; it needs no simulation.**
- Where: section 6, lines 171-175 ("Descriptive only; the registration scores neither reading this way"); critics' bullet lines
  207-209 ("consistent with regional ILS-rate variation (post hoc, section 6)"); headline lines 9-11.
- The registered criterion (docstring, "THE REGISTERED CRITERION") defines S4 as sharing "above the ILS rate (Scally2012 ...)".
  Scally A, Dutheil JY, Hillier LW et al., "Insights into hominid evolution from the gorilla genome sequence", *Nature* 483:169-175,
  epub 2012-03-07 (PMC3303130), section "Incomplete lineage sorting and selection", first paragraph (XML `P17`), verbatim:
  - "Across the genome we find 30% of bases exhibiting ILS, with no significant difference between the number sorting as
    ((H,G),C) and ((C,G),H)."
  - "However, the fraction of ILS varies with respect to genomic position (Fig. 2a) by more than expected under a model of
    genome-wide neutral evolution (Fig. SF5.1)."
  - Fig. 2a caption: "Each vertical blue line represents the fraction of ILS between human, chimpanzee and gorilla estimated in a
    1 Mbp region."
  - Same paragraph: "the suppression of ILS extends out to several hundred kbp from coding genes, evident even in raw site
    patterns before any model inference" (the "This variation reflects local differences in the ancestral effective population
    size Ne" sentence between them is already filed in `quotes-literature.md`, Scally2012; the three above are not).
- Match. The first sentence is the S4-A result (no asymmetry: `CRITIC` from 30 kb up on F2). The second, at the 1-Mbp scale of
  Fig. 2a, is the S4-R result (the rate varies more than a constant-Ne neutral model allows: `MARGINAL-OUT` at exactly 1000 kb).
  The audit's null added linked selection at an UNSOURCED sd(B), and the data exceed it at the scale where the cited source says
  neutral constant-Ne models fail.
- What this means. The one cell that lifts the aggregate is not evidence of unknown direction. It is the audit's null failing to
  carry a variance that the criterion's own source documented in 2012. The credit it gives Day's column (line 193-195, "the
  audit's own ILS null ... does not contain the data") is credit for a mis-specified null, not for any Day-side reading.
- Limits, stated plainly. Scally's statistic is a CoalHMM ILS fraction, not phi_R on site patterns; I did not read Fig. SF5.1,
  so Scally's neutral comparison model is not checked against the audit's grid. The match is qualitative (both halves, same
  scale), not a number.
- Fix: cite the two `P17` sentences and the Fig. 2a caption in section 6 and in the critics' bullet, labelled "fidelity, the
  cited source"; at integration add them to `quotes-literature.md` (Scally2012) with locator and date. Reword section 6's
  last sentence: the registration does not score the reading, but the cited source reports it. No class changes.

**2. MAJOR: no simulated mechanism on Day's side, and no simulated non-tree mechanism, can produce the governing cell. The
write-up states the pattern in words only and does not say that this rules out every candidate the run contains.**
- Where: section 6 lines 171-175; headline; section 4 ("No S4 outcome observed here tests the mechanism Day describes").
- Recomputed from `planted.*` and `cells["F2|1000"].sims`, post hoc. Take each planted non-tree scenario's slope on CENTRAL,
  r = (phi_R increment) / (phi_A increment) at 1 Mb: T1 1.47, T2 2.18, T3 1.95, T4 5.45, T6 2.07. Add to each of the 48 corners
  just enough of that scenario to close the corner's phi_R gap to the data (15.925). The phi_A this implies is then at least
  8.49 (T1), 6.58 (T2), 7.08 (T3), 3.99 (T4) and 6.82 (T6). The data's phi_A is 2.654, and 2.654 + 2 SE = 3.174. So **0 of 48
  corners** is within 2 data SE of the data's phi_A under any of the five scenarios. The same holds at 300 kb (minimum implied
  phi_A 3.24 against 2.514) and on F3 at 1 Mb (3.69 against 3.211).
- Q168 (Day's mechanism): Q1 and Q2 move phi_R at 1 Mb to 3.455 and 3.345 against central 3.334 (+3.6% and +0.3%). The Day-side
  steelman makes the same Q168 point.
- So the exceedance is explained by none of the processes the run simulated on either side. What remains is a larger
  regional ILS-rate variance than the null carries, which is finding 1's reading. That is a statement about the audit's null,
  not about non-tree sharing.
- Caveat: increments are assumed additive and transferable from CENTRAL to every corner. That is a simplification, so the
  result is descriptive, not a class.
- Fix: add the slope check to section 6 as post hoc (five slopes, implied minima, 0/48). Add one headline clause: "no simulated
  non-tree or Q168 scenario produces this cell without a phi_A the data rule out (post hoc)".

**3. MAJOR: the headline's power limit ("detects non-tree two-lineage blocks only when they cover about half the genome") is
a statement about the registered class rule. The write-up uses it as if it were a bound on what the data allow. Under the
run's own numbers the data leave far less room.**
- Where: headline lines 12-14; power line, line 149 ("A `CRITIC` on S4 therefore excludes only non-tree sharing on the scale of
  half the genome"); section 4. Correctness MINOR 4 asked for the "relative to CENTRAL" label; this finding measures against
  every corner.
- Recomputed, post hoc, S4-A on F2. Add each planted phi_A increment (over CENTRAL) to the **lowest** FULL edge N_lo, the most
  generous baseline the null allows, and compare with data + 2 SE:

  | W (kb) | data + 2 SE | N_lo + T1 | N_lo + T2 | N_lo + T6 | N_lo + T3 |
  |---|---|---|---|---|---|
  | 30 | 1.848 | 1.86 | 1.90 | 2.01 | 1.71 |
  | 100 | 2.226 | 2.33 | 2.48 | 2.85 | 1.96 |
  | 300 | 2.514 | 2.82 | 3.64 | 4.39 | 2.33 |
  | 1000 | 3.174 | 3.22 | 4.97 | 6.11 | 2.71 |

  At point values (v_c + increment), T1, T2 and T6 exceed data + 2 SE for **all 48 corners at every W from 10 to 1000 kb**. T3
  is compatible with 3, 6, 3 and 7 of the 48 corners at 30, 100, 300 and 1000 kb (3, 6, 6 and 14 with the corners' own 2 SE).
  With multiplicative rather than additive increments at 1 Mb, T1 fits 1 corner of 48 and T3 fits 8.
- Reading. T2 (2% of the genome in 300-kb non-tree blocks) and T6 (10% at half strength) are excluded against every corner at
  every W from 30 kb. T1 (2% in 100-kb blocks) is at the edge, with small margins at 30 kb and 1 Mb. Only T3 (0.5%, about 17
  blocks) is not excluded. "Open" shrinks from half the genome to a few per cent. That is the critic-side reading the
  registration's power line was written to measure, and the write-up leaves it out.
- Caveats, against my own side. Additivity is assumed. The null over-predicts short-scale clustering (W3: data below every
  corner at 10 kb). If the true baseline sits below N_lo at larger W too, there is more room than the table shows.
- Fix: keep the registered sentence ("the class rule detects only T4/T5"). Add beside it, post hoc: "the data's phi_A leaves no
  room for T2- or T6-scale non-tree sharing against any corner, little for T1, and does not exclude T3 (additive increments)".
  Put the same two clauses in the headline in place of "only when they cover about half the genome".

**4. MINOR: the critic-side predictions are the audit's as well, but the write-up says so only for Day's. The critic-leg miss
on P3 is missing from section 8 altogether.**
- Where: lines 113-114 ("The 'Day side' predictions are the audit's steelman ... not scored against him"); section 8, "Both"
  line 217 (Day legs only); section 8 critics' column (P3 critic miss absent).
- The registration labels the Day legs "the audit's steelman; Day has not predicted it" and leaves the critic legs unattributed.
  No critic statement on incongruence or ILS is on file: a grep of `quotes-critics.md` for ILS, incomplete lineage, incongru and
  gorilla returns nothing. The critic legs of P1 and P3 are therefore the audit's predictions for the critics, just as the Day
  legs are its predictions for Day.
- This cuts both ways, and I record both. (a) The P1 and P3 critic-leg misses are not errors of any critic. (b) The critic-leg
  P3 miss, at the governing cell, is a registered miss on the critics' side of the table. Section 8 reports it nowhere, while
  the critic P2 hit is reported in the critics' column.
- Fix: in section 3 after line 114, add the matching sentence for the critic legs. In section 8 "Both", add "the audit's
  critic-side legs of P1 (by 2.3%, on the low side) and P3 (at 1000 kb) missed; no critic has predicted anything about S4".

**5. MINOR: two Day-column bullets lean on nulls that the cited source rules out, and they do not say so.**
- Where: lines 193-197 ("under the narrowest band (U) the class is DAY"; "without them the edge falls from 13.77 to 5.01").
- Band U (and N) has no linked selection. The registration says the "ILS rate" S4 cites "is the observed one, which contains it",
  quoting Scally's "rarer around coding genes"; finding 1's `P17` adds "the suppression of ILS extends out to several hundred kbp".
  So "without them" is not a neutral default. sd(B) = 0 is the one value of that UNSOURCED setting the source excludes; only the
  size of the effect is unsourced. The same holds, less firmly, for RHET = 0 (uniform recombination).
- Fix: in the U bullet add "(a null without linked selection, which the cited source rules out)". In the edge bullet add "the
  settings' magnitudes are unsourced; their absence is contrary to Scally2012".

**6. MINOR: the headline gives the governing cell's exceedance of the upper edge but not its distance from the registered DAY
line.**
- Where: headline lines 9-11; section 8 Day bullet line 193.
- The registered criterion scores DAY "if met by > 3x the relevant neutral upper bound". Recomputed: F2 phi_R at 1000 kb is 15.925
  against 3 N_hi = 41.31, so **0.386** of the DAY line. At 300 kb it is 0.330 (10.372 / 31.42); F3 at 1 Mb is 0.439 (14.858 / 33.87).
  The data would need 2.6 times their value to reach DAY on the governing filter.
- S4-R6 requires margins in the same sentence as the misses. The same standard should apply to how far the one exceedance is
  from the class that would have mattered.
- Fix: one clause in the headline: "at 0.39 of the registered DAY threshold (3 N_hi = 41.3)".

**7. MINOR: section 4 ("Severity, as registered") leaves out the registration's own scoping: S4-R lies outside both sides'
reachability bands and outside the severity statement.**
- Where: section 4, lines 152-157; headline.
- Registration, verbatim: "Day's band (DAY on S4-A or S4-M)"; "Critics' band (CRITIC on S4-A, S4-M)"; "A DAY on S4-A or S4-M is
  severe"; "A CRITIC on S4-R is expected to be non-discriminating (P3)". S4-R is in the aggregate rule, but the registration's
  design text assigns it to neither side's band. The one cell that makes the aggregate `S4-MARGINAL` sits on the one reading the
  registration never described as evidence for either side.
- Fix: one sentence in section 4: "the governing cell is on S4-R, which the registration's reachability and severity text assign
  to neither side". No class changes; the aggregate rule is registered and binds.

**8. NOTE: the critics' side does not need section 5's width argument.** Findings 1-3 carry the critic reading of the governing
cell without it. The critics' side has no stake in extending `NON-DISCRIMINATING` to `MARGINAL-OUT`, and S4-R3's refusal costs
it nothing. If the lead re-rules section 5's framing, no critic-side point is lost.

**9. NOTE: the registration's HAND named the S4-R channel before the run but overstated its size. That supports finding 1's
reading as pre-registered in kind, not in magnitude.**
- HAND (docstring): "S4-R adds regional ILS-rate variance under BGS: at 1 Mb, n ~ 1,150, sd(ln q) up to ~0.33, excess up to ~50".
  Recomputed: at the data's N (1,512) and q (0.310), sd(ln q) 0.33 would give an excess of about 74.
- The simulated BGS added only about 3.6-3.8 to the 1-Mb edges: 5.01 to 8.61 (RHET 0) and 9.98 to 13.77 (RHET 1). The data imply
  a regional sd(ln q) of about 0.10-0.15 (excess over the no-BGS corners, or over 1), well under HAND's 0.33.
- So the reading in section 6 is not an after-the-fact rescue; the registration expected this channel. But HAND's magnitude is
  an audit slip, not support. Fix: one line among the audit's slips (section 8, "Both").

## What the evidence costs the critics (stated as plainly as the credit)

- **The exceedance is not noise.** Against the edge corner `c_35k_55k_r1.0e-08_h1_bgs2000k` (point 11.721, SE 1.024), F2 phi_R at
  1 Mb is 2.55 combined SE above (data SE 1.290). On F3 it is 3.93 combined SE at 1 Mb and 3.46 at 300 kb, where F3 is already
  `MARGINAL-OUT`. The critics cannot wave the cell away as sampling error.
- **"Linked selection beyond sd(B) 0.32" alone barely fits, as modelled.** Post hoc, scaling each matched pair's BGS increment
  (ell 2 Mb against no BGS) as SD squared, closing the 1-Mb gap needs a factor SD of 0.52-1.31 (median 0.90). For B in [0, 1] with
  mean 0.78, the factor B / mean(B) can have an SD of at most sqrt(0.78 x 0.22) / 0.78 = 0.53. Only 1 of the 16 matched pairs fits
  under that ceiling: the edge corner's own (0.52); the next needs 0.66. Section 6's named mechanism therefore needs help: larger recombination heterogeneity, other
  regional ancestral-Ne variation, or residual alignment error (F0 phi_R at 1 Mb is 54.8, so alignment can inflate this
  statistic strongly, and F2 is filtered, not alignment-free). Scally establishes that the excess exists, not what it is made of
  in this statistic. The critic reading is "a documented excess of open composition", not "BGS at a larger sd".
- **The critic legs missed twice, and the one hit is empty.** P1 (`BELOW-NEAR` at 10 kb) and P3 (`MARGINAL-OUT` at 1 Mb) missed.
  P2's hit sits on infinitely wide bands and could not have failed.
- **The null misfits at short scale too** (W3, `BELOW-NEAR` at 10 kb). An imperfect null weakens finding 3's bound as much as it
  weakens any Day reading.
- **Nothing here gives the critics an item.** `S4-MARGINAL` licenses none, and S4 tests no statement of Day's. The critics cannot
  use S4 against sigillation as Q168 states it: no Q1 or Q2 class moved anywhere.

## Verdict moves

I agree with the proposal: no value moves, no defeater either way, FM10 internal `pending` (D-09), external `contested`, FM3
untouched, no `verdict_scope` move. Findings 1-3 change how the one `MARGINAL-OUT` should be *read*, as the audit's null missing
a variance the cited source reports. They cannot move anything: the registration's `S4-MARGINAL` row licenses nothing, finding 1
is qualitative, and findings 2-3 are post hoc. A critic-side descriptive sentence in the claim paragraph (not an argument-map item)
would be proportionate: "S4-R exceeds the audit's null at 1 Mb without asymmetry, as Scally 2012 reports for the ILS fraction".

## Counts

BLOCKER 0, MAJOR 3, MINOR 4, NOTE 2. No wrong printed number found beyond those the correctness review lists. Findings 2, 3, 9
and the cost section use post hoc computations from `fmnull_s4_post.json` only. Finding 1 rests on the local Scally2012 text
(sha256 above), which should be re-checked against the PMC copy when the quotes are filed.
