# R4 L5d: claim C rows R-a and R-b at Day's own s (s_L5 = 2e-3 = Q44's s_Day 1e-3), L5c's explicit two-locus count and two-date bound

Write-up by the analyst, 2026-12-12 (brief `research/checks/briefs/L5d-write-up.md`, a4509dd; skill write-up-check). Registration b360c92 (`research/checks/l5d_day_s.py`, docstring sections 1 to 8 govern). Nothing here edits a verdict; every move below is a proposal for the lead.

**s convention (R4-L5 s9a).** Every s here is in L5 units, s_L5 = 2 s_Day. The cell set is s_L5 = 2e-3, which is s_Day = 1e-3, Q44's own value. The L5c neighbours are s_L5 1e-3 (s_Day 5e-4) and 3e-3 (s_Day 1.5e-3).

Statements under test (verbatim, `docs/research/sources/quotes-day.md`; tagged **dialectic**, as in R4-L5 and R4-L5c):
- Q44 (blog 2026-01-19, para 5): "N_e = 10,000 (standard effective population constant) T = 22 years (generation, Gurven & Kaplan 2007) L = 51 years (lifespan based on Coale-Demeny-West life tables) s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per fixation"
- Q53 (Z23046531 p.6, 2026-09-29): "Across 1.14 million autosomal loci and 7,000 years of European prehistory, zero alleles moved from below 50% starting frequency to regional fixation, and zero moved from below 10% to fixation, in either run."
- Q55 (blog 2026-01-14, para 5): "The observed fixation count was zero. Not a single allele in 1.2 million crossed from rare (<10% frequency) to fixed (>90% frequency) in seven thousand years."

## Result in brief (REGISTERED, from `raw/l5d_analysis.txt`)

1. **s_L5 = 2e-3 is NOT settled.** Base set (gy 25, ci95): all three agreement readings CRITIC, and CRITIC again under ci99. Under the gy20 sensitivity, Rd-S and Rd-P-90 are **MIXED** (gy20 max U_B 1.698 and 1.928); Rd-P-fix stays CRITIC (7.29e-3). Readings agree on the base label (`readings agree: True`), but two are SENSITIVE, so `settled: False`.
2. **No event anywhere in the explicit count.** L_X min 0 under every reading. E_X (S\*, cell total) at most 1.67e-40 in a main cell. No simulated link jumps 0.85 or more. Rd-F U_B is 4.949e-63. The MIXED labels come from the bound, not from simulated events ("not distinguishable from about one event", D-70 K-3). Fix pass (C-3/K-2): the two breaches differ. Rd-S's is at the Monte Carlo upper limit (bootstrap p95 1.698; the bound's point estimate is 0.80, below 1). Rd-P-90's is in the bound itself (point estimate 1.44, 1.56 SE above 1).
3. **The DAY band is unreachable, as registered (MA-32).** The PCB of Nelson hard is 3.08e-13, below 3 (P8). DAY needs L_X >= 3 in all 8 main cells, and L_X <= E_B <= PCB.
4. **Validity.** 14 of 14 cells present; replay_meta, path, links and V-order are true in all 14. Every pre-run validation passed. V-pos PASS (L_X 635.6 at s = 0.05, 1.359e4 at 0.1). V-repro-pos True at both controls.
5. **Scores.** P1 to P9: all hit. Day-side line (audit's construction, B66): **hit**. Critic-side line (audit's construction, B66): **MISS**.
6. **Proposed moves (mirror table s6; the lead rules).** R-a: **no move** (unsettled). Every reading's labels are recorded beside it, and the lead rules under rule RD (MA-33 open). R-b: **no move**, as registered for every L5d outcome (3e-3 stays unsettled, s5b). C field, C1, C1a, PH-2: no move.

## Files

| File | What | md5 (from `raw/l5d.host`) |
|---|---|---|
| `research/checks/l5d_day_s.py` | registration b360c92 | bb73868cd6ecc81e1f46beb090ffc2f1 |
| `research/checks/l5c_ph2_stage2.py` (parent, dc15167) | unchanged machinery | dad4329808e939e348df6777a5209c11 |
| `raw/l5d_main.out` | main run log | eede6ce869492ab2811d5beebcca6b78 |
| `raw/l5d_analysis.txt` | analyse output (files of record for scores) | c5913d48513aea2584333d199ad98d63 |
| `raw/l5d_chain.out` | exit record (`l5d-exit 0`) | 3d54b79096c3296460722d5cd6dc2713 |
| `raw/l5d/l5c_*.json` (14) | per-cell results | listed in `l5d.host`; all 14 re-checked locally, identical |
| `raw/l5d/l5d_tables.npz` | tables (gitignored) | a4806fc3f55321057f1650e22c1dcda5 (local copy identical) |
| `raw/l5d/c1a/c1a_sweep_*_s0.002.json` (12) | stage C jsons | committed 9860e2c; md5 in `l5d.host` (added at collection by the lead, not by the run; builder copies identical, review C-1; all 12 re-checked locally in the fix pass) |

I checked locally that the md5s of the script, its four parents and every committed output equal `l5d.host`. Builder's copies of the parent, `const1e4_gy20_standing` and `Nelson_hard` jsons also match.

## Run record

builder.allevato.io, W 4, M_DRAW 1,200, HEAVY_MAX 2. Started 2026-12-12 01:32:15Z; host load 0.41 and 7.3 GB available at start. Ended 02:39:30Z, `l5d-exit 0`. Main wall 4,033.6 s, against a projected makespan of 1.27 h (4,572 s). Nelson hard set the makespan: 3,990 s for the whole cell (2,583 s stage X plus 1,407 s stage C), against a projected 4,197 s for the whole cell (s8a; fix pass, C-6). Peak cell RSS was 3,447 MB (control s = 0.1). No cell failed, and none was re-run.

## Validations (REGISTERED, as printed in `raw/l5d_main.out` and `raw/l5d_analysis.txt`)

| Validation | Result |
|---|---|
| V-md5 | passed at import (run exited 0; host md5s equal the registered PARENT_MD5) |
| V-keys | 38 C1a jsons, PH-2 within 0.1%: True; PASS |
| V-route | 4 replays at D_SIZES identical (const1e4 hard: kept 697, n_wc 65; const1e4 standing: 676, 21; Nelson hard: 735, 2; Gravel standing: 684, 15); PASS |
| V-neutral | r = 0 mean 0.4993, var 0.04511 vs WF 0.04534; r = 0.01 mean 0.4989, var 0.04519; PASS |
| V-LD | mean D_T 0.1331 vs (1-r)^T 0.1326; PASS |
| V-cond | all "ok". The "TB exceeded" lines under V-cond[0] are the registered teeth (the unconditioned bound must fail on kept paths): "teeth ... ok"; PASS |
| V-cond2 | [0] two-date bound held (pooled 0.1635 vs 1.106); one-date bound exceeded (0.1635 vs 0.1061; mean diff 0.0573 against 3 SE 0.0399), teeth ok. [1], [2] held under both forms; PASS |
| V-tab | v62\|Z50, v66\|Z50, blog\|B10: monotone, sup >= value; PASS |
| per cell | replay_meta, path, links True and V-order True in all 14 cells; route_meta True in all 12 cells at 2e-3 (null at the two controls, which have no stage C) |
| V-pos | L_X (S\*) 635.6 (s = 0.05), 1.359e4 (s = 0.1); PASS |
| V-repro-pos | {0.05: True, 0.1: True} |

## Results (REGISTERED, lines as printed)

### Bands at s_L5 = 2e-3

```
s=0.002 Rd-S      CRITIC    L_X min 0  U_B max 0.1149 (ci99 0.1386)  sens {'ci99': 'CRITIC', 'gy20': 'MIXED', 'gy20_max_ub': 1.69826665027661}
s=0.002 Rd-P-fix  CRITIC    L_X min 0  U_B max 6.963e-05 (ci99 8.232e-05)  sens {'ci99': 'CRITIC', 'gy20': 'CRITIC', 'gy20_max_ub': 0.0072929773754017635}
s=0.002 Rd-P-90   CRITIC    L_X min 0  U_B max 0.07087 (ci99 0.08697)  sens {'ci99': 'CRITIC', 'gy20': 'MIXED', 'gy20_max_ub': 1.9282575881495694}
s=0.002 Rd-F      CRITIC    L_X min 0  U_B max 4.949e-63 (ci99 4.949e-63)  sens {'ci99': 'CRITIC', 'gy20': 'CRITIC', 'gy20_max_ub': 8.689420955838286e-60}
s=0.002 overlap: k* 2, max k_tight 39.5, max weighted links per panel SNP 316 -> independent sweeps
s=0.002 readings agree: True; settled: False
```

The settled / unsettled call per reading and sensitivity:

| Reading | base (ci95, gy 25) | ci99 | gy20 | margin to the CRITIC line (1 / U_B; post hoc arithmetic) | SENSITIVE |
|---|---|---|---|---|---|
| Rd-S | CRITIC (0.1149) | CRITIC (0.1386) | **MIXED (1.698)** | 8.7x base; 7.2x ci99; **exceeded 1.70x** at gy20 | yes |
| Rd-P-fix | CRITIC (6.963e-5) | CRITIC (8.232e-5) | CRITIC (7.29e-3) | 1.4e4x; 1.2e4x; 137x | no |
| Rd-P-90 | CRITIC (0.07087) | CRITIC (0.08697) | **MIXED (1.928)** | 14x; 11.5x; **exceeded 1.93x** at gy20 | yes |
| Rd-F (reported, not in the agreement test) | CRITIC (4.9e-63) | CRITIC | CRITIC (8.7e-60) | n/a | no |

The scope is "independent sweeps": the overlap rule fired (k\* 2, max k_tight 39.5 > k\*).

Post hoc (fix pass, C-3/K-2; from the review's (R1) recomputation, governing cell const1e4_gy20 standing): Rd-S gy20 is MIXED at the Monte Carlo upper limit only (governing term B1|v66|Z50, est 0.800, SE 0.450, p95 1.698); more draws could leave it CRITIC or MIXED. Rd-P-90 gy20 is MIXED in the bound's point estimate (BP|Pz9, est 1.436, SE 0.279, p95 1.928); more draws would probably leave it MIXED. The registered labels above are unchanged.

### Per cell (S\*; cell totals including the focal part; printed, rounded here)

| Cell | E_X | L_X | U_B (Rd-S) | PCB | D2 (C1a formula) | bracket v62 Z50 | max link jump | jumps >= 0.85 |
|---|---|---|---|---|---|---|---|---|
| const1e4 hard | 0 | 0 | 0.0124 | 407 | 0 | 3.134 | 0.259 | 0 |
| const1e4 standing | 1.67e-40 | 0 | 0.0525 | 1.37e3 | 0 | 7.15e-4 | 0.310 | 0 |
| Gravel hard | 0 | 0 | 1.17e-5 | 0.975 | 0 | 4.884 | 0.212 | 0 |
| Gravel standing | 0 | 0 | 9.02e-6 | 2.52 | 0 | 1.66e-3 | 0.209 | 0 |
| Gazave hard | 6.43e-62 | 0 | 0.0735 | 725 | 4.95e-63 | 2.924 | 0.282 | 0 |
| Gazave standing | 0 | 0 | 0.115 | 855 | 0 | 4.02e-4 | 0.266 | 0 |
| Nelson hard | 0 | 0 | 1.03e-20 | 3.08e-13 | 0 | 41.19 | 0.090 | 0 |
| Nelson standing | 0 | 0 | 5.4e-20 | 140 | 0 | 0.0425 | 0.064 | 0 |
| const1e4_gy20 hard | 1.07e-66 | 0 | 0.419 | 5.56e3 | 0 | 2.243 | 0.309 | 0 |
| const1e4_gy20 standing | 8.69e-60 | 8.69e-60 | **1.7** | 1.44e4 | 8.69e-60 | 1.36e-3 | 0.289 | 0 |
| Gravel_gy20 hard | 0 | 0 | 1.03e-3 | 57.6 | 0 | 5.367 | 0.247 | 0 |
| Gravel_gy20 standing | 0 | 0 | 1.4e-3 | 9.94e3 | 0 | 6.0e-3 | 0.200 | 0 |

### Post hoc, descriptive: U_B per reading and governing cells

I computed these on builder from the committed jsons with L5c's own `reading_vals`, unchanged. The script was piped from my scratchpad; nothing was written on the host. The numbers reproduce every maximum printed above.

- Main set: Gazave standing governs Rd-S (0.1149) and Rd-P-90 (0.07087); Gazave hard governs Rd-P-fix (6.963e-5).
- gy20 set (const1e4 and Gravel at gy 20; Gazave and Nelson at gy 25, as registered): **const1e4_gy20 standing** governs all three readings (Rd-S 1.698, ci99 2.153; Rd-P-90 1.928, ci99 2.164; Rd-P-fix 7.29e-3). It is the only cell above 1 under Rd-S. Under Rd-P-90, const1e4_gy20 hard is 0.9866 (CRITIC by 1.4%; 1.109 at ci99, a combination that is not registered).
- Gravel and Nelson cells are 1e-3 or below under every reading; Nelson is at 1e-20 or below.

## Predictions versus results (every registered prediction; scoring as worded, any part missed = miss)

| # | Registered prediction (abridged; docstring s3 governs) | Result | Score |
|---|---|---|---|
| Day side (steelman, **audit's construction**, B66) | 2e-3 not settled CRITIC: at least one of Rd-S, Rd-P-fix, Rd-P-90 has a non-CRITIC label in base or a sensitivity, all 14 cells present and valid | Rd-S and Rd-P-90 MIXED under gy20; 14/14 valid | **hit** |
| Critic side (**audit's construction**, B66; no critic computed this) | 2e-3 settled CRITIC: all three readings CRITIC, not SENSITIVE (gy20, ci99), V-pos passed | Rd-S, Rd-P-90 SENSITIVE (gy20 MIXED) | **MISS** |
| DAY band (kept out of any Day tally, MA-32) | unreachable on present evidence | PCB Nelson hard 3.08e-13 < 3: unreachable in-run (`False`) | as registered |
| P1 | Rd-S main CRITIC at ci95 and ci99; max U_B (ci95) in [0.05, 1] (projection 0.263) | CRITIC / CRITIC; 0.1149 | hit |
| P2 | Rd-P-fix main CRITIC (proj. 7.1e-3); Rd-P-90 main CRITIC (proj. 0.336) | 6.963e-5; 0.07087 | hit |
| P3 | gy20: Rd-S MIXED (proj. 1.70), Rd-P-90 MIXED (4.72), Rd-P-fix CRITIC (0.081); hence not settled | MIXED 1.698; MIXED 1.928; CRITIC 7.29e-3; settled False | hit |
| P4 | E_X_hat (S\*, cell total) < 0.01 and L_X < 3 in every main cell | max E_X 1.67e-40; max L_X 0 | hit |
| P5 | every main cell: max link jump < 0.5, no link reaches 0.85 | max 0.310 (const1e4 standing); 0 jumps >= 0.85 | hit |
| P6 | V-pos passes at both controls; both reproduce L5c's fix-run jsons (V-repro-pos) | PASS; {0.05: True, 0.1: True} | hit |
| P7 | k\* <= 2, so every label carries "independent sweeps" | k\* 2 | hit |
| P8 | PCB (S\*) Nelson hard < 3 | 3.08e-13 | hit |
| P9 | C1a formula D2 (S\*) < 1e-10 in every main cell | max 4.95e-63 (Gazave hard), else 0 | hit |

Day in his own terms (recorded, not scored, s3): Q44's 19,800 generations per fixation is far longer than the 280 generations of the 7,000-year window (318 at 22 y), so his own frame has no focal sweep completing in the window at his s. That is consistent with the Rd-F result here (U_B 4.9e-63).

### Post hoc, descriptive: projections against outcome

These are not scores, just arithmetic on printed numbers. The registered log-s projections (s5a) overestimated every main-set maximum: Rd-S 0.263 against 0.1149 (2.3x), Rd-P-fix 7.1e-3 against 6.96e-5 (about 100x), Rd-P-90 0.336 against 0.0709 (4.7x). Under gy20, Rd-S matched (1.70 against 1.698), Rd-P-90 was 2.4x over (4.72 against 1.928), and Rd-P-fix 11x over (0.081 against 7.29e-3). The Rd-S gy20 match comes from a different governing cell: at 3e-3, const1e4_gy20 hard governed (7.26); at 2e-3, const1e4_gy20 standing does (hard is 0.419). Every maximum rises with s from 1e-3 through 2e-3 to 3e-3 in the five (reading, set) pairs whose neighbour values are quoted in s3 and R4-L5c (main Rd-S, Rd-P-fix, Rd-P-90; gy20 Rd-S, Rd-P-90).

## Why 2e-3 is not settled (exactly)

The registered rule (s4) has four conditions: three readings agree, none SENSITIVE or INCOMPLETE, and V-pos passed. Agreement, completeness and V-pos all hold. The SENSITIVE condition fails for Rd-S and Rd-P-90, because their gy20 label is MIXED while their base label is CRITIC. Both breaches rest on one cell, const1e4_gy20 standing, and are small: 1.70x and 1.93x above the line. In that cell the explicit count is 8.69e-60, so the MIXED comes from the bound, not from events. They have different origins (fix pass, C-3/K-2; post hoc): Rd-S's breach is at the Monte Carlo upper limit (point estimate 0.80, below the line), Rd-P-90's is in the bound itself (point estimate 1.44). Because of Rd-P-90, the unsettled call does not hang on Monte Carlo noise.

## Stop: what the registration licenses (proposals only; the lead rules)

Under the mirror table (s6):
- **Row R-a** (sweeps at Q44's s): **unsettled -> no move.** The value stays `contradicted` (scoped), and the comment does not say "settled". Labels to record beside R-a:
  - Rd-S: CRITIC (ci99 CRITIC, gy20 MIXED 1.698).
  - Rd-P-fix: CRITIC (ci99 CRITIC, gy20 CRITIC 7.29e-3).
  - Rd-P-90: CRITIC (ci99 CRITIC, gy20 MIXED 1.928).
  - Rd-F: CRITIC.
  
  Scope: independent sweeps. The lead rules under rule RD (MA-33 open; the readings are not ranked).
- **Row R-b** (s_L5 <= 1e-2): **no move.** This was registered for every L5d outcome: 3e-3 stays unsettled, and s5b shows that no replicate count or finer grid can settle it. The set is now {1e-3 CRITIC, 2e-3 unsettled (SENSITIVE), 3e-3 unsettled, 1e-2 MIXED}. Recorded with it:
  - D-2: any settlement at 3e-3 would move R-b to `contested`.
  - The 2e-3 label is SENSITIVE: "a MIXED or SENSITIVE adds a second non-CRITIC point at or below Day's s" (s6), quoted as registered. Fix pass (C-7): the phrase is ambiguous. At Q44's s (s_L5 2e-3) no other non-CRITIC point lies at or below 2e-3 (1e-3 is CRITIC), so "second" only makes sense if "Day's s" means his 0.01 (s_L5 0.02). The plain set above is the record.
- **C external field:** no move (D-54 F-12). **PH-2, C1, C1a:** no move. The stage C brackets at 2e-3 are descriptive only. In the four hard main cells they are 2.9 to 41 (v62 Z50), against Rd-S S\* U_B of 0.0735 or below. Because U_B at S\* is at least the v62 U_B, every bracket exceeds its cell's v62 U_B by at least 39x (Gazave hard, 2.924 / 0.0735; post hoc arithmetic).

## Who this helps

### Day side
- **At Q44's own s the audit cannot certify the zero as the expectation.** R-a is not settled, and the Day-side line is a hit (L5c's Day-side line was a MISS). Under the audit's own registered rule, `contradicted` on R-a rests on the formula and explicit count at Q44's s (P4, P9, both hit) and on L5c's certified bound at half of Day's s (s_L5 1e-3); the bound is not certified at Day's s (fix pass, K-1).
- **Rd-P-90's MIXED is robust** (fix pass, D-1; post hoc). Its gy20 breach is in the bound's point estimate (1.44, 1.56 SE above 1), not in its sampling, so the unsettled call does not rest on one bootstrap tail. Rd-S's breach (point estimate 0.80) is the fragile one.
- **The cell that breaks settlement is the one nearest Day's own parameters.** It has constant N_e = 10,000 (Q44: "N_e = 10,000") and a 20-year generation. That is the grid point nearest Q44's "T = 22 years"; the base uses 25. Under that parameterisation the bound cannot exclude about one event, under two of three readings. Post hoc (fix pass, K-3): a log-linear interpolation of const1e4's U_B between gy 25 and gy 20 to Q44's 22 y lands in CRITIC (Rd-S 0.35 to 0.42 standing; Rd-P-90 0.21 to 0.28 standing); not registered, descriptive only, no move.
- **R-b stays `contradicted` only because 3e-3 cannot be settled** (s5b; D-2). Any settlement there, CRITIC or MIXED, would move it to `contested`.
- The Day-favourable C1a brackets at Q44's s are 2.2 to 41 expected Z50 events in the main and gy20 hard cells, as printed. Under the registered rule (U_B governs) they are excluded and descriptive only, but they are not zero.

### Critic side
- **Every base and ci99 label is CRITIC under every reading**, with margins of 8.7x (Rd-S), 1.4e4x (Rd-P-fix) and 14x (Rd-P-90). That includes const1e4 at 25 y, the cell with Day's own N_e (U_B 0.0124 hard, 0.0525 standing).
- **No simulated event exists in any cell.** L_X is 0 everywhere except 8.7e-60. E_X is 1.7e-40 or below. The largest link move is 0.31, and none reaches 0.85. Rd-F is 4.9e-63. The two MIXED labels are in a single cell, "not distinguishable from about one event", and exceed the line by only 1.7x and 1.9x; Rd-S's is at the Monte Carlo upper limit with point estimate 0.80, below the line (fix pass, K-2). They are not evidence of events.
- **The DAY band is unreachable** at Q44's s (PCB Nelson hard 3.1e-13).
- Day's own frame (19,800 generations per fixation against about 280 to 318 generations in the window) predicts the focal zero. Read as a fixation count, the zero is expected on his own numbers, which is consistent with Rd-F.

### Both / the audit's own errors
- **The audit's projections were poor at the cell level.** Main-set projections were 2.3x to 100x too high. The gy20 Rd-S projection matched only by coincidence of governing cells. The registered P-scores still hit, because the bands were wide.
- **The bound is loose.** At s = 0.05 it exceeds the explicit count about 3.1e4-fold (R4-L5c). So a SENSITIVE label at 2e-3 partly measures the audit's bound, not the data or the model's expectation. Neither side should read MIXED as events, or CRITIC margins as tight.
- **Process slips in the run's own record** (operator files; not scored; both resolved, fix pass C-1, C-2):
  - the 12 stage C jsons were left uncommitted at collection, with no md5 in `l5d.host`, which the docstring requires; the lead committed them and their md5s in 9860e2c, after the run, not by it;
  - the collect rsync overwrote the committed `l5d_smoke_host.out`, dropping one line; the working tree was restored, and the committed b360c92 version is the record.
- **The write-up attributed both gy20 breaches to bound slack** (fix pass, C-3/K-2). Rd-S's rests on the Monte Carlo upper limit; corrected above.
- The readings are still unranked (MA-33). The 2e-3 call depends on taking the gy20 sensitivity as decisive, as registered.

## Open
- The lead rules R-a under rule RD with the labels above (MA-33 open).
- Q44's T = 22 y lies between the gy20 sensitivity and the gy 25 base. The registration treats gy20 as a sensitivity, and no gy 22 cell exists. Whether gy20 should count as Day's parameterisation is for the lead.
- 3e-3 needs a tighter bound (new mathematics, s5b). Until then R-b cannot move either way.

## Looked wrong (for the review to rule on)
1. **Resolved (C-1): the stage C jsons were not committed at write-up time.** They are now committed (9860e2c) with md5s in `l5d.host`, so the docstring s8 requirement is met; the md5s were recorded after the run by the lead, not by the run. Original note: Docstring s8 says "OUT/l5d_tables.npz and OUT/c1a/*.json: md5 in the host file; the c1a jsons are committed". `raw/l5d/c1a/` (12 files) is untracked, and `l5d.host` lists no md5 for them. replay_meta, P9's D2 and the brackets come from these files.
2. **Resolved (C-2): the collect rsync overwrote a committed smoke log.** Working tree restored; the committed b360c92 version is the record (checked equal in the fix pass). Original note: The `raw/l5d*` pattern overwrote `raw/l5d_smoke_host.out`. The working tree drops its last committed line ("host run 3 script md5 334c971b... differs from the committed file in docstring section 8 only"). The change is not committed, and the committed version is the record.
3. **P5 "no link reaches 0.85"** is scored as `n_jump_ge_085 == 0`, a count of population jumps of 0.85 or more between dates (l5c line 957), as in L5c's A5. That matches the "max population jump" clause, but "reaches" could be read as a frequency. Under a frequency reading the printed mech fields do not decide it; the review should check. Ruled (review ruling (a), adopted by the lead): the jump reading is the registered one (A5's own definition), so the score stands; under it the 0.85 clause is implied by max jump < 0.5 and had no teeth of its own (C-4).
4. **The Day-side line's "all 14 cells present and valid"** is coded as validity of the main and gy20 sets only; the two controls are not checked there. All 14 are valid here, so the score is unaffected. Confirmed by the review (C-5): the code checks 12 cells; all 14 are valid.
5. **The gy20 Rd-S value equals its projection** (1.698 against 1.70) although a different cell governs at each neighbour. I read this as coincidence. The seeds are fresh (k = 1000 + i), and replay_meta is true.

## Review resolution (fix pass, 2026-12-12)

Review: `REVIEW-R4-L5d-combined.md` (aec031f), 0 BLOCKER, 0 MAJOR, 5 MINOR, 12 NOTE, no wrong number. Lead ruling (brief `L5d-fix-and-integrate.md`, aacb95d, D-70) adopts the review's recommended dispositions and rulings (a) to (d). No new computation; the only checks were local `md5sum -c` of the 12 stage C jsons against `l5d.host` (all OK) and `git diff` of `l5d_smoke_host.out` against b360c92 (identical). No score, label or proposed move changes.

| Id | Severity | Disposition | What changed |
|---|---|---|---|
| C-1 | MINOR | accepted | Files row now reads "committed 9860e2c; md5 in `l5d.host` (added at collection by the lead)"; Looked wrong 1 and the Both bullet turned into resolved notes. |
| C-2 | NOTE | accepted | Looked wrong 2 and the Both bullet marked resolved; committed b360c92 version is the record. |
| C-3 / K-2 | MINOR (both) | accepted | Result 2, a post hoc note under the band table, "Why 2e-3 is not settled" and the critic bullet now separate the origins: Rd-S at the Monte Carlo upper limit (point estimate 0.80), Rd-P-90 in the bound itself (1.44). Registered labels and printed lines unchanged. Also listed under the audit's own errors. |
| C-4 | NOTE | accepted | Looked wrong 3 records ruling (a) and the redundancy of the 0.85 clause; P5 stays a hit. |
| C-5 | NOTE | accepted | Confirmation added to Looked wrong 4; no other change. |
| C-6 | NOTE (the brief lists it with the MINORs) | accepted | Run record now compares the whole cell: 3,990 s actual against 4,197 s projected. |
| C-7 | NOTE | accepted | R-b bullet quotes s6 as registered and records the ambiguity; the plain set {1e-3 CRITIC, 2e-3 unsettled (SENSITIVE), 3e-3 unsettled, 1e-2 MIXED} and D-2 stand beside R-b. |
| D-1 | MINOR | accepted | New Day bullet: Rd-P-90's breach is in the point estimate, so the unsettled call does not rest on one bootstrap tail. |
| D-2 | NOTE | accepted, no change | Already under Open (gy 25 base is the audit's grid; Q44's T = 22 y lies between the cells run). The 25x to 36x gy25-to-gy20 ratio is the review's post hoc figure. |
| D-3 | NOTE | accepted, recorded here | "DAY band unreachable" rests on Nelson hard; it is not a claim about Day's own parameterisation (const1e4 PCB 407 and 1.37e3 do not exclude DAY by the law-free bound; L_X is 0 there too). |
| D-4 | NOTE | accepted, no change | The Day-side hit is labelled the audit's construction (B66). |
| D-5 | NOTE | accepted, no change | Every post hoc item is labelled. |
| K-1 | MINOR | accepted | Day bullet reworded: R-a rests on P4 and P9 at Q44's s and on L5c's certified bound at half of Day's s; the bound is not certified at Day's s. |
| K-3 | NOTE | accepted | One post hoc line on the 22-year interpolation (CRITIC, 0.35 to 0.42 Rd-S standing) added to the Day bullet; descriptive only, per the lead ruling. |
| K-4 | NOTE | accepted, no change | The critic-side MISS is already attributed to the audit's construction, with const1e4 25 y CRITIC at Day's N_e. |
| K-5 | NOTE | accepted, no change | No hedging asymmetry found. |

Rulings (a) to (d) are adopted: (a) P5 is a jump count; (b) the const1e4_gy20 standing MIXED is properly unsettled, and E_X is not a CRITIC certificate; (c) Q44's 22 y bears on no registered call; (d) the projections bear on no registered call, and "coincidence" in Looked wrong 5 stands.

Proposed moves after the fix pass (the lead has ruled, D-70): R-a no move, `contradicted` (scoped), provisional, comment without "settled", with the registered labels, scope "independent sweeps" and the two clarifications (Rd-S gy20 breach at the Monte Carlo upper limit, point estimate 0.80; Rd-P-90's in the bound, 1.44; explicit count and C1a's formula about 0 at Q44's s, P4 and P9). R-b no move, with the plain set and D-2. C field, C1, C1a, PH-2: no move.
