"""E6 external re-gate: strict whole-population fixation counts from Good et al. 2017's
clade-aware HMM calls, against Z23105291 Table 1.

Brief: research/checks/briefs/E6-regate.md (3b3a765). Owner decisions D-58 (fetch), D-61.
Earlier gate: research/checks/results/R4-E6-external-feasibility.md (cf577ae; failed: only
well-mixed states were held). Fetch record: docs/research/sources/fetch-2026-12-11-H5-E6-H8.md.

PRE-REGISTRATION. Committed before any state count is computed. Before this commit only these
were read: file sizes, line counts, fields per line (smoke, shape only), the first 200 bytes of
m5's time row, and sha256 of the three well-mixed copies; then the smoke below (na-garage,
0.85 s, 63 MB RSS): V0 pass in all 12 files; mutations x times and last time per population
(m1 4597x122 60500; m2 3488x120 60000; m4 4872x120 60000; m5 406x122 60500; m6 221x121 60000;
p1 466x117 60000; p3 6102x120 60000; p5 202x114 57500; p6 10134x128 63500; p2 174x121 60500;
p4 201x121 60000; m3 3255x122 60500). Smoke observations, not scored: the 12 last times sum to
723,000 (= Q56's population-generations) and Ara+2 has 174 mutation rows at 60,500 (= Q59's
PASS count and endpoint), which supports "final = last column" and the PASS-row reading. No
state count was computed or printed. Later changes go in separate commits labelled "post hoc".

1. TARGET CLAIM AND QUOTES
Claim docs/research/claims/E6-strict-vs-95-counts.md (side: day; fidelity `unverifiable`,
external `pending`).
  Q56 (Z23105291, 2026-10-02, p.1): "By this strict definition the twelve populations contain
      5,496 whole-population fixations across 723,000 population-generations."
  Q57 (Z23105291, p.1): "A naive rule that counts the first time a mutation's pooled frequency
      reaches 95% — the method of most quick analyses, including an earlier draft of our own —
      returns 8,679."
  Q59 (Z23105291, Table 1, p.3): "Ara+2 non-mutator 60,500 174 66 0 66 0"
Definition as recorded in the claim's Formal statement (the Z23105291 text itself is not held
on any host; R4-E6-external-feasibility): strict = "the authors' lineage-aware haplotype state 2
at the final time point (plus major-branch fixations in Ara+1 and Ara+3 dated from minor-branch
extinction)". Table 1 strict column (claim file): Ara+2 66, Ara+4 73, Ara+5 14, Ara-5 9,
Ara-6 27, Ara+1 98, Ara+3 1,572, Ara+6 1,601, Ara-1 268, Ara-2 94, Ara-3 796, Ara-4 878;
total 5,496; five non-mutators (Ara+2, Ara+4, Ara+5, Ara-5, Ara-6) 189.

2. WHAT THE STATE INDICES MEAN (brief item 1; from reading code as text, never run)
- calculate_clade_hmm_wrapper.py (sha256 4dd99228...5eb0) l.135-158 writes
  <pop>_haplotype_timecourse.txt as: row 1 times; row 2 fmajors; row 3 fminors; rows 4-9
  hard_ns for state 0, states 5..8 summed, 1, 2, 3, 4; then one row per mutation of the decoded
  state path Ls (l.158). Mutation rows come from parse_annotated_timecourse (PASS only, sorted
  by position; parse_file.py.txt l.891-971).
- parse_file.py.txt l.974 (sha256 1996f94a...): clade_hmm_states = {'A':0,'E':1,'FB':2,'FM':3,
  'Fm':4,'PB':5,'PM':6,'Pm':7,'PB*':8}; l.979 ANCESTRAL_FIXED = FB. So "clade-aware state 2" is
  FB: fixed on the basal (shared) branch, i.e. carried by both lineages = the whole population.
  l.986 clade_fixed_states = {FB, FM, Fm, PB*} is Good's own wider "fixed" set.
- Well-mixed files (l.1023-1041): rows 2-5 counts A, E, F, P; rows 6+ per-mutation states,
  F = 2 (l.975), as confirmed in R4-L6 MAJOR-1.
- Population codes: m = Ara-, p = Ara+ (as in R4-L6), asserted in TABLE1 below.

3. INPUTS (untrusted data; parsed only, never executed)
- sources/raw/E6-github-2026-12-11/{m1,m2,m4,m5,m6,p1,p3,p5,p6}_haplotype_timecourse.txt
  (sha256 in the fetch note; asserted at run time).
- sources/raw/E6-wm-from-builder-2026-12-11/{p2,p4,m3}_well_mixed_state_timecourse.txt, copied
  2026-12-11 from builder:sources/raw/l6-good2017-data-2026-10-11/ (same repo, fetched
  2026-10-11); sha256 match raw/l6_data.sha256 (asserted). The p2/p4/m3 haplotype files exist in
  the repo (tree.json) but were not fetched; for these three zero-clade populations the
  well-mixed F is a SUBSTITUTE for clade FB (flagged in every output line that uses it).

4. READINGS (rule RD; every reading reported, the primary fixed now)
- S2 (PRIMARY, the claim's Formal statement): count of mutations with Ls[final] == FB(2); for
  p1 and p3 add Ls[final] == FM(3). For p2/p4/m3: well-mixed state F(2) at the final column.
- S1: FB(2) at final only, in all populations (no p1/p3 addition).
- S3 (descriptive only, Good's clade_fixed_states): Ls[final] in {2,3,4,8}.
- Within-lineage (descriptive only, no band, no move): W1 = Ls[final] in {3,4} minus those
  counted in S2; W2 = ever in {3,4} at any time and not counted in S2. Target 7,166 (Table 1).
"final" = last column of the file (the population's last sample). The last time per population
is printed; only Ara+2 has a quoted endpoint (60,500, Q59), and it is asserted as information,
not as a gate.

5. STAGE 1: VALIDATION (computed first; the 12-population score runs only if it passes)
  V0 shape: every row has len(times) fields; every state value is an integer in 0..8 (0..3 for
     well-mixed); row counts > 0. Fails -> stop.
  V1 header consistency: in all 9 haplotype files, rows 4-9 equal the per-time recount from the
     Ls rows (state 0; 5+6+7+8; 1; 2; 3; 4) at every time; in the 3 well-mixed files rows 2-5
     equal the recount of states 0,1,2,3. Required exact.
  V2 known non-mutator clade populations, S1 at final: Ara-5 (m5) = 9, Ara-6 (m6) = 27,
     Ara+5 (p5) = 14. Required exact (same files as the author used, by Q56's description).
  V3 substitute check: well-mixed F at final, Ara+2 (p2) = 66, Ara+4 (p4) = 73. Required exact
     for the substitute to be used. (R4-L6 had 66, 73 at the snapshot nearest 60K.)
  Gate: V0, V1 and V2 all pass -> stage 2. Any of V0, V1, V2 fails -> STOP: write the
  validation output, compute no other population, report to the lead (regenerating calls by
  running the authors' pipeline is a compute decision for the lead, per the brief).
  V3 fails (V0-V2 pass) -> stage 2 scores only the 9 clade-file populations (T9 vs 4,561);
  T12 is reported "not available"; Ara-3 is not computed.

6. STAGE 2: SCORE (primary reading S2)
  T  = S2 total over 12 populations (or T9 over 9 if V3 failed); target 5,496 (4,561 for T9).
  N5 = S2 sum over the five non-mutators (p2, p4, p5, m5, m6); target 189 (not used if V3 failed).
  Dev = max(|T - target|/target, |N5 - 189|/189)  (only the first term if V3 failed).
  Bands (exhaustive; every outcome in exactly one):
    A  every population's S2 equals Table 1 exactly (then Dev = 0).
    B  not A, and Dev <= 0.05.
    C  0.05 < Dev <= 0.25.
    D  Dev > 0.25.
  Note: B also covers Dev = 0 with per-population mismatches that cancel.
  The informative part is the 7 mutator populations plus m3 (V2/V3 already fix p2,p4,p5,m5,m6).

7. PREDICTIONS (each can fail; checked against band() below)
  Day side (Z23105291 as written): band A under S2. Reached if the FB-final counts (+FM-final in
     Ara+1, Ara+3) equal Table 1 in all 12 populations.
  Critic side (steelman constructed by the audit; no named critic has addressed Z23105291, the
     claim lists "Against: none yet"): the strict column is not a faithful extraction from
     Good's calls as defined: band C or D under S2. Reached if S2 totals differ from Table 1 by
     more than 5% (total or non-mutator sum). Secondary, descriptive: under Good's own
     clade_fixed_states (S3) the final count exceeds 5,496 by >= 25% (S3 >= 6,870), i.e. the
     "strict" number is one of several definitions the source supports (which Z23105291's own
     abstract also says). S3 moves no verdict.
  Audit (numeric):
     PA1 V0, V1 pass in all 12 files.
     PA2 V2 passes (9, 27, 14 exact) and V3 passes (66, 73 exact).
     PA3 band A under S2 (T = 5,496 exactly, all 12 exact).
     PA4 S1 total < S2 total (the p1/p3 FM addition is non-empty) and S1 lands in band B, C or D.
     PA5 S3 >= 6,870.
     PA6 W2 within +-10% of 7,166 (6,449..7,883). Descriptive.

8. VERDICT MOVES (proposed; the lead rules; fields are moved only at integration)
  Validation fails -> no move; E6 stays fidelity `unverifiable`, external `pending`; stop.
  A -> E6 fidelity `unverifiable` -> `accurate` (scope: strict column reproduced from Good 2017
       clade-HMM calls; Ara+2, Ara+4, Ara-3 via the well-mixed substitute).
  B -> fidelity `accurate`; each per-population mismatch goes to ledgers/slips.md (R1:
       immaterial at <= 5%).
  C -> fidelity `partial` (the count is the source's in substance; numbers off by 5-25%).
  D -> fidelity `misread` proposed, unless S1 lands in A or B: then the verdict is
       reading-dependent (rule RD): field takes the S1 reading's value with a `reading-dependent:`
       comment and a Readings table.
  External stays `pending` in every band: the naive 8,679 is not recounted here, and the
  correctness of Good's HMM calls is not tested. If V3 failed, every move above is scoped to
  9 of 12 populations (4,561 of 5,496 strict fixations) and written with that scope (B-R21).
  load_bearing note: G_f strict non-mutator (1,587 gen/fix) rests on N5; it is reproduced iff
  N5 = 189.

9. RESOURCES AND COMMANDS
  Local workstation, one process, pure Python, ~12 MB input, < 100 MB RAM, seconds.
  Smoke (shape only, no state values read beyond V0 integer/range checks, prints no counts):
    research/.venv/bin/python -I research/checks/e6_strict_count.py --stage smoke \
      --hap-dir sources/raw/E6-github-2026-12-11 --wm-dir sources/raw/E6-wm-from-builder-2026-12-11 \
      --out research/checks/results/raw/e6_strict
  Main (after this file is committed and pushed):
    same with --stage all  (runs validation; scores only if the gate passes)
  Outputs: research/checks/results/raw/e6_strict/e6_strict.out (text), e6_strict.json.
"""
import argparse
import hashlib
import json
import os
import platform
import sys
from datetime import datetime, timezone

# pop code -> (Ara name, Table 1 strict, within-lineage, first-crossing, non-mutator?)
TABLE1 = {
    "p2": ("Ara+2", 66, 0, 66, True),
    "p4": ("Ara+4", 73, 0, 80, True),
    "p5": ("Ara+5", 14, 105, 63, True),
    "m5": ("Ara-5", 9, 173, 96, True),
    "m6": ("Ara-6", 27, 107, 59, True),
    "p1": ("Ara+1", 98, 50, 115, False),
    "p3": ("Ara+3", 1572, 447, 1838, False),
    "p6": ("Ara+6", 1601, 1756, 2594, False),
    "m1": ("Ara-1", 268, 1692, 621, False),
    "m2": ("Ara-2", 94, 1816, 1094, False),
    "m3": ("Ara-3", 796, 0, 820, False),
    "m4": ("Ara-4", 878, 1020, 1233, False),
}
STRICT_TOTAL, NONMUT_TOTAL, WITHIN_TOTAL = 5496, 189, 7166
CLADE_POPS = ["m1", "m2", "m4", "m5", "m6", "p1", "p3", "p5", "p6"]
WM_POPS = ["p2", "p4", "m3"]
MAJOR_BRANCH_POPS = {"p1", "p3"}
FB, FM, FMIN, PBSTAR = 2, 3, 4, 8
WM_F = 2
V2_TARGETS = {"m5": 9, "m6": 27, "p5": 14}
V3_TARGETS = {"p2": 66, "p4": 73}

SHA = {
    "p1_haplotype_timecourse.txt": "b9a6e2ba8a4f30263d799214e8510b526ac107638459687a206fa37fcd0dca32",
    "p3_haplotype_timecourse.txt": "65b55c6253e41167086df3cad952125e89e212bfc946df16a00296ed828aecd9",
    "p5_haplotype_timecourse.txt": "f9030d117eff6719d4671bbb4e660af3cb2cc64d64820f91d8d0bc88c8fe8134",
    "p6_haplotype_timecourse.txt": "b63235c8c96e2b9648d653b9c90ea6de8b65c16f62d26bb4b166266c3034d71d",
    "m1_haplotype_timecourse.txt": "0db02e98797a91c3e7c6b832b4052e366279e572c32d0dbfec1c2a99f91a1357",
    "m2_haplotype_timecourse.txt": "bd70afb41cfd7571d002a9f60cf67426b1b589e048cc2616f357eb90f4cfdfae",
    "m4_haplotype_timecourse.txt": "5da3172ef202a2c3b995056ab84ac8b2e6df0a004a0c08b078b1a3d85508182b",
    "m5_haplotype_timecourse.txt": "d1c5efc86a9f0e338c5a148029a0683f31e1d85d05d5eb138546b5fe372cbe2d",
    "m6_haplotype_timecourse.txt": "dfead163afb20948aad1239d51e4314362e1f6130af37252cc16584af44a51b8",
    "p2_well_mixed_state_timecourse.txt": "e931bb7137afc6f486a8e85d899e455a1b177ca8d3f57c6b1738726e632cb6a8",
    "p4_well_mixed_state_timecourse.txt": "b42e91a90d2e74f968e1ef8707df81d24f852581d1c4612dae9db9dfe23d63b1",
    "m3_well_mixed_state_timecourse.txt": "bb2e995a8849b6954c98f431fd2405c0630f7576b103a00214bbc02d425b055c",
}

assert sum(v[1] for v in TABLE1.values()) == STRICT_TOTAL
assert sum(v[1] for v in TABLE1.values() if v[4]) == NONMUT_TOTAL
assert sum(v[2] for v in TABLE1.values()) == WITHIN_TOTAL
assert sum(v[3] for v in TABLE1.values()) == 8679
assert all(TABLE1[p][0].startswith("Ara-" if p[0] == "m" else "Ara+") and TABLE1[p][0][-1] == p[1] for p in TABLE1)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def row_numbers(line):
    return [float(x) for x in line.split(",")]


def as_states(vals, maxstate, where):
    out = []
    for v in vals:
        if v != int(v) or not (0 <= int(v) <= maxstate):
            raise ValueError("V0: non-integer or out-of-range state %r in %s" % (v, where))
        out.append(int(v))
    return out


def load(path, n_header, maxstate):
    """Return times, header rows (n_header rows after times), state paths. V0 checks shape."""
    with open(path) as f:
        lines = [ln for ln in f.read().split("\n") if ln.strip()]
    times = row_numbers(lines[0])
    T = len(times)
    header = [row_numbers(ln) for ln in lines[1:1 + n_header]]
    paths = []
    for k, ln in enumerate(lines[1 + n_header:]):
        vals = row_numbers(ln)
        if len(vals) != T:
            raise ValueError("V0: row %d of %s has %d fields, expected %d" % (k, path, len(vals), T))
        paths.append(as_states(vals, maxstate, "%s row %d" % (os.path.basename(path), k)))
    for h in header:
        if len(h) != T:
            raise ValueError("V0: header row length mismatch in %s" % path)
    if not paths:
        raise ValueError("V0: no state rows in %s" % path)
    return times, header, paths


def recount(paths, T, groups):
    return [[sum(1 for p in paths if p[t] in g) for t in range(T)] for g in groups]


def v1_clade(times, header, paths):
    # header rows (after fmajors, fminors): state 0; 5..8; 1; 2; 3; 4
    groups = [{0}, {5, 6, 7, 8}, {1}, {2}, {3}, {4}]
    rc = recount(paths, len(times), groups)
    hdr = header[2:8]
    return all(abs(a - b) < 1e-9 for r, h in zip(rc, hdr) for a, b in zip(r, h))


def v1_wm(times, header, paths):
    groups = [{0}, {1}, {2}, {3}]
    rc = recount(paths, len(times), groups)
    return all(abs(a - b) < 1e-9 for r, h in zip(rc, header[0:4]) for a, b in zip(r, h))


def clade_counts(pop, paths):
    fin = [p[-1] for p in paths]
    s1 = sum(1 for s in fin if s == FB)
    fm_final = sum(1 for s in fin if s == FM)
    s2 = s1 + (fm_final if pop in MAJOR_BRANCH_POPS else 0)
    s3 = sum(1 for s in fin if s in (FB, FM, FMIN, PBSTAR))
    in_s2 = [(p[-1] == FB) or (pop in MAJOR_BRANCH_POPS and p[-1] == FM) for p in paths]
    w1 = sum(1 for p, c in zip(paths, in_s2) if p[-1] in (FM, FMIN) and not c)
    w2 = sum(1 for p, c in zip(paths, in_s2) if (FM in p or FMIN in p) and not c)
    return dict(S1=s1, S2=s2, S3=s3, W1=w1, W2=w2, FM_final=fm_final, n_mut=len(paths))


def wm_counts(paths):
    f = sum(1 for p in paths if p[-1] == WM_F)
    return dict(S1=f, S2=f, S3=f, W1=0, W2=0, FM_final=0, n_mut=len(paths), substitute=True)


def band(per_pop_exact, dev):
    if per_pop_exact:
        return "A"
    if dev <= 0.05:
        return "B"
    if dev <= 0.25:
        return "C"
    return "D"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["smoke", "all"], required=True)
    ap.add_argument("--hap-dir", required=True)
    ap.add_argument("--wm-dir", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    log = []

    def say(s=""):
        print(s)
        log.append(s)

    me = os.path.abspath(__file__)
    say("e6_strict_count stage=%s host=%s utc=%s" % (a.stage, platform.node(), datetime.now(timezone.utc).isoformat()))
    say("script md5 %s" % hashlib.md5(open(me, "rb").read()).hexdigest())

    files = {p: os.path.join(a.hap_dir, "%s_haplotype_timecourse.txt" % p) for p in CLADE_POPS}
    files.update({p: os.path.join(a.wm_dir, "%s_well_mixed_state_timecourse.txt" % p) for p in WM_POPS})
    for p, f in files.items():
        got = sha256(f)
        assert got == SHA[os.path.basename(f)], "sha256 mismatch %s" % f
    say("sha256: all 12 input files match the registered hashes")

    data = {}
    for p in CLADE_POPS:
        data[p] = load(files[p], 8, 8)  # fmajors, fminors, 6 count rows
    for p in WM_POPS:
        data[p] = load(files[p], 4, 3)
    say("V0 shape: pass (all rows full length, all states integer and in range)")
    for p in CLADE_POPS + WM_POPS:
        t, h, ps = data[p]
        say("  %s %s: %d mutations x %d times, last time %g" % (p, TABLE1[p][0], len(ps), len(t), t[-1]))
    res = {"V0": True}
    if a.stage == "smoke":
        open(os.path.join(a.out, "e6_strict_smoke.out"), "w").write("\n".join(log) + "\n")
        return 0

    v1 = {p: (v1_clade(*data[p]) if p in CLADE_POPS else v1_wm(*data[p])) for p in CLADE_POPS + WM_POPS}
    res["V1"] = v1
    say("V1 header recount: " + ", ".join("%s %s" % (p, "pass" if ok else "FAIL") for p, ok in v1.items()))
    v2 = {}
    for p, tgt in V2_TARGETS.items():
        c = clade_counts(p, data[p][2])["S1"]
        v2[p] = (c, tgt, c == tgt)
    res["V2"] = v2
    say("V2 S1 at final: " + ", ".join("%s %s %d (target %d) %s" % (p, TABLE1[p][0], c, t, "pass" if ok else "FAIL") for p, (c, t, ok) in v2.items()))
    v3 = {}
    for p, tgt in V3_TARGETS.items():
        c = wm_counts(data[p][2])["S1"]
        v3[p] = (c, tgt, c == tgt)
    res["V3"] = v3
    say("V3 well-mixed F at final (substitute): " + ", ".join("%s %s %d (target %d) %s" % (p, TABLE1[p][0], c, t, "pass" if ok else "FAIL") for p, (c, t, ok) in v3.items()))
    gate = all(v1.values()) and all(x[2] for x in v2.values())
    v3ok = all(x[2] for x in v3.values())
    res["gate"] = gate
    res["V3_pass"] = v3ok
    if not gate:
        say("GATE: FAIL -> stop; no other population computed (brief: regeneration is a lead decision)")
        json.dump(res, open(os.path.join(a.out, "e6_strict.json"), "w"), indent=1)
        open(os.path.join(a.out, "e6_strict.out"), "w").write("\n".join(log) + "\n")
        return 0
    say("GATE: pass; V3 %s" % ("pass (12-population score)" if v3ok else "FAIL (9-population score only)"))

    pops = CLADE_POPS + (WM_POPS if v3ok else [x for x in WM_POPS if x in V3_TARGETS])
    per = {}
    for p in pops:
        per[p] = clade_counts(p, data[p][2]) if p in CLADE_POPS else wm_counts(data[p][2])
    res["per_pop"] = per
    say("")
    say("pop   Ara    S1    S2(prim)  Table1  diff   S3     W1    W2    T1-within  FM_final  n_mut  sub")
    for p in sorted(per, key=lambda x: list(TABLE1).index(x)):
        c = per[p]
        say("%-4s %-6s %5d %8d %8d %+6d %6d %5d %5d %9d %8d %6d  %s" % (
            p, TABLE1[p][0], c["S1"], c["S2"], TABLE1[p][1], c["S2"] - TABLE1[p][1], c["S3"], c["W1"], c["W2"],
            TABLE1[p][2], c["FM_final"], c["n_mut"], "WM-substitute" if c.get("substitute") else ""))

    score_pops = CLADE_POPS + WM_POPS if v3ok else CLADE_POPS
    target = STRICT_TOTAL if v3ok else STRICT_TOTAL - sum(TABLE1[p][1] for p in WM_POPS)
    out = {}
    for rd in ("S1", "S2"):
        T = sum(per[p][rd] for p in score_pops)
        devs = [abs(T - target) / target]
        N5 = None
        if v3ok:
            N5 = sum(per[p][rd] for p in score_pops if TABLE1[p][4])
            devs.append(abs(N5 - NONMUT_TOTAL) / NONMUT_TOTAL)
        exact = all(per[p][rd] == TABLE1[p][1] for p in score_pops)
        b = band(exact, max(devs))
        out[rd] = dict(T=T, target=target, N5=N5, dev=max(devs), all_exact=exact, band=b)
        say("%s: T=%d (target %d)%s dev=%.4f all-exact=%s band %s" % (
            rd, T, target, (" N5=%d (target 189)" % N5) if N5 is not None else "", max(devs), exact, b))
    S3 = sum(per[p]["S3"] for p in score_pops)
    W1 = sum(per[p]["W1"] for p in score_pops)
    W2 = sum(per[p]["W2"] for p in score_pops)
    out.update(S3=S3, W1=W1, W2=W2, scope="12 populations" if v3ok else "9 clade-file populations")
    say("S3 (Good clade_fixed_states at final) = %d; W1 = %d; W2 = %d (Table 1 within-lineage %d over these pops)" % (
        S3, W1, W2, sum(TABLE1[p][2] for p in score_pops)))
    res["score"] = out

    prim = out["S2"]["band"]
    say("")
    say("PREDICTIONS")
    say("Day (band A under S2): %s" % ("hit" if prim == "A" else "miss"))
    say("Critic (band C or D under S2): %s" % ("hit" if prim in ("C", "D") else "miss"))
    say("Critic secondary (S3 >= 6,870; descriptive): %s" % ("hit" if S3 >= 6870 else "miss") + ("" if v3ok else " [9-pop scope]"))
    say("PA1 V0,V1 all pass: %s" % ("hit" if all(v1.values()) else "miss"))
    say("PA2 V2 and V3 exact: %s" % ("hit" if gate and v3ok else "miss"))
    say("PA3 band A under S2: %s" % ("hit" if prim == "A" else "miss"))
    say("PA4 S1<S2 and S1 band in B/C/D: %s" % ("hit" if out["S1"]["T"] < out["S2"]["T"] and out["S1"]["band"] in "BCD" else "miss"))
    say("PA5 S3 >= 6,870: %s" % ("hit" if S3 >= 6870 else "miss"))
    say("PA6 W2 in 6,449..7,883: %s" % ("hit" if 6449 <= W2 <= 7883 else "miss"))
    move = {"A": "fidelity unverifiable -> accurate", "B": "fidelity -> accurate; mismatches to slip ledger",
            "C": "fidelity -> partial", "D": "fidelity -> misread (unless S1 in A/B: reading-dependent, S1 value)"}[prim]
    say("Registered move (proposed, lead rules): %s; external stays pending%s" % (move, "" if v3ok else "; scope 9 of 12 populations"))

    json.dump(res, open(os.path.join(a.out, "e6_strict.json"), "w"), indent=1)
    open(os.path.join(a.out, "e6_strict.out"), "w").write("\n".join(log) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
