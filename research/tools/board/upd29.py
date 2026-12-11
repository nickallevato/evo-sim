# 2026-12-11 (brief research/checks/briefs/board-upd29.md): brings the board to the files of record since upd28 (b69cfae).
# Value moves stated here come from REVIEW.md #108 and #109, RESULTS.md and the claim files; every scoped value carries its scope.
# Changes: (1) review count 107 -> 109; (2) tallies from lint_research.py output (scoped values split: 134 holds of which 6 scoped, etc.);
# (3) three value moves with who each favours: C external contested -> contradicted (scoped, RD; against Day, #108),
#     B internal pending -> holds (scoped, RD; favours Day, #109), A2e external pending -> contested (scoped, leaning contradicted, very-low certainty; between the sides, #109);
# (4) stale pending/contested statements on A2e, B-adjacent, C and EVO-82 lines corrected; scope_guard violation at the A2e line fixed;
# (5) decisions D-54..D-57; claim B status reviewed (ROADMAP B31, lead ruling). L5c stays "in fix, rerun running".
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd29.py ; then research/tools/board/scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd29 applied' not in s and 'upd28 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('per-check detail through 2026-12-11 (reviews #1-#107)', 'per-check detail through 2026-12-11 (reviews #1-#109)')
rep('~99%, 107 reviews done (#1-#107; L5c in review, post hoc rerun running);', '~99%, 109 reviews done (#1-#109; L5c in fix, post hoc rerun running);')
rep('<b>133</b> holds · <b>18</b> non-sequitur · <b>2</b> arithmetic error · <b>52</b> pending',
    '<b>134</b> holds (6 of them scoped) · <b>18</b> non-sequitur (1 scoped) · <b>2</b> arithmetic error · <b>51</b> pending')
rep('<b>35</b> supported · <b>116</b> contested · <b>17</b> contradicted · <b>6</b> untestable · <b>48</b> pending',
    '<b>35</b> supported (2 scoped) · <b>116</b> contested (11 scoped) · <b>18</b> contradicted (4 scoped) · <b>6</b> untestable · <b>47</b> pending')
# the A2e line (scope_guard violation) and its stale siblings
rep('so A2e external is contested, leaning contradicted; Gayà-Vidal',
    'so A2e external is contested, leaning contradicted (scoped to the per-generation any-effect-size adaptive count, very-low certainty; integrated D-56, #109); Gayà-Vidal')
rep('External <b>pending</b> since 2026-10-13 (D-21; the earlier value, contradicted in scope, is kept in the claim file as superseded).'.replace('External', 'external'),
    'external <b>contested, leaning contradicted</b> (scoped to the per-generation any-effect-size adaptive count; very-low certainty; integrated D-56, #109; between the sides: relays clear the flip of 191 by 5.6x, the audit\'s own aMK sits below it).')
rep('A2e external (<b>pending</b> since 2026-10-13, D-21; the value below is superseded) was contradicted for the any-effect-size count, contested for strong-only and fitness-weighted readings (scoped, not reading-dependent).',
    'A2e external is now <b>contested, leaning contradicted</b> (scoped, very-low certainty; D-56, #109): the any-effect-size count leans contradicted (relays clear the flip by 5.6x; the audit\'s own aMK sits below it), strong-only and fitness-weighted readings contested (scoped, not reading-dependent).')
rep('C external contested (reading-dependent). Open: random-SNP comparator',
    'C external now <b>contradicted</b> (scoped to the inference that the zero "decisively favors" MITTENS; reading-dependent; against Day; #108, 2026-12-11). Open: random-SNP comparator')
rep('<b>EVO-82 BLOCKER-5 is open</b> (claim C external, value <code>contested</code>, ROADMAP B72); claim C carries a stale-grounds note (e487f2c), no value change.',
    '<b>EVO-82 BLOCKER-5 resolved 2026-12-11</b> (review #108: claim C external <code>contested</code> to <code>contradicted</code>, scoped, reading-dependent, against Day; ROADMAP B72 done).')
rep('O-5 answered 2026-10-13 (D-21): B internal and A2e external are back to <span class="mono">pending</span> until three reviews are done (the three reviews each are not yet weighed; no ruling made);',
    'O-5 answered 2026-10-13 (D-21), then superseded by D-56 (2026-12-11): B internal is now <span class="mono">holds</span> (scoped, reading-dependent) and A2e external <span class="mono">contested, leaning contradicted</span> (scoped, very-low certainty);')
rep('<b>new 2026-12-11, open, not decisions:</b> O-30 (agents at once and items in flight after D-50), O-31 (must a worktree registration be pushed before a host launch), O-32 (criticality pass once on the R5 draft, or before each milestone post).',
    '<b>answered 2026-12-11:</b> O-17 (D-55), O-30 (D-57: at most 2 local agents plus host runs), O-33 and O-35 (D-56), O-34 (D-54). Check <span class="mono">DECISIONS.md</span> for O-31 and O-32.')

anchor = '<section>\n  <h2>Reviews #105 to #107, and L5c in review (2026-12-11)</h2>'
assert s.count(anchor) == 1
sec = '''<section>
  <h2>Reviews #108 and #109: three value moves (2026-12-11)</h2>
  <p>Three verdict values moved after fresh D-54 checks. Each is scoped and none is bare; the scope is in the claim file's <span class="mono">verdict_scope</span>. Details: <span class="mono">research/checks/REVIEW.md</span>.</p>
  <ol class="next">
    <li><b>#108, claim C external: <code>contested</code> to <code>contradicted</code> (scoped, reading-dependent). Against Day.</b> Scope: the inference from the blog's zero that it "decisively favors" MITTENS over the Modern Synthesis expectation. On every reading of the comparator the mainstream model itself expects about zero on the zero-reported statistics (at most 4.7e-31 as mapped; at most 0.36 with its strong class at s = 0.1). Day side recorded: if the 15,556 are within-window crossings (R-d', s about 0.025), the zero does exclude the comparator as Day attributes it, and Q275 fails as an attribution. 1 BLOCKER (upholds EVO-82 BLOCKER-5), 3 MAJOR, 5 MINOR, 3 NOTE, all accepted; fix pass 3e5786e.</li>
    <li><b>#109, claim B internal: <code>pending</code> to <code>holds</code> (scoped, reading-dependent). Favours Day.</b> Scope: holds only for the census ceiling at G = the lineage duration (B2's content), reading S_L of Q157; B's title claim over the lineage has no supporting reading, and the lineage-actual reading is <code>non-sequitur</code>. This reverses the effect D-15 recorded. Claim B status is now <code>reviewed</code> (all three fields carry values). The deciding probe is BENT (D-55 weak-probe note); a severe probe, B37, is open.</li>
    <li><b>#109, claim A2e external: <code>pending</code> to <code>contested</code>, leaning contradicted (scoped to the per-generation any-effect-size adaptive count, very-low certainty). Between the sides.</b> The relays clear Day's flip of 191 by 5.6x (leans against Day); the audit's own aMK estimate (L3) puts the point below it (moves toward Day from the proposed <code>contradicted</code>). Strong-only and fitness-weighted readings contested. A2e fidelity <code>unverifiable</code> stands, owner-approved (D-56).</li>
  </ol>
  <p><b>Decisions D-54 to D-57</b> (2026-12-11, owner, multiple-choice answers): D-54 (O-34) a lead ruling that sets a load-bearing verdict field gets one fresh-reviewer check; D-55 (O-17) B internal, A2e external, F1a internal and B6 external stay with a "weak probe" note, no value change; D-56 (O-33, O-35) integrate B and A2e, approve A2e fidelity; D-57 (O-30) at most 2 local agents plus host runs. L5c: in fix, rerun running.</p>
</section>

'''
s = s.replace(anchor, sec + anchor, 1)
rep('<!-- upd28 applied 2026-12-11 -->', '<!-- upd29 applied 2026-12-11 -->\n<!-- upd28 applied 2026-12-11 -->')
open(p, 'w').write(s)
print('upd29 applied')
