#!/usr/bin/env python3
"""M-937 record (identity): Nesslig20 PS-3 (Peaceful Science topic 18133, post 1, 2026-11-10) arithmetic.

Object: docs/research/math/objects.yaml M-937 (identity, derivation). Source map docs/research/math/sources/nesslig20-ps3.md
(held copy sources/raw/refresh-2026-12-11b/ps-18133/t.json, sha256 6b1ff760...419b41, not on this host; every quote
below is checked against the committed source map, whose quotes were checked against the held text on 2026-12-11, and
RF-22 also against quotes-critics.md). Inputs from the library: LTEE ancestral genome rate 4.1e-4 per generation
(parameters.yaml ltee.mu_genome_ancestral, Z23003785 s4.3) and the haploid human count 38.4 (mutation.
new_mutations_per_haploid_genome). Exact rationals where the arithmetic is a ratio; stdlib only.

Run: research/.venv/bin/python -I docs/research/math/records/M-937.py [--write]
Without --write it checks that M-937.json is current; --write saves it.
"""
import hashlib, json, math, pathlib, sys
from fractions import Fraction as Fr

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-12-15"
MAP = "docs/research/math/sources/nesslig20-ps3.md"
QC = "docs/research/sources/quotes-critics.md"
PY = "docs/research/parameters.yaml"
norm = lambda s: " ".join(s.split())


def held(rel, quote):
    """The quote, checked verbatim (whitespace-normalised) against a tracked file."""
    assert norm(quote) in norm((ROOT / rel).read_text(encoding="utf-8")), (rel, quote[:60])
    return quote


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
    print(f"{HERE.stem}: all asserts pass")


# ---- inputs (quoted) ------------------------------------------------------------------------------
Q_D = held(MAP, "Factor d = 0.5 pushes the generation time to 60 years, which is completely erroneous!!")    # ps3@s1
Q_NE = held(MAP, "reduces the effective population size down to 57% or 29% relative to the census")          # ps3@s1
Q_768 = held(MAP, "So, a mutation rate of 76.8 is still not unreasonable, despite Zach’s error of using the diploid genome size.")  # ps3@s3
Q_800K = held(MAP, "It does not mean the rate of neutral allele fixation is only 1 per 800,000 year interval.")  # ps3@s4
Q_GF = held(MAP, "That entirely depends on the value you use for factor G_f.")                                # ps3@s4
Q_1400 = held(MAP, "So G_f = 1,400 can still be accurate for E. coli.")                                       # ps3@s4
Q_6ORD = held(MAP, "All of this means that the neutral fixation rate of k=75 for humans is almost 6-orders of magnitude "
                   "greater compared to the rate of k=0.000075 for E. coli.")                                 # ps3@s6
Q_DUFFY = held(MAP, "So the proper formula would therefore be: 15,482,800 (35,000,000 / 3,200,000,000) = 169,344")  # ps3@s3
Q_RF22 = held(QC, "In reality, divergent sites are only 1.09% of the genome.")                               # RF-22
P_LTEE = held(PY, "mu_genome_ancestral: {value: 4.1e-4")
P_384 = held(PY, "new_mutations_per_haploid_genome: {value: 38.4")

# s1: d toy example (half of births at parental age 20, half at 40, over 600 years)
toy = {"600/20": Fr(600, 20), "600/40": Fr(600, 40), "600/30": Fr(600, 30), "30/0.5": Fr(30) / Fr(1, 2), "600/60": Fr(600, 60)}
assert [int(v) for v in toy.values()] == [30, 15, 20, 60, 10]
assert (toy["600/20"] + toy["600/40"]) / 2 == Fr(45, 2)          # lineage mean of the two extremes is 22.5, not 20
# s1: Hill's N_e / N = 4 / (V_k + 2)
ne_ratio = {vk: Fr(4, vk + 2) for vk in (5, 12)}
assert round(float(ne_ratio[5]), 3) == 0.571 and round(float(ne_ratio[12]), 3) == 0.286
assert round(100 * float(ne_ratio[5])) == 57 and round(100 * float(ne_ratio[12])) == 29   # '57% or 29%'
# s3: Porubsky 98-206 per diploid generation halved; 76.8 inside; 38.4 (pedigree haploid) below
hap = (Fr(98, 2), Fr(206, 2))
assert hap == (49, 103) and hap[0] <= Fr(768, 10) <= hap[1] and Fr(384, 10) < hap[0]
# s4: 4 N_e generations x 20 y at N_e = 1e4
assert 4 * 10_000 * 20 == 800_000
# s4: G_f as a neutral spacing 1/k
gf = {"1/75": 1 / 75, "1/76.8": 1 / 76.8, "1/38.4": 1 / 38.4, "1/7.5e-5": 1 / 7.5e-5, "1/4.1e-4": 1 / 4.1e-4}
assert round(gf["1/75"], 4) == 0.0133 and round(gf["1/76.8"], 4) == 0.0130 and round(gf["1/38.4"], 3) == 0.026
assert round(gf["1/7.5e-5"]) == 13_333 and round(gf["1/4.1e-4"]) == 2_439
lib_over_post = 4.1e-4 / 7.5e-5
near(lib_over_post, 5.467, 0.001)                                  # library rate is 5.5x the post's 7.5e-5
# s4: clonal-start ramp 2 N_e at N_e = 3e7
assert 2 * 30_000_000 == 60_000_000
# s6: k ratios on three input sets
r_post = Fr(75) / Fr(75, 10**6)
assert r_post == 10**6
r_own = (3.2e9 * 1e-8) / (4.6e6 * 1e-11)
near(r_own, 695_652.17, 0.01)
r_lib = 38.4 / 4.1e-4
near(r_lib, 93_658.5, 0.1)
logs = {k: round(math.log10(v), 2) for k, v in (("post", float(r_post)), ("section_inputs", r_own), ("library", r_lib))}
assert logs == {"post": 6.0, "section_inputs": 5.84, "library": 4.97}
assert all(v > 1 for v in (float(r_post), r_own, r_lib))           # human over bacteria on every input set
# s3 relay of Duffy: 2 lineages x 38.4 x 201,600, times the divergent share 35e6 / 3.2e9
exact = Fr(2) * Fr(384, 10) * 201_600
assert exact == 15_482_880 and 15_482_880 - 15_482_800 == 80
share = Fr(35_000_000, 3_200_000_000)
assert round(float(100 * share), 5) == 1.09375                     # RF-22 '1.09%'
assert exact * share == 169_344                                    # the printed 169,344, exactly
printed_in = float(15_482_800 * share)
near(printed_in, 169_343.125, 1e-6)                                # the printed input gives 169,343.1
assert exact == Fr(38_707_200) / 2 * Fr(4, 5)                      # = Hancock's 2 x 76.8 x 252,000 halved, x 0.80

finish({
    "object": "M-937",
    "inputs": [
        {"name": "toy example: 600 y, parental ages 20 and 40, d = 0.5", "value": [600, 20, 40, 0.5], "cite": "Nesslig20 PS-3 ps3@s1 (critic)"},
        {"name": "V_k", "value": [5, 12], "cite": "Nesslig20 PS-3 ps3@s1 (uncited, rule F)"},
        {"name": "Porubsky de novo per diploid generation", "value": [98, 206], "cite": "Nesslig20 PS-3 ps3@s3 (as relayed; paper not held)"},
        {"name": "human k, E. coli k (post)", "value": [75, 7.5e-5], "cite": "Nesslig20 PS-3 ps3@s4, ps3@s6"},
        {"name": "LTEE ancestral genome rate", "value": 4.1e-4, "cite": "parameters.yaml ltee.mu_genome_ancestral (Z23003785 s4.3)"},
        {"name": "haploid new mutations, human", "value": 38.4, "cite": "parameters.yaml mutation.new_mutations_per_haploid_genome"},
        {"name": "Duffy's printed input and divergent share", "value": [15_482_800, 35e6, 3.2e9], "cite": "Nesslig20 PS-3 ps3@s3 relaying Duffy (RF-22)"},
    ],
    "values": {
        "toy": {k: float(v) for k, v in toy.items()},
        "Ne_over_N": {str(k): round(float(v), 4) for k, v in ne_ratio.items()},
        "porubsky_haploid": [int(h) for h in hap],
        "four_Ne_years": 800_000,
        "G_f_neutral": {k: round(v, 4) for k, v in gf.items()},
        "ltee_rate_library_over_post": round(lib_over_post, 3),
        "two_Ne_ltee": 60_000_000,
        "k_ratio": {"post": float(r_post), "section_inputs": round(r_own, 1), "library": round(r_lib, 1)},
        "k_ratio_log10": logs,
        "duffy_exact_product": int(exact), "duffy_printed_minus_exact": -80,
        "duffy_result_from_exact": 169_344.0, "duffy_result_from_printed": printed_in,
    },
    "positions": {
        "day": {"reading": "Duffy's relayed 169,344 reproduces; the post's E. coli and human k inputs are off the library's",
                "holds": "169,344 = 2 x 38.4 x 201,600 x 35e6/3.2e9 exactly (the printed 15,482,800 is 80 short, no effect); "
                         "the post's 7.5e-5 is 5.5x below the library's 4.1e-4 (neutral G_f 2,439, not 13,333); its human "
                         "k = 75 is about twice the pedigree haploid 38.4 (M-917)"},
        "critic": {"reading": "the d toy example, N_e ratios, 49-103 range, 4N_e = 800,000 y, 1/75 and 'almost 6 orders' hold",
                   "holds": "all reproduce; 'almost 6 orders' holds on the section's own inputs (10^5.84); the direction "
                            "(human k far above bacterial k) holds on every input set (10^4.97 at the library's)"},
    },
    "notes": "Arithmetic only. Whether d is a generation-length rescaling (M-107, M-013), whether the 98-206 range "
             "(including structural variants) supports an SNV rate (M-108), and whether scaling a prediction by the "
             "observed divergent share double counts (M-109) are other objects. The 2N_e ramp is the clonal-start "
             "question (M-103, M-917).",
})
