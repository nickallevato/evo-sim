# 2026-12-11 (brief research/checks/briefs/board-upd30.md): brings the board to the files of record since upd29 (af2b4c1).
# Value moves stated here come from REVIEW.md #110-#112, RESULTS.md and the claim files; every scoped value carries its scope.
# Changes: (1) review count 109 -> 112; (2) tallies from lint_research.py output of 2026-12-11 (internal unchanged;
#     external contested 116 -> 117 (11 -> 12 scoped), pending 47 -> 46; fidelity accurate 44 -> 45, unverifiable 59, pending 9 -> 8);
# (3) three value moves: #110 F1a external pending -> contested (scoped, leaning contradicted; between the sides),
#     #111 H5 fidelity pending -> unverifiable (rule F, D-62; neutral: a citation gap), #112 E6 fidelity unverifiable -> accurate (scoped; favours Day);
# (4) decisions D-58..D-62; open owner items (X-GAPS, O-31, O-32 open per DECISIONS.md; MA-33 open); L5c in fix, rerun running;
# (5) RECOUNT of reading-dependent verdicts: 16 -> 17 (see footnote and the section text).
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd30.py ; then research/tools/board/scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd30 applied' not in s and 'upd29 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('per-check detail through 2026-12-11 (reviews #1-#109)', 'per-check detail through 2026-12-11 (reviews #1-#112)')
rep('~99%, 109 reviews done (#1-#109; L5c in fix, post hoc rerun running);', '~99%, 112 reviews done (#1-#112; L5c in fix, post hoc rerun running; F8f Arm S and the Arm L extension running);')
rep('<b>35</b> supported (2 scoped) · <b>116</b> contested (11 scoped) · <b>18</b> contradicted (4 scoped) · <b>6</b> untestable · <b>47</b> pending',
    '<b>35</b> supported (2 scoped) · <b>117</b> contested (12 scoped) · <b>18</b> contradicted (4 scoped) · <b>6</b> untestable · <b>46</b> pending')
rep('<b>44</b> accurate · <b>39</b> partial · <b>11</b> misread · <b>59</b> unverifiable · <b>9</b> pending',
    '<b>45</b> accurate (1 scoped) · <b>39</b> partial · <b>11</b> misread · <b>59</b> unverifiable · <b>8</b> pending')
# reading-dependent recount
rep('<b>16</b> reading-dependent verdicts (9 claims carry a reading-dependent verdict field, 13 fields in all, 3 more claims a reading-dependent RH tag; recounted from the claim files on 2026-12-11 by the same method: fields whose comment says reading-dependent, leaving out the field whose comment says it is not and the two superseded to pending. F2 and Gc each gained one (R4 F8a); the 2026-10-13 figure of 12 fields is not reproduced by this count, which is one field lower than 12 + 2. A4c carries a reading-dependent comment in its body, not on a field line, and is not counted)',
    '<b>17</b> reading-dependent verdicts (10 claims carry a reading-dependent verdict field, 14 fields in all, 3 more claims a reading-dependent RH tag; recounted from the claim files on 2026-12-11 (upd30) by the same method: <code>grep -i reading-dependent</code> on the <code>internal:</code>, <code>external:</code> and <code>fidelity:</code> field lines of docs/research/claims/*.md, keeping fields whose comment says the verdict is reading-dependent and leaving out those whose comment says it is not (A2e external and fidelity, A4d, E6 fidelity), those that only mention an RH tag (B5, ROOT-PG) and fields superseded to pending. The one change since the upd27 count of 16 is B internal, back in as <code>holds</code> (scoped, D-56): B1e 3, B9 1, C7 2, B 1, C 1, DN1 1, DN6 2, FM3 1, F2 1, Gc 1 = 14 fields in 10 claims, plus 3 RH-tag claims (Hancock RH-15, Myers RH-20, Mansfield RH-18). The 2026-10-13 figure of 12 fields is not reproduced by this count. A4c carries a reading-dependent comment in its body, not on a field line, and is not counted)')
rep('Now <b>7 reading-dependent verdicts</b>: 4 claims carry a verdict (DN6 external, B9 internal, C7 internal and external, B internal) and 3 a rhetoric tag with no verdict change (Hancock RH-15, Myers RH-20, Mansfield RH-18). <b>Since 2026-10-13 (D-21) B internal is <span class="mono">pending</span>; its reading-dependent value, non-sequitur, is kept in the claim file as superseded.</b>',
    'Now <b>17 reading-dependent verdicts</b> (recount 2026-12-11, method in the footnote under the internal tally): 10 claims carry a verdict in 14 fields (B1e 3, B9, C7 2, B, C, DN1, DN6 2, FM3, F2, Gc) and 3 a rhetoric tag with no verdict change (Hancock RH-15, Myers RH-20, Mansfield RH-18). <b>B internal is <span class="mono">holds</span>, scoped to the census ceiling at the lineage duration, since D-56 (2026-12-11); it was <span class="mono">pending</span> 2026-10-13 to 2026-12-11.</b>')
# open owner items
rep('Check <span class="mono">DECISIONS.md</span> for O-31 and O-32.',
    'Still open per <span class="mono">DECISIONS.md</span> (2026-12-11): <b>O-31</b> (must a worktree registration be pushed before a host launch) and <b>O-32</b> (criticality pass once on the R5 draft, or before each milestone post); <b>X-GAPS</b> (exit criterion, blocker owner: the Probability Zero text and the paywalled papers, ROADMAP D4; D-61 allows legally open copies only); <b>MA-33</b> (rule RD has two criteria and no precedence; ROADMAP B64, could move the F2 and Gc annotations) is still open. O-7 answered (D-60: corpus frozen at 2026-12-11).')
rep('New open owner decisions from pass viii: <b>O-30</b>, <b>O-31</b>, <b>O-32</b> (see Criticality).',
    'Open owner decisions from pass viii: <b>O-31</b> and <b>O-32</b> (see Criticality); <b>O-30</b> was answered by D-57.')

anchor = '<section>\n  <h2>Reviews #108 and #109: three value moves (2026-12-11)</h2>'
assert s.count(anchor) == 1
sec = '''<section>
  <h2>Reviews #110 to #112: three more value moves, end of the D-52 run (2026-12-11)</h2>
  <p>Each move is scoped or rule-bound; the scope is in the claim file's <span class="mono">verdict_scope</span>. Details: <span class="mono">research/checks/REVIEW.md</span>. Reading-dependent verdicts recounted: now 17 (was 16; footnote under the internal tally).</p>
  <ol class="next">
    <li><b>#110, claim F1a external: <code>pending</code> to <code>contested</code>, leaning contradicted (scoped, very-low certainty). Between the sides.</b> Same value and lean as A2e (ced7a03). The lead's ruling on the one MAJOR (two rows each drop a row A2e names; neither sets the value alone) followed the fresh reviewer and was itself checked (D-54). 0 BLOCKER, 1 MAJOR, 8 MINOR, 5 NOTE.</li>
    <li><b>#111, claim H5 fidelity: <code>pending</code> to <code>unverifiable</code> (rule F, closed list; D-62). Neutral: a citation gap, not an error.</b> Hössjer's "about 10^-10" E. coli mutation rate is uncited and not on the closed exempt list, as at A2e. For Day: 12% from the relayed 8.9e-11 is immaterial under R1 and eq. (3) is a bound compatible with Haldane's 1,500. For critics: that one input sets the factor 125. The lead's earlier ruling (list read as open, <code>accurate</code>) was withdrawn after the D-54 check. 0 BLOCKER, 1 MAJOR, 4 MINOR, 3 NOTE.</li>
    <li><b>#112, claim E6 fidelity: <code>unverifiable</code> to <code>accurate</code> (scoped to final-state counts; the untested parts are listed in <code>verdict_scope.fidelity</code>). Favours Day.</b> All 12 populations reproduce exactly under S2 from the held Good et al. 2017 timecourses (5,496 / 7,166 / N5 189 / 1,587 gen per fixation); pass and endpoint counts match; his extinction dates match Good's series. E6 external stays <code>pending</code>. 0 BLOCKER, 1 MAJOR, 9 MINOR, 9 NOTE.</li>
  </ol>
  <p><b>Decisions D-58 to D-62</b> (2026-12-11, owner, multiple-choice answers): D-58 fetch approvals for H5 (Hössjer PDF) and E6 (Good 2017 data); D-59 umbrella nodes record both joinings with the field <code>pending</code>, R5 rolls up from the children; D-60 corpus frozen at 2026-12-11 (answers O-7); D-61 H8 texts: fetch legally open copies only, record the rest inaccessible; D-62 rule F's exempt list stays closed (H5 and A2e fidelity both <code>unverifiable</code>). Running: L5c in fix (post hoc rerun on na-workhorse, collection next session); F8f Arm S and the Arm L extension.</p>
</section>

'''
s = s.replace(anchor, sec + anchor, 1)
rep('<!-- upd29 applied 2026-12-11 -->', '<!-- upd30 applied 2026-12-11 -->\n<!-- upd29 applied 2026-12-11 -->')
open(p, 'w').write(s)
print('upd30 applied')
