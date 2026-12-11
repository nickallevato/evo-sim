"""E6 external: clone-genome validation of the strict whole-population calls (Z23105291 p.4),
recomputed from Good et al. 2017's clone columns, with predictions for both sides.

Brief: research/checks/briefs/E6-clone-design.md (9df85ec). Gap row E6
(docs/research/gap-blockers.yaml). Antecedents: e6_strict_count.py, e6_strict_posthoc.py,
R4-E6-external.md (fidelity `accurate`, scoped; external `pending`, review #112).

PRE-REGISTRATION. Committed and pushed before any clone read is scored. Before this commit
only these were read: header rows of the 12 annotated files (clone column labels), their
sha256; the workbook's sheet names, column headers and per-sheet label sets (Status, Lineage,
Flag) and row counts, and its Summary and Definitions sheets; Good's parser and HMM wrapper
as text; the local extract and a synthetic selftest (s10); then the smoke in s10 (gates only;
no clone allele count, no set size at the 50,000 cut, no rate computed or printed) and, after
the first smoke's G4 failure, a diagnostic listing the position, gene, annotation, allele and
haplotype state of the rows at the two failing positions (no clone column read).
Later changes go in separate commits labelled "post hoc".

0. FEASIBILITY (brief step 1): PASSED, with one gap.
- Clone columns are held. Each of the 12 <pop>_annotated_timecourse.txt (Good 2017 repo,
  data_files/, fetched 2026-10-11 on builder and na-workhorse:
  sources/raw/l6-good2017-data-2026-10-11/; sha256 equal to research/checks/results/raw/
  l6_data.sha256, checked 2026-12-11) has clone columns with time index 1,000,000 + t. Every
  file has the pair 1050000 and 1050100: Day's "two clones per population at generation
  50,000". Good's parser (parse_file.py.txt l.878, l.960) takes clones as times > 1e6, minus 1e6.
- The haplotype state files for all 12 populations are held locally
  (sources/raw/E6-github-2026-12-11, E6-hap3-2026-12-11; sha256 below).
- Day's per-mutation sets are held: sources/raw/day/zenodo-23105291-f2.xlsx (sha256 below) has
  one sheet per population with Position, Gene, Annotation, Hap state, Status, Lineage,
  Whole-pop fix gen, Within-lineage sweep gen; its Summary sheet equals Table 1.
- Join finding from the smoke: Day's per-mutation Hap state differs from Good's file order at
  2 of 34,118 rows (s9 G4); counts unaffected.
- GAP: the held workbook has NO "Clone Validation" sheet (sheets: Summary, 12 population tabs,
  Definitions & Methods, Throughput), though p.4 says "Per-population validation figures are in
  the Clone Validation sheet of the accompanying workbook". So Day's per-population clone
  figures and his clone-calling rule (depth floor, the exact 0.5 rule, what "checkable" means)
  are not held. Only the aggregate numbers in the text are targets; his rule is reconstructed
  as a grid of readings (s4). The sheet may be in a later file version of record 23105291
  (not fetched; outward action, owner's call).

1. TARGET CLAIM AND QUOTES
Claim docs/research/claims/E6-strict-vs-95-counts.md: fidelity `accurate` (scoped; the scope
note lists "the clone-genome validation (4,025 of 4,119, p.4)" as not tested), external
`pending` (Q352: state 2 is "not a direct per-cell observation").
Quotes from the held text sources/raw/day/zenodo-23105291.txt (Z23105291, 2026-10-02; sha256
1de8c859...). Not yet filed as Q ids (the quotes file is the operator's); line numbers of the
held text given as locators. Whitespace normalised across line breaks.
  C1 (p.1, Abstract, l.23-25): "We further validate the whole-population calls against Good et
     al.'s clone genomes — direct per-cell observations independent of the pooled-frequency
     model — and find them present in sequenced clones in 98% of checkable cases across all
     twelve populations."
  C2 (p.2, l.60-61): "Clone-sequencing columns (generation index ≥ 10⁶) are excluded from the
     time-course analysis; they are used separately for validation in Section 3."
  C3 (p.4, l.153-156): "two clones per population at generation 50,000 — which are direct
     per-cell observations, not model inferences. A whole-population fixation must be present
     in every clone; a mutation fixed only within the major lineage must be absent from a clone
     drawn from the minor lineage."
  C4 (p.4, l.157-158): "Across all twelve populations, whole-population fixations that had
     fixed by generation 50,000 are present in the sequenced clones in 4,025 of 4,119
     checkable cases (98%)."
  C5 (p.4, l.158-163): "The 94 non-confirmations are not concentrated in any population [...]
     67 of them (71%) are sites where the clone read is too shallow to call the allele (median
     read depth 3), and 15 (16%) are borderline reads near the 0.5 boundary at adequate depth.
     Only 12 — 0.3% of the 4,119 checked — are genuine absences from a well-covered clone"
  C6 (p.4, l.165-170): "is available in only three populations: Ara−6, Ara+6, and Ara−2 [...]
     In each, the whole-population calls appear in both the major and minor clones (confirming
     they are genuinely population-wide), while the major-lineage-only sweeps are essentially
     absent from the minor clone (3%, 0%, and 1% present, against an expected ≈0%)."
  C7 (p.4, l.171-174): "In the remaining six lineage-structured populations both sequenced
     clones happen to come from the major lineage, so they confirm that whole-population calls
     are present and that minor-lineage sweeps are absent from the majority clade, but cannot by
     themselves separate whole-population fixation from major-lineage fixation; there the
     distinction continues to rest on Good et al.'s model."
RH tags: C1-C7 dialectic (checkable numeric claims).
No critic has addressed Z23105291 (claim file: "Against: none yet"). Every critic-side
prediction below is the audit's construction (B66), not a critic's quote.

2. WHAT IS TESTED, AND WHAT CANNOT BE
External question (gap row E6): are the strict calls true? The clones are direct per-cell
genotypes, independent of the pooled-read HMM (C1, C3). Two tests:
  T-P presence: a whole-population call fixed by 50,000 must be in every 50,000 clone.
  T-D discrimination: where one clone is from the minor lineage, whole-population calls must be
     in it and major-lineage-only sweeps must not. T-D is the test of the exclusion that makes
     5,496 smaller than 8,679 (the claim's "37% difference").
Cannot show (scope of every move): presence in two clones is necessary, not sufficient, for
whole-population fixation; where both clones are from the major lineage T-D is not available
(C7 says so); calls dated after 50,000 (up to 63,500) are untested; the naive 8,679 and the
dating rule are not tested; one time point. The load-bearing N5 = 189 (non-mutators) is
covered by T-P in all five and by T-D only if Ara-6 (m6) has a minor clone.

3. INPUTS (untrusted data; parsed as text by this script, never executed)
- Annotated: <pop>_annotated_timecourse.txt (12), sha256 in ANN_SHA (= l6_data.sha256).
  Layout from parse_file.py.txt l.891-972 (read as text): header from column 13 in (AC, DP)
  pairs labelled "AC:<t>", "DP:<t>"; line 2 average depths; column 12 PASS flag; columns 0-5
  position, gene, allele, annotation, test statistic, p-value.
- Haplotype: <pop>_haplotype_timecourse.txt (12), sha256 in HAP_SHA. 9 header lines (times,
  fmajors, fminors, 6 count rows; calculate_clade_hmm_wrapper.py l.135-158), then one row per
  PASS mutation in the order of parse_annotated_timecourse: PASS rows sorted by position, ties
  by the following tuple fields (gene, allele, annotation, test statistic, p-value).
- Day's rows: stage `extract` (local; openpyxl is not installed on the compute hosts and is not
  in requirements.txt) reads the 12 population sheets of the xlsx and writes a TSV
  (pop, position, gene, annotation, hap_state, status, wp_gen, wl_gen) to the gitignored
  sources/raw/E6-clone-wbrows-2026-12-11/day_rows.tsv; its sha256 is fixed in WB_TSV_SHA and
  asserted by the host stages. Status labels are a closed set (STATUS); any other label stops.

4. DEFINITIONS AND READINGS (rule RD: every reading reported; primary fixed now)
Sets per population, from Day's rows (Day's own classification, the object under test):
  WP50  = Status in WP (whole-population, incl. Ara+1/Ara+3 promotions) and wp_gen <= 50,000.
  MAJ50 = Status "fixed in major branch only" and wl_gen <= 50,000.
  MIN50 = Status "fixed in minor branch only" and wl_gen <= 50,000.
Clone read for (mutation, clone c in {1050000, 1050100}): raw AC, DP from the annotated row
(not Good's min_coverage zeroing); f = AC/DP. Present: DP >= 1 and f >= 0.5 (C5's "0.5
boundary").
Readings of "checkable case" (C4), unit x depth floor:
  U1 case = (mutation, clone) pair  [PRIMARY]: C3 "must be present in every clone", C5 "the
     clone read", "a well-covered clone" describe per-clone reads.
  U2 case = mutation; checkable if >= 1 clone checkable; confirmed if every checkable clone
     is present.
  K0 every pair (DP = 0 counts as not confirmed); K1 DP >= 1 [PRIMARY]: C5 puts reads of
     median depth 3 inside the 4,119, so the floor is below 5, and a pair with no read cannot
     be "checked"; K5 DP >= 5 and the clone column's average depth >= 5 (Good's
     min_coverage); K10 DP >= 10 (the depth floor of Day's own cross-check rule in the
     workbook's Definitions sheet: "depth>=10").
  Grid: 8 readings. Primary U1-K1.
Non-confirmation classes (U1-K1; audit's construction of C5's three classes): shallow DP < 10;
  borderline DP >= 10 and 0.25 <= f < 0.5; genuine DP >= 10 and f < 0.25.
Clone lineage (structured population = MIN50 or MAJ50 non-empty): for clone c, among
  checkable (K1) MIN50 mutations, m_c = share present. n < 5 checkable -> "unclassifiable";
  m_c >= 0.5 -> "minor", else "major". Classification uses MIN50 only, so the T-D statistic x
  (on MAJ50) is not used to classify (no circularity).
T-D statistics for each population with a "minor" clone c (K1):
  x_p = share of checkable MAJ50 present in c;  y_p = share of checkable WP50 present in c.
  D-eligible if both have >= 5 checkable cases.
Secondary (descriptive, no band): z = share of checkable MIN50 present in "major" clones,
pooled per population (C7 "minor-lineage sweeps are absent from the majority clade"; bounded
below 0.5 per clone by the classifier, so a weak test).

5. FIDELITY SUB-SCORE (Day's numbers C4-C6; field effect: scope or ledger only, s8)
  r_R = confirmed / checkable under reading R. Day: N = 4,119, conf = 4,025 (rate 0.97718).
  F-A primary U1-K1 gives N = 4,119 and conf = 4,025 exactly.
  F-B not F-A, and some reading R in the grid has |N_R - 4,119| / 4,119 <= 0.05 and
      |r_R - 0.97718| <= 0.01.
  F-C otherwise.
  Exhaustive: F-A, else F-B, else F-C.

6. EXTERNAL BANDS (primary reading; exhaustive, each outcome in exactly one)
  r = r_{U1-K1}. P-axis: hi r >= 0.95; mid 0.80 <= r < 0.95; lo r < 0.80.
  D-axis over D-eligible populations: none (no D-eligible population); lo (some population has
  x >= 0.25 or y < 0.75); hi (every population x <= 0.10 and y >= 0.90); mid otherwise.
  Band C (critic): P lo or D lo.
  Band A (Day):    not C, P hi and D hi.
  Band A0:         not C, P hi and D none.
  Band B:          everything else (not C, and P mid, or D mid, or P mid with D none).
  Thresholds (fixed now): 0.80 is the R1 line (1/0.80 = 1.25: a fifth of checked calls without
  clone support is a >25% correction to the confirmed count); 0.25 on x is the same R1 line on
  the excluded sweeps; 0.95 and 0.10/0.90 allow 5-10% loss to shallow and borderline clone
  reads, which C5 itself reports at 2.3%.
  RD: the band is also computed with r from each of the 8 readings (D always at K1); if any
  reading's band differs from the primary's, the move carries a `reading-dependent:` comment and
  a Readings table; the field takes the primary (most defensible) reading's band.

7. PREDICTIONS (each can fail; checked by score() against the band code)
  Day (from C4-C6, his own terms):
    D1 fidelity F-A (4,025 of 4,119 under the primary reading).
    D2 external band A.
    D3 minor clones exactly in {m6, p6, m2}, one minor and one major clone in each; every other
       structured population has two "major" clones (C6, C7).
    D4 x_p within 0.03 of 0.03 (m6), 0.00 (p6), 0.01 (m2).
    D5 non-confirmations (U1-K1) split shallow/borderline/genuine within +-5 of 67/15/12.
    Reachable: D2 is reached if the clones show what C4 and C6 report (0.977; x 0.03, 0.00,
    0.01; whole-population calls in the minor clones); D1 if Day's rule is the primary reading.
  Critics (audit's construction, B66):
    K1c fidelity F-C (C4 not reproduced within 5% / 1 pp under any of the 8 readings).
    K2c external band B or C: either > 5% of checked calls lack clone support, or the minor
       clone does not cleanly separate the excluded sweeps (some x > 0.10 or y < 0.90).
       Strong form K2c+: band C. Reachable: if Good's HMM put calls in state 2 that a clone
       lacks (P lo), or if major-only sweeps are carried by the minor clone (D lo: the strict
       count misses whole-population fixations, which would speed G_f).
    K3c (scope point, no band): T-D is available in at most 3 of 9 structured populations
       (C7 concedes it); scored as hit if <= 3 populations are D-eligible.
  Audit (numeric):
    PA1 all gates (s9) pass in all 12 populations.
    PA2 primary: |N - 4,119| / 4,119 <= 0.05 and |r - 0.97718| <= 0.01 (F-A or F-B under U1-K1).
    PA3 F-A.
    PA4 D3 holds.
    PA5 external band A, and not reading-dependent.
    PA6 shallow >= 50% of primary non-confirmations.
    PA7 r_{U1-K10} >= r_{U1-K1}.
    PA8 z <= 0.10 in every structured population with a "major" clone.
  Ties: A0 is a hit for neither side's D2/K2c (A0 leaves external pending).

8. VERDICT MOVES (proposed; the lead rules; fields move only at integration)
  Gates fail -> no move; report; stop (no score).
  External (mirror moves, MA-31):
    A  -> `supported`. Scope: whole-population calls fixed by 50,000 present in both 50,000
          clones at rate r; the whole-population vs single-lineage distinction confirmed by a
          minor-lineage clone in the D-eligible populations only; in the others it rests on
          Good's model (C7); calls after 50,000, the 8,679, and the dating rule not tested.
    B  -> `contested`, with the failing axis named.
    C  -> `contradicted`, scoped to the failing axis: P lo "the strict calls are not confirmed
          by clone genomes (r)"; D lo "the excluded within-lineage sweeps are carried by the
          minor-lineage clone (x), so the strict count omits whole-population fixations".
          Implied correction reported: sum over D-lo populations of x_p * |MAJ50_p|.
    A0 -> stays `pending`; presence recorded; T-D unavailable.
  Fidelity (scope only; Statement scope rule S: C1-C7 are not Statement quotes of E6, so no
  field value moves either way):
    F-A -> extend the fidelity scope note: clone validation reproduced exactly.
    F-B -> extend it with the reading that reproduces and the residual difference.
    F-C -> scope note unchanged; fidelity ledger entry "clone-validation figures not
           reproduced under 8 readings (Clone Validation sheet not held)".
  load_bearing: report the primary r for the five non-mutators separately and the m6 T-D
  result; a C band on m6 alone is flagged for the lead as touching N5 = 189 (G_f 1,587).

9. GATES (stage smoke and stage all; any failure stops before scoring)
  G0 sha256 of the 12 annotated, 12 haplotype files and the workbook TSV equal the constants.
  G1 annotated header: columns 13.. alternate "AC:t"/"DP:t" with equal t; both 1050000 and
     1050100 present once each; every row has the header's field count.
  G2 PASS row count = haplotype mutation row count = Day's row count = TOTAL_PASS (Summary).
  G3 Day's rows: Status in the closed set; count of WP = Table 1 strict per population;
     wp_gen set for every WP row, wl_gen set for every MAJ/MIN row.
  G4 join. J1: the multiset of (position, gene, annotation) of the annotated PASS rows equals
     that of Day's rows, in every population (exact). J2: rows pair first on (position, gene,
     annotation, final haplotype state), with the haplotype rows zipped to the annotated PASS
     rows in Good's order; ties (same key) pair in file order; a tie group whose Day rows differ
     in (status, wp_gen, wl_gen) is "material"; total material ties must be <= 3. Rows left
     unpaired by J2 pair on the J1 key ("swaps": Day's Hap state differs from the state Good's
     file order gives that row). The swaps must be exactly EXPECTED_SWAPS, found in the first
     smoke: p1 651703 ybeB and m3 4110239 metL. At each, two PASS rows share position and gene
     (an IS150 'MOB_...' sv and an 'indel;...'); Good's sort (parse_file.py.txt l.969-971: by
     position, then the row tuple, so 'MOB_' < 'indel' by byte order) puts the sv first, so the
     haplotype file gives state 2 to the sv and 1 to the indel; Day's workbook gives Hap state
     2 and "fixed (whole population)" to the indel and "extinct" to the sv. The test scores
     Day's set as Day lists it (the indel rows, with the indel's clone reads). Counts are
     unchanged (one WP row each way); a candidate per-mutation identity slip for the write-up
     (2 of 34,118 rows; R1-immaterial to every count), not a verdict input.

10. RESOURCES, SMOKE AND COMMANDS
  Selftest (local, done; no real data): --stage selftest scores four fabricated datasets with
  known answers (bands A, C, A0, B; N, conf, U2 counts, non-confirmation split) and asserts
  them; all pass. It exercises score(), report() and predictions().
  Smoke (builder.allevato.io, 2026-12-11 21:45 UTC, load 6/8 cores; real entry point, all 12
  populations, gates only): first smoke failed G4 at p1 (the two swaps above; join redesigned
  before registration); second smoke: G0-G4 pass in all 12; 5 tie groups (p4 1, m5 2, m6 1,
  p3 1), 0 material; swaps exactly EXPECTED_SWAPS; wall 1.5 s; max RSS 69 MB. No clone read,
  set size at the 50,000 cut, or rate computed or printed.
  Main: one process; the smoke's cost plus one pass over 34,118 joined rows (seconds, < 150 MB).
  Extract (local, done before commit; openpyxl read-only; 1.7 s, 60 MB; 34,118 rows;
  TSV sha256 6202c693...):
    research/.venv/bin/python -I research/checks/e6_clone_validation.py --stage extract \
      --xlsx sources/raw/day/zenodo-23105291-f2.xlsx \
      --wb-tsv sources/raw/E6-clone-wbrows-2026-12-11/day_rows.tsv
  Launch (builder; after this file is committed and pushed; inputs rsynced to builder first:
    sources/raw/E6-github-2026-12-11/, sources/raw/E6-hap3-2026-12-11/,
    sources/raw/E6-clone-wbrows-2026-12-11/):
    cd ~/projects/evo-sim && nohup research/.venv/bin/python -I \
      research/checks/e6_clone_validation.py --stage all \
      --ann-dir sources/raw/l6-good2017-data-2026-10-11 \
      --hap-dirs sources/raw/E6-github-2026-12-11,sources/raw/E6-hap3-2026-12-11 \
      --wb-tsv sources/raw/E6-clone-wbrows-2026-12-11/day_rows.tsv \
      --out research/checks/results/raw/e6_clone > research/checks/results/raw/e6_clone.log \
      2>&1 < /dev/null &
  Collect: rsync builder:projects/evo-sim/research/checks/results/raw/e6_clone* back;
    outputs e6_clone/e6_clone.out (text) and e6_clone.json; host and md5s in
    raw/e6_clone.host.
"""
import argparse
import csv
import hashlib
import json
import os
import platform
import resource
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone

POPS = ["p2", "p4", "p5", "m5", "m6", "p1", "p3", "p6", "m1", "m2", "m3", "m4"]
NAME = {p: ("Ara+" if p[0] == "p" else "Ara-") + p[1] for p in POPS}
TAB = {p: ("Arap" if p[0] == "p" else "Aram") + p[1] for p in POPS}
NONMUT = {"p2", "p4", "p5", "m5", "m6"}
STRICT = {"p2": 66, "p4": 73, "p5": 14, "m5": 9, "m6": 27, "p1": 98, "p3": 1572,
          "p6": 1601, "m1": 268, "m2": 94, "m3": 796, "m4": 878}
TOTAL_PASS = {"p2": 174, "p4": 201, "p5": 202, "m5": 406, "m6": 221, "p1": 466, "p3": 6102,
              "p6": 10134, "m1": 4597, "m2": 3488, "m3": 3255, "m4": 4872}
assert sum(STRICT.values()) == 5496 and sum(STRICT[p] for p in NONMUT) == 189
assert sum(TOTAL_PASS.values()) == 34118

CLONE_T = (1050000, 1050100)
CUT = 50000
WP = {"fixed (whole population)",
      "fixed whole-pop (major branch, counted from minor extinction)"}
MAJ = {"fixed in major branch only (NOT a population fixation)"}
MIN = {"fixed in minor branch only (NOT a population fixation)"}
OTHER = {"extinct", "polymorphic (basal)", "polymorphic (major)"}
STATUS = WP | MAJ | MIN | OTHER

DAY_N, DAY_CONF = 4119, 4025
DAY_RATE = DAY_CONF / DAY_N
DAY_SPLIT = {"shallow": 67, "borderline": 15, "genuine": 12}
DAY_X = {"m6": 0.03, "p6": 0.00, "m2": 0.01}
assert sum(DAY_SPLIT.values()) == DAY_N - DAY_CONF == 94

READINGS = [(u, k) for u in ("U1", "U2") for k in ("K0", "K1", "K5", "K10")]
PRIMARY = ("U1", "K1")

XLSX_SHA = "f8f37a809754dc876d5bdd896a418db5d890e6fd95f4966888eff2b6c1c45016"
WB_TSV_SHA = "6202c693b9a7c08f6584badf92421ce78872b12195f07f9777800d8b2148e9df"
ANN_SHA = {
    "m1": "6b08ec9f74d72b7bbb83c2d7ada99bf8206cbed93576657c026cb77ad110cba4",
    "m2": "c8e8c02cbf0d00049e60569d7df5221aa0aeb00196c2da921002e0ceaf62f323",
    "m3": "673740a92246a59328cdd327d1c0c727a7a56d60fcd58446d21158f0e3c272b6",
    "m4": "b14a245b7fd43e9a9bbfd84d65b81441d9d12e6981dd88bbe48ba980aa61fe17",
    "m5": "4e7307fa8eb3cf68c206987457f02ac86f95b475625c454ae23bba47d583094f",
    "m6": "0a64162f9e16fa9a2d4d179dd3900d2b1bb3ea04602152bc1f59621e7938e5a9",
    "p1": "50db26d19f6ec5e26712589117386cafbac35c30b88950a7f1dee51eef7de0f1",
    "p2": "e814aa6f69a946db1b9463dbe77a51546297d7acf3624a11837270069cac4c53",
    "p3": "7569f3c2c86e19b4ff24ada2f5cceb54b7c750ef35dd6afe5a3b85e497708fba",
    "p4": "b8edabc53b5be5552b2b8ba208cfa05d39f7348368a13321909b3402e1ff134f",
    "p5": "d96452084d9ba297f46f19157d2cdc3f758fae6003918eff96686d741e20db23",
    "p6": "a068d43c7d6ad596a272b4236fd71dadf3359ca18895c65ece9059be6d6e4ddb",
}
HAP_SHA = {
    "p1": "b9a6e2ba8a4f30263d799214e8510b526ac107638459687a206fa37fcd0dca32",
    "p3": "65b55c6253e41167086df3cad952125e89e212bfc946df16a00296ed828aecd9",
    "p5": "f9030d117eff6719d4671bbb4e660af3cb2cc64d64820f91d8d0bc88c8fe8134",
    "p6": "b63235c8c96e2b9648d653b9c90ea6de8b65c16f62d26bb4b166266c3034d71d",
    "m1": "0db02e98797a91c3e7c6b832b4052e366279e572c32d0dbfec1c2a99f91a1357",
    "m2": "bd70afb41cfd7571d002a9f60cf67426b1b589e048cc2616f357eb90f4cfdfae",
    "m4": "5da3172ef202a2c3b995056ab84ac8b2e6df0a004a0c08b078b1a3d85508182b",
    "m5": "d1c5efc86a9f0e338c5a148029a0683f31e1d85d05d5eb138546b5fe372cbe2d",
    "m6": "dfead163afb20948aad1239d51e4314362e1f6130af37252cc16584af44a51b8",
    "m3": "94279c74ecc45c2a97351f46a1e3faf915049c171a64cfdec797ea0dc15aaac4",
    "p2": "ef70020e4c5e73a0391840abbff6155e87590516c5206c712f7ab8bf27062975",
    "p4": "ac18f2a1a0c0f839c388d04174a82560c7550855c20368eb2a2e413e49a65269",
}
# Found in the first smoke (s9 G4): at these shared positions Good's row order (PASS rows sorted
# by position, then gene, then allele; 'MOB_...' < 'indel;...') gives haplotype state 2 to the
# sv row, while Day's workbook gives "Hap state" 2 and "fixed (whole population)" to the indel.
EXPECTED_SWAPS = [("m3", 4110239), ("p1", 651703)]
TSV_COLS = ["pop", "position", "gene", "annotation", "hap_state", "status", "wp_gen", "wl_gen", "row"]


class GateFail(Exception):
    pass


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def gate(cond, msg):
    if not cond:
        raise GateFail(msg)


def as_gen(v):
    if v is None or str(v).strip() in ("", "None", "—"):
        return None
    return int(float(v))


# ---------------------------------------------------------------- stage extract (local)
def extract(xlsx, out_tsv):
    import openpyxl  # local only
    if sha256(xlsx) != XLSX_SHA:
        raise GateFail("xlsx sha256 mismatch")
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    hdr_want = ("Position", "Gene", "Annotation", "WM state", "Hap state", "Status", "Lineage",
                "Whole-pop fix gen", "Within-lineage sweep gen")
    os.makedirs(os.path.dirname(out_tsv), exist_ok=True)
    n = 0
    with open(out_tsv, "w", newline="") as fo:
        w = csv.writer(fo, delimiter="\t", lineterminator="\n")
        w.writerow(TSV_COLS)
        for p in POPS:
            rows = list(wb[TAB[p]].iter_rows(values_only=True))
            gate(tuple(rows[3][:9]) == hdr_want, "extract: header of %s" % TAB[p])
            k = 0
            for i, r in enumerate(rows[4:], start=5):
                if r[5] is None:
                    continue
                gate(r[5] in STATUS, "extract: unknown status %r in %s row %d" % (r[5], TAB[p], i))
                w.writerow([p, int(str(r[0]).strip()), "" if r[1] is None else str(r[1]).strip(),
                            "" if r[2] is None else str(r[2]).strip(), int(float(r[4])), r[5],
                            "" if as_gen(r[7]) is None else as_gen(r[7]),
                            "" if as_gen(r[8]) is None else as_gen(r[8]), i])
                k += 1
            gate(k == TOTAL_PASS[p], "extract: %s has %d rows, expected %d" % (p, k, TOTAL_PASS[p]))
            n += k
    print("extract: %d rows -> %s sha256 %s" % (n, out_tsv, sha256(out_tsv)))


# ---------------------------------------------------------------- readers (host)
def read_day(tsv):
    gate(sha256(tsv) == WB_TSV_SHA, "G0 workbook TSV sha256")
    day = defaultdict(list)
    with open(tsv, newline="") as f:
        rd = csv.reader(f, delimiter="\t")
        gate(next(rd) == TSV_COLS, "G0 TSV header")
        for r in rd:
            p = r[0]
            day[p].append(dict(pos=int(r[1]), gene=r[2], ann=r[3], hap=int(r[4]), status=r[5],
                               wp_gen=as_gen(r[6]), wl_gen=as_gen(r[7]), row=int(r[8])))
    return day


def read_annotated(path):
    with open(path) as fh:
        hdr = fh.readline().rstrip("\r\n").split(",")
        nf = len(hdr)
        gate(nf > 13 and (nf - 13) % 2 == 0, "G1 header width %s" % path)
        times = []
        for i in range(13, nf, 2):
            a, d = hdr[i].strip().split(":"), hdr[i + 1].strip().split(":")
            gate(a[0] == "AC" and d[0] == "DP" and a[1] == d[1], "G1 AC/DP pair at col %d" % i)
            times.append(int(float(a[1])))
        idx = []
        for t in CLONE_T:
            gate(times.count(t) == 1, "G1 clone column %d in %s" % (t, path))
            idx.append(times.index(t))
        dl = fh.readline().rstrip("\r\n").split(",")
        gate(len(dl) == nf, "G1 depth line width")
        avg = [float(dl[14 + 2 * k]) for k in idx]
        rows = []
        for ln, line in enumerate(fh, start=3):
            it = line.rstrip("\r\n").split(",")
            gate(len(it) == nf, "G1 row %d width in %s" % (ln, path))
            if it[12].strip() != "PASS":
                continue
            cl = tuple((float(it[13 + 2 * k]), float(it[14 + 2 * k])) for k in idx)
            rows.append((int(it[0]), it[1].strip(), it[2].strip(), it[3].strip(),
                         float(it[4]), float(it[5]), cl))
    rows.sort(key=lambda r: r[:6])
    return avg, rows


def read_hap_final(path):
    with open(path) as fh:
        lines = fh.read().splitlines()
    T = len(lines[0].split(","))
    fin = []
    for k, ln in enumerate(lines[9:], start=10):
        if not ln.strip():
            continue
        v = ln.split(",")
        gate(len(v) == T, "G2 hap row %d width in %s" % (k, path))
        s = int(float(v[-1]))
        gate(0 <= s <= 8, "G2 hap state range row %d" % k)
        fin.append(s)
    return fin


def find_hap(hap_dirs, p):
    hits = [os.path.join(d, "%s_haplotype_timecourse.txt" % p) for d in hap_dirs
            if os.path.exists(os.path.join(d, "%s_haplotype_timecourse.txt" % p))]
    gate(len(hits) == 1, "G0 haplotype file for %s found %d times" % (p, len(hits)))
    return hits[0]


# ---------------------------------------------------------------- gates and join
def load_and_join(a, say):
    day = read_day(a.wb_tsv)
    joined, info = {}, {}
    material_total = 0
    swap_rows = []
    for p in POPS:
        ap = os.path.join(a.ann_dir, "%s_annotated_timecourse.txt" % p)
        hp = find_hap(a.hap_dirs.split(","), p)
        gate(sha256(ap) == ANN_SHA[p], "G0 annotated sha256 %s" % p)
        gate(sha256(hp) == HAP_SHA[p], "G0 haplotype sha256 %s" % p)
        avg, ann = read_annotated(ap)
        fin = read_hap_final(hp)
        drows = day[p]
        gate(len(ann) == len(fin) == len(drows) == TOTAL_PASS[p],
             "G2 %s PASS %d hap %d day %d expected %d" % (p, len(ann), len(fin), len(drows), TOTAL_PASS[p]))
        st = Counter(r["status"] for r in drows)
        gate(set(st) <= STATUS, "G3 status labels %s" % p)
        gate(sum(st[s] for s in WP) == STRICT[p], "G3 WP count %s" % p)
        gate(all(r["wp_gen"] is not None for r in drows if r["status"] in WP), "G3 wp_gen %s" % p)
        gate(all(r["wl_gen"] is not None for r in drows if r["status"] in MAJ | MIN), "G3 wl_gen %s" % p)
        # J1: (position, gene, annotation) multisets must be equal.
        j1a = Counter((r[0], r[1], r[3]) for r in ann)
        j1d = Counter((r["pos"], r["gene"], r["ann"]) for r in drows)
        gate(j1a == j1d, "G4 J1 join %s: only in annotated %d, only in Day %d"
             % (p, sum((j1a - j1d).values()), sum((j1d - j1a).values())))
        # J2: pair on the full key (with final haplotype state) first; leftovers pair on J1.
        akey = defaultdict(list)
        for r, s in zip(ann, fin):
            akey[(r[0], r[1], r[3], s)].append(r)
        dkey = defaultdict(list)
        for r in sorted(drows, key=lambda r: r["row"]):
            dkey[(r["pos"], r["gene"], r["ann"], r["hap"])].append(r)
        pairs, ties, material = [], 0, 0
        left_a, left_d = defaultdict(list), defaultdict(list)
        for k in set(akey) | set(dkey):
            dl, al = dkey.get(k, []), akey.get(k, [])
            if len(dl) > 1:
                ties += 1
                if len({(r["status"], r["wp_gen"], r["wl_gen"]) for r in dl}) > 1:
                    material += 1
            n = min(len(dl), len(al))
            pairs.extend(zip(dl[:n], al[:n]))
            left_d[k[:3]].extend(dl[n:])
            left_a[k[:3]].extend(al[n:])
        for k3, dl in left_d.items():
            if not dl:
                continue
            swap_rows.append((p, k3[0], k3[1], [r["hap"] for r in dl], k3[2]))
            pairs.extend(zip(dl, left_a[k3]))
        gate(len(pairs) == TOTAL_PASS[p], "G4 pairing %s" % p)
        material_total += material
        joined[p] = (avg, pairs)
        info[p] = dict(n=len(pairs), tie_groups=ties, material_ties=material,
                       clone_avg_depth=avg)
        say("gates %s %s: G0-G4 pass; rows %d; tie groups %d (material %d)"
            % (p, NAME[p], len(pairs), ties, material))
    gate(material_total <= 3, "G4 material ties %d > 3" % material_total)
    swaps = sorted((s[0], s[1], s[2], s[4], tuple(s[3])) for s in swap_rows)
    say("G4 hap-state swaps (Day's Hap state differs from Good's row order at a shared position): %s" % swaps)
    gate(sorted({(s[0], s[1]) for s in swaps}) == sorted(EXPECTED_SWAPS),
         "G4 swaps %s differ from the two registered from smoke %s" % (swaps, EXPECTED_SWAPS))
    return joined, info, swaps


# ---------------------------------------------------------------- scoring
def checkable(dp, avgdp, K):
    if K == "K0":
        return True
    if K == "K1":
        return dp >= 1
    if K == "K5":
        return dp >= 5 and avgdp >= 5
    if K == "K10":
        return dp >= 10
    raise ValueError(K)


def present(ac, dp):
    return dp >= 1 and ac / dp >= 0.5


def share(hits, n):
    return None if n == 0 else hits / n


def presence(rows, avg, U, K):
    """rows: list of (day_row, ann_row). Returns (N, conf)."""
    N = conf = 0
    for d, r in rows:
        cl = [(ac, dp, avg[j]) for j, (ac, dp) in enumerate(r[6])]
        ok = [present(ac, dp) for ac, dp, av in cl if checkable(dp, av, K)]
        if U == "U1":
            N += len(ok)
            conf += sum(ok)
        elif ok:
            N += 1
            conf += all(ok)
    return N, conf


def classify_nonconf(rows):
    c = Counter()
    for d, r in rows:
        for ac, dp in r[6]:
            if dp >= 1 and not present(ac, dp):
                f = ac / dp
                c["shallow" if dp < 10 else ("borderline" if f >= 0.25 else "genuine")] += 1
    return c


def clone_share(rows, avg, j):
    n = h = 0
    for d, r in rows:
        ac, dp = r[6][j]
        if checkable(dp, avg[j], "K1"):
            n += 1
            h += present(ac, dp)
    return n, h


def fid_band(res):
    N, conf = res["readings"]["U1-K1"]["N"], res["readings"]["U1-K1"]["conf"]
    if N == DAY_N and conf == DAY_CONF:
        return "F-A"
    for R, v in res["readings"].items():
        if v["N"] and abs(v["N"] - DAY_N) / DAY_N <= 0.05 and abs(v["rate"] - DAY_RATE) <= 0.01:
            return "F-B"
    return "F-C"


def ext_band(r, daxis):
    p_ax = "hi" if r >= 0.95 else ("mid" if r >= 0.80 else "lo")
    if p_ax == "lo" or daxis == "lo":
        return "C"
    if p_ax == "hi" and daxis == "hi":
        return "A"
    if p_ax == "hi" and daxis == "none":
        return "A0"
    return "B"


def d_axis(dstats):
    elig = [v for v in dstats.values() if v["eligible"]]
    if not elig:
        return "none"
    if any(v["x"] >= 0.25 or v["y"] < 0.75 for v in elig):
        return "lo"
    if all(v["x"] <= 0.10 and v["y"] >= 0.90 for v in elig):
        return "hi"
    return "mid"


def score(joined, say):
    res = dict(readings={}, per_pop={}, clones={}, d={})
    sets = {}
    for p in POPS:
        avg, pairs = joined[p]
        wp = [(d, r) for d, r in pairs if d["status"] in WP and d["wp_gen"] <= CUT]
        mj = [(d, r) for d, r in pairs if d["status"] in MAJ and d["wl_gen"] <= CUT]
        mn = [(d, r) for d, r in pairs if d["status"] in MIN and d["wl_gen"] <= CUT]
        sets[p] = (avg, wp, mj, mn)
    for U, K in READINGS:
        N = conf = 0
        for p in POPS:
            n, c = presence(sets[p][1], sets[p][0], U, K)
            N += n
            conf += c
            if (U, K) == PRIMARY:
                res["per_pop"][p] = dict(WP50=len(sets[p][1]), MAJ50=len(sets[p][2]),
                                         MIN50=len(sets[p][3]), N=n, conf=c, rate=share(c, n))
        res["readings"]["%s-%s" % (U, K)] = dict(N=N, conf=conf, rate=share(conf, N))
    nm = [res["per_pop"][p] for p in NONMUT]
    res["nonmutator_primary"] = dict(N=sum(v["N"] for v in nm), conf=sum(v["conf"] for v in nm),
                                     rate=share(sum(v["conf"] for v in nm), sum(v["N"] for v in nm)))
    nc = Counter()
    for p in POPS:
        nc += classify_nonconf(sets[p][1])
    res["nonconf_split"] = {k: nc.get(k, 0) for k in ("shallow", "borderline", "genuine")}
    # clone lineage and T-D
    for p in POPS:
        avg, wp, mj, mn = sets[p]
        if not mj and not mn:
            res["clones"][p] = "unstructured"
            continue
        cls = []
        for j in range(2):
            n, h = clone_share(mn, avg, j)
            cls.append(dict(clone=CLONE_T[j], minN=n, m=share(h, n),
                            label="unclassifiable" if n < 5 else ("minor" if h / n >= 0.5 else "major")))
        res["clones"][p] = cls
        for j, c in enumerate(cls):
            if c["label"] == "minor":
                nx, hx = clone_share(mj, avg, j)
                ny, hy = clone_share(wp, avg, j)
                res["d"]["%s:%d" % (p, CLONE_T[j])] = dict(
                    pop=p, xN=nx, x=share(hx, nx), yN=ny, y=share(hy, ny),
                    eligible=nx >= 5 and ny >= 5, implied_add=None if nx == 0 else hx / nx * len(mj))
        zN = zh = 0
        for j, c in enumerate(cls):
            if c["label"] == "major":
                n, h = clone_share(mn, avg, j)
                zN += n
                zh += h
        res["per_pop"][p]["z"] = share(zh, zN)
    r = res["readings"]["U1-K1"]["rate"]
    da = d_axis(res["d"])
    res["d_axis"] = da
    res["band"] = ext_band(r, da)
    res["band_by_reading"] = {R: ext_band(v["rate"], da) for R, v in res["readings"].items() if v["rate"] is not None}
    res["reading_dependent"] = len(set(res["band_by_reading"].values())) > 1
    res["fidelity_band"] = fid_band(res)
    res["predictions"] = predictions(res)
    return res


def predictions(res):
    minor_pops = sorted({v["pop"] for v in res["d"].values()})
    structured = [p for p in POPS if res["clones"][p] != "unstructured"]
    d3 = (set(minor_pops) == {"m6", "p6", "m2"}
          and all(sorted(c["label"] for c in res["clones"][p]) == ["major", "minor"] for p in ("m6", "p6", "m2"))
          and all([c["label"] for c in res["clones"][p]] == ["major", "major"]
                  for p in structured if p not in ("m6", "p6", "m2")))
    xs = {v["pop"]: v["x"] for v in res["d"].values()}
    d4 = all(p in xs and xs[p] is not None and abs(xs[p] - DAY_X[p]) <= 0.03 for p in DAY_X)
    sp = res["nonconf_split"]
    d5 = all(abs(sp[k] - DAY_SPLIT[k]) <= 5 for k in DAY_SPLIT)
    prim = res["readings"]["U1-K1"]
    pa2 = abs(prim["N"] - DAY_N) / DAY_N <= 0.05 and abs(prim["rate"] - DAY_RATE) <= 0.01
    zs = [res["per_pop"][p].get("z") for p in structured]
    tot_nc = sum(sp.values())
    out = {
        "D1 fidelity F-A": res["fidelity_band"] == "F-A",
        "D2 external band A": res["band"] == "A",
        "D3 minor clones exactly m6,p6,m2": d3,
        "D4 x within 0.03 of 3/0/1%": d4,
        "D5 split within 5 of 67/15/12": d5,
        "K1c fidelity F-C": res["fidelity_band"] == "F-C",
        "K2c external band B or C": res["band"] in ("B", "C"),
        "K2c+ external band C": res["band"] == "C",
        "K3c <= 3 D-eligible populations": len({v["pop"] for v in res["d"].values() if v["eligible"]}) <= 3,
        "PA1 gates pass": True,
        "PA2 primary within 5% / 1pp": pa2,
        "PA3 F-A": res["fidelity_band"] == "F-A",
        "PA4 = D3": d3,
        "PA5 band A, not reading-dependent": res["band"] == "A" and not res["reading_dependent"],
        "PA6 shallow >= 50% of non-confirmations": tot_nc > 0 and sp["shallow"] / tot_nc >= 0.5,
        "PA7 r(U1-K10) >= r(U1-K1)": (res["readings"]["U1-K10"]["rate"] or 0) >= prim["rate"],
        "PA8 z <= 0.10 in every structured population": all(z is not None and z <= 0.10 for z in zs),
    }
    return {k: ("hit" if v else "miss") for k, v in out.items()}


def fmt(x):
    return "n/a" if x is None else ("%.4f" % x)


def report(res, info, say):
    say("\nPRESENCE (T-P) by reading: N checkable, confirmed, rate, band (D-axis %s)" % res["d_axis"])
    for R, v in res["readings"].items():
        say("  %-7s N=%5d conf=%5d rate=%s band=%s%s" % (R, v["N"], v["conf"], fmt(v["rate"]),
            res["band_by_reading"].get(R), "   [PRIMARY]" if R == "U1-K1" else ""))
    say("  Day: N=4119 conf=4025 rate=%.4f" % DAY_RATE)
    say("\nPER POPULATION (primary U1-K1)")
    for p in POPS:
        v = res["per_pop"][p]
        say("  %s %-5s WP50=%5d MAJ50=%5d MIN50=%5d N=%5d conf=%5d rate=%s z=%s clones=%s"
            % (p, NAME[p], v["WP50"], v["MAJ50"], v["MIN50"], v["N"], v["conf"], fmt(v["rate"]),
               fmt(v.get("z")), res["clones"][p] if res["clones"][p] == "unstructured" else
               ",".join("%d:%s(m=%s,n=%d)" % (c["clone"], c["label"], fmt(c["m"]), c["minN"]) for c in res["clones"][p])))
    nm = res["nonmutator_primary"]
    say("  five non-mutators: N=%d conf=%d rate=%s" % (nm["N"], nm["conf"], fmt(nm["rate"])))
    say("\nNON-CONFIRMATIONS (primary): %s   Day: shallow 67, borderline 15, genuine 12" % res["nonconf_split"])
    say("\nDISCRIMINATION (T-D), minor clones")
    for k, v in res["d"].items():
        say("  %s x=%s (n=%d) y=%s (n=%d) eligible=%s implied_add=%s"
            % (k, fmt(v["x"]), v["xN"], fmt(v["y"]), v["yN"], v["eligible"], fmt(v["implied_add"])))
    if not res["d"]:
        say("  none")
    say("\nBANDS: fidelity %s; external %s (P r=%s, D %s); reading-dependent %s"
        % (res["fidelity_band"], res["band"], fmt(res["readings"]["U1-K1"]["rate"]), res["d_axis"], res["reading_dependent"]))
    say("\nPREDICTIONS")
    for k, v in res["predictions"].items():
        say("  %-45s %s" % (k, v))


def synthetic(case):
    """Fabricated rows (no real data) with known answers, for --stage selftest."""
    def row(status, wp=None, wl=None, c1=(20.0, 20.0), c2=(20.0, 20.0)):
        return (dict(status=status, wp_gen=wp, wl_gen=wl), (0, "g", "a", "snp", 0.0, 0.0, (c1, c2)))
    wpS, majS, minS = sorted(WP)[0], sorted(MAJ)[0], sorted(MIN)[0]
    absent = (0.0, 20.0)
    joined = {}
    for p in POPS:
        pairs = [row(wpS, wp=1000) for _ in range(10)] + [row(wpS, wp=60000, c1=absent, c2=absent)]
        if p in ("m6", "p6", "m2") and case != "A0":
            maj_c2 = (20.0, 20.0) if (case == "C" and p == "m6") else absent
            pairs += [row(minS, wl=1000, c1=absent) for _ in range(10)]
            pairs += [row(majS, wl=1000, c2=maj_c2) for _ in range(10)]
        if p == "p5" or (case == "A0" and p in ("m6", "p6", "m2")):
            pairs += [row(minS, wl=1000, c1=absent, c2=absent) for _ in range(10)]
            pairs += [row(majS, wl=1000) for _ in range(10)]
        if p == "p2":
            pairs.append(row(wpS, wp=1000, c1=(0.0, 3.0)))
            if case == "B":
                pairs += [row(wpS, wp=1000, c1=(0.0, 30.0), c2=(3.0, 30.0)) for _ in range(15)]
        joined[p] = ([50.0, 50.0], pairs)
    return joined


def selftest(say):
    want = {"A": ("A", "hi", 242, 241), "C": ("C", "lo", 242, 241), "A0": ("A0", "none", 242, 241),
            "B": ("B", "hi", 272, 241)}
    for case, (band, dax, N, conf) in want.items():
        res = score(synthetic(case), say)
        prim = res["readings"]["U1-K1"]
        say("selftest %s: band %s d_axis %s N %d conf %d split %s" % (case, res["band"], res["d_axis"],
            prim["N"], prim["conf"], res["nonconf_split"]))
        assert (res["band"], res["d_axis"], prim["N"], prim["conf"]) == (band, dax, N, conf), case
        if case == "A":
            assert res["predictions"]["D3 minor clones exactly m6,p6,m2"] == "hit"
            assert res["nonconf_split"] == {"shallow": 1, "borderline": 0, "genuine": 0}
            assert res["readings"]["U2-K1"]["N"] == 121 and res["readings"]["U2-K1"]["conf"] == 120
            report(res, {}, say)
        if case == "B":
            assert res["nonconf_split"] == {"shallow": 1, "borderline": 0, "genuine": 30}
    say("selftest: pass")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["extract", "selftest", "smoke", "all"], required=True)
    ap.add_argument("--xlsx")
    ap.add_argument("--wb-tsv")
    ap.add_argument("--ann-dir")
    ap.add_argument("--hap-dirs")
    ap.add_argument("--out")
    a = ap.parse_args()
    t0 = time.time()
    if a.stage == "selftest":
        selftest(print)
        return 0
    if a.stage == "extract":
        extract(a.xlsx, a.wb_tsv)
        print("wall %.1f s; max RSS %d MB" % (time.time() - t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024))
        return 0
    os.makedirs(a.out, exist_ok=True)
    name = "e6_clone" if a.stage == "all" else "e6_clone_smoke"
    lines = []

    def say(s):
        print(s, flush=True)
        lines.append(s)

    say("e6_clone_validation stage=%s host=%s utc=%s script_sha256=%s" % (
        a.stage, platform.node(), datetime.now(timezone.utc).isoformat(), sha256(os.path.abspath(__file__))))
    out = dict(stage=a.stage, host=platform.node())
    rc = 0
    try:
        joined, info, swaps = load_and_join(a, say)
        out["gates"] = "pass"
        out["join"] = info
        out["swaps"] = swaps
        say("GATES G0-G4: pass in all 12 populations; material ties %d"
            % sum(v["material_ties"] for v in info.values()))
        if a.stage == "all":
            res = score(joined, say)
            out["result"] = res
            report(res, info, say)
    except GateFail as e:
        say("GATE FAIL: %s -- stop, no score" % e)
        out["gates"] = "fail: %s" % e
        rc = 2
    say("wall %.1f s; max RSS %d MB" % (time.time() - t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024))
    with open(os.path.join(a.out, name + ".out"), "w") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(a.out, name + ".json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True, default=str)
    return rc


if __name__ == "__main__":
    sys.exit(main())
