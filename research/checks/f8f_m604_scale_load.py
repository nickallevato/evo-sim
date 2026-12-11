r"""F8f: M-604 (the ~230 simultaneous-sweeps cap) at scale and under load.  THROWAWAY research code.
Brief research/checks/briefs/F8f-design.md (d13e1b6), lead addendum MA-31/32/33 (criticality pass a57766a).  Gap: owner.
Follows R4-F8a (review #104, fix pass c76ee7f), which left the 230-cap leg of F2/Gc `contested` because (1) the soft
arm ran only at N = 1000, s = 0.01, one DFE, and (2) the hard arm could not test the cap: its R_int is pinned to 1 by
the re-seeding bookkeeping (fixations = openings - delta n_open), its realised N was 72-303, and its Day band was
reachable only through extinction.  F8f has two arms:
  Arm S (soft, scale): F8a's soft window test at N = 1e4 (M = 20000 gene copies) on the 36.8 M line, at s = 0.01
        (F8a's s), two s brackets (0.003, 0.03) and the F8a exponential DFE, both readings n_mid and n_seg.
  Arm L (hard, load): a capacity metric that CAN show a cap: the largest demand rate lam (a ladder of rungs) at which
        a hard-selected population at a FIXED realised N (ceiling regulation, N = Ncap while it persists) survives,
        and the concurrent sweep count at that rung; human map (36.8 M line) vs free recombination.

SECTION 0. ENGINES AND WHAT WAS CHANGED (nothing existing is edited)
  soft_map_run(): a memory-lean copy of wf_f2.sim's line-map branch (wf_f2 at M = 20000 needs ~K x M x 8 bytes for
    its int64 cumsum and float64 matmul: ~5-15 GB per process at the crossing cells).  Same model, same random-number
    calls in the same order; the recombination mask is built in row chunks of loci (sorted by position, parity carried
    between chunks); rows are updated in place; arrays grow by resize.  With lf_mode = "full" (wf_f2's own fitness
    expression sv @ G) it is BIT-IDENTICAL to wf_f2.sim: validation VS1 below.  Main runs use lf_mode = "chunk"
    (single s: s x column count; DFE: chunked sv @ G), which differs from wf_f2 only by float rounding of the fitness
    sum (VS2 checks the two fitness vectors agree to 1e-9).  Free recombination (control SN) calls wf_f2.sim itself.
  hard_cap_run(): a copy of f8a.hard_map_run (H2's infinite-supply hard branch with F8a's validated map_mask) with
    two switches.  regulation = "K" + supply = "inf" is hard_map_run exactly (BIT-IDENTICAL: validation VL0).
    regulation = "ceiling": J = R x N juveniles (no K cap on juveniles), viability w = exp(-s x n_anc), survivors
    culled uniformly at random down to Ncap; so the realised N is Ncap while R x wbar >= 1 (F8a's realised N was
    K x wbar, 72-303: review C-2).  supply = "inf": a lost copy is re-seeded (Haldane setting, H2/F8a).  supply = sv
    (finite, no re-seeding): a demanded locus with no copies is "waiting"; every individual pays exp(-s) for it; each
    generation it gains one mutant copy with probability 1 - exp(-sv) (sv = mutant copies per waiting locus per
    generation, H2's finite branch value 0.5); a lost copy returns the locus to waiting.
  Why Arm L does not use R_int: in the Haldane demand model a locus closes only by fixing, so throughput equals demand
    until the population fails (F8a C-3).  The cap is therefore measured where it lives: the largest sustainable
    demand and the concurrent count at it.  Load per gen L = -ln wbar; persistence needs L <= ln R.

Run (python -I, one BLAS thread per process, set at import below):
  research/.venv/bin/python -I research/checks/f8f_m604_scale_load.py localsmoke S|L    # workstation, code paths
  research/.venv/bin/python -I research/checks/f8f_m604_scale_load.py reach <name>      # workstation, s4 numbers
  research/.venv/bin/python -I research/checks/f8f_m604_scale_load.py hostsmoke S 6     # na-workhorse (Arm S)
  research/.venv/bin/python -I research/checks/f8f_m604_scale_load.py gate S
  research/.venv/bin/python -I research/checks/f8f_m604_scale_load.py main S auto
  research/.venv/bin/python -I research/checks/f8f_m604_scale_load.py analyse S
  (the same four with L on builder for Arm L)
Outputs (research/checks/results/raw/): f8f_<arm>_<stage>.jsonl (header line with validations, then one line per
finished task, appended; a relaunch skips (label, rep) pairs already present), f8f_<arm>_gate.json,
f8f_<arm>_analysis[_hostsmoke].json.  Seeds: SeedSequence([20261211, crc32(label), rep, stage]).

=====================================================================================================================
1. TARGET CLAIMS (verbatim, with ids and locators)
  F2#q1 = Q25 (Z18167588, The Bernoulli Barrier, pub. 2026-01-04, mod. 2026-01-07, para 6, abstract): "the "active
        zone" of intermediate-frequency alleles imposes a hard limit on pipeline capacity of approximately 230
        simultaneous sweeps."
  Q26 (Z18167588, para 111, s7.8): "Working backward from the constraint, the active zone can sustain approximately
        200–300 simultaneous sweeps before the Bernoulli Barrier compresses variance below the threshold required
        for effective selection."
  Z18167588 s6.1 (para 60 of the held text sources/raw/day/zenodo-18167588.txt, grep-checked 2026-12-11; no Q id
        yet, the operator files it): "Day and Athos (2025a) established that the sum of selection coefficients
        across simultaneously segregating loci cannot exceed s_max ≈ 1.0–2.0. For s = 0.01 per locus, this limits
        parallel fixation to approximately 100–200 loci."  (Same file para 11: "For humans, this limits parallel
        fixation to approximately 100 simultaneous events.")  Day's own load bound; used in Arm L.
  F2#q2 (Good et al. 2017, Nature 551:45, Abstract; critic side): "molecular evolution continues to be characterized
        by signatures of rapid adaptation, with multiple beneficial variants simultaneously competing for dominance
        in each population"
  AR-17b727 (gg4@00:42:17, Gutsick Gibbon relaying a commenter, 2026-10-03; relay, rule U): "Kamura's simple model
        doesn't take recombination into account whereas more elaborate models do and in fact recombination does
        accelerate the rate of beneficial mutations through several means"
  H2a#q1 (Hancock, gg4 t=02:07:18, 2026-10-03; critic side, Arm L): "the cost of selection is only applicable for
        hard selection models where selection's effect is independent of the genotypes"
  F2 claim file l.32 (the audit's falsifier): "R >= 0.5 at human-like parameters falsifies a binding cap of order
        230 for the neutral-plus-beneficial count; R << 0.5 with r = 0.5 and soft selection would support Day."

2. READINGS (rule RD; MA-33).  Every plausible reading of F2#q1 is listed and scored; the audit does NOT fix an
  order among them.  Which reading enters the verdict field (the RD rule says: the reading under which the quote is
  most defensible) and in what order readings are tested is an OPEN OWNER QUESTION (MA-33); F8a's lead ruling put
  (a) in the field for F8a only.
   (a) count = intermediate-frequency loci n_mid (0.1 < p < 0.9), the quote's own words.
   (b) count = segregating sweeping loci n_seg (soft) / n_seg at the cap (hard), "simultaneous sweeps".
   (c) throughput cap: per-locus throughput collapses (R_int < 0.5) once the count reaches ~230.  Scored with (a)
       and with (b) as the count axis in Arm S.  Untestable in Arm L by construction (R_int pinned, s0).
   (d) count cap: no more than ~230 sweeps can run at once.  Arm S: does the count saturate?  Arm L: the count at
       the capacity rung.
  Readings of Day's s_max for Arm L (s6.1 gives no map from s_max to reproductive excess R):
   (i)  multiplicative: survivors e^-L >= 1/R, so s_max = ln R: R = e (s_max 1) and e^2 (s_max 2).
   (ii) additive: w_max / wbar = 1 + s_max <= R: R = 2 (s_max 1) and 3 (s_max 2).  Both are on the grid.

3. MODEL AND GRID (haploid-equivalent genic selection as wf_f2 / H2; s per copy; map 36.8 M = parameters.yaml
  genetic_map_morgans.human_w_b_regime, one line, as F8a s2: it adds linkage at 22 junctions, Day-favourable)
  ARM S (soft_map_run unless stated; 2N*U_b = MU = new beneficial mutations per generation; T = clip(400/k0, Tmin,
  20000), k0 = independent-sites rate MU x E[u(s)]):
    S10  s = 0.01, M = 20000, line36.8, MU in {8, 16, 32, 64, 128, 256, 512, 1024}, 4 reps, burn 3000, Tmin 1500
    S03  s = 0.003, same map, MU in {16, 32, 64}, 3 reps, burn 6000, Tmin 3000 (sojourn ~2.7e3 gens)
    S30  s = 0.03, MU in {16, 32, 64}, 3 reps, burn 2000, Tmin 1500
    SD   exponential DFE, mean 0.01, truncated at s_max 0.1 (F8a arm D; unsourced audit assumption), MU in
         {16, 32, 64}, 3 reps, burn 3000, Tmin 1500
    SP   Day-band positive control: line1.5 (one 1.5 M group), s = 0.01, MU 64, 3 reps, burn 3000, Tmin 1500
    SN   critic-band control: free recombination (wf_f2.sim 'free', unchanged), s = 0.01, MU 64, 3 reps, same gens
    Expected counts (independent sites): n_mid ~ 2 ln 81 x MU = 8.8 MU for every s, so the (a) window [230, 690]
    falls at MU 32-64; n_seg ~ 25-35 MU, so the (b) window falls at MU 8-16.
  ARM L (hard_cap_run, regulation "ceiling", s = 0.01, demand ladder lam_k = 0.04 x 1.25^k, k = 0..12 (0.04-0.58)):
    N = Ncap = 1000 genomes, burn 3000 + T 3000, 4 reps per rung:
      maps {free, line36.8} x R in {2, e, 3, e^2} with supply inf; and R in {2, e^2} also with supply sv = 0.5
      control map clonal (no crossover; Day-band positive control for the map effect) at R = e^2, supply inf
    N = Ncap = 10000, burn 4000 + T 3000, 3 reps, rungs k = 4..10: maps {free, line36.8}, R = e^2, supply inf.
  Persistence: a replicate persists if N >= 20 for all burn + T generations and the open count never exceeds
  max_open = 3000.  A rung persists if >= 3 of 4 (>= 2 of 3) replicates persist.  Capacity rung k* of a series
  (map, N, R, supply) = the largest k such that every rung up to k persists.  Status: "in" (k* inside the ladder),
  "below" (the first rung fails; k* := first - 1), "cens" (every rung persists; k* := last, a lower bound).
  Capacity counts n_mid*, n_seg*, n_open* = means over the persisting replicates at rung k* (the true cap lies
  between rung k* and k* + 1, i.e. within x1.25 of lam*).

4. PREDICTIONS (each can fail; scored by score() below)
  Day side:
    DAY-S   (F2#q1, Q26, read generally): R_int < 0.5 in the 230-690 window at N = 1e4: SUM-D, scored per count
            reading (a) and (b).
    DAY-L   (F2#q1 under hard selection: the active zone imposes the cap): the human map lowers the capacity
            (L-I) and the count at the cap is near 230 (C-in) at Day's own R.
    DAY-61  (s6.1): the count at the hard-selection cap is within 3x of Day's s_max / s (H6-D; low severity, s5).
  Critic side:
    CRIT-S  (F2#q2, AR-17b727, F2 l.32): R_int >= 0.5 in the window: SUM-C, scored per reading (a) and (b).
    CRIT-L  (AR-17b727; H2a#q1 concedes a cost only under hard selection): recombination on the human map adds no
            cap beyond the cost of selection (L-N), and the count at the cap moves with R rather than sitting at a
            fixed 230: n_mid*(e^2) / n_mid*(2) >= 2 on line36.8, supply inf.
    CRIT-61 no sourced critic number for the reproductive ceiling (recorded as "no prediction", not scored).
  Audit's own (numeric):
    PS1  S10: R_int >= 0.80 at MU 32 and at MU 64.  (F8a N = 1000: 0.943, 0.900.)
    PS2  S10: n_mid / MU in [4, 10] at MU 16, 32 and 64.
    PS3  S10: R_int(512) in [0.35, 0.62]; the S10 crossing band is X-same or X-down (no later than F8a's 4791).
    PS4  R_int(S30, 64) < R_int(S10, 64) < R_int(S03, 64)  (interference grows with s at fixed map).
    PS5  SD band S-C (reading a) and R_int(SD, 64) in [0.55, 0.95].
    PS6  SP: R_int + 2 SE < 0.5 with n_mid in [230, 690] (the Day band is reachable at N = 1e4).
    PS7  SN: R_int - 2 SE >= 0.9 (free recombination, near-independent sweeps).
    PS8  n_seg / n_mid in [2.5, 6] at S10 MU 32.
    PL1  Map band L-N.
    PL2  clonal control: k*(free) - k*(clonal) >= 2 at R = e^2 (L-I is reachable without recombination).
    PL3  free, supply inf, N 1000: k*(e^2) >= k*(2) + 3 (the cap moves with ln R).
    PL4  line36.8, inf, N 1000: C-below at R = 2 and C-in at R = e^2 (reading a).
    PL5  S61 band H6-D (low severity: H6-C is unreachable on this grid, s5).
    PL6  finite supply lowers capacity: k*(sv0.5) <= k*(inf) for both maps at R = 2 and R = e^2.
    PL7  realised N: every persisting replicate at its series' rung k* has mean N / Ncap >= 0.95.
  Validations (a failure suspends that arm's bands: "engine invalid", no verdict move for either side):
    VS1  soft_map_run(lf_mode="full") == wf_f2.sim exactly (n_fix, n_mid, n_seg) on line36.8, M 2000, s 0.01, MU 64,
         burn 150 + T 150, and on the DFE at MU 32, burn 100 + T 100 (same seeds).
    VS2  chunked fitness vs sv @ G on a random state: max |difference| <= 1e-9.
    VL0  hard_cap_run(regulation "K", supply "inf") == f8a.hard_map_run exactly (k, nopen, n_mid, nfrac, dead) on
         line36.8, M 1000, lam 0.2, R 10, burn 200 + T 200 (same seed).

5. BANDS (exhaustive; "2 SE" = 2 x replicate SE of R_int)
  ARM S, per family F in {S10, S03, S30, SD}, per count reading x in {a: n_mid, b: n_seg}; window cells = the
  family's cells with mean count x in [230, 690] (230 and its 3x band, fixed in advance as in F8a):
    S-D  some window cell has R_int + 2 SE < 0.5          -> Day band
    S-C  every window cell has R_int - 2 SE >= 0.5        -> critic band
    S-U  no window cell                                    -> untested
    S-X  otherwise                                         -> unresolved
  Arm S summary per reading x: SUM-D if every family with a resolved band (S-D or S-C) is S-D and S10 is resolved;
    SUM-C if every resolved family is S-C and S10 is resolved; SUM-0 otherwise (mixed, or S10 unresolved).
  Reading (d), count cap, soft: CC-D if the largest S10 n_mid <= 690 (the count saturates within the 3x band); CC-C if
    it exceeds 690.  (Predicted CC-C: n_mid grows ~linearly in MU; a low-severity test, stated here.)
  S10 crossing (no band of its own in F8a; here for the N comparison): first S10 cell (by MU) with R_int < 0.5 gives
    hi = its n_mid; lo = n_mid of the cell before it.  X-down if hi < 3006; X-up if lo > 4791; X-same otherwise;
    if no cell has R_int < 0.5: X-up if the largest n_mid > 4791, else X-U.  Interpolated n_mid* (linear in
    ln n_mid between lo and hi) reported.  [3006, 4791] is F8a's N = 1000 bracket (R4-F8a, S1 table).
  ARM L.
   MAP (the F2#q1 mechanism under hard selection).  Pairs (free, line36.8) at equal (N, R, supply): the six N = 1000
    pairs and the N = 1e4 pair.  d = k*(free) - k*(line36.8); a pair is testable unless both series are "below" or
    both are "cens".  One rung = 20% of demand, below R1's 25% materiality yardstick.
    L-I  d >= 2 in at least two testable pairs, or d >= 3 in any      -> Day band
    L-N  d <= 1 in every testable pair                                  -> critic band
    L-X  otherwise                                                      -> unresolved
    L-U  no testable pair                                               -> untested
   LOC (the number, readings a, b and d), per line36.8 series at N = 1000, supply inf, R in {2, e, 3, e^2}, with
    n* = n_mid* (a) or n_seg* (b): C-in if status "in" and n* in [77, 690]; C-below if n* < 77 or status "below";
    C-above if n* > 690; C-cens if status "cens" and n* <= 690 (cap above the ladder: untested).
   S61 (Day's s6.1 load bound): rho = n_seg* / N_D on line36.8, N 1000, supply inf, with N_D = 100 at R = e and
    R = 2, N_D = 200 at R = e^2 and R = 3 (s_max / s under readings (i) and (ii)).  Over the series with status
    "in": H6-D if every rho is in [1/3, 3]; H6-C if every rho is outside; H6-X if mixed; H6-U if none is "in".

  REACHABILITY (ST-05 / MA-32): each side's band must be reachable in each arm's metric.  Local reach runs
  (`reach <name>`, one process each, numbers recorded in s4b below) and the in-run controls show it:
    Arm S Day band:    SP (line1.5) in the run; reach "S_day".   Arm S critic band: SN (free) in the run; "S_crit".
    Arm L Day band:    MAP via the clonal control in the run (PL2); reach "L_map" (clonal load far above free at
                       the same demand; clonal falls below the ceiling at a rung free survives).  LOC C-in at R = e^2:
                       reach "L_loc".
    Arm L critic band: MAP L-N: reach "L_map" shows line36.8 matching free.  LOC C-below at R = 2: reach "L_loc".
    S61:               H6-D is reachable (reach "L_loc").  H6-C is NOT reachable on this grid: by the load identity
                       n_seg* ~ ln R / l (l ~ 0.0075-0.0086 log-load per open locus, F8a and reach) and N_D = s_max / s,
                       rho ~ (s / l) x ln R / s_max, i.e. ~1.2-1.3 under reading (i) (s_max = ln R) and ~0.7-0.9 under
                       reading (ii) (s_max = R - 1, R = 2, 3): never near 1/3 or 3.  H6-C would need an R outside
                       Day's s_max range.  So S61 is not a severe test and licenses no move (s6).

4b. LOCAL REACH NUMBERS (MA-32; run on the workstation 2026-12-11 before this commit, `reach <name>`, one process
    each, 15-47 s wall, peak RSS <= 65 MB; small N, so indicative and not scored):
    S_day   M 1000, s 0.01, MU 64, line1.5, burn 700 + T 500, 2 reps: R_int 0.440 +- 0.013 at n_mid 324 (n_seg 1020):
            R_int + 2 SE = 0.466 < 0.5 inside the [230, 690] window -> Day band reached.
    S_crit  same on line36.8: R_int 0.789 +- 0.008 at n_mid 508 (n_seg 1295): R_int - 2 SE = 0.773 >= 0.5 -> critic band.
    L_map   Ncap 300, R e^2, supply inf, burn 1200 + T 300, 1 rep each (L = mean -ln wbar; ln R = 2.00):
              lam 0.20: free L 1.19 (n_open 160, n_mid 72); line36.8 L 1.18 (160, 66); clonal L 1.65 (193, 41)
              lam 0.30: free L 1.80, N/Ncap 1.00; line36.8 L 1.72, N/Ncap 1.00; clonal L 1.98, N/Ncap 0.64 (failing)
            -> the map effect (L-I direction) is reachable without recombination; line36.8 = free (L-N direction).
    L_loc   Ncap 300, line36.8, supply inf, burn 1200 + T 300, 1 rep each:
              R 2:   lam 0.10 persists, n_open 77, n_seg 77, n_mid 37, L 0.55; lam 0.20 extinct -> C-below (n_mid < 77)
              R e^2: lam 0.30 persists, n_open 226, n_seg 226, n_mid 96, L 1.67; lam 0.45 extinct -> C-in
            -> both LOC bands reachable; n_mid ratio e^2 / 2 = 2.6 (CRIT-L's ratio clause reachable); rho(S61) ~
               0.8 (R 2, reading (ii), N_D 100) and ~1.1 (R e^2, reading (i), N_D 200): H6-D.
    Design changes made in response to these runs (before any host run): the map-effect control was changed from a
    0.1 M line (load +13% over free at lam 0.25 in a first reach run, too weak to show a 2-rung drop) to clonal; the
    S61 band was made comment-only (H6-C unreachable).  No other band, prediction or grid value was changed.

6. VERDICT MOVES (MA-31: stated for both sides in the same form; reported to the lead, never applied here)
  Moves concern the 230-cap leg of F2 and Gc external (both now `contested`, reading-dependent).  A move is licensed
  for the reading whose band produced it; which reading enters the field is the open RD question (MA-33).
  Arm S (scope: soft selection, N = 1e4, haploid genic, s in {0.003, 0.01, 0.03} and the exp-DFE, one 36.8 M line):
    SUM-D  -> toward `supported` for the 230-cap leg, at that scope, provided SN reached the critic band (PS7's
              band part: R_int - 2 SE >= 0.5); otherwise no move.
    SUM-C  -> toward `contradicted` for the 230-cap leg, at that scope, provided SP reached the Day band (PS6);
              otherwise no move.
    SUM-0  -> no move for either side; the claim comment lists which family gave which band.  Same for S-U / S-X.
    CC-D / CC-C (reading d): CC-D -> toward `supported` for the count-cap reading at that scope; CC-C -> toward
              `contradicted` for it.  Low severity both ways (predicted CC-C), stated in the comment.
    X-down / X-up / X-same / X-U: no verdict move for either side (the crossing is where interference binds, not
              the 230 claim).  X-down is credited to Day's mechanism ("Who this helps", Day); X-up to the critics'
              magnitude ("Who this helps", critics); X-same / X-U to neither.
  Arm L (scope: Haldane demand model, hard selection with ceiling regulation, s = 0.01, N 1000 (and 1e4 if run),
    R in Day's own s_max range under readings (i) and (ii)):
    L-I    -> toward `supported` for the 230-cap leg's mechanism under hard selection (linkage on the human map
              lowers the sustainable sweep load), at that scope.
    L-N    -> toward `contradicted` for that mechanism under hard selection at that scope (the hard cap is the cost
              of selection, branch H, not the active zone).  Low severity (PL1 predicts it), stated in the comment.
    L-X, L-U -> no move for either side.
    LOC    -> no verdict move for either side: the count at the cap is set by the unsourced R (n ~ ln R / l), and
              F2/Gc concern the active-zone mechanism.  Comment only, symmetric: C-in credits Day's number via the
              cost of selection (branch H); C-below / C-above credit the critics' "no fixed 230" (the count moves
              with R).  C-cens: neither.
    S61    -> no verdict move for either side, because H6-C is unreachable on the registered grid (s5 reachability):
              a pass could not have been a fail.  Comment only, symmetric: H6-D is recorded as "Day's s6.1 arithmetic
              (100-200 loci at s_max 1-2, s = 0.01) agrees within 3x with the hard-selection load identity, a low-
              severity agreement"; H6-X / H6-U as "not shown".  The node is in branch H (the lead maps it).
  Validation failure in an arm: no move for either side from that arm.

7. COST, HOSTS AND LAUNCH (measured locally on the loaded workstation, 1 BLAS thread; the hostsmoke measures again
  and the gate decides; past estimates were wrong by 15-600x)
  Arm S, soft_map_run at M = 20000 line36.8: ~0.2 s/gen fixed (736k crossovers placed per generation) plus ~5-12 ns
  per locus x copy (measured 0.495 s/gen at K ~ 2000 segregating loci).  Guess K ~ 25-30 x MU at low MU, ~15-20 x MU
  at high MU.  Per replicate: S10 MU 8-64 0.35-0.55 h each, 128 ~0.7 h, 256 ~1.1 h, 512 ~1.8 h, 1024 ~2.8 h; S03
  ~0.7-1.0 h per cell; S30 ~0.3 h; SD ~0.4 h; SP, SN ~0.6 h.  Total ~38 CPU-h with MU 1024, ~27 without.  Peak RSS
  guess: K x M bytes x 1.25 + ~100 MB: ~600 MB at MU 1024, ~350 MB at 512; SN (wf_f2 free) ~700 MB.
  Arm L, hard_cap_run at Ncap 1000: line36.8 ~J x 7 us per generation (J = R x 1000 juveniles; crossovers placed by
  map_mask) plus ~10 ns per locus x juvenile; free ~2-5 ms/gen.  Persisting rungs of line36.8 at R = e^2 ~0.06 s/gen
  x 6000 = ~6 min per replicate; failing rungs stop early.  N 1000 total ~10 CPU-h.  N 1e4 pair: line36.8 ~0.7 s/gen x
  7000 = ~1.4 h per persisting replicate: ~22 CPU-h.  Peak RSS guess < 400 MB (N 1e4: K x J ~ 3e7 bytes x ~8 arrays).
  Host split (lead launches; this file launches nothing):
    Arm S -> na-workhorse (12 cores, owner's jobs present; budget <= 6 workers, <= 8 GB for us).
    Arm L -> builder (8 vCPU, 7.8 GB; <= 6 workers, RSS budget 6 GB).
  hostsmoke <arm> 6: real Pool, every label of the arm once, plus validations.  Arm S cells: burn 1200 + T 200 (cost
    per generation is taken over the last 200 generations, cpu_rec / T).  Arm L: every series at rungs k = first,
    6 and last (1 rep, burn 1000 + T 300), cost per generation taken as the series maximum over those rungs.
  gate <arm> (pre-registered rule, no judgment): asserts every label of the arm's grid is costed by the smoke
    (labels asserted, not assumed); rss = max smoke peak RSS; nproc = min(6, floor(budget / (1.25 x rss))) with
    budget 8000 MB (S) / 6000 MB (L); task cost = 1.3 x cpu/gen x (burn + T); longest-first packing on nproc lanes;
    fits if nproc >= 2 and wall <= 5.0 h (leaves ~1 h of the 6 h target for the smoke).  If not, drop in this order
    and re-project after each: Arm S: (1) S10 MU 1024, (2) S03 MU 16, (3) S10 MU 8; Arm L: (1) the N 1e4 pair,
    (2) the sv 0.5 series.  If it still does not fit: fits = false, exit 3, the chain stops and the lead shrinks the
    grid in a separate post hoc commit before any main task runs.  The dropped labels are written to the gate file
    and reported; their bands use only what ran.
  Known limits of the gate: it projects CPU-s, so an oversubscribed host (na-workhorse carries the owner's jobs, load
    ~7 of 12 on 2026-12-11) runs longer in wall time than projected; Arm L's per-series maximum over-costs failing
    rungs (conservative).  Local smoke (2026-12-11, workstation): `localsmoke S` 57 s wall, 217 MB peak; `localsmoke
    L` 48 s, 155 MB; validations VS1, VS2 (max diff 2.2e-15) and VL0 all passed.
  Files to copy: this file, f8a_m505_m604.py, wf_f2.py, wf.py, h2_hard_selection_multilocus.py.
  Launch (the lead, after this commit is pushed; <arm> = S on na-workhorse, L on builder; check uptime and free -m):
    rsync -a -e 'ssh -o BatchMode=yes' research/checks/f8f_m604_scale_load.py research/checks/f8a_m505_m604.py \
      research/checks/wf_f2.py research/checks/wf.py research/checks/h2_hard_selection_multilocus.py \
      <host>:projects/evo-sim/research/checks/
    ssh -o BatchMode=yes <host> 'cd ~/projects/evo-sim && mkdir -p research/checks/results/raw && \
      (hostname; date -u; uptime; free -m | sed -n 2p; echo "commit <sha> (F8f registration); arm <arm>"; md5sum \
      research/checks/f8f_m604_scale_load.py research/checks/f8a_m505_m604.py research/checks/wf_f2.py \
      research/checks/wf.py research/checks/h2_hard_selection_multilocus.py) \
      > research/checks/results/raw/f8f_<arm>_chain.host && \
      setsid -f nohup sh -c "P=research/.venv/bin/python; S=research/checks/f8f_m604_scale_load.py; \
      \$P -I \$S hostsmoke <arm> 6 && \$P -I \$S gate <arm> && \$P -I \$S main <arm> auto && \$P -I \$S analyse <arm>" \
      > research/checks/results/raw/f8f_<arm>_chain.out 2>&1 < /dev/null'
  Collect: rsync -a -e 'ssh -o BatchMode=yes' '<host>:projects/evo-sim/research/checks/results/raw/f8f_<arm>_*' \
             research/checks/results/raw/
"""
import os
import sys

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
import math
import resource
import time
import zlib
from multiprocessing import Pool

import numpy as np
import f8a_m505_m604 as f8a          # unchanged: map_mask, hard_map_run, mean_u_dfe
import wf_f2 as w                    # unchanged: sim (control SN and VS1), indep_rate, mean_se

SEED = 20261211
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "raw")
E = math.e
RTAGS = {"2": 2.0, "e": E, "3": 3.0, "e2": E * E}
N_D = {"2": 100.0, "e": 100.0, "3": 200.0, "e2": 200.0}         # s_max / s, readings (ii) and (i)
LADDER = [round(0.04 * 1.25 ** k, 6) for k in range(13)]
LMAPS = {"free": "free", "line36.8": ("line", 36.8, 1), "clonal": ("line", 0.0, 1)}   # L = 0: no crossover
WIN = (230.0, 690.0)
LOCWIN = (77.0, 690.0)
F8A_BRACKET = (3006.0, 4791.0)
DFE_MEAN, S_MAX = 0.01, 0.1
NPROC_MAX, COST_MARGIN, RSS_MARGIN, WALL_MAX_H = 6, 1.3, 1.25, 5.0
# POST HOC (lead, 2026-12-11 16:35 UTC, after the Arm S gate exited 3 and before any Arm S main task ran; no
# result value seen, only the gate's cost projection: 14.85 h wall at drop level 0 on 6 procs).  The s7 rule says
# "the lead shrinks the grid in a separate post hoc commit".  Instead of shrinking it, the lead lifts the wall cap
# for Arm S only, because CPU time on na-workhorse is free (owner: compute pace not a constraint) and every
# registered cell then runs.  Arm L is unchanged (its gate passed at drop level 1 under the 5.0 h cap and is
# running).  Nothing else changes: same cells, drop order, nproc rule, margins, seeds, bands and predictions.
WALL_MAX_H_ARM = {"S": 15.5, "L": 15.5}  # L lifted post hoc 2026-12-11 (see below)
# POST HOC (lead, 2026-12-11 ~18:00 UTC, after Arm L main and analyse at drop level 1 were collected and its
# write-up R4-F8f-L.md (b6ab2f9) was read): the write-up flagged that the two arms' gate overruns were handled
# differently (Arm S cap lifted, Arm L pair dropped).  For symmetry the lead lifts Arm L's cap to 15.5 h too, so
# the gate re-run selects drop level 0 and `main L auto` runs only the dropped N 1e4 pair (done tasks are skipped).
# This is NOT blind: Arm L's N 1000 results were seen.  The N 1e4 pair is reported as a post hoc extension;
# no Arm L band or prediction already scored is re-scored on it.
RSS_BUDGET = {"S": 8000.0, "L": 6000.0}
DROP = {"S": [["S|S10|line36.8|M20000|MU1024"], ["S|S03|line36.8|M20000|MU16"], ["S|S10|line36.8|M20000|MU8"]],
        "L": ["N10000", "sv0.5"]}


# ------------------------------------------------------------------------------------------------------- engines
def soft_map_run(M, U, s, L, T, burn, rng, dfe_mean=None, s_max=None, record_every=50, chunk_elems=4_000_000,
                 lf_mode="chunk"):
    """wf_f2.sim, line map of L Morgans, memory-lean (s0).  Same RNG calls in the same order as wf_f2.sim."""
    cap = 256
    G = np.zeros((cap, M), dtype=np.uint8)
    sv = np.zeros(cap)
    pos = np.zeros(cap)
    K = 0
    lf = np.zeros(M)
    n_fix = 0
    mid_acc = seg_acc = 0.0
    rec_n = 0
    c = max(1, chunk_elems // M)
    cpu_rec = None
    for g in range(burn + T):
        if g == burn:
            cpu_rec = time.process_time()
        w_ = np.exp(lf - lf.max())
        cw = np.cumsum(w_)
        cw /= cw[-1]
        a = np.searchsorted(cw, rng.random(M))
        a[a >= M] = M - 1
        if K > 0:
            b = np.searchsorted(cw, rng.random(M))
            b[b >= M] = M - 1
            nb = rng.poisson(L, M)
            tot = int(nb.sum())
            if tot == 0:
                for i0 in range(0, K, c):
                    G[i0:i0 + c] = np.take(G[i0:i0 + c], a, axis=1)
            else:
                idx = np.repeat(np.arange(M), nb)
                x = rng.random(tot)
                order = np.argsort(pos[:K])
                rk = np.searchsorted(pos[:K][order], x)       # crossover precedes sorted loci rk.. (as wf_f2)
                inb = rk < K
                rk = rk[inb]
                idx = idx[inb]
                cid = (rk // c).astype(np.int32)
                o2 = np.argsort(cid, kind="stable")
                rk = rk[o2]
                idx = idx[o2]
                bnd = np.searchsorted(cid[o2], np.arange((K + c - 1) // c + 1))
                carry = np.zeros(M, dtype=np.uint8)
                for ci, i0 in enumerate(range(0, K, c)):
                    i1 = min(K, i0 + c)
                    lo, hi = bnd[ci], bnd[ci + 1]
                    D = np.zeros((i1 - i0) * M, dtype=np.uint8)
                    if hi > lo:
                        np.add.at(D, (rk[lo:hi] - i0) * M + idx[lo:hi], 1)
                    D = D.reshape(i1 - i0, M)
                    D[0] += carry
                    for r in range(1, i1 - i0):
                        D[r] += D[r - 1]                       # running count, mod 256 (parity is all that is used)
                    D &= 1
                    carry = D[-1].copy()
                    rows = order[i0:i1]
                    Gc = G[rows]
                    G[rows] = np.where(D.view(bool), np.take(Gc, b, axis=1), np.take(Gc, a, axis=1))
            if lf_mode == "full":
                lf = sv[:K] @ G[:K, :]
            elif dfe_mean is None:
                cnt_ind = np.zeros(M, dtype=np.int64)
                for i0 in range(0, K, c):
                    cnt_ind += G[i0:min(K, i0 + c)].sum(axis=0, dtype=np.int64)
                lf = s * cnt_ind
            else:
                lf = np.zeros(M)
                for i0 in range(0, K, c):
                    i1 = min(K, i0 + c)
                    lf += sv[i0:i1] @ G[i0:i1].astype(np.float64)
        else:
            lf = np.zeros(M)
        nm = rng.poisson(M * U)
        if nm:
            if K + nm > cap:
                newcap = max(int(cap * 1.25), K + nm + 64)
                G.resize((newcap, M), refcheck=False)
                sv = np.concatenate([sv, np.zeros(newcap - cap)])
                pos = np.concatenate([pos, np.zeros(newcap - cap)])
                cap = newcap
            who = rng.integers(0, M, nm)
            if dfe_mean is None:
                svals = np.full(nm, s)
            else:
                svals = rng.exponential(dfe_mean, nm)
                if s_max is not None:
                    svals = np.minimum(svals, s_max)
            G[K:K + nm] = 0
            G[K + np.arange(nm), who] = 1
            sv[K:K + nm] = svals
            pos[K:K + nm] = rng.random(nm)
            np.add.at(lf, who, svals)
            K += nm
        if K:
            cnt = G[:K, :].sum(axis=1, dtype=np.int64)
            fixed = cnt == M
            lost = cnt == 0
            if g >= burn:
                n_fix += int(fixed.sum())
            keep = ~(fixed | lost)
            if not keep.all():
                ik = np.flatnonzero(keep)
                kk = len(ik)
                for i0 in range(0, kk, c):                      # in place: ik[j] >= j
                    i1 = min(kk, i0 + c)
                    G[i0:i1] = G[ik[i0:i1]]
                sv[:kk] = sv[:K][keep]
                pos[:kk] = pos[:K][keep]
                cnt = cnt[keep]
                K = kk
            if g >= burn and (g - burn) % record_every == 0:
                f = cnt / M
                mid_acc += float(((f > 0.1) & (f < 0.9)).sum())
                seg_acc += K
                rec_n += 1
        elif g >= burn and (g - burn) % record_every == 0:
            rec_n += 1
    return dict(n_fix=n_fix, T_obs=T, rate=n_fix / T, n_mid=mid_acc / max(rec_n, 1), n_seg=seg_acc / max(rec_n, 1),
                K_end=K, cpu_rec=(time.process_time() - cpu_rec) if cpu_rec is not None else None)


def hard_cap_run(Ncap, s, lam, R, mapk, gens, burn, rng, supply="inf", regulation="ceiling", max_open=3000,
                 rec_every=10):
    """f8a.hard_map_run with ceiling regulation and finite supply switches (s0).  regulation "K" + supply "inf" is
    hard_map_run exactly (VL0)."""
    K = Ncap
    N = Ncap
    G = np.zeros((0, N), dtype=np.uint8)
    pos = np.zeros(0)
    wpos = np.zeros(0)                                   # waiting loci (finite supply only)
    p_hit = 1.0 - math.exp(-supply) if supply != "inf" else 0.0
    fixes_rec = 0
    acc = dict(nopen=0.0, nseg=0.0, nwait=0.0, nmid=0.0, nfrac=0.0, dead=0.0, L=0.0, nrec=0, nmid_n=0)
    ext = overflow = False
    t_end = burn + gens
    cpu_rec = None
    for t in range(burn + gens):
        if t == burn:
            cpu_rec = time.process_time()
        if N < 20:
            ext = True
            t_end = t
            break
        rec = t >= burn
        nnew = rng.poisson(lam)
        if nnew:
            if supply == "inf":
                cols = np.zeros((nnew, N), dtype=np.uint8)
                cols[np.arange(nnew), rng.integers(0, N, nnew)] = 1
                G = np.vstack([G, cols])
                pos = np.concatenate([pos, rng.random(nnew)])
            else:
                wpos = np.concatenate([wpos, rng.random(nnew)])
        if supply != "inf" and len(wpos):
            hit = rng.random(len(wpos)) < p_hit
            nh = int(hit.sum())
            if nh:
                cols = np.zeros((nh, N), dtype=np.uint8)
                cols[np.arange(nh), rng.integers(0, N, nh)] = 1
                G = np.vstack([G, cols])
                pos = np.concatenate([pos, wpos[hit]])
                wpos = wpos[~hit]
        if G.shape[0] + len(wpos) > max_open:
            overflow = True
            t_end = t
            break
        f = min(R, K / N) if regulation == "K" else R
        J = int(f * N)
        J += int(rng.random() < f * N - J)
        if J < 2:
            ext = True
            t_end = t
            break
        a = rng.integers(0, N, J)
        b = rng.integers(0, N, J)
        if G.shape[0] > 0:
            mask = f8a.map_mask(pos, mapk, J, rng)
            C = np.where(mask, G[:, b], G[:, a])
            nanc = (1 - C).sum(axis=0, dtype=np.int32)
        else:
            C = np.zeros((0, J), dtype=np.uint8)
            nanc = np.zeros(J, dtype=np.int32)
        wv = np.exp(-s * (nanc + len(wpos)))
        wbar = wv.mean()
        keep = rng.random(J) < wv
        G = C[:, keep]
        N = int(keep.sum())
        if regulation == "ceiling" and N > Ncap:
            sel = np.sort(rng.choice(N, Ncap, replace=False))
            G = G[:, sel]
            N = Ncap
        if N < 20:
            ext = True
            t_end = t
            break
        if G.shape[0] > 0:
            cnt = G.sum(axis=1, dtype=np.int64)
            fixed = cnt == N
            lost = np.flatnonzero(cnt == 0)
            if rec:
                fixes_rec += int(fixed.sum())
            if supply == "inf":
                for j in lost:                              # Haldane setting: a lost copy is re-seeded (as H2)
                    G[j, rng.integers(0, N)] = 1
                drop = fixed
            else:
                drop = fixed | (cnt == 0)
                if len(lost):
                    wpos = np.concatenate([wpos, pos[lost]])
            if drop.any():
                G = G[~drop]
                pos = pos[~drop]
        if rec:
            acc["nrec"] += 1
            acc["nopen"] += G.shape[0] + len(wpos)
            acc["nseg"] += G.shape[0]
            acc["nwait"] += len(wpos)
            acc["nfrac"] += N / K
            acc["dead"] += 1.0 - wbar
            acc["L"] += -math.log(max(wbar, 1e-300))
            if (t - burn) % rec_every == 0 and G.shape[0]:
                p = G.sum(axis=1) / N
                acc["nmid"] += float(((p > 0.1) & (p < 0.9)).sum())
                acc["nmid_n"] += 1
    n = max(acc["nrec"], 1)
    return dict(ext=ext, overflow=overflow, k=fixes_rec / max(gens, 1), nopen=acc["nopen"] / n, nseg=acc["nseg"] / n,
                nwait=acc["nwait"] / n, n_mid=acc["nmid"] / max(acc["nmid_n"], 1), nfrac=acc["nfrac"] / n,
                dead=acc["dead"] / n, L=acc["L"] / n, gens_run=acc["nrec"], t_end=t_end,
                cpu_rec=(time.process_time() - cpu_rec) if cpu_rec is not None else None)


# --------------------------------------------------------------------------------------------------- validations
def validations():
    out = {}
    r1 = w.sim(2000, 64 / 2000, 0.01, 36.8, 150, 150, np.random.default_rng(np.random.SeedSequence([SEED, 1])))
    r2 = soft_map_run(2000, 64 / 2000, 0.01, 36.8, 150, 150, np.random.default_rng(np.random.SeedSequence([SEED, 1])),
                      lf_mode="full", chunk_elems=150000)
    d1 = w.sim(2000, 32 / 2000, None, 36.8, 100, 100, np.random.default_rng(np.random.SeedSequence([SEED, 2])),
               dfe_mean=DFE_MEAN, s_max=S_MAX)
    d2 = soft_map_run(2000, 32 / 2000, None, 36.8, 100, 100, np.random.default_rng(np.random.SeedSequence([SEED, 2])),
                      dfe_mean=DFE_MEAN, s_max=S_MAX, lf_mode="full", chunk_elems=150000)
    keys = ("n_fix", "n_mid", "n_seg")
    out["VS1"] = bool(all(r1[k] == r2[k] for k in keys) and all(d1[k] == d2[k] for k in keys))
    out["VS1_rows"] = [{k: r1[k] for k in keys}, {k: r2[k] for k in keys}, {k: d1[k] for k in keys},
                       {k: d2[k] for k in keys}]
    rng = np.random.default_rng(np.random.SeedSequence([SEED, 3]))
    Gt = (rng.random((900, 3000)) < 0.2).astype(np.uint8)
    full = np.full(900, 0.01) @ Gt
    chunk = 0.01 * sum(Gt[i:i + 128].sum(axis=0, dtype=np.int64) for i in range(0, 900, 128))
    svd = np.minimum(rng.exponential(0.01, 900), 0.1)
    chunk_d = sum(svd[i:i + 128] @ Gt[i:i + 128].astype(np.float64) for i in range(0, 900, 128))
    out["VS2_maxdiff"] = float(max(np.abs(full - chunk).max(), np.abs(svd @ Gt - chunk_d).max()))
    out["VS2"] = out["VS2_maxdiff"] <= 1e-9
    h1 = f8a.hard_map_run(1000, 0.01, 0.2, 10, f8a.MAPS["line36.8"], 200, 200,
                          np.random.default_rng(np.random.SeedSequence([SEED, 4])))
    h2_ = hard_cap_run(1000, 0.01, 0.2, 10, LMAPS["line36.8"], 200, 200,
                       np.random.default_rng(np.random.SeedSequence([SEED, 4])), supply="inf", regulation="K")
    hk = ("k", "nopen", "n_mid", "nfrac", "dead", "ext")
    out["VL0"] = bool(all(h1[k] == h2_[k] for k in hk))
    out["VL0_rows"] = [{k: h1[k] for k in hk}, {k: h2_[k] for k in hk}]
    return out


# ----------------------------------------------------------------------------------------------------------- grid
def s_cells():
    out = []
    fam = {"S10": (0.01, (8, 16, 32, 64, 128, 256, 512, 1024), 4, 3000, 1500),
           "S03": (0.003, (16, 32, 64), 3, 6000, 3000),
           "S30": (0.03, (16, 32, 64), 3, 2000, 1500),
           "SD": (None, (16, 32, 64), 3, 3000, 1500)}
    for F, (s, mus, reps, burn, tmin) in fam.items():
        for MU in mus:
            out.append(dict(arm="S", fam=F, map="line36.8", M=20000, s=s, MU=MU, reps=reps, burn=burn, tmin=tmin))
    out.append(dict(arm="S", fam="SP", map="line1.5", M=20000, s=0.01, MU=64, reps=3, burn=3000, tmin=1500))
    out.append(dict(arm="S", fam="SN", map="free", M=20000, s=0.01, MU=64, reps=3, burn=3000, tmin=1500))
    for c in out:
        c["label"] = "S|%s|%s|M%d|MU%g" % (c["fam"], c["map"], c["M"], c["MU"])
    return out


def l_series():
    out = []
    for mp in ("free", "line36.8"):
        for rt in ("2", "e", "3", "e2"):
            out.append(dict(map=mp, N=1000, R=rt, supply="inf"))
        for rt in ("2", "e2"):
            out.append(dict(map=mp, N=1000, R=rt, supply="sv0.5"))
        out.append(dict(map=mp, N=10000, R="e2", supply="inf"))
    out.append(dict(map="clonal", N=1000, R="e2", supply="inf"))
    return out


def series_key(d):
    return "%s|N%d|R%s|%s" % (d["map"], d["N"], d["R"], d["supply"])


def l_cells():
    out = []
    for sr in l_series():
        big = sr["N"] == 10000
        for k in (range(4, 11) if big else range(13)):
            c = dict(arm="L", map=sr["map"], N=sr["N"], R=sr["R"], supply=sr["supply"], k=k, lam=LADDER[k],
                     reps=3 if big else 4, burn=4000 if big else 3000, T=3000, series=series_key(sr))
            c["label"] = "L|%s|k%d" % (c["series"], k)
            out.append(c)
    return out


def cells(arm):
    return s_cells() if arm == "S" else l_cells()


def k0_soft(c):
    if c["s"] is None:
        return c["MU"] * f8a.mean_u_dfe(c["M"], DFE_MEAN, S_MAX)
    return w.indep_rate(c["M"], c["MU"] / c["M"], c["s"])


def s_T(c):
    return int(np.clip(400.0 / k0_soft(c), c["tmin"], 20000))


def dropped_labels(arm, level):
    """Labels removed by the gate's drop steps 1..level (s7)."""
    labs = set()
    for i in range(level):
        step = DROP[arm][i]
        if arm == "S":
            labs |= set(step)
        else:
            labs |= {c["label"] for c in l_cells() if (step == "N10000" and c["N"] == 10000) or
                     (step == "sv0.5" and c["supply"] == "sv0.5")}
    return labs


def tasks_for(arm, stage, drop_level=0):
    tasks = []
    drop = dropped_labels(arm, drop_level)
    for c in cells(arm):
        if c["label"] in drop:
            continue
        if stage == "main":
            reps = c["reps"]
            burn, T = (c["burn"], s_T(c)) if arm == "S" else (c["burn"], c["T"])
        elif stage == "hostsmoke":
            if arm == "L":
                ks = sorted({k for k in (range(4, 11) if c["N"] == 10000 else range(13))})
                if c["k"] not in (ks[0], 6, ks[-1]):
                    continue
            reps = 1
            burn, T = (1200, 200) if arm == "S" else (1000, 300)
        else:   # localsmoke: code paths only (S: MU <= 256; L: rung 6)
            if (arm == "L" and c["k"] != 6) or (arm == "S" and c["MU"] > 256):
                continue
            reps = 1
            burn, T = 8, 8
        for rep in range(reps):
            tasks.append((c, rep, burn, T, stage))
    return tasks


def job(args):
    c, rep, burn, T, stage = args
    st = {"localsmoke": 0, "hostsmoke": 1, "main": 2, "reach": 3}[stage]
    rng = np.random.default_rng(np.random.SeedSequence([SEED, zlib.crc32(c["label"].encode()), rep, st]))
    t0 = time.process_time()
    w0 = time.time()
    if c["arm"] == "S":
        M = c["M"]
        if c["map"] == "free":
            r = w.sim(M, c["MU"] / M, c["s"], "free", T, burn, rng)
        else:
            L = 36.8 if c["map"] == "line36.8" else 1.5
            if c["s"] is None:
                r = soft_map_run(M, c["MU"] / M, None, L, T, burn, rng, dfe_mean=DFE_MEAN, s_max=S_MAX)
            else:
                r = soft_map_run(M, c["MU"] / M, c["s"], L, T, burn, rng)
    else:
        sup = "inf" if c["supply"] == "inf" else float(c["supply"][2:])
        r = hard_cap_run(c["N"], 0.01, c["lam"], RTAGS[c["R"]], LMAPS[c["map"]], T, burn, rng, supply=sup)
    cpu = time.process_time() - t0
    gens = (burn + T) if c["arm"] == "S" else max(r["t_end"], 1)
    per = (r["cpu_rec"] / T) if (r.get("cpu_rec") and c["arm"] == "S") else cpu / gens
    return dict(label=c["label"], cell=c, rep=rep, burn=burn, T=T, stage=stage, res=r, cpu_s=cpu,
                wall_s=time.time() - w0, cpu_per_gen=per,
                peak_rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, host=os.uname().nodename)


def est_cost(t):
    c, rep, burn, T, stage = t
    if c["arm"] == "S":
        return (burn + T) * (0.2 + 2e-9 * 25 * c["MU"] * c["M"])
    return (burn + T) * c["lam"] * RTAGS[c["R"]] * c["N"] * (3 if c["map"] == "line36.8" else 1)


# --------------------------------------------------------------------------------------------------------- stages
def path(arm, stage, ext="jsonl"):
    return os.path.join(RAW, "f8f_%s_%s.%s" % (arm, stage, ext))


def load(arm, stage):
    rows = []
    p = path(arm, stage)
    if not os.path.exists(p):
        return rows
    with open(p) as fh:
        for line in fh:
            d = json.loads(line)
            if "label" in d:
                rows.append(d)
    return rows


def load_headers(arm, stage):
    p = path(arm, stage)
    if not os.path.exists(p):
        return []
    return [json.loads(x) for x in open(p) if '"label"' not in x]


def run_stage(arm, stage, nproc):
    os.makedirs(RAW, exist_ok=True)
    drop_level = 0
    if stage == "main" and nproc == "auto":
        g = json.load(open(path(arm, "gate", "json")))
        assert g["fits"] is True, g
        nproc, drop_level = int(g["nproc"]), int(g["drop_level"])
    nproc = int(nproc)
    vals = validations()
    print("validations", json.dumps({k: v for k, v in vals.items() if not k.endswith("rows")}), flush=True)
    tasks = tasks_for(arm, stage, drop_level)
    done = {(r["label"], r["rep"]) for r in load(arm, stage)}
    tasks = [t for t in tasks if (t[0]["label"], t[1]) not in done]
    tasks.sort(key=lambda t: -est_cost(t))
    print("%s %s: %d tasks to run (%d done), nproc %d, drop_level %d, start %s" % (
        arm, stage, len(tasks), len(done), nproc, drop_level, time.strftime("%Y-%m-%dT%H:%M:%S%z")), flush=True)
    t0 = time.time()
    with open(path(arm, stage), "a") as fh:
        fh.write(json.dumps(dict(stage=stage, arm=arm, start=time.time(), ntasks=len(tasks), nproc=nproc,
                                 drop_level=drop_level, validations=vals)) + "\n")
        fh.flush()
        pool = None
        if nproc <= 1:
            it = map(job, tasks)
        else:
            pool = Pool(nproc, maxtasksperchild=1)
            it = pool.imap_unordered(job, tasks, chunksize=1)
        for r in it:
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            print("done %s rep %d cpu %.1f s rss %.0f MB" % (r["label"], r["rep"], r["cpu_s"], r["peak_rss_mb"]),
                  flush=True)
        if pool is not None:
            pool.close()
            pool.join()
    print("%s %s finished in %.0f s" % (arm, stage, time.time() - t0), flush=True)


def _project(arm, per, nproc, drop_level):
    jobs = [COST_MARGIN * per[c["label"]] * (burn + T) for c, rep, burn, T, _ in tasks_for(arm, "main", drop_level)]
    jobs.sort(reverse=True)
    lanes = [0.0] * nproc
    for j in jobs:
        lanes[lanes.index(min(lanes))] += j
    return max(lanes) / 3600, sum(jobs) / 3600, len(jobs)


def gate(arm):
    rows = load(arm, "hostsmoke")
    for r in rows:
        assert r["cell"]["label"] == r["label"], r["label"]
    have = {r["label"] for r in rows}
    per = {}
    if arm == "S":
        missing = sorted({c["label"] for c in s_cells()} - have)
        if missing:
            raise SystemExit("gate: hostsmoke lacks %s" % missing)
        for r in rows:
            per[r["label"]] = max(per.get(r["label"], 0.0), r["cpu_per_gen"])
    else:
        ser = {}
        for r in rows:
            ser[r["cell"]["series"]] = max(ser.get(r["cell"]["series"], 0.0), r["cpu_per_gen"])
        missing = sorted({series_key(s) for s in l_series()} - set(ser))
        if missing:
            raise SystemExit("gate: hostsmoke lacks series %s" % missing)
        for c in l_cells():
            per[c["label"]] = ser[c["series"]]
    rss = max(r["peak_rss_mb"] for r in rows)
    nproc = min(NPROC_MAX, int(RSS_BUDGET[arm] // (RSS_MARGIN * rss)))
    out = dict(arm=arm, rss_max_mb=rss, nproc=nproc, per_gen=per)
    for lvl in range(len(DROP[arm]) + 1):
        wall, cpu, n = _project(arm, per, max(nproc, 1), lvl)
        out.update(drop_level=lvl, dropped=sorted(dropped_labels(arm, lvl)), wall_h=wall, cpu_h=cpu, ntasks=n,
                   fits=bool(nproc >= 2 and wall <= WALL_MAX_H_ARM[arm]))
        print("gate %s: drop_level %d: %d tasks, CPU %.1f h, wall %.2f h on %d procs; max RSS %.0f MB; fits %s" % (
            arm, lvl, n, cpu, wall, nproc, rss, out["fits"]), flush=True)
        if out["fits"]:
            break
    json.dump(out, open(path(arm, "gate", "json"), "w"), indent=1)
    if not out["fits"]:
        raise SystemExit(3)


# ------------------------------------------------------------------------------------------------------- analysis
def summarize_s(rows):
    by = {}
    for r in rows:
        by.setdefault(r["label"], []).append(r)
    S = {}
    for lab, rs in by.items():
        c = rs[0]["cell"]
        assert all(x["cell"] == c for x in rs), lab
        k0 = k0_soft(c)
        m, se = w.mean_se([x["res"]["rate"] for x in rs])
        S[lab] = dict(cell=c, n=len(rs), R=m / k0, R_se=se / k0, k0=k0,
                      n_mid=float(np.mean([x["res"]["n_mid"] for x in rs])),
                      n_seg=float(np.mean([x["res"]["n_seg"] for x in rs])),
                      cpu_h=float(np.mean([x["cpu_s"] for x in rs])) / 3600, rss=max(x["peak_rss_mb"] for x in rs))
    return S


def fam_cells(S, F):
    return sorted([v for v in S.values() if v["cell"]["fam"] == F], key=lambda v: v["cell"]["MU"])


def window_band(cs, key):
    win = [v for v in cs if WIN[0] <= v[key] <= WIN[1]]
    if not win:
        return "S-U"
    se = [0.0 if not np.isfinite(v["R_se"]) else v["R_se"] for v in win]
    if any(v["R"] + 2 * e < 0.5 for v, e in zip(win, se)):
        return "S-D"
    if all(v["R"] - 2 * e >= 0.5 for v, e in zip(win, se)) and all(np.isfinite(v["R_se"]) for v in win):
        return "S-C"
    return "S-X"


def crossing(cs):
    prev = None
    for v in cs:
        if v["R"] < 0.5:
            hi = v["n_mid"]
            lo = prev["n_mid"] if prev else 0.0
            if prev and lo > 0 and hi > 0:
                f = (prev["R"] - 0.5) / (prev["R"] - v["R"])
                est = math.exp(math.log(lo) + f * (math.log(hi) - math.log(lo)))
            else:
                est = hi
            band = "X-down" if hi < F8A_BRACKET[0] else ("X-up" if lo > F8A_BRACKET[1] else "X-same")
            return dict(band=band, lo=lo, hi=hi, n_mid_star=est)
        prev = v
    mx = max((v["n_mid"] for v in cs), default=0.0)
    return dict(band="X-up" if mx > F8A_BRACKET[1] else "X-U", lo=mx, hi=None, n_mid_star=None)


def analyse_s(S):
    out = dict(families={})
    for F in ("S10", "S03", "S30", "SD"):
        cs = fam_cells(S, F)
        out["families"][F] = dict(a=window_band(cs, "n_mid"), b=window_band(cs, "n_seg"),
                                  cells=[(v["cell"]["MU"], v["R"], v["R_se"], v["n_mid"], v["n_seg"]) for v in cs])
    for x in ("a", "b"):
        bands = {F: out["families"][F][x] for F in out["families"]}
        res = [b for b in bands.values() if b in ("S-D", "S-C")]
        s10 = bands["S10"] in ("S-D", "S-C")
        if s10 and all(b == "S-D" for b in res):
            out["SUM_" + x] = "SUM-D"
        elif s10 and all(b == "S-C" for b in res):
            out["SUM_" + x] = "SUM-C"
        else:
            out["SUM_" + x] = "SUM-0"
    s10 = fam_cells(S, "S10")
    out["CC"] = "CC-D" if s10 and max(v["n_mid"] for v in s10) <= WIN[1] else "CC-C"
    out["crossing"] = crossing(s10)
    for F in ("SP", "SN"):
        v = fam_cells(S, F)
        out[F] = (v[0]["R"], v[0]["R_se"], v[0]["n_mid"], v[0]["n_seg"]) if v else None
    sp, sn = out["SP"], out["SN"]
    out["SP_day_band"] = bool(sp and sp[0] + 2 * sp[1] < 0.5 and WIN[0] <= sp[2] <= WIN[1])
    out["SN_crit_band"] = bool(sn and sn[0] - 2 * sn[1] >= 0.5)
    out["readings"] = {"(a) n_mid x (c) throughput": out["SUM_a"], "(b) n_seg x (c) throughput": out["SUM_b"],
                       "(d) count cap": out["CC"], "order": "open owner question (MA-33)"}
    return out


def summarize_l(rows):
    by = {}
    for r in rows:
        by.setdefault(r["label"], []).append(r)
    Lc = {}
    for lab, rs in by.items():
        c = rs[0]["cell"]
        assert all(x["cell"] == c for x in rs), lab
        ok = [x for x in rs if not x["res"]["ext"] and not x["res"]["overflow"]]
        need = 3 if len(rs) == 4 else (2 if len(rs) == 3 else len(rs))

        def mean(key):
            return float(np.mean([x["res"][key] for x in ok])) if ok else float("nan")
        Lc[lab] = dict(cell=c, n=len(rs), npersist=len(ok), persists=len(ok) >= need, n_mid=mean("n_mid"),
                       nseg=mean("nseg"), nopen=mean("nopen"), nwait=mean("nwait"), L=mean("L"), nfrac=mean("nfrac"),
                       k=mean("k"), minfrac=min((x["res"]["nfrac"] for x in ok), default=float("nan")))
    return Lc


def capacity(Lc, skey):
    rungs = sorted([v for v in Lc.values() if v["cell"]["series"] == skey], key=lambda v: v["cell"]["k"])
    if not rungs:
        return None
    kstar, top = rungs[0]["cell"]["k"] - 1, None
    for v in rungs:
        if v["persists"] and v["cell"]["k"] == kstar + 1:
            kstar, top = v["cell"]["k"], v
        else:
            break
    status = "below" if top is None else ("cens" if kstar == rungs[-1]["cell"]["k"] else "in")
    nonmono = any(v["persists"] for v in rungs if v["cell"]["k"] > kstar + 1)
    return dict(kstar=kstar, status=status, nonmonotone=nonmono, lam_star=LADDER[kstar] if kstar >= 0 else None,
                n_mid=top["n_mid"] if top else float("nan"), n_seg=top["nseg"] if top else float("nan"),
                n_open=top["nopen"] if top else float("nan"), L=top["L"] if top else float("nan"),
                minfrac=top["minfrac"] if top else float("nan"))


def loc_band(cap, key):
    if cap is None:
        return "missing"
    if cap["status"] == "below":
        return "C-below"
    n = cap[key]
    if cap["status"] == "cens" and n <= LOCWIN[1]:
        return "C-cens"
    if n < LOCWIN[0]:
        return "C-below"
    if n > LOCWIN[1]:
        return "C-above"
    return "C-in"


def analyse_l(Lc):
    caps = {series_key(s): capacity(Lc, series_key(s)) for s in l_series()}
    out = dict(caps=caps, pairs={})
    for N, rt, sup in [(1000, r, "inf") for r in ("2", "e", "3", "e2")] + [(1000, "2", "sv0.5"), (1000, "e2", "sv0.5"),
                                                                          (10000, "e2", "inf")]:
        cf = caps.get("free|N%d|R%s|%s" % (N, rt, sup))
        cl = caps.get("line36.8|N%d|R%s|%s" % (N, rt, sup))
        if not cf or not cl:
            continue
        testable = not ((cf["status"] == cl["status"] == "below") or (cf["status"] == cl["status"] == "cens"))
        out["pairs"]["N%d|R%s|%s" % (N, rt, sup)] = dict(d=cf["kstar"] - cl["kstar"], testable=testable)
    ds = [p["d"] for p in out["pairs"].values() if p["testable"]]
    if not ds:
        out["MAP"] = "L-U"
    elif sum(d >= 2 for d in ds) >= 2 or any(d >= 3 for d in ds):
        out["MAP"] = "L-I"
    elif all(d <= 1 for d in ds):
        out["MAP"] = "L-N"
    else:
        out["MAP"] = "L-X"
    cc, cf = caps.get("clonal|N1000|Re2|inf"), caps.get("free|N1000|Re2|inf")
    out["ctrl_d"] = (cf["kstar"] - cc["kstar"]) if cc and cf else None
    out["LOC"] = {}
    rhos = []
    for rt in ("2", "e", "3", "e2"):
        cap = caps.get("line36.8|N1000|R%s|inf" % rt)
        out["LOC"][rt] = dict(a=loc_band(cap, "n_mid"), b=loc_band(cap, "n_seg"), d_a=loc_band(cap, "n_mid"))
        if cap and cap["status"] == "in":
            rhos.append(cap["n_seg"] / N_D[rt])
    out["rho"] = rhos
    if not rhos:
        out["S61"] = "H6-U"
    elif all(1 / 3 <= r <= 3 for r in rhos):
        out["S61"] = "H6-D"
    elif all(not (1 / 3 <= r <= 3) for r in rhos):
        out["S61"] = "H6-C"
    else:
        out["S61"] = "H6-X"
    out["readings"] = {"(a) n_mid at cap": {rt: v["a"] for rt, v in out["LOC"].items()},
                       "(b) n_seg at cap": {rt: v["b"] for rt, v in out["LOC"].items()},
                       "(c) throughput": "untestable in Arm L (R_int pinned by the demand bookkeeping, s0)",
                       "(d) count cap": "as (a) and (b): the count at the capacity rung",
                       "mechanism (map effect)": out["MAP"], "order": "open owner question (MA-33)"}
    return out


def score(arm, A, S=None, Lc=None):
    P = {}

    def hm(x):
        return "n/a" if x is None else ("hit" if x else "miss")
    if arm == "S":
        def R(F, MU):
            v = S.get("S|%s|line36.8|M20000|MU%d" % (F, MU))
            return v
        a32, a64 = R("S10", 32), R("S10", 64)
        P["PS1"] = hm(None if not (a32 and a64) else (a32["R"] >= 0.80 and a64["R"] >= 0.80))
        cs = [R("S10", m) for m in (16, 32, 64)]
        P["PS2"] = hm(None if not all(cs) else all(4 <= v["n_mid"] / v["cell"]["MU"] <= 10 for v in cs))
        a512 = R("S10", 512)
        P["PS3"] = hm(None if not a512 else (0.35 <= a512["R"] <= 0.62 and A["crossing"]["band"] in ("X-same",
                                                                                                    "X-down")))
        t, m_, l_ = R("S30", 64), a64, R("S03", 64)
        P["PS4"] = hm(None if not (t and m_ and l_) else (t["R"] < m_["R"] < l_["R"]))
        d64 = R("SD", 64)
        P["PS5"] = hm(None if not d64 else (A["families"]["SD"]["a"] == "S-C" and 0.55 <= d64["R"] <= 0.95))
        P["PS6"] = hm(None if A["SP"] is None else A["SP_day_band"])
        P["PS7"] = hm(None if A["SN"] is None else A["SN"][0] - 2 * A["SN"][1] >= 0.9)
        P["PS8"] = hm(None if not (a32 and a32["n_mid"] > 0) else 2.5 <= a32["n_seg"] / a32["n_mid"] <= 6)
        for x in ("a", "b"):
            P["DAY-S(%s)" % x] = hm(A["SUM_" + x] == "SUM-D")
            P["CRIT-S(%s)" % x] = hm(A["SUM_" + x] == "SUM-C")
    else:
        caps = A["caps"]
        P["PL1"] = hm(A["MAP"] == "L-N")
        P["PL2"] = hm(None if A["ctrl_d"] is None else A["ctrl_d"] >= 2)
        f2, fe2 = caps.get("free|N1000|R2|inf"), caps.get("free|N1000|Re2|inf")
        P["PL3"] = hm(None if not (f2 and fe2) else fe2["kstar"] >= f2["kstar"] + 3)
        P["PL4"] = hm(A["LOC"]["2"]["a"] == "C-below" and A["LOC"]["e2"]["a"] == "C-in")
        P["PL5"] = hm(A["S61"] == "H6-D")
        ok = []
        for mp in ("free", "line36.8"):
            for rt in ("2", "e2"):
                ci, cs_ = caps.get("%s|N1000|R%s|inf" % (mp, rt)), caps.get("%s|N1000|R%s|sv0.5" % (mp, rt))
                if ci and cs_:
                    ok.append(cs_["kstar"] <= ci["kstar"])
        P["PL6"] = hm(None if not ok else all(ok))
        fr = [c["minfrac"] for c in caps.values() if c and c["status"] != "below"]
        P["PL7"] = hm(None if not fr else all(x >= 0.95 for x in fr))
        P["DAY-L"] = hm(A["MAP"] == "L-I" and any(A["LOC"][rt]["a"] == "C-in" or A["LOC"][rt]["b"] == "C-in"
                                                  for rt in A["LOC"]))
        P["DAY-61"] = hm(A["S61"] == "H6-D")
        l2, le2 = caps.get("line36.8|N1000|R2|inf"), caps.get("line36.8|N1000|Re2|inf")
        ratio = (le2["n_mid"] / l2["n_mid"]) if (l2 and le2 and l2["n_mid"] and l2["n_mid"] == l2["n_mid"]) else None
        P["CRIT-L"] = hm(None if ratio is None else (A["MAP"] == "L-N" and ratio >= 2))
        P["CRIT-61"] = "no prediction"
    return P


def analyse(arm, stage="main"):
    rows = load(arm, stage)
    heads = load_headers(arm, stage)
    vals = heads[-1]["validations"] if heads else {}
    if arm == "S":
        ok = bool(vals.get("VS1") and vals.get("VS2"))
        S = summarize_s(rows)
        A = analyse_s(S)
        A["engine_valid"] = ok
        P = score("S", A, S=S)
        if not ok:
            A["note"] = "engine invalid: no band licenses a move (s4 validations)"
        print("ARM S %s: valid %s; families %s; SUM a %s, b %s; CC %s; crossing %s; SP day-band %s; SN crit-band %s" % (
            stage, ok, {F: (v["a"], v["b"]) for F, v in A["families"].items()}, A["SUM_a"], A["SUM_b"], A["CC"],
            A["crossing"], A["SP_day_band"], A["SN_crit_band"]), flush=True)
        for lab in sorted(S):
            v = S[lab]
            print("  %-34s R %.3f +- %.3f  n_mid %.0f  n_seg %.0f  cpu %.2f h  rss %.0f MB" % (
                lab, v["R"], v["R_se"], v["n_mid"], v["n_seg"], v["cpu_h"], v["rss"]), flush=True)
    else:
        ok = bool(vals.get("VL0"))
        Lc = summarize_l(rows)
        A = analyse_l(Lc)
        A["engine_valid"] = ok
        P = score("L", A, Lc=Lc)
        print("ARM L %s: valid %s; MAP %s (pairs %s); ctrl d %s; LOC %s; S61 %s rho %s" % (
            stage, ok, A["MAP"], A["pairs"], A["ctrl_d"], A["LOC"], A["S61"], A["rho"]), flush=True)
        for k, c in A["caps"].items():
            print("  %-26s %s" % (k, c), flush=True)
    print("PREDICTIONS:", " ".join("%s=%s" % kv for kv in P.items()), flush=True)
    sfx = "" if stage == "main" else "_" + stage
    json.dump(dict(arm=arm, stage=stage, validations=vals, analysis=A, predictions=P),
              open(path(arm, "analysis" + sfx, "json"), "w"), indent=1, default=str)


# ------------------------------------------------------------------------------------- local reach runs (s4b)
def reach(name):
    """Small-N runs on the workstation, one process each, < 1 min: show each side's band is reachable (MA-32)."""
    t0 = time.time()
    if name in ("S_day", "S_crit"):
        L = 1.5 if name == "S_day" else 36.8
        rs = []
        for rep in range(2):
            rng = np.random.default_rng(np.random.SeedSequence([SEED, 77, rep, 3]))
            rs.append(soft_map_run(1000, 64 / 1000, 0.01, L, 500, 700, rng))
        k0 = w.indep_rate(1000, 64 / 1000, 0.01)
        m, se = w.mean_se([r["rate"] for r in rs])
        print("reach %s: M 1000, s 0.01, MU 64, line %.1f M, burn 700 + T 500, 2 reps: R_int %.3f +- %.3f, n_mid %.0f, "
              "n_seg %.0f" % (name, L, m / k0, se / k0, np.mean([r["n_mid"] for r in rs]),
                              np.mean([r["n_seg"] for r in rs])), flush=True)
    elif name == "L_map":
        for mp in ("free", "line36.8", "clonal"):
            for lam in (0.2, 0.3):
                rng = np.random.default_rng(np.random.SeedSequence([SEED, 78, int(lam * 100), 3]))
                r = hard_cap_run(300, 0.01, lam, E * E, LMAPS[mp], 300, 1200, rng)
                print("reach L_map: Ncap 300, R e^2, inf, burn 1200 + T 300, %-8s lam %.2f: ext %s t_end %d nopen %.0f "
                      "n_mid %.0f L %.2f nfrac %.2f" % (mp, lam, r["ext"] or r["overflow"], r["t_end"], r["nopen"],
                                                        r["n_mid"], r["L"], r["nfrac"]), flush=True)
    elif name == "L_loc":
        for rt, lams in (("2", (0.1, 0.2)), ("e2", (0.3, 0.45))):
            for lam in lams:
                rng = np.random.default_rng(np.random.SeedSequence([SEED, 79, int(lam * 100), 3]))
                r = hard_cap_run(300, 0.01, lam, RTAGS[rt], LMAPS["line36.8"], 300, 1200, rng)
                print("reach L_loc: Ncap 300, line36.8, inf, burn 1200 + T 300, R %s lam %.2f: ext %s nopen %.0f nseg %.0f n_mid %.0f "
                      "L %.2f (ln R %.2f)" % (rt, lam, r["ext"] or r["overflow"], r["nopen"], r["nseg"], r["n_mid"],
                                              r["L"], math.log(RTAGS[rt])), flush=True)
    else:
        raise SystemExit("unknown reach " + name)
    print("reach %s: %.1f s wall, peak RSS %.0f MB" % (name, time.time() - t0,
                                                      resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024))


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "localsmoke"
    if stage == "localsmoke":
        for arm in (sys.argv[2:3] or ["S", "L"]):
            run_stage(arm, "localsmoke", 1)
            analyse(arm, "localsmoke")
    elif stage == "reach":
        reach(sys.argv[2])
    elif stage in ("hostsmoke", "main"):
        arm = sys.argv[2]
        assert arm in ("S", "L"), arm
        run_stage(arm, stage, sys.argv[3] if len(sys.argv) > 3 else "6")
        if stage == "hostsmoke":
            analyse(arm, "hostsmoke")
    elif stage == "gate":
        gate(sys.argv[2])
    elif stage == "analyse":
        analyse(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "main")
    else:
        raise SystemExit("unknown stage " + stage)
