#!/usr/bin/env python3
"""M-801 record (derivation): Haldane's cost budget, 30 N deaths per substitution at 10% selective mortality.

Object: docs/research/math/objects.yaml M-801 (formula, derivation). Cost per substitution C = 30 N selective deaths
(diploid, single new copy), sustainable selective mortality 0.10 N per generation, so the minimum interval is
C / (0.10 N) = 30 / 0.10 = 300 generations per beneficial substitution. N cancels, so the same 300 results with N_e
(Nesslig20, H6). The 300 is held only as Nunney 2003 reports it (Abstract, H2 q2); Haldane 1957 is not retrieved and
is not treated as held. Day (Z18168236, Q47 = H q1), Nesslig20 (H6 q2) and Hossjer (H5 q1) restate the budget; the
limit bounds selected substitutions (H4 q2, H6 q3 = PS-04). The D = 30 input is Haldane's; one new copy at N = 1e4
gives D = 2 ln(2N) = 19.8 (R4 P1, claim file H). Closed forms only (stdlib).

Reproduce (D-45 F2, 2026-12-10): the record asserts Nunney 2003's own equations and numbers, each quote checked
verbatim by held_raw() against the held full text (sources/raw/sources/txt/Nunney2003.txt, sha256 pinned; gitignored,
so where it is absent the quotes are reported unchecked on stdout and the arithmetic still runs): Eq. 1
C1 = -2 ln(p0), Eq. 2 C = n C1, the 30N -> 300N -> 300 generations chain (p.186), M = 2Ku with the Abstract and
Discussion examples, and Table 1 (single-locus cost C0 + C1; "about 70" at M = 0.25). Haldane 1957 stays not held.

Run: research/.venv/bin/python -I docs/research/math/records/M-801.py [--write]
Without --write it checks that M-801.json is current; --write saves it.
"""
import hashlib, json, math, pathlib, sys
from fractions import Fraction as Fr

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-11-26"
CL = "docs/research/claims/"
H = CL + "H-haldane-limit.md"
H2 = CL + "H2-nunney-2003.md"
H4 = CL + "H4-worden-speed-limit.md"
H5 = CL + "H5-hossjer-cost-step.md"
H6 = CL + "H6-nesslig20-cost-vs-drift.md"
QD = "docs/research/sources/quotes-day.md"
QL = "docs/research/sources/quotes-literature.md"
QC = "docs/research/sources/quotes-critics.md"
PY = "docs/research/parameters.yaml"


def held(rel, quote):
    """The quote, checked verbatim (whitespace-normalised) against a held file."""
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
    """The quote, checked verbatim (whitespace-normalised) against a held full text under sources/raw (sha256 pinned).
    Raw absent (another machine): the quote is counted unchecked on stdout; nothing machine-dependent enters the json."""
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


def means(row):
    """Table row 'a ± se b ± se ...' -> [a, b, ...]."""
    parts = row.split(" ± ")
    return [float(parts[0])] + [float(p.split()[1]) for p in parts[1:-1]]


def g6(x):
    return float(f"{x:.6g}")


def near(x, target, tol):
    assert abs(x - target) <= tol, (x, target, tol)
    return x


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


# ---- inputs ---------------------------------------------------------------------------------------
NUNNEY = ("Based on mutation-selection balance and 10% selective mortality, he suggested that the limit to adaptive "
          "evolution was about one allelic substitution per 300 generations.")
held(H2, NUNNEY); held(QL, NUNNEY); held(H, NUNNEY)                 # H2 q2 (Nunney 2003 Abstract); H primary-lit table
NOT_HELD = held(QL, "**Haldane 1957**: not retrieved. The \"about one allelic substitution per 300 generations\" figure "
                    "is confirmed only as reported in Nunney 2003 (quoted above).")
PARAM = held(PY, "gens_per_substitution: {value: 300"); held(PY, "source: Haldane1957"); held(PY, "verified: \"via Nunney2003\"")
Q47 = ("Haldane calculated that mammals could fix no more than approximately one beneficial substitution per 300 "
       "generations, based on the reproductive cost each substitution imposes on a population.")
held(H, Q47); held(QD, Q47)                                          # H q1 = Q47 (Z18168236 Abstract)
FORM = held(H, "Haldane: cost per substitution C = 30 N selective deaths (diploid, single new copy); sustainable "
               "selective mortality m = 0.10 N per generation; minimum interval = C/(m N) = 30/0.10 = 300 generations.")
H4Q2 = held(H4, "Haldane’s limit isn’t about purging bad mutations, it is about the cost of substituting good ones. Each "
                "beneficial fixation still requires selective deaths to drive it to fixation.")          # H4 q2 (Day)
H5Q1 = held(H5, "there is a reproductive cost of having many fixations going on in parallel.")          # H5 q1 (Hossjer)
H6Q1 = held(H6, "noted that selection has a limit, since it imposes a reproductive cost.")              # H6 q1
H6Q2 = held(H6, "Haldane argued that a reasonable 10% of the population can be culled per generation.") # H6 q2
PS04 = ("Haldane’s reproductive cost limit does not apply to drift, but can it account for most of the genomic "
        "differences between humans and chimps?")
held(H6, PS04); held(QC, PS04)                                       # H6 q3 = PS-04
H6F = held(H6, "30 N_e/(0.1 N_e) = 30/0.1 = 300 generations per beneficial mutation.")
SCOPE = held(H, "Scope: the quantity bounded is adaptive (selected) substitutions.")
P1 = held(H, "one new copy at N_e = 1e4 gives D = 2 ln(2e4) = 19.8")
COST_D, M_FRAC = 30, Fr(1, 10)
assert "C = 30 N" in FORM and "0.10 N" in FORM and "10% selective mortality" in NUNNEY

# ---- the budget -------------------------------------------------------------------------------------
interval = COST_D / M_FRAC
assert interval == 300                                              # 30 / 0.10 = 300 (exact)
assert "per 300 generations" in NUNNEY and "per 300 generations" in Q47
for n in (1_000, 10_000, 3_300, 10**8):                             # N (or N_e) cancels: C / (m N)
    assert (COST_D * n) / (M_FRAC * n) == 300
rate = 1 / interval
near(float(rate), 0.003333, 5e-7)                                   # 1/300 substitutions per generation
d_new = 2 * math.log(2 * 10_000)                                    # Haldane D for one new copy, N = 1e4
near(d_new, 19.8, 0.05)
near(d_new / M_FRAC, 198, 0.5)                                      # about 200 generations: same order as 300
assert COST_D / d_new > 1                                           # D = 30 is the conservative (slower) input

# ---- reproduce: Nunney 2003's own equations and Table 1 (D-45 F2) ----------------------------------
NUN, NUN_SHA = "sources/txt/Nunney2003.txt", "dafb59aa3cb39b82a2c2a1be6ddcf3d1250422c637f39850ea91a8c06c419814"
held_raw(NUN, NUN_SHA, NUNNEY)                                        # Abstract, p.185
R_EQ1 = held_raw(NUN, NUN_SHA, "C1 = –2ln(p0)")                       # Eq. 1, p.186
R_EQ1D = held_raw(NUN, NUN_SHA, "for an autosomal diploid locus with additive allelic effects, where the cost for a "
                                "single locus (C1) is measured as the number of genetic deaths in units of N, the population size.")
R_EQ2 = held_raw(NUN, NUN_SHA, "C = –2n ¥ ln(pn) = nC1")              # Eq. 2, p.186 ("¥" is the extracted times sign)
R_30N = held_raw(NUN, NUN_SHA, "From Eq. 1, Haldane (1957) estimated that a typical allelic substitution required about "
                               "30N genetic deaths. However, he believed that, in general, only about 10% of the overall "
                               "mortality would be related to genotype, leading to a total mortality of 300N per substitution.")
R_300 = held_raw(NUN, NUN_SHA, "Using Haldaneʼs (1957) approximation that the cost of substituting one allele for another "
                               "was about 300N deaths, then the maximum rate of evolution was one substitution per 300 "
                               "generations, since no more than N deaths could occur per generation.")
R_M = held_raw(NUN, NUN_SHA, "number of beneficial mutations per generation (approximated by M = 2Ku)")
R_M50K = held_raw(NUN, NUN_SHA, "for u ≈ 5 ¥ 10–6 the carrying capacity of the population must be 50 000 for M = 1/2.")
R_M10K = held_raw(NUN, NUN_SHA, "For example, a population of K = 10 000, with a per-locus mutation rate of 5 ¥ 10–6 per "
                                "gamete, has a value of M = 0.1. This relatively large population will become extinct if "
                                "the environmental change requires allelic substitution faster than about every 300 "
                                "generations, i.e. at the rate suggested by Haldane (1957).")
R_HALF = held_raw(NUN, NUN_SHA, "For M > 1/2, the cost of natural selection is substantially less than Haldaneʼs estimate; "
                                "however, when M < 1/2, the cost (and particularly the fixed cost) increases in an "
                                "accelerating fashion as M is lowered.")
T1 = {("C0", 5000): held_raw(NUN, NUN_SHA, "429.0 ± 20.6 150.2 ± 4.3 43.6 ± 9.2 4.8 ± 2.3 3.7 ± 1.0"),   # Table 1 p.190
      ("C0", 500): held_raw(NUN, NUN_SHA, "400.6 ± 39.4 167.6 ± 8.7 55.8 ± 7.1 9.6 ± 2.4 3.4 ± 0.7"),
      ("C1", 5000): held_raw(NUN, NUN_SHA, "68.6 ± 4.9 44.4 ± 1.0 25.8 ± 2.2 11.8 ± 0.5 4.5 ± 0.2"),
      ("C1", 500): held_raw(NUN, NUN_SHA, "72.9 ± 9.4 40.9 ± 2.1 18.7 ± 1.7 8.4 ± 0.6 2.4 ± 0.2")}
R_T1H = held_raw(NUN, NUN_SHA, "Table 1. The dependence of the two components of the cost of substitution, the fixed cost "
                               "and per-locus cost, on the number of new mutations per generation, M (= 2Ku)")
R_70 = held_raw(NUN, NUN_SHA, "using the example of M = 0.25, beneficial mutations are appearing continuously through time, "
                              "on average, one every four generations, and yet the cost of selection is about 70 generations (Table 1).")
R_FAST = held_raw(NUN, NUN_SHA, "These limits are much lower than Haldaneʼs (1957) suggested rate of 1 substitution every "
                                "300 generations (see Fig. 1).")
R_M10 = held_raw(NUN, NUN_SHA, "a simulated population with M = 10 can tolerate environmental change that requires allelic "
                               "substitution at 7 loci (determining 7 independent traits) every 40 generations.")

# Eq. 1: the initial frequency Haldane's 30 implies, and the N at which one new copy (p0 = 1/2N) would give 30
p0_30 = math.exp(-30 / 2)
near(p0_30, 3.059e-7, 1e-10)
assert abs(-2 * math.log(p0_30) - 30) < 1e-12
n_single = 1 / (2 * p0_30)
near(n_single, 1.6345e6, 1e3)
assert -2 * math.log(1 / (2 * 10_000)) == d_new                      # Eq. 1 at one copy, N = 1e4: 19.8 (as above)
# 30N genetic deaths at 10% of mortality -> 300N total deaths; at most N deaths per generation -> 300 generations
total_deaths_per_N = Fr(30) / M_FRAC
assert total_deaths_per_N == 300 == interval
assert all(n * total_deaths_per_N == 300 * n for n in range(1, 8))  # Eq. 2: additive, n loci cost n x 300
# M = 2Ku: the Abstract and Discussion examples
assert math.isclose(2 * 50_000 * 5e-6, 0.5) and math.isclose(2 * 10_000 * 5e-6, 0.1) and math.isclose(2 * 1e5 * 5e-6, 1.0)
# Table 1: fixed cost C0 and per-locus cost C1 (generations) at M = 0.05, 0.1, 0.25, 1.0, 10.0; K = 5000 and 500, R = 10
TM = (0.05, 0.1, 0.25, 1.0, 10.0)
C0 = {K: means(T1[("C0", K)]) for K in (5000, 500)}
C1 = {K: means(T1[("C1", K)]) for K in (5000, 500)}
assert C0[5000] == [429.0, 150.2, 43.6, 4.8, 3.7] and C1[5000] == [68.6, 44.4, 25.8, 11.8, 4.5]
single = {K: {m: round(C0[K][i] + C1[K][i], 1) for i, m in enumerate(TM)} for K in (5000, 500)}
assert single[5000] == {0.05: 497.6, 0.1: 194.6, 0.25: 69.4, 1.0: 16.6, 10.0: 8.2}
assert single[500] == {0.05: 473.5, 0.1: 208.5, 0.25: 74.5, 1.0: 18.0, 10.0: 5.8}
near(single[5000][0.25], 70, 1)                                     # "about 70 generations (Table 1)": 69.4
assert all(single[K][m] < 300 for K in (5000, 500) for m in (0.1, 0.25, 1.0, 10.0))   # below 300 for M >= 0.1
assert all(single[K][0.05] > 300 for K in (5000, 500))              # above 300 at M = 0.05
seven_m10 = C0[5000][4] + 7 * C1[5000][4]
near(seven_m10, 35.2, 0.05)                                         # 7 loci, M = 10: 35.2 ("every 40 generations")
assert seven_m10 < 40 < 7 * 300                                     # Haldane's Eq. 2 would give 2,100 for 7 loci

finish({
    "object": "M-801",
    "inputs": [
        {"name": "cost per substitution D (x N)", "value": COST_D, "cite": "claim file H formal statement (Haldane via Nunney 2003)"},
        {"name": "selective mortality budget", "value": 0.10, "cite": "Nunney 2003 Abstract (H2 q2); H6 q2"},
        {"name": "printed interval", "value": 300, "cite": "Nunney 2003 Abstract (H2 q2); Q47 = H q1; parameters haldane.gens_per_substitution"},
    ],
    "values": {
        "interval_generations": float(interval), "rate_per_generation": round(float(rate), 6),
        "N_cancels": True, "D_new_copy_N_1e4": round(d_new, 2), "interval_at_D_new_copy": round(d_new / float(M_FRAC), 1),
    },
    "positions": {
        "day": {"reading": "10% selective mortality is a total budget, about 1 beneficial substitution per 300 generations for mammals",
                "holds": "30/0.10 = 300 exactly; N cancels; the figure matches Nunney's report of Haldane"},
        "critic": {"reading": "the arithmetic is accepted; it bounds selected substitutions only, under hard selection, not drift",
                   "holds": "the budget is stated in deaths per beneficial substitution, so neutral fixations pay none (PS-04); hard/soft is M-803"},
    },
    "notes": "300 = 30/0.10 holds exactly and is independent of N, so Nesslig20's N_e notation changes nothing. The 300 "
             "is verified only as Nunney 2003 reports Haldane; Haldane 1957 is not retrieved, so the D = 30 and 10% "
             "inputs are Haldane's as relayed. D = 30 is above the new-copy value 2 ln(2N) = 19.8 at N = 1e4 (about "
             "200 generations at 10%), so 300 is the slower end of Haldane's own accounting. Whether the budget binds "
             "(hard vs soft selection, M = 2Ku) is M-803, not this record.",
    "reproduces": {
        "paper": "Nunney2003 (sources/raw/sources/txt/Nunney2003.txt, sha256 dafb59aa...c419814)",
        "Eq1": {"locator": "Nunney 2003 p.186, Eq. 1: C1 = -2 ln(p0), genetic deaths in units of N (diploid, additive)",
                "p0_for_C1_30": g6(p0_30), "N_where_one_new_copy_gives_30": g6(n_single), "C1_one_copy_N_1e4": round(d_new, 2)},
        "Eq2": {"locator": "p.186, Eq. 2: C = n C1", "haldane_generations_n_loci": "300 n"},
        "chain": {"locator": "p.186: 'about 30N genetic deaths' ... 'total mortality of 300N' ... 'one substitution per 300 generations'",
                  "genetic_deaths_per_N": 30, "total_deaths_per_N": 300, "deaths_per_generation_max_per_N": 1, "generations": 300},
        "M_eq_2Ku": {"locator": "Abstract p.185; Discussion pp.192-193", "K_50000_u_5e-6": 0.5, "K_10000_u_5e-6": 0.1,
                     "K_1e5_u_5e-6": 1.0, "K_10000_extinct_if_faster_than_generations": 300},
        "table1_single_locus_C0_plus_C1": {"locator": "Table 1 p.190 (K = 5000, 500; R = 10); 'about 70' p.192",
                                           "K5000": {str(k): v for k, v in single[5000].items()},
                                           "K500": {str(k): v for k, v in single[500].items()},
                                           "seven_loci_M10_K5000": round(seven_m10, 1)},
    },
    "reproduce_notes": "Nunney's chain reproduces exactly: 30N genetic deaths at 10% of mortality = 300N total deaths, at "
                       "most N deaths per generation, so 300 generations. Eq. 1 puts Haldane's 30 at p0 = e^-15 = 3.06e-7, "
                       "which Nunney attributes to mutation-selection balance; one new copy (p0 = 1/2N) gives 30 only at "
                       "N = 1.63e6, so 'single new copy' in the object statement is the map's wording, not Nunney's. "
                       "Nunney's simulations (density-dependent, K = 500-5000, R = 10) give single-locus costs of 5.8-208.5 "
                       "generations for M >= 0.1, below Haldane's 300 (critic side: the budget is not fixed at 10%), and "
                       "474-498 at M = 0.05, above it (Day side: small or low-mutation populations do worse than Haldane). "
                       "The Discussion puts K = 1e4, u = 5e-6 (M = 0.1) at 'about every 300 generations', higher than the "
                       "Table 1 M = 0.1 rows (195-209, K = 5000/500); it is not a Table 1 row (its paragraph cites Fig. 3, "
                       "which is not read here).",
})
