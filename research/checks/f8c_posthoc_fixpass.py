"""F8c fix pass: POST HOC arithmetic for review items C1-C5, D1-D3, K1 (REVIEW-R4-F8c-combined.md).

POST HOC. Written 2026-12-11 after the registered run (registration bd1ff93, outputs c3338be), after the
write-up R4-F8c.md and after the combined review, whose numbers this script was written to reproduce or
correct. Nothing here is registered; nothing here moves a verdict field. It reads only the committed
raw/f8c_m105.json (no simulation) and calls wf.diffusion_cond_fix_time (scipy quad), so it fits the
workstation limits (one process, seconds, well under 500 MB).

Already seen before writing (from the review): stated-base R1 move 20.0% at d = 0.80, 21.1% at 0.789;
Day's 14,648 x rho for both readings and both statistics: per-generation 14,655 (rho_C) / 14,342 (rho_obs),
hazard 16,168 (rho_C) / 16,004 (rho_obs); V1 rho_obs 5.5 / 24.6 / 29.5 SE above 1; s_gen / s = 0.7783;
deterministic hazard limit s / s_gen = 1.285; diffusion time at Ne 1e4, s 1.5e-4, p = 1/2N: 28,898
(35,857 if s were the homozygote coefficient, i.e. genic s/2).

What each side expects (stated before running, for the record):
- Day side: the hazard reading makes d act on s (s_gen close to d s), so the overlap factor is real and
  his; at strong selection the factor approaches 1/d. Under the stated base, the R1 move stays under 25%.
- Critic side: under the per-generation reading /d is double counting (V3 rho near 1); the neutral time is
  4 Ne_hat, not 4 Ne / d; Day's 14,648 at 2Ns = 3 is a deterministic formula outside its range.
- Audit expectation: every value above reproduces to the printed precision.
"""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # allow `python -I`
import wf

HERE = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(os.path.join(HERE, "results", "raw", "f8c_m105.json")))
C = J["analysis"]["cells"]
d_audit = J["meta"]["d"]
DAY_BASE, DAY_STATED, D_DAY = 14648.0, 18310.0, 0.80
s_day, Ne_day = 1.5e-4, 1e4

print("POST HOC (F8c fix pass). Inputs: raw/f8c_m105.json; wf.diffusion_cond_fix_time")
print(f"Day's base (2/s) ln(2 Ne s) = {2 / s_day * __import__('math').log(2 * Ne_day * s_day):.2f}; "
      f"18,310 / 14,648 = {DAY_STATED / DAY_BASE:.4f}")

# C1 / C5: R1 movement of the stated number when '/ d' is dropped
print("\n[C1/C5] R1 on the stated base (1 - d) and on the corrected base (1/d - 1)")
for lab, d in (("Day's stated d 0.80", D_DAY), (f"audit's d {d_audit:.4f}", d_audit)):
    print(f"  {lab}: stated base {100 * (1 - d):.1f}%; corrected base {100 * (1 / d - 1):.1f}%")

# C2 / C3: Day's number under both readings and both statistics
print("\n[C2/C3] 14,648 x rho, and how far Day's 18,310 lies from it")
for lab, cell in (("per-generation (V3_B100_2Ns3)", "V3_B100_2Ns3"), ("hazard (V1_B100_2Ns3)", "V1_B100_2Ns3")):
    for stat in ("rho_C", "rho_obs"):
        x = DAY_BASE * C[cell][stat]
        print(f"  {lab} {stat}={C[cell][stat]:.4f}: {x:,.0f} gen; 18,310 exceeds it by "
              f"{100 * (DAY_STATED / x - 1):.1f}% (corrected base), {100 * (1 - x / DAY_STATED):.1f}% (stated base)")

# D1 / K4: V1 cells against rho = 1 (Ne scaling with s taken as given)
print("\n[D1/K4] V1 cells against rho = 1 (Ne scaling alone, s as given)")
for cell in ("V1_B100_2Ns3", "V1_B100_2Ns30", "V1_B1000_2Ns300"):
    c = C[cell]
    se = c["rho_obs"] * c["se_rel"]
    print(f"  {cell}: rho_obs {c['rho_obs']:.4f}; z vs 1 = {(c['rho_obs'] - 1) / se:.1f}; "
          f"outside 5% of 1: {abs(c['rho_obs'] - 1) > 0.05}")
r = C["V1_B100_2Ns3"]["s_gen"] / C["V1_B100_2Ns3"]["s"]
r2 = C["V1_B100_2Ns30"]["s_gen"] / C["V1_B100_2Ns30"]["s"]
print(f"  s_gen / s = {r:.4f} (2Ns 3), {r2:.4f} (2Ns 30/300); audit d {d_audit:.4f}; "
      f"(s_gen/s)/d = {r / d_audit:.4f}; deterministic limit s/s_gen = {1 / r2:.4f} vs 1/d {1 / d_audit:.4f}")

# D2 / D3 / K5: strong-selection hazard cells against 1/d
print("\n[D2/D3] hazard cells at strong selection against 1/d (non-discriminating, no prediction)")
for cell in ("V1_B100_2Ns30", "V1_B1000_2Ns300"):
    c = C[cell]
    print(f"  {cell}: rho_obs {c['rho_obs']:.4f}; 1/d / rho_obs = {c['rho_D'] / c['rho_obs']:.4f}; "
          f"20 x rho_obs = {20 * c['rho_obs']:.1f} gen")
print(f"  20 x deterministic limit = {20 / r2:.1f} gen")

# C4: neutral half of M-105 (40,000 -> 50,000)
print("\n[C4] neutral conditional time from one copy (E2, N0 cell)")
m = [l for l in J["lines"] if l.startswith("E2 N0")][0]
ratio = float(re.search(r"t_fix/\(4 Ne_hat\) = ([0-9.]+)", m).group(1))
print(f"  t_fix / (4 Ne_hat) = {ratio:.4f} against Day's 1/d = {1 / D_DAY:.4f} (40,000 -> 50,000); "
      f"40,000 x ratio = {40000 * ratio:,.0f}")

# C6: diffusion conditional time at Day's own parameters
print("\n[C6] Kimura-Ohta conditional time, Ne 1e4, p = 1/2N")
t1 = wf.diffusion_cond_fix_time(Ne_day, s_day)
t2 = wf.diffusion_cond_fix_time(Ne_day, s_day / 2)
print(f"  genic s 1.5e-4: {t1:,.1f} gen ({t1 / DAY_BASE:.2f} x 14,648); s as homozygote coeff (genic s/2): {t2:,.1f}")
