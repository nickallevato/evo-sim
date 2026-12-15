#!/usr/bin/env python3
"""M-922 record (derivation): composition of the human-chimpanzee divergence as Day's 2026-11-26 post reports it.

Object: docs/research/math/objects.yaml M-922 (model-choice, derivation), variant of M-011 (bp against events). Source:
voxday.net "Response to the Cambridge Rate Equation" (2026-11-26), source map docs/research/math/sources/cre-2026-11-26.md;
held body text sources/raw/refresh-2026-11-29/p2/body.txt (gitignored, sha256 pinned). The post's table (HAL eight-ape
alignment, human against chimpanzee; Day's own accounting, not released): 38,758,644 bp single-base, 66,347,932 bp gaps
in aligned sequence, 191,235,478 bp human sequence with no chimpanzee alignment, total 296,342,054.

What this record settles: the post's arithmetic on its own data (sum, shares, the '1.386%' label, '87 percent', 'one-
tenth'), and how its counts sit against the two independent alignment counts the audit holds (R4-GAP07b-alignment on
hg38/panTro6, R4-GAP07t on T2T hs1/mPanTro3). What it does not settle: the HAL counts themselves (Day's data, not held)
and which unit a neutral substitution model should be scored against; that choice is M-011's, recorded here as two
readings. Closed forms only (stdlib).

Run: research/.venv/bin/python -I docs/research/math/records/M-922.py [--write]
Without --write it checks that M-922.json is current; --write saves it.
"""
import hashlib, json, pathlib, sys
from fractions import Fraction as Fr

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-12-15"
MAP = "docs/research/math/sources/cre-2026-11-26.md"
RAW = "refresh-2026-11-29/p2/body.txt"
RAW_SHA = "0c415dd4b0466b4bb627a80e39a8137cd6b836e8bf0f8c5639ec79464204ac15"
G7B = "research/checks/results/R4-GAP07b-alignment.md"
G7T = "research/checks/results/R4-GAP07t.md"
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
TABLE = held_raw(RAW, RAW_SHA, "Single-base differences (1.386%) 38,758,644 13.1% Gaps within aligned sequence 66,347,932 "
                               "22.4% Human sequence with no chimpanzee alignment 191,235,478 64.5% Total observed "
                               "divergence 296,342,054 100%")                                      # cre@L35-L47
LABEL = held(MAP, "Single-base differences (1.386%)")                                              # cre@L35
L_HAL = held_raw(RAW, RAW_SHA, "The genome length is the 3,054,815,472 base pairs of the HAL alignment")  # cre@L54
Q131 = held(MAP, "which is to say 13.1 percent of the observed genetic divergence")                 # cre@L31
Q87 = held(MAP, "He excluded the other 87 percent by fiat.")                                       # cre@L48
Q10 = held(MAP, "by measuring it against one-tenth of the genetic difference it needs to explain.")  # cre@L4
for q in (Q131, Q87, Q10):
    held_raw(RAW, RAW_SHA, q)
E7B_SNV = held(G7B, "| SNV differences | **37.77 M** |")                                            # GAP07b §0
E7B_IND = held(G7B, "| Indel events (chain gaps inside the net) | **4.30 M** |")
E7B_UNAL = held(G7B, "\"Unaligned\" is a statement about the two assemblies and the aligner; it is not a measurement of "
                     "sequence difference")                                                        # GAP07b §10 item 3
E7T_SNV = held(G7T, "| SNV columns | 37.77 M | **42.87 M** | +13.5% |")                             # GAP07t Results
E7T_UNAL = held(G7T, "Reference bp in blocks with no chimp row: 80.3 M.")

SNV, GAP, UNAL, TOT, L = 38_758_644, 66_347_932, 191_235_478, 296_342_054, 3_054_815_472
assert SNV + GAP + UNAL == TOT                                               # the table sums
shares = {k: Fr(v, TOT) for k, v in (("snv", SNV), ("gap", GAP), ("unal", UNAL))}
assert [round(float(100 * s), 1) for s in shares.values()] == [13.1, 22.4, 64.5]   # printed shares reproduce
excluded = 1 - shares["snv"]
assert round(float(100 * excluded)) == 87                                    # '87 percent': 86.92%
one_tenth_ratio = float(Fr(TOT, SNV))
near(one_tenth_ratio, 7.646, 0.001)                                          # 'one-tenth': the SNVs are 1/7.6 (13.1%)
snv_over_L = SNV / L
near(100 * snv_over_L, 1.269, 0.001)                                         # label 1.386% is not SNV / stated L
aligned_implied = SNV / 0.01386
near(aligned_implied, 2.796e9, 0.001e9)                                      # 1.386% fits only an unstated 2.796e9
label_on_L_err = 0.01386 / snv_over_L - 1
near(100 * label_on_L_err, 9.24, 0.01)
# against the audit's own counts (different assemblies; not Day's HAL alignment)
snv_vs_g7b, snv_vs_g7t = SNV / 37.77e6, SNV / 42.87e6
near(snv_vs_g7b, 1.0262, 1e-4)
near(snv_vs_g7t, 0.9041, 1e-4)
unal_vs_t2t = UNAL / 80.3e6
near(unal_vs_t2t, 2.3815, 1e-3)
# per-event bp: the 66.3 M gap bp against the 4.30-5.40 M indel events the audit counts
gap_bp_per_event = (GAP / 5.40e6, GAP / 4.30e6)

finish({
    "object": "M-922",
    "inputs": [
        {"name": "single-base bp", "value": SNV, "cite": "Day 11-26 post table cre@L35-L36 (speaker)"},
        {"name": "gap bp in aligned sequence", "value": GAP, "cite": "Day 11-26 post table cre@L38-L39 (speaker)"},
        {"name": "human bp with no chimp alignment", "value": UNAL, "cite": "Day 11-26 post table cre@L41-L42 (speaker)"},
        {"name": "total divergence bp", "value": TOT, "cite": "Day 11-26 post table cre@L45-L46 (speaker)"},
        {"name": "L (HAL alignment length)", "value": L, "cite": "Day 11-26 post cre@L54 (speaker)"},
        {"name": "SNV count hg38/panTro6", "value": 37.77e6, "cite": "R4-GAP07b-alignment §0 table"},
        {"name": "SNV columns and no-chimp-row bp, T2T", "value": [42.87e6, 80.3e6], "cite": "R4-GAP07t Results table"},
    ],
    "values": {
        "sum_reproduces": True,
        "shares_pct": {k: round(float(100 * v), 3) for k, v in shares.items()},
        "excluded_pct": round(float(100 * excluded), 3),
        "total_over_snv": round(one_tenth_ratio, 4),
        "snv_over_stated_L_pct": round(100 * snv_over_L, 4),
        "aligned_bases_implied_by_1p386": round(aligned_implied),
        "label_over_stated_L_minus_1_pct": round(100 * label_on_L_err, 2),
        "snv_over_gap07b": round(snv_vs_g7b, 4), "snv_over_gap07t": round(snv_vs_g7t, 4),
        "unaligned_over_t2t_no_chimp_row": round(unal_vs_t2t, 4),
        "gap_bp_per_indel_event_range": [round(x, 1) for x in gap_bp_per_event],
    },
    "positions": {
        "day": {"reading": "a point-mutation model that leaves out indels and unaligned sequence leaves 87% of the observed "
                           "bp difference unexplained, so the 296.3 M total is the target, not the SNV share",
                "holds": "on the post's own table the sum and shares reproduce and 87% is 86.9%; the 38.76 M SNVs sit "
                         "between the audit's independent counts (1.026x hg38/panTro6, 0.904x T2T), so the SNV row is "
                         "in line with other alignments"},
        "critic": {"reading": "bp of gapped or unaligned sequence are not per-site substitutions (M-011: one event can span "
                              "many bp); the SNV count, which includes ancestral polymorphism (M-219), is the comparable target",
                   "holds": "the 66.3 M gap bp come from 4.3-5.4 M indel events in the audit's counts (12-15 bp per event); "
                            "the 191.2 M unaligned bp is 2.38x the T2T no-chimp-row bp (80.3 M), and GAP07b calls "
                            "unaligned 'a statement about the two assemblies', not a measured difference"},
    },
    "readings": {
        "target_snv": "score a per-site substitution model against SNVs: 38.76 M (13.1% of the bp total)",
        "target_total_bp": "score it against all bp of difference: 296.3 M; the model then 'excludes 87%' by design",
        "choice": "which target is right is the M-011 unit question; this record does not choose",
    },
    "notes": "Two small label slips in the post, neither moving a number it uses: '(1.386%)' is 1.269% of the stated L "
             "(9.2% high), and fits only an unstated 2.796e9 aligned bases; 'one-tenth' (cre@L4) is 1/7.6 (13.1%), "
             "which the post itself states at cre@L31. The HAL counts are Day's accounting and are not recomputed "
             "(no HAL release held); the comparison counts are from other assemblies and differ in definition, so "
             "they bound the SNV row loosely and say nothing exact about the gap and unaligned rows.",
})
