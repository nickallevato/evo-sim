# 2026-12-12 (brief research/checks/briefs/B76-rd-recount.md, D-70): re-derives the reading-dependent count with research/tools/rd_count.py.
# Result: 11 claims / 15 verdict fields confirmed (upd33's +1 was right; the 16 files / 20 field lines of a bare grep over-matched
# passing mentions); RH-tag items 3 -> 4 (B2b, Q93close, RH-29, reading-dependent tag; no verdict change); total 18 -> 19.
# No verdict value moves. Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd34.py ; then scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd34 applied' not in s and 'upd33 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('<b>18</b> reading-dependent verdicts (11 claims carry a reading-dependent verdict field, 15 fields in all, 3 more claims a reading-dependent RH tag; recounted from the claim files on 2026-12-11 (upd30) by the same method: <code>grep -i reading-dependent</code> on the <code>internal:</code>, <code>external:</code> and <code>fidelity:</code> field lines of docs/research/claims/*.md, keeping fields whose comment says the verdict is reading-dependent and leaving out those whose comment says it is not (A2e external and fidelity, A4d, E6 fidelity), those that only mention an RH tag (B5, ROOT-PG) and fields superseded to pending.',
    '<b>19</b> reading-dependent verdicts (11 claims carry a reading-dependent verdict field, 15 fields in all, 4 more claims a reading-dependent RH tag; re-derived 2026-12-12 (upd34, B76) by <code>research/tools/rd_count.py</code>: in the <code>verdicts:</code> block of each claim file\'s front matter of docs/research/claims/*.md, a field counts when its comment begins with <code>reading-dependent</code> and its value is not pending; passing mentions (A2e external and fidelity, A4d, E6 fidelity, "not reading-dependent") and fields superseded to pending are left out; RH-tag items are claims without such a field whose text carries an <code>RH-n</code> id beside <code>reading-dependent</code> (ROOT-PG RH-15, G2e RH-20, B5 RH-18, B2b RH-29, the last found by this recount from the Q93close paragraph, no verdict change). A bare grep gave 16 files / 20 lines because it also matches those passing mentions and the RH-tag comments, so upd33\'s 15 fields stand.')
rep('plus 3 RH-tag claims (Hancock RH-15, Myers RH-20, Mansfield RH-18).', 'plus 4 RH-tag claims (Hancock RH-15, Myers RH-20, Mansfield RH-18, Q93 on B2b RH-29).')
rep('Now <b>18 reading-dependent verdicts</b>', 'Now <b>19 reading-dependent verdicts</b>')
rep('and 3 a rhetoric tag with no verdict change (Hancock RH-15, Myers RH-20, Mansfield RH-18)', 'and 4 a rhetoric tag with no verdict change (Hancock RH-15, Myers RH-20, Mansfield RH-18, Q93 on B2b RH-29)')
rep('<!-- upd33 applied 2026-12-11 -->', '<!-- upd34 applied 2026-12-12 -->\n<!-- upd33 applied 2026-12-11 -->')
open(p, 'w').write(s)
print('upd34 applied')
