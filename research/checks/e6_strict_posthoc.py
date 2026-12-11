"""POST HOC (E6 fix pass, 2026-12-11): rerun the registered E6 counting code on Good 2017's
haplotype (clade-HMM) files for Ara+2, Ara+4 and Ara-3, which the registered run replaced with
the well-mixed calls.

Brief: research/checks/briefs/E6-fix-pass.md (8c51331). Review:
research/checks/results/REVIEW-R4-E6-external-combined.md (59d9efa), MINOR-1 and C-3.
Registered script: research/checks/e6_strict_count.py (208d6d4, md5 2156b572...). It is NOT
edited. This wrapper loads it as a module from its absolute path and calls its own functions
(load, v1_clade, clade_counts, band, TABLE1); only the input set differs: all 12 populations
from haplotype files, no well-mixed substitute.

WHAT HAD ALREADY BEEN SEEN (so this is not blind):
- All registered outputs (raw/e6_strict/): S2 = Table 1 exactly in all 12 populations, band A;
  well-mixed F at final for p2 / p4 / m3 = 66 / 73 / 796 (Table 1: 66 / 73 / 796, within 0).
- The combined review, including its post hoc numbers.
- For the three new files only: HTTP 200, sizes (69,546 / 79,356 / 1,195,104 bytes), line counts
  (p2 183, p4 210, m3 3,264, i.e. 9 header rows + 174 / 201 / 3,255 mutation rows, the same as
  the well-mixed n_mut), the first 120 bytes of p2's time row, sha256, and git blob sha1s, which
  equal tree.json's entries (241b976f, 39728b22, 5b1e5327). No state value was read.

PREDICTIONS (written before this script runs):
- Day side (Z23105291 p.2 names the haplotype state-2 file as the definition for all twelve
  populations; p.4: "match ... exactly for all twelve populations"): FB at final = 66 / 73 / 796
  for Ara+2 / Ara+4 / Ara-3, W1 = W2 = 0 in all three, so S2 matches Table 1 in all 12 populations
  from the haplotype files alone (band A, T = 5,496, N5 = 189).
- Critic side (audit-constructed; no named critic has addressed Z23105291): the registered result
  for these three rests on a stand-in, so Day's own file could differ; the critic-favourable
  outcome is any of the three FB-at-final counts differing from Table 1 (most plausibly Ara-3,
  796 of 5,496, 14.5%, the only one of the three not fixed by R4-L6 before registration).
- Audit: V0 and V1 pass for the three files; FB at final equals the well-mixed F at final in all
  three (66 / 73 / 796); W1 = W2 = 0; 12-population S2 band A; S1 total 4,474 (unchanged);
  S3 12,662 (unchanged).

MOVES: none of its own. If all three match, the registered move's scope (registration section 8)
no longer needs the stand-in clause; if any differs, the scope stays "9 of 12 from Day's file,
935 via well-mixed stand-in" and the mismatch is reported. External stays `pending` either way.
The lead rules at integration.

RESOURCES: local, one process, ~12 MB input, < 100 MB RAM, ~2 s.
  research/.venv/bin/python -I research/checks/e6_strict_posthoc.py \
    --hap-dir sources/raw/E6-github-2026-12-11 --hap3-dir sources/raw/E6-hap3-2026-12-11 \
    --out research/checks/results/raw/e6_strict_posthoc
Inputs are untrusted data: parsed as numbers only, never executed.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import platform
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, "e6_strict_count.py")
REG_MD5 = "2156b5720258d83566990f016a273e28"
SHA3 = {
    "p2_haplotype_timecourse.txt": "ef70020e4c5e73a0391840abbff6155e87590516c5206c712f7ab8bf27062975",
    "p4_haplotype_timecourse.txt": "ac18f2a1a0c0f839c388d04174a82560c7550855c20368eb2a2e413e49a65269",
    "m3_haplotype_timecourse.txt": "94279c74ecc45c2a97351f46a1e3faf915049c171a64cfdec797ea0dc15aaac4",
}
WM_REGISTERED = {"p2": 66, "p4": 73, "m3": 796}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hap-dir", required=True)
    ap.add_argument("--hap3-dir", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    log = []

    def say(s=""):
        print(s)
        log.append(s)

    assert hashlib.md5(open(REG, "rb").read()).hexdigest() == REG_MD5, "registered script changed"
    spec = importlib.util.spec_from_file_location("e6_strict_count", REG)
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)

    say("e6_strict_posthoc (POST HOC) host=%s utc=%s" % (platform.node(), datetime.now(timezone.utc).isoformat()))
    say("wrapper md5 %s; registered script md5 %s (unchanged)" % (
        hashlib.md5(open(os.path.abspath(__file__), "rb").read()).hexdigest(), REG_MD5))

    pops = r.CLADE_POPS + r.WM_POPS
    files = {p: os.path.join(a.hap_dir, "%s_haplotype_timecourse.txt" % p) for p in r.CLADE_POPS}
    files.update({p: os.path.join(a.hap3_dir, "%s_haplotype_timecourse.txt" % p) for p in r.WM_POPS})
    for p, f in files.items():
        want = SHA3.get(os.path.basename(f)) or r.SHA[os.path.basename(f)]
        assert r.sha256(f) == want, "sha256 mismatch %s" % f
    say("sha256: all 12 haplotype files match (9 registered, 3 from this fetch)")

    data = {p: r.load(files[p], 8, 8) for p in pops}
    say("V0 shape: pass")
    v1 = {p: r.v1_clade(*data[p]) for p in pops}
    say("V1 header recount: " + ", ".join("%s %s" % (p, "pass" if ok else "FAIL") for p, ok in v1.items()))

    per = {p: r.clade_counts(p, data[p][2]) for p in pops}
    say("")
    say("pop  Ara     S1   S2  Table1  diff    S3    W1    W2  T1-within  FM_final  n_mut  last_time")
    for p in r.TABLE1:
        c = per[p]
        say("%-4s %-6s %5d %5d %6d %+5d %6d %5d %5d %9d %8d %6d %9g" % (
            p, r.TABLE1[p][0], c["S1"], c["S2"], r.TABLE1[p][1], c["S2"] - r.TABLE1[p][1], c["S3"],
            c["W1"], c["W2"], r.TABLE1[p][2], c["FM_final"], c["n_mut"], data[p][0][-1]))

    score = {}
    for rd in ("S1", "S2"):
        T = sum(per[p][rd] for p in pops)
        N5 = sum(per[p][rd] for p in pops if r.TABLE1[p][4])
        dev = max(abs(T - r.STRICT_TOTAL) / r.STRICT_TOTAL, abs(N5 - r.NONMUT_TOTAL) / r.NONMUT_TOTAL)
        exact = all(per[p][rd] == r.TABLE1[p][1] for p in pops)
        score[rd] = dict(T=T, N5=N5, dev=dev, all_exact=exact, band=r.band(exact, dev))
        say("%s: T=%d (target 5496) N5=%d (target 189) dev=%.4f all-exact=%s band %s" % (
            rd, T, N5, dev, exact, score[rd]["band"]))
    for k in ("S3", "W1", "W2", "n_mut"):
        score[k] = sum(per[p][k] for p in pops)
    score["last_time_sum"] = sum(data[p][0][-1] for p in pops)
    say("S3 = %d; W1 = %d; W2 = %d (Table 1 within 7166); PASS rows = %d; sum of last times = %g" % (
        score["S3"], score["W1"], score["W2"], score["n_mut"], score["last_time_sum"]))

    say("")
    say("THE THREE FORMER STAND-INS (haplotype FB at final vs registered well-mixed F vs Table 1)")
    three = {}
    for p in r.WM_POPS:
        c = per[p]
        three[p] = dict(hap_S2=c["S2"], wm_registered=WM_REGISTERED[p], table1=r.TABLE1[p][1], W1=c["W1"], W2=c["W2"])
        say("  %s %s: haplotype %d, well-mixed %d, Table 1 %d, W1 %d, W2 %d" % (
            p, r.TABLE1[p][0], c["S2"], WM_REGISTERED[p], r.TABLE1[p][1], c["W1"], c["W2"]))
    match3 = all(v["hap_S2"] == v["table1"] for v in three.values())
    zero_w = all(v["W1"] == 0 and v["W2"] == 0 for v in three.values())
    same_as_wm = all(v["hap_S2"] == v["wm_registered"] for v in three.values())

    say("")
    say("PREDICTIONS (post hoc, from the docstring)")
    say("Day (three match Table 1, W = 0, 12-pop band A): %s" % (
        "hit" if match3 and zero_w and score["S2"]["band"] == "A" else "miss"))
    say("Critic (any of the three differs from Table 1): %s" % ("hit" if not match3 else "miss"))
    say("Audit: V1 pass for the three: %s; haplotype = well-mixed in all three: %s; W1=W2=0: %s; "
        "band A: %s; S1 4474: %s; S3 12662: %s" % (
            "hit" if all(v1[p] for p in r.WM_POPS) else "miss", "hit" if same_as_wm else "miss",
            "hit" if zero_w else "miss", "hit" if score["S2"]["band"] == "A" else "miss",
            "hit" if score["S1"]["T"] == 4474 else "miss", "hit" if score["S3"] == 12662 else "miss"))

    res = dict(V1=v1, per_pop=per, score=score, three=three, match3=match3)
    json.dump(res, open(os.path.join(a.out, "e6_strict_posthoc.json"), "w"), indent=1)
    open(os.path.join(a.out, "e6_strict_posthoc.out"), "w").write("\n".join(log) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
