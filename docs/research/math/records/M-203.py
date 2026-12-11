#!/usr/bin/env python3
"""M-203 record (lookup): mean neutral fixation time 4 Ne and Day's pipe lengths 228,000 and 29 billion.

Object: docs/research/math/objects.yaml M-203 (parameter, lookup). The value 4 Ne is quoted from
Kimura & Ohta 1969 (B7b q1). Day's two applications (blog 2026-10-01 para 31, B1d q2 and q3) are
recomputed: 228,000 reproduces with Wright's Ne = (4N - 2)/(Vk + 2) at Vk = 5 (HL Table 1, claim file
B1d); 29 billion does not reproduce at the same Ne/N. The record also gives T/4Ne for the 252,000-
generation window at the Ne values in play (justatest90's condition, B5f q2). Inputs carry their
quote id, claim file or parameters.yaml key; held() checks each quote verbatim.

Reproduce (D-45 F2, 2026-12-10): the record asserts Kimura & Ohta 1969's own equations and numbers, each quote
checked verbatim by held_raw() against the held text (sources/raw/sources/manual/KimuraOhta1969.txt, pdftotext of the
user-downloaded PMC PDF, sha256 pinned; gitignored, so where it is absent the quotes are reported unchecked on stdout
and the arithmetic still runs). The text is OCR-noisy ("4N," for 4Ne, "lo4" for 10^4); quotes keep it as printed.
Eq. 14 t1(p) = -(1/p) 4Ne (1-p) ln(1-p) and its limit Eq. 15 t1(0) = 4Ne; the single-copy value p = 1/(2N) "very
close to 4Ne"; the mean time to loss 2 (Ne/N) ln(2N) = 1.6 ln(2N) at Ne/N = 0.8, "about 16" at N = 10^4.

Run: research/.venv/bin/python -I docs/research/math/records/M-203.py [--write]
Without --write it checks that M-203.json is current; --write saves it.
"""
import hashlib, json, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
DATE = "2026-12-10"
QL = "docs/research/sources/quotes-literature.md"
CL = "docs/research/claims/"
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


def wright(n, vk):
    return (4 * n - 2) / (vk + 2)


# ---- inputs -------------------------------------------------------------------------------
KO15 = held(QL, "a single mutant gene, if it is selectively neutral, takes about 4Ne generations until fixation "
                "in a population of effective size Ne.")                       # B7b q1, K&O 1969 p.770
KO_NN = held(CL + "B7b-kimura-ohta-1969-4ne-and-fraction-1-over-2n.md",
             "Since the ratio Ne/N is around 0.8 in man (CROW 1954)")         # B7b q3
D228 = held(CL + "B1d-full-but-short-pipe-revision.md",
            "Back then, at the ancestral census of ~100,000, the pipe was 4Nₑ ≈ 228,000 generations long.")  # B1d q2
D29B = held(CL + "B1d-full-but-short-pipe-revision.md", "At census 8 billion, it’s 29 billion generations long.")  # B1d q3
VK5 = held(CL + "B1d-full-but-short-pipe-revision.md", "human Vₖ = 5 in its Table 1")
D228F = held(CL + "B1d-full-but-short-pipe-revision.md",
             "At the time of the CHLCA split, we can assume that it was full and 228,000 generations long")  # Q160
JT = held(CL + "B5f-reddit-9-7-million-haploid.md", "It needs the elapsed time to be long compared with the fixation time.")
JT_RANGE = held(CL + "B5f-reddit-9-7-million-haploid.md", "(\"40,000–132,000 generations\")")
PY_B1D = held(PY, "day_b1d_implied: {value: 5.7e4")
PY_YOO = held(PY, "yoo_2025_HCB: {value: 1.98e5")
PY_NE = held(PY, "Ne_modern_human: {value: 1.0e4")

# ---- Day's 228,000 at census 100,000 (Vk = 5) ----------------------------------------------
ne_anc = wright(100_000, 5)
near(ne_anc, 57_142.6, 0.1)
pipe_anc = 4 * ne_anc
near(pipe_anc, 228_570, 1)
assert abs(pipe_anc - 228_000) / 228_000 < 0.003        # stated 228,000 is 0.25% below: rounding
ratio = ne_anc / 100_000
near(ratio, 0.5714, 0.0001)
near(4 * wright(1_000_000, 5), 2_285_714, 1)            # "2.28 million" at census 1e6 (B1d audit)

# ---- Day's 29 billion at census 8e9 ---------------------------------------------------------
pipe_same_ratio = 4 * wright(8e9, 5)
near(pipe_same_ratio, 1.8286e10, 0.0001e10)             # same Ne/N gives 1.83e10
gap = 29e9 / pipe_same_ratio
near(gap, 1.586, 0.001)                                 # stated figure is 1.59x the same-ratio value
ne_needed = 29e9 / 4
near(ne_needed / 8e9, 0.906, 0.001)                     # 29 billion needs Ne ~ 0.91 N
pipe_ko = 4 * 0.8 * 8e9                                  # K&O's Ne/N = 0.8 in man, for comparison
near(pipe_ko, 2.56e10, 1)
near(29e9 / pipe_ko, 1.133, 0.001)

# ---- elapsed time against 4 Ne (justatest90's condition) -------------------------------------
T = 252_000
win = {ne: T / (4 * ne) for ne in (10_000, 33_000, 57_143, 198_000)}
near(win[10_000], 6.3, 1e-9)
assert 4 * 10_000 == 40_000 and 4 * 33_000 == 132_000   # justatest90's 40,000-132,000
near(win[33_000], 1.909, 0.001)
near(win[57_143], 1.1025, 0.0001)                        # Day's ancestral pipe vs the window
near(win[198_000], 0.318, 0.001)                         # Yoo HCB Ne: window shorter than 4Ne
assert T - 228_000 == 24_000

# ---- reproduce: Kimura & Ohta 1969's own equations and numbers (D-45 F2) ---------------------------
KO, KO_SHA = "sources/manual/KimuraOhta1969.txt", "94bf13e8085e06528750f841a688103f6d3ff06787bc8d3805540ab0e410de12"
K_EQ14 = held_raw(KO, KO_SHA, "ti (P) = - - (4Ne ( 1-p) loge ( 1-p) }. (14)")           # p.765, Eq. 14 (OCR)
K_EQ15 = held_raw(KO, KO_SHA, "At the limit of p + 0, we have - ti (0) = 4Ne. (15)")      # p.765, Eq. 15
K_SHOW = held_raw(KO, KO_SHA, "This shows that an originally rare mutant gene in a population of effective size N , takes "
                              "about 4Ne generations until it spreads to the whole population if we disregard the cases "
                              "in which such a gene is eventually lost from the population.")         # p.766
K_P1 = held_raw(KO, KO_SHA, "If N is large, this is very close to 4N,, the value given asyl(0) in (15).")  # p.769
K_CONF = held_raw(KO, KO_SHA, "thus confirming the result given in (15).")                  # p.770 (series check)
K_LOSS = held_raw(KO, KO_SHA, "Since the ratio N,/N is around 0.8 in man (CROW1954), a single mutant gene which appeared "
                              "in a human population will be lost from the population on the average in about 1.6 "
                              "log,2N generations. If N = lo4, this amounts to about 16")                # p.770
K_SUM = held_raw(KO, KO_SHA, "It was shown that a single mutant gene, if it is selectively neutral, takes about 4N, "
                             "generations until fixation in a population of effective size Ne.")      # Summary p.770
K_MOM = held_raw(KO, KO_SHA, "we have studied the average (i.e., the first moment) of the length of time until fixation")
assert "4N, generations" in K_SUM and "4Ne generations" in KO15                          # quotes-literature reads "4N," as "4Ne"


def t1(p, ne):
    """Eq. 14: mean generations to fixation, conditional on fixation, neutral, initial frequency p."""
    return -(1 / p) * 4 * ne * (1 - p) * math.log1p(-p)


for ne in (1e4, 57_143, 2e9):
    near(t1(1e-12, ne) / (4 * ne), 1.0, 1e-9)                                            # Eq. 15: limit p -> 0 is 4Ne
single_copy = {n: t1(1 / (2 * n), 0.8 * n) / (4 * 0.8 * n) for n in (1e4, 1e5, 8e9)}
near(single_copy[1e4], 1 - 1 / (4 * 1e4), 1e-8)                                          # 0.999975: "very close to 4Ne"
assert all(1 - 1e-4 < v < 1 for v in single_copy.values())
loss = {n: 2 * 0.8 * math.log(2 * n) for n in (1e4, 1e5, 8e9)}                           # 2 (Ne/N) ln(2N) = 1.6 ln(2N)
near(loss[1e4], 15.85, 0.01)
assert round(loss[1e4]) == 16                                                            # "about 16"
near(loss[1e5], 19.53, 0.01)
near(loss[8e9], 37.59, 0.01)
pipe_ko_anc = 4 * 0.8 * 100_000
assert pipe_ko_anc == 320_000                                                            # K&O's 0.8 at census 1e5
near(228_000 / pipe_ko_anc, 0.7125, 1e-9)
near(29e9 / pipe_ko, 1.133, 0.001)                                                       # Day's two pipes bracket K&O's 0.8
assert ratio < 0.8 < ne_needed / 8e9

finish({
    "object": "M-203",
    "inputs": [
        {"name": "mean conditional fixation time", "value": "4 Ne", "cite": "B7b q1 (Kimura & Ohta 1969 p.770, Eq. 15); quotes-literature KimuraOhta1969"},
        {"name": "K&O Ne/N in man", "value": 0.8, "cite": "B7b q3"},
        {"name": "Day ancestral pipe", "value": "census ~100,000, 4Ne ~ 228,000", "cite": "B1d q2 (blog 2026-10-01 para 31); Q160"},
        {"name": "Day modern pipe", "value": "census 8e9, 29 billion", "cite": "B1d q3 (para 31)"},
        {"name": "Vk", "value": 5, "cite": "claim file B1d audit (Z22129121 Table 1)"},
        {"name": "Ne values for T/4Ne", "value": [1e4, 3.3e4, 57_143, 1.98e5], "cite": "parameters population.Ne_modern_human, Ne_ancestral_hc.day_b1d_implied, yoo_2025_HCB; B5f (justatest90 40,000-132,000)"},
    ],
    "values": {
        "Ne_anc_vk5": g(ne_anc), "pipe_anc": g(pipe_anc), "Ne_over_N": g(ratio),
        "pipe_8e9_same_ratio": g(pipe_same_ratio), "stated_29e9_over_same_ratio": g(gap),
        "Ne_over_N_needed_for_29e9": g(ne_needed / 8e9), "pipe_8e9_KO_0.8": pipe_ko,
        "T_over_4Ne": {str(k): g(v) for k, v in win.items()},
    },
    "positions": {
        "day": {"pipe_anc": 228_000, "reproduces_with_vk5": True, "pipe_8e9_stated": 29e9,
                "reproduces_same_ratio": False},
        "critic": {"4Ne_accepted": True, "pipe_8e9_same_ratio": g(pipe_same_ratio),
                   "window_long_vs_4Ne_only_if_Ne_small": {"Ne_1e4": 6.3, "Ne_1.98e5": g(win[198_000])}},
    },
    "notes": "4 Ne is the textbook mean (both sides accept it). 228,000 reproduces (Vk = 5 is an implicit input). "
             "29 billion is 1.59x the value at the same Ne/N and needs Ne = 0.91 N; K&O's 0.8 would give 2.56e10. "
             "The 252,000-generation window is long against 4Ne only for Ne near 1e4.",
    "reproduces": {
        "paper": "KimuraOhta1969 (sources/raw/sources/manual/KimuraOhta1969.txt, sha256 94bf13e8...e0de12; PDF 80694ab2...299fc5)",
        "Eq14_Eq15": {"locator": "p.765, Eq. 14 t1(p) = -(1/p) 4Ne (1-p) ln(1-p); Eq. 15 t1(0) = 4Ne",
                      "limit_over_4Ne": 1.0},
        "single_copy": {"locator": "p.769: p = 1/(2N), 'very close to 4Ne' (Ne/N = 0.8)",
                        "t1_over_4Ne": {str(k): round(v, 8) for k, v in single_copy.items()}},
        "time_to_loss": {"locator": "p.770: Ne/N around 0.8 in man, about 1.6 ln(2N), 'about 16' at N = 1e4",
                         "generations": {str(k): round(v, 2) for k, v in loss.items()}},
        "Ne_over_N_0.8_pipes": {"locator": "p.770 (Ne/N 0.8, CROW 1954)", "census_1e5": pipe_ko_anc, "census_8e9": pipe_ko,
                                "day_ratios": {"228000": g(ratio), "29e9": g(ne_needed / 8e9)}},
        "moments": {"locator": "p.770: first moment only", "variance_given": False},
    },
    "reproduce_notes": "K&O's Eq. 14 tends to 4Ne (Eq. 15), and at one new copy the mean is 0.99998 of 4Ne at N = 1e4, so "
                       "4Ne as the conditional mean is the paper's own result (both sides accept it). Their 'about 16' "
                       "generations to loss reproduces (15.85). The paper gives Ne/N about 0.8 in man; Day's two pipes "
                       "imply 0.571 (228,000 at census 1e5) and 0.906 (29e9 at 8e9), on either side of it: K&O's 0.8 gives "
                       "320,000 and 2.56e10 (Day side: his figures are within 0.71-1.13x of the paper's ratio; critic side: "
                       "the two figures do not use one Ne/N). The paper's 4Ne treats Ne as a fixed parameter of the diffusion "
                       "and gives the mean only, no spread. The OCR text prints '4N,' where quotes-literature has '4Ne'; "
                       "B7b's p.769 locator for the 0.8 and 1/2N sentences is p.770 in the held text.",
})
