"""F8b / M-506 reachability pre-check (ST-05), analytic only. D-45, brief owner-D45-team.md.

Purpose
-------
Before any M-506 simulation is registered (compute-manifest.md sec. 7), show
whether BOTH sides' bands can be reached by a simulated outcome inside claim
E2's own parameter ranges. This file registers no check and runs no simulation.
It computes an upper bound and prints it. If the critic band is unreachable,
F8b stops here (brief: "If they cannot both be reached, stop and report").

Bands (compute-manifest.md sec. 7, M-506)
- Day-side: simulated completion of K_new sweeps exceeds T at s < 0.01 for K_new >= 10.
- Critic-side: completion falls below T at s < 0.01 for K_new of 10-30.

Claim's own ranges (Z23034852, sha256 of local text
94cc90f4000e84d6747712d02d89ffddb4a213a24df267cc4bd762a54d226dee)
- Ne = 500 (Table 1b, sec. 2.1 l.86), also 200 (Scenario 1, l.222).
- T = 5,000 (Table 1b), also 3,333 (Scenario 3) and 25,000 (Scenario 1, l.222).
- mu_b = 1e-8 "typical" to 1e-6 "generously high" per locus per generation (sec. 2.1, l.90-94).
- K_new = 10-30 (manifest band), new mutations only (hard sweeps).
- s < 0.01 for the bands; s up to 0.1 printed for context.

Model of the bound (generous to the critic side)
- Each locus receives new beneficial copies as a Poisson stream, 2 Ne mu_b per generation
  (genic selection, 2Ne gene copies, the B0.4 convention).
- A copy fixes with Kimura probability u = (1 - e^{-2s}) / (1 - e^{-4 Ne s}).
- A locus is complete by T only if an eventually-fixing copy arises by T - t_c, where t_c is
  the conditional sweep time. Bound A ignores t_c (t_c = 0, most generous);
  bound B uses the stochastic asymptote t_c = (2/s)(ln(4 Ne s) + gamma) (RESULTS.md B0.4).
- P_locus = 1 - exp(-2 Ne mu_b u (T - t_c)).
- Loci independent (free recombination; linkage and interference only lower it):
  P(all K_new loci complete by T) = P_locus ** K_new. Expected completed loci = K_new * P_locus.

Pre-registered reading (written before the numbers were printed)
- Critic band reachable iff, for some (Ne, T, mu_b) in range, s < 0.01 and K_new >= 10,
  bound A gives P(all complete) >= 0.05 (a 20-replicate run would then see it at least once
  with fair odds). Otherwise unreachable, and the Day band is the predetermined outcome.
- Prediction: unreachable; the largest bound-A value at s < 0.01, K_new = 10 is below 1e-3.

Resources: one process, < 50 MB, < 1 s. Run locally:
    research/.venv/bin/python -I research/checks/f8b_m506_reachability.py \
        > research/checks/results/raw/f8b_m506_reachability.out
"""
import math

GAMMA = 0.5772156649015329


def u_fix(ne, s):
    return -math.expm1(-2 * s) / -math.expm1(-4 * ne * s)


def t_cond(ne, s):
    return (2 / s) * (math.log(4 * ne * s) + GAMMA)


def p_locus(ne, mu, s, T, use_tc):
    window = T - (t_cond(ne, s) if use_tc else 0.0)
    if window <= 0:
        return 0.0
    return -math.expm1(-2 * ne * mu * u_fix(ne, s) * window)


def main():
    nes = [500, 200]
    Ts = [5000, 3333, 25000]
    mus = [1e-8, 1e-7, 1e-6]
    ss = [0.005, 0.009, 0.01, 0.05, 0.1]
    Ks = [10, 30]
    print("# F8b M-506 reachability bound. Columns: Ne T mu_b s u_fix t_c "
          "P_locus_A P_locus_B K E_done_A P_all_A P_all_B")
    worst_critic = (0.0, None)
    for ne in nes:
        for T in Ts:
            for mu in mus:
                for s in ss:
                    pa = p_locus(ne, mu, s, T, False)
                    pb = p_locus(ne, mu, s, T, True)
                    for K in Ks:
                        alla, allb = pa ** K, pb ** K
                        print(f"{ne} {T} {mu:.0e} {s} {u_fix(ne, s):.5f} {t_cond(ne, s):.0f} "
                              f"{pa:.4g} {pb:.4g} {K} {K * pa:.3g} {alla:.3g} {allb:.3g}")
                        if s < 0.01 and alla > worst_critic[0]:
                            worst_critic = (alla, (ne, T, mu, s, K))
    print(f"# max bound-A P(all K_new done by T) at s < 0.01, K_new >= 10: "
          f"{worst_critic[0]:.3g} at (Ne, T, mu_b, s, K) = {worst_critic[1]}")
    reach = worst_critic[0] >= 0.05
    print(f"# critic band reachable (threshold 0.05): {reach}")
    print(f"# prediction (max < 1e-3): {'hit' if worst_critic[0] < 1e-3 else 'miss'}")


if __name__ == "__main__":
    main()
