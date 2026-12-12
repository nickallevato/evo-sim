# 2026-12-12 (brief research/checks/briefs/L5c-integrate.md, D-70): integrates L5c (reviews #115 and #116). No verdict value moves.
# R-a and R-b of claim C stay `contradicted` (scoped); K-3 recorded with both positions, not ruled; L5d not yet run.
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd35.py ; then scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd35 applied' not in s and 'upd34 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('113 reviews done (#1-#113; L5c in fix, rerun running on na-workhorse (6 of 38 cells at 22:10 UTC); F8f Arm S and the Arm L extension running)',
    '116 reviews done (#1-#116; L5c integrated 2026-12-12, no verdict value moves; L5d (Day\'s own s) not yet run; F8f Arm S and the Arm L extension running)')
rep('Running: L5c in fix (post hoc rerun on na-workhorse, collection next session); F8f Arm S and the Arm L extension.',
    'Running then: L5c in fix (post hoc rerun on na-workhorse; integrated 2026-12-12, upd35); F8f Arm S and the Arm L extension.')
rep('L5c: in fix, rerun running.</p>', 'L5c: in fix, rerun running (then; integrated 2026-12-12, upd35).</p>')
rep('<li><b>L5c</b> (PH-2 stage 2, explicit two-locus simulation): <b>in fix, rerun running on na-workhorse (6 of 38 cells at 22:10 UTC).</b> The combined review (3103a15) has 1 BLOCKER, accepted: the bound omits the 7,500 BP date of the pooled Neolithic sample. A post hoc (not blind) two-date rerun of all 38 cells was launched on na-workhorse (dc15167, 532d7fd). No values are stated here until the rerun is written up and reviewed.</li>',
    '<li><b>L5c</b> (PH-2 stage 2, explicit two-locus simulation): <b>integrated 2026-12-12 (reviews #115 and #116); no verdict value moves.</b> The combined review (3103a15) had 1 BLOCKER, accepted: the registered bound omitted the 7,500 BP date of the pooled Neolithic sample. The post hoc (not blind) two-date rerun of all 38 cells is the headline (see the section on reviews #115 and #116 below).</li>')
new = '''  <p><b>#115 and #116, L5c (PH-2 stage 2, claim C rows R-a and R-b): no verdict value moves; R-a and R-b stay <code>contradicted</code> (scoped). Between the sides.</b> #115 (registered run): 1 BLOCKER, 2 MAJOR, 3 MINOR, 3 NOTE. #116 (D-54 check of the post hoc two-date rerun): 0 BLOCKER, 2 MAJOR, 4 MINOR, 4 NOTE. s in L5 units, s_L5 = 2 s_Day. At s_L5 1e-3 (s_Day 5e-4) the count is settled CRITIC for independent sweeps under every reading; 3e-3 is unsettled; 1e-2 is settled MIXED (not distinguishable from about one event). Q44's own s (s_L5 2e-3) is not in the grid, so R-a is not settled at Day's value; L5d (a registered cell set at that s) has not been run. For Day: the registered bound was invalid in the critics' favour, the corrected bound leaves 3e-3 unsettled and 1e-2 MIXED, and every CRITIC label holds for independent sweeps only. For critics: at 1e-3 every reading bounds the count far below 1, and PH-2's four bracket figures are excluded under the model's LD law (a law-free bound excludes Gravel and Nelson only); under the registered mirror rule any settlement at 3e-3 would give <code>contested</code> (scoped) for R-b. K-3 (the registered mapping of MIXED to <code>contested</code>): the registered mapping governs, because changing it after seeing results would be post hoc; the critic objection and the Day-side mirror objection are recorded side by side, not ruled. The audit's own errors: the one-date bound, an unregistered factor of 3 that dropped 13 cells, and PH-2 reading a bracket as a count.</p>
'''
rep('  <p><b>H8 fidelity: <code>pending</code> to <code>unverifiable</code>', new + '  <p><b>H8 fidelity: <code>pending</code> to <code>unverifiable</code>')
rep('<!-- upd34 applied 2026-12-12 -->', '<!-- upd35 applied 2026-12-12 -->\n<!-- upd34 applied 2026-12-12 -->')
open(p, 'w').write(s)
print('upd35 applied')
