#!/usr/bin/env python3
"""M-506 record (formula, settled by arithmetic): s_min = 2 K_new ln(2 Ne) / T, its waiting-time caveat, and the
F8b reachability bound that stopped the planned simulation.

Object: docs/research/math/objects.yaml M-506 (used_by E2). Source: Day, "Strong Selection and the Improbability of
Punctuated Equilibrium", Zenodo 23034852 (2026-09-29), sec. 2.1 and sec. 3; held text
sources/raw/day/zenodo-23034852.txt (sha256 pinned below; gitignored, so where it is absent the quotes are reported
unchecked on stdout and the arithmetic still runs). The claim file E2 holds the four Statement quotes.

What this record asserts (closed forms, stdlib only):
1. The paper's arithmetic: ln(2 Ne) = 6.91 and s_min = 13.8 K/T at Ne = 500; the Table 1b and scenario values as
   claim file E2 recomputes them; sweep times (2/s) ln(2 Ne).
2. The F8b reachability bound (registered script research/checks/f8b_m506_reachability.py, commit 836ab5c; output
   research/checks/results/raw/f8b_m506_reachability.out, commit d76be26): the same formulas re-implemented here,
   the registered maximum (3.64e-05 at s < 0.01, K_new >= 10) and the context row (0.00566 at s = 0.1, T = 5,000)
   asserted against the committed output lines, and the bound's monotonicity in s, mu_b, T and K, so the grid maximum
   is the maximum over the claim's ranges up to the s -> 0.01 edge (8.23e-05 at s = 0.01, also printed).
3. Post hoc (R4-F8b.md, labelled there): Day's waiting time 1/(2 Ne mu_b) counts arising copies, not copies that
   escape loss; the wait for a copy that fixes is 1/(2 Ne mu_b u), longer by 1/u (about 1/(2s)): 50.5x at s = 0.01.
   The correction lengthens the wait, the direction Day's own text draws from it ("making the real s_min higher").
4. Post hoc: the same bound at Scenario 1's own inputs (K_new = 2, Ne = 200, T = 25,000, s = 0.001 = its s_min).

Run: research/.venv/bin/python -I docs/research/math/records/M-506.py [--write]
Without --write it checks that M-506.json is current; --write saves it.
"""
import hashlib, json, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-12-10"
E2 = "docs/research/claims/E2-strong-selection-zones.md"
MAN = "docs/research/math/compute-manifest.md"
SCRIPT = "research/checks/f8b_m506_reachability.py"
OUT = "research/checks/results/raw/f8b_m506_reachability.out"
GAMMA = 0.5772156649015329


def held(rel, quote):
    """The quote, checked verbatim (whitespace-normalised) against a committed file."""
    norm = lambda s: " ".join(s.split())
    assert norm(quote) in norm((ROOT / rel).read_text(encoding="utf-8")), (rel, quote[:60])
    return quote


RAW_DONE, RAW_SKIPPED = [], []


def raw_root():
    """sources/raw of this checkout, or of the main checkout when this is a git worktree (raw is gitignored)."""
    if (ROOT / "sources/raw").is_dir():
        return ROOT / "sources/raw"
    g = ROOT / ".git"
    if g.is_file() and g.read_text().startswith("gitdir:"):
        main = pathlib.Path(g.read_text().split(":", 1)[1].strip()).parents[2] / "sources/raw"
        if main.is_dir():
            return main
    return None


def held_raw(rel, sha, quote):
    """The quote, checked verbatim (whitespace-normalised) against a held full text under sources/raw (sha256 pinned)."""
    root = raw_root()
    f = root / rel if root else None
    if f is None or not f.exists():
        RAW_SKIPPED.append(quote[:40])
        return quote
    b = f.read_bytes()
    assert hashlib.sha256(b).hexdigest() == sha, (rel, "sha256 differs from the pinned held text")
    norm = lambda s: " ".join(s.split())
    assert norm(quote) in norm(b.decode("utf-8")), (rel, quote[:60])
    RAW_DONE.append(quote[:40])
    return quote


def near(x, target, tol):
    assert abs(x - target) <= tol, (x, target, tol)
    return x


def g4(x):
    return float(f"{x:.4g}")


def finish(rec):
    rec = {"id": HERE.stem, "date": DATE, "script": f"docs/research/math/records/{HERE.name}",
           "script_sha256": hashlib.sha256(HERE.read_bytes()).hexdigest(), **rec}
    out = json.dumps(rec, indent=2, ensure_ascii=False) + "\n"
    js = HERE.with_suffix(".json")
    if "--write" in sys.argv:
        js.write_text(out, encoding="utf-8")
    elif js.exists():
        assert js.read_text(encoding="utf-8") == out, f"{js.name} is stale; rerun with --write"
    print(f"{HERE.stem}: all asserts pass; raw quotes checked {len(RAW_DONE)}, unchecked (raw text absent) {len(RAW_SKIPPED)}")


# ---- inputs: Day's text --------------------------------------------------------------------------
Z, ZSHA = "day/zenodo-23034852.txt", "94cc90f4000e84d6747712d02d89ffddb4a213a24df267cc4bd762a54d226dee"
Q_SMIN = held(E2, "s_min = 2K × ln(2N_e) / T")                                              # E2 q2, sec. 2.1
held_raw(Z, ZSHA, Q_SMIN)
Q_FLOOR = ("This is a floor, not a ceiling. It assumes perfect efficiency — no clonal interference, no deleterious "
           "hitchhiking, no competition between simultaneously segregating alleles.")
held(E2, Q_FLOOR); held_raw(Z, ZSHA, Q_FLOOR)                                                # E2 q3, sec. 2.1
Q_SWEEP = held_raw(Z, ZSHA, "each beneficial allele requires approximately (2/s) × ln(2N_e) generations to sweep "
                            "from initial appearance to fixation.")
Q_138 = held_raw(Z, ZSHA, "At N_e = 500, ln(2N_e) = 6.91, so s_min ≈ 13.8 × K/T.")
Q_WAIT = held_raw(Z, ZSHA, "The expected waiting time for a beneficial mutation at a specific locus in a population "
                           "of N_e is approximately 1/(2N_e × μ_b) generations, where μ_b is the beneficial mutation "
                           "rate per locus per generation.")
Q_W8 = held_raw(Z, ZSHA, "At N_e = 500 and μ_b = 10⁻⁸ (a typical per-locus rate), the waiting time is approximately "
                         "100,000 generations — longer than the entire punctuation window.")
Q_W6 = held_raw(Z, ZSHA, "Even at a generously high μ_b = 10⁻⁶, the waiting time is 1,000 generations, consuming a "
                         "significant fraction of the available time.")
Q_SUM = held_raw(Z, ZSHA, "The actual time required is sweep time plus waiting time for each of K_new mutations, "
                          "making the real s_min higher than the formula reports.")
Q_T1B = held_raw(Z, ZSHA, "Table 1b. Sensitivity of s_min to standing variation and parallelism, at T = 5,000, N_e = 500.")
Q_SC1 = held_raw(Z, ZSHA, "K_total = 20, F_sv = 0.5, P = 5, K_new = 2.")
Q_SC1T = held_raw(Z, ZSHA, "With T = 25,000 generations (50,000-year window, 2-year generation time) and N_e = 200: "
                           "s_min = 0.001 — well inside the SAFE zone.")
R2 = held(E2, "K = 5, 12, 21, 27, 28, 6 at T = 5,000 give 0.0138, 0.0332, 0.0580, 0.0747, 0.0774, 0.0166; the paper's "
              "0.014, 0.033, 0.058, 0.074, 0.077, 0.017 (holds).")
B04 = held(E2, "N = 500, s = 0.01: simulation 698 against 1,382")
# the registered bound's committed output lines (the record asserts against them, not against memory)
L_MAX = held(OUT, "# max bound-A P(all K_new done by T) at s < 0.01, K_new >= 10: 3.64e-05 at (Ne, T, mu_b, s, K) = "
                  "(500, 25000, 1e-06, 0.009, 10)")
L_REACH = held(OUT, "# critic band reachable (threshold 0.05): False")
L_PRED = held(OUT, "# prediction (max < 1e-3): hit")
L_CTX = held(OUT, "500 5000 1e-06 0.1 0.18127 118 0.596 0.5873 10 5.96 0.00566 0.00488")
L_EDGE = held(OUT, "500 25000 1e-06 0.01 0.01980 715 0.3904 0.3818 10 3.9 8.23e-05 6.58e-05")
REG = held(SCRIPT, "bound A gives P(all complete) >= 0.05")
held(MAN, "the lead re-ran it and the output matched exactly")


# ---- 1. the paper's arithmetic --------------------------------------------------------------------
def s_min(k, ne, t):
    return 2 * k * math.log(2 * ne) / t


def t_sweep(ne, s):
    return (2 / s) * math.log(2 * ne)


near(math.log(1000), 6.91, 0.005)
near(2 * math.log(1000), 13.8, 0.05)
paper_t1b = {5: 0.014, 12: 0.033, 21: 0.058, 27: 0.074, 28: 0.077, 6: 0.017}
ours_t1b = {k: round(s_min(k, 500, 5000), 4) for k in paper_t1b}
assert ours_t1b == {5: 0.0138, 12: 0.0332, 21: 0.058, 27: 0.0746, 28: 0.0774, 6: 0.0166}, ours_t1b
# E2's R2 recompute prints 0.0747 for K = 27 (13.8155 x 27 / 5000 = 0.07460); the paper's 0.074 matches 0.0746
assert all(abs(ours_t1b[k] - v) <= 0.00065 for k, v in paper_t1b.items())   # all within rounding
near(s_min(2, 200, 25000), 0.001, 0.00005)                          # Scenario 1: 0.00096
near(s_min(28, 500, 3333), 0.116, 0.0005)                           # Scenario 3
sweeps = {s: round(t_sweep(500, s)) for s in (0.01, 0.05, 0.1, 0.009)}
assert sweeps == {0.01: 1382, 0.05: 276, 0.1: 138, 0.009: 1535}
k10 = s_min(10, 500, 5000)
near(k10, 0.0276, 0.0001)                                           # K_new = 10 at Table 1b: above 0.01 (DANGER)


# ---- 2. the registered reachability bound, re-implemented ------------------------------------------
def u_fix(ne, s):
    return -math.expm1(-2 * s) / -math.expm1(-4 * ne * s)


def t_cond(ne, s):
    return (2 / s) * (math.log(4 * ne * s) + GAMMA)


def p_locus(ne, mu, s, T, use_tc):
    window = T - (t_cond(ne, s) if use_tc else 0.0)
    return 0.0 if window <= 0 else -math.expm1(-2 * ne * mu * u_fix(ne, s) * window)


NES, TS, MUS, SS, KS = [500, 200], [5000, 3333, 25000], [1e-8, 1e-7, 1e-6], [0.005, 0.009, 0.01, 0.05, 0.1], [10, 30]
grid = {(ne, T, mu, s, K): p_locus(ne, mu, s, T, False) ** K
        for ne in NES for T in TS for mu in MUS for s in SS for K in KS}
crit = {k: v for k, v in grid.items() if k[3] < 0.01}
arg = max(crit, key=crit.get)
assert arg == (500, 25000, 1e-6, 0.009, 10)
assert f"{crit[arg]:.3g}" == "3.64e-05" and crit[arg] < 1e-3 < 0.05      # registered max, prediction, threshold
assert f"{grid[(500, 5000, 1e-6, 0.1, 10)]:.3g}" == "0.00566"            # context row (s = 0.1, T = 5,000)
assert f"{grid[(500, 25000, 1e-6, 0.01, 10)]:.3g}" == "8.23e-05"          # the s -> 0.01 edge, still < 1e-3
# monotone: up in s, mu_b, T; down in K. So K = 10, mu_b = 1e-6, T = 25,000 and the s = 0.01 edge bound the band.
fine = [0.001 * i for i in range(1, 101)]
for ne in NES:
    for mu in MUS:
        ps = [p_locus(ne, mu, s, 25000, False) for s in fine]
        assert all(a < b for a, b in zip(ps, ps[1:]))
        assert p_locus(ne, mu, 0.009, 5000, False) < p_locus(ne, mu, 0.009, 25000, False)
    assert p_locus(ne, 1e-7, 0.009, 25000, False) < p_locus(ne, 1e-6, 0.009, 25000, False)
sup_band = p_locus(500, 1e-6, 0.01, 25000, False) ** 10               # sup over s < 0.01, K >= 10, claim's ranges
assert sup_band < 1e-3
# a 20-replicate run at the threshold would see a completion with probability 1 - 0.95^20
near(1 - 0.95 ** 20, 0.642, 0.001)
# stochastic vs deterministic sweep time at Ne = 500, s = 0.01 (B0.4 link; the bound's t_c)
near(t_cond(500, 0.01), 715, 0.5)
near(t_sweep(500, 0.01) / t_cond(500, 0.01), 1.93, 0.01)
# where the critic band could be met at all: only above s = 0.01 and only at T = 25,000 with mu_b = 1e-6
over = sorted(k for k, v in grid.items() if v >= 0.05)
assert set(over) == {(500, 25000, 1e-6, 0.05, 10), (500, 25000, 1e-6, 0.05, 30), (500, 25000, 1e-6, 0.1, 10),
                     (500, 25000, 1e-6, 0.1, 30), (200, 25000, 1e-6, 0.1, 10)}, over

# ---- 3. post hoc: Day's waiting time, arising vs fixing copies --------------------------------------
w_day = {mu: 1 / (2 * 500 * mu) for mu in (1e-8, 1e-6)}
near(w_day[1e-8], 100_000, 1e-6); near(w_day[1e-6], 1_000, 1e-9)    # Day's arithmetic holds as stated
w_fix = {s: 1 / (2 * 500 * 1e-6 * u_fix(500, s)) for s in (0.005, 0.009, 0.01, 0.05, 0.1)}
ratio = {s: w_fix[s] / w_day[1e-6] for s in w_fix}
near(w_fix[0.01], 50_500, 50)
near(ratio[0.01], 50.5, 0.1)
near(ratio[0.1], 5.52, 0.01)
for s in w_fix:                                                     # ratio = 1/u, about 1/(2s), within 11% here
    assert abs(ratio[s] * 2 * s - 1) < 0.11
    assert w_fix[s] > 5000 or s == 0.1                              # exceeds T = 5,000 for every s < 0.1
near(w_fix[0.1], 5517, 1)
w_fix_typ = 1 / (2 * 500 * 1e-8 * u_fix(500, 0.01))
near(w_fix_typ, 5.05e6, 1e4)                                        # typical mu_b: about 5 million generations

# ---- 4. post hoc: Scenario 1 at its own inputs (K_new = 2, Ne = 200, T = 25,000, s = s_min = 0.001) ---
sc1 = {mu: p_locus(200, mu, 0.001, 25000, False) ** 2 for mu in (1e-8, 1e-6)}
assert sc1[1e-6] < 0.0015 and sc1[1e-8] < 2e-7

finish({
    "object": "M-506",
    "inputs": [
        {"name": "Ne", "value": [500, 200], "cite": "Z23034852 Table 1b (500); Scenario 1 (200)"},
        {"name": "T (generations)", "value": [5000, 3333, 25000], "cite": "Table 1b; Scenario 3; Scenario 1"},
        {"name": "mu_b per locus per generation", "value": [1e-8, 1e-6], "cite": "Z23034852 sec. 2.1 ('typical', 'generously high')"},
        {"name": "K_new", "value": [10, 30], "cite": "compute-manifest.md sec. 7 band"},
        {"name": "registered threshold", "value": 0.05, "cite": f"{SCRIPT} docstring (836ab5c)"},
    ],
    "values": {
        "ln_2Ne_500": round(math.log(1000), 4), "s_min_coefficient_Ne500": round(2 * math.log(1000), 4),
        "s_min_table1b": {str(k): v for k, v in ours_t1b.items()}, "s_min_K10_T5000": round(k10, 4),
        "sweep_time_Ne500": {str(k): v for k, v in sweeps.items()},
        "bound_max_s_lt_0.01": g4(crit[arg]), "bound_argmax": list(arg),
        "bound_s_0.01_edge": g4(grid[(500, 25000, 1e-6, 0.01, 10)]),
        "bound_s_0.1_T5000_K10": g4(grid[(500, 5000, 1e-6, 0.1, 10)]),
        "cells_at_or_over_0.05": [list(k) for k in sorted(over)],
        "critic_band_reachable": False,
    },
    "post_hoc": {
        "day_wait_generations": {"1e-08": 100000, "1e-06": 1000},
        "wait_for_fixing_copy_mu_1e-6_Ne500": {str(s): round(w) for s, w in w_fix.items()},
        "ratio_fixing_over_day": {str(s): round(r, 2) for s, r in ratio.items()},
        "wait_for_fixing_copy_mu_1e-8_s_0.01": g4(w_fix_typ),
        "scenario1_P_both_done_by_T": {"1e-08": g4(sc1[1e-8]), "1e-06": g4(sc1[1e-6])},
    },
    "positions": {
        "day": {"reading": "s_min is a floor; waiting time makes the real s_min higher",
                "holds": "inside E2's own ranges (new mutations only, Ne 200-500, mu_b <= 1e-6) no s < 0.01 completes "
                         "K_new >= 10 sweeps by T with probability above 8.23e-05, even with sweep time set to zero"},
        "critic": {"reading": "parallel loci and the B0.4 factor lower the required s",
                   "holds": "parallelism is granted in full and sweep time is ignored, and it is still not reached, so "
                            "the binding term is mutation supply set by E2's inputs (Ne, mu_b, new mutations only), not "
                            "the s zones: even s = 0.1 completes K_new = 10 by T = 5,000 with probability 0.00566"},
    },
    "notes": "The paper's s_min arithmetic holds. The bound is analytic (Poisson supply 2 Ne mu_b, Kimura u, independent "
             "loci) and generous to the critic side; a simulation inside E2's ranges could not reach the critic band, "
             "so none was registered (ST-05). Day's 1/(2 Ne mu_b) is the wait for an arising copy; the wait for a "
             "copy that fixes is longer by 1/u (50.5x at s = 0.01), which lengthens the wait in the direction Day "
             "draws (post hoc; slip, not a verdict move; R4-F8b.md).",
    "check": "research/checks/results/R4-F8b.md",
})
