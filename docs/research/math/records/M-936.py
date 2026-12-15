#!/usr/bin/env python3
"""M-936 record (derivation): neutral parallel fixation with and without recombination; rate against correlation.

Object: docs/research/math/objects.yaml M-936 (inference, derivation). Sources: OkHoneydew6808 RF-25 (rd25@p2, p4, p6;
source map docs/research/math/sources/reddit-rf25-rf26.md) and Sweary_Biochemist RF-28 (rf28@p1, p2; source map
reddit-rf27-rf28.md). Question: does clonal reproduction (no recombination) change the expected neutral substitution
rate, or only the correlation of fixation events?

Method: exact absorption probabilities (Fractions, Gaussian elimination; no sampling) in a two-locus haploid
Wright-Fisher population of size N with recombination fraction r between the loci. Start: one A-carrier and one
B-carrier in two different individuals (haplotypes Ab and aB), the rest ab, as in rd25@p4. Haploid two-locus WF:
offspring haplotypes are drawn from the gamete pool g_AB = x_AB - r D (and symmetric), D = x_AB x_ab - x_Ab x_aB.
Result asserted for N = 3, 4, 5 and r = 0, 1/4, 1/2:
  P(A fixes) = P(B fixes) = 1/N exactly, for every r (the martingale property of a neutral allele's frequency),
  so the expected number of fixations per new neutral mutation is 1/N and the substitution rate is N mu x 1/N = mu in a
  clonal and in a recombining population alike (M-209); P(A and B both fix) is 0 at r = 0 (mutually exclusive, rd25@p4)
  and rises with r toward the independent 1/N^2 (it stays below it at r = 1/2 in these small N).
Same-individual start (AB in one carrier) at r = 0: P(both) = 1/N (fates identical). So clonality changes the
correlation (and clustering) of fixations, not their mean rate. Stdlib only; runs in about a second.

Run: research/.venv/bin/python -I docs/research/math/records/M-936.py [--write]
Without --write it checks that M-936.json is current; --write saves it.
"""
import hashlib, json, math, pathlib, sys
from fractions import Fraction as Fr
from itertools import product

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-12-15"
M25 = "docs/research/math/sources/reddit-rf25-rf26.md"
M28 = "docs/research/math/sources/reddit-rf27-rf28.md"
QC = "docs/research/sources/quotes-critics.md"
norm = lambda s: " ".join(s.split())


def held(rel, quote):
    """The quote, checked verbatim (whitespace-normalised) against a tracked file."""
    assert norm(quote) in norm((ROOT / rel).read_text(encoding="utf-8")), (rel, quote[:60])
    return quote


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
Q_P4 = held(M25, "This means that other mutations B which happened at the same time as A in other bacteria at the start "
                 "are probably not present in the population at fixation, except due to gene transfers.")     # rd25@p4
Q_P6 = held(M25, "assuming both A and B are neutral the probability of one achieving fixation does not affect as much "
                 "the probability of the other.")                                                            # rd25@p6
Q_28A = held(M28, "Completely neutral mutations should be free to fix or be lost independently of each other, yes. This "
                  "is the case in both sexual *and* asexual populations.")                                   # rf28@p1 (RF-28)
Q_28B = held(M28, "In sexual populations, they can also mix, but this has no bearing on fixation probably if they remain "
                  "entirely neutral.")                                                                        # rf28@p2

HAPS = ("AB", "Ab", "aB", "ab")


def states(n):
    return [s for s in product(range(n + 1), repeat=4) if sum(s) == n]


def gametes(s, n, r):
    x = [Fr(c, n) for c in s]
    d = x[0] * x[3] - x[1] * x[2]
    return (x[0] - r * d, x[1] + r * d, x[2] + r * d, x[3] - r * d)


def multinom(counts, probs, n):
    """Probability of the offspring haplotype counts under multinomial sampling from the gamete pool (exact)."""
    p = Fr(math.factorial(n))
    for c, q in zip(counts, probs):
        p = p / math.factorial(c) * q ** c
    return p


def absorb(n, r):
    """Exact probabilities of ending fixed for each haplotype, from every transient state."""
    S = states(n)
    absorbing = [s for s in S if max(s) == n]
    trans = [s for s in S if max(s) < n]
    idx = {s: i for i, s in enumerate(trans)}
    m = len(trans)
    # (I - Q) X = R ; columns of R: the four absorbing states
    A = [[Fr(0)] * m for _ in range(m)]
    B = [[Fr(0)] * 4 for _ in range(m)]
    for s in trans:
        i = idx[s]
        A[i][i] += 1
        g = gametes(s, n, r)
        for t in S:
            p = multinom(t, g, n)
            if p == 0:
                continue
            if t in idx:
                A[i][idx[t]] -= p
            else:
                B[i][t.index(n)] += p
    # Gauss-Jordan on [A | B]
    M = [A[i] + B[i] for i in range(m)]
    for c in range(m):
        piv = next(k for k in range(c, m) if M[k][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [v / pv for v in M[c]]
        for k in range(m):
            if k != c and M[k][c] != 0:
                f = M[k][c]
                M[k] = [a - f * b for a, b in zip(M[k], M[c])]
    sol = {s: M[idx[s]][m:] for s in trans}
    for s in absorbing:
        sol[s] = [Fr(int(s[j] == n)) for j in range(4)]
    return sol


results = {}
for n in (3, 4, 5):
    for r in (Fr(0), Fr(1, 4), Fr(1, 2)):
        sol = absorb(n, r)
        apart = sol[(0, 1, 1, n - 2)]                  # A and B in different individuals
        together = sol[(1, 0, 0, n - 1)]               # A and B in one individual
        assert sum(apart) == 1 and sum(together) == 1
        pA, pB, pboth = apart[0] + apart[1], apart[0] + apart[2], apart[0]
        assert pA == Fr(1, n) and pB == Fr(1, n)       # marginal fixation probability 1/N for every r
        assert together[0] + together[1] == Fr(1, n)   # also for the linked start
        exp_fix = pA + pB
        assert exp_fix == Fr(2, n)                     # expected fixations per two new mutations: 2/N
        if r == 0:
            assert pboth == 0                          # clonal, different carriers: mutually exclusive (rd25@p4)
            assert together[0] == Fr(1, n)             # clonal, same carrier: one shared fate
        else:
            assert 0 < pboth < Fr(1, n * n)            # recombination: joint fixation possible, below independence here
        results[f"N{n}_r{r}"] = {"P_A": str(pA), "P_B": str(pB), "P_both_apart": str(pboth),
                                 "P_both_apart_over_independent": round(float(pboth * n * n), 6),
                                 "P_both_same_carrier": str(together[0]), "expected_fixations": str(exp_fix)}

# P(both) rises with r at each N
for n in (3, 4, 5):
    seq = [Fr(results[f"N{n}_r{r}"]["P_both_apart"]) for r in (Fr(0), Fr(1, 4), Fr(1, 2))]
    assert seq[0] < seq[1] < seq[2]
    assert seq[2] == Fr(1, n * (n + 1))                # free recombination: 1/(N(N+1)), -> 1/N^2 as N grows

# rate: N mu new mutations per generation x 1/N = mu, clonal or recombining
for n in (10, 1_000, 30_000_000):
    assert Fr(n) * Fr(1, 10**8) * Fr(1, n) == Fr(1, 10**8)

finish({
    "object": "M-936",
    "inputs": [
        {"name": "start: A and B neutral, in different individuals", "value": "Ab + aB + (N-2) ab", "cite": "OkHoneydew6808 RF-25 rd25@p4, rd25@p6 (speaker)"},
        {"name": "start: A and B in one individual", "value": "AB + (N-1) ab", "cite": "Sweary_Biochemist RF-28 rf28@p1 Reading 2 (speaker)"},
        {"name": "N", "value": [3, 4, 5], "cite": "model choice of this record (exact, small N)"},
        {"name": "recombination fraction r", "value": ["0", "1/4", "1/2"], "cite": "model choice of this record"},
    ],
    "values": {"exact": results,
               "marginal_fixation_prob_is_1_over_N_for_all_r": True,
               "neutral_rate_equals_mu_clonal_and_recombining": True,
               "joint_fixation_apart_r0": "0",
               "joint_fixation_apart_r_half": "1/(N(N+1)) at N = 3, 4, 5 (N/(N+1) of independence)"},
    "positions": {
        "day": {"reading": "not addressed for neutral fixations; on neighbouring objects G_f is an observed throughput "
                           "(M-713) and recombination cannot compensate once selection acts (M-103)",
                "holds": "consistent with this record: clonality does not lower the neutral rate, so it gives no reason "
                         "to discount the LTEE figure on neutral grounds; the clonal-start ramp (M-103, M-917) and "
                         "beneficial sweeps under clonal interference (M-505, M-604) are other objects"},
        "critic": {"reading": "RF-25 (a question): concurrent clonal mutations exclude each other, recombining ones are "
                              "nearly independent, so the cars-on-a-road model is wrong; RF-28: neutral mutations fix or "
                              "are lost independently in sexual and asexual populations",
                   "holds": "RF-25's exclusion holds exactly (P(both) = 0 at r = 0) and recombination does make joint "
                            "fixation possible, but the expected rate is mu either way, so exclusion does not bear on a "
                            "neutral rate model (M-115); RF-28 holds as a rate statement (Reading 1: P_fix = 1/N at every r) "
                            "and fails as independence of fates in a clonal population (Reading 2)"},
    },
    "readings": {
        "RF-28 Reading 1 (rate)": "holds: marginal P_fix = 1/N for every r",
        "RF-28 Reading 2 (independent fates)": "fails at r = 0: P(both) = 0 apart, 1/N together; nearly independent only with recombination",
    },
    "notes": "Answer to the object's question: the clonal/recombining difference changes the correlation and clustering "
             "of neutral fixation events (in a clonal population fixations arrive in batches, all mutations on the "
             "lineage that becomes the common ancestor fixing together), not the expected substitution rate, which is "
             "N mu x 1/N = mu in both. Linearity of expectation needs only the marginals, which the martingale fixes at "
             "the starting frequency. Small-N exact values stand in for the general identity; they are not human or "
             "LTEE parameters. Literature candidate (Birky and Walsh 1988, effects of linkage on rates of molecular "
             "evolution) not held or verified; it is the 'papers' gap, not this record.",
})
