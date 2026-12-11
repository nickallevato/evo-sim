# 2026-12-11 (brief research/checks/briefs/A25-integrate.md): brings the board to the files of record since upd32.
# Changes: (1) review #114, H5 internal non-sequitur -> holds (scoped, reading-dependent, R-bound; favours Day's ally;
#     internal tally from lint_research.py of 2026-12-11: holds 134 -> 135 (7 scoped), non-sequitur 18 -> 17 (1 scoped);
#     reading-dependent 17 -> 18 verdicts, 10 -> 11 claims, 14 -> 15 fields);
# (2) A5a fidelity n/a -> unverifiable (d7f249a; neutral): unverifiable 60 -> 61;
# (3) decisions D-67..D-69.
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd33.py ; then research/tools/board/scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd33 applied' not in s and 'upd32 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('<b>134</b> holds (6 of them scoped) · <b>18</b> non-sequitur (1 scoped)', '<b>135</b> holds (7 of them scoped) · <b>17</b> non-sequitur (1 scoped)')
rep('<b>17</b> reading-dependent verdicts (10 claims carry a reading-dependent verdict field, 14 fields in all,',
    '<b>18</b> reading-dependent verdicts (11 claims carry a reading-dependent verdict field, 15 fields in all,')
rep('B 1, C 1, DN1 1, DN6 2, FM3 1, F2 1, Gc 1 = 14 fields in 10 claims,',
    'B 1, C 1, DN1 1, DN6 2, FM3 1, F2 1, Gc 1, H5 1 (upd33, A25: internal <code>holds</code>, scoped) = 15 fields in 11 claims,')
rep('<b>17 reading-dependent verdicts</b> (recount 2026-12-11, method in the footnote under the internal tally): 10 claims carry a verdict in 14 fields (B1e 3, B9, C7 2, B, C, DN1, DN6 2, FM3, F2, Gc)',
    '<b>18 reading-dependent verdicts</b> (recount 2026-12-11, method in the footnote under the internal tally): 11 claims carry a verdict in 15 fields (B1e 3, B9, C7 2, B, C, DN1, DN6 2, FM3, F2, Gc, H5)')
rep('<b>60</b> unverifiable · <b>7</b> pending', '<b>61</b> unverifiable · <b>7</b> pending')
rep('<h2>Reviews #110 to #113: four more value moves,', '<h2>Reviews #110 to #114: five more value moves,')
rep('(reviews #1-#113)', '(reviews #1-#114)')
rep('0 BLOCKER, 3 MAJOR, 6 MINOR, 10 NOTE.</li>\n  </ol>\n  <p><b>H8 fidelity:',
    '0 BLOCKER, 3 MAJOR, 6 MINOR, 10 NOTE.</li>\n'
    '    <li><b>#114, claim H5 internal: <code>non-sequitur</code> to <code>holds</code> (scoped to the bound reading; reading-dependent). Favours Day\'s ally.</b> '
    'Hössjer labels his eq. (3), 15,800, an upper bound (F_max) throughout, so "perhaps more in line with equation (3)" read as a bound is true on the cost cap: 1,500 (675 with d) is inside "at most 15,800" and 6,878x below eq. (4)\'s 10.3 million. '
    'Readings: R-bound holds (the governing one); R-estimate (the count is about 15,800) <code>non-sequitur</code>, a 10.5x gap to Haldane\'s 1,500; R-order <code>non-sequitur</code>; R-hedge holds (reported only). '
    'For critics: he uses the estimate sense himself in section 3, computes no cost, and the L-versus-mu gap in his eq. (2.4) leaves eq. (3) without a cost warrant (a defeater, not a verdict move); under the bound reading <code>holds</code> means a loose bound true on borrowed premises, not a sound cost step. '
    'The audit\'s own errors: the old 10.5x rationale compared a bound with a cap, and the earlier rescore tried no reading of the sense. Fidelity <code>unverifiable</code> and external <code>contested</code> unchanged. 0 BLOCKER, 0 MAJOR, 6 MINOR, 3 NOTE.</li>\n'
    '  </ol>\n  <p><b>H8 fidelity:')
rep('  <p><b>Decisions D-58 to D-62</b>',
    '  <p><b>A5a fidelity: <code>n/a</code> to <code>unverifiable</code> (rule F, closed list, D-62; no review number). Neutral.</b> '
    'A5a borrows Day\'s formula and inputs and Hössjer\'s uncited E. coli rate of about 10^-10, the same input as H5 fidelity; a citation gap, immaterial under R1.</p>\n'
    '  <p><b>Decisions D-58 to D-62</b>')
i = s.index('<p><b>Decisions D-63 to D-66</b>'); j = s.index('</p>', i) + 4
s = s[:j] + ('\n  <p><b>Decisions D-67 to D-69</b> (2026-12-11, owner, multiple-choice answers): D-67 outside review before R5: the lead prepares a reviewer packet and the owner chooses whom to ask and sends it (no contact by agents); '
 'D-68 X-GAPS / Probability Zero: the owner supplies the book (held under gitignored raw, never committed) and one fidelity pass over the claims that cite it runs before R5; '
 'D-69 host choice: new runs go to builder first (at most 6 workers, about 5 GB RAM), na-workhorse only for jobs needing more RAM.</p>') + s[j:]
rep('<!-- upd32 applied 2026-12-11 -->', '<!-- upd33 applied 2026-12-11 -->\n<!-- upd32 applied 2026-12-11 -->')
open(p, 'w').write(s)
print('upd33 applied')
