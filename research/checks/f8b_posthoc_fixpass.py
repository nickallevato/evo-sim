"""F8b / M-506 fix pass: POST HOC arithmetic for review items C1, K2 and C3. Analytic, stdlib only.

Status: POST HOC. Written 2026-12-10 for the fix pass of R4-F8b.md, after the registered pre-check
(research/checks/f8b_m506_reachability.py, 836ab5c; output d76be26) and after the combined review
(REVIEW-R4-F8b-combined.md), which already printed the numbers below from an uncommitted scratch script.
So nothing here is blind: this script reproduces the reviewer's numbers from committed code and
records them. No band, call or verdict depends on them. Same bound and formulas as the registered
script (imported, not copied), so the two cannot drift.

What it prints
- C1: the bound at the registered argmax (Ne 500, T 25,000, mu_b 1e-6, s 0.009) when K_new = 10
  serial sweeps are counted as P * K_new loci, P in {1, 2, 5, 10}. Held text l.156-157:
  "K_new = (1 − F_sv) × K_total / P" (K_new is already divided by P).
- K2: the margin in supply units. P(all) = P_locus^K with P_locus = 1 - exp(-lam),
  lam = 2 Ne mu_b u (T - t_c) (bound A: t_c = 0). The lam needed for P(all) >= 0.05 is
  -ln(1 - 0.05^(1/K)); the factor is lam_needed / lam at the given cell.
- C3: Ne * u (the per-generation rate of eventually-fixing copies, over 2 mu_b) at s 0.009 for
  Ne 200..500, to show bound A rises with Ne on the claim's range.

Expectations (each side; both read the reviewer's numbers first)
- Reviewer (post hoc, REVIEW C1/K2): P = 2 at the argmax gives 1.32e-09; lam needed 1.351 (K 10),
  2.354 (K 30); lam at the argmax 0.446, so a factor of about 3.0 (2.7 at the s -> 0.01 edge,
  5.3 at K 30); at T 5,000 about 15x (K 10) to 26x (K 30). Ne*u at s 0.009: 3.57, 5.35, 7.14, 8.92.
- Day side expects the factor to be read as "supply must rise above the generous rate"; the critic
  side expects "a factor of 3 is within the range of target size". Neither reading is scored here.

Resources: one process, < 20 MB, < 1 s. Run locally:
    research/.venv/bin/python -I research/checks/f8b_posthoc_fixpass.py \
        > research/checks/results/raw/f8b_posthoc_fixpass.out
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from f8b_m506_reachability import u_fix, p_locus  # noqa: E402  (registered formulas)

THRESH = 0.05


def lam(ne, mu, s, T):
    return 2 * ne * mu * u_fix(ne, s) * T


def lam_needed(K):
    return -math.log(1 - THRESH ** (1 / K))


def main():
    print("# F8b fix pass, POST HOC. Not registered; reproduces review numbers from committed code.")
    arg = (500, 25000, 1e-6, 0.009)
    pa = p_locus(arg[0], arg[2], arg[3], arg[1], False)   # p_locus(ne, mu, s, T, use_tc)
    print(f"# C1 argmax (Ne, T, mu_b, s) = {arg}, P_locus_A = {pa:.4g}")
    for P in (1, 2, 5, 10):
        print(f"C1 P={P} loci={10 * P} P_all_A={pa ** (10 * P):.3g}")
    edge = (500, 25000, 1e-6, 0.01)
    pe = p_locus(edge[0], edge[2], edge[3], edge[1], False)
    print(f"C1 edge s=0.01 P=2 loci=20 P_all_A={pe ** 20:.3g}")

    print("# K2 lam_needed(K) for P(all) >= 0.05")
    for K in (10, 30):
        print(f"K2 lam_needed K={K} {lam_needed(K):.4g}")
    print("# K2 cells: Ne T mu_b s K lam factor=lam_needed/lam")
    for (ne, T, mu, s) in [(500, 25000, 1e-6, 0.009), (500, 25000, 1e-6, 0.01),
                           (500, 5000, 1e-6, 0.009), (500, 5000, 1e-6, 0.01),
                           (200, 25000, 1e-6, 0.009)]:
        for K in (10, 30):
            lm = lam(ne, mu, s, T)
            print(f"K2 {ne} {T} {mu:.0e} {s} {K} {lm:.4g} {lam_needed(K) / lm:.3g}")

    print("# C3 Ne*u at s = 0.009")
    for ne in (200, 300, 400, 500):
        print(f"C3 Ne={ne} Ne_u={ne * u_fix(ne, 0.009):.3g}")


if __name__ == "__main__":
    main()
