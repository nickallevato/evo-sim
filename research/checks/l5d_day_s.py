"""L5d -- R-a and R-b of claim C at Day's own s: L5c's explicit two-locus count and two-date bound at s_L5 = 2e-3
(Q44's s_Day = 1e-3; R4-L5 section 9a: s_L5 = 2 s_Day).

THROWAWAY research check.  PRE-REGISTRATION: this docstring is committed with the script, alone (plus its smoke
output), before any run on real inputs at real sizes.  Brief: research/checks/briefs/L5d-design.md (lead, 2026-12-12,
D-70, commit e7e5fc4).  Parent machinery, imported UNCHANGED and md5-checked at import in every process:
l5c_ph2_stage2.py at dc15167 (md5 dad4329808e939e348df6777a5209c11; its section 9 two-date bound and V-cond2 included),
and through it L5 (l5_adna_power.py), L5-C1a (l5_c1a_randsnp.py), L5b (l5b_ph2_weak_s.py) at the md5s in PARENT_MD5.

    research/.venv/bin/python -I research/checks/l5d_day_s.py localsmoke             # workstation, < 1 min, < 500 MB
    research/.venv/bin/python -I research/checks/l5d_day_s.py hostsmoke W <scratch dir>  # builder; smoke + cost
    research/.venv/bin/python -I research/checks/l5d_day_s.py main research/checks/results/raw/l5d
    research/.venv/bin/python -I research/checks/l5d_day_s.py analyse research/checks/results/raw/l5d
Exact host commands: section 8.

------------------------------------------------------------------------------------------------------------------------
1. TARGET CLAIMS AND QUOTES (docs/research/sources/quotes-day.md; tags dialectic, as R4-L5 / R4-L5c)
  Q44 (B2026-01-19-probability-zero-qa, blog 2026-01-19, para 5): "N_e = 10,000 (standard effective population
      constant) T = 22 years (generation, Gurven & Kaplan 2007) L = 51 years (lifespan based on Coale-Demeny-West life
      tables) s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per fixation"
      -> Day's only beneficial s; his slope convention gives s_L5 = 2 x 0.001 = 2e-3 (R4-L5 s9a).
  Q53 (Z23046531 p.6, 2026-09-29): "Across 1.14 million autosomal loci and 7,000 years of European prehistory, zero
      alleles moved from below 50% starting frequency to regional fixation, and zero moved from below 10% to fixation,
      in either run."
  Q55 (blog 2026-01-14, para 5): "The observed fixation count was zero. Not a single allele in 1.2 million crossed from
      rare (<10% frequency) to fixed (>90% frequency) in seven thousand years."
  Claim C (docs/research/claims/C-adna-zero-fixations.md), external `contradicted` (scoped, reading-dependent; the value
  does not rest on R-a or R-b, D-54 F-12).  Rows: R-a (sweeps at Q44's s) `contradicted` (scoped), provisional;
  R-b (s_L5 <= 1e-2) `contradicted` (scoped), provisional.  L5c's post hoc two-date rerun (R4-L5c.md; review
  REVIEW-R4-L5c-rerun-check.md e0acd78; lead rulings D-70) settled CRITIC at s_L5 = 1e-3 (s_Day 5e-4), MIXED at 1e-2,
  left 3e-3 unsettled, and never ran s_L5 = 2e-3 (D-1 of that review: "Settling R-a needs a registered cell set at
  s_L5 = 2e-3").  D-2 (adopted): any settlement at 3e-3 would move R-b to `contested`.

2. WHAT IS RUN (the model, counts, objects E_X, E_B / U_B, PCB, readings: exactly L5c docstring sections 2, 3, 9)
  s_L5 = 2e-3 is not on L5's or C1a's grid (l5.S_GRID), so no C1a run exists to replay.  Stage C (new; C1a's code,
  unchanged): for each 2e-3 cell, c1a.sweep_task_c(2e-3, mode, demog, ns, cx, k, l5.SIZES) runs C1a's forward passes
  and comparator with C1a's seed scheme at a NEW task key k = K_BASE + i (K_BASE = 1000 > the 90 L5 task indices; i =
  the cell's index in CELLS_D order), and writes a C1a-format json to OUT/c1a/c1a_sweep_<cell>.json.  Stage X: L5c's
  task / run_cell (unchanged) then replays those passes with the same k (l5c.KIDX is extended with the 12 keys; L5b's
  c1a_json is routed to OUT/c1a for s = 2e-3 only, with L5b's own label assertions; nothing else is patched), and
  computes E_X, the two-date U_B, PCB, the Rd-P forms, overlap and mechanism, M_DRAW 1,200, as at dc15167.
  Consequence, disclosed: the kept-sweep set at 2e-3 is a fresh draw, not a replay of an earlier run; the per-cell
  check replay_meta compares L5c's replay with stage C's json from the same seeds (code identity at full size), not
  with an earlier result.  The two V-pos controls (const1e4 hard, s_L5 = 0.05 and 0.1) are on C1a's grid and are re-run
  through L5c unchanged from C1a's committed jsons (KIDX as at dc15167); they must reproduce L5c's fix-run jsons.
  Cells (14): main = const1e4, Gravel, Gazave, Nelson (gy 25) x {hard, standing}; gy20 = const1e4_gy20, Gravel_gy20 x
  {hard, standing}; pos = 2 controls.  No 3e-3 cells (section 5b).

3. PREDICTIONS (each can fail; written before any number at s_L5 = 2e-3 exists; disclosures section 8)
  Day in his own terms (recorded, not scored): Q44 gives 19,800 generations per fixation at his s, against about 280
    generations in the 7,000-year window (25 y; 318 at 22 y).  His own frame therefore has no sweep completing in the
    window at his s.  This is a statement about focal fixation, not about the hitchhiking count the bands measure, so
    no band is assigned to it; it is consistent with Rd-F (focal sites only), which L5 settled.
  Day side (steelman; audit's construction, B66): at Q44's s the zero is NOT shown to be the expectation: s_L5 = 2e-3
    is not settled CRITIC; at least one of Rd-S, Rd-P-fix, Rd-P-90 has a non-CRITIC label in the base set or in a
    sensitivity (gy20, ci99), all 14 cells present and valid.  Reachable on real data: at the upper neighbour 3e-3
    (L5c fix run) Rd-P-90 main is MIXED (U_B 2.22, Gazave standing) and gy20 Rd-S / Rd-P-90 are MIXED (7.26 / 29.7,
    const1e4_gy20 hard); the log-s projection to 2e-3 (section 5a) gives gy20 Rd-S 1.70 and Rd-P-90 4.72.
    The DAY band itself (L_X >= 3 in all 8 main cells): unreachable on present evidence.  At both neighbours the
    law-free PCB of Nelson hard (S*, cell total) is 4.9e-18 (1e-3) and 6.7e-7 (3e-3), and L_X <= E_B <= PCB in
    expectation; DAY at 2e-3 would need a non-monotone rise of more than six orders of magnitude.  Measured in-run (P8).
    It is kept in the band table (same form for both sides), marked unreachable, and kept out of any Day tally.
  Critic side (audit's construction; no critic computed this): s_L5 = 2e-3 is settled CRITIC: Rd-S, Rd-P-fix and
    Rd-P-90 all CRITIC, not SENSITIVE (gy20, ci99), V-pos passed.  Reachable on real data: the lower neighbour 1e-3 is
    settled CRITIC with main margins 36x / 4.5e4x / 75x and gy20 margins 7.1x / 800x / 4.9x (max U_B 0.0275, 2.2e-5,
    0.0134; gy20 0.141, 1.25e-3, 0.204).
  Audit (numeric; projections are log-s interpolations between the L5c fix-run neighbours, weight ln2/ln3 = 0.631 on
  3e-3, printed by `reach` from the committed jsons; criterion-only, not blind):
    P1  Rd-S main band CRITIC at ci95 and ci99; max U_B (ci95) in [0.05, 1] (projection 0.263).
    P2  Rd-P-fix main CRITIC (projection 7.1e-3); Rd-P-90 main CRITIC (projection 0.336).
    P3  gy20: Rd-S MIXED (projection 1.70) and Rd-P-90 MIXED (4.72); Rd-P-fix CRITIC (0.081).  Hence 2e-3 is NOT
        settled (Rd-S and Rd-P-90 SENSITIVE) and R-a does not move.  Thin margin (1.7x): can fail either way.
    P4  E_X_hat (S*, cell total with focal part) < 0.01 and L_X < 3 in every main cell.
    P5  Mechanism: in every main cell max population jump of any simulated link between sampling dates < 0.5, and no
        link reaches 0.85.
    P6  V-pos passes at both controls, and both controls reproduce L5c's fix-run jsons in every value except timings
        and RSS (V-repro-pos).
    P7  Overlap at 2e-3: k* <= 2 (1e-3: 2; 1e-2: 1), so every label carries the scope "independent sweeps".
    P8  PCB (S*) of Nelson hard at 2e-3 < 3 (DAY unreachable in that cell under every tau-state law).
    P9  C1a's formula estimate D2 (S*, F_DAY (E_hh + E_f) / n_wc, from stage C) < 1e-10 in every main cell (R4-L5 s9a:
        "E = 0 in every cell at both" neighbours, carried to Q44's s).
  Scoring as worded; any part missed = miss.

4. BANDS, READINGS, SENSITIVITIES, OVERLAP (L5c section 5 unchanged, at the single s = 2e-3; exhaustive)
     DAY       L_X >= 3 in all 8 main cells        (unreachable on present evidence; section 3)
     CRITIC    U_B <= 1 in all 8 main cells
     CONFLICT  both (no move; flags a defect)
     MIXED     neither ("not distinguishable from about one event"; lead wording, D-70, K-3)
     INCOMPLETE a main cell missing; INVALID a main cell failing replay_meta / path / links / V-order
  Values per cell at S* (rule C): L_X = max over the reading's candidates, U_B = max.  Readings (rule RD; not ranked,
  MA-33 open): Rd-S (Z50 v62, Z50 v66, B10 blog), Rd-P-fix (Pz1, Pb9), Rd-P-90 (Pz9, Pb9); Rd-F reported, not in the
  agreement test.  Sensitivities: gy20 (const1e4, Gravel -> their gy 20 cells), ci99.  SENSITIVE / NOT RUN / INVALID
  as in L5c.  Settled = the three readings agree, none SENSITIVE or INCOMPLETE, V-pos passed.  Overlap: k*, k_tight
  as in L5c; label scoped "independent sweeps" unless max k_tight < k*.

5a. REACHABILITY ON REAL DATA (MA-32): `reach` prints, from L5c's committed fix-run jsons at 1e-3 and 3e-3, per reading
  and set (main, gy20) the max U_B (ci95, ci99), the governing cell, the log-s projection to 2e-3, and the PCB of
  Gravel hard and Nelson hard.  The side lines of section 3 quote its output.
5b. 3e-3: NOT RUN, decided in advance (brief: "if the cost allows, more replicates / finer bound at 3e-3 ... register
  exactly which").  `reach` also tests whether more replicates could settle 3e-3 under the registered rules, from the
  fix-run Hansen-Hurwitz estimates and SEs: a label is reachable for (reading, set) if CRITIC: every cell's every
  candidate est - 3 SE <= 1; MIXED: some est + 3 SE > 1; DAY: in every cell the best candidate's explicit E_X est + 3 SE >= 3.  Settlement needs
  one label reachable for all six (reading, set) pairs.  Result (computed before this commit): Rd-P-fix main admits
  only CRITIC (max est 0.137 + 3 SE = 0.26) and Rd-S gy20 admits only MIXED (const1e4_gy20 hard v66 Z50 est 6.57,
  13.9 SE above 1), so no replicate count settles 3e-3.  A finer grid cannot either: the Rd-P bounds (ptail) are
  analytic, with no grid rounding, and const1e4_gy20 Pz9's bound estimate is 26.9 (SE 1.56).  Settling 3e-3 needs a
  tighter bound (new mathematics), outside this brief.  So L5d registers no 3e-3 cell; 3e-3 stays unsettled.

6. VERDICT MOVES (mirror, MA-31; proposals for the lead; one label at 2e-3, settled as section 4)
  Row R-a (sweeps at Q44's s; s_L5 = 2e-3 = s_Day 1e-3):
     DAY settled     -> `supported` (scoped: "explicit model, Day's sampling and s, independent sweeps, R4 L5d")
     CRITIC settled  -> `contradicted` (scoped; value unchanged; comment "settled at Q44's s by R4 L5d, independent
                        sweeps"; removes "provisional")
     MIXED settled   -> `contested` (scoped; "not distinguishable from about one event")
     CONFLICT        -> no move (defect flagged)
     unsettled       -> no move; every reading's label (base, gy20, ci99) recorded beside R-a; the lead rules under
                        rule RD (MA-33 open); the comment stays without "settled".
  Row R-b (s_L5 <= 1e-2; registered L5c s6 rule, adopted D-70: all s settled with one label -> that label; settled with
     different labels -> `contested`; any unsettled -> no move).  L5d adds 2e-3 to the set {1e-3 CRITIC, 3e-3
     unsettled, 1e-2 MIXED}.  3e-3 stays unsettled (5b), so R-b does NOT move under any L5d outcome, for either side.
     Recorded with it: D-2 (any settlement at 3e-3 -> `contested`, because 1e-3 and 1e-2 already differ); the 2e-3
     label (a CRITIC extends the CRITIC range to Q44's s; a MIXED or SENSITIVE adds a second non-CRITIC point at or
     below Day's s).
  C external field: no move under any outcome (it does not rest on R-a or R-b, D-54 F-12).  If R-a moves, the lead
     re-derives the claim's readings table (R-a's row), both directions alike.
  PH-2 (an s_L5 = 1e-3 figure, ruled under D-70): no move.  The 2e-3 brackets (C1a D2_tp, stage C) are printed against
     U_B, descriptive only.  C1, C1a: no move.

7. VALIDATIONS (main runs the pre-run ones first; any FAIL stops main before any cell; per-cell failures -> INVALID)
  V-md5      (import, every process) l5c at dc15167 and the three parents have the md5s in PARENT_MD5.
  V-keys     l5c.v_keys (C1a's 38 jsons; PH-2 within 0.1%); every routed 2e-3 json passes L5b's c1a_json assertions.
  V-route    (pre-run) l5c.v_replay_small at L5b's D_SIZES on four 2e-3 cells (const1e4 hard, const1e4 standing,
             Nelson hard, Gravel standing): L5c's run_pass_x equals C1a's run_pass_c column for column under the new
             keys.
  V-neutral, V-LD, V-cond with V-cond2, V-tab: l5c's functions at their registered FULL sizes (V-cond R1 200,000,
             R2 100,000; V-cond2 is the two-date-bound test with teeth; the D-54 reviewer's builder run passed it).
  per cell   replay_meta (L5c replay vs stage C json: n_wc, n_kept, entries, passes), path, links (L5c), V-order.
  V-pos      L5c's rule (L_X (S*) >= 3 at both controls); failing it credits no band to either side.
  V-repro-pos the two controls equal L5c's fix-run jsons (raw/l5c_fix/) in hh, pcb, pcb_1date, focal_S, focal_P, mech,
             overlap, bracket, checks and meta except secs and rss_mb.  Reported; a difference is disclosed and the lead
             decides (it would mean the host does not reproduce L5c's computation).

8. PLAN, COST, SEEDS, OUTPUTS, DISCLOSURES
  Fixed plan (C-2 lesson; no cost-based drops): all 14 cells, M_DRAW 1,200, W_MAIN = 4 workers, HEAVY_MAX 2 with the
  heavy set HEAVY (Nelson hard and standing, Gravel and Gravel_gy20 standing: n_kept > 60,000 or entries > 3e8 at the
  1e-3 neighbour; the two controls: RSS 1.9 / 3.4 GB in the fix run), submission order ORDER.  A cell that fails is
  re-run once with the same seeds (resumable; values identical by construction); no cell is ever dropped.
  Host: builder (8 vCPU, 7.9 GB; brief: <= 6 workers).  Never commit from the host.
  Seeds: stage C = C1a's ([ROOT_SEED, TAG, 1, k, pass] forward, [.., 21, k, pass] comparator) at k = 1000 + i;
  stage X = L5c's keys 90-97 at the same k.  Controls: L5c's keys at their L5 task index (as the fix run).
  Smoke (hostsmoke W DIR, builder): every one of the 14 cells through the real entry point (task_d) and worker pool at
  SMOKE_D (l5.SMOKE_SIZES, B_CAP 2e6, MAXPASS 3), M_DRAW 40 (stage C + stage X; prints timings, checks, route_meta only); pre-run validations at
  reduced replicates (code path, timing); full-size pass-1 replay anchors (Nelson hard, Nelson standing, const1e4 hard
  at 2e-3: wall, peak RSS, kept, entries, passes only); then the cost projection.  No value at 2e-3 is printed.
  Cost projection (printed by hostsmoke; method fixed here): per 2e-3 cell, stage C = C1a's builder secs_l5 + secs_comp
  interpolated in log s (weight 0.631 on 3e-3); stage X = 2 x pass 1 (anchor-measured where an anchor exists, else
  h x interpolated secs_l5, h = median anchor pass-1 / interpolated secs_l5) + interpolated (pcb + sim + win + values)
  from the fix run's walls (raw/l5c_fix_main.out, na-workhorse W 3); controls = their fix-run walls; validations =
  smoke time x replicate ratio; LPT makespan with W and HEAVY_MAX; RSS = interpolated fix-run RSS.
  SMOKE RESULTS AND COST: section 8a.
  Host commands (lead; builder; check `uptime` and `free -m` first; never commit from the host):
    rsync -a research/checks/l5d_day_s.py research/checks/l5c_ph2_stage2.py research/checks/l5b_ph2_weak_s.py \
        research/checks/l5_c1a_randsnp.py research/checks/l5_adna_power.py builder:projects/evo-sim/research/checks/
    rsync -a --exclude '*.npz' research/checks/results/raw/l5c_fix research/checks/results/raw/l5c_fix_main.out \
        builder:projects/evo-sim/research/checks/results/raw/
    (C1a's jsons raw/l5c1a/ and L5's raw/l5/ are already on builder; V-keys asserts them)
    ssh -o BatchMode=yes builder 'cd ~/projects/evo-sim; nohup research/.venv/bin/python -I \
        research/checks/l5d_day_s.py main research/checks/results/raw/l5d > research/checks/results/raw/l5d_main.out \
        2>&1 < /dev/null &'
    then: ... l5d_day_s.py analyse research/checks/results/raw/l5d > research/checks/results/raw/l5d_analysis.txt
    record hostname, start/end, md5s (script, parents, outputs) in research/checks/results/raw/l5d.host;
    collect: rsync -a builder:projects/evo-sim/research/checks/results/raw/l5d* research/checks/results/raw/
    (OUT/l5d_tables.npz and OUT/c1a/*.json: md5 in the host file; the c1a jsons are committed, they are small)
8a. SMOKE RESULTS AND COST (measured before this commit; outputs committed with the script)
  localsmoke (workstation; raw/l5d_smoke_local.out): 34 s, peak RSS 145 MB; reach as quoted in sections 3 and 5b;
    V-route at L5b TINY_SIZES identical (const1e4 hard, Gravel_gy20 standing, 2e-3); end-to-end tiny cells ok,
    replay_meta / path / links / route_meta true; analyse code path ok; values discarded.
  hostsmoke run 1 (builder, W 6; killed by the designer after the first launch error): Nelson cells kept no
    within-window sweep at l5.SMOKE_SIZES (n_wc = 0), so L5b's c1a_json assertion failed; and analyse's P9 line raised
    KeyError when a main cell was missing.  Fixes before this commit: SMOKE_D (B_CAP 2e6), P9 guarded.  No log kept.
  hostsmoke run 2 (raw/l5d_smoke_host_a.out, W 6, SMOKE_D with B_CAP 2e6 only): Nelson standing still n_wc = 0 (B is
    set by pf, not B_CAP; one pass) -> MAXPASS 3 added to SMOKE_D.  Every other cell ok; analyse code path ok.  Its
    full-size pass-1 anchors (builder, 2e-3; timing and size only): Nelson hard 1,241 s, 559 MB, kept 137,996,
    entries 4.0e8, 2 passes; Nelson standing 230 s, 957 MB, kept 190,752, 2.9e6, 3 passes; const1e4 hard 196 s,
    223 MB, kept 21,120, 6.1e7, 1 pass.  h (L5c replay / C1a pass) = 1.11.
  hostsmoke run 3 (raw/l5d_smoke_host.out, W 4 = W_MAIN, final code; anchors read from run 2): all 14 cells through
    task_d and the forkserver pool, checks all true, route_meta true in all 12 2e-3 cells; pre-run validations at
    reduced replicates PASS (V-keys, V-route at D_SIZES on four 2e-3 cells, V-neutral, V-LD, V-cond with V-cond2);
    tables + V-tab PASS; analyse code path ok; 103 s.
  Cost projection (method above): per cell 128 s (Gazave standing) to 4,197 s (Nelson hard); CPU 3.7 h; makespan
    1.27 h at W 4 (x1.5: 1.9 h), 1.21 h at W 5 or 6 (Nelson hard sets it); full-size validations about 40 s plus
    V-route; projected peak RSS 6.1 GB at W 4, 6.5 GB at W 5, 6.95 GB at W 6 against 0.9 x 7.9 GB = 7.1 GB (heaviest
    pair: control s = 0.1, 3.4 GB; Nelson standing 2e-3, 1.9 GB interpolated).  W_MAIN = 4: the same makespan within
    4%, with 1 GB of headroom for the interpolated RSS.  From L5c's measured cell times alone (l5c_fix_main.out,
    na-workhorse W 3, log-s interpolation of the neighbours' walls plus C1a's builder walls for stage C) the 14 cells
    take about 5.9 CPU-hours and the makespan is Nelson hard's, about 7,300 s (2.0 h); the difference is host speed
    (anchor h 1.11 on idle builder against fix-run pass-1 / C1a ratios up to 2.6 on a loaded workhorse).
  Disclosures: before this docstring the designer had read R4-L5c's rerun results (l5c_fix_analysis.txt: every band,
  per-cell U_B, PCB, PH-2), REVIEW-R4-L5c-rerun-check.md, the per-cell Hansen-Hurwitz estimates and SEs of the 3e-3
  fix-run cells (for 5b), C1a's meta and comp D2 at 1e-3 and 3e-3, and the fix run's per-cell walls and RSS.  No value
  at s_L5 = 2e-3 had been computed or seen.  The projections in section 3 rest on those neighbours; P1-P9 and both
  side lines are criterion-only, not blind.  Not reached (both sides): as L5c (Hill-Robertson beyond the k-push bound,
  admixture, migration, genotype error, capture heterogeneity, non-additive dominance).
"""
import os
import sys
import json
import time
import math
import hashlib

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PARENT_MD5 = {"l5c_ph2_stage2.py": "dad4329808e939e348df6777a5209c11",
              "l5b_ph2_weak_s.py": "0f801f2f11a3c1ca467a0f76936998a3",
              "l5_c1a_randsnp.py": "592baec774b9ae24fe32e5e70be1b19d",
              "l5_adna_power.py": "89607a4b09cb2df0c71ed467047bcd02"}
for _fn, _md5 in PARENT_MD5.items():
    with open(os.path.join(HERE, _fn), "rb") as _f:
        assert hashlib.md5(_f.read()).hexdigest() == _md5, "V-md5 FAIL: %s is not the registered version" % _fn

import numpy as np
import l5_adna_power as l5
import l5_c1a_randsnp as c1a
import l5b_ph2_weak_s as l5b
import l5c_ph2_stage2 as l5c
from l5_adna_power import F_DAY

S_D = 2e-3
K_BASE = 1000
M_DRAW = 1200
W_MAIN = 4
HEAVY_MAX = 2
PHI = math.log(2.0) / math.log(3.0)                   # log-s weight of 3e-3 when interpolating to 2e-3
LO, HI = l5c.LO, l5c.HI
MAIN, GY20, MODES, CKEY, CANDS = l5c.MAIN, l5c.GY20, l5c.MODES, l5c.CKEY, l5c.CANDS
RDS = ["Rd-S", "Rd-P-fix", "Rd-P-90", "Rd-F"]
# smoke sizes: l5.SMOKE_SIZES with B_CAP 2e6 and MAXPASS 3 (at l5.SMOKE_SIZES the Nelson cells kept no within-window
# sweep, n_wc = 0, and L5b's c1a_json asserts n_wc > 0: first two hostsmokes, 2026-12-12, before this commit)
SMOKE_D = dict(l5.SMOKE_SIZES, B_CAP=2.0e6, MAXPASS=3)
RD3 = ["Rd-S", "Rd-P-fix", "Rd-P-90"]
FIX_DIR = os.path.join(HERE, "results", "raw", "l5c_fix")
FIX_OUT = os.path.join(HERE, "results", "raw", "l5c_fix_main.out")

assert len(l5c.TL) < K_BASE and l5c.S_POS == [5e-2, 1e-1] and l5c.M_DRAW == M_DRAW
assert l5c.LO == 1.0 and l5c.HI == 3.0 and l5c.READ_P == {"Rd-P-fix": ("Pz1", "Pb9"), "Rd-P-90": ("Pz9", "Pb9")}
assert S_D not in l5.S_GRID

CELLS_D = ([(d, mo, S_D, "main") for d in MAIN for mo in MODES] +
           [(GY20[d], mo, S_D, "gy20") for d in GY20 for mo in MODES])
POS = [("const1e4", "hard", s, "pos") for s in l5c.S_POS]
CELLS = CELLS_D + POS
KNEW = {(S_D, c[1], c[0]): K_BASE + i for i, c in enumerate(CELLS_D)}
HEAVY = {("Nelson", "hard", S_D), ("Nelson", "standing", S_D), ("Gravel", "standing", S_D),
         ("Gravel_gy20", "standing", S_D), ("const1e4", "hard", 5e-2), ("const1e4", "hard", 1e-1)}
ORDER = ([("Nelson", "hard", S_D), ("Nelson", "standing", S_D), ("const1e4", "hard", 1e-1),
          ("const1e4", "hard", 5e-2), ("Gazave", "hard", S_D), ("Gravel", "hard", S_D), ("const1e4", "hard", S_D),
          ("Gravel_gy20", "hard", S_D), ("const1e4_gy20", "hard", S_D), ("Gravel", "standing", S_D),
          ("Gravel_gy20", "standing", S_D)] +
         [(d, "standing", S_D) for d in ("Gazave", "const1e4", "const1e4_gy20")])
assert sorted(ORDER) == sorted(c[:3] for c in CELLS) and len(set(ORDER)) == 14

# the only two patches: new task keys for 2e-3, and the C1a-json route for 2e-3 (L5b's own assertions kept)
for _key, _k in KNEW.items():
    assert _key not in l5c.KIDX
    l5c.KIDX[_key] = _k
_ROUTE = {"dir": None}
_C1A_JSON_ORIG = l5b.c1a_json


def c1a_json_routed(dname, mode, s):
    if abs(s - S_D) > 1e-15:
        return _C1A_JSON_ORIG(dname, mode, s)
    assert _ROUTE["dir"] is not None, "route dir not set"
    keep = l5b.C1A_DIR
    try:
        l5b.C1A_DIR = _ROUTE["dir"]
        return _C1A_JSON_ORIG(dname, mode, s)
    finally:
        l5b.C1A_DIR = keep


l5b.c1a_json = c1a_json_routed


def set_route(outdir):
    _ROUTE["dir"] = os.path.join(outdir, "c1a")
    os.makedirs(_ROUTE["dir"], exist_ok=True)


# ------------------------------------------------------------------------------------------------ stage C + X
def stage_c(dname, mode, s, sz):
    """C1a's own sweep_task_c at a new key; writes a C1a-format json into the route dir (resumable)."""
    fn = os.path.join(_ROUTE["dir"], "c1a_sweep_%s_%s_s%g.json" % (dname, mode, s))
    if os.path.exists(fn):
        return fn, 0.0
    t0 = time.time()
    d = l5b.DEMOG[dname]
    k = KNEW[(s, mode, dname)]
    res, _arrays = c1a.sweep_task_c(s, mode, d, l5.get_ns(d[2], sz), c1a.get_cx(d[2], sz), k, sz)
    res["meta"]["task"] = "l5d_c1a_%s" % l5c.cname(dname, mode, s)
    res["meta"]["k"] = k
    res["meta"]["wall"] = round(time.time() - t0, 1)
    with open(fn + ".tmp", "w") as f:
        json.dump(res, f, default=l5c._json_np)
    os.replace(fn + ".tmp", fn)
    return fn, time.time() - t0


def task_d(a):
    dname, mode, s, outdir, sz, mdraw, tabfn, smoke = a
    set_route(outdir)
    tc = 0.0
    if abs(s - S_D) < 1e-15:
        _, tc = stage_c(dname, mode, s, sz)
    fn, info = l5c.task((dname, mode, s, outdir, sz, mdraw, tabfn, smoke))
    route = None
    if abs(s - S_D) < 1e-15:
        with open(fn) as f:
            m = json.load(f)["meta"]
        jm = l5b.c1a_json(dname, mode, s)["meta"]
        route = bool(m["n_wc"] == jm["n_wc"] and m["n_kept"] == jm["n_kept"] and m["entries"] == jm["entries"] and
                     m["passes"] == jm["passes"] and m["k"] == jm["k"])
    print("stage %s" % json.dumps(dict(cell=l5c.cname(dname, mode, s), stage_c=round(tc, 1), route_meta=route)),
          flush=True)
    return fn, dict(info or {}, stage_c=round(tc, 1), route_meta=route)


def run_pool_d(cells, outdir, sz, mdraw, tabfn, workers, smoke=False):
    import multiprocessing as mp
    pending = [c for c in ORDER if c in cells]
    running, infos, ok = {}, [], True
    with mp.get_context("forkserver").Pool(workers, maxtasksperchild=1) as pool:
        while pending or running:
            nh = sum(c in HEAVY for c in running)
            for c in list(pending):
                if len(running) >= workers:
                    break
                if c in HEAVY and nh >= HEAVY_MAX:
                    continue
                running[c] = pool.apply_async(task_d, ((c[0], c[1], c[2], outdir, sz, mdraw, tabfn, smoke),))
                pending.remove(c)
                nh += c in HEAVY
            for c in list(running):
                if running[c].ready():
                    try:
                        infos.append(running[c].get()[1])
                    except Exception as ex:
                        ok = False
                        print("FAILED %s: %r" % (l5c.cname(*c), ex), flush=True)
                    del running[c]
            time.sleep(1.0)
    return ok, infos


# ------------------------------------------------------------------------------------------------ validations
V_ROUTE_CELLS = (("const1e4", "hard", S_D), ("const1e4", "standing", S_D), ("Nelson", "hard", S_D),
                 ("Gravel", "standing", S_D))


def prerun_validations(full=True):
    ok, tt = {}, {}
    for name, fn in (("V-keys", l5c.v_keys),
                     ("V-route", lambda: l5c.v_replay_small(cells=V_ROUTE_CELLS)),
                     ("V-neutral", (lambda: l5c.v_neutral()) if full else (lambda: l5c.v_neutral(R=8_000))),
                     ("V-LD", (lambda: l5c.v_ld()) if full else (lambda: l5c.v_ld(R=4_000))),
                     ("V-cond", (lambda: l5c.v_cond()) if full else (lambda: l5c.v_cond(R1=40_000, R2=20_000)))):
        t0 = time.time()
        ok[name] = bool(fn())
        tt[name] = round(time.time() - t0, 1)
    return ok, tt


# ------------------------------------------------------------------------------------------------ reachability
def _fix(d, mo, s):
    with open(os.path.join(FIX_DIR, "l5c_%s.json" % l5c.cname(d, mo, s))) as f:
        c = json.load(f)
    m = c["meta"]
    assert m["demog"] == d and m["mode"] == mo and abs(m["s"] - s) < 1e-15 and m["mdraw"] == M_DRAW
    assert c["bound_dates"] == [7, 6]
    return c


def _sets():
    return {"main": [(d, mo) for d in MAIN for mo in MODES],
            "gy20": [(GY20.get(d, d), mo) for d in MAIN for mo in MODES]}


def _est_keys(rd):
    if rd == "Rd-S":
        return [("B1|%s" % ck, "focal_S", ck) for ck in CKEY]
    return [("BP|%s" % pk, "focal_P", pk) for pk in l5c.READ_P[rd]]


def reach(out=print):
    """Section 5a / 5b, from L5c's committed fix-run jsons (values already seen; no 2e-3 value)."""
    ext = {}
    out("== reach (5a): neighbours 1e-3 and 3e-3 (L5c fix run), projection to 2e-3 (log-s weight %.3f on 3e-3)" % PHI)
    for setn, cells in _sets().items():
        for rd in RD3:
            row = {}
            for s in (1e-3, 3e-3):
                v95 = [(l5c.reading_vals(_fix(d, mo, s), rd, "ci95")[1], d, mo) for d, mo in cells]
                v99 = [l5c.reading_vals(_fix(d, mo, s), rd, "ci99")[1] for d, mo in cells]
                row[s] = (max(v95), max(v99))
            a, b = row[1e-3][0][0], row[3e-3][0][0]
            proj = math.exp((1 - PHI) * math.log(a) + PHI * math.log(b)) if a > 0 and b > 0 else float("nan")
            ext[(setn, rd)] = proj
            out("  %-4s %-8s 1e-3 max U_B %.4g (%s %s; ci99 %.4g)  3e-3 %.4g (%s %s; ci99 %.4g)  -> 2e-3 proj %.3g %s"
                % (setn, rd, a, row[1e-3][0][1], row[1e-3][0][2], row[1e-3][1], b, row[3e-3][0][1], row[3e-3][0][2],
                   row[3e-3][1], proj, "CRITIC" if proj <= LO else "MIXED"))
    for d in ("Gravel", "Nelson"):
        p = []
        for s in (1e-3, 3e-3):
            c = _fix(d, "hard", s)
            p.append(max(c["meta"]["scale"] * (c["pcb"][ck] + c["focal_S"][ck]) for ck in CKEY))
        out("  PCB (S*, law-free) %s hard: 1e-3 %.3g, 3e-3 %.3g (DAY needs L_X >= 3 <= PCB)" % (d, p[0], p[1]))
    out("== reach (5b): can more replicates settle 3e-3? (est +- 3 SE per cell and candidate, fix run)")
    adm = {}
    for setn, cells in _sets().items():
        for rd in RD3:
            crit_ok, mixed_ok, worst = True, False, None
            for d, mo in cells:
                c = _fix(d, mo, 3e-3)
                sc = c["meta"]["scale"]
                for key, fk, ck in _est_keys(rd):
                    h = c["hh"][key]
                    est, se = sc * (h["est"] + c[fk][ck]), sc * h["se"]
                    crit_ok &= est - 3 * se <= LO
                    mixed_ok |= est + 3 * se > LO
                    if worst is None or est > worst[0]:
                        worst = (est, se, "%s %s %s" % (d, mo, ck))
            day_ok = True
            for d, mo in cells:
                c = _fix(d, mo, 3e-3)
                sc = c["meta"]["scale"]
                day_ok &= max(sc * (c["hh"][key.replace("B1|", "X|").replace("BP|", "XP|")]["est"] + c[fk][ck] +
                                    3 * c["hh"][key.replace("B1|", "X|").replace("BP|", "XP|")]["se"])
                              for key, fk, ck in _est_keys(rd)) >= HI
            adm[(setn, rd)] = {lab for lab, v in (("CRITIC", crit_ok), ("MIXED", mixed_ok), ("DAY", day_ok)) if v}
            out("  %-4s %-8s reachable labels %s; governing %s est %.3g SE %.3g (%.1f SE from 1)" % (
                setn, rd, sorted(adm[(setn, rd)]), worst[2], worst[0], worst[1],
                (worst[0] - LO) / worst[1] if worst[1] > 0 else float("inf")))
    common = set.intersection(*adm.values())
    out("  3e-3 settlement reachable by replicates: %s (common label: %s)" % (bool(common), sorted(common) or "none"))
    return ext, common


# ------------------------------------------------------------------------------------------------ analyse
def load_cells(outdir):
    cells = {}
    for dname, mode, s, role in CELLS:
        fn = os.path.join(outdir, "l5c_%s.json" % l5c.cname(dname, mode, s))
        if os.path.exists(fn):
            with open(fn) as f:
                c = json.load(f)
            m = c["meta"]
            assert m["demog"] == dname and m["mode"] == mode and abs(m["s"] - s) < 1e-15, fn
            assert c["bound_dates"] == [7, 6] and set(c["hh"]) >= {"X|%s" % ck for ck in CKEY}, fn
            cells[(dname, mode, s)] = c
    return cells


def v_repro_pos(cells):
    res = {}
    for d, mo, s, _ in POS:
        c = cells.get((d, mo, s))
        fn = os.path.join(FIX_DIR, "l5c_%s.json" % l5c.cname(d, mo, s))
        if c is None or not os.path.exists(fn):
            res[s] = None
            continue
        with open(fn) as f:
            r = json.load(f)
        same = all(c[k] == r[k] for k in ("hh", "pcb", "pcb_1date", "focal_S", "focal_P", "mech", "overlap",
                                          "bracket", "checks"))
        strip = lambda m: {k: v for k, v in m.items() if k not in ("secs", "rss_mb")}
        same &= strip(c["meta"]) == strip(r["meta"])
        res[s] = bool(same)
    return res


def analyse(outdir, out=print):
    set_route(outdir)
    cells = load_cells(outdir)
    get = cells.get
    out("== cells present: %d of %d" % (len(cells), len(CELLS)))
    for key in sorted(cells, key=lambda k: (k[2], k[0], k[1])):
        c = cells[key]
        out("  %-34s %s V-order %s" % (l5c.cname(*key), c["checks"], l5c.cell_valid(c)))
    for d, mo, s, _ in CELLS_D:                     # V-keys on the routed jsons (L5b's assertions)
        if (d, mo, s) in cells:
            l5b.c1a_json(d, mo, s)
    pos = [get(c[:3]) for c in POS]
    vpos = all(c is not None and l5c.cell_valid(c) and l5c.reading_vals(c, "Rd-S", "ci95")[0] >= HI for c in pos)
    for (d, mo, s, _), c in zip(POS, pos):
        if c is not None:
            out("  V-pos s=%g: L_X (S*) %.4g" % (s, l5c.reading_vals(c, "Rd-S", "ci95")[0]))
    out("V-pos: %s" % ("PASS" if vpos else "FAIL"))
    rp = v_repro_pos(cells)
    out("V-repro-pos (controls equal L5c fix-run jsons): %s" % rp)
    s = S_D
    main = [get((d, mo, s)) for d in MAIN for mo in MODES]
    gyc = [get((GY20.get(d, d), mo, s)) for d in MAIN for mo in MODES]
    r_s = {}
    for rd in RDS:
        if any(c is None for c in main):
            r_s[rd] = dict(label="INCOMPLETE")
            out("s=%g %-9s INCOMPLETE" % (s, rd))
            continue
        if not all(l5c.cell_valid(c) for c in main):
            r_s[rd] = dict(label="INVALID")
            out("s=%g %-9s INVALID" % (s, rd))
            continue
        lv = [l5c.reading_vals(c, rd, "ci95") for c in main]
        base = l5c.band([a for a, b in lv], [b for a, b in lv])
        l99 = [l5c.reading_vals(c, rd, "ci99") for c in main]
        sens = {"ci99": l5c.band([a for a, b in l99], [b for a, b in l99])}
        if any(c is None for c in gyc):
            sens["gy20"] = "NOT RUN"
        elif not all(l5c.cell_valid(c) for c in gyc):
            sens["gy20"] = "INVALID"
        else:
            lg = [l5c.reading_vals(c, rd, "ci95") for c in gyc]
            sens["gy20"] = l5c.band([a for a, b in lg], [b for a, b in lg])
            sens["gy20_max_ub"] = max(b for a, b in lg)
        lab_sens = {k: v for k, v in sens.items() if k in ("ci99", "gy20")}
        r_s[rd] = dict(label=base, sens=sens, sensitive=any(v != base for v in lab_sens.values()),
                       incomplete=sens["gy20"] in ("NOT RUN", "INVALID"),
                       min_lx=min(a for a, b in lv), max_ub=max(b for a, b in lv),
                       max_ub99=max(b for a, b in l99))
        out("s=%g %-9s %-9s L_X min %.4g  U_B max %.4g (ci99 %.4g)  sens %s" % (
            s, rd, base, r_s[rd]["min_lx"], r_s[rd]["max_ub"], r_s[rd]["max_ub99"], sens))
    kstar, ktight, bounded = None, None, False
    if all(c is not None and l5c.cell_valid(c) for c in main):
        for kk in l5c.K_OVER:
            if max(l5c.reading_vals(c, "Rd-S", "ci95", kk)[1] for c in main) > LO:
                kstar = kk
                break
        ktight = max(c["overlap"]["k_tight"] for c in main)
        lps = max(c["overlap"]["links_per_snp"] for c in main)
        bounded = kstar is None or ktight < kstar
        out("s=%g overlap: k* %s, max k_tight %.3g, max weighted links per panel SNP %.3g -> %s" % (
            s, ">10" if kstar is None else kstar, ktight, lps, "bounded" if bounded else "independent sweeps"))
    agree = len({r_s[rd]["label"] for rd in RD3}) == 1
    lab = r_s["Rd-S"]["label"]
    settled = (agree and lab in ("DAY", "CRITIC", "MIXED") and vpos and
               not any(r_s[rd].get("sensitive") or r_s[rd].get("incomplete") for rd in RD3))
    out("s=%g readings agree: %s; settled: %s%s" % (s, agree, settled, (" -> %s" % lab) if settled else ""))
    # per-cell table, PCB, stage-C formula and bracket (descriptive)
    out("== per cell at s_L5 = 2e-3 (S*; cell totals incl. focal): E_X, L_X, U_B, PCB, TP, F; C1a formula D2 and "
        "bracket D2_tp (stage C); mech")
    pcb_nh, formula = None, {}
    for d in MAIN + list(GY20.values()):
        for mo in MODES:
            c = get((d, mo, s))
            if c is None:
                continue
            sc = c["meta"]["scale"]
            f = lambda key, ck: sc * (c["hh"]["%s|%s" % (key, ck)]["est"] + c["focal_S"][ck])
            lx, ub = l5c.reading_vals(c, "Rd-S", "ci95")
            pcb = max(sc * (c["pcb"][ck] + c["focal_S"][ck]) for ck in CKEY)
            if (d, mo) == ("Nelson", "hard"):
                pcb_nh = pcb
            j = l5b.c1a_json(d, mo, s)
            fd2 = max(F_DAY * (j["comp"]["D2"][dn][st]["E_hh"] + j["comp"]["D2"][dn][st]["E_f"]) / j["meta"]["n_wc"]
                      for dn, st in CANDS)
            formula[(d, mo)] = fd2
            out("  %-30s E_X %.3g  L_X %.3g  U_B %.3g  PCB %.3g  TP %.3g  F %.3g  D2 %.3g  bracket(v62 Z50) %.4g  "
                "mech %s" % (l5c.cname(d, mo, s), max(f("X", ck) for ck in CKEY), lx, ub, pcb,
                             max(f("TP", ck) for ck in CKEY), max(f("F", ck) for ck in CKEY), fd2,
                             c["bracket"]["v62|Z50"],
                             {k2: c["mech"][k2] for k2 in ("max_jump", "n_jump_ge_085", "max_focal_net")}))
    # predictions
    out("== predictions (section 3)")
    sc_ = lambda b: "hit" if b else "MISS"
    lbl = lambda rd: r_s[rd]["label"]
    complete = all(c is not None and l5c.cell_valid(c) for c in main + gyc)
    non_crit = complete and any(lbl(rd) != "CRITIC" or
                                any(v != "CRITIC" for k, v in r_s[rd]["sens"].items() if k in ("ci99", "gy20"))
                                for rd in RD3)
    crit = settled and lab == "CRITIC"
    out("Day side (steelman, audit's construction): %s" % sc_(non_crit))
    out("Critic side (audit's construction): %s" % sc_(crit))
    out("DAY band reachable in-run (PCB Nelson hard >= 3): %s" % (pcb_nh is not None and pcb_nh >= HI))
    g = lambda rd: r_s[rd].get("sens", {}).get("gy20")
    exs = lambda c: max(c["meta"]["scale"] * (c["hh"]["X|%s" % ck]["est"] + c["focal_S"][ck]) for ck in CKEY)
    p = {}
    p[1] = (lbl("Rd-S") == "CRITIC" and r_s["Rd-S"]["sens"]["ci99"] == "CRITIC" and
            0.05 <= r_s["Rd-S"]["max_ub"] <= 1.0)
    p[2] = lbl("Rd-P-fix") == "CRITIC" and lbl("Rd-P-90") == "CRITIC"
    p[3] = g("Rd-S") == "MIXED" and g("Rd-P-90") == "MIXED" and g("Rd-P-fix") == "CRITIC" and not settled
    p[4] = all(c is not None and exs(c) < 0.01 and l5c.reading_vals(c, "Rd-S", "ci95")[0] < HI for c in main)
    p[5] = all(c is not None and c["mech"]["max_jump"] < 0.5 and c["mech"]["n_jump_ge_085"] == 0 for c in main)
    p[6] = vpos and all(v is True for v in rp.values())
    p[7] = kstar is not None and kstar <= 2
    p[8] = pcb_nh is not None and pcb_nh < HI
    p[9] = all((d, mo) in formula and formula[(d, mo)] < 1e-10 for d in MAIN for mo in MODES)
    for i in range(1, 10):
        out("P%d: %s" % (i, sc_(p[i])))
    # proposed moves
    out("== proposed moves (the lead rules; mirror table, section 6)")
    scope = "" if bounded else ", independent sweeps"
    val = {"DAY": "`supported` (scoped: explicit model, Day's sampling and s%s, R4 L5d)" % scope,
           "CRITIC": "`contradicted` (scoped; value unchanged; settled at Q44's s by R4 L5d%s)" % scope,
           "MIXED": "`contested` (scoped; not distinguishable from about one event%s)" % scope}
    if settled:
        out("  R-a: %s" % val[lab])
    else:
        out("  R-a: no move (s_L5 = 2e-3 unsettled); labels: %s; the lead rules under RD (MA-33 open)" % {
            rd: (r_s[rd]["label"], r_s[rd].get("sens")) for rd in RDS})
    out("  R-b: no move under any L5d outcome (3e-3 unsettled, not run; section 5b). Record: D-2 (any 3e-3 "
        "settlement -> `contested`); 2e-3 label %s" % (lab if settled else "unsettled"))
    out("  C field: no move; C1, C1a, PH-2: no move")
    return dict(settled=settled, label=lab if settled else None, readings=r_s, vpos=vpos, repro=rp, p=p)


# ------------------------------------------------------------------------------------------------ cost
def _interp(a, b):
    if a <= 0 or b <= 0:
        return (1 - PHI) * a + PHI * b
    return math.exp((1 - PHI) * math.log(a) + PHI * math.log(b))


def _fix_walls():
    w = {}
    with open(FIX_OUT) as f:
        for line in f:
            if line.startswith("done "):
                d = json.loads(line[5:])
                w[d["cell"]] = d
    return w


def project(anchors, val_secs, W):
    fw = _fix_walls()
    est, rss = {}, {}
    h = sorted(a["secs"] / max(a["c1a_secs_l5_interp"], 1.0) for a in anchors)[len(anchors) // 2]
    an = {a["cell"]: a for a in anchors}
    for d, mo, s, role in CELLS:
        name = l5c.cname(d, mo, s)
        if role == "pos":
            est[(d, mo, s)] = fw[name]["wall"]
            rss[(d, mo, s)] = fw[name]["rss_mb"]
            continue
        j1, j3 = _C1A_JSON_ORIG(d, mo, 1e-3), _C1A_JSON_ORIG(d, mo, 3e-3)
        sl5 = _interp(j1["meta"]["secs_l5"], j3["meta"]["secs_l5"])
        scomp = _interp(j1["meta"]["secs_comp"], j3["meta"]["secs_comp"])
        p1 = an[name]["secs"] if name in an else h * sl5
        f1, f3 = fw[l5c.cname(d, mo, 1e-3)], fw[l5c.cname(d, mo, 3e-3)]
        rest = _interp(*(sum(f["secs"][k] for k in ("pcb", "sim", "win", "values")) for f in (f1, f3)))
        est[(d, mo, s)] = sl5 + scomp + 2 * p1 + rest
        rss[(d, mo, s)] = _interp(f1["rss_mb"], f3["rss_mb"])
    free, hv, end = [0.0] * W, [], 0.0
    for c in ORDER:
        i = min(range(W), key=lambda j: free[j])
        st = free[i]
        if c in HEAVY:
            hv = sorted(hv)
            if len(hv) >= HEAVY_MAX:
                st = max(st, hv[-HEAVY_MAX])
            hv.append(st + est[c])
        free[i] = st + est[c]
        end = max(end, free[i])
    hr = sorted((rss[c] for c in HEAVY), reverse=True)[:HEAVY_MAX]
    lr = max(rss[c] for c in rss if c not in HEAVY)
    peak = sum(hr) + max(W - HEAVY_MAX, 0) * lr
    return dict(h=h, per_cell={l5c.cname(*c): round(v) for c, v in est.items()},
                rss={l5c.cname(*c): round(v) for c, v in rss.items()}, cpu_h=sum(est.values()) / 3600,
                makespan_h=(end + val_secs) / 3600, peak_rss_mb=peak, val_secs=val_secs)


# ------------------------------------------------------------------------------------------------ stages
def _anchor(cell):
    d, mo, s = cell
    t0 = time.time()
    rp = l5c.replay(d, mo, s, l5.SIZES)
    j1, j3 = _C1A_JSON_ORIG(d, mo, 1e-3), _C1A_JSON_ORIG(d, mo, 3e-3)
    return dict(cell=l5c.cname(d, mo, s), secs=time.time() - t0, rss_mb=l5c.rss_mb(),
                n_kept=int(sum(V.shape[1] for V in rp["Vs"])), entries=int(rp["entries"]), passes=rp["passes"],
                c1a_secs_l5_interp=_interp(j1["meta"]["secs_l5"], j3["meta"]["secs_l5"]))


def localsmoke():
    import tempfile
    t0 = time.time()
    print("localsmoke: md5 ok at import; keys %s" % sorted(KNEW.values()), flush=True)
    reach()
    t1 = time.time()
    vr = l5c.v_replay_small(l5b.TINY_SIZES, cells=(("const1e4", "hard", S_D), ("Gravel_gy20", "standing", S_D)))
    print("  V-route (tiny): %s %.1fs" % (vr, time.time() - t1), flush=True)
    tmp = tempfile.mkdtemp(prefix="l5d_smoke_")
    set_route(tmp)
    tabs = l5c.build_tabs(l5c.VG[::10])
    tabfn = os.path.join(tmp, "tabs.npz")
    l5c.save_tabs(tabs, tabfn)
    so = sys.stdout
    stat = {}
    for c in (("const1e4", "hard", S_D), ("Gravel_gy20", "standing", S_D)):
        t2 = time.time()
        try:
            sys.stdout = open(os.devnull, "w")
            _, info = task_d((c[0], c[1], c[2], tmp, l5b.TINY_SIZES, 20, tabfn, True))
            stat[l5c.cname(*c)] = ("ok", round(time.time() - t2, 1), info["checks"], "route", info["route_meta"])
        except Exception as ex:
            stat[l5c.cname(*c)] = ("FAIL %r" % (ex,), round(time.time() - t2, 1))
        finally:
            sys.stdout.close()
            sys.stdout = so
    try:
        sys.stdout = open(os.devnull, "w")
        analyse(tmp, out=lambda *a: None)
        stat["analyse"] = "ok"
    except Exception as ex:
        stat["analyse"] = "FAIL %r" % (ex,)
    finally:
        sys.stdout.close()
        sys.stdout = so
    for root, dirs, files in os.walk(tmp, topdown=False):
        for fn in files:
            os.remove(os.path.join(root, fn))
        for dn in dirs:
            os.rmdir(os.path.join(root, dn))
    os.rmdir(tmp)
    print("  end-to-end tiny cells (values discarded): %s" % stat, flush=True)
    print("localsmoke total %.1fs, peak RSS %.0f MB" % (time.time() - t0, l5c.rss_mb()), flush=True)


def hostsmoke(workers, outdir):
    import multiprocessing as mp
    import resource
    os.makedirs(outdir, exist_ok=True)
    set_route(outdir)
    t0 = time.time()
    print("hostsmoke: host %s, W %d, keys %s" % (os.uname()[1], workers, sorted(KNEW.values())), flush=True)
    reach()
    vok, vt = prerun_validations(full=False)
    print("pre-run validations (reduced replicates): %s; secs %s" % (vok, vt), flush=True)
    t1 = time.time()
    tabs = l5c.build_tabs()
    tabfn = os.path.join(outdir, "l5d_tables_smoke.npz")
    l5c.save_tabs(tabs, tabfn)
    ok_t = l5c.v_tab(tabs)
    print("tables + V-tab %.1fs: %s" % (time.time() - t1, ok_t), flush=True)
    t1 = time.time()
    ok, infos = run_pool_d([c[:3] for c in CELLS], outdir, SMOKE_D, 40, tabfn, workers, smoke=True)
    print("smoke cells %s in %.1fs (W %d); children peak RSS %.0f MB" % (
        "ok" if ok else "FAILED", time.time() - t1, workers,
        resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024), flush=True)
    so = sys.stdout
    try:
        sys.stdout = open(os.devnull, "w")
        analyse(outdir, out=lambda *a: None)
        an_ok = "ok"
    except Exception as ex:
        an_ok = "FAIL %r" % (ex,)
    finally:
        sys.stdout.close()
        sys.stdout = so
    print("analyse code path on smoke cells (values discarded): %s" % an_ok, flush=True)
    t1 = time.time()
    afn = os.path.join(outdir, "l5d_anchors.json")
    if os.path.exists(afn):
        with open(afn) as f:
            anchors = json.load(f)
        print("anchors read from %s (an earlier hostsmoke of this script)" % afn, flush=True)
    else:
        with mp.get_context("forkserver").Pool(3, maxtasksperchild=1) as pool:
            anchors = pool.map(_anchor, [("Nelson", "hard", S_D), ("Nelson", "standing", S_D),
                                         ("const1e4", "hard", S_D)])
        with open(afn, "w") as f:
            json.dump(anchors, f, default=l5c._json_np)
    for a in anchors:
        print("  anchor %s: full-size pass 1 %.1fs (C1a secs_l5 interpolated %.1f), peak RSS %.0f MB, kept %d, "
              "entries %.3g, passes %d" % (a["cell"], a["secs"], a["c1a_secs_l5_interp"], a["rss_mb"], a["n_kept"],
                                           a["entries"], a["passes"]), flush=True)
    print("anchors %.1fs" % (time.time() - t1), flush=True)
    ratio = {"V-neutral": 5.0, "V-LD": 5.0, "V-cond": 5.0}
    val_secs = vt["V-keys"] + vt["V-route"] + sum(vt[k] * r for k, r in ratio.items())
    for W in sorted({workers, 4, 5, 6}):
        pj = project(anchors, val_secs, W)
        print("cost W %d: makespan %.2f h (x1.5: %.2f h), CPU %.1f h, projected peak RSS %.0f MB (limit 0.9 x 7.9 GB "
              "= 7110 MB), h %.2f, validations %.0f s" % (W, pj["makespan_h"], 1.5 * pj["makespan_h"], pj["cpu_h"],
                                                          pj["peak_rss_mb"], pj["h"], pj["val_secs"]), flush=True)
    print("  per cell (s): %s" % pj["per_cell"], flush=True)
    print("  per cell RSS (MB, interpolated fix run): %s" % pj["rss"], flush=True)
    print("hostsmoke %s, total %.1fs" % ("ok" if ok and all(vok.values()) and ok_t else "FAILED",
                                         time.time() - t0), flush=True)
    return ok


def run_main(outdir):
    os.makedirs(outdir, exist_ok=True)
    set_route(outdir)
    t0 = time.time()
    print("main: host %s, W %d, M_DRAW %d, HEAVY_MAX %d, cells %d" % (os.uname()[1], W_MAIN, M_DRAW, HEAVY_MAX,
                                                                      len(CELLS)), flush=True)
    vok, vt = prerun_validations(full=True)
    tabfn = os.path.join(outdir, "l5d_tables.npz")
    if not os.path.exists(tabfn):
        l5c.save_tabs(l5c.build_tabs(), tabfn)
    vok["V-tab"] = l5c.v_tab(l5c.load_tabs(tabfn))
    for k, v in vok.items():
        print("%s: %s" % (k, "PASS" if v else "FAIL"), flush=True)
    print("validation secs %s" % vt, flush=True)
    if not all(vok.values()):
        print("pre-run validation FAILED; no cell run", flush=True)
        return False
    ok, infos = run_pool_d([c[:3] for c in CELLS], outdir, l5.SIZES, M_DRAW, tabfn, W_MAIN)
    print("main %s, %.1fs" % ("done" if ok else "FAILED (re-run once with the same command; resumable)",
                              time.time() - t0), flush=True)
    return ok


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "localsmoke":
        localsmoke()
    elif cmd == "reach":
        reach()
    elif cmd == "hostsmoke":
        sys.exit(0 if hostsmoke(int(sys.argv[2]), sys.argv[3]) else 1)
    elif cmd == "main":
        sys.exit(0 if run_main(sys.argv[2]) else 1)
    elif cmd == "analyse":
        analyse(sys.argv[2])
    else:
        print(__doc__.split("------")[0])
