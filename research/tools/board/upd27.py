# 2026-12-11 (owner "Do more"; brief research/checks/briefs/MA-fixes-and-board-2026-12-11.md; METHOD-AUDIT-2026-12-11 section 9):
# brings the board's stale sections up to the files of record. No verdict value is stated or changed by this patch; the per-check
# lines name registered scripts, bands and numbers from RESULTS.md and each results/R4-*.md, and say "no verdict field moves" as
# those files do. Changes: (1) "Three reviews done" heading labelled as the superseded tier (D-40); (2) per-check section for
# F8d, F8b, F8c, L5-C1a, F8e, F8a (#99-#104); (3) reading-dependent count recounted from the claim files (verdict-field comments
# that say reading-dependent, minus fields whose comment says "not reading-dependent" or that are SUPERSEDED to pending): 9 claims,
# 13 fields (B1e 3, C7 2, DN6 2, B9, C-adna, DN1, FM3, F2, Gc one each) plus 3 more claims with a reading-dependent RH tag
# (B5, ROOT-pg, G2e) = 16; the 2026-10-13 figure (8 claims, 12 fields) is not reproducible by this count, disclosed on the page;
# (4) criticality section: pass viii (MA-31 to MA-40), PREREG-STATUS counts, open owner questions O-30 to O-32; (5) roadmap
# paragraph: rows added since the table was counted; needs-owner list gains B65, B69 (table not recounted); (6) Next section
# brought to 2026-12-11; ph2 note corrected (finished 2026-10-16, QUEUE.md). Run from docs/research/:
#   ../../research/.venv/bin/python -I ../../research/tools/board/upd27.py
# then research/tools/board/scope_guard.py. Patches status.html in place; the anchor assert stops a second run.
p = 'status.html'; s = open(p).read()
assert 'upd27' not in s and 'upd26 applied' in s

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

rep('counts as of 2026-12-11 (D-50); most per-check detail below is as of 2026-10-13</div>',
    'counts as of 2026-12-11 (D-50); per-check detail through 2026-12-11 (reviews #1-#104); sections not listed in upd27 are as of 2026-10-13</div>')

# (1) review-round heading
rep('<h3>Three reviews done</h3>',
    '<h3>Three reviews done (2026-10-11 tier; superseded 2026-11-01 by D-40: one combined review per check)</h3>')

# (3) reading-dependent count
rep('<b>15</b> reading-dependent verdicts (8 claims carry a reading-dependent verdict field, 12 fields in all, 3 more claims a reading-dependent RH tag; counted from the claim files on 2026-10-13, not recounted: F2 and Gc gained a reading-dependent comment on 2026-12-11, R4 F8a)',
    '<b>16</b> reading-dependent verdicts (9 claims carry a reading-dependent verdict field, 13 fields in all, 3 more claims a reading-dependent RH tag; recounted from the claim files on 2026-12-11 by the same method: fields whose comment says reading-dependent, leaving out the field whose comment says it is not and the two superseded to pending. F2 and Gc each gained one (R4 F8a); the 2026-10-13 figure of 12 fields is not reproduced by this count, which is one field lower than 12 + 2. A4c carries a reading-dependent comment in its body, not on a field line, and is not counted)')

# (2) per-check section, placed before "What everyone missed"
anchor = '<section>\n  <h2>What everyone missed</h2>'
assert s.count(anchor) == 1
sec = '''<section>
  <h2>Registered 2026-12-10 to 2026-12-11: run, reviewed, integrated (#99 to #104)</h2>
  <p>Each check was registered before its run, with one combined review (D-40) and one fix pass. No verdict field moves in any of the six (RESULTS.md). The pass viii audit of this batch is summarised under Criticality below; pre-registration evidence per check is in <span class="mono">research/checks/PREREG-STATUS.md</span> (F8a and F8b carry hand notes). Numbers are from <span class="mono">research/checks/RESULTS.md</span> and each <span class="mono">results/R4-*.md</span>.</p>
  <ol class="next">
    <li><b>F8d</b> (M-126, gene flow; <span class="mono">f8d_m126_island.py</span> adb7838; review #99): 10-deme island model. Substitution rate ratio r_P 0.981 to 1.048, 15 of 15 cells invariant; the latency ratio r_T is 1.76 to 1.87 at 4Nm = 1 and 4.53 to 5.49 at 4Nm = 0.2, about 1/(1 - F_ST). Day's first clause holds in the model; the second ("structural hindrance") fails on rate and is conditional on latency. One reading-dependent result, on the M-126 object, no claim file. The gene-flow quote was re-checked on 2026-12-11 against a different held copy (ROADMAP B67).</li>
    <li><b>F8b</b> (M-506, serial sweeps inside E2's window; <span class="mono">f8b_m506_reachability.py</span> 836ab5c; review #100): analytic, 180 cells. The upper bound on P(all sweeps done by T) at s below 0.01 is 3.64e-05, so the critic band is unreachable and no simulation was registered (a valid stop). The margin is about 3x in supply units; inputs are Day's. The registration was pushed with its output (PREREG-STATUS hand note).</li>
    <li><b>F8c</b> (M-105, overlapping generations; <span class="mono">f8c_m105_overlap_sweep.py</span> bd1ff93; review #101): on per-generation s the time is the diffusion time at the measured Ne to within 2.1%, so dividing by d overstates it by 25 to 29%; on the hazard scale at 2Ns = 3 it overstates by 16.0%. The R1 slip is 20.0%, under 25%: slip ledger. Reading-dependent choices recorded for the evo005 sentence and Duffy's slide; no A4c field moves.</li>
    <li><b>L5-C1a</b> (M-301, ascertained panel against a random-SNP panel; <span class="mono">l5_c1a_randsnp.py</span> 1c6e983; review #102): registered band CRITIC, reported SENSITIVE; rho 0.21 to 0.72 at s of 0.03 or more (hard s = 0.03 is near 0); the validation V-iw failed, so the registration licenses no move. Four of ten audit predictions missed.</li>
    <li><b>F8e</b> (M-505 sensitivity to the DFE mean; <span class="mono">f8e_m505_dfe.py</span> 33f744e; review #103): decisive exponent 0.966 at mean 0.003, 0.868 at 0.01, 0.719 at 0.03; F8a's M-505 band is reported as conditional on the unsourced mean. Predictions PE1 and PE3 were set after the smoke run (PREREG-STATUS hand note).</li>
    <li><b>F8a</b> (M-505 and M-604, human map with a DFE; <span class="mono">f8a_m505_m604.py</span> 2e902fa; review #104): soft arm R_int 0.943 at n_mid 267 and 0.426 at 4791; the crossing of 0.5 lies between 3006 and 4791, 13x to 21x Day's 230. Reading-dependent (n_mid or n_seg); the hard arm is not a test of the 230 cap. The main run started 2 min 15 s before its registration reached any remote (open owner question O-31).</li>
  </ol>
</section>

'''
s = s.replace(anchor, sec + anchor, 1)

# (4) criticality
rep('<li><b>Pre-registration labels</b> (<span class="mono">research/checks/PREREG-STATUS.md</span>, 62 registered checks, regenerated 2026-10-13): blind <b>15</b>, criterion-only <b>6</b>, reproduction <b>3</b>, single-commit <b>18</b>, unknown <b>20</b>, registered not run <b>0</b>.',
    '<li><b>Pre-registration labels</b> (<span class="mono">research/checks/PREREG-STATUS.md</span>, 68 registered checks, regenerated 2026-12-11 with rows for L5-C1a and F8a to F8e): blind <b>19</b>, criterion-only <b>5</b>, reproduction <b>4</b>, single-commit <b>18</b>, unknown <b>22</b> (F8a and F8b, with hand notes). The earlier 15 / 6 / 3 / 18 / 20 line was the 2026-10-13 regeneration.')
rep('<li><b>Open owner decisions</b> (<span class="mono">docs/research/DECISIONS.md</span>): O-1 purchase',
    '<li><b>Open owner decisions</b> (<span class="mono">docs/research/DECISIONS.md</span>): <b>new 2026-12-11, open, not decisions:</b> O-30 (agents at once and items in flight after D-50), O-31 (must a worktree registration be pushed before a host launch), O-32 (criticality pass once on the R5 draft, or before each milestone post). O-24 to O-27 were answered 2026-10-13 (D-22 to D-25). O-1 purchase')
anchor = '  <ol class="next">\n    <li><b>Pre-registration labels</b>'
assert s.count(anchor) == 1
viii = '''  <p><b>Pass viii, 2026-12-11</b> (<span class="mono">docs/research/criticality/METHOD-AUDIT-2026-12-11.md</span>; the batch audit of L5-C1a and F8a to F8e, with D-44 to D-49 math-map work): MA-31 to MA-40, <b>0 CRITICAL, 3 MAJOR, 6 MINOR, 1 COSMETIC</b>. Running totals: MA-01 to MA-40 is <b>40</b> findings: CRITICAL <b>1</b>, MAJOR <b>17</b>, MINOR to MAJOR <b>1</b>, MINOR <b>18</b>, COSMETIC <b>3</b>. It found the scripts and outputs match the host records, post hoc work labelled, and the six reviews corrected the lead as well as the audit. Not sound, as it reads:</p>
  <ul class="next">
    <li><b>MA-31</b> (MAJOR) In both checks that could move a field, a Day outcome carried a stronger registered move than the mirror critic outcome. Fix: state each band's mirror move at registration (sent to the F8f design) <span class="chip s-pend">open</span></li>
    <li><b>MA-32</b> (MAJOR) A Day-side outcome was unreachable in four of six checks (repeats ST-05) <span class="chip s-pend">open</span></li>
    <li><b>MA-33</b> (MAJOR) Rule RD has two criteria and no precedence; the choice was made case by case <span class="chip s-run">proposal (m'), held</span></li>
    <li>MINOR and COSMETIC: MA-34 pre-registration evidence for F8a and F8b (PREREG-STATUS regenerated 2026-12-11; O-31 open); MA-35 one instance as author, briefer and judge, four review briefs not in git (searched 2026-12-11, not found); MA-36 side tallies print without the gloss; MA-37 write-up to claim-file drift (four edits made 2026-12-11, no verdict moved); MA-38 held raw copies absent (43 of 76); MA-39 spot-check sample size (proposal (o), held); MA-40 documents out of step with practice (needs the owner: O-30, O-32).</li>
  </ul>
'''
s = s.replace(anchor, viii + anchor, 1)
rep('MA-29 and the remainder stay on the roadmap (B56 to B61).</p>',
    'MA-29 and the remainder stay on the roadmap (B56 to B61; pass viii adds B62 to B70).</p>')

# (5) roadmap paragraph
rep('(120 rows in sections A to D; section E is the ordered path to R5 and the simulator phase). No dates: order and dependencies only.</p>',
    '(120 rows in sections A to D when the table below was counted; section E is the ordered path to R5 and the simulator phase). No dates: order and dependencies only. <b>Since the table was counted:</b> section B has grown from 61 to 70 rows (B62 to B70, from pass viii; B70 is done), and ROADMAP.md has a section F for the math map (D-44). The table and the owner list below were not recounted in upd27; B65 (O-31) and B69 (O-30, O-32) now need the owner.</p>')
rep('New open owner decisions from pass vii: <b>O-24</b>', 'New open owner decisions from pass viii: <b>O-30</b>, <b>O-31</b>, <b>O-32</b> (see Criticality). Earlier, from pass vii: <b>O-24</b>')

# (6) Next
rep('<li><b>Now:</b> milestone post for the 2026-10-13 batch (written by the lead, not this patch); a criticality pass has been run (pass vii).</li>',
    '<li><b>Now (2026-12-11):</b> F8f in design (M-604 at N = 1e4 with a hard load metric; registered after the MA-31 and MA-32 fixes); milestone post for the 2026-12-10/11 batch (written by the lead, not this patch; the MA-36 gloss goes in it). The 2026-10-13 batch post and pass vii are behind us; pass viii has been run.</li>')
rep('<li><b>Owner:</b> O-24 to O-27 and the earlier open decisions (Roadmap section above).</li>',
    '<li><b>Owner:</b> O-30 to O-32 (open since 2026-12-11) and the earlier open decisions (Roadmap section above); O-24 to O-27 were answered 2026-10-13.</li>')
rep('(run <code>ph2</code>, 31 jobs on na-workhorse, launched 2026-10-13, expected done about 2026-10-16; not collected)',
    '(run <code>ph2</code>, 31 jobs on na-workhorse: finished 2026-10-16, merged and analysed 2026-10-17, see QUEUE.md)')

rep('<!-- upd26 applied 2026-12-11 -->', '<!-- upd27 applied 2026-12-11 -->\n<!-- upd26 applied 2026-12-11 -->')
open(p, 'w').write(s)
print('upd27: stale sections refreshed')
