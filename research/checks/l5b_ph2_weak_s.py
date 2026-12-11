"""L5b -- PH-2: Day's zero at weak s.  Which expected count is right for L5's low-s band, L5's formula (~0) or
L5-C1a's two-point bracket (D2 Z50 v62 1.4 to 25, B10 blog 113 to 1,923 at hard s = 1e-3), and what does Day's zero
then mean?  (claim C, readings R-a and R-b of its Readings table; C1a descriptive only)

THROWAWAY research check.  PRE-REGISTRATION: this docstring was committed with the script, alone, before the main run.
Brief: research/checks/briefs/L5b-PH2-design.md (lead, 2026-12-11, ca9c98a; ROADMAP B71).  Source of the question:
research/checks/results/R4-L5-C1a.md PH-2 (post hoc arithmetic, outside the licences of L5 and L5-C1a).
Parents: L5 (l5_adna_power.py, registration 0e6da82), L5-C1a (l5_c1a_randsnp.py, registration 1c6e983).  Both are
imported unchanged, never edited.  Their committed raw outputs are read, never rewritten:
results/raw/l5c1a/c1a_*.json (inputs of stage 1) and results/raw/l5/l5_neutral_*.json (validation V-neutral).

THIS IS PURE ARITHMETIC PLUS ONE REDUCED-SIZE LOCAL SIMULATION.  No host run.  One local process, < 500 MB, < 1 min:
    research/.venv/bin/python -I research/checks/l5b_ph2_weak_s.py localsmoke          # synthetic inputs; timing only
    research/.venv/bin/python -I research/checks/l5b_ph2_weak_s.py gate                # validations; must PASS
    research/.venv/bin/python -I research/checks/l5b_ph2_weak_s.py main research/checks/results/raw/l5b_ph2 \
        > research/checks/results/raw/l5b_ph2_main.out
    research/.venv/bin/python -I research/checks/l5b_ph2_weak_s.py analyse research/checks/results/raw/l5b_ph2 \
        > research/checks/results/raw/l5b_ph2_analysis.txt
    `hostsmoke` is not used (stage 1 needs no host); it prints why and exits 2.  Stage 2 (section 6) is a separate
    registration, written only if stage 1 leaves an s unsettled.

------------------------------------------------------------------------------------------------------------------------
1. TARGET CLAIMS AND QUOTES (docs/research/sources/quotes-day.md)
  Q53 (Z23046531 p.6, 2026-09-29): "Across 1.14 million autosomal loci and 7,000 years of European prehistory, zero
      alleles moved from below 50% starting frequency to regional fixation, and zero moved from below 10% to fixation,
      in either run."  (Z50, Z10; v62 and v66.)
  Q55 (blog 2026-01-14, para 5): "The observed fixation count was zero. Not a single allele in 1.2 million crossed from
      rare (<10% frequency) to fixed (>90% frequency) in seven thousand years."  (B10.)
  Q44 (blog 2026-01-19, para 5): "... s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per
      fixation" (Day's only beneficial s; reading R-a of claim C).
  Claim C (docs/research/claims/C-adna-zero-fixations.md), external `contested`, reading-dependent.  Readings table:
      R-a (s = 1e-3, Q44): `contradicted` (scoped); R-b (any s <= 1e-2): `contradicted` (scoped); R-c (s unstated, sets
      the field): `contested`; R-d (s >= 0.05, extended): `supported` (scoped); R-e: internal non-sequitur.
  PH-2 (R4-L5-C1a.md): "At hard s = 0.001 the bracket gives D2 Z50 v62 expected counts of 1.428 (const1e4), 3.148
      (Gravel), 1.663 (Gazave) and 24.71 (Nelson) at F_DAY ... Under L5's formula they are 0."  "Under the
      Day-favourable bracket, at Day's own Q44 value s = 1e-3, Day's zero-reported Z50 would carry about 1.4 to 25
      expected events."  If those counts are right, rows R-a and R-b of claim C lose their warrant.

2. WHY THE TWO NUMBERS DIFFER (worked out from the two scripts before this one; stage D measures it)
  Same everything except one function.  In each L5-C1a task the formula figure (L5's `sums`, and C1a's D2_iw) and the
  bracket figure (C1a's D2_tp) are computed on the SAME kept sweeps (focal paths from one forward pass), the SAME
  linked SNPs (C1a's draws of r, p, beta, a), the SAME panel weights (D2), demography, call depths and sampling.
  Model, panel, demography and sweep mode do not differ between the two numbers; demography and mode only scale both
  (F_DAY / n_wc is 8 for const1e4 hard s = 1e-3, 61 for Nelson).  The ONLY difference is the law of a linked SNP's
  population frequency at the three dates k in {7,500 BP, 6,500 BP, present}, with c_k = x_k beta + (1 - x_k) p
  (founder-linked frequency) and E_k = 1 - exp(-r I_k):
     formula:   f_k = (1 - E_k) c_k + E_k p                 (every SNP at the mean; no jumps)
     two-point: four regimes with probabilities E7, E6 - E7, E0 - E6, 1 - E0 and frequencies
                (p, p, p), (c7, p, p), (c7, c6, p), (c7, c6, c0).
  In regimes 2 and 3 the WHOLE population's SNP frequency moves from c_k to p between two sampling dates, a change
  of x_k |beta - p| (up to ~1), while the focal allele moves by at most |x0 - x_k|.  At hard s <= 3e-3 every kept
  sweep has x0 >= 0.8 and moves little in 300 generations (L5: no window completion at s <= 0.02 began below 50% at
  7,500 BP), so c_k sits near beta.  A SNP with p >= 0.9 whose founder lacks it (beta = 0, probability 1 - p) then
  shows (1 - x_k) p <= 0.2 at 7,500 BP and p at present: a B10 event; with p ~ 1 also a Z50 event.  Under the formula
  the same SNP moves only by the mean of that jump.  So the bracket's weak-s events are expected to come from regimes
  2 and 3 (prediction A1, measured in stage D).  L5-C1a s6 already said the bracket is "a Day-favourable bracket, not
  a proven bound" for joint statistics; PH-2 then read its figures as bearing on L5.
  What a two-locus Wright-Fisher population allows (the model both laws approximate; L5's sweep engine is its focal
  marginal): gametes are drawn i.i.d. from a pool after selection and recombination.  For a neutral SNP linked to a
  focal allele at frequency x (SNP frequency y1 on focal chromosomes, y0 on the others, f = x y1 + (1 - x) y0),
  recombination conserves f within the selected parents, so the pool frequency is f + (sel(x) - x)(y1 - y0) and
     E[f' | past] - f = (sel(x) - x)(y1 - y0),    |sel(x) - x| = x (1 - x)(s/2) / (1 + s x) <= s/8   (additive)
  and f' is the mean of 2N' i.i.d. Bernoulli draws: sub-Gaussian with variance proxy 1/(4 * 2N').  This holds for
  every hitchhiking law and every initial share; it needs no assumption about the heavy-tailed share that separates
  the formula from the bracket (L5 post hoc V3).  It does assume each SNP is linked to one sweep at a time (the
  independence both L5 and L5-C1a assume; see section 5, "overlap").

3. THE OBJECT: TRAJECTORY BOUND TB (an upper bound on the true expected count; Day-favourable by construction)
  For one linked SNP, one allele A, one Neolithic date tau in {7,500 BP, 6,500 BP}, T_tau generations from tau to the
  present (gy 25: 300 and 260; gy 20: 375 and 325):
     delta_tau = T_tau * s * mu    (mu = 1/8 additive, the model's dominance; mu = 1/4 any dominance, sensitivity (h))
     V_tau     = sum over the T_tau sampling steps of 1 / (4 * 2N_t)   (two_n_europe of the cell's demography)
     P(f0 >= u + delta_tau + z | f_tau = u) <= exp(-z^2 / (2 V_tau))     (Azuma-Hoeffding, z >= 0)
  Day's sampling (l5.event_probs, exact binomial here instead of its 32-draw Monte Carlo): Neolithic tail N(u) =
  P(pooled Neolithic sample frequency < 0.5) [Z50] or < 0.1 [B10], decreasing in u, applied at the smaller of the two
  dates' frequencies; modern part M(b) = b^(2m) [Z50, monomorphic] or P(sample > 90%) [B10], increasing in b.
     g_tau(u) = min over z of [ M(min(1, u + delta_tau + z)) + exp(-z^2 / (2 V_tau)) ]
     tb = 2 alleles x sum over tau of sup_u N(u) g_tau(u), averaged over Day's call-count draws (L5's `ok` filter)
  Grids: u in 1,001 points, z in 201 points; the sup on [u_i, u_i+1] uses N(u_i) g(u_i+1) (rigorous); M is read at the
  grid point at or above its argument (rigorous).  tb is the same for every SNP; it depends on (s, demography, gy,
  design, statistic).
  Cell totals use L5-C1a's own accounting (same sweeps, same SNP count, same F_DAY / n_wc scaling as both figures):
     TB_cell = (F_DAY / n_wc) * [ comp_hh_snps * sc_dn * w_max + n_kept * c2 * 0.5 ] * tb,   w_max = c2 * 0.5 / cR
  (w_max bounds the D2 weight c2 2a(1-a) / cR of each hitchhiker; c2 * 0.5 bounds each focal site's inclusion.)
  Rule C on the bound: S*_TB = the candidate in {Z50 v62, Z50 v66, B10 blog} with the largest TB_cell.  P(0) >=
  exp(-TB_cell) for every hitchhiking law in the model.  Also printed, per cell and candidate: the bracket figure E_tp
  (C1a D2_tp), L5's formula figure E_L5 (C1a `sums`, which reproduce L5), the focal parts of both, TB_R and R_tp (C1a's
  random panel, for the descriptive C1a row), and the ratio E_tp / TB_cell.
  Per-cell labels for a figure E:  EXCLUDED if E > TB_cell (impossible in the model);  ALLOWED otherwise.

  Stage D (mechanism, reduced size, local).  Cells const1e4 gy 25 x {hard, standing} x {1e-3, 3e-3}.  L5-C1a's own
  run_pass_c and a line-for-line copy of its comp_events that also splits the D2_tp and R_tp sums by regime (1-4)
  and focal; the copy consumes the random stream exactly as the original (validation V-copy).  Sizes D_SIZES below.
  Printed: n_kept, n_wc, the D2_tp hitchhiker sum for each candidate, its regime shares, and the event-weighted mean
  frequency jump x_k |beta - p| in regimes 2-3.  Its absolute figures are at reduced size and are descriptive.

4. PREDICTIONS (each can fail; written before any stage-1 or stage-D number on real inputs was computed; section 7)
  Day side (steelman of PH-2): the bracket's counts are of the right order.  TB does not exclude PH-2's figures (Z50
    v62 bracket <= TB_cell in at least 3 of the 4 hard main cells at s = 1e-3), and the band at s = 1e-3 is not CRITIC.
    Reachability: produced if TB_S* > 1 in any main cell at s = 1e-3, i.e. tb >~ 1e-8 per weighted link at ~1e8
    weighted links (the order of F_DAY / n_wc x comp_hh_snps x w_max in the hard cells); localsmoke (synthetic
    samples, V = 0.004): nn = 200, 2m = 900 gives tb 4.2e-8 at delta = 0.075 (x 1e8 = 4.2) and 0.34 at delta = 0.4.
    Stage 2's DAY band is reachable wherever stage 1 is not CRITIC (positive controls, s6).
  Critic side (C5 "zero is the expectation"; L5's band): CRITIC at every s <= 1e-2, not SENSITIVE, and every bracket
    figure EXCLUDED.  Reachability: produced if TB_S* <= 1 in every main cell; localsmoke: nn = 600, 2m = 1,300 gives
    tb 4.8e-11 at delta = 0.03 (x 1e8 = 0.005); nn = 200 gives 1.1e-9 (x 1e8 = 0.11).
  Audit (numeric):
    A1  Stage D: regimes 2 + 3 carry >= 90% of the D2_tp hitchhiker sum for Z50 v62 and for B10 blog in every D cell
        whose sum is > 0 (cells with sum 0 unscored).
    A2  Base band at s = 1e-3 and at s = 3e-3: CRITIC.
    A3  At s = 1e-3 the band is SENSITIVE, through Z50 v66 under sensitivity (h) or gy 20 (v66 has ~165 Neolithic
        chromosomes per site, the fattest tails).
    A4  Base band at s = 1e-2: not CRITIC (delta = 0.375 makes the bound loose).
    A5  Every PH-2 figure (Z50 v62, hard, s = 1e-3, four demographies) and every B10 blog bracket figure at s <= 3e-3
        (16 main cells) is EXCLUDED, each by a factor >= 10 (E_tp / TB_cell >= 10).
    A6  S*_TB is Z50 v66 in every main cell at s <= 3e-3.
    A7  Reading Rd-P (population, section 5): TB_P <= 1e-2 in every main cell at s = 1e-3.
    A8  C1a (descriptive): the R_tp bracket figures behind (e)'s UP points (hard, s <= 3e-3, S* candidates) are
        EXCLUDED against TB_R in every main cell, like the D2_tp ones.
  Scoring: A1 per cell, all must hold; A2-A8 as worded; any part missed = miss.

5. BANDS, SENSITIVITIES, READINGS, VERDICT MOVES (stage 1)
  Band per s in {1e-3, 3e-3, 1e-2}, on TB_S* over the 8 main cells (const1e4, Gravel, Gazave, Nelson at gy 25 x
  {hard, standing}); same form for both sides, exhaustive:
     CRITIC        TB_S* <= 1 in all 8 cells    (the zero is uninformative under every hitchhiking law in the model)
     NOT-EXCLUDED  TB_S* >= 3 in all 8 cells    (the bound cannot rule out an informative zero anywhere)
     MIXED         anything else
  Sensitivities, two per side; if any gives a different band label at s, the band is SENSITIVE at s:
     Day-favourable:    (h) mu = 1/4 (any dominance);  (gy20) const1e4 and Gravel replaced by their gy 20 cells.
     Critic-favourable: (w) the mean hitchhiker weight phi (C1a meta; exact for standing mode, approximate for hard)
                        in place of w_max;  (panel) one link per panel SNP: TB_panel = npanel_dn * tb.
  Overlap (reported, both sides; changes no band).  At F_DAY and weak s L5-C1a's accounting implies many kept sweeps
  per locus: k_bar = (F_DAY / n_wc) * sum over kept sweeps of 2 r_max / 36.8 M is not stored, so the proxy
  (F_DAY / n_wc) * comp_hh_snps / npanel_dn is printed (weighted links per panel SNP).  Printed too: k* = the number
  of simultaneous single-sweep pushes (delta multiplied by k) at which TB_S* reaches 1 in the worst main cell.  If
  k_bar >= k*, the write-up records on the Day side that the result holds for independent sweeps only, the same
  scope R-d carries ("assumes independent sweeps").
  Readings of Q53 (rule RD; all plausible readings reported; the two RD tests are NOT ordered here, MA-33 is open):
     Rd-S  "moved ... to regional fixation" as Day's code computed it: the sample statistics Z50 / B10 (Q113-Q115).
           Band as above.
     Rd-P  the allele's European population frequency was < 50% (< 10%) at a Neolithic date and is fixed (> 90%) at
           present: per SNP TB_P = 2 x sum_tau exp(-(0.5 - delta_tau)_+^2 / (2 V_tau)) [Z50-type] and with 0.8 for
           B10-type; cell total as TB_cell; band by the same rule on the larger of the two.
     Rd-F  only selected alleles "moved" (hitchhikers are not "alleles that moved" by selection): focal sites only,
           TB_F = (F_DAY / n_wc) n_kept c2 0.5 tb; the formula and the bracket share the focal part, so PH-2 does not
           arise under Rd-F.  Band by the same rule.
     If the three readings give the same label at s, it applies; if not, each is recorded and the lead rules under
     rule RD (no move here).
  Moves (stage 1 moves NO verdict value, for either side; the same form for both):
     CRITIC (not SENSITIVE) at s = 1e-3 under the applicable reading: row R-a keeps `contradicted` (scoped), with the
       comment "PH-2's bracket count is excluded by the trajectory bound (R4 L5b); assumes independent sweeps, as
       R-d".  CRITIC at all three s: row R-b the same.
     Any other label, or SENSITIVE, at an s in a row's scope: that row keeps its value for now with the comment "not
       settled by the bound at s = ...; stage 2 registered (R4 L5b s6)"; stage 2 decides the row (its moves are
       symmetric: supported / contradicted / contested).
     C external field: no move from this check under any band (R-c governs; this check covers s <= 1e-2, below s*).
     C1a: descriptive only (A8); no move (V-iw failed in L5-C1a and blocks any move).  C1: no move.
     PH-2 itself: if every PH-2 figure is EXCLUDED, the write-up records it under "Both / the audit's own errors"
       (an audit post hoc read a bracket as a count); if any is ALLOWED, PH-2 stands as an open challenge to R-a.
  Validations (stage 1 runs only if all pass; a failure is reported and the band moves nothing):
     V-keys     every C1a / L5 json read has the labels this script assumes (meta s, mode, demog, gy match the file
                name; comp.D2_tp, comp.R_tp, sums keys for the three candidates; n_wc > 0).
     V-rep      the bracket figures recomputed from the json equal PH-2's printed 1.428, 3.148, 1.663, 24.71 within
                0.1% (four-figure print).
     V-MC       an explicit two-class Wright-Fisher simulation (2N = 400, s = 0.05, r = 0.01, T = 40, 40,000
                replicates, SNP starting fully on focal chromosomes at x = u0 in {0.3, 0.5}) never exceeds the drift
                bound: empirical P(f_T >= u0 + delta + z) <= exp(-z^2 / 2V) + 3 SE at z in {0.05, 0.1, 0.15, 0.2}.
     V-neutral  L5's whole-panel neutral expected counts (l5_neutral_<demog>.json, D2, each candidate) are <= npanel
                x tb at delta = 0 for every demography (a quantity the model computed must sit under the bound).
     V-mono     tb is non-decreasing in delta and in V (checked on the grid used).
     V-copy     stage D's comp_events copy gives the same D2_tp and R_tp totals as l5_c1a_randsnp.comp_events on the
                same V and seed (relative 1e-9; summation order differs), one hard and one standing task.
     V-formula  (in analyse) E_L5 <= TB_cell for every cell and candidate (the formula is a law of the model).

6. STAGE 2 (registered here; its code is a separate registration, written only if some s is not CRITIC or is
   SENSITIVE; it is not run by this script)
  Object: the explicit two-locus Wright-Fisher count.  Replay L5-C1a's sweep passes with the same seeds, recording each
  kept sweep's focal count path from 7,500 BP (or entry); simulate each of C1a's linked SNPs through the window
  (recombination at r with the whole population, then binomial sampling within the two classes given the realized
  focal counts), from two initial laws at 7,500 BP: F (formula mean) and TP (two-point); Day's sampling by event_probs.
  Positive controls hard s = 0.05 and 0.1 const1e4 (V-pos: E_F >= 3 on S* in both, else not validated).  Validation:
  E_F and E_TP <= TB_cell in every cell.  Bands per unsettled s, same form: DAY if E_F >= 3 in all 8 main cells;
  CRITIC if E_TP <= 1 in all 8; MIXED otherwise; CONFLICT if both (no move).  Moves: row R-a (s = 1e-3) takes
  `supported` (scoped) under DAY, `contradicted` (scoped) under CRITIC, `contested` (scoped) under MIXED; row R-b
  takes the label shared by all three s, else `contested` (scoped).  The field is re-derived from the rows by the
  lead under rule RD; this check proposes no field value.  Sensitivities (h) and (gy20) for both bands.

7. SEEDS, OUTPUTS, RESOURCES, DISCLOSURES
  Seeds: call-count draws SeedSequence([ROOT_SEED, TAG, 61, design index]), N_CALL = 20,000 per design; V-MC
  [.., 79, 0]; stage D forward pass [.., 71, cell index, 0], comparator draws [.., 72, cell index, 0]; localsmoke
  [.., 78, ..].
  Outputs: <outdir>/l5b_ph2_main.json (all numbers), main stdout (tables), analyse stdout (bands, readings, scores,
  proposed moves).  Raw paths: research/checks/results/raw/l5b_ph2/, l5b_ph2_main.out, l5b_ph2_analysis.txt.
  Resources (measured on the workstation, 2026-12-11, before this commit): localsmoke 9.0 s, peak RSS 161 MB (real
  call-count tables and one synthetic tb per design 0.5 s; V-keys structure on 36 C1a and 6 L5 jsons; stage D and
  V-copy at tiny sizes 5.3 s and 2.3 s, V-copy ok; V-MC 0.8 s).  Stage D forward passes alone at D_SIZES (timing
  and n_kept only, seed key 78, not the registered seeds): hard 1e-3 6.6 s (n_kept 337), hard 3e-3 3.1 s (633),
  standing 1e-3 0.5 s (467), standing 3e-3 0.5 s (960); RSS 103 MB.  Code-path dry run: gate, main and analyse
  were run once on the real inputs with stdout and every output discarded (exit status, wall and peak RSS only; no
  number was seen; the scratch directory was deleted): gate 12.0 s, 205 MB, exit 0; main 20.5 s, 199 MB, exit 0;
  analyse 0.6 s, exit 0.  The seeds are fixed, so the registered run recomputes the same numbers.  No host.
  Disclosed: before writing this docstring the designer read, from the committed L5-C1a jsons of the 24 weak cells
  (s <= 1e-2, gy 25): the bracket figures (D2_tp Z50 v62 and B10 blog), the D2_iw Z50 v62 and L5 `sums` Z50 v62
  figures (0 or < 1e-45), n_wc, n_kept, task walls, and the top-5 sweep shares of D2_tp Z50 v62; also L5's design call
  parameters and the window variance V7 per demography (const1e4 3.75e-3, Gravel 1.94e-3, Gazave 4.18e-3, Nelson
  2.87e-4, const1e4_gy20 4.69e-3, Gravel_gy20 2.43e-3).  The order of tb (about 1e-11 per SNP for v62, about 5e-10
  for v66 at s = 1e-3, by hand) was estimated by hand before A2-A7 were written, so A2-A7 are not blind.  No TB
  value on real inputs and no stage-D number was computed before this commit; localsmoke uses synthetic samples and
  synthetic (delta, V) and prints only those, timings and pass/fail of V-keys, V-copy and V-MC.
  Not reached (both sides): sweep overlap at F = 15,556 (section 5); admixture and migration (Day: admixture makes his
  count conservative; real Holocene admixture can move frequencies by large amounts, a route to events this model
  does not have); genotype error; capture heterogeneity; the mainstream s mapping.
"""
import os
import sys
import json
import time
import math

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from scipy.stats import binom
import l5_adna_power as l5
import l5_c1a_randsnp as c1a
from l5_adna_power import ROOT_SEED, TAG, F_DAY, NPANEL, MAP_M, DEMOGS, DESIGNS, times, two_n_europe, design_params

# label assertions (FMnull lesson: never assume another check's keys)
assert l5.S_GRID[:3] == [1e-3, 3e-3, 1e-2] and l5.MODES == ["hard", "standing"]
assert [d[0] for d in DEMOGS] == ["const1e4", "Gravel", "Gazave", "Nelson", "const1e4_gy20", "Gravel_gy20"]
assert list(DESIGNS) == ["v62", "v66", "blog"] and l5.R_MC == 32 and l5.X0_KEEP == 0.8
assert c1a.SSTAR_CANDS == [("v62", "Z50"), ("v66", "Z50"), ("blog", "B10")]
assert c1a.EST_TP == ["R_tp", "D2_tp"] and c1a.COLS_C == l5.COLS + ["xS"]
assert c1a.TP_STATS == ["Z50", "Z10", "B10"]

S_WEAK = [1e-3, 3e-3, 1e-2]
MAIN = ["const1e4", "Gravel", "Gazave", "Nelson"]
GY20 = {"const1e4": "const1e4_gy20", "Gravel": "Gravel_gy20"}
ALL_D = MAIN + list(GY20.values())
DEMOG = {d[0]: d for d in DEMOGS}
CANDS = c1a.SSTAR_CANDS
CKEY = ["%s|%s" % c for c in CANDS]
PH2_PRINTED = {"const1e4": 1.428, "Gravel": 3.148, "Gazave": 1.663, "Nelson": 24.71}
MU = {"additive": 1.0 / 8.0, "any_h": 1.0 / 4.0}
N_CALL = 20_000
U = np.linspace(0.0, 1.0, 1001)
ZG = np.linspace(0.0, 1.0, 201)
LO, HI = 1.0, 3.0
C1A_DIR = os.path.join(HERE, "results", "raw", "l5c1a")
L5_DIR = os.path.join(HERE, "results", "raw", "l5")
D_CELLS = [("hard", 1e-3), ("hard", 3e-3), ("standing", 1e-3), ("standing", 3e-3)]
D_SIZES = dict(l5.SMOKE_SIZES, N_TARGET=60, N_MIN=1, B_CAP=2.0e6, MAXPASS=1)
TINY_SIZES = dict(l5.SMOKE_SIZES, N_TARGET=10, N_MIN=1, B_CAP=1.0e5, MAXPASS=1)


# ------------------------------------------------------------------------------------------------ the bound
def call_draws(dn, n=N_CALL, key=61):
    dp = design_params(dn)
    rng = np.random.default_rng(np.random.SeedSequence([ROOT_SEED, TAG, key, list(DESIGNS).index(dn)]))
    m = rng.binomial(dp["nmod"], dp["p_mod"], n)
    c7 = rng.binomial(dp["ph7"], dp["p_ph7"], n)
    d7 = rng.binomial(dp["dip7"], dp["p_dip7"], n) if dp["dip7"] else np.zeros(n, np.int64)
    c6 = rng.binomial(dp["ph6"], dp["p_ph6"], n)
    ok = (c7 + d7 + c6 >= 100) & (m >= 100)
    return dict(nn=np.maximum(c7 + 2 * d7 + c6, 1), mchr=2 * m, ok=ok, npanel=dp["npanel"])


def neo_tab(nn_u, stat):
    """P(pooled Neolithic sample frequency < 0.5 [Z50] or < 0.1 [B10]) at population frequency U; rows nn_u."""
    th = 0.5 if stat == "Z50" else 0.1
    kmax = np.ceil(th * nn_u) - 1
    return binom.cdf(kmax[:, None], nn_u[:, None], U[None, :])


def mod_tab(m_u, stat):
    """modern part at population frequency U: monomorphic [Z50] or sample > 90% [B10]; rows = chromosome counts."""
    if stat == "Z50":
        return np.power(U[None, :], m_u[:, None].astype(float))
    return binom.sf(np.floor(0.9 * m_u)[:, None], m_u[:, None], U[None, :])


def g_tab(Mt, delta, V):
    du = U[1] - U[0]
    out = np.full(Mt.shape, np.inf)
    for z in ZG:
        idx = np.minimum(np.ceil((U + delta + z) / du).astype(int), U.size - 1)
        out = np.minimum(out, Mt[:, idx] + (math.exp(-z * z / (2.0 * V)) if V > 0 else (0.0 if z > 0 else 1.0)))
    return np.minimum(out, 1.0)


class Design:
    """call-count draws and the u-tables of one design for one statistic"""
    def __init__(self, dn, stat, draws=None):
        d = draws or call_draws(dn)
        self.nn_u, self.inv_n = np.unique(d["nn"], return_inverse=True)
        self.m_u, self.inv_m = np.unique(d["mchr"], return_inverse=True)
        self.ok = d["ok"].astype(float)
        self.npanel = d["npanel"]
        self.N = neo_tab(self.nn_u, stat)
        self.M = mod_tab(self.m_u, stat)
        self.pairs, self.pinv = np.unique(np.stack([self.inv_n, self.inv_m]), axis=1, return_inverse=True)
        self.pinv = np.asarray(self.pinv).ravel()

    def sup(self, delta, V):
        G = g_tab(self.M, delta, V)
        a, b = self.N[self.pairs[0]], G[self.pairs[1]]
        v = np.maximum(np.max(a[:, :-1] * b[:, 1:], axis=1), a[:, -1] * b[:, -1])
        return v[self.pinv] * self.ok


def window(dname, s, mu):
    """[(delta_tau, V_tau)] for tau = 7,500 BP and 6,500 BP"""
    name, fn, gy = DEMOG[dname]
    tm = times(gy)
    twoN = two_n_europe(fn, gy, tm["t7"] + 1)
    return [(T * s * mu, float(np.sum(1.0 / (4.0 * twoN[:T])))) for T in (tm["t7"], tm["t6"])]


def tb_snp(des, wins):
    return float(np.mean(2.0 * sum(des.sup(dl, V) for dl, V in wins)))


def tb_pop(wins, rise):
    return float(2.0 * sum(math.exp(-max(rise - dl, 0.0) ** 2 / (2.0 * V)) for dl, V in wins))


# ------------------------------------------------------------------------------------------------ inputs
def c1a_json(dname, mode, s):
    fn = os.path.join(C1A_DIR, "c1a_sweep_%s_%s_s%g.json" % (dname, mode, s))
    with open(fn) as f:
        r = json.load(f)
    m = r["meta"]
    assert m["demog"] == dname.replace("_gy20", "") or m["demog"] == dname, (fn, m["demog"])
    assert m["mode"] == mode and abs(m["s"] - s) < 1e-15 and m["gy"] == DEMOG[dname][2], fn
    assert m["n_wc"] > 0 and m["comp_hh_snps"] >= 0 and m["n_kept"] > 0, fn
    for dn, st in CANDS:
        for e in ("D2_tp", "R_tp", "D2"):
            assert set(r["comp"][e][dn][st]) >= {"E_hh", "E_f"}, (fn, e, dn, st)
        assert set(r["sums"][dn]["D2"][st]) >= {"E_hh", "E_f"}, (fn, dn, st)
    return r


def l5_neutral(dname):
    with open(os.path.join(L5_DIR, "l5_neutral_%s.json" % dname)) as f:
        r = json.load(f)
    assert r["meta"]["demog"] == dname.replace("_gy20", "") or r["meta"]["demog"] == dname
    return {"%s|%s" % (dn, st): float(r["neutral"]["D2"][dn][st]) for dn, st in CANDS}


# ------------------------------------------------------------------------------------------------ stage D
def comp_split(V, mode, ns, cx, rng, max_snps=c1a.CHUNK):
    """l5_c1a_randsnp.comp_events, line for line (same random stream), plus per-regime D2_tp / R_tp sums and the
    event-weighted frequency jump in regimes 2-3.  Returns (totals, regimes, jumps)."""
    CC = c1a.CC
    nsw = V.shape[1]
    g = lambda c: V[CC[c]]
    x7, x6, x0 = g("x7"), g("x6"), g("xE")
    I7, I6, I0 = g("I7"), g("I6"), g("IE")
    aN = np.nan_to_num(g("xA") if mode == "hard" else g("a0"))
    IA = g("IA")
    cR, c2, c3 = cx["cR"], cx["c2"], cx["c3"]
    lam = NPANEL / MAP_M
    rmax = np.minimum(0.5, 8.0 / np.maximum(I0, 1.0))
    nh = rng.poisson(lam * 2 * rmax)
    dps = {dn: design_params(dn) for dn in DESIGNS}
    tot = {(e, dn, k): 0.0 for dn in DESIGNS for k in c1a.TP_STATS for e in c1a.EST_TP}
    reg = {(e, dn, k, i): 0.0 for dn in DESIGNS for k in c1a.TP_STATS for e in c1a.EST_TP for i in range(4)}
    jmp = {(dn, k): [0.0, 0.0] for dn in DESIGNS for k in c1a.TP_STATS}
    bounds, cur, acc = [], 0, 0
    for jsw in range(nsw):
        acc += int(nh[jsw])
        if acc >= max_snps:
            bounds.append((cur, jsw + 1))
            cur, acc = jsw + 1, 0
    if cur < nsw:
        bounds.append((cur, nsw))
    wmax = c2 * 0.5 / cR
    for lo, hi in bounds:
        sid = np.repeat(np.arange(lo, hi), nh[lo:hi])
        if sid.size == 0:
            continue
        r = rng.random(sid.size) * rmax[sid]
        j = c1a.draw_R(cx, sid.size, rng)
        p, ap = cx["ce"][j], cx["ca"][j]
        beta = (rng.random(sid.size) < p).astype(float)
        E7, E6, E0 = (-np.expm1(-r * Ik[sid]) for Ik in (I7, I6, I0))
        c7, c6, c0 = (xk[sid] * beta + (1 - xk[sid]) * p for xk in (x7, x6, x0))
        f7, f6, f0 = (1 - E7) * c7 + E7 * p, (1 - E6) * c6 + E6 * p, (1 - E0) * c0 + E0 * p
        if mode == "hard":
            EA = -np.expm1(-r * IA[sid])
            ah = aN[sid] * ((1 - EA) * beta + EA * ap) + (1 - aN[sid]) * ap
        else:
            ah = ap
        W2 = c2 * 2 * ah * (1 - ah) / cR
        regimes = []
        for pr, a7, a6, a0, jump in ((E7, p, p, p, 0 * p), (E6 - E7, c7, p, p, np.abs(c7 - p)),
                                     (E0 - E6, c7, c6, p, np.abs(c6 - p)), (1 - E0, c7, c6, c0, 0 * p)):
            pr = np.maximum(pr, 0.0)
            ix = np.flatnonzero(pr * c1a.ev_bound(a7, a6, a0) * max(1.0, wmax) >= c1a.PRUNE)
            regimes.append((pr, a7, a6, a0, ix, jump))
        for dn in DESIGNS:
            sc = dps[dn]["npanel"] / NPANEL
            l5.event_probs(f7, f6, f0, dps[dn], rng)          # formula part: consumed to keep the stream identical
            for i, (pr, a7, a6, a0, ix, jump) in enumerate(regimes):
                if ix.size == 0:
                    continue
                evr = l5.event_probs(a7[ix], a6[ix], a0[ix], dps[dn], rng)
                for k in c1a.TP_STATS:
                    vR = float(np.sum(pr[ix] * evr[k] * sc))
                    vD = float(np.sum(pr[ix] * W2[ix] * evr[k] * sc))
                    tot[("R_tp", dn, k)] += vR
                    tot[("D2_tp", dn, k)] += vD
                    reg[("R_tp", dn, k, i)] += vR
                    reg[("D2_tp", dn, k, i)] += vD
                    if i in (1, 2):
                        w = pr[ix] * W2[ix] * evr[k] * sc
                        jmp[(dn, k)][0] += float(np.sum(w * jump[ix]))
                        jmp[(dn, k)][1] += float(np.sum(w))
    return tot, reg, jmp


def d_pass(mode, s, ci, sz, key=71):
    """one forward pass of L5-C1a's run_pass_c at size sz, const1e4 gy 25 (T_hi and batch as sweep_task_c)"""
    d = DEMOG["const1e4"]
    name, fn, gy = d
    tm = times(gy)
    ns = l5.get_ns(gy, sz)
    cx = c1a.get_cx(gy, sz)
    tfix = 4.0 * math.log(max(l5.NE_ANC * s, 2.0)) / s
    T_hi = int(tm["win"] + 3 * tfix)
    if mode == "standing":
        T_hi = min(l5.T_SPLIT_G, T_hi)
        pf = float(np.sum(ns["cw"] * l5.kimura(ns["ce"], s, l5.NE_ANC)))
    else:
        pf = s
    twoN = two_n_europe(fn, gy, max(T_hi, l5.T_SPLIT_G) + 1)
    B = float(np.clip(sz["N_TARGET"] * T_hi / (pf * tm["win"] * 0.8), 1e4, sz["B_CAP"]))
    npg = max(1, int(math.ceil(B / (T_hi + 1))))
    rng = np.random.default_rng(np.random.SeedSequence([ROOT_SEED, TAG, key, ci, 0]))
    r = c1a.run_pass_c(s, mode, twoN, T_hi, npg, gy, ns, rng)
    return r, ns, cx


def stage_d(sz, cells=D_CELLS, key=71):
    out = {}
    for ci, (mode, s) in enumerate(cells):
        t0 = time.time()
        r, ns, cx = d_pass(mode, s, ci, sz, key)
        rng_c = np.random.default_rng(np.random.SeedSequence([ROOT_SEED, TAG, key + 1, ci, 0]))
        tot, reg, jmp = comp_split(r["V"], mode, ns, cx, rng_c)
        row = dict(mode=mode, s=s, n_kept=int(r["V"].shape[1]), n_wc=r["n_wc"], secs=round(time.time() - t0, 2))
        for dn, k in CANDS:
            T = tot[("D2_tp", dn, k)]
            row["%s|%s" % (dn, k)] = dict(
                sum=T, shares=[reg[("D2_tp", dn, k, i)] / T if T > 0 else None for i in range(4)],
                R_sum=tot[("R_tp", dn, k)],
                jump=(jmp[(dn, k)][0] / jmp[(dn, k)][1]) if jmp[(dn, k)][1] > 0 else None)
        out["%s|%g" % (mode, s)] = row
    return out


def v_copy(sz):
    """V-copy: comp_split totals == c1a.comp_events totals, same V and seed (one hard, one standing task)"""
    ok = True
    for ci, (mode, s) in enumerate([("hard", 3e-3), ("standing", 3e-3)]):
        r, ns, cx = d_pass(mode, s, ci, sz, key=78)
        V = r["V"]
        seed = [ROOT_SEED, TAG, 78, 50 + ci, 0]
        hh, foc, *_ = c1a.comp_events(V, mode, ns, cx, np.random.default_rng(np.random.SeedSequence(seed)))
        tot, _, _ = comp_split(V, mode, ns, cx, np.random.default_rng(np.random.SeedSequence(seed)))
        for e in c1a.EST_TP:
            for dn in DESIGNS:
                for k in c1a.TP_STATS:
                    a, b = float(hh[(e, dn, k)].sum()), tot[(e, dn, k)]
                    good = abs(a - b) <= 1e-9 * max(abs(a), 1e-300) or a == b
                    ok &= good
        print("  V-copy %s s=%g: n_kept %d %s" % (mode, s, V.shape[1], "ok" if ok else "MISMATCH"), flush=True)
    return ok


# ------------------------------------------------------------------------------------------------ validations
def v_mc():
    rng = np.random.default_rng(np.random.SeedSequence([ROOT_SEED, TAG, 79, 0]))
    twoN, s, r, T, R = 400, 0.05, 0.01, 40, 40_000
    delta, V = T * s / 8.0, T / (4.0 * twoN)
    ok = True
    for u0 in (0.3, 0.5):
        n1 = np.full(R, int(round(u0 * twoN)))
        k1, k0 = n1.copy(), np.zeros(R, np.int64)                   # SNP on every focal chromosome
        f_start = (k1 + k0) / twoN
        for _ in range(T):
            x = n1 / twoN
            f = (k1 + k0) / twoN
            y1 = np.where(n1 > 0, k1 / np.maximum(n1, 1), 0.0)
            y0 = np.where(n1 < twoN, k0 / np.maximum(twoN - n1, 1), 0.0)
            # selection on the focal; recombination within the selected parents: partner frequency fs
            xs = l5.sel(x, s)
            fs = xs * y1 + (1 - xs) * y0
            yb1, yb0 = (1 - r) * y1 + r * fs, (1 - r) * y0 + r * fs
            n1 = rng.binomial(twoN, xs)
            k1 = rng.binomial(n1, np.clip(yb1, 0, 1))
            k0 = rng.binomial(twoN - n1, np.clip(yb0, 0, 1))
        fT = (k1 + k0) / twoN
        for z in (0.05, 0.1, 0.15, 0.2):
            emp = float(np.mean(fT >= f_start + delta + z))
            bnd = math.exp(-z * z / (2 * V))
            good = emp <= bnd + 3 * math.sqrt(max(emp * (1 - emp), 1e-12) / R)
            ok &= good
            print("  V-MC u0=%.1f z=%.2f: empirical %.4g bound %.4g %s" % (u0, z, emp, bnd, "ok" if good else "FAIL"))
    return ok


def v_mono(des):
    ok = True
    for dl1, dl2, V1, V2 in ((0.01, 0.05, 0.003, 0.003), (0.03, 0.03, 0.002, 0.004)):
        a = tb_snp(des, [(dl1, V1)])
        b = tb_snp(des, [(dl2, V2)])
        ok &= a <= b * (1 + 1e-12) + 1e-300
    return ok


# ------------------------------------------------------------------------------------------------ main
def build_designs():
    out = {}
    for dn, st in CANDS:
        out["%s|%s" % (dn, st)] = Design(dn, st)
    return out


def run_main(outdir):
    t0 = time.time()
    os.makedirs(outdir, exist_ok=True)
    des = build_designs()
    res = dict(meta=dict(N_CALL=N_CALL, U=U.size, Z=ZG.size, F_DAY=F_DAY, ph2_printed=PH2_PRINTED), tb={}, tbP={},
               cells=[], overlap={})
    for dname in ALL_D:
        for s in S_WEAK:
            for mu_n, mu in MU.items():
                wins = window(dname, s, mu)
                for ck, d in des.items():
                    res["tb"]["%s|%g|%s|%s" % (dname, s, mu_n, ck)] = tb_snp(d, wins)
                res["tbP"]["%s|%g|%s|Z50" % (dname, s, mu_n)] = tb_pop(wins, 0.5)
                res["tbP"]["%s|%g|%s|B10" % (dname, s, mu_n)] = tb_pop(wins, 0.8)
    print("tb done %.1fs" % (time.time() - t0), flush=True)
    for dname in ALL_D:
        for mode in l5.MODES:
            for s in S_WEAK:
                r = c1a_json(dname, mode, s)
                m = r["meta"]
                n = m["n_wc"]
                Fn = F_DAY / n
                wmax = m["c2"] * 0.5 / m["cR"]
                foc = Fn * m["n_kept"] * m["c2"] * 0.5
                cell = dict(demog=dname, mode=mode, s=s, n_wc=n, n_kept=m["n_kept"], hh=m["comp_hh_snps"],
                            c2=m["c2"], cR=m["cR"], phi=m["phi"], wmax=wmax, Fn=Fn, cand={})
                for dn, st in CANDS:
                    ck = "%s|%s" % (dn, st)
                    sc = DESIGNS[dn][2] / NPANEL
                    links = Fn * m["comp_hh_snps"] * sc
                    tb = res["tb"]["%s|%g|additive|%s" % (dname, s, ck)]
                    tbh = res["tb"]["%s|%g|any_h|%s" % (dname, s, ck)]
                    tbp = res["tbP"]["%s|%g|additive|%s" % (dname, s, st)]
                    E = lambda e, part=None: Fn * (r["comp"][e][dn][st]["E_hh"] + r["comp"][e][dn][st]["E_f"]) \
                        if part is None else Fn * r["comp"][e][dn][st][part]
                    cell["cand"][ck] = dict(
                        bracket=E("D2_tp"), bracket_f=E("D2_tp", "E_f"), R_tp=E("R_tp"), D2_iw=E("D2"),
                        formula=Fn * (r["sums"][dn]["D2"][st]["E_hh"] + r["sums"][dn]["D2"][st]["E_f"]),
                        formula_f=Fn * r["sums"][dn]["D2"][st]["E_f"],
                        TB=(links * wmax + foc) * tb, TB_h=(links * wmax + foc) * tbh,
                        TB_w=(links * m["phi"] + foc) * tb, TB_panel=DESIGNS[dn][2] * tb,
                        TB_R=(links * 1.0 + Fn * m["n_kept"] * m["cR"]) * tb,
                        TB_P=(links * wmax + foc) * tbp, TB_F=foc * tb, links_per_snp=links / DESIGNS[dn][2])
                res["cells"].append(cell)
    # overlap: k* such that TB_S* reaches 1 in the worst main cell, per s (delta scaled by k)
    for s in S_WEAK:
        worst = max((c for c in res["cells"] if c["demog"] in MAIN and c["s"] == s),
                    key=lambda c: max(v["TB"] for v in c["cand"].values()))
        ck = max(worst["cand"], key=lambda q: worst["cand"][q]["TB"])
        dn = ck.split("|")[0]
        mult = worst["cand"][ck]["TB"] / max(res["tb"]["%s|%g|additive|%s" % (worst["demog"], s, ck)], 1e-300)
        kstar = None
        for k in range(1, 41):
            wins = [(dl * k, V) for dl, V in window(worst["demog"], s, MU["additive"])]
            if mult * tb_snp(des[ck], wins) >= 1.0:
                kstar = k
                break
        res["overlap"]["%g" % s] = dict(cell="%s %s" % (worst["demog"], worst["mode"]), cand=ck, k_star=kstar,
                                        links_per_snp=worst["cand"][ck]["links_per_snp"])
    print("cells done %.1fs" % (time.time() - t0), flush=True)
    res["stageD"] = stage_d(D_SIZES)
    res["meta"]["secs"] = round(time.time() - t0, 1)
    with open(os.path.join(outdir, "l5b_ph2_main.json"), "w") as f:
        json.dump(res, f, indent=1)
    # tables
    print("\n== per cell (F_DAY scaling; bracket = C1a D2_tp; formula = L5 sums; TB = trajectory bound)")
    for c in res["cells"]:
        for ck, v in c["cand"].items():
            print("  %-14s %-8s s=%-6g %-9s bracket %-10.4g formula %-10.3g TB %-10.4g TB_h %-10.4g TB_w %-10.4g "
                  "TB_panel %-10.4g TB_P %-10.3g TB_F %-10.3g R_tp %-10.4g TB_R %-10.4g ratio %-10.4g links/SNP %.3g"
                  % (c["demog"], c["mode"], c["s"], ck, v["bracket"], v["formula"], v["TB"], v["TB_h"], v["TB_w"],
                     v["TB_panel"], v["TB_P"], v["TB_F"], v["R_tp"], v["TB_R"],
                     v["bracket"] / v["TB"] if v["TB"] > 0 else float("inf"), v["links_per_snp"]))
    print("\n== overlap: k* (pushes of delta needed for TB_S* = 1, worst main cell) and weighted links per panel SNP")
    for s, o in res["overlap"].items():
        print("  s=%s %s %s k*=%s links/SNP=%.3g" % (s, o["cell"], o["cand"], o["k_star"], o["links_per_snp"]))
    print("\n== stage D (reduced size, const1e4 gy 25; D2_tp hitchhiker sums by regime 1-4)")
    for key, row in res["stageD"].items():
        for ck in CKEY:
            v = row[ck]
            sh = " ".join("-" if q is None else "%.3f" % q for q in v["shares"])
            print("  %-16s n_kept %-6d n_wc %-5d %-9s sum %-10.4g shares [%s] jump %s"
                  % (key, row["n_kept"], row["n_wc"], ck, v["sum"], sh,
                     "-" if v["jump"] is None else "%.3f" % v["jump"]))
    print("main done %.1fs" % (time.time() - t0))


# ------------------------------------------------------------------------------------------------ analyse
def band_of(vals):
    if all(v <= LO for v in vals):
        return "CRITIC"
    if all(v >= HI for v in vals):
        return "NOT-EXCLUDED"
    return "MIXED"


def analyse(outdir):
    with open(os.path.join(outdir, "l5b_ph2_main.json")) as f:
        res = json.load(f)
    cells = res["cells"]
    get = lambda d, mo, s: next(c for c in cells if c["demog"] == d and c["mode"] == mo and c["s"] == s)
    star = lambda c, fld: max(v[fld] for v in c["cand"].values())
    starP = lambda c: max(v["TB_P"] for v in c["cand"].values())
    starF = lambda c: max(v["TB_F"] for v in c["cand"].values())
    out = {}
    print("== bands per s (8 main cells; rule C on the bound)")
    for s in S_WEAK:
        main = [get(d, mo, s) for d in MAIN for mo in l5.MODES]
        base = band_of([star(c, "TB") for c in main])
        sens = dict(h=band_of([star(c, "TB_h") for c in main]),
                    gy20=band_of([star(get(GY20.get(c["demog"], c["demog"]), c["mode"], s), "TB") for c in main]),
                    w=band_of([star(c, "TB_w") for c in main]),
                    panel=band_of([star(c, "TB_panel") for c in main]))
        sensitive = any(v != base for v in sens.values())
        rdP = band_of([starP(c) for c in main])
        rdF = band_of([starF(c) for c in main])
        sstar = sorted(set(max(c["cand"], key=lambda q: c["cand"][q]["TB"]) for c in main))
        out[s] = dict(base=base, sens=sens, sensitive=sensitive, rdP=rdP, rdF=rdF)
        print("  s=%-6g Rd-S base %-12s sens %s -> %s; Rd-P %s; Rd-F %s; S*_TB %s; max TB_S* %.4g"
              % (s, base, sens, "SENSITIVE" if sensitive else "robust", rdP, rdF, sstar,
                 max(star(c, "TB") for c in main)))
    print("\n== validations in analyse")
    vf = all(v["formula"] <= v["TB"] * (1 + 1e-9) + 1e-300 for c in cells for v in c["cand"].values())
    print("  V-formula (E_L5 <= TB_cell everywhere): %s" % ("PASS" if vf else "FAIL"))
    print("\n== PH-2 and bracket figures against TB (main cells)")
    ph2 = []
    for d in MAIN:
        v = get(d, "hard", 1e-3)["cand"]["v62|Z50"]
        ph2.append(v["bracket"] / v["TB"] if v["TB"] > 0 else float("inf"))
        print("  PH-2 %-9s bracket %.4g TB %.4g -> %s (ratio %.3g)"
              % (d, v["bracket"], v["TB"], "EXCLUDED" if v["bracket"] > v["TB"] else "ALLOWED", ph2[-1]))
    b10 = [get(d, mo, s)["cand"]["blog|B10"] for d in MAIN for mo in l5.MODES for s in S_WEAK[:2]]
    b10r = [v["bracket"] / v["TB"] if v["TB"] > 0 else float("inf") for v in b10]
    print("  B10 blog bracket / TB, 16 main cells at s <= 3e-3: min %.3g max %.3g; excluded %d of 16"
          % (min(b10r), max(b10r), sum(v["bracket"] > v["TB"] for v in b10)))
    Rx = [get(d, "hard", s)["cand"][ck] for d in MAIN for s in S_WEAK[:2] for ck in CKEY]
    print("  C1a (e) R_tp vs TB_R, hard s <= 3e-3: excluded %d of %d" % (sum(v["R_tp"] > v["TB_R"] for v in Rx), len(Rx)))
    print("\n== overlap"); [print("  s=%s %s" % (k, v)) for k, v in res["overlap"].items()]
    print("\n== predictions")
    D = res["stageD"]
    a1 = []
    for key, row in D.items():
        for ck in ("v62|Z50", "blog|B10"):
            v = row[ck]
            if v["sum"] > 0:
                a1.append(v["shares"][1] + v["shares"][2] >= 0.9)
    print("  A1 regimes 2+3 >= 90%% (%d scored): %s" % (len(a1), "hit" if a1 and all(a1) else "miss"))
    print("  A2 base CRITIC at 1e-3 and 3e-3: %s" % ("hit" if out[1e-3]["base"] == out[3e-3]["base"] == "CRITIC" else "miss"))
    a3 = out[1e-3]["sensitive"] and any(out[1e-3]["sens"][k] != out[1e-3]["base"] for k in ("h", "gy20"))
    print("  A3 SENSITIVE at 1e-3 via (h) or (gy20): %s" % ("hit" if a3 else "miss"))
    print("  A4 not CRITIC at 1e-2: %s" % ("hit" if out[1e-2]["base"] != "CRITIC" else "miss"))
    print("  A5 PH-2 and B10 brackets excluded by >= 10x: %s" % ("hit" if min(ph2 + b10r) >= 10 else "miss"))
    a6 = all(max(get(d, mo, s)["cand"], key=lambda q: get(d, mo, s)["cand"][q]["TB"]) == "v66|Z50"
             for d in MAIN for mo in l5.MODES for s in S_WEAK[:2])
    print("  A6 S*_TB = Z50 v66 in every main cell at s <= 3e-3: %s" % ("hit" if a6 else "miss"))
    a7 = all(starP(get(d, mo, 1e-3)) <= 1e-2 for d in MAIN for mo in l5.MODES)
    print("  A7 TB_P <= 1e-2 at s = 1e-3: %s" % ("hit" if a7 else "miss"))
    print("  A8 R_tp excluded in every hard main cell at s <= 3e-3: %s" % ("hit" if all(v["R_tp"] > v["TB_R"] for v in Rx) else "miss"))
    print("  Day-side prediction: %s" % ("hit" if sum(r <= 1 for r in ph2) >= 3 and out[1e-3]["base"] != "CRITIC" else "miss"))
    print("  Critic-side prediction: %s" % ("hit" if all(out[s]["base"] == "CRITIC" and not out[s]["sensitive"]
                                                         for s in S_WEAK) and min(ph2 + b10r) > 1 else "miss"))
    print("\n== proposed moves (section 5; stage 1 moves no value)")
    ok_a = out[1e-3]["base"] == "CRITIC" and not out[1e-3]["sensitive"]
    ok_b = all(out[s]["base"] == "CRITIC" and not out[s]["sensitive"] for s in S_WEAK)
    print("  R-a: %s" % ("keeps `contradicted` (scoped); PH-2 excluded by the bound; assumes independent sweeps"
                         if ok_a else "keeps its value; not settled by the bound; stage 2"))
    print("  R-b: %s" % ("keeps `contradicted` (scoped); as R-a" if ok_b else "keeps its value; not settled at s = %s; stage 2"
                         % [s for s in S_WEAK if not (out[s]["base"] == "CRITIC" and not out[s]["sensitive"])]))
    print("  Readings Rd-S / Rd-P / Rd-F agree at each s: %s" % {s: len({o["base"], o["rdP"], o["rdF"]}) == 1 for s, o in out.items()})
    print("  C external field, C1, C1a: no move.")


# ------------------------------------------------------------------------------------------------ smoke and gate
def localsmoke():
    t0 = time.time()
    print("localsmoke: synthetic samples and synthetic (delta, V); timings; no real-cell value", flush=True)
    rng = np.random.default_rng(np.random.SeedSequence([ROOT_SEED, TAG, 78, 0]))
    for nn, mchr in ((200, 900), (600, 1300)):
        d = dict(nn=np.full(2000, nn), mchr=np.full(2000, mchr), ok=np.ones(2000, bool), npanel=NPANEL)
        des = Design("v62", "Z50", draws=d)
        for dl in (0.03, 0.075, 0.4):
            t = tb_snp(des, [(dl, 0.004)])
            print("  synthetic Z50 nn=%d mchr=%d delta=%.3f V=0.004: tb %.3g; x 1e8 links %.3g" % (nn, mchr, dl, t, t * 1e8))
    print("  synthetic part %.1fs" % (time.time() - t0), flush=True)
    t1 = time.time()
    des = build_designs()
    for ck, d in des.items():
        tb_snp(d, [(0.05, 0.003), (0.04, 0.0026)])
    print("  real call-count tables + one synthetic tb per design: %.1fs (main needs %d such evaluations)"
          % (time.time() - t1, len(ALL_D) * len(S_WEAK) * len(MU) * len(CANDS)), flush=True)
    t2 = time.time()
    n = 0
    for dname in ALL_D:
        for mode in l5.MODES:
            for s in S_WEAK:
                c1a_json(dname, mode, s)
                n += 1
        l5_neutral(dname)
    print("  V-keys structure on %d C1a jsons + %d L5 neutral jsons: ok (%.1fs)" % (n, len(ALL_D), time.time() - t2),
          flush=True)
    t3 = time.time()
    d = stage_d(TINY_SIZES, key=78)
    print("  stage D at tiny sizes: %s (%.1fs)" % ({k: (v["n_kept"], v["secs"]) for k, v in d.items()}, time.time() - t3),
          flush=True)
    t4 = time.time()
    print("  V-copy at tiny sizes: %s (%.1fs)" % (v_copy(TINY_SIZES), time.time() - t4))
    t5 = time.time()
    v_mc()
    print("  V-MC %.1fs" % (time.time() - t5))
    import resource
    print("localsmoke total %.1fs, peak RSS %.0f MB" % (time.time() - t0,
                                                        resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024))


def gate():
    t0 = time.time()
    ok = True
    for dname in ALL_D:
        for mode in l5.MODES:
            for s in S_WEAK:
                c1a_json(dname, mode, s)
    print("V-keys: PASS")
    vr = True
    for dname, val in PH2_PRINTED.items():
        r = c1a_json(dname, "hard", 1e-3)
        c = r["comp"]["D2_tp"]["v62"]["Z50"]
        e = F_DAY * (c["E_hh"] + c["E_f"]) / r["meta"]["n_wc"]
        vr &= abs(e - val) <= 1e-3 * val
        print("  V-rep %s: %.5g vs printed %.4g" % (dname, e, val))
    print("V-rep: %s" % ("PASS" if vr else "FAIL"))
    vm = v_mc()
    print("V-MC: %s" % ("PASS" if vm else "FAIL"))
    des = build_designs()
    vn = True
    for dname in ALL_D:
        neu = l5_neutral(dname)
        wins = window(dname, 1e-3, 0.0)
        for ck, d in des.items():
            bnd = d.npanel * tb_snp(d, wins)
            vn &= neu[ck] <= bnd
            print("  V-neutral %-14s %-9s L5 neutral %.3g <= bound %.3g %s" % (dname, ck, neu[ck], bnd,
                                                                             "ok" if neu[ck] <= bnd else "FAIL"))
    print("V-neutral: %s" % ("PASS" if vn else "FAIL"))
    vo = all(v_mono(d) for d in des.values())
    print("V-mono: %s" % ("PASS" if vo else "FAIL"))
    vc = v_copy(D_SIZES)
    print("V-copy: %s" % ("PASS" if vc else "FAIL"))
    ok = vr and vm and vn and vo and vc
    print("GATE %s (%.1fs)" % ("PASS" if ok else "FAIL", time.time() - t0))
    return ok


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "localsmoke":
        localsmoke()
    elif cmd == "gate":
        sys.exit(0 if gate() else 1)
    elif cmd == "main":
        run_main(sys.argv[2])
    elif cmd == "analyse":
        analyse(sys.argv[2])
    elif cmd == "hostsmoke":
        print("hostsmoke: not used. Stage 1 is pure arithmetic plus a reduced-size local simulation (one local process); "
              "stage 2 is a separate registration (docstring s6).")
        sys.exit(2)
    else:
        print(__doc__.split("------")[0])
        sys.exit(2)
