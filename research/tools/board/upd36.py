# 2026-12-12 (brief research/checks/briefs/L5d-fix-and-integrate.md, D-70): integrates L5d (review #117). No verdict value moves.
# R-a and R-b of claim C stay `contradicted` (scoped); s_L5 2e-3 not settled.
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd36.py ; then scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd36 applied' not in s and 'upd35 applied' in s

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old)
    s = s.replace(old, new)

rep("116 reviews done (#1-#116; L5c integrated 2026-12-12, no verdict value moves; L5d (Day's own s) not yet run; F8f Arm S and the Arm L extension running)",
    "117 reviews done (#1-#117; L5d integrated 2026-12-12, no verdict value moves; F8f Arm S and the Arm L extension running)")
new = '''  <p><b>#117, L5d (claim C rows R-a and R-b at Day's own s, s_L5 2e-3 = Q44's s_Day 1e-3): no verdict value moves; R-a and R-b stay <code>contradicted</code> (scoped). Between the sides.</b> Review: 0 BLOCKER, 0 MAJOR, 5 MINOR, 12 NOTE; every number reproduces. 2e-3 is <b>not settled</b> (independent sweeps): the base and ci99 labels are CRITIC under every reading, but under the gy20 generation-time sensitivity two readings are MIXED (Rd-S: the breach is at the Monte Carlo upper limit, point estimate 0.80; Rd-P-90: the breach is in the bound itself, point estimate 1.44). No simulated event exists in the explicit count; the MIXED labels come from the bound, not from events. For Day: at Q44's own s the audit cannot certify the zero as the expectation, the cell nearest his parameters (N_e 10,000, 20 y) defeats settlement under two readings, and R-b stays <code>contradicted</code> only because 3e-3 is unsettled. For critics: every base label is CRITIC with margins of 8.7x to 1.4e4x, no cell has an event, and the explicit count and the C1a formula are about 0 at Q44's s. The audit's own errors: cell-level projections 2.3x to 100x too high, and the bound is loose, so neither side should read MIXED as events or CRITIC as tight. C, C1, C1a and PH-2 do not move.</p>
'''
rep('  <p><b>#115 and #116, L5c', new + '  <p><b>#115 and #116, L5c')
rep('<!-- upd35 applied 2026-12-12 -->', '<!-- upd36 applied 2026-12-12 -->\n<!-- upd35 applied 2026-12-12 -->')
open(p, 'w').write(s)
print('upd36 applied')
