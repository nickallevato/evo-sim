# 2026-12-11 (brief research/checks/briefs/H8-unverifiable-upd32.md): brings the board to the files of record since upd31.
# Changes: (1) one value move, neutral: H8 fidelity pending -> unverifiable (owner D-63; no review number);
#     fidelity tally from lint_research.py output of 2026-12-11: unverifiable 59 -> 60 (incl. 1 scoped), pending 8 -> 7;
# (2) decisions D-63..D-66 line; (3) L5c in fix, rerun running (6 of 38 cells at 22:10 UTC); F8f Arm S and Arm L extension running.
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd32.py ; then research/tools/board/scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd32 applied' not in s and 'upd31 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('<b>59</b> unverifiable · <b>8</b> pending', '<b>60</b> unverifiable · <b>7</b> pending')
rep('L5c in fix, post hoc rerun running; F8f Arm S and the Arm L extension running)',
    'L5c in fix, rerun running on na-workhorse (6 of 38 cells at 22:10 UTC); F8f Arm S and the Arm L extension running)')
rep('<b>in review, rerun running.</b>', '<b>in fix, rerun running on na-workhorse (6 of 38 cells at 22:10 UTC).</b>')
rep('  </ol>\n  <p><b>Decisions D-58 to D-62</b>',
    '  </ol>\n'
    '  <p><b>H8 fidelity: <code>pending</code> to <code>unverifiable</code> (owner D-63; lookup, no review number). Neutral: a citation gap, not an error.</b> '
    'None of the works H8 cites (Wallace 1975, Maynard Smith 1968, Crow and Kimura 1970, Charlesworth 1994, Lynch 2010/2016, Haldane 1957) is held, and open copies could not be fetched by script on 2026-12-11 (Lynch 2010 behind a captcha, Haldane 1957 host refused); they are recorded inaccessible for the exit criterion on the gap list. '
    'No other H8 value moves.</p>\n'
    '  <p><b>Decisions D-58 to D-62</b>')
rep('<!-- upd31 applied 2026-12-11 -->', '<!-- upd32 applied 2026-12-11 -->\n<!-- upd31 applied 2026-12-11 -->')
# decisions D-63..D-66 appended after the D-58..D-62 paragraph
i = s.index('<p><b>Decisions D-58 to D-62</b>'); j = s.index('</p>', i) + 4
s = s[:j] + ('\n  <p><b>Decisions D-63 to D-66</b> (2026-12-11, owner, multiple-choice answers): D-63 H8 fidelity recorded <code>unverifiable</code> (cited works not held; recorded inaccessible); '
 'D-64 (O-31) committed plus md5 is enough before a host launch, hard rule 5 stands; D-65 (O-32) the criticality pass is run once, on the R5 draft (D-38 stands); D-66 owner questions keep one recommended option.</p>') + s[j:]
open(p, 'w').write(s)
print('upd32 applied')
