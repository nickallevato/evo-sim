#!/usr/bin/env python3
"""M-933 record (derivation): fixation counts as a distance between human groups and an ape (Day, 2026-12-06).

Object: docs/research/math/objects.yaml M-933 (model-choice). Source: voxday.net "Naughty Science" (2026-12-06), source
map docs/research/math/sources/naughty-2026-12-06.md; held body text sources/raw/refresh-2026-12-06/naughty/body.txt
(gitignored, sha256 pinned below). The post states no number and cites no data ("I haven't done any work on this
front"), so there is nothing of Day's to recompute. What can be settled without per-group data is the maths of the
three readings of 'closer' (rule RD):

(a) fixed differences since the human-chimpanzee split (sites where every human carries an allele the ape lacks): one
    count for the whole species, so it is identical for every human group by definition; no group is closer or farther.
(b) a genome's (or a group's mean) distance to the ape over all sites: d(X,C) = F + h(X), where F is the shared fixed
    count and h(X) counts human-polymorphic sites where X carries the non-ape allele. So groups differ only through
    polymorphic sites, and by the triangle inequality |d(X,C) - d(Y,C)| <= d(X,Y) for any genomes X, Y (averaged over
    pairs, the group means differ by at most the mean between-group distance d_XY). Under equal per-lineage rates the
    expected d(X,C) is the same for every human lineage (equal time since the split, k = mu per lineage, M-209).
(c) PCA or allele-frequency distance among human groups: a different quantity with no ape term.
Illustration with held parameters: pi_human 8.8e-4 (Zhao 2000, one 10-kb locus) against the 1.23% SNV divergence
(CSAC 2005): two human haplotypes differ at 7.2% of the human-chimp distance, so their distances to the chimpanzee can
differ by at most that. The between-group d_XY and any measured per-group distances to an ape are not looked up here
(the object's papers/search gaps). Exhaustive check of the identity and the bound on all 3-sequence sets of binary
strings of length 6 (stdlib; under a second).

Run: research/.venv/bin/python -I docs/research/math/records/M-933.py [--write]
Without --write it checks that M-933.json is current; --write saves it.
"""
import hashlib, json, pathlib, sys
from itertools import product

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-12-15"
MAP = "docs/research/math/sources/naughty-2026-12-06.md"
RAW = "refresh-2026-12-06/naughty/body.txt"
RAW_SHA = "38666fba4b2bfeefb8c0f7ecd6d84078d74770eae56e2c3c7b539908a90a3974"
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
Q_L2 = "it’s only a matter of time before we start to learn the precise genetic distance between the various human sub-species"
Q_L3 = ("I don’t see how it is even remotely possible for sub-Saharans to be closer to chimpanzees or orangutans than "
        "central Asians or Scandinavians due to the known number of different fixations; I don’t know what “PCA "
        "distance by cluster” even means.")
Q_NONE = "I haven’t done any work on this front"
for q in (Q_L2, Q_L3):
    held(MAP, q); held_raw(RAW, RAW_SHA, q)
held(MAP, Q_NONE); held_raw(RAW, RAW_SHA, Q_NONE)
P_PI = held(PY, "pi_human_pairwise: {value: 8.8e-4")
P_DIV = held(PY, "csac_2005_total: {value: 0.0123, source: CSAC2005, verified: true}")


def ham(x, y):
    return sum(a != b for a, b in zip(x, y))


# exhaustive: two human haplotypes X, Y and an ape C, binary sites, length 6
LEN = 6
seqs = list(product((0, 1), repeat=LEN))
n_checked = 0
for X in seqs:
    for Y in seqs:
        for C in seqs:
            fixed = sum(1 for i in range(LEN) if X[i] == Y[i] != C[i])              # sites where both humans differ from C
            hx = sum(1 for i in range(LEN) if X[i] != Y[i] and X[i] != C[i])         # polymorphic sites, X off the ape
            hy = sum(1 for i in range(LEN) if X[i] != Y[i] and Y[i] != C[i])
            assert ham(X, C) == fixed + hx and ham(Y, C) == fixed + hy               # d = F + h, F shared (reading a)
            assert abs(ham(X, C) - ham(Y, C)) <= ham(X, Y)                          # triangle bound (reading b)
            n_checked += 1
assert n_checked == 2 ** (3 * LEN)

# group means: the bound survives averaging over pairs (small exhaustive check: groups of two haplotypes)
seqs4 = list(product((0, 1), repeat=4))
C0 = (0, 0, 0, 0)
gm = 0
for g1 in product(seqs4, repeat=2):
    for g2 in product(seqs4[:6], repeat=2):
        mean1 = sum(ham(x, C0) for x in g1) / 2
        mean2 = sum(ham(y, C0) for y in g2) / 2
        dxy = sum(ham(x, y) for x in g1 for y in g2) / 4
        assert abs(mean1 - mean2) <= dxy + 1e-12
        gm += 1

# illustration with held parameters
pi_h, div = 8.8e-4, 0.0123
rel = pi_h / div
near(rel, 0.0715, 1e-4)                                                              # <= 7.2% of the distance to chimp

finish({
    "object": "M-933",
    "inputs": [
        {"name": "Day's statement (no number, no data)", "value": None, "cite": "Day 12-06 post nau@L2, nau@L3 (speaker)"},
        {"name": "human pairwise diversity pi", "value": pi_h, "cite": "parameters.yaml population.pi_human_pairwise (Zhao 2000 abstract; one locus)"},
        {"name": "human-chimp SNV divergence", "value": div, "cite": "parameters.yaml divergence.snv_divergence_fraction.csac_2005_total (CSAC 2005)"},
    ],
    "values": {
        "reading_a_fixed_differences_same_for_every_group": True,
        "reading_b_bound": "|d(X,C) - d(Y,C)| <= d(X,Y); group means differ by at most the mean between-group distance",
        "reading_b_expected_difference_equal_rates": 0,
        "pi_over_divergence": round(rel, 4),
        "exhaustive_triples_checked": n_checked, "exhaustive_group_pairs_checked": gm,
    },
    "readings": {
        "a: fixed differences since the split": "one species-wide count; identical for every group, so no group is closer "
                                                "(Day's 'not remotely possible ... closer' holds; his expectation that groups "
                                                "differ in this distance does not)",
        "b: per-genome or group-mean distance to the ape, all sites": "differs only at human-polymorphic sites, bounded by the "
                                                "between-group distance (pi-scale: <= ~7% of the chimp distance on the held "
                                                "pi); expected difference 0 under equal per-lineage rates; any measured sign "
                                                "is a lookup not made here",
        "c: PCA / allele-frequency distance among humans": "a different quantity with no ape term",
        "most_defensible_for_nau@L3": "a (the post names 'the known number of different fixations')",
    },
    "positions": {
        "day": {"reading": "fixations are the unit of distance, so each group's distance to an ape is a measurable number",
                "holds": "per-genome distances to an ape are computable now (nau@L2); on reading (a) no group can be closer "
                         "to the chimpanzee than another by fixation count, so 'sub-Saharans closer' is excluded on it"},
        "critic": {"reading": "fixed differences since the split are shared by all humans; groups differ in distance to an ape "
                              "only through within-human variation; PCA distance is an allele-frequency measure",
                   "holds": "d = F + h with F shared: exact; the difference between groups is bounded by between-group "
                            "distance (pi-scale, about 7% of the chimp distance) and is 0 in expectation under equal rates; "
                            "so fixations cannot make human groups differ much in distance to an ape, which cuts against "
                            "the post's expectation (P2) of large group differences on that measure"},
    },
    "notes": "Settled as a derivation; the object was mapped as a lookup, but the readings' maths needs no per-group "
             "data. The per-group measured distances to an ape and the between-group d_XY are not held and not looked "
             "up (papers/search gaps). The pi used is a one-locus estimate (Zhao 2000); it illustrates the scale and "
             "sets no verdict. The object has no node (used_by is empty); nothing here moves a verdict field.",
})
