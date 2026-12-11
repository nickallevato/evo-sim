# 2026-12-11 (D-50 end of run): board patch bringing the page's headline counts to the files of record, and listing the reviews
# #81-#104 done since the last count refresh (2026-10-13). Counts are from research/checks/lint_research.py (claims, verdict
# fields, load-bearing nodes), research/tools/argmap_check.py (typed objections 492, dated argument versions 259, 0 errors) and
# research/checks/REVIEW.md (last review #104). The added list names each check and review number only; it states no verdict
# value and sets no verdict field. The "Verdicts so far" fields are copied from the lint totals as printed (internal holds 133,
# non-sequitur 18, arithmetic error 2, pending 52; external supported 35, contested 116, contradicted 17, untestable 6,
# pending 48; fidelity accurate 44, partial 39, misread 11, unverifiable 59, pending 9); no field was changed by this patch, the
# board was behind the files. The reading-dependent count (8 claims, 12 fields, 15 with RH tags) is NOT recounted here: F2 and Gc
# gained a reading-dependent comment on 2026-12-11 (R4 F8a, #104), so the page says the count is as of 2026-10-13. The board's
# other sections (criticality, roadmap, per-check detail) are not rewritten. Run from docs/research/:
#   ../../research/.venv/bin/python -I ../../research/tools/board/upd26.py
# then research/tools/board/scope_guard.py. Patches status.html in place; the anchor assert stops a second run.
p = 'status.html'; s = open(p).read()
assert 'upd26' not in s and 'upd25 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('status as of 2026-10-13</div>', 'counts as of 2026-12-11 (D-50); most per-check detail below is as of 2026-10-13</div>')
rep('<span>233 claim files</span>', '<span>234 claim files</span>')
rep('<span>31 load-bearing nodes</span>', '<span>33 load-bearing nodes</span>')
rep('~99%, 59 checks reviewed; the 2026-10-13 batch', '~99%, 104 reviews done (#1-#104); the 2026-10-13 batch')
rep('<span><b>233</b> claims</span><span><b>468</b> typed objections</span><span><b>246</b> dated argument versions</span>',
    '<span><b>234</b> claims</span><span><b>492</b> typed objections</span><span><b>259</b> dated argument versions</span>')
rep('<span>argmap_check.py: <b>4 known errors</b>, all quote-not-found (<span class="mono">L-adna-630-21-2026</span>, <span class="mono">L-dembski-scaling-reply-2026</span>, d129, d176); not yet fixed</span>',
    '<span>argmap_check.py: <b>0 errors, 0 warnings</b> (2026-12-11)</span>')
rep('<b>132</b> holds · <b>18</b> non-sequitur', '<b>133</b> holds · <b>18</b> non-sequitur')
rep('(8 claims carry a reading-dependent verdict field, 12 fields in all, 3 more claims a reading-dependent RH tag; counted from the claim files)',
    '(8 claims carry a reading-dependent verdict field, 12 fields in all, 3 more claims a reading-dependent RH tag; counted from the claim files on 2026-10-13, not recounted: F2 and Gc gained a reading-dependent comment on 2026-12-11, R4 F8a)')
rep('<b>34</b> supported', '<b>35</b> supported')
rep('<b>58</b> unverifiable · <b>10</b> pending', '<b>59</b> unverifiable · <b>9</b> pending')

anchor = '      <li><b>Done:</b> mapping: every critic and ally argument attached'
assert s.count(anchor) == 1
new = ('      <li><b>Done:</b> reviews #81-#104 since 2026-10-13, by check (details in <span class="mono">research/checks/REVIEW.md</span> and each '
       '<span class="mono">results/R4-*.md</span>; no verdict value is stated here): Q93close #81; B2f #82; VID-01-score #83-#86; L2 #87-#89; '
       'B1e-Q2 #90-#92; L3 #93-#95; A2e-fidelity #96; B3-internal #97; E5-external #98; F8d (M-126) #99; F8b (M-506) #100; F8c (M-105) #101; '
       'L5-C1a (M-301) #102; F8e (M-505 sensitivity) #103; F8a (M-505, M-604) #104. Since 2026-11-01 each check gets one combined review (D-40).</li>\n')
s = s.replace(anchor, new + anchor, 1)
rep('<!-- upd25 applied 2026-12-10 -->', '<!-- upd26 applied 2026-12-11 -->\n<!-- upd25 applied 2026-12-10 -->')
open(p, 'w').write(s)
print('upd26: counts refreshed')
