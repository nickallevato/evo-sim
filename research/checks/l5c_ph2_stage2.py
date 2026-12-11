"""L5c -- PH-2 stage 2: an explicit two-locus forward simulation of Day's zero-reported statistics at weak s, with a
trajectory bound that is valid under the kept-sweep conditioning (replacing L5b's TB, review C-1).

THROWAWAY research check.  PRE-REGISTRATION: this docstring is committed with the script, alone, before any run on
real inputs at real sizes.  Brief: research/checks/briefs/L5c-stage2-design.md (lead, 2026-12-11, 2ab2514; ROADMAP B71).
Parents, imported unchanged and never edited: L5 (l5_adna_power.py, 0e6da82), L5-C1a (l5_c1a_randsnp.py, 1c6e983),
L5b (l5b_ph2_weak_s.py, 7f56d86; its call-count tables, neo/mod tables and g_tab are reused).  Read, never rewritten:
results/raw/l5c1a/c1a_sweep_*.json (meta, comp, sums).  Stage 1 (R4-L5b.md, review #105) was inconclusive: its bound
TB held for one unconditioned linked SNP, while the counts sum over KEPT sweeps (focal x >= 0.8 at present), a
selection positively correlated with large linked moves.  Its stage-2 validation "E <= TB_cell" is dropped.

Stages (the operator runs host stages; this commit launches nothing):
    research/.venv/bin/python -I research/checks/l5c_ph2_stage2.py localsmoke          # workstation, < 1 min, < 500 MB
    research/.venv/bin/python -I research/checks/l5c_ph2_stage2.py hostsmoke W <scratch dir>   # every cell, tiny sizes
    research/.venv/bin/python -I research/checks/l5c_ph2_stage2.py gate W RAM_GB research/checks/results/raw/l5c
    research/.venv/bin/python -I research/checks/l5c_ph2_stage2.py main research/checks/results/raw/l5c
    research/.venv/bin/python -I research/checks/l5c_ph2_stage2.py analyse research/checks/results/raw/l5c
Exact host commands are in section 8.

------------------------------------------------------------------------------------------------------------------------
1. TARGET CLAIMS AND QUOTES (docs/research/sources/quotes-day.md; tags dialectic, as R4-L5)
  Q53 (Z23046531 p.6, 2026-09-29): "Across 1.14 million autosomal loci and 7,000 years of European prehistory, zero
      alleles moved from below 50% starting frequency to regional fixation, and zero moved from below 10% to fixation,
      in either run."  (Z50 on designs v62, v66.)
  Q55 (blog 2026-01-14, para 5): "The observed fixation count was zero. Not a single allele in 1.2 million crossed from
      rare (<10% frequency) to fixed (>90% frequency) in seven thousand years."  (B10, design blog.)
  Q44 (blog 2026-01-19, para 5): "... s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per
      fixation" (Day's only beneficial s; row R-a of claim C).
  Claim C (docs/research/claims/C-adna-zero-fixations.md), external `contested` (R-c governs), reading-dependent.
      R-a (s = 1e-3): `contradicted` (scoped); R-b (any s <= 1e-2): `contradicted` (scoped); both "not settled by stage
      1; stage 2 needed" (R4 L5b, integrated).  R-d (s >= 0.05): `supported` (scoped).
  PH-2 (R4-L5-C1a.md, post hoc; open after R4 L5b): "Under the Day-favourable bracket, at Day's own Q44 value
      s = 1e-3, Day's zero-reported Z50 would carry about 1.4 to 25 expected events" (bracket D2_tp Z50 v62, hard,
      1.428 / 3.148 / 1.663 / 24.71 for const1e4 / Gravel / Gazave / Nelson).

2. THE MODEL AND WHAT IS COUNTED (the counts exactly as L5 / L5-C1a define them)
  Kept sweeps: L5-C1a's own forward passes are REPLAYED with their seeds (SeedSequence([ROOT_SEED, TAG, 1, k, pass]),
  k = the L5 task index, l5.SIZES, the same pass/B schedule), by a line-for-line copy of c1a.run_pass_c that adds
  bookkeeping columns and consumes the random stream identically (V-replay).  The kept set (focal x >= 0.8 at
  present, not fixed before 7,500 BP), n_wc and the scale F_DAY / n_wc are therefore C1a's.  Links: C1a's law
  (comp_events): per kept sweep Poisson(lambda 2 rmax) linked SNPs, rmax = min(0.5, 8 / I0), r ~ U(0, rmax), background
  (p, ap) from R's reference set, founder state beta ~ Bernoulli(p), D2 weight W2 = c2 2ah(1 - ah) / cR, panel scale
  sc = npanel_design / NPANEL.  Cell total of any per-link quantity e:  E = (F_DAY / n_wc) [ sum over kept sweeps and
  links of W2 sc e  +  focal part ], focal part = C1a's own D2_tp E_f (Rd-S) or the realized focal indicator (Rd-P).
  The two-locus Wright-Fisher step (the model both of C1a's laws approximate; V-MC's step in L5b): focal frequency x,
  SNP frequency y1 on focal chromosomes and y0 on the others, f = x y1 + (1 - x) y0.  Selection acts on the focal
  (l5.sel, additive), xs = sel(x); recombination at rate r with a random selected parent, fs = xs y1 + (1 - xs) y0,
  yb1 = (1 - r) y1 + r fs, yb0 = (1 - r) y0 + r fs; then n1' ~ Bin(2N', xs) focal gametes (the REALIZED focal count of
  the replayed sweep), k1' ~ Bin(n1', yb1), k0' ~ Bin(2N' - n1', yb0).  Given the focal path the SNP draws are exact,
  because a neutral SNP does not change the focal's law; so conditioning on a kept path is exact, not approximate.
  Initial SNP state: hard sweeps start from one founder chromosome, y1 = beta, y0 = p (exact).  Standing sweeps start
  at onset at x = ke with y1 = beta with probability exp(-r kI), else p, and y0 = p (the two-point law at onset;
  Day-favourable: it keeps the most extreme linkage; the pre-onset neutral path is not stored by L5).  Before a
  sweep's entry its SNP state is frozen, as L5 / C1a define x7 = x6 = x at entry for late entries.

3. THE OBJECTS (all per cell and candidate S in {Z50 v62, Z50 v66, B10 blog}, Day's sampling by l5.event_probs)
  E_X   explicit count.  Each sampled link is simulated from its sweep's entry to the present on the replayed focal
        path; e = event_probs(f7, f6, f0) (Day's sampling integrated, 32-draw Neolithic Monte Carlo as L5).  This is
        the model's expected count.  Its lower confidence limit is reliable (rare large events can only be missed,
        which lowers it); its upper limit is not (rare trajectories are not seen), so E_X is used for DAY only.
  E_B   path-conditional bound, evaluated on simulated states.  Given the focal path from 6,500 BP (tau) to the
        present (T), exact algebra gives
            f_T - f_tau = (x_T - x_tau)(y1_tau - y0_tau) + M + r sum_t (y0_t - y1_t)(x_T - xs_t),
        M = sum_t [x_T eps1_t + (1 - x_T) eps0_t], eps = the binomial sampling noise of each class given the past and
        the path (conditionally independent, sub-Gaussian with proxies 1/(4 n1'), 1/(4 n0')).  Hence, conditional on
        the path and on the SNP state at tau (D_tau = y1_tau - y0_tau is part of that state; any history before):
            P(f_T >= f_tau + A + z) <= exp(-z^2 / (2 Vc)),   A = (x_T - x_tau) D_tau + r sum_t |x_T - xs_t|,
            Vc = x_T^2 sum_t 1/(4 n1'_t) + (1 - x_T)^2 sum_t 1/(4 n0'_t)   (terms with n0' = 0 vanish: x_T = 1),
        and for the other allele (1 - f) the same with A' = -(x_T - x_tau) D_tau + r sum_t |x_T - xs_t|.  A uses the
        NET focal change times the realized LD at tau (not the path's total variation, not s/8 per generation), so a
        kept path's own rise is inside the bound: this is what TB lacked (review C-1(b)).  Per link and allele, with
        Day's sampling (L5b s3: N decreasing, M increasing, pooled Neolithic tail <= N(f6)):
        e <= E_draws[N(f6) G(f6 + A)],      [POST HOC C-1: wrong as registered; the code now sums both dates, s9]
        G(v) = min_z [M(min(1, v + z)) + exp(-z^2 / 2Vc)] (both alleles summed; grid-rigorous rounding: N at the grid
        point below f6, G at the grid point at or above f6 + A, Vc rounded up on VG).  E_B = this bound averaged over
        the simulated tau-states (realized f6 from the explicit simulation).  It is an upper bound on the expected
        count in expectation; its Monte Carlo error is ordinary (the bound is smooth in f6), so E_B is used for CRITIC.
  PCB   the same bound with the sup over the tau-state (sup_u E_draws[N(u) G(u + A)], |D_tau| <= 1, so A = |x_T -
        x_tau| + r L), computed for EVERY kept sweep from pass-1 accumulators (L by a Cauchy-Schwarz bound on
        sum |x_T - x_t|, plus sum (xs - x); valid, looser).  Valid for every
        tau-state law, including C1a's two-point bracket and L5's formula.  Reported; it is TB repaired, and it is the
        importance weight for the sweep sample.  No band rests on it.
  E_X^TP, E_X^F (descriptive)  the window only (7,500 BP to present) simulated explicitly from the bracket's own
        two-point tau-law (unrecombined with probability exp(-r I7): y1 = beta, else p) and from the formula's mean law.
  Rd-P forms (population reading; per link and allele, both tau):  explicit indicator (f7 < a or f6 < a) and f0 >= b;
        bound sum_tau 1{f_tau < a} exp(-(b - f_tau - A_tau)_+^2 / 2Vc_tau).  Types: Pz1 (a = 0.5, b = 1.0, fixation, as
        L5b ran), Pz9 (a = 0.5, b = 0.9, as worded and as Q55's threshold; review C-2), Pb9 (a = 0.1, b = 0.9).  Panel
        scale v62 for Z-types, blog for Pb9.  Focal part: the realized focal indicator x 2aN(1 - aN) c2 sc.
  Estimation.  All kept sweeps go through pass 1 (PCB).  M_DRAW = 1,200 sweeps per cell are drawn WITH replacement
  with probability q_j = 0.5 u_j + 0.5 / n_kept, u_j = the sweep's PCB share averaged over the three candidates (the
  defensive half keeps the estimator's variance finite).  Pass 2 replays the same seeds and records the sampled
  sweeps' full focal count paths.  Hansen-Hurwitz: E_hat = mean_i Y_i / q_i (Y_i = the draw's link sum; repeated
  sweeps are re-simulated independently).  One-sided limits: L = min(E_hat - z SE, bootstrap lower percentile),
  U = max(E_hat + z SE, upper percentile), 2,000 bootstrap draws, z = 1.645 (95%; sensitivity ci99: 2.326, 1 / 99%).

4. PREDICTIONS (each can fail; written before any number on real inputs at real sizes; disclosures in section 8)
  Day side (steelman of PH-2): the bracket's counts are of the right order.  Under Rd-S at s = 1e-3 the explicit
    count's lower limit L_X (S*) is >= 3 in all four hard main cells, and the s = 1e-3 Rd-S band is not CRITIC.
    Reachability: the DAY band follows if the kept sweeps' linked SNPs move as the bracket's law has them move.
    Registered pre-check BRK (computed from C1a's committed jsons before this commit; the same rule applied to C1a's
    bracket cell totals, S* over the three candidates): min over the 8 main cells 9.43 (1e-3), 9.21 (3e-3), 32.9
    (1e-2), so DAY at every s.  In-run: the positive controls (V-pos) show the explicit pipeline returns events where
    the model has them.  What the dynamics must do for it: stage D's whole-population jumps of 0.85 to 0.95 between
    dates (A5 measures them).
  Critic side: the zero is the expectation at Day's s.  Rd-S, Rd-P-fix and Rd-P-90 are all CRITIC at s = 1e-3 and at
    3e-3, and every PH-2 figure is EXCLUDED (bracket > U_B).  Reachability: CRITIC follows if U_B <= 1 in all 8 main
    cells, i.e. a W2-weighted mean bound per link <= 1 / (weighted links).  Weighted links per cell, F_DAY / n_wc x
    comp_hh_snps x phi from C1a's meta: 1.3e7 to 4.5e7 outside Nelson (needs <= 2.2e-8 to 7.7e-8 per link), 2e8 to
    3.5e8 in Nelson (whose window variance is ~12x smaller).  localsmoke, synthetic tau-states with the real Z50 v62
    call-count tables at Vc = 0.0035 (const1e4-like, 6,500 BP window): per link 4.6e-8 at f6 = 0.6 and shift 0
    (the worst state; it bounds plain drift), 2.2e-7 at shift 0.03, 7.8e-6 at shift 0.1, 1.3e-10 at f6 = 0.75 and
    shift 0.05, 8.8e-30 at f6 = 0.6, shift 0.03, Vc = 0.0002 (Nelson-like).  Links sit at the worst state only in
    part, so CRITIC is reachable but not assured; links with large shifts (tightly linked, in sweeps whose focal
    moved) can defeat it.
  Audit (numeric):
    A1  E_X_hat (S*, cell total with focal part) < 0.01 in every main cell at s <= 3e-3.
    A2  Rd-S band CRITIC at s = 1e-3 and at s = 3e-3.
    A3  Rd-S band at s = 1e-2: MIXED.
    A4  Rd-P-90 band at s = 1e-3: CRITIC (L5b's TB gave MIXED, max 28.6).
    A5  Mechanism (stage D as a check): in every main cell at s <= 3e-3, the largest population change of any
        simulated link between any two sampling dates is < 0.5, and no link reaches 0.85.
    A6  V-pos passes: max_S L_X >= 3 at s = 0.05 and at s = 0.1 (const1e4, hard).
    A7  Every PH-2 figure is EXCLUDED by a factor >= 10 (bracket / U_B(v62 Z50) >= 10, four hard cells, s = 1e-3).
    A8  E_X^TP_hat (S*) < 0.1 in every main hard cell at s = 1e-3: the bracket's tau-law under the model's window
        dynamics gives no events; its jumps, not its tau-law, made PH-2.
    A9  PCB (S*) > 1 in at least one main cell at s = 1e-3: the sup-over-states bound alone would not certify CRITIC.
    A10 Overlap at s = 1e-3: k* >= 3 and k_tight < k* (overlap bounded).
  Scoring: as worded; any part missed = miss.  The side predictions are criterion-only, not blind (section 8).

5. BANDS, READINGS, SENSITIVITIES, OVERLAP (per s in {1e-3, 3e-3, 1e-2}; 8 main cells = const1e4, Gravel, Gazave,
   Nelson at gy 25 x {hard, standing}; same form for both sides; exhaustive)
     DAY       L_X >= 3 in all 8 cells        (P(0) <= 0.05 at every cell: Day's zero is informative)
     CRITIC    U_B <= 1 in all 8 cells        (P(0) >= 0.37 at every cell: the zero is the expectation)
     CONFLICT  both (no move; flags a defect)
     MIXED     neither
  Per cell the value is taken at S* (rule C, Day-favourable for DAY): L_X = max over the reading's candidates, U_B =
  max over them (CRITIC needs every statistic Day reported to be uninformative).  Any main cell that fails a per-cell
  validation makes the band INVALID at that s.
  Readings of Q53 / Q55 (rule RD; not ranked, MA-33 is open):
     Rd-S      sample statistics (Z50 v62, Z50 v66, B10 blog).
     Rd-P-fix  population < 50% (< 10%) at a Neolithic date and fixed (1.0) at present (types Pz1, Pb9).
     Rd-P-90   population < 50% (< 10%) and > 90% at present (Pz9, Pb9; review C-2).
     Rd-F      focal (selected) sites only: C1a's focal parts (identical in formula and bracket, so stage 2 cannot move
               it; L5 settled it).  Reported with its band; not part of the agreement test, for both sides alike.
     The readings agree at s if Rd-S, Rd-P-fix and Rd-P-90 give the same label.
  Sensitivities; any different label at s makes the band SENSITIVE (no move at s, both sides alike):
     (gy20)  const1e4 and Gravel replaced by their gy 20 cells (Day-favourable in L5b).  If the gate drops gy20 cells
             at s, the band at s is INCOMPLETE (no move).
     (ci99)  99% one-sided limits for both L_X and U_B (strictness; cuts both ways).
     ((h), any dominance, is not run: the explicit model is L5's additive model; (h) was a worst case of TB's drift.)
  Overlap (handled by a registered bound): k_tight = (F_DAY / n_wc) sum_kept lambda 2 min(rmax, 1/I0) / NPANEL, the
  expected number of tightly linked (r I0 <= 1) kept sweeps per panel SNP; k* = the smallest k in 1..10 at which
  max over main cells of U_B exceeds 1 when both alleles' shifts are k (|(x_T - x_tau) D_tau| + r L) (k pushes
  superposed; k = 1 is the base, signed; > 10 if none).  If max k_tight
  < k*, the label holds with overlap bounded; otherwise it carries the scope "independent sweeps" (as R-d), for
  either side's label.  Also printed: weighted links per panel SNP (L5b's proxy).

6. VERDICT MOVES (mirror for both sides, MA-31; proposals for the lead; one label per s, settled = readings agree,
   not SENSITIVE, not INCOMPLETE / INVALID, gate and V-pos passed)
     Row R-a (s = 1e-3):  DAY -> `supported` (scoped: "explicit model, Day's sampling and rate, R4 L5c");
                          CRITIC -> `contradicted` (scoped; value unchanged, comment "settled by R4 L5c");
                          MIXED -> `contested` (scoped);  CONFLICT -> no move.
     Row R-b (s <= 1e-2): all three s settled with one label -> that label's value as above; all three settled with
                          different labels -> `contested` (scoped); any s unsettled -> no move.
     Unsettled at s: every reading's label is recorded; no move; the lead rules under rule RD (MA-33 open).
     C external field (R-c governs).  DAY settled at all three s -> proposed to the lead: re-derive R-c (s* would fall
       below 1e-3, so the zero would exclude the rate at every s in Day's corpus; a move toward `supported` becomes
       possible).  CRITIC or MIXED -> no field move.  The asymmetry is argued, not inherited: R-c is `contested`
       because the source states no s and zero has power only for s >= s* = 0.03 to 0.1 (L5).  A CRITIC result at
       s <= 1e-2 confirms the premise R-c already uses; it says nothing about s >= s*, so it cannot move the field
       toward `contradicted`.  A DAY result removes that premise.
     C1, C1a: no move.  PH-2: all four EXCLUDED (bracket > U_B) -> recorded under "Both / the audit's own errors" (an
       audit post hoc read a bracket as a count); all four CONFIRMED (L_X(v62 Z50) >= 1, the order PH-2 states) ->
       PH-2 recorded as supported by the explicit count, credited to the Day side; otherwise PH-2 stays open.

7. VALIDATIONS (gate: all must pass before main; per cell: a failure makes that cell INVALID)
  V-keys     every C1a json read has the labels assumed (l5b.c1a_json asserts) for all 38 cells; PH-2's four figures
             recomputed within 0.1% (l5b V-rep).
  V-replay   (gate) run_pass_x == c1a.run_pass_c column for column, n_wc and entries equal, at reduced sizes, four
             cells (hard and standing, three demographies); (main, per cell) n_wc, n_kept, entries, passes equal C1a's
             json meta exactly; (main) pass 2 reproduces pass 1: the recorded counts at 7,500 BP, 6,500 BP and present
             equal x7, x6, xE of every sampled sweep (V-path), and the redrawn link count equals sum nh (V-links).
  V-neutral  (gate; can fail) the production simulator on neutral focal paths (2N = 1,000, T = 200, 40,000 paths,
             y1 = 0.8, y0 = 0.2, r in {0, 0.01}): f_T has mean f_0 within 4 SE and variance within 6% of the
             Wright-Fisher value f0(1 - f0)(1 - (1 - 1/2N)^T), for each r.
  V-LD       (gate; can fail) frozen focal x = 0.5, 2N = 2,000, y1 = 1, y0 = 0, r = 0.02, T = 100, 20,000 replicates:
             mean(y1 - y0) = (1 - r)^T within 4 SE; r = 0 on selected paths: f equals x exactly at every recorded date.
  V-cond     (gate; the test that would have caught C-1) focal paths of V-MC's setting (2N = 400, s = 0.05, T = 40,
             u0 = 0.3, 200,000 paths), kept if x_T >= 0.9; SNP y1 = 1, y0 = 0, r = 0.01, simulated by the production
             simulator; signed shifts (with the simulated D at the start) and Vc from the production window
             statistics: for z in {0.05, 0.1, 0.15, 0.2, 0.3} and both alleles, the kept empirical tail
             P(+-(f_T - f_0) >= A(+-) + z) <= mean exp(-z^2 / 2Vc) + 3 SE.  Teeth: TB (delta = T s / 8,
             V = T / (4 2N)) on the same kept paths must FAIL at some z, else V-cond has no power and the gate fails.
             Setting 2 (2N = 1,000, s = 0.02, T = 60, u0 = 0.4, y1 = 1, y0 = 0.2, r = 0.005, kept x_T >= 0.6) and
             setting 3 (as setting 1 with r = 0.02 and y1, y0 ~ U(0, 1) per path, so the signed D term is exercised):
             the bound must pass.
  V-tab      the sup table is non-decreasing in A and in V, and sup >= the E_B value at 2,000 random (u, A, V).
  V-order    (analyse, per cell and candidate) E_X_hat <= U_B; a failure marks the cell INVALID.
  V-pos      (analyse) DAY-type at both controls (A6); if it fails, no DAY band is credited anywhere (and no CRITIC
             band, both sides alike: the pipeline is not validated).

8. STAGES, COST, SEEDS, OUTPUTS, DISCLOSURES
  Cells: 24 main (s in S_WEAK x 4 demographies x 2 modes), 12 gy20 (const1e4_gy20, Gravel_gy20), 2 controls
  (const1e4 hard s = 0.05, 0.1); 38 tasks.  HEAVY = C1a n_kept > 60,000 or entries > 3e8 (Nelson weak cells, Gravel
  and Gravel_gy20 standing 1e-3): at most 2 run at once.
  Hosts (brief): builder <= 6 workers, 7.8 GB (F8f Arm L there until ~18:30 UTC); na-workhorse <= 6 workers, <= 8 GB
  (F8f Arm S and owner jobs running).  The operator picks the host and W after checking uptime and free memory.
  hostsmoke W DIR   every one of the 38 cells through the real entry point and worker pool at l5.SMOKE_SIZES,
                    M_DRAW 40; prints per task wall, stage walls, peak RSS, the replay / C1a pass ratio and SNP
                    generations per second; no result values.  DIR is a scratch directory (not committed).
  gate W RAM OUT    validations V-keys, V-replay (reduced), V-neutral, V-LD, V-cond, V-tab; full-size pass 1 of two
                    anchors (const1e4 hard 1e-2: time; Nelson standing 1e-2: memory), each also V-replay against
                    C1a's meta; explicit-simulation throughput; then the projection: wall per cell = 1.5 x [2 h
                    secs_l5 + SNP-generations / throughput + 60 s], h = max over anchors of (measured pass 1 /
                    C1a secs_l5), SNP-generations = M_DRAW x 2 (hh / kept) x T_hi; LPT schedule with W workers,
                    HEAVY <= 2; RSS projected per cell from the anchors.  W is lowered until the projected peak fits
                    0.9 RAM.  If the makespan exceeds 5 h, cells are dropped in this fixed order until it fits:
                    gy20 at 1e-2, gy20 at 3e-3, gy20 at 1e-3, control s = 0.1, then M_DRAW 600, then 300.  Main
                    cells are never dropped; if it still does not fit, GATE FAIL (cost) and stop.  Writes
                    OUT/l5c_plan.json; prints timings, sizes and the plan only.
  main OUT          tables (OUT/l5c_tables.npz, not committed: md5 in the host file), then the plan's cells with the
                    plan's W; one json per cell, OUT/l5c_<cell>.json; resumable.
  analyse OUT       bands, sensitivities, readings, overlap, PH-2, validations, predictions, proposed moves.
  Host commands (operator; check `uptime` and `free -g` first; never commit from the host):
    rsync -a research/checks/l5c_ph2_stage2.py HOST:projects/evo-sim/research/checks/
    ssh -o BatchMode=yes HOST 'cd ~/projects/evo-sim && nohup research/.venv/bin/python -I \
        research/checks/l5c_ph2_stage2.py hostsmoke W /tmp/l5c_hs > research/checks/results/raw/l5c_hostsmoke.out \
        2>&1 < /dev/null &'
    (then gate: `... gate W RAM_GB research/checks/results/raw/l5c > research/checks/results/raw/l5c_gate.out`;
     then main: `... main research/checks/results/raw/l5c > research/checks/results/raw/l5c_main.out`;
     analyse: `... analyse research/checks/results/raw/l5c > research/checks/results/raw/l5c_analysis.txt`)
    record hostname, start/end times and md5s (script, parents, outputs) in research/checks/results/raw/l5c.host;
    collect: rsync -a HOST:projects/evo-sim/research/checks/results/raw/l5c* research/checks/results/raw/
  Seeds: replay = C1a's ([ROOT_SEED, TAG, 1, k, pass]); links [.., 90, k]; sweep sample [.., 91, k]; explicit
  simulation [.., 92, k]; window simulations [.., 93, k]; event_probs [.., 94, k]; validations [.., 95, i];
  bootstrap [.., 97, k]; smoke [.., 98, i].
  Resources (measured, workstation, 2026-12-11, before this commit): localsmoke 14.4 s wall, peak RSS 146 MB (one
  process): V-keys on 38 jsons; BRK; tables at 7 of 61 V points 0.6 s (full tables about 5 s, 48 MB: 38 / 28 / 38
  distinct modern counts); V-tab pass; V-replay at l5b.TINY_SIZES identical (const1e4 hard and standing 3e-3);
  V-neutral, V-LD, V-cond at reduced replicates pass (V-cond teeth: TB exceeded on kept paths at z >= 0.15);
  end-to-end code path on two tiny real cells, 5.0 s and 2.4 s, replay_meta, path and links checks true, every
  value discarded; analyse code path ok.  Host costs are measured by hostsmoke and gate, not guessed.  C1a's own
  forward passes took 10 s to 1,563 s per cell on builder (secs_l5); this check runs each twice.
  Weighted links (section 4) were computed from C1a meta (n_wc, comp_hh_snps, phi) before this commit.
  Disclosures: before this docstring the designer had read R4-L5b, its review, C1a's meta for the weak and control
  cells (T_hi, entries, passes, n_wc, n_kept, comp_hh_snps, task walls) and the bracket cell totals of the 24 main
  weak cells (BRK above; same figures L5b's designer read).  No explicit count, E_B or PCB on real inputs at real
  sizes was computed.  localsmoke runs the code path on real inputs at tiny sizes with every value discarded; it
  prints only timings, validation pass/fail and synthetic values.  A1 to A10 and both side predictions rest on the
  stage-D mechanism and the post hoc kept-path table of R4-L5b; they are criterion-only, not blind.
  Not reached (both sides): sweep interference (Hill-Robertson) beyond the k-push bound; admixture and migration;
  genotype error; capture heterogeneity; dominance other than additive.

9. POST HOC FIX: THE TWO-DATE BOUND (review C-1 BLOCKER; NOT BLIND; analyst, 2026-12-11; brief L5c-fix-phase1.md,
   lead ruling D-52).  Everything above stays as registered; this section governs where it differs.
  What had been seen.  The reviewed run (25 of 38 cells, raw/l5c/, write-up R4-L5c.md bf039d5) and its combined
  review (REVIEW-R4-L5c-combined.md 3103a15): every band, U_B, PCB, PH-2 ratio and prediction score of that run; the
  reviewer's post hoc estimates of the omitted term (C-1 R3, R4).  The 13 extension cells (raw/l5c_ext/, plan 5650e2c)
  were still running; none of their values had been seen.
  The defect.  Day's event (l5.event_probs) pools the two Neolithic dates, k = Bin(n7, f7) + Bin(c6, f6), with 54% of
  the expected Neolithic chromosomes from 7,500 BP on v62 (same proportions on v66, blog).  Section 3's premise
  "pooled Neolithic tail <= N(f6)" misquotes L5b s3, which applies N at the SMALLER of the two dates' frequencies and
  sums over both dates; it fails whenever f7 < f6.  U_B (B1..B10, Rd-S) and PCB used the 6,500 BP term only, so
  neither was an upper bound on the count.  The Rd-P bounds already summed over both dates and are unchanged.
  The fix (code: run_cell).  Per link and allele, with N, G, the grid rounding and the tables exactly as section 3:
        e <= E_draws[N(f7) G_V7(f7 + A7)] + E_draws[N(f6) G_V6(f6 + A6)],
  because the pooled tail is <= N(min(f7, f6)) <= N(f7) + N(f6) and each date's term bounds the future given that
  date's state (the section 3 tail inequality from tau = 7,500 BP: A7 = (x_T - x_7) D_7 + r L_7, Vc7 from the 7,500
  BP window; sA[7], sa[7], Vw[7], already computed by the registered code).  B_k for k >= 2 uses k |shift| at each
  date.  PCB adds sup_lookup(A7, V7) per link and candidate (sup over the tau-state at each date).
  Unchanged: cells, seeds, M_DRAW, bands, readings, sensitivities, predictions, verdict moves, validations other than
  V-cond's added part, and the sweep sample.  The importance shares q_j stay the registered one-date PCB shares
  (stored as pcb_1date), so the sampled sweeps, every link and every random stream are those of the reviewed run.
  Hansen-Hurwitz stays unbiased for the corrected E_B under these q_j (the defensive half keeps q_j >= 0.5 / n_kept).
  Its direction: if the 7,500 BP term sits in sweeps that the one-date shares under-sample, the corrected U_B's
  upper limit widens, which cuts toward MIXED (against CRITIC), and the bootstrap shows it; disclosed, both sides.
  Review C-2 (the gate's x3 cost factor, not in the registration) is recorded, not fixed: there is no gate in the
  rerun.  The rerun follows a fixed plan (raw/l5c_fix/l5c_plan.json, lead ruling): all 38 cells, W 3, M_DRAW 1200.
  V-cond2 (added to V-cond; can fail; teeth).  Section 7's V-cond tests the tail inequality only, with no sampling;
  it could not see C-1.  v_cond2_setting adds Day-type pooled sampling at two dates (start tau7 = T and tau6 = T6;
  n7 = 311, n6 = 266 chromosomes, Day's v62 expected counts, 54% from tau7, Z50; modern part b^10), exact binomial,
  both alleles, on the kept paths of V-cond's settings 1-3 (T6 = 20, 30, 20; the gap is wider than Day's 40 of 300
  generations to give the teeth power; the bound's validity does not depend on the gap).  Pass: the pooled quantity
  <= the two-date bound + 3 paired SE in all three settings.  Teeth: the registered one-date form must be exceeded
  in setting 1, else V-cond2 fails.  Prediction (written before localsmoke ran it): two-date holds in all three,
  one-date exceeded in setting 1 (there f7 is near 0.3 and f6 near 0.6 on kept paths).  Seeds [.., 95, 6, i]; the
  three registered V-cond settings consume their streams as before.
  Disclosure (localsmoke, before this commit, values synthetic): the first version used n7 = 20, n6 = 16; at smoke
  replicates (R1 = 40,000, 108 kept paths) its setting-1 teeth FAILED (one-date exceeded by 0.031 against 3 SE
  0.053; two-date held in all three).  The sizes were changed to Day's v62 counts for power and fidelity; nothing
  else was changed.  Second localsmoke: two-date held in all three settings (pooled 0.180 / 7.9e-4 / 0.011 against
  bound 1.06 / 0.205 / 0.774); one-date exceeded in setting 1 (0.180 against 0.058, diff 0.121 > 3 SE 0.070), teeth
  ok; V-cond2 PASS; every other smoke line as before; end-to-end and analyse ok; 16.6 s, peak RSS 225 MB.
  What each side expects from the rerun (the review's post hoc estimates, C-1, D-1, K-1, K-3; not new predictions):
    Day side: every effect of the restored term cuts toward Day.  U_B and PCB rise by about 10-30x in const1e4- and
      Gazave-like cells and by more in Nelson-like ones (C-1 R3 lower ends); Rd-S at 3e-3 becomes MIXED, so A2
      misses; PCB no longer excludes the const1e4 or Gazave PH-2 figure; k* at 1e-3 may fall to 2.
    Critic side: the 1e-3 labels survive (Rd-S needs a factor above 740; Rd-P is unchanged); PH-2 stays EXCLUDED
      with A7 holding (smallest margin 8.7e4); the law-free PCB exclusions of the Gravel and Nelson PH-2 figures
      (margins 8.9e5 and 4e55) survive any plausible factor.
  V-repro (phase 2 checks it by hand; can fail): every value that is not a bound (hh X, TP, F, XP, BP keys; mech;
    focal_S, focal_P; overlap; meta except secs and rss_mb; checks; bracket; PCB of the P-forms) equals the reviewed
    run's json exactly in the 25 cells (and the extension's in the 13 cells), and pcb_1date equals the reviewed
    run's pcb for the three candidates.  A difference means the rerun is not the reviewed computation.
  Re-scored post hoc in phase 2, next to the registered scores (registered wording stays registered): A2, A7, A9,
  A10, the critic clause, PH-2 and V-order; every other score only if V-repro fails.
  Host commands (lead; after the extension run ends; never commit from the host):
    rsync -a research/checks/l5c_ph2_stage2.py research/checks/results/raw/l5c_fix/l5c_plan.json to the host (the
      plan into research/checks/results/raw/l5c_fix/)
    ... l5c_ph2_stage2.py main research/checks/results/raw/l5c_fix > research/checks/results/raw/l5c_fix_main.out
    ... l5c_ph2_stage2.py analyse research/checks/results/raw/l5c_fix > research/checks/results/raw/l5c_fix_analysis.txt
    record hostname, times and md5s in research/checks/results/raw/l5c_fix.host.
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
import l5_adna_power as l5
import l5_c1a_randsnp as c1a
import l5b_ph2_weak_s as l5b
from l5_adna_power import (ROOT_SEED, TAG, F_DAY, NPANEL, MAP_M, DESIGNS, NE_ANC, T_SPLIT_G, X0_KEEP, times,
                           two_n_europe, design_params, sel, kimura)

# label assertions (FMnull lesson: never assume another check's keys)
assert l5.COLS == ["xE", "xA", "IE", "IA", "x7", "x6", "I7", "I6", "fixT", "a0"]
assert c1a.COLS_C == l5.COLS + ["xS"] and c1a.SSTAR_CANDS == [("v62", "Z50"), ("v66", "Z50"), ("blog", "B10")]
assert l5b.CANDS == c1a.SSTAR_CANDS and l5b.MAIN == ["const1e4", "Gravel", "Gazave", "Nelson"]
assert l5b.GY20 == {"const1e4": "const1e4_gy20", "Gravel": "Gravel_gy20"}
assert l5.S_GRID == [1e-3, 3e-3, 1e-2, 2e-2, 3e-2, 5e-2, 1e-1] and l5.MODES == ["hard", "standing"]
assert list(DESIGNS) == ["v62", "v66", "blog"] and X0_KEEP == 0.8 and l5.R_MC == 32
assert l5.SIZES == dict(K_anc=400_000, K_new=1_000, K_panel=400_000, K_cand=40_000, N_TARGET=1500, N_MIN=300,
                        B_CAP=4.0e8, MAXPASS=4)
assert l5b.U.size == 1001 and l5b.ZG.size == 201 and l5b.N_CALL == 20_000 and c1a.CHUNK == 500_000

S_WEAK = [1e-3, 3e-3, 1e-2]
S_POS = [5e-2, 1e-1]
MAIN, GY20, DEMOG, CANDS, CKEY = l5b.MAIN, l5b.GY20, l5b.DEMOG, l5b.CANDS, l5b.CKEY
MODES = l5.MODES
U = l5b.U
DU = float(U[1] - U[0])
NU = U.size
VG = np.geomspace(1e-6, 1.0, 61)
A_STEP, NA = 5, 201                                    # A grid: j * 0.005, j = 0..200
LO, HI = 1.0, 3.0
ZQ = {"ci95": 1.6448536269514722, "ci99": 2.3263478740408408}
PQ = {"ci95": (5, 95), "ci99": (1, 99)}
N_BOOT = 2000
M_DRAW = 1200
K_OVER = list(range(1, 11))
PFORMS = {"Pz1": (0.5, 1.0, "v62"), "Pz9": (0.5, 0.9, "v62"), "Pb9": (0.1, 0.9, "blog")}
READ_P = {"Rd-P-fix": ("Pz1", "Pb9"), "Rd-P-90": ("Pz9", "Pb9")}
KEY_LINK, KEY_IS, KEY_SIM, KEY_WIN, KEY_EV, KEY_VAL, KEY_BOOT, KEY_SMOKE = 90, 91, 92, 93, 94, 95, 97, 98
LAM = NPANEL / MAP_M
TL = l5.task_list()
KIDX = {(tk[1], tk[2], tk[3][0]): k for k, tk in enumerate(TL) if tk[0] == "sweep"}
CELLS = ([(d, mo, s, "main") for s in S_WEAK for d in MAIN for mo in MODES] +
         [(GY20[d], mo, s, "gy20") for s in S_WEAK for d in GY20 for mo in MODES] +
         [("const1e4", "hard", s, "pos") for s in S_POS])
DROP_ORDER = [("gy20", 1e-2), ("gy20", 3e-3), ("gy20", 1e-3), ("pos", 1e-1)]
WALL_TARGET = 5 * 3600.0
HEAVY_MAX = 2


def cname(dname, mode, s):
    return "%s_%s_s%g" % (dname, mode, s)


def seed(key, *rest):
    return np.random.default_rng(np.random.SeedSequence([ROOT_SEED, TAG, key] + [int(v) for v in rest]))


def rss_mb():
    import resource
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


# ------------------------------------------------------------------------------------------------ bound tables
def build_tab(ck, vg=VG):
    """Day's sampling for one candidate: Nt[m, u] = draw-weighted Neolithic tail N grouped by modern chromosome count
    (ok filter and 1/N_CALL included); G[v, m, w] = min_z M_m(w + z) + exp(-z^2/2V) (l5b.g_tab, delta 0); sup table
    T[A, V] = sup_u sum_m Nt[m, u] G[V, m, u + A] (one allele, grid-rigorous)."""
    dn, st = ck.split("|")
    d = l5b.call_draws(dn)
    nn_u, inv_n = np.unique(d["nn"], return_inverse=True)
    m_u, inv_m = np.unique(d["mchr"], return_inverse=True)
    Nn = l5b.neo_tab(nn_u, st)
    M = l5b.mod_tab(m_u, st)
    w = d["ok"].astype(float) / d["ok"].size
    pairs, pinv = np.unique(np.stack([np.ravel(inv_n), np.ravel(inv_m)]), axis=1, return_inverse=True)
    wp = np.bincount(np.asarray(pinv).ravel(), weights=w, minlength=pairs.shape[1])
    Nt = np.zeros((m_u.size, NU))
    np.add.at(Nt, pairs[1], wp[:, None] * Nn[pairs[0]])
    G = np.stack([l5b.g_tab(M, 0.0, float(V)) for V in vg])
    i = np.arange(NU - 1)
    T = np.zeros((NA, vg.size))
    for iv in range(vg.size):
        P = Nt.T @ G[iv]
        for j in range(NA):
            k = np.minimum(i + 1 + A_STEP * j, NU - 1)
            T[j, iv] = max(float(P[i, k].max()), float(P[NU - 1, NU - 1]))
    return dict(Nt=Nt, G=G, T=T, Tinf=float(Nt.sum(0).max()), VG=np.asarray(vg, float))


def build_tabs(vg=VG):
    return {ck: build_tab(ck, vg) for ck in CKEY}


def save_tabs(tabs, fn):
    arr = {}
    for ck, t in tabs.items():
        for k in ("Nt", "G", "T", "VG"):
            arr["%s#%s" % (ck, k)] = t[k]
        arr["%s#Tinf" % ck] = np.array([t["Tinf"]])
    np.savez(fn + ".tmp.npz", **arr)
    os.replace(fn + ".tmp.npz", fn)


def load_tabs(fn):
    z = np.load(fn)
    out = {}
    for ck in CKEY:
        out[ck] = dict(Nt=z[ck + "#Nt"], G=z[ck + "#G"], T=z[ck + "#T"], VG=z[ck + "#VG"],
                       Tinf=float(z[ck + "#Tinf"][0]))
    return out


def eb_lookup(tab, u, A, V):
    """per link, one allele: E_draws[N(u) G_V(u + A)], N at the grid point below u, G at the grid point at or above
    u + A, V rounded up on the table's grid (V above the grid: G = 1)."""
    u = np.clip(np.atleast_1d(np.asarray(u, float)), 0.0, 1.0)
    A = np.broadcast_to(np.asarray(A, float), u.shape)
    V = np.broadcast_to(np.asarray(V, float), u.shape)
    ilo = np.clip(np.floor(u / DU - 1e-9).astype(np.int64), 0, NU - 1)
    ihi = np.clip(np.ceil((u + A) / DU + 1e-9).astype(np.int64), 0, NU - 1)
    vg = tab["VG"]
    iv = np.searchsorted(vg, V, side="left")
    out = np.empty(u.size)
    big = iv >= vg.size
    if big.any():
        out[big] = tab["Nt"][:, ilo[big]].sum(0)
    for v in np.unique(iv[~big]):
        ixs = np.flatnonzero(iv == v)
        for c0 in range(0, ixs.size, 20_000):
            ix = ixs[c0:c0 + 20_000]
            out[ix] = np.einsum("mi,mi->i", tab["Nt"][:, ilo[ix]], tab["G"][v][:, ihi[ix]])
    return out


def sup_lookup(tab, A, V):
    j = np.clip(np.ceil(A / (A_STEP * DU) + 1e-9).astype(np.int64), 0, NA - 1)
    iv = np.searchsorted(tab["VG"], V, side="left")
    return np.where(iv >= tab["VG"].size, tab["Tinf"], tab["T"][j, np.minimum(iv, tab["VG"].size - 1)])


def ptail(gap, V):
    """sub-Gaussian tail bound P(rise >= A + gap) for gap >= 0; 1 for gap <= 0; V = 0: no noise."""
    g = np.maximum(gap, 0.0)
    with np.errstate(divide="ignore", over="ignore", invalid="ignore"):
        e = np.exp(-g * g / (2.0 * np.maximum(V, 1e-300)))
    return np.where(gap <= 0, 1.0, np.where(V > 0, e, 0.0))


# ------------------------------------------------------------------------------------------------ replayed passes
XC = c1a.COLS_C + ["id", "slot"] + ["%s%d" % (a, w) for w in (7, 6) for a in ("SX", "SXX", "SDS", "S1", "S0")]
XI = {k: i for i, k in enumerate(XC)}
NC = len(c1a.COLS_C)


class PoolX:
    def __init__(self, cap=1 << 15):
        self.A = np.zeros((len(XC), cap))
        self.n = 0

    def add(self, block):
        k = block.shape[1]
        if self.n + k > self.A.shape[1]:
            B = np.zeros((len(XC), max(2 * self.A.shape[1], self.n + k)))
            B[:, :self.n] = self.A[:, :self.n]
            self.A = B
        self.A[:, self.n:self.n + k] = block
        self.n += k

    def v(self):
        return self.A[:, :self.n]

    def compact(self, keep):
        w = self.A[:, :self.n][:, keep]
        self.A[:, :w.shape[1]] = w
        self.n = w.shape[1]


def run_pass_x(s, mode, twoN, T_hi, n_per_gen, gy, ns, rng, rec=None):
    """c1a.run_pass_c line for line (same random stream), plus: entry id; window accumulators for the transitions
    after 7,500 BP and 6,500 BP (sum x, sum x^2, sum (xs - x), sum 1/(4 n1'), sum 1/(4 n0')); and, if rec is given,
    the full focal count path of the rows whose ids are in rec['ids'] (sorted), into rec['C'][t, slot]."""
    tm = times(gy)
    tw = {7: tm["t7"], 6: tm["t6"]}
    P = PoolX()
    entries = 0
    CI = XI
    for t in range(T_hi, -1, -1):
        if n_per_gen > 0:
            blk = np.zeros((len(XC), n_per_gen))
            if mode == "hard":
                if t > T_SPLIT_G:
                    blk[CI["xE"]] = 1.0 / (2 * NE_ANC)
                    blk[CI["xA"]] = np.nan
                else:
                    blk[CI["xE"]] = 1.0 / twoN[t]
                    blk[CI["xA"]] = 0.0
                blk[CI["a0"]] = np.nan
                blk[CI["xS"]] = np.nan
            else:
                ix = rng.integers(0, ns["ke"].size, n_per_gen)
                blk[CI["xE"]] = ns["ke"][ix]
                blk[CI["xA"]] = ns["ka"][ix]
                blk[CI["a0"]] = ns["ka"][ix]
                blk[CI["IE"]] = ns["kI"][ix]
                blk[CI["xS"]] = ns["ke"][ix]
            blk[CI["x7"]] = blk[CI["xE"]]
            blk[CI["x6"]] = blk[CI["xE"]]
            blk[CI["I7"]] = blk[CI["IE"]]
            blk[CI["I6"]] = blk[CI["IE"]]
            blk[CI["fixT"]] = -1.0
            blk[CI["id"]] = entries + np.arange(n_per_gen)
            blk[CI["slot"]] = -1.0
            if rec is not None and rec["ids"].size:
                ids = blk[CI["id"]]
                pos = np.minimum(np.searchsorted(rec["ids"], ids), rec["ids"].size - 1)
                hit = np.flatnonzero(rec["ids"][pos] == ids)
                if hit.size:
                    sl = rec["slot"][pos[hit]]
                    blk[CI["slot"], hit] = sl
                    rec["te"][sl] = t
                    rec["xe"][sl] = blk[CI["xE"], hit]
                    rec["Ie"][sl] = blk[CI["IE"], hit]
            P.add(blk)
            entries += n_per_gen
        V = P.v()
        if t == tm["start"]:
            V[CI["xS"]] = V[CI["xE"]]
        if t == tm["t7"]:
            V[CI["x7"]] = V[CI["xE"]]
            V[CI["I7"]] = V[CI["IE"]]
        if t == tm["t6"]:
            V[CI["x6"]] = V[CI["xE"]]
            V[CI["I6"]] = V[CI["IE"]]
        if t == 0:
            break
        N2 = twoN[t - 1]
        xs = sel(V[CI["xE"]], s)
        xb = V[CI["xE"]].copy() if t <= tw[7] else None
        V[CI["xE"]] = rng.binomial(N2, xs) / N2
        V[CI["IE"]] += 1.0 - V[CI["xE"]]
        if mode == "hard" and t - 1 < T_SPLIT_G:
            if t - 1 == T_SPLIT_G - 1:
                pre = np.isnan(V[CI["xA"]])
                V[CI["xA"], pre] = V[CI["xE"], pre]
                V[CI["IA"], pre] = V[CI["IE"], pre]
            nA = int(2 * l5.NE_AFR)
            V[CI["xA"]] = rng.binomial(nA, sel(V[CI["xA"]], s)) / nA
            V[CI["IA"]] += 1.0 - V[CI["xA"]]
        if xb is not None:
            n1 = np.rint(V[CI["xE"]] * N2)
            n0 = N2 - n1
            i1 = np.where(n1 > 0, 0.25 / np.maximum(n1, 1.0), 0.0)
            i0 = np.where(n0 > 0, 0.25 / np.maximum(n0, 1.0), 0.0)
            for w in (7, 6):
                if t <= tw[w]:
                    V[CI["SX%d" % w]] += xb
                    V[CI["SXX%d" % w]] += xb * xb
                    V[CI["SDS%d" % w]] += xs - xb
                    V[CI["S1%d" % w]] += i1
                    V[CI["S0%d" % w]] += i0
        if rec is not None:
            rows = np.flatnonzero(V[CI["slot"]] >= 0)
            if rows.size:
                rec["C"][t - 1, V[CI["slot"], rows].astype(np.int64)] = np.rint(V[CI["xE"], rows] * N2)
        nf = (V[CI["xE"]] >= 1.0) & (V[CI["fixT"]] < 0)
        V[CI["fixT"], nf] = t - 1
        if (t % 16 == 0) or t - 1 in (tm["t7"], tm["t6"], 0):
            keep = (V[CI["xE"]] > 0) & ~(V[CI["fixT"]] > tm["t7"])
            P.compact(keep)
    V = P.v()
    keep = (V[CI["xE"]] > 0) & ~(V[CI["fixT"]] > tm["t7"])
    V = V[:, keep]
    wc = (V[CI["fixT"]] >= 0) & (V[CI["fixT"]] <= tm["win"])
    kept = V[:, V[CI["xE"]] >= X0_KEEP]
    return dict(V=kept, n_wc=int(wc.sum()), entries=entries)


def cell_setup(dname, mode, s, sz):
    name, fn, gy = DEMOG[dname]
    tm = times(gy)
    ns = l5.get_ns(gy, sz)
    tfix = 4.0 * math.log(max(NE_ANC * s, 2.0)) / s
    T_hi = int(tm["win"] + 3 * tfix)
    if mode == "standing":
        T_hi = min(T_SPLIT_G, T_hi)
        pf = float(np.sum(ns["cw"] * kimura(ns["ce"], s, NE_ANC)))
    else:
        pf = s
    twoN = two_n_europe(fn, gy, max(T_hi, T_SPLIT_G) + 1)
    B = float(np.clip(sz["N_TARGET"] * T_hi / (pf * tm["win"] * 0.8), 1e4, sz["B_CAP"]))
    return dict(gy=gy, tm=tm, ns=ns, T_hi=T_hi, twoN=twoN, B=B, k=KIDX[(s, mode, dname)])


def replay(dname, mode, s, sz, recs=None, passfn=None):
    """sweep_task_c's pass loop (same seeds, same B schedule); recs[p] = record spec for pass p."""
    cs = cell_setup(dname, mode, s, sz)
    B, n_wc, entries, passes = cs["B"], 0, 0, 0
    Vs, npgs = [], []
    while passes < sz["MAXPASS"]:
        rng = np.random.default_rng(np.random.SeedSequence([ROOT_SEED, TAG, 1, cs["k"], passes]))
        npg = max(1, int(math.ceil(B / (cs["T_hi"] + 1))))
        if passfn is not None:
            r = passfn(s, mode, cs["twoN"], cs["T_hi"], npg, cs["gy"], cs["ns"], rng)
        else:
            r = run_pass_x(s, mode, cs["twoN"], cs["T_hi"], npg, cs["gy"], cs["ns"], rng,
                           None if recs is None else recs.get(passes))
        Vs.append(r["V"])
        npgs.append(npg)
        n_wc += r["n_wc"]
        entries += r["entries"]
        passes += 1
        if n_wc >= sz["N_MIN"] or entries >= sz["B_CAP"]:
            break
        B = min(sz["B_CAP"] - entries, B * min(10.0, sz["N_TARGET"] / max(n_wc, 1)))
        if B < 1:
            break
    return dict(cs, Vs=Vs, npgs=npgs, n_wc=n_wc, entries=entries, passes=passes)


# ------------------------------------------------------------------------------------------------ links
def link_stream(Vk, mode, cx, rng, want=None):
    """C1a's link law (comp_events, same order of draws), chunked; yields (sid, r, p, beta, W2); want = sorted sweep
    indices to keep (the stream is consumed in full either way, so a replay with the same seed matches)."""
    g = lambda c: Vk[XI[c]]
    I0, IA = g("IE"), g("IA")
    aN = np.nan_to_num(g("xA") if mode == "hard" else g("a0"))
    rmax = np.minimum(0.5, 8.0 / np.maximum(I0, 1.0))
    nh = rng.poisson(LAM * 2 * rmax)
    nsw = Vk.shape[1]
    bounds, cur, acc = [], 0, 0
    for jsw in range(nsw):
        acc += int(nh[jsw])
        if acc >= c1a.CHUNK:
            bounds.append((cur, jsw + 1))
            cur, acc = jsw + 1, 0
    if cur < nsw:
        bounds.append((cur, nsw))
    cR, c2 = cx["cR"], cx["c2"]
    for lo, hi in bounds:
        sid = np.repeat(np.arange(lo, hi), nh[lo:hi])
        if sid.size == 0:
            continue
        r = rng.random(sid.size) * rmax[sid]
        j = c1a.draw_R(cx, sid.size, rng)
        p, ap = cx["ce"][j], cx["ca"][j]
        beta = (rng.random(sid.size) < p).astype(float)
        if mode == "hard":
            EA = -np.expm1(-r * IA[sid])
            ah = aN[sid] * ((1 - EA) * beta + EA * ap) + (1 - aN[sid]) * ap
        else:
            ah = ap
        W2 = c2 * 2 * ah * (1 - ah) / cR
        if want is not None:
            m = np.isin(sid, want)
            sid, r, p, beta, W2 = sid[m], r[m], p[m], beta[m], W2[m]
        yield sid, r, p, beta, W2
    yield None, rmax, nh, None, None


def cs_window(Vk, tm, s):
    """pass-1 window quantities per kept sweep: A without r (net change), L (Cauchy-Schwarz bound on
    sum |x_T - xs_t|), Vc; for tau = 7 and 6."""
    x0 = Vk[XI["xE"]]
    out = {}
    for w in (7, 6):
        Tw = tm["t%d" % w]
        Q = np.maximum(0.0, Tw * x0 * x0 - 2 * x0 * Vk[XI["SX%d" % w]] + Vk[XI["SXX%d" % w]])
        L = np.sqrt(Tw * Q) + np.maximum(Vk[XI["SDS%d" % w]], 0.0)
        Vc = x0 * x0 * Vk[XI["S1%d" % w]] + (1 - x0) ** 2 * Vk[XI["S0%d" % w]]
        out[w] = (np.abs(x0 - Vk[XI["x%d" % w]]), L, Vc)
    return out


def focal_P(Vk, mode, cx):
    """Rd-P focal parts per form (realized focal indicator x D2 focal weight x panel scale)."""
    x7, x6, x0 = Vk[XI["x7"]], Vk[XI["x6"]], Vk[XI["xE"]]
    aN = np.nan_to_num(Vk[XI["xA"]] if mode == "hard" else Vk[XI["a0"]])
    WF = cx["c2"] * 2 * aN * (1 - aN)
    out = {}
    for pk, (a, b, dn) in PFORMS.items():
        sc = design_params(dn)["npanel"] / NPANEL
        ind = (((x7 < a) | (x6 < a)) & (x0 >= b)) | (((1 - x7 < a) | (1 - x6 < a)) & (1 - x0 >= b))
        out[pk] = float(np.sum(WF * ind) * sc)
    return out


# ------------------------------------------------------------------------------------------------ simulation
def simulate(C, twoN, te, xe, s, q, r, y1, y0, rec_t, rng):
    """Production two-locus simulator.  C[t, q] = focal count at time t after the transition into t (t < te[q]);
    at t = te[q] the focal frequency is xe[q].  Per link: row q, r, initial y1, y0 at te[q].  Steps t = te .. 1.
    Returns f and D = y1 - y0 at each time in rec_t (frozen at the start state for times >= te), final y1, y0, and
    SNP-generations."""
    n = q.size
    tq = te[q].astype(np.int64)
    o = np.argsort(-tq, kind="stable")
    q, r, y1, y0, tq = q[o], r[o], y1[o].astype(float), y0[o].astype(float), tq[o]
    xs0 = xe[q]
    fstart = xs0 * y1 + (1 - xs0) * y0
    rec = {tt: fstart.copy() for tt in rec_t}
    recD = {tt: (y1 - y0).copy() for tt in rec_t}
    negt = -tq
    gens = 0
    Tmax = int(tq[0]) if n else 0
    for t in range(Tmax, 0, -1):
        na = int(np.searchsorted(negt, -t, side="right"))
        if na == 0:
            continue
        gens += na
        qa = q[:na]
        xt = np.where(tq[:na] == t, xs0[:na], C[t, qa] / twoN[t])
        xsl = sel(xt, s)
        n1 = C[t - 1, qa].astype(np.int64)
        n0 = int(twoN[t - 1]) - n1
        a1, a0 = y1[:na], y0[:na]
        fs = xsl * a1 + (1 - xsl) * a0
        ra = r[:na]
        yb1 = np.clip((1 - ra) * a1 + ra * fs, 0.0, 1.0)
        yb0 = np.clip((1 - ra) * a0 + ra * fs, 0.0, 1.0)
        k1 = rng.binomial(n1, yb1)
        k0 = rng.binomial(n0, yb0)
        ny1 = np.where(n1 > 0, k1 / np.maximum(n1, 1), a0)
        ny0 = np.where(n0 > 0, k0 / np.maximum(n0, 1), ny1)
        y1[:na], y0[:na] = ny1, ny0
        if (t - 1) in rec:
            rec[t - 1][:na] = (k1 + k0) / twoN[t - 1]
            recD[t - 1][:na] = ny1 - ny0
    inv = np.empty(n, np.int64)
    inv[o] = np.arange(n)
    return ({tt: v[inv] for tt, v in rec.items()}, {tt: v[inv] for tt, v in recD.items()}, y1[inv], y0[inv],
            gens)


def window_stats(C, twoN, te, xe, s, Tw, xT):
    """exact path quantities for the transitions Tw .. 1 of each row (from entry if later): L = sum |x_T - xs_t|,
    S1 = sum 1/(4 n1'), S0 = sum 1/(4 n0') (0 where the class is empty), x_tau (x at Tw, or at entry)."""
    nq = te.size
    L, S1, S0 = np.zeros(nq), np.zeros(nq), np.zeros(nq)
    for t in range(Tw, 0, -1):
        act = te >= t
        if not act.any():
            continue
        xt = np.where(te == t, xe, C[t] / twoN[t])
        n1 = C[t - 1].astype(float)
        n0 = twoN[t - 1] - n1
        L += act * np.abs(xT - sel(xt, s))
        S1 += act * np.where(n1 > 0, 0.25 / np.maximum(n1, 1.0), 0.0)
        S0 += act * np.where(n0 > 0, 0.25 / np.maximum(n0, 1.0), 0.0)
    xtau = np.where(te > Tw, C[Tw] / twoN[Tw], xe)
    return L, S1, S0, xtau


# ------------------------------------------------------------------------------------------------ one cell
def hh_stats(Y, qd, rng):
    Z = Y / qd
    m = Z.size
    est = float(Z.mean())
    se = float(Z.std(ddof=1) / math.sqrt(m)) if m > 1 else float("inf")
    bi = rng.integers(0, m, (N_BOOT, m))
    bm = Z[bi].mean(1)
    pc = np.percentile(bm, [1, 5, 95, 99])
    return dict(est=est, se=se, p1=float(pc[0]), p5=float(pc[1]), p95=float(pc[2]), p99=float(pc[3]))


def run_cell(dname, mode, s, sz, mdraw, tabs, smoke=False):
    tt = {"start": time.time()}
    name, fn, gy = DEMOG[dname]
    cx = c1a.get_cx(gy, sz)
    k = KIDX[(s, mode, dname)]
    checks = {}
    # pass 1: replay of C1a's passes, window accumulators for every row
    t0 = time.time()
    rp = replay(dname, mode, s, sz)
    tt["pass1"] = time.time() - t0
    tm, twoN = rp["tm"], rp["twoN"]
    Vk = np.concatenate(rp["Vs"], axis=1)
    pass_of = np.concatenate([np.full(V.shape[1], p) for p, V in enumerate(rp["Vs"])])
    n = Vk.shape[1]
    js = l5b.c1a_json(dname, mode, s)
    jm = js["meta"]
    checks["replay_meta"] = smoke or (rp["n_wc"] == jm["n_wc"] and n == jm["n_kept"] and
                                      rp["entries"] == jm["entries"] and rp["passes"] == jm["passes"])
    scale = F_DAY / max(rp["n_wc"], 1)
    # PCB over all kept sweeps (single link-draw realization), per-sweep shares for the sweep sample
    t0 = time.time()
    cw = cs_window(Vk, tm, s)
    dps = {dn: design_params(dn) for dn in DESIGNS}
    scs = {dn: dps[dn]["npanel"] / NPANEL for dn in DESIGNS}
    pkeys = CKEY + list(PFORMS)
    per = {key: np.zeros(n) for key in pkeys}
    rmax = nh = None
    per1 = {ck: np.zeros(n) for ck in CKEY}     # POST HOC C-1: the registered one-date term, kept for the sample
    nlinks = 0
    for sid, r, p, beta, W2 in link_stream(Vk, mode, cx, seed(KEY_LINK, k)):
        if sid is None:
            rmax, nh = r, p
            continue
        nlinks += sid.size
        A6 = cw[6][0][sid] + r * cw[6][1][sid]
        V6 = cw[6][2][sid]
        A7 = cw[7][0][sid] + r * cw[7][1][sid]
        V7 = cw[7][2][sid]
        for ck in CKEY:
            v6 = 2.0 * sup_lookup(tabs[ck], A6, V6) * W2 * scs[ck.split("|")[0]]   # registered expression, unchanged
            v7 = 2.0 * sup_lookup(tabs[ck], A7, V7) * W2 * scs[ck.split("|")[0]]   # POST HOC C-1: 7,500 BP term
            per1[ck] += np.bincount(sid, v6, minlength=n)
            per[ck] += np.bincount(sid, v6 + v7, minlength=n)
        for pk, (a, b, dn) in PFORMS.items():
            v = 2.0 * (ptail(b - a - A7, V7) + ptail(b - a - A6, V6)) * W2 * scs[dn]
            per[pk] += np.bincount(sid, v, minlength=n)
    I0 = Vk[XI["IE"]]
    k_tight = scale * float(np.sum(LAM * 2 * np.minimum(rmax, 1.0 / np.maximum(I0, 1.0)))) / NPANEL
    links_per_snp = scale * nlinks / NPANEL
    foc_S = {"%s|%s" % (dn, st): float(js["comp"]["D2_tp"][dn][st]["E_f"]) for dn, st in CANDS}
    foc_P = focal_P(Vk, mode, cx)
    pcb = {key: float(per[key].sum()) for key in pkeys}
    pcb_1date = {ck: float(per1[ck].sum()) for ck in CKEY}
    tt["pcb"] = time.time() - t0
    # sweep sample (defensive mixture), pass 2 records the sampled sweeps' full paths
    # POST HOC C-1: the shares stay the registered one-date ones (per1), so the sample, and every value that is not
    # a bound, reproduce the reviewed run exactly (section 9)
    t0 = time.time()
    shares = np.zeros(n)
    for ck in CKEY:
        tot = per1[ck].sum()
        shares += (per1[ck] / tot if tot > 0 else np.full(n, 1.0 / n)) / len(CKEY)
    qj = 0.5 * shares + 0.5 / n
    qj /= qj.sum()
    draws = seed(KEY_IS, k).choice(n, size=mdraw, p=qj)
    uq, dinv = np.unique(draws, return_inverse=True)
    nq = uq.size
    Cm = np.zeros((rp["T_hi"] + 1, nq), np.int32)
    te, xe, Ie = np.full(nq, -1, np.int64), np.zeros(nq), np.zeros(nq)
    recs = {}
    for p in range(rp["passes"]):
        mine = np.flatnonzero(pass_of[uq] == p)
        ids = Vk[XI["id"], uq[mine]]
        o = np.argsort(ids)
        recs[p] = dict(ids=ids[o], slot=mine[o], C=Cm, te=te, xe=xe, Ie=Ie)
    rp2 = replay(dname, mode, s, sz, recs=recs)
    tt["pass2"] = time.time() - t0
    x0q, x7q, x6q = Vk[XI["xE"], uq], Vk[XI["x7"], uq], Vk[XI["x6"], uq]
    xq = lambda t: np.where(te > t, Cm[t] / twoN[t], xe)
    checks["path"] = bool(rp2["n_wc"] == rp["n_wc"] and (te >= 0).all() and
                          np.allclose(xq(0), x0q, rtol=0, atol=1e-12) and
                          np.allclose(xq(tm["t7"]), x7q, rtol=0, atol=1e-12) and
                          np.allclose(xq(tm["t6"]), x6q, rtol=0, atol=1e-12))
    # links of the sampled sweeps (same stream replayed)
    Ls = [[], [], [], [], []]
    for sid, r, p, beta, W2 in link_stream(Vk, mode, cx, seed(KEY_LINK, k), want=uq):
        if sid is None:
            continue
        for lst, arr in zip(Ls, (sid, r, p, beta, W2)):
            lst.append(arr)
    sid, r, p, beta, W2 = (np.concatenate(a) if a else np.empty(0) for a in Ls)
    checks["links"] = bool(sid.size == int(nh[uq].sum()))
    slot = np.searchsorted(uq, sid.astype(np.int64))
    o = np.argsort(slot, kind="stable")
    slot, r, p, beta, W2 = slot[o], r[o], p[o], beta[o], W2[o]
    cnt = np.bincount(slot, minlength=nq)
    st0 = np.cumsum(cnt) - cnt
    lens = cnt[dinv]
    lidx = np.repeat(st0[dinv], lens) + (np.arange(lens.sum()) - np.repeat(np.cumsum(lens) - lens, lens))
    dr = np.repeat(np.arange(mdraw), lens)
    q, r, p, beta, W2 = slot[lidx], r[lidx], p[lidx], beta[lidx], W2[lidx]
    nl = q.size
    # exact window statistics of the sampled sweeps
    win = {}
    for w in (7, 6):
        L, S1, S0, xtau = window_stats(Cm, twoN, te, xe, s, tm["t%d" % w], x0q)
        win[w] = (x0q - xtau, L, x0q ** 2 * S1 + (1 - x0q) ** 2 * S0)
    Vw = {w: win[w][2][q] for w in (7, 6)}
    # explicit simulation from entry
    t0 = time.time()
    rs = seed(KEY_SIM, k)
    if mode == "hard":
        y1i = beta.copy()
    else:
        y1i = np.where(rs.random(nl) < np.exp(-r * Ie[q]), beta, p)
    rect = (tm["t7"], tm["t6"], 0)
    fX, DX, _, _, gens = simulate(Cm, twoN, te, xe, s, q, r, y1i, p.copy(), rect, rs)
    tt["sim"] = time.time() - t0
    # window simulations from the bracket's and the formula's tau-laws (descriptive)
    t0 = time.time()
    rw = seed(KEY_WIN, k)
    tw7 = np.minimum(te, tm["t7"])
    xw7 = np.where(te > tm["t7"], Cm[tm["t7"]] / twoN[tm["t7"]], xe)
    I7 = Vk[XI["I7"], uq][q]
    E7 = -np.expm1(-r * I7)
    y1tp = np.where(rw.random(nl) < 1 - E7, beta, p)
    fTP, _, _, _, g2 = simulate(Cm, twoN, tw7, xw7, s, q, r, y1tp, p.copy(), rect, rw)
    fF, _, _, _, g3 = simulate(Cm, twoN, tw7, xw7, s, q, r, (1 - E7) * beta + E7 * p, p.copy(), rect, rw)
    tt["win"] = time.time() - t0
    # per-link values
    t0 = time.time()
    re_ = seed(KEY_EV, k)
    vals = {}
    for lab, ff in (("X", fX), ("TP", fTP), ("F", fF)):
        evs = {dn: l5.event_probs(ff[tm["t7"]], ff[tm["t6"]], ff[0], dps[dn], re_) for dn in DESIGNS}
        for ck in CKEY:
            dn, st = ck.split("|")
            vals["%s|%s" % (lab, ck)] = W2 * evs[dn][st] * scs[dn]
    f7, f6, f0 = fX[tm["t7"]], fX[tm["t6"]], fX[0]
    # shifts given the simulated tau-state: allele A rises by at most (x_T - x_tau) D_tau + r L, allele a by at most
    # -(x_T - x_tau) D_tau + r L (section 3); |.| version for the k-push overlap bound
    sA = {w: win[w][0][q] * DX[tm["t%d" % w]] + r * win[w][1][q] for w in (7, 6)}
    sa = {w: -win[w][0][q] * DX[tm["t%d" % w]] + r * win[w][1][q] for w in (7, 6)}
    sabs = {w: np.abs(win[w][0][q] * DX[tm["t%d" % w]]) + r * win[w][1][q] for w in (7, 6)}
    for pk, (a, b, dn) in PFORMS.items():
        ind = (((f7 < a) | (f6 < a)) & (f0 >= b)) | (((1 - f7 < a) | (1 - f6 < a)) & (1 - f0 >= b))
        vals["XP|%s" % pk] = W2 * ind * scs[dn]
        bnd = np.zeros(nl)
        for w, fw in ((7, f7), (6, f6)):
            bnd += (fw < a) * ptail(b - fw - sA[w], Vw[w]) + (1 - fw < a) * ptail(b - (1 - fw) - sa[w], Vw[w])
        vals["BP|%s" % pk] = W2 * bnd * scs[dn]
    # POST HOC C-1 (section 9): the bound sums over both Neolithic dates, N(f7) G_V7(f7 + A7) + N(f6) G_V6(f6 + A6)
    # per allele, as L5b s3's TB did; the registered code had the 6,500 BP term only
    for ck in CKEY:
        dn = ck.split("|")[0]
        for kk in K_OVER:
            tot = np.zeros(nl)
            for w, fw in ((7, f7), (6, f6)):
                a1, a2 = (sA[w], sa[w]) if kk == 1 else (kk * sabs[w], kk * sabs[w])
                tot += eb_lookup(tabs[ck], fw, a1, Vw[w]) + eb_lookup(tabs[ck], 1 - fw, a2, Vw[w])
            vals["B%d|%s" % (kk, ck)] = W2 * scs[dn] * tot
    tt["values"] = time.time() - t0
    # Hansen-Hurwitz per draw
    qd = qj[draws]
    rb = seed(KEY_BOOT, k)
    hh = {key: hh_stats(np.bincount(dr, v, minlength=mdraw), qd, rb) for key, v in vals.items()}
    # mechanism (stage D as a check)
    jump = np.maximum.reduce([np.abs(f7 - f6), np.abs(f6 - f0), np.abs(f7 - f0)])
    fnet = np.maximum.reduce([np.abs(x0q - x7q), np.abs(x0q - x6q), np.abs(x6q - x7q)])
    tight = r * Vk[XI["IE"], uq][q] <= 1.0
    excess = (np.abs(f0 - f7) - np.abs(x0q - x7q)[q])[tight]
    mech = dict(max_jump=float(jump.max()) if nl else 0.0, n_jump_ge_05=int((jump >= 0.5).sum()),
                n_jump_ge_085=int((jump >= 0.85).sum()), max_focal_net=float(fnet.max()) if nq else 0.0,
                tight_links=int(tight.sum()), max_tight_excess=float(excess.max()) if excess.size else None)
    for ck in CKEY:
        v = vals["X|%s" % ck] / qd[dr]
        tot = v.sum()
        mech["share_jump05|%s" % ck] = float(v[jump >= 0.5].sum() / tot) if tot > 0 else None
    tt["total"] = time.time() - tt["start"]
    del tt["start"]
    br = {}
    for dn, st in CANDS:
        c = js["comp"]["D2_tp"][dn][st]
        br["%s|%s" % (dn, st)] = scale * (c["E_hh"] + c["E_f"])
    return dict(meta=dict(demog=dname, mode=mode, s=s, gy=gy, k=k, T_hi=rp["T_hi"], n_wc=rp["n_wc"], n_kept=n,
                          entries=rp["entries"], passes=rp["passes"], npgs=rp["npgs"], scale=scale, mdraw=mdraw,
                          nq=int(nq), nlinks_all=int(nlinks), nlinks_sampled=int(nl), snp_gens=int(gens + g2 + g3),
                          n_late7=int((te <= tm["t7"]).sum()), secs={a: round(b, 2) for a, b in tt.items()},
                          rss_mb=round(rss_mb(), 1), smoke=smoke),
                checks=checks, focal_S=foc_S, focal_P=foc_P, pcb=pcb, pcb_1date=pcb_1date, bound_dates=[7, 6],
                hh=hh, mech=mech,
                overlap=dict(k_tight=k_tight, links_per_snp=links_per_snp), bracket=br)


# ------------------------------------------------------------------------------------------------ tasks
def task(a):
    dname, mode, s, outdir, sz, mdraw, tabfn, smoke = a
    fn = os.path.join(outdir, "l5c_%s.json" % cname(dname, mode, s))
    if os.path.exists(fn) and not smoke:
        return fn, None
    tabs = load_tabs(tabfn)
    t0 = time.time()
    res = run_cell(dname, mode, s, sz, mdraw, tabs, smoke=smoke)
    extra = None
    if smoke:
        t1 = time.time()
        replay(dname, mode, s, sz, passfn=c1a.run_pass_c)
        extra = dict(c1a_pass=round(time.time() - t1, 2))
    with open(fn + ".tmp", "w") as f:
        json.dump(res, f, default=_json_np)  # POST HOC bug fix 2026-12-11, see _json_np
    os.replace(fn + ".tmp", fn)
    m = res["meta"]
    info = dict(cell=cname(dname, mode, s), wall=round(time.time() - t0, 1), secs=m["secs"], rss_mb=m["rss_mb"],
                snp_gens=m["snp_gens"], checks=res["checks"])
    if extra:
        info.update(extra)
        info["ratio_pass"] = round(m["secs"]["pass1"] / max(extra["c1a_pass"], 1e-3), 2)
    print("done %s" % json.dumps(info), flush=True)
    return fn, info


def c1a_meta(dname, mode, s):
    return l5b.c1a_json(dname, mode, s)["meta"]


def is_heavy(dname, mode, s):
    m = c1a_meta(dname, mode, s)
    return m["n_kept"] > 60_000 or m["entries"] > 3e8


def run_pool(cells, outdir, sz, mdraw, tabfn, workers, smoke=False):
    import multiprocessing as mp
    cost = {c: c1a_meta(*c[:3])["secs_l5"] for c in cells}
    pending = sorted(cells, key=lambda c: -cost[c])
    heavy = {c: is_heavy(*c[:3]) for c in cells}
    running, infos, ok = {}, [], True
    with mp.get_context("forkserver").Pool(workers, maxtasksperchild=1) as pool:
        while pending or running:
            nh_ = sum(heavy[c] for c in running)
            for c in list(pending):
                if len(running) >= workers:
                    break
                if heavy[c] and nh_ >= HEAVY_MAX:
                    continue
                running[c] = pool.apply_async(task, ((c[0], c[1], c[2], outdir, sz, mdraw, tabfn, smoke),))
                pending.remove(c)
                nh_ += heavy[c]
            for c in list(running):
                if running[c].ready():
                    try:
                        infos.append(running[c].get()[1])
                    except Exception as ex:
                        ok = False
                        print("FAILED %s: %r" % (cname(*c[:3]), ex), flush=True)
                    del running[c]
            time.sleep(1.0)
    return ok, infos


# ------------------------------------------------------------------------------------------------ validations
def focal_paths(R, twoN, s, T, u0, rng):
    C = np.zeros((T + 1, R), np.int64)
    C[T] = int(round(u0 * twoN))
    x = np.full(R, C[T, 0] / twoN)
    for t in range(T, 0, -1):
        nn = rng.binomial(twoN, sel(x, s))
        C[t - 1] = nn
        x = nn / twoN
    return C


def v_neutral(R=40_000):
    ok = True
    twoN, T = 1000, 200
    for i, r in enumerate((0.0, 0.01)):
        rng = seed(KEY_VAL, 1, i)
        C = focal_paths(R, twoN, 0.0, T, 0.5, rng)
        tN = np.full(T + 1, twoN)
        te, xe = np.full(R, T), np.full(R, C[T, 0] / twoN)
        q = np.arange(R)
        y1, y0 = np.full(R, 0.8), np.full(R, 0.2)
        f0 = 0.5 * 0.8 + 0.5 * 0.2
        rec, _, _, _, _ = simulate(C, tN, te, xe, 0.0, q, np.full(R, r), y1, y0, (0,), rng)
        fT = rec[0]
        vexp = f0 * (1 - f0) * (1 - (1 - 1.0 / twoN) ** T)
        mean_ok = abs(fT.mean() - f0) <= 4 * fT.std() / math.sqrt(R)
        var_ok = abs(fT.var() / vexp - 1) <= 0.06
        ok &= mean_ok and var_ok
        print("  V-neutral r=%g: mean %.4f (f0 %.2f) %s; var %.5f vs WF %.5f %s" % (
            r, fT.mean(), f0, "ok" if mean_ok else "FAIL", fT.var(), vexp, "ok" if var_ok else "FAIL"), flush=True)
    return ok


def v_ld(R=20_000):
    rng = seed(KEY_VAL, 2, 0)
    twoN, T, r = 2000, 100, 0.02
    C = np.full((T + 1, R), twoN // 2, np.int64)
    tN = np.full(T + 1, twoN)
    te, xe = np.full(R, T), np.full(R, 0.5)
    q = np.arange(R)
    _, _, y1, y0, _ = simulate(C, tN, te, xe, 0.0, q, np.full(R, r), np.ones(R), np.zeros(R), (0,), rng)
    D = y1 - y0
    tgt = (1 - r) ** T
    ok1 = abs(D.mean() - tgt) <= 4 * D.std() / math.sqrt(R)
    C2 = focal_paths(2000, 2000, 0.05, 150, 0.2, rng)
    tN2 = np.full(151, 2000)
    rec, _, _, _, _ = simulate(C2, tN2, np.full(2000, 150), np.full(2000, C2[150, 0] / 2000), 0.05, np.arange(2000),
                            np.zeros(2000), np.ones(2000), np.zeros(2000), (100, 50, 0), rng)
    ok2 = all(np.array_equal(rec[t], C2[t] / 2000) for t in (100, 50, 0))
    print("  V-LD: mean D_T %.4f vs (1-r)^T %.4f %s; r = 0 tracking %s" % (D.mean(), tgt, "ok" if ok1 else "FAIL",
                                                                         "ok" if ok2 else "FAIL"), flush=True)
    return ok1 and ok2


def v_cond_setting(i, twoN, s, T, u0, y1v, y0v, r, keep, R, zs=(0.05, 0.1, 0.15, 0.2, 0.3), teeth=False):
    """y1v, y0v: numbers, or None for independent U(0, 1) initial class frequencies per path."""
    rng = seed(KEY_VAL, 3, i)
    C = focal_paths(R, twoN, s, T, u0, rng)
    kept = np.flatnonzero(C[0] / twoN >= keep)
    Ck = C[:, kept]
    nk = kept.size
    tN = np.full(T + 1, twoN)
    te, xe = np.full(nk, T), np.full(nk, Ck[T, 0] / twoN)
    q = np.arange(nk)
    rr = np.full(nk, r)
    y1i = rng.random(nk) if y1v is None else np.full(nk, y1v)
    y0i = rng.random(nk) if y0v is None else np.full(nk, y0v)
    rec, recD, _, _, _ = simulate(Ck, tN, te, xe, s, q, rr, y1i, y0i, (T, 0), rng)
    fs_, fT = rec[T], rec[0]
    xT = Ck[0] / twoN
    L, S1, S0, xtau = window_stats(Ck, tN, te, xe, s, T, xT)
    shift = {1: (xT - xtau) * recD[T] + rr * L, -1: -(xT - xtau) * recD[T] + rr * L}
    Vc = xT ** 2 * S1 + (1 - xT) ** 2 * S0
    ok, tb_fail = True, False
    dlt, Vtb = T * s / 8.0, T / (4.0 * twoN)
    for z in zs:
        bnd = float(np.mean(ptail(np.full(nk, z), Vc)))
        for sgn in (1, -1):
            emp = float(np.mean(sgn * (fT - fs_) >= shift[sgn] + z))
            good = emp <= bnd + 3 * math.sqrt(max(emp * (1 - emp), 1e-12) / nk)
            ok &= good
            print("  V-cond[%d] z=%.2f dir %+d: kept %d, empirical %.4f, PCB mean bound %.4f %s" % (
                i, z, sgn, nk, emp, bnd, "ok" if good else "FAIL"), flush=True)
        empT = float(np.mean(fT - fs_ >= dlt + z))
        bT = math.exp(-z * z / (2 * Vtb))
        f_ = empT > bT + 3 * math.sqrt(max(empT * (1 - empT), 1e-12) / nk)
        tb_fail |= f_
        print("  V-cond[%d] z=%.2f TB (unconditioned bound) on kept: %.4f vs %.4f %s" % (
            i, z, empT, bT, "exceeded" if f_ else "held"), flush=True)
    if teeth:
        print("  V-cond[%d] teeth (TB must fail on kept paths): %s" % (i, "ok" if tb_fail else "FAIL"), flush=True)
        ok &= tb_fail
    return ok


def v_cond2_setting(i, twoN, s, T, T6, u0, y1v, y0v, r, keep, R, n7=311, n6=266, m=10, teeth=False):
    """POST HOC C-1 (section 9): V-cond with Day-type sampling at two dates.  Dates tau7 = T (start) and tau6 = T6;
    pooled Neolithic sample Bin(n7, f7) + Bin(n6, f6), event freq < 0.5 (Z50); modern part M(b) = b^m.  On kept paths
    the exact pooled quantity mean[Npool(f7, f6) M(f_T)] (both alleles; sampling integrated exactly) must be <= the
    two-date bound mean[sum_tau N(f_tau) G_tau(f_tau + A_tau)] + 3 SE (paired), N(u) = P(Bin(n7 + n6, u) < 0.5),
    G_tau(v) = min_z [M(min(1, v + z)) + exp(-z^2 / 2Vc_tau)] over z in 201 points of [0, 1].  Teeth: the registered
    one-date form (tau6 term only) must FAIL in setting 0, else the test has no power against C-1."""
    from scipy.stats import binom
    rng = seed(KEY_VAL, 6, i)
    C = focal_paths(R, twoN, s, T, u0, rng)
    kept = np.flatnonzero(C[0] / twoN >= keep)
    Ck = C[:, kept]
    nk = kept.size
    tN = np.full(T + 1, twoN)
    te, xe = np.full(nk, T), np.full(nk, Ck[T, 0] / twoN)
    rr = np.full(nk, r)
    y1i = rng.random(nk) if y1v is None else np.full(nk, y1v)
    y0i = rng.random(nk) if y0v is None else np.full(nk, y0v)
    rec, recD, _, _, _ = simulate(Ck, tN, te, xe, s, np.arange(nk), rr, y1i, y0i, (T, T6, 0), rng)
    xT, fT = Ck[0] / twoN, rec[0]
    nn = n7 + n6
    kmax = math.ceil(0.5 * nn) - 1
    k7 = np.arange(n7 + 1)
    zg = np.linspace(0.0, 1.0, 201)
    M = lambda b: np.power(np.clip(b, 0.0, 1.0), m)
    N1 = lambda u: binom.cdf(kmax, nn, u)

    def npool(a, b):
        return np.sum(binom.pmf(k7[None, :], n7, a[:, None]) * binom.cdf(kmax - k7[None, :], n6, b[:, None]), 1)

    def G(v, Vc):
        g = np.full(v.size, np.inf)
        for z in zg:
            g = np.minimum(g, M(np.minimum(1.0, v + z)) + ptail(np.full(v.size, z), Vc))
        return np.minimum(g, 1.0)

    f7, f6 = rec[T], rec[T6]
    lhs = npool(f7, f6) * M(fT) + npool(1 - f7, 1 - f6) * M(1 - fT)
    term = {}
    for Tw, fw in ((T, f7), (T6, f6)):
        L, S1, S0, xtau = window_stats(Ck, tN, te, xe, s, Tw, xT)
        sp = (xT - xtau) * recD[Tw] + rr * L
        sm = -(xT - xtau) * recD[Tw] + rr * L
        Vc = xT ** 2 * S1 + (1 - xT) ** 2 * S0
        term[Tw] = N1(fw) * G(fw + sp, Vc) + N1(1 - fw) * G(1 - fw + sm, Vc)
    out = {}
    for lab, bnd in (("two-date", term[T] + term[T6]), ("one-date", term[T6])):
        d = lhs - bnd
        se = float(d.std(ddof=1) / math.sqrt(nk)) if nk > 1 else float("inf")
        out[lab] = float(d.mean()) <= 3 * se
        print("  V-cond2[%d] kept %d: pooled %.4g vs %s bound %.4g (mean diff %.3g, 3 SE %.3g) %s" % (
            i, nk, float(lhs.mean()), lab, float(bnd.mean()), float(d.mean()), 3 * se,
            "held" if out[lab] else "exceeded"), flush=True)
    ok = out["two-date"]
    if teeth:
        print("  V-cond2[%d] teeth (one-date form must fail): %s" % (i, "ok" if not out["one-date"] else "FAIL"),
              flush=True)
        ok &= not out["one-date"]
    return ok


def v_cond(R1=200_000, R2=100_000):
    a = v_cond_setting(0, 400, 0.05, 40, 0.3, 1.0, 0.0, 0.01, 0.9, R1, teeth=True)
    b = v_cond_setting(1, 1000, 0.02, 60, 0.4, 1.0, 0.2, 0.005, 0.6, R2)
    c = v_cond_setting(2, 400, 0.05, 40, 0.3, None, None, 0.02, 0.9, R1)
    # POST HOC C-1 (section 9): the two-date bound with Day-type pooled sampling; own seeds, so the three registered
    # settings above consume their streams exactly as before
    a2 = v_cond2_setting(0, 400, 0.05, 40, 20, 0.3, 1.0, 0.0, 0.01, 0.9, R1, teeth=True)
    b2 = v_cond2_setting(1, 1000, 0.02, 60, 30, 0.4, 1.0, 0.2, 0.005, 0.6, R2)
    c2 = v_cond2_setting(2, 400, 0.05, 40, 20, 0.3, None, None, 0.02, 0.9, R1)
    print("  V-cond2 (two-date bound, post hoc C-1): %s" % ("PASS" if a2 and b2 and c2 else "FAIL"), flush=True)
    return a and b and c and a2 and b2 and c2


def v_tab(tabs):
    ok = True
    rng = seed(KEY_VAL, 4, 0)
    for ck, t in tabs.items():
        T = t["T"]
        mono = bool(np.all(np.diff(T, axis=0) >= -1e-15) and np.all(np.diff(T, axis=1) >= -1e-15))
        u, A, V = rng.random(2000), rng.random(2000) * 0.5, np.exp(rng.uniform(math.log(1e-6), 0, 2000))
        cons = bool(np.all(sup_lookup(t, A, V) >= eb_lookup(t, u, A, V) - 1e-15))
        ok &= mono and cons
        print("  V-tab %s: monotone %s, sup >= value %s" % (ck, mono, cons), flush=True)
    return ok


def v_replay_small(sz=None, cells=(("const1e4", "hard", 3e-3), ("const1e4", "standing", 3e-3),
                                   ("Nelson", "hard", 1e-2), ("Gravel", "standing", 1e-3))):
    sz = sz or l5b.D_SIZES
    ok = True
    for dname, mode, s in cells:
        a = replay(dname, mode, s, sz)
        b = replay(dname, mode, s, sz, passfn=c1a.run_pass_c)
        same = a["n_wc"] == b["n_wc"] and a["entries"] == b["entries"] and a["passes"] == b["passes"]
        for Va, Vb in zip(a["Vs"], b["Vs"]):
            same &= Va.shape[1] == Vb.shape[1] and np.array_equal(Va[:NC], Vb, equal_nan=True)
        ok &= same
        print("  V-replay %s %s s=%g: kept %d, n_wc %d: %s" % (dname, mode, s, sum(V.shape[1] for V in a["Vs"]),
                                                              a["n_wc"], "identical" if same else "MISMATCH"),
              flush=True)
    return ok


def v_keys():
    for dname, mode, s, role in CELLS:
        l5b.c1a_json(dname, mode, s)
    vr = True
    for dname, val in l5b.PH2_PRINTED.items():
        r = l5b.c1a_json(dname, "hard", 1e-3)
        c = r["comp"]["D2_tp"]["v62"]["Z50"]
        e = F_DAY * (c["E_hh"] + c["E_f"]) / r["meta"]["n_wc"]
        vr &= abs(e - val) <= 1e-3 * val
    print("  V-keys: %d C1a jsons, PH-2 figures within 0.1%%: %s" % (len(CELLS), vr), flush=True)
    return vr


def brk_precheck():
    out = {}
    for s in S_WEAK:
        vals = []
        for d in MAIN:
            for mo in MODES:
                r = l5b.c1a_json(d, mo, s)
                vals.append(max(F_DAY * (r["comp"]["D2_tp"][dn][st]["E_hh"] + r["comp"]["D2_tp"][dn][st]["E_f"])
                                / r["meta"]["n_wc"] for dn, st in CANDS))
        out[s] = (min(vals), band(vals, vals))
    return out


# ------------------------------------------------------------------------------------------------ analyse
def band(lx, ub):
    day = all(v >= HI for v in lx)
    crit = all(v <= LO for v in ub)
    return "CONFLICT" if day and crit else "DAY" if day else "CRITIC" if crit else "MIXED"


def lim(c, key, side, ci):
    h = c["hh"][key]
    z = ZQ[ci]
    plo, phi = PQ[ci]
    if side == "lo":
        return min(h["est"] - z * h["se"], h["p%d" % plo])
    return max(h["est"] + z * h["se"], h["p%d" % phi])


def reading_vals(c, rd, ci, kover=1):
    sc = c["meta"]["scale"]
    if rd == "Rd-S":
        lx = max(sc * (lim(c, "X|%s" % ck, "lo", ci) + c["focal_S"][ck]) for ck in CKEY)
        ub = max(sc * (lim(c, "B%d|%s" % (kover, ck), "hi", ci) + c["focal_S"][ck]) for ck in CKEY)
    elif rd in READ_P:
        lx = max(sc * (lim(c, "XP|%s" % pk, "lo", ci) + c["focal_P"][pk]) for pk in READ_P[rd])
        ub = max(sc * (lim(c, "BP|%s" % pk, "hi", ci) + c["focal_P"][pk]) for pk in READ_P[rd])
    else:
        lx = ub = max(sc * c["focal_S"][ck] for ck in CKEY)
    return lx, ub


def cell_valid(c):
    if not all(c["checks"].values()):
        return False
    sc = c["meta"]["scale"]
    for ck in CKEY:
        if c["hh"]["X|%s" % ck]["est"] > lim(c, "B1|%s" % ck, "hi", "ci95") + 1e-300:
            return False
    return True


def analyse(outdir):
    cells = {}
    for dname, mode, s, role in CELLS:
        fn = os.path.join(outdir, "l5c_%s.json" % cname(dname, mode, s))
        if os.path.exists(fn):
            with open(fn) as f:
                cells[(dname, mode, s)] = json.load(f)
    get = cells.get
    RDS = ["Rd-S", "Rd-P-fix", "Rd-P-90", "Rd-F"]
    print("== cells present: %d of %d" % (len(cells), len(CELLS)))
    print("== validations per cell (replay_meta, path, links; V-order)")
    for key, c in sorted(cells.items(), key=lambda kv: (kv[0][2], kv[0][0], kv[0][1])):
        print("  %-34s %s V-order %s" % (cname(*key), c["checks"], cell_valid(c)))
    pos = [get(("const1e4", "hard", s)) for s in S_POS]
    vpos = all(c is not None and cell_valid(c) and reading_vals(c, "Rd-S", "ci95")[0] >= HI for c in pos)
    for s, c in zip(S_POS, pos):
        if c is not None:
            print("  V-pos s=%g: L_X (S*) %.4g" % (s, reading_vals(c, "Rd-S", "ci95")[0]))
    print("V-pos: %s" % ("PASS" if vpos else "FAIL"))
    res = {}
    for s in S_WEAK:
        main = [get((d, mo, s)) for d in MAIN for mo in MODES]
        gyc = [get((GY20.get(d, d), mo, s)) for d in MAIN for mo in MODES]
        r_s = {}
        for rd in RDS:
            if any(c is None for c in main):
                r_s[rd] = dict(label="INCOMPLETE")
                continue
            if not all(cell_valid(c) for c in main):
                r_s[rd] = dict(label="INVALID")
                continue
            lv = [reading_vals(c, rd, "ci95") for c in main]
            base = band([a for a, b in lv], [b for a, b in lv])
            l99 = [reading_vals(c, rd, "ci99") for c in main]
            sens = {"ci99": band([a for a, b in l99], [b for a, b in l99])}
            if any(c is None for c in gyc):
                sens["gy20"] = "NOT RUN"
            elif not all(cell_valid(c) for c in gyc):
                sens["gy20"] = "INVALID"
            else:
                lg = [reading_vals(c, rd, "ci95") for c in gyc]
                sens["gy20"] = band([a for a, b in lg], [b for a, b in lg])
            r_s[rd] = dict(label=base, sens=sens, sensitive=any(v != base for v in sens.values()),
                           incomplete=sens["gy20"] in ("NOT RUN", "INVALID"),
                           min_lx=min(a for a, b in lv), max_ub=max(b for a, b in lv))
            print("s=%-6g %-9s %-9s L_X min %.4g  U_B max %.4g  sens %s" % (
                s, rd, base, r_s[rd]["min_lx"], r_s[rd]["max_ub"], sens))
        kstar = None
        if all(c is not None and cell_valid(c) for c in main):
            for kk in K_OVER:
                if max(reading_vals(c, "Rd-S", "ci95", kk)[1] for c in main) > LO:
                    kstar = kk
                    break
            ktight = max(c["overlap"]["k_tight"] for c in main)
            lps = max(c["overlap"]["links_per_snp"] for c in main)
            bounded = kstar is None or ktight < kstar
            print("s=%-6g overlap: k* %s, max k_tight %.3g, max weighted links per panel SNP %.3g -> %s" % (
                s, ">10" if kstar is None else kstar, ktight, lps, "bounded" if bounded else "independent sweeps"))
        else:
            ktight, bounded = None, False
        agree = len({r_s[rd]["label"] for rd in ("Rd-S", "Rd-P-fix", "Rd-P-90")}) == 1
        lab = r_s["Rd-S"]["label"]
        settled = (agree and lab in ("DAY", "CRITIC", "MIXED") and vpos and
                   not any(r_s[rd].get("sensitive") or r_s[rd].get("incomplete") for rd in ("Rd-S", "Rd-P-fix",
                                                                                              "Rd-P-90")))
        res[s] = dict(readings=r_s, agree=agree, settled=settled, label=lab if settled else None, kstar=kstar,
                      ktight=ktight, bounded=bounded)
        print("s=%-6g readings agree: %s; settled: %s%s" % (s, agree, settled, (" -> %s" % lab) if settled else ""))
    # PH-2 and the B10 brackets
    print("== PH-2 (bracket Z50 v62, hard, s = 1e-3) against the explicit count and the bound")
    ph2 = {}
    for d in MAIN:
        c = get((d, "hard", 1e-3))
        if c is None or not cell_valid(c):
            ph2[d] = "N/A"
            continue
        sc = c["meta"]["scale"]
        br = c["bracket"]["v62|Z50"]
        ub = sc * (lim(c, "B1|v62|Z50", "hi", "ci95") + c["focal_S"]["v62|Z50"])
        lx = sc * (lim(c, "X|v62|Z50", "lo", "ci95") + c["focal_S"]["v62|Z50"])
        ex = sc * (c["hh"]["X|v62|Z50"]["est"] + c["focal_S"]["v62|Z50"])
        tp = sc * (c["hh"]["TP|v62|Z50"]["est"] + c["focal_S"]["v62|Z50"])
        pc = sc * (c["pcb"]["v62|Z50"] + c["focal_S"]["v62|Z50"])
        ph2[d] = "EXCLUDED" if br > ub else ("CONFIRMED" if lx >= 1.0 else "ALLOWED")
        print("  %-9s bracket %.4g  E_X %.4g (L %.4g)  E_X^TP %.4g  U_B %.4g  PCB %.4g  ratio bracket/U_B %.4g -> %s"
              % (d, br, ex, lx, tp, ub, pc, br / ub if ub > 0 else float("inf"), ph2[d]))
    b10 = []
    for s in (1e-3, 3e-3):
        for d in MAIN:
            for mo in MODES:
                c = get((d, mo, s))
                if c is None or not cell_valid(c):
                    continue
                ub = c["meta"]["scale"] * (lim(c, "B1|blog|B10", "hi", "ci95") + c["focal_S"]["blog|B10"])
                b10.append((cname(d, mo, s), c["bracket"]["blog|B10"], ub))
    if b10:
        print("  B10 blog brackets at s <= 3e-3: %d of %d above U_B; min ratio %.4g" % (
            sum(b > u for _, b, u in b10), len(b10), min(b / u if u > 0 else float("inf") for _, b, u in b10)))
    # per-cell table
    print("== per main cell (S* over candidates; cell totals incl. focal): E_X est, L_X, U_B, PCB, E_X^TP, E_X^F")
    for s in S_WEAK:
        for d in MAIN:
            for mo in MODES:
                c = get((d, mo, s))
                if c is None:
                    continue
                sc = c["meta"]["scale"]
                f = lambda key, ck: sc * (c["hh"]["%s|%s" % (key, ck)]["est"] + c["focal_S"][ck])
                lx, ub = reading_vals(c, "Rd-S", "ci95")
                print("  %-30s E_X %.3g  L_X %.3g  U_B %.3g  PCB %.3g  TP %.3g  F %.3g  mech %s" % (
                    cname(d, mo, s), max(f("X", ck) for ck in CKEY), lx, ub,
                    max(sc * (c["pcb"][ck] + c["focal_S"][ck]) for ck in CKEY), max(f("TP", ck) for ck in CKEY),
                    max(f("F", ck) for ck in CKEY),
                    {k2: c["mech"][k2] for k2 in ("max_jump", "n_jump_ge_085", "max_focal_net")}))
    # predictions
    print("== predictions")
    allc = lambda pred: all(pred(get((d, mo, s))) for d in MAIN for mo in MODES for s in (1e-3, 3e-3)
                            if get((d, mo, s)) is not None)
    exs = lambda c: max(c["meta"]["scale"] * (c["hh"]["X|%s" % ck]["est"] + c["focal_S"][ck]) for ck in CKEY)
    lab = lambda s, rd: res[s]["readings"][rd]["label"]
    hard13 = [get((d, "hard", 1e-3)) for d in MAIN]
    day = (all(c is not None and reading_vals(c, "Rd-S", "ci95")[0] >= HI for c in hard13) and
           lab(1e-3, "Rd-S") != "CRITIC")
    crit = (all(lab(s, rd) == "CRITIC" for s in (1e-3, 3e-3) for rd in ("Rd-S", "Rd-P-fix", "Rd-P-90")) and
            all(v == "EXCLUDED" for v in ph2.values()))
    sc_ = lambda b: "hit" if b else "MISS"
    print("Day side: %s" % sc_(day))
    print("Critic side: %s" % sc_(crit))
    a1 = allc(lambda c: exs(c) < 0.01)
    a2 = lab(1e-3, "Rd-S") == "CRITIC" and lab(3e-3, "Rd-S") == "CRITIC"
    a3 = lab(1e-2, "Rd-S") == "MIXED"
    a4 = lab(1e-3, "Rd-P-90") == "CRITIC"
    a5 = allc(lambda c: c["mech"]["max_jump"] < 0.5 and c["mech"]["n_jump_ge_085"] == 0)
    a6 = vpos
    a7 = True
    for d in MAIN:
        c = get((d, "hard", 1e-3))
        if c is None:
            a7 = False
            continue
        ub = c["meta"]["scale"] * (lim(c, "B1|v62|Z50", "hi", "ci95") + c["focal_S"]["v62|Z50"])
        a7 &= c["bracket"]["v62|Z50"] >= 10 * ub
    a8 = all(c is not None and max(c["meta"]["scale"] * (c["hh"]["TP|%s" % ck]["est"] + c["focal_S"][ck])
                                   for ck in CKEY) < 0.1 for c in hard13)
    a9 = any(c is not None and max(c["meta"]["scale"] * (c["pcb"][ck] + c["focal_S"][ck]) for ck in CKEY) > LO
             for c in [get((d, mo, 1e-3)) for d in MAIN for mo in MODES])
    a10 = res[1e-3]["kstar"] is None or (res[1e-3]["kstar"] >= 3 and res[1e-3]["bounded"])
    for i, v in enumerate((a1, a2, a3, a4, a5, a6, a7, a8, a9, a10), 1):
        print("A%d: %s" % (i, sc_(v)))
    # proposed moves
    print("== proposed moves (the lead rules; mirror table of docstring s6)")
    val = {"DAY": "`supported` (scoped)", "CRITIC": "`contradicted` (scoped; value unchanged)",
           "MIXED": "`contested` (scoped)"}
    for row, ss in (("R-a", [1e-3]), ("R-b", S_WEAK)):
        st = [res[s] for s in ss]
        if not all(x["settled"] for x in st):
            print("  %s: no move (unsettled at s = %s); every reading's label above; lead rules under RD" % (
                row, [s for s, x in zip(ss, st) if not x["settled"]]))
            continue
        labs = {x["label"] for x in st}
        v = val[labs.pop()] if len(labs) == 1 else "`contested` (scoped)"
        scope = "" if all(x["bounded"] for x in st) else "; assumes independent sweeps (as R-d)"
        print("  %s: %s%s" % (row, v, scope))
    if all(res[s]["settled"] and res[s]["label"] == "DAY" for s in S_WEAK):
        print("  C field: DAY settled at all three s -> proposed: the lead re-derives R-c")
    else:
        print("  C field: no move; C1, C1a: no move")
    if all(v == "EXCLUDED" for v in ph2.values()):
        print("  PH-2: all four EXCLUDED -> 'Both / the audit's own errors'")
    elif all(v == "CONFIRMED" for v in ph2.values()):
        print("  PH-2: all four CONFIRMED -> supported by the explicit count (Day side)")
    else:
        print("  PH-2: stays open (%s)" % ph2)


# ------------------------------------------------------------------------------------------------ stages
def localsmoke():
    import tempfile
    t0 = time.time()
    print("localsmoke: code paths at tiny sizes (values discarded), validations at reduced replicates, synthetic "
          "reachability", flush=True)
    v_keys()
    print("  BRK pre-check (C1a bracket cell totals, S*): %s" % {s: (round(v, 3), b) for s, (v, b) in
                                                                    brk_precheck().items()}, flush=True)
    t1 = time.time()
    vg_s = VG[::10]
    tabs = build_tabs(vg_s)
    print("  tables at %d of %d V points: %.1fs (full: about %.0fs)" % (vg_s.size, VG.size, time.time() - t1,
                                                                         (time.time() - t1) * VG.size / vg_s.size),
          flush=True)
    t1 = time.time()
    ok_t = v_tab(tabs)
    t1 = time.time()
    v_replay_small(l5b.TINY_SIZES, cells=(("const1e4", "hard", 3e-3), ("const1e4", "standing", 3e-3)))
    print("  V-replay (tiny) %.1fs" % (time.time() - t1), flush=True)
    t1 = time.time()
    v_neutral(R=8_000)
    v_ld(R=4_000)
    print("  V-neutral, V-LD (reduced replicates) %.1fs" % (time.time() - t1), flush=True)
    t1 = time.time()
    v_cond(R1=40_000, R2=20_000)
    print("  V-cond (reduced replicates) %.1fs" % (time.time() - t1), flush=True)
    # synthetic reachability of CRITIC: per-link E_B at synthetic tau-states with the real call-count tables
    tz = tabs["v62|Z50"]
    for f6, A, V in ((0.6, 0.0, 0.0035), (0.6, 0.005, 0.0035), (0.6, 0.03, 0.0035), (0.6, 0.10, 0.0035),
                     (0.75, 0.05, 0.0035), (0.6, 0.03, 0.0002)):
        e = float(eb_lookup(tz, np.array([f6]), A, V)[0] + eb_lookup(tz, np.array([1 - f6]), A, V)[0])
        print("  synthetic E_B Z50 v62: f6 %.2f shift %.3f Vc %.4g -> per link %.3g; x 1e8 weighted links %.3g" % (
            f6, A, V, e, e * 1e8), flush=True)
    # end-to-end code path, tiny sizes, values discarded
    t1 = time.time()
    tmp = tempfile.mkdtemp(prefix="l5c_smoke_")
    tabfn = os.path.join(tmp, "tabs.npz")
    save_tabs(tabs, tabfn)
    so = sys.stdout
    stat = {}
    for c in (("const1e4", "hard", 3e-3), ("const1e4", "standing", 3e-3)):
        t2 = time.time()
        try:
            sys.stdout = open(os.devnull, "w")
            _, info = task((c[0], c[1], c[2], tmp, l5b.TINY_SIZES, 20, tabfn, True))
            stat[cname(*c)] = ("ok", round(time.time() - t2, 1), info["checks"])
        except Exception as ex:
            stat[cname(*c)] = ("FAIL %r" % (ex,), round(time.time() - t2, 1))
        finally:
            sys.stdout.close()
            sys.stdout = so
    try:
        sys.stdout = open(os.devnull, "w")
        analyse(tmp)
        stat["analyse"] = "ok"
    except Exception as ex:
        stat["analyse"] = "FAIL %r" % (ex,)
    finally:
        sys.stdout.close()
        sys.stdout = so
    for fn in os.listdir(tmp):
        os.remove(os.path.join(tmp, fn))
    os.rmdir(tmp)
    print("  end-to-end tiny cells (values discarded): %s (%.1fs)" % (stat, time.time() - t1), flush=True)
    print("localsmoke total %.1fs, peak RSS %.0f MB" % (time.time() - t0, rss_mb()), flush=True)


def hostsmoke(workers, outdir):
    import resource
    os.makedirs(outdir, exist_ok=True)
    t0 = time.time()
    tabs = build_tabs()
    tabfn = os.path.join(outdir, "l5c_tables_smoke.npz")
    save_tabs(tabs, tabfn)
    print("tables %.1fs, %.0f MB file" % (time.time() - t0, os.path.getsize(tabfn) / 2 ** 20), flush=True)
    t1 = time.time()
    ok, infos = run_pool(CELLS, outdir, l5.SMOKE_SIZES, 40, tabfn, workers, smoke=True)
    print("hostsmoke cells %s in %.1fs; children peak RSS %.0f MB; total %.1fs" % (
        "ok" if ok else "FAILED", time.time() - t1,
        resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024, time.time() - t0), flush=True)
    return ok


def _anchor(a):
    dname, mode, s = a
    t0 = time.time()
    rp = replay(dname, mode, s, l5.SIZES)
    jm = c1a_meta(dname, mode, s)
    n = sum(V.shape[1] for V in rp["Vs"])
    same = rp["n_wc"] == jm["n_wc"] and n == jm["n_kept"] and rp["entries"] == jm["entries"]
    return dict(cell=cname(dname, mode, s), secs=time.time() - t0, rss_mb=rss_mb(), replay_meta=same,
                c1a_secs_l5=jm["secs_l5"], n_kept=n)


def _throughput(_):
    rng = seed(KEY_VAL, 9, 0)
    R, T = 100_000, 300
    C = np.full((T + 1, 500), 18_000, np.int64)
    tN = np.full(T + 1, 20_000)
    q = rng.integers(0, 500, R)
    t0 = time.time()
    _, _, _, _, g = simulate(C, tN, np.full(500, T), np.full(500, 0.9), 1e-3, q, rng.random(R) * 1e-3,
                          np.ones(R), rng.random(R), (0,), rng)
    return dict(gens_per_s=g / (time.time() - t0), rss_mb=rss_mb())


def gate(workers, ram_gb, outdir):
    import multiprocessing as mp
    os.makedirs(outdir, exist_ok=True)
    t0 = time.time()
    ok = {}
    ok["V-keys"] = v_keys()
    ok["V-replay"] = v_replay_small()
    ok["V-neutral"] = v_neutral()
    ok["V-LD"] = v_ld()
    ok["V-cond"] = v_cond()
    tabs = build_tabs()
    ok["V-tab"] = v_tab(tabs)
    for k2, v in ok.items():
        print("%s: %s" % (k2, "PASS" if v else "FAIL"), flush=True)
    with mp.get_context("forkserver").Pool(2, maxtasksperchild=1) as pool:
        an = pool.map(_anchor, [("const1e4", "hard", 1e-2), ("Nelson", "standing", 1e-2)])
        thr = pool.map(_throughput, [0])[0]
    for a in an:
        print("  anchor %s: pass 1 %.1fs (C1a secs_l5 %.1f), peak RSS %.0f MB, kept %d, replay vs meta %s" % (
            a["cell"], a["secs"], a["c1a_secs_l5"], a["rss_mb"], a["n_kept"], a["replay_meta"]), flush=True)
    ok["V-replay-full"] = all(a["replay_meta"] for a in an)
    print("V-replay-full (anchors): %s" % ("PASS" if ok["V-replay-full"] else "FAIL"))
    print("  explicit simulation: %.3g SNP-generations/s" % thr["gens_per_s"], flush=True)
    h = max(a["secs"] / max(a["c1a_secs_l5"], 1.0) for a in an)
    base = thr["rss_mb"]
    big = an[1]
    drss = max(big["rss_mb"] - base, 50.0)

    def proj(cells, mdraw):
        w, r = {}, {}
        for c in cells:
            m = c1a_meta(*c[:3])
            lps = m["comp_hh_snps"] / max(m["n_kept"], 1)
            gens = mdraw * 2 * lps * m["T_hi"] * 3
            w[c] = 1.5 * (2 * h * m["secs_l5"] + gens / thr["gens_per_s"] + 60.0)
            r[c] = (base + drss * max(1.0, m["n_kept"] / big["n_kept"]) + mdraw * (m["T_hi"] + 1) * 4 / 2 ** 20 +
                    mdraw * 2 * lps * 8 * 40 / 2 ** 20)
        return w, r

    def makespan(w, W, heavy):
        order = sorted(w, key=lambda c: -w[c])
        free = [0.0] * W
        hv = []
        end = 0.0
        for c in order:
            i = min(range(W), key=lambda j: free[j])
            st = free[i]
            if heavy[c]:
                hv = sorted(hv)
                if len(hv) >= HEAVY_MAX:
                    st = max(st, hv[-HEAVY_MAX])
                hv.append(st + w[c])
            free[i] = st + w[c]
            end = max(end, free[i])
        return end

    cells = list(CELLS)
    mdraw = M_DRAW
    heavy = {c: is_heavy(*c[:3]) for c in cells}
    plan_ok = False
    steps = list(DROP_ORDER) + [("mdraw", 600), ("mdraw", 300)]
    W = workers
    for stp in [None] + steps:
        if stp is not None:
            if stp[0] == "mdraw":
                mdraw = stp[1]
            else:
                cells = [c for c in cells if not (c[3] == stp[0] and c[2] == stp[1])]
        w, r = proj(cells, mdraw)
        hr = sorted((r[c] for c in cells if heavy[c]), reverse=True)[:HEAVY_MAX]
        lr = max([r[c] for c in cells if not heavy[c]] or [0.0])
        W = workers
        while W > 1 and (sum(hr) + max(W - HEAVY_MAX, 0) * lr) > 0.9 * ram_gb * 1024:
            W -= 1
        ms = makespan(w, W, heavy)
        print("  plan step %s: %d cells, M_DRAW %d, W %d, projected makespan %.2f h, peak RSS heavy %s MB, "
              "light %.0f MB" % (stp, len(cells), mdraw, W, ms / 3600, [round(x) for x in hr], lr), flush=True)
        if ms <= WALL_TARGET:
            plan_ok = True
            break
    ok["cost"] = plan_ok
    allok = all(ok.values())
    plan = dict(gate="PASS" if allok else "FAIL", cells=[list(c) for c in cells], mdraw=mdraw, workers=W,
                heavy_max=HEAVY_MAX, h=h, gens_per_s=thr["gens_per_s"], anchors=an, checks=ok)
    with open(os.path.join(outdir, "l5c_plan.json"), "w") as f:
        json.dump(plan, f, indent=1, default=_json_np)  # POST HOC bug fix 2026-12-11, see _json_np
    print("GATE %s (%.1fs)" % ("PASS" if allok else "FAIL", time.time() - t0), flush=True)
    return allok


def _json_np(o):
    """POST HOC bug fix (lead, 2026-12-11 17:15 UTC): the builder gate crashed in json.dump on a numpy bool in
    plan["checks"] after printing only validations, timings and the cost plan (no result value). Serialisation
    only: numpy scalars become Python scalars. No computation, cell, band, seed or prediction changes."""
    if hasattr(o, "item"):
        return o.item()
    if hasattr(o, "tolist"):
        return o.tolist()
    raise TypeError(type(o).__name__)


def run_main(outdir):
    with open(os.path.join(outdir, "l5c_plan.json")) as f:
        plan = json.load(f)
    if plan["gate"] != "PASS":
        sys.exit("gate did not pass; main not run")
    t0 = time.time()
    tabfn = os.path.join(outdir, "l5c_tables.npz")
    if not os.path.exists(tabfn):
        save_tabs(build_tabs(), tabfn)
    print("tables %.1fs" % (time.time() - t0), flush=True)
    cells = [tuple(c) for c in plan["cells"]]
    ok, infos = run_pool(cells, outdir, l5.SIZES, plan["mdraw"], tabfn, plan["workers"])
    print("main %s, %.1fs" % ("done" if ok else "FAILED", time.time() - t0), flush=True)
    return ok


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "localsmoke":
        localsmoke()
    elif cmd == "hostsmoke":
        sys.exit(0 if hostsmoke(int(sys.argv[2]), sys.argv[3]) else 1)
    elif cmd == "gate":
        sys.exit(0 if gate(int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]) else 1)
    elif cmd == "main":
        sys.exit(0 if run_main(sys.argv[2]) else 1)
    elif cmd == "analyse":
        analyse(sys.argv[2])
    else:
        print(__doc__.split("------")[0])
        sys.exit(2)
