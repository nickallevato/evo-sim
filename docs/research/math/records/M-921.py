#!/usr/bin/env python3
"""M-921 record (derivation): Day's re-run of Rimmer's Cambridge Rate Equation, Tables 1-4 of the 2026-11-26 post.

Object: docs/research/math/objects.yaml M-921 (formula, derivation), variant of M-912. Source: voxday.net "Response to
the Cambridge Rate Equation" (2026-11-26), source map docs/research/math/sources/cre-2026-11-26.md; held body text
sources/raw/refresh-2026-11-29/p2/body.txt (gitignored, sha256 pinned; quotes are checked against it when present and
against the committed source map always). Model (M-912, Rimmer's own equation): two isolated one-child lineages, JC69,
    D(n) = (3L/4) [1 - (1 - 4 kappa/3)^(2n)],   early-time limit D ~ 2 L kappa n.
Day's inputs: L = 3,054,815,472 (HAL alignment length), n = 201,600 generations, kappa = 2e-8 (Rimmer) and 1.2e-8
(Kong 2012; parameters.yaml mutation.mu_per_site_per_gen.pedigree_human). Targets from the same post's table:
296,342,054 bp total divergence, 38,758,644 bp single-base differences.

Result: Tables 1, 2 and 4 reproduce from the exact D(n) (the linear form would print 24.6 M and 14.8 M, so the post used
the exact equation, as it says). Table 3 does not: the exact D(n) reaches 296.3 M at 2.597 M and 4.328 M generations,
not 3.58 M and 5.96 M (1.38x). The two printed counts are consistent with each other (ratio 1.665 against 2/1.2 =
1.667, i.e. one implied 2 kappa n = 0.143 at both rates), and the years are the printed counts x 20 and x 25/0.8; no
tried closed form reproduces 0.143 (list in the json). Closed forms only (stdlib); runs in well under a second.

Run: research/.venv/bin/python -I docs/research/math/records/M-921.py [--write]
Without --write it checks that M-921.json is current; --write saves it.
"""
import hashlib, json, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-12-15"
MAP = "docs/research/math/sources/cre-2026-11-26.md"
RAW = "refresh-2026-11-29/p2/body.txt"
RAW_SHA = "0c415dd4b0466b4bb627a80e39a8137cd6b836e8bf0f8c5639ec79464204ac15"
PY = "docs/research/parameters.yaml"
RAW_DONE, RAW_SKIPPED = [], []
norm = lambda s: " ".join(s.split())


def held(rel, quote):
    """The quote, checked verbatim (whitespace-normalised) against a tracked file."""
    assert norm(quote) in norm((ROOT / rel).read_text(encoding="utf-8")), (rel, quote[:60])
    return quote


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
    """The quote, checked against the held body text (sha256 pinned); absent raw -> counted unchecked on stdout."""
    root = raw_root()
    f = root / rel if root else None
    if f is None or not f.exists():
        RAW_SKIPPED.append(quote[:40])
        return quote
    b = f.read_bytes()
    assert hashlib.sha256(b).hexdigest() == sha, (rel, "sha256 differs from the pinned held text")
    assert norm(quote) in norm(b.decode("utf-8")), (rel, quote[:60])
    RAW_DONE.append(quote[:40])
    return quote


def cre(quote, in_map=True):
    """A quote from the post: in the held body text when present, and in the committed source map when mapped there."""
    if in_map:
        held(MAP, quote)
    return held_raw(RAW, RAW_SHA, quote)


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


# ---- inputs (quoted) ------------------------------------------------------------------------------
Q_RUN = cre("the generation count is 201,600, and the mutation rate is run twice: once at the incorrect rate of the "
            "2 × 10⁻⁸ he chose, and once at the 1.2 × 10⁻⁸ that Kong actually observed.")              # cre@L54
Q_L = cre("The genome length is the 3,054,815,472 base pairs of the HAL alignment", in_map=False)  # cre@L54
Q_EQ = cre("At early times this reduces to D ≈ 2Lκn.")                                             # cre@L17
Q_T1 = cre("Changes per lineage per generation 61.1 36.7 Changes per lineage, total 12.3 million 7.4 million "
           "Divergence between two lineages 24.5 million 14.7 million", in_map=False)               # cre@L57-L66
Q_T2 = cre("Required, both lineages 296.3 million 296.3 million Produced by his model 24.5 million 14.7 million "
           "Share explained 8.3% 5.0% Shortfall 271.8 million 281.6 million", in_map=False)          # cre@L70-L81
Q_T3 = cre("Generations required 3.58 million 5.96 million Years, at his 20-year generation 72 million 119 million "
           "Years, at 25 years and a 0.80 turnover coefficient 112 million 186 million", in_map=False)  # cre@L85-L93
Q_T4 = cre("Observed single-base differences 38.76 million 38.76 million Produced by his model 24.5 million "
           "14.7 million Shortfall 14.3 million 24.1 million", in_map=False)                         # cre@L98-L107
Q_TOT = cre("Total observed divergence 296,342,054", in_map=False)                                  # cre@L45-L46
Q_SNV = cre("Single-base differences (1.386%) 38,758,644", in_map=False)                            # cre@L35-L36
Q_72 = cre("becomes 72 million years at the incorrect and most favorable settings available")      # cre@L94
Q_KONG = held(PY, "the average de novo mutation rate is 1.20×10−8 per nucleotide per generation")   # Kong2012 Abstract
Q_RIM = held("docs/research/math/sources/paul-rimmer-2026-11-08.md",
             "around one mutation per 50 million bases, on average")                                # paul@L43 (Rimmer)

L, N, TOT, SNV = 3_054_815_472, 201_600, 296_342_054, 38_758_644
RATES = {"rimmer": 2e-8, "kong": 1.2e-8}
PRINT = {"rimmer": dict(lk=61.1, per_lineage=12.3e6, D=24.5e6, share=8.3, short=271.8e6, gens=3.58e6, y20=72e6,
                        y25=112e6, short_snv=14.3e6),
         "kong": dict(lk=36.7, per_lineage=7.4e6, D=14.7e6, share=5.0, short=281.6e6, gens=5.96e6, y20=119e6,
                      y25=186e6, short_snv=24.1e6)}


def D_exact(k, n):
    return 0.75 * L * (1 - (1 - 4 * k / 3) ** (2 * n))


def n_exact(k, target):
    return math.log(1 - target / (0.75 * L)) / (2 * math.log(1 - 4 * k / 3))


out = {}
for key, k in RATES.items():
    p = PRINT[key]
    lk = L * k
    assert round(lk, 1) == p["lk"]                                          # Table 1 row 1
    assert round(lk * N / 1e5) * 1e5 == p["per_lineage"]                   # Table 1 row 2 (12.3 M, 7.4 M)
    de, dl = D_exact(k, N), 2 * L * k * N
    assert round(de / 1e5) * 1e5 == p["D"]                                 # Table 1 row 3: exact D(n) prints 24.5 / 14.7
    assert round(dl / 1e5) * 1e5 != p["D"]                                 # the linear form would print 24.6 / 14.8
    share = 100 * de / TOT
    assert round(share, 1) == p["share"]                                   # Table 2: 8.3%, 5.0%
    assert round((TOT - de) / 1e5) * 1e5 == p["short"]                     # Table 2: 271.8 M, 281.6 M
    s4 = 38.76e6 - p["D"]                                                  # Table 4 on the printed rounded D
    assert round(s4 / 1e5) * 1e5 == p["short_snv"]                         # 14.3 M (14.26), 24.1 M (24.06)
    ne, nl = n_exact(k, TOT), TOT / (2 * L * k)
    assert abs(D_exact(k, ne) - TOT) < 1
    assert round(p["gens"] * 20 / 1e6) * 1e6 == p["y20"]                   # years = printed generations x 20
    assert round(p["gens"] * 25 / 0.8 / 1e6) * 1e6 == p["y25"]             # and x 25 / 0.8
    ratio = p["gens"] / ne
    assert 1.37 < ratio < 1.38                                             # printed counts are 1.38x the exact ones
    out[key] = {"kappa": k, "L_kappa": round(lk, 4), "per_lineage_total": round(lk * N), "D_exact": round(de),
                "D_linear": round(dl), "share_pct": round(share, 3), "shortfall_total": round(TOT - de),
                "shortfall_snv_exact": round(SNV - de), "n_to_total_exact": round(ne), "n_to_total_linear": round(nl),
                "years_exact_20y": round(ne * 20), "years_exact_25y_d080": round(ne * 25 / 0.8),
                "printed_generations": p["gens"], "printed_over_exact": round(ratio, 4),
                "printed_over_linear": round(p["gens"] / nl, 4), "implied_2_kappa_n": round(2 * k * p["gens"], 5)}

near(out["rimmer"]["n_to_total_exact"], 2.597e6, 1e3)
near(out["kong"]["n_to_total_exact"], 4.328e6, 1e3)
near(out["rimmer"]["n_to_total_linear"], 2.425e6, 1e3)
near(out["kong"]["n_to_total_linear"], 4.042e6, 1e3)
near(out["rimmer"]["years_exact_20y"], 51.9e6, 0.1e6)                       # 52 My, not 72
near(out["kong"]["years_exact_25y_d080"], 135.3e6, 0.1e6)                  # 135 My, not 186
# the two printed counts are mutually consistent: one implied 2 kappa n at both rates
cons = PRINT["kong"]["gens"] / PRINT["rimmer"]["gens"]
near(cons, 2e-8 / 1.2e-8, 0.005)
near(out["rimmer"]["implied_2_kappa_n"], 0.1432, 1e-4)
near(out["kong"]["implied_2_kappa_n"], 0.1430, 1e-4)
# closed forms tried for x = 2 kappa n = 0.143 at D = 296.3 M; none gives it
tried = {"exact JC69, L = 3,054,815,472": -math.log(1 - TOT / (0.75 * L)) * 0.75,
         "linear D / L": TOT / L,
         "exact JC69, aligned L = 2.796e9 (unstated)": -math.log(1 - TOT / (0.75 * 2.796e9)) * 0.75,
         "one lineage, linear D / (L/2)": 2 * TOT / L,
         "Poisson 1 - e^-x = D / L": -math.log(1 - TOT / L)}
assert all(abs(v - 0.1432) > 0.005 for v in tried.values()), tried
pct87 = 100 * (1 - SNV / TOT)
near(pct87, 86.92, 0.01)

finish({
    "object": "M-921",
    "inputs": [
        {"name": "L (HAL alignment length)", "value": L, "cite": "Day 11-26 post cre@L54 (speaker)"},
        {"name": "n generations", "value": N, "cite": "Day 11-26 post cre@L50, cre@L54 (252,000 x 0.80; speaker)"},
        {"name": "kappa Rimmer", "value": 2e-8, "cite": "Rimmer paul@L43 'one mutation per 50 million bases'; Day cre@L54"},
        {"name": "kappa Kong", "value": 1.2e-8, "cite": "parameters.yaml mutation.mu_per_site_per_gen.pedigree_human (Kong 2012 Abstract)"},
        {"name": "total divergence bp", "value": TOT, "cite": "Day 11-26 post table cre@L45-L46 (speaker; HAL accounting, M-922)"},
        {"name": "single-base differences bp", "value": SNV, "cite": "Day 11-26 post table cre@L35-L36 (speaker)"},
    ],
    "values": {**out, "table1_2_4_reproduce": True, "table3_reproduces": False,
               "printed_counts_ratio_kong_over_rimmer": round(cons, 4),
               "tried_forms_for_2_kappa_n_0p143": {k2: round(v, 5) for k2, v in tried.items()},
               "excluded_share_pct": round(pct87, 2)},
    "positions": {
        "day": {"reading": "on Rimmer's own equation and favourable settings the model supplies 8.3% (5.0% at Kong's rate) "
                           "of the total divergence in 201,600 generations and 14.3-24.1 M too few single-base differences",
                "holds": "Tables 1, 2 and 4 reproduce from the exact D(n), which the post used (the linear form prints "
                         "24.6 M / 14.8 M); 87% excluded is 86.9%; the two Table 3 counts are mutually consistent "
                         "(ratio 1.665 vs 1.667)"},
        "critic": {"reading": "the tables are two-lineage supply with no fixation (M-912); Table 3 is wrong; the 296.3 M "
                              "target holds 87% of bp the model excludes by design (M-922) and ancestral polymorphism (M-219)",
                   "holds": "Table 3 does not reproduce: exact 2.597 M / 4.328 M generations (52 / 87 My at 20 y, 81 / 135 My "
                            "at 25 y / 0.8), the printed 3.58 M / 5.96 M are 1.38x; linear 2.425 M / 4.042 M; the "
                            "unit question of the target is M-922, not this record"},
    },
    "notes": "Arithmetic only; the relevance of a no-fixation supply model to MITTENS (M-912) and the choice of target "
             "(SNVs or total bp, M-922 / M-011) are other objects. Correcting Table 3 moves the post's own generation "
             "counts and years by -27.5% (exact over printed 0.725); how that scores under R1 is for the claim file "
             "(B4a), not this record. It does not touch Tables 1, 2 or 4, which carry the post's 8.3% / 5.0% and "
             "14.3 M / 24.1 M claims. The dating sentences at "
             "cre@L94 rest on Table 3: at the exact counts the post's 72 My is 52 My and its 186 My is 135 My (the "
             "geological period each falls in is a lookup not made here). No closed form tried gives the implied "
             "2 kappa n = 0.143.",
})
