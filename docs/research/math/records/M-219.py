#!/usr/bin/env python3
"""M-219 record: pairwise human-chimp divergence D = 2 mu T + theta_anc, theta = 4 Ne mu per site.

Object: docs/research/math/objects.yaml M-219 (formula, derivation). The record recomputes Day's
ancestral term 4 x 1e4 x 1.2e-8 x 3e9 = 1.44M and "0.35% of 410M" (B6a), sets it against the empty-pipe
removal in IR's own table (1.2M per lineage, 2.4M only for two lineages) and checks "less than half"
and "the net adjustment still reduces the expected count". It then computes D under the critic reading
(2 mu T + theta_anc, B4a) for the Ne values in play against CSAC's 1.23% total and 1.06% fixed, and the
2019 15M + 15M against CSAC's fixed share (Camestros, B6b). Inputs carry their quote id, claim file or
parameters.yaml key; held() checks each quote verbatim.

Reproduce (D-45 F2, 2026-12-10): the record asserts the papers' own equations and numbers, each quote checked
verbatim by held_raw() against the held full text (sha256 pinned; sources/raw is gitignored, so where it is absent the
quotes are reported unchecked on stdout and the arithmetic still runs). Maths paper Hobolth 2007 (PLoS Genet 3:e7):
ancestral coalescence time with mean theta_HC = 2 N_HC mu per lineage, so the pairwise ancestral term is 2 theta_HC =
4 N mu (the object's theta); its N_HC = 65,000 +- 30,000 and the "2-10 times N_H = 10,000" range set against Day's 1e4.
Experiment paper CSAC 2005: divergence time = t1 + t2 (t1 6-7 My, t2 1-2 My), so the ancestral share of pairwise
divergence is t2/(t1 + t2) = 0.125-0.25 (independent of mu and generation time); 1.23% total, polymorphism 14-22%,
fixed 1.06% or less; about 35 million substitution events on about 2.4 Gb of high-quality sequence.

Run: research/.venv/bin/python -I docs/research/math/records/M-219.py [--write]
Without --write it checks that M-219.json is current; --write saves it.
"""
import hashlib, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-12-10"
CL = "docs/research/claims/"
QD = "docs/research/sources/quotes-day.md"
QL = "docs/research/sources/quotes-literature.md"
PY = "docs/research/parameters.yaml"
B6A = CL + "B6a-day-ancestral-polymorphism-rounding-error.md"
B4A = CL + "B4a-two-lineage-divergence-with-ils.md"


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


def held_raw(rel, sha, quote, xml=False):
    """The quote, checked verbatim (whitespace-normalised; xml: tags read as spaces) against a held full text under
    sources/raw (sha256 pinned). Raw absent (another machine): the quote is counted unchecked on stdout; nothing
    machine-dependent enters the json."""
    root = raw_root()
    f = root / rel if root else None
    if f is None or not f.exists():
        RAW_SKIPPED.append(quote[:40])
        return quote
    b = f.read_bytes()
    assert hashlib.sha256(b).hexdigest() == sha, (rel, "sha256 differs from the pinned held text")
    t = b.decode("utf-8")
    if xml:
        t = re.sub(r"<[^>]+>", " ", t)
    norm = lambda s: " ".join(s.split())
    assert norm(quote) in norm(t), (rel, quote[:60])
    RAW_DONE.append(quote[:40])
    return quote


def near(x, target, tol):
    assert abs(x - target) <= tol, (x, target, tol)
    return x


def g(x):
    return float(f"{x:.6g}")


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


# ---- inputs -------------------------------------------------------------------------------
DAY = held(B6A, "At Nₑ = 10,000 and μ = 1.2 × 10⁻⁸, this yields approximately 1.44 million differences across the "
                "genome, less than half of the 2.4 million fixations the empty-pipe correction removes from the naive "
                "prediction. The net adjustment still reduces the expected count.")
ROUND = held(B6A, "The ancestral polymorphism objection is not merely trivial. It is a rounding error.")
Q37 = held(B4A, "Under coalescent theory, the expected pairwise divergence contributed by ancestral polymorphism is θ = 4Nₑμ per site.")
TWO = held(B4A, "where D is the number of neutral differences and the factor of 2 accounts for both lineages.")
CSAC_T = held(QL, "t 1 is constant across loci (,6-7 million years38), t 2 is a random variable that fluctuates across "
                  "loci (with a mean that depends on population size and here may be on the order of 1-2 million years39)")
CSAC_D = held(QL, "Single-nucleotide substitutions occur at a mean rate of 1.23% between copies of the human and chimpanzee "
                  "genome, with 1.06% or less corresponding to fixed divergence between the species.")
CSAC_P = held(QL, "The differences between one copy of the human genome and one copy of the chimpanzee genome include both "
                  "the sites of fixed divergence between the species and some polymorphic sites within each species.")
CAM = held(CL + "B6b-camestros-all-differences-post-split.md",
           "So Day is treating ALL the genetic differences between chimps and humans as mutations that initially only "
           "occurred after the point of divergence of the two species.")
Q05 = held(QD, "it requires a minimum of 15,000,000 mutations to become fixed in the human population, and another "
               "15,000,000 mutations to become fixed in the chimpanzee population")
PY_410 = held(PY, "day_2026: {value: 2.05e8, derived: \"410e6 bp / 2 lineages\"")
PY_YOO = held(PY, "yoo_2025_HCG: {value: 1.32e5")

MU, T, L3, L32 = 1.2e-8, 252_000, 3e9, 3.2e9

# ---- Day: the ancestral term and the empty-pipe removal -----------------------------------------
theta = 4 * 1e4 * MU
near(theta, 4.8e-4, 1e-15)
anc = theta * L3
near(anc, 1.44e6, 1e-6)
near(anc / 410e6, 0.00351, 0.00001)                     # "0.35%" of 410M ("rounding error")
near(anc / 35e6, 0.0411, 0.0001)                        # 4.1% of the SNV-only 35M
removal_1 = 30 * 4 * 1e4                                # IR table: mu L x 4Ne, one lineage
assert removal_1 == 1.2e6
removal_2 = 2 * removal_1
assert removal_2 == 2.4e6                               # Day's 2.4M is two lineages
near(anc / removal_2, 0.6, 1e-12)                       # "less than half" of 2.4M: false (0.6)
near(anc / removal_1, 1.2, 1e-12)                       # against the per-lineage removal: theta exceeds it
net_per_lineage = anc - removal_1
assert net_per_lineage == 240_000                       # sign of "net adjustment reduces" reverses per lineage
near(2 * 30 * T / 1e6, 15.12, 1e-9)                    # if 2.4M is two lineages, the base is pairwise 2 mu L T

# ---- critic: D = 2 mu T + theta_anc against CSAC --------------------------------------------------
two_mu_t = 2 * MU * T
near(two_mu_t, 6.048e-3, 1e-9)
D = {ne: two_mu_t + 4 * ne * MU for ne in (1e4, 1.32e5, 1.98e5)}
near(D[1e4], 0.006528, 1e-6)
near(D[1.32e5], 0.012384, 1e-6)
near(D[1.98e5], 0.015552, 1e-6)
obs, fixed_max = 0.0123, 0.0106
assert D[1e4] < fixed_max < obs < D[1.32e5]             # Yoo HCG Ne brackets the observed total
T_needed = (obs - 4 * 1e4 * MU) / (2 * MU)
near(T_needed, 492_500, 1)                              # with Ne = 1e4 the split must be ~12.3 My at 25 y
near(T_needed * 25 / 1e6, 12.31, 0.01)
anc_sites = {ne: 4 * ne * MU * L32 for ne in (1.32e5, 1.98e5)}
near(anc_sites[1.32e5], 20.3e6, 0.05e6)
near(anc_sites[1.98e5], 30.4e6, 0.05e6)

# ---- Camestros / Day 2019: all 30M as post-split fixations -----------------------------------------
assert 15e6 + 15e6 == 30e6
fixed_total = (35e6 * 0.78, 35e6 * 0.86)
near(fixed_total[0], 27.3e6, 1)
near(fixed_total[1], 30.1e6, 1)

# ---- reproduce: Hobolth 2007 (maths) and CSAC 2005 (experiment), D-45 F2 -------------------------------
HOB, HOB_SHA = "refresh-2026-10-12c-lit/PMC1802818/a.xml", "a2a5520884c479cf77fbd224f933c2f5228ce20b1494f38a4ed6d84669144c3f"
CS, CS_SHA = "sources/txt/CSAC2005.txt", "0b5abab3be36578ac4c7e994a94c051ba1f39e491cb8615d3be39b2abf908e5a"
H_EXP = held_raw(HOB, HOB_SHA, "The two coalescence times T HC and T HCG are independent and exponentially distributed with "
                               "means θ HC = 2 N HC μ and θ HCG = 2 N HCG μ , where N HC and N HCG are the effective "
                               "population sizes in the HC and HCG ancestral populations and μ is the mutation rate.", xml=True)
H_2N = held_raw(HOB, HOB_SHA, "time span between speciation events is small measured in the number of 2 N generations, where "
                              "N is the effective population of the ancestral species", xml=True)
H_NHC = held_raw(HOB, HOB_SHA, "fairly large ancestral effective population sizes (65,000 ± 30,000 for the human–chimp "
                               "ancestor and 45,000 ± 10,000 for the human–chimp–gorilla ancestor)", xml=True)
H_2_10 = held_raw(HOB, HOB_SHA, "find a HC ancestral effective population size N HC of 2–10 times the human present-day "
                                "effective population size N H = 10,000", xml=True)
H_41 = held_raw(HOB, HOB_SHA, "We find a very recent speciation time of human–chimp (4.1 ± 0.4 million years)", xml=True)
for q in (CSAC_D, CSAC_P):
    held_raw(CS, CS_SHA, q)                                             # the quotes-literature copies, against the paper
# quotes-literature's CSAC_T has hyphens where the held text has en dashes ("6–7", "1–2"); the paper's own wording:
CSAC_T_RAW = held_raw(CS, CS_SHA, CSAC_T.replace("6-7", "6–7").replace("1-2", "1–2"))
assert CSAC_T_RAW != CSAC_T
C_SUM = held_raw(CS, CS_SHA, "the divergence time for orthologues is the sum of two terms: t 1, the time since speciation, "
                             "and t 2, the coalescence time for orthologues within the common ancestral population37.")
C_POLY = held_raw(CS, CS_SHA, "By correcting for the estimated coalescence times in the human and chimpanzee populations "
                              "(see Supplementary Information ‘Genome evolution’), we estimate that polymorphism accounts "
                              "for 14–22% of the observed divergence rate and thus that the fixed divergence is ,1.06% or less.")
C_35M = held_raw(CS, CS_SHA, "the number of indel events is far fewer than the number of substitution events (,5 million "
                             "compared with ,35 million, respectively).")
C_24 = held_raw(CS, CS_SHA, ",2.4 gigabases (Gb) of high-quality sequence")   # "," is the extracted "~"

# Hobolth: per-lineage mean 2 N mu (mutation units) -> pairwise ancestral term 2 x 2 N mu = 4 N mu = theta
for n in (1e4, 65_000, 1.32e5):
    assert math.isclose(2 * (2 * n * MU), 4 * n * MU)
hob_ratio = {n: n / 1e4 for n in (35_000, 65_000, 95_000)}            # N_HC / Day's Ne: mu- and L-independent
assert hob_ratio == {35_000: 3.5, 65_000: 6.5, 95_000: 9.5}
hob_sites = {n: 4 * n * MU * L3 for n in (35_000, 65_000, 95_000)}     # at Day's own mu and L, for scale
near(hob_sites[65_000], 9.36e6, 1)
assert math.isclose(4 * 2e4 * MU * L3, 2 * anc) and math.isclose(4 * 1e5 * MU * L3, 10 * anc)   # "2-10 times": 2.88M-14.4M
# CSAC: ancestral share of divergence time t2 / (t1 + t2), with t1 6-7 My and t2 1-2 My (mu cancels)
shares = [t2 / (t1 + t2) for t1 in (6, 7) for t2 in (1, 2)]
share_lo, share_hi = min(shares), max(shares)
assert (share_lo, share_hi) == (0.125, 0.25)
near(anc / 35e6, 0.0411, 0.0001)
assert anc / 35e6 < share_lo / 3 + 0.001 and share_hi * 35e6 / anc > 6 > share_lo * 35e6 / anc > 3   # 3.0-6.1x Day's
near(35e6 * share_lo / 410e6, 0.0107, 0.0001)
near(35e6 * share_hi / 410e6, 0.0213, 0.0001)                          # against 410M: 1.1-2.1%
# CSAC rates: fixed = total x (1 - polymorphism share); 35M vs 1.23% x 2.4 Gb
fixed_14 = 0.0123 * (1 - 0.14)
near(fixed_14, 0.0106, 0.0001)                                         # "1.06% or less" reproduces (1.058%)
near(0.0123 * (1 - 0.22), 0.00959, 0.00001)
near(0.0123 * 2.4e9, 29.52e6, 1)
near(35e6 / 0.0123, 2.846e9, 1e6)

finish({
    "object": "M-219",
    "inputs": [
        {"name": "Day ancestral term and 2.4M removal", "cite": "B6a q1, q2 (Z22903977 s3)"},
        {"name": "theta = 4 Ne mu; factor 2 for two lineages", "cite": "Q37 (B4a q3), B4a q2"},
        {"name": "CSAC t1, t2; 1.23% total, 1.06% fixed; differences include polymorphism", "cite": "B4a q1, B6 q2; quotes-literature CSAC2005; parameters divergence.snv_divergence_fraction"},
        {"name": "Camestros; Day 2019 15M + 15M", "cite": "B6b q1; Q05 (B6b q2)"},
        {"name": "mu, T, L", "value": [MU, T, L3, L32], "cite": "parameters mutation.mu_per_site_per_gen.pedigree_human, generations_available.day_2026; B6a (3e9), B4a (3.2e9)"},
        {"name": "Ne values", "value": [1e4, 1.32e5, 1.98e5], "cite": "parameters population.Ne_modern_human, Ne_ancestral_hc.yoo_2025_HCG/HCB"},
    ],
    "values": {
        "theta_1e4": theta, "ancestral_sites": anc, "share_of_410M": g(anc / 410e6), "share_of_35M": g(anc / 35e6),
        "removal_per_lineage": removal_1, "removal_two_lineages": removal_2,
        "anc_over_removal": {"two_lineages": 0.6, "per_lineage": 1.2}, "net_per_lineage": net_per_lineage,
        "D_by_Ne": {str(k): g(v) for k, v in D.items()}, "T_needed_Ne_1e4": g(T_needed),
        "anc_sites_yoo": {str(k): g(v) for k, v in anc_sites.items()},
    },
    "positions": {
        "day": {"ancestral_term": anc, "share_of_410M": g(anc / 410e6), "stated_less_than_half_of_2.4M": False,
                "note": "1.44M / 2.4M = 0.6; against the per-lineage 1.2M the term is 1.2x the removal, so the net is +0.24M"},
        "critic": {"reading": "pairwise D = 2 mu T + theta_anc; the empty-pipe term does not reduce D",
                   "D_by_Ne": {str(k): g(v) for k, v in D.items()}, "observed": obs, "fixed_max": fixed_max},
    },
    "notes": "1.44M and 0.35% reproduce. 'Less than half of 2.4M' is false (0.6), and against IR's own per-lineage "
             "removal (1.2M) the ancestral term is larger, reversing the stated sign. With Ne = 1e4, D = 0.65% "
             "against 1.23% observed (a fit needs 12.3 My); with Yoo's ancestral Ne, 1.24-1.56%.",
    "reproduces": {
        "papers": {"Hobolth2007": "sources/raw/refresh-2026-10-12c-lit/PMC1802818/a.xml, sha256 a2a55208...69144c3f",
                   "CSAC2005": "sources/raw/sources/txt/CSAC2005.txt, sha256 0b5abab3...883080d7e3"},
        "theta_pairwise_eq_2_theta_HC": {"locator": "Hobolth 2007, Materials and Methods, Coal-HMM: T_HC exponential with mean "
                                                    "theta_HC = 2 N_HC mu", "pairwise_over_4Nmu": 1.0},
        "hobolth_N_HC": {"locator": "Hobolth 2007 Abstract (65,000 +- 30,000); Introduction (2-10 times N_H = 10,000)",
                         "N_HC_over_day_1e4": {"central": 6.5, "range": [3.5, 9.5]}, "intro_range_over_1e4": [2, 10],
                         "anc_sites_at_mu_1.2e-8_L_3e9": {"35000": g(hob_sites[35_000]), "65000": g(hob_sites[65_000]),
                                                          "95000": g(hob_sites[95_000])}},
        "csac_t1_t2": {"locator": "CSAC 2005 p.71 (Genome-wide rates): t1 ~6-7 My, t2 ~1-2 My",
                       "ancestral_share_t2_over_t1_plus_t2": [share_lo, share_hi],
                       "anc_events_of_35M": [g(35e6 * share_lo), g(35e6 * share_hi)], "day_1.44M_share_of_35M": g(anc / 35e6)},
        "csac_rates": {"locator": "CSAC 2005 p.69 (main findings), p.71 (Genome-wide rates), p.73 (Insertions and deletions: ~35 million substitution events)",
                       "total": 0.0123, "polymorphism_share": [0.14, 0.22], "fixed_from_14pct": g(fixed_14),
                       "bp_implied_by_35M_at_1.23pct": g(35e6 / 0.0123), "events_on_2.4Gb_at_1.23pct": g(0.0123 * 2.4e9)},
    },
    "reproduce_notes": "Hobolth's coalescent gives the object's theta exactly: two lineages each carry the ancestral "
                       "coalescence time, mean 2 N mu in mutation units, so the pairwise term is 4 N mu. CSAC's own t1/t2 "
                       "split puts the ancestral share of divergence at 12.5-25%; Day's 1.44M is 4.1% of 35M (3-6x below "
                       "CSAC's range), and Hobolth's N_HC of 65,000 (35,000-95,000) is 6.5x (3.5-9.5x) Day's 1e4. Critic "
                       "side: both papers say the ancestral term is several times Day's. Day side: against his 410M total "
                       "(indels included) CSAC's range is 4.4-8.8M, 1.1-2.1%, still small; Hobolth also reports a younger "
                       "split (4.1 My) than CSAC's 6-7 My, and the papers' parameters are not mutually calibrated. CSAC's "
                       "14-22% 'polymorphism' corrects for present-day within-species coalescence, not for the ancestral "
                       "t2 term: the 1.06% 'fixed' still contains ancestral sorting, so the record's D < fixed_max < obs "
                       "bracket is not a test of theta_anc. 1.23% x 2.4 Gb = 29.5M, not 35M; 35M implies 2.85 Gb (the "
                       "paper does not state the base of the 35M).",
})
