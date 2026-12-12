# 2026-12-12 (brief research/checks/briefs/F8f-S-integrate.md, D-70, D-71): integrates F8f Arm S (review #118) and the D-54 check of the F2/Gc ruling (review #119). No verdict value moves.
# F2 and Gc external stay `contested`, reading-dependent; MA-33 resolved by D-71.
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd37.py ; then scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd37 applied' not in s and 'upd36 applied' in s

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old)
    s = s.replace(old, new)

rep("117 reviews done (#1-#117; L5d integrated 2026-12-12, no verdict value moves; F8f Arm S and the Arm L extension running)",
    "119 reviews done (#1-#119; F8f Arm S and the F2/Gc ruling check integrated 2026-12-12, no verdict value moves)")
new = '''  <p><b>#118 and #119, F8f Arm S (soft selection at N = 1e4) and the check of the F2 and Gc ruling: no verdict value moves; F2 and Gc external stay <code>contested</code>, reading-dependent. Between the sides.</b> Arm S review #118: 0 BLOCKER, 1 MAJOR, 4 MINOR, 5 NOTE on correctness; every number reproduces. On one 36.8 M line every family (s 0.003, 0.01, 0.03 and the exponential DFE) shows no collapse to half the independent-sites throughput under either count reading; the model crosses 0.5 only at 12.8 to 20.4 times Day's 230. For critics: the audit's own falsifier is met at the N closest to human on this grid, and the reading that was untested at N 1000 now passes. For Day: interference is real and grows with load and s, N 1e4 lowers throughput slightly in his direction, the Day band exists on a short map, and under the segregating-loci reading the count support from the hard-selection arm favours him, via the cost of selection. Under that reading the Day band was not shown reachable in-run, so that move stays comment-only. The two criteria of rule RD pick different readings, so the owner's answer to MA-33 (D-71, 2026-12-12: record both, neither sets the field) leaves the value where it is. The check of the ruling (review #119): upheld with changes, 0 BLOCKER, 2 MAJOR, 2 MINOR, 2 NOTE. Open: a registered Day-band control under the segregating-loci reading at N 1e4.</p>
'''
rep('  <p><b>#117, L5d', new + '  <p><b>#117, L5d')
rep("The L-N move is held, applied symmetrically, until Arm S is written up; the F2 and Gc decision is taken once for F8f as a whole. Record only.</li>",
    "The L-N move is held, applied symmetrically; the F2 and Gc decision was taken once for F8f as a whole after Arm S (review #118; value unchanged, D-71). Record only.</li>")
rep('<span class="chip s-run">proposal (m\'), held</span>', '<span class="chip s-ok">resolved by D-71 (record both, neither)</span>')
rep('<!-- upd36 applied 2026-12-12 -->', '<!-- upd37 applied 2026-12-12 -->\n<!-- upd36 applied 2026-12-12 -->')
open(p, 'w').write(s)
print('upd37 applied')
