# 2026-12-11 (brief research/checks/briefs/board-upd28.md, D-52): brings the board to the files of record since upd27 (c62a9fc).
# No verdict value is stated or changed by this patch; no verdict field moved in any item below (REVIEW.md, RESULTS.md).
# Changes: (1) review count 104 -> 107 (REVIEW.md #105 L5b, #106 F8f Arm L record only, #107 FMnull-S4, three review files);
# (2) a per-check line for #105-#107 and an "in review" line for L5c (review 3103a15, BLOCKER accepted, post hoc rerun running; no values);
# (3) criticality pass ix (METHOD-AUDIT-2026-12-11b.md, MA-41..MA-51: 5 MAJOR, 6 MINOR, counted from its Severity lines) and its remediation (c0d0e4b);
# (4) the unlogged-BLOCKER audit (a8c4fab; EVO-82 BLOCKER-5 open on claim C, ROADMAP B72; claim C stale-grounds note e487f2c);
# (5) sources: critic-venue walk and backfill (RF-20..28), slip S-Q136-1, decisions D-51..D-53.
# Run from docs/research/:  ../../research/.venv/bin/python -I ../../research/tools/board/upd28.py ; then research/tools/board/scope_guard.py
p = 'status.html'; s = open(p).read()
assert '<!-- upd28 applied' not in s and 'upd27 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('per-check detail through 2026-12-11 (reviews #1-#104)', 'per-check detail through 2026-12-11 (reviews #1-#107)')
rep('~99%, 104 reviews done (#1-#104);', '~99%, 107 reviews done (#1-#107; L5c in review, post hoc rerun running);')
rep('criticality pass vii done; next: milestone post', 'criticality passes vii, viii and ix done; next: milestone post')
rep('F8a (M-505, M-604) #104. Since 2026-11-01',
    'F8a (M-505, M-604) #104; L5b (PH-2) #105; F8f Arm L #106; FMnull-S4 #107 (three review files). Since 2026-11-01')

anchor = '<section>\n  <h2>What everyone missed</h2>'
assert s.count(anchor) == 1
sec = '''<section>
  <h2>Reviews #105 to #107, and L5c in review (2026-12-11)</h2>
  <p>No verdict field moves in any item here (REVIEW.md, RESULTS.md). Details are in <span class="mono">research/checks/REVIEW.md</span> and each <span class="mono">results/R4-*.md</span>.</p>
  <ol class="next">
    <li><b>L5b</b> (PH-2, Day's zero at weak s; <span class="mono">l5b_ph2_weak_s.py</span> 7f56d86; review #105): 1 BLOCKER, 4 MAJOR, 9 MINOR, 5 NOTE. The BLOCKER (accepted): the trajectory bound is not valid for counts summed over kept sweeps, so PH-2 is not excluded and the stage 1 bands are as computed, not established; stage 1 is inconclusive. The Rd-P threshold (0.5 against the worded over-90%) is MIXED at 1e-3 and both readings are recorded. PH-2 is back to an open post hoc figure; ROADMAP B71 open.</li>
    <li><b>F8f Arm L</b> (hard-selection capacity; <span class="mono">f8f_m604_scale_load.py</span> c2a8853; review #106): 0 BLOCKER, 2 MAJOR, 9 MINOR, 10 NOTE; registered scores DAY-L miss, DAY-61 hit, CRIT-L hit, PL7 miss. The arm tests capacity (load), not throughput interference. The L-N move is held, applied symmetrically, until Arm S is written up; the F2 and Gc decision is taken once for F8f as a whole. Record only.</li>
    <li><b>FMnull-S4</b> (reviews #107; correctness, Day-side and critic-side files, entered together): 0 BLOCKER, 6 MAJOR, 12 MINOR, 10 NOTE. The planned P4 pairing was not realised, so P4's direction claim is withdrawn; the width argument is removed and the governing cell is stated both ways; post hoc readings by both sides go in a labelled section; Scally 2012 sentences were checked against the Europe PMC text. Governing result S4-MARGINAL; FM3 untouched. Owner question O-34 open (lead rulings on a load-bearing field, no fresh check).</li>
    <li><b>L5c</b> (PH-2 stage 2, explicit two-locus simulation): <b>in review, rerun running.</b> The combined review (3103a15) has 1 BLOCKER, accepted: the bound omits the 7,500 BP date of the pooled Neolithic sample. A post hoc (not blind) two-date rerun of all 38 cells was launched on na-workhorse (dc15167, 532d7fd). No values are stated here until the rerun is written up and reviewed.</li>
  </ol>
</section>

'''
s = s.replace(anchor, sec + anchor, 1)

anchor = '  <p><b>Pass viii, 2026-12-11</b>'
assert s.count(anchor) == 1
ix = '''  <p><b>Pass ix, 2026-12-11</b> (<span class="mono">docs/research/criticality/METHOD-AUDIT-2026-12-11b.md</span>; catch-up on reviews #81 to #98, the O-5 work and the refreshes of 2026-10-14 to 2026-12-09): MA-41 to MA-51, <b>0 CRITICAL, 5 MAJOR, 6 MINOR</b> (counted from its Severity lines). Running total MA-01 to MA-51: <b>51</b> findings. Sound as it reads: scripts match the host records, the review log's totals reproduce, spot recomputations agree. Not sound:</p>
  <ul class="next">
    <li><b>MA-41</b> (MAJOR) D-21 was decided on a misstated premise and the reverted fields have no route back. <b>MA-42</b> (MAJOR) checks of lead rulings were dropped on a question that did not give their record. <b>MA-43</b> (MAJOR) A2e fidelity was set on the less charitable reading and its owner approval dropped (O-35 open). <b>MA-44</b> (MAJOR) 16 review and ruling-check files were missing from the numbered log. <b>MA-45</b> (MAJOR) reachability and registered moves tilt against Day again.</li>
    <li>MINOR: MA-46 refreshes walked Day's venues and not the critics'; MA-47 thin pre-registration record for nine checks; MA-48 B1e-Q2 order broken and a fix pass silently reverted; MA-49 three drifts in ten sampled edits; MA-50 five triggers for a pass and a board patch passed by; MA-51 the error count is incomplete and side tallies print audit-written predictions.</li>
    <li><b>Remediation (c0d0e4b) and follow-ups:</b> DECISIONS rows, the REVIEW log catch-up, MA-49 drifts corrected, PREREG-STATUS rows. The critic-venue walk (MA-46) was done: refreshes 2026-12-11b and the backfill 2026-12-11c, items RF-20 to RF-28 filed; slip S-Q136-1 recorded (MITTENS 3.0 Q136, R1, favours Day on correction). Owner decisions D-51 (F8a tags pushed), D-52 (run for 8 hours) and D-53 (the 2026-11-26 second-stage drop, recorded from its commit message) are in DECISIONS.md.</li>
  </ul>
  <p><b>Unlogged-BLOCKER audit</b> (<span class="mono">docs/research/criticality/unlogged-blockers-2026-12-11.md</span>, a8c4fab): of 4 BLOCKERs that sat in files outside the numbered log, 3 are answered; <b>EVO-82 BLOCKER-5 is open</b> (claim C external, value <code>contested</code>, ROADMAP B72); claim C carries a stale-grounds note (e487f2c), no value change. MAJORs in those files: 39, of which 24 answered, 3 provisional, 12 open.</p>
'''
s = s.replace(anchor, ix + anchor, 1)
rep('<!-- upd27 applied 2026-12-11 -->', '<!-- upd28 applied 2026-12-11 -->\n<!-- upd27 applied 2026-12-11 -->')
open(p, 'w').write(s)
print('upd28 applied')
