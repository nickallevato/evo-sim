# 2026-12-11 (brief research/checks/briefs/E6-clone-integrate.md): brings the board to the files of record since upd30.
# Changes: (1) review count 112 -> 113; (2) external tally from lint_research.py output of 2026-12-11:
#     supported 35 (2 scoped) -> 36 (3 scoped), pending 46 -> 45; internal and fidelity unchanged;
# (3) one value move: #113 E6 external pending -> supported (scoped to the minor-clone test; favours Day).
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd31.py ; then research/tools/board/scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd31 applied' not in s and 'upd30 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('per-check detail through 2026-12-11 (reviews #1-#112)', 'per-check detail through 2026-12-11 (reviews #1-#113)')
rep('~99%, 112 reviews done (#1-#112;', '~99%, 113 reviews done (#1-#113;')
rep('<b>35</b> supported (2 scoped) · <b>117</b> contested (12 scoped) · <b>18</b> contradicted (4 scoped) · <b>6</b> untestable · <b>46</b> pending',
    '<b>36</b> supported (3 scoped) · <b>117</b> contested (12 scoped) · <b>18</b> contradicted (4 scoped) · <b>6</b> untestable · <b>45</b> pending')
rep('<h2>Reviews #110 to #112: three more value moves, end of the D-52 run (2026-12-11)</h2>',
    '<h2>Reviews #110 to #113: four more value moves, end of the D-52 run (2026-12-11)</h2>')
old = 'E6 external stays <code>pending</code>. 0 BLOCKER, 1 MAJOR, 9 MINOR, 9 NOTE.</li>\n  </ol>'
new = ('E6 external stays <code>pending</code>. 0 BLOCKER, 1 MAJOR, 9 MINOR, 9 NOTE.</li>\n'
 '    <li><b>#113, claim E6 external: <code>pending</code> to <code>supported</code> (scoped to the minor-clone test; see <code>verdict_scope.external</code>; not reading-dependent). Favours Day.</b> '
 'Day\'s strict whole-population calls are present in the 50,000 per-cell clone genomes at 96.4 to 99.6% across all 8 registered readings (band A, r = 0.9879). The minor clones sit where he said (Ara-6, Ara+6, Ara-2) and the excluded major-only sweeps are essentially absent from them (3.85 / 0 / 1.18% against his 3 / 0 / 1%); his own validation count reproduces within 2 on a post hoc per-mutation reading. '
 'For critics: the registered 8-reading grid does not reproduce his 4,025 of 4,119; presence at 50,000 was largely implied by pooled frequencies (98.4%), so the discriminating evidence is the minor-clone test, available in 3 of 9 populations (35.9% of calls); the Ara-2 and Ara+6 minor clones have zero-read blocks that give band B in 2 of 8 readings under a post hoc sensitivity (value stays A); calls after 50,000, the naive 8,679 and the dating rule are untested. E6 fidelity stays <code>accurate</code> (scoped). 0 BLOCKER, 3 MAJOR, 6 MINOR, 10 NOTE.</li>\n  </ol>')
rep(old, new)
rep('<!-- upd30 applied 2026-12-11 -->', '<!-- upd31 applied 2026-12-11 -->\n<!-- upd30 applied 2026-12-11 -->')
open(p, 'w').write(s)
print('upd31 applied')
