# 2026-12-12 (lead, D-70 run): refreshes the stale "Now" line of the Next list (it still read "F8f in design").
# No verdict value, count or scope moves.
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd38.py ; then scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd38 applied' not in s and 'upd37 applied' in s

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old)
    s = s.replace(old, new)

rep('<li><b>Now (2026-12-11):</b> F8f in design (M-604 at N = 1e4 with a hard load metric; registered after the MA-31 and MA-32 fixes); milestone post for the 2026-12-10/11 batch (written by the lead, not this patch; the MA-36 gloss goes in it). The 2026-10-13 batch post and pass vii are behind us; pass viii has been run.</li>',
    '<li><b>Now (2026-12-12):</b> the exit gap shows nothing workable (7 open items, all with the owner or outside reviewers). Done in this run: L5c, L5d, F8f (both arms; F2 and Gc decided once under D-71, no value move). Not yet written: the milestone post for this run (L5c, L5d, F8f, D-71). Open from F8f: a registered Day-band control under the segregating-loci reading at N 1e4. The 2026-12-10/11 batch posts are out (2026-12-11-1 to -3).</li>')
rep('<!-- upd37 applied 2026-12-12 -->', '<!-- upd38 applied 2026-12-12 -->\n<!-- upd37 applied 2026-12-12 -->')
open(p, 'w').write(s)
print('upd38 applied')
