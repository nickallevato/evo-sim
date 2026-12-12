# Method audit, 2026-12-11: the batch of 2026-12-10/11 (F8d, F8b, F8c, L5-C1a, F8e, F8a; math-map work D-44 to D-49 as process)

*Pass viii. Reviewer: a fresh same-model instance (Claude), not blind to the project, not the integrator, and with no part in any check, review, fix pass, integration or math-map task under review. Brief: `research/checks/briefs/criticality-2026-12-11.md` (8a01f39). Scope: commits `cf9e0b0..8a01f39` (131 commits, 2026-12-09 23:09 to 2026-12-11 07:36 -0700). The six checks are reviews #99 to #104. Decisions D-44 to D-51. No verdict, rule, vocabulary, claim file or shared file was changed by this pass. Proposals are held back. Owner questions are numbered O-30 to O-32 and written here only; the brief limits this pass to this file and a pointer in `README.md`. Moving them into `DECISIONS.md` and rows into `ROADMAP.md` is the lead's job.*

## Executive summary

**Sound.**
- **Scripts and outputs match the host records.** Six of six registered scripts have the md5 that their host record names. I recomputed them from the git blobs: F8a 2e902fa `147fff37…` (smoke) and 7827def `a772c6d8…` (main), F8c `27ca397e…`, F8d `fc3f492e…`, F8e `eafb38ee…`, L5-C1a `592baec7…`. Every collected output I hashed also matches its host record: `f8a_main.jsonl`, `f8a_analysis.json`, `f8c_m105.json`, `f8d_m126.json`, `l5c1a.out` and `l5c1a_analysis.txt`.
- **Registration before launch.** Each registration was committed before its launch. F8c, F8d and F8e were also pushed before launch (by about 15 min, 21 s and 8 s). The exceptions are in MA-34.
- **Post hoc work was labelled.** Every post hoc script was committed before its recorded run. The F8a phase split was committed pre-run, with what the smoke showed stated in the commit message.
- **Spot recomputations agree with the files.** The F8b bound gives 3.636e-05 at (500, 25 000, 1e-6, 0.009, 10), 8.235e-05 at s -> 0.01 and 2.49e-14 at mu_b 1e-7. lambda is 0.446 against the 1.351 needed, a ratio of 3.03. The F8a fold ratios are 56.2x, 86.3x and 19.1x. F8a's n_mid* is 13.1x to 20.8x Day's 230. The F8e anchor gives z = -0.519, and the C1a band medians agree.
- **The six combined reviews did their job.** They found 13 MAJOR items, all in interpretation and none in registered numbers. Every one was answered by id before integration. The reviews also corrected the lead: L1 replaced "not settled", which is not in the vocabulary, with `pending`.
- **"Who this helps" is balanced by count.** Over the six final write-ups there are 38 Day bullets, 34 critic bullets and 53 for both sides.
- **The lead held back a rule change.** The R1 precedent in the F8b fix-pass brief was kept as a proposal, not applied.
- **The lead upheld hard rule 1.** It declined the owner's request for caricatures of named critics (D-48).
- **`described.yaml` is roughly symmetric.** Of 76 entries, Day is the target of 31 and the speaker in 29. Critics and others are the targets of 45 and the speakers in 47.
- **The F8b pre-check is the batch's best practice.** It is a registered reachability pre-check, run before any simulation. It found the claim file's own "verdict-changing simulation" non-discriminating and stopped the check.

**Not sound.**
- **Registered moves are asymmetric (MA-31).** In both checks that could move a field, a Day outcome carried a stronger registered move than the mirror critic outcome. That kept F2 (load-bearing) and Gc at `contested` by the lead's discretion.
- **Day-side reachability failed again (MA-32).** Outcomes were unreachable or near-unreachable for Day in four of six checks (ST-05 again).
- **Rule RD has two criteria and no precedence (MA-33).** The lead chose between them case by case. The choice will decide F2 if F8f, now being designed, licenses a move.
- **Process.** Lead rulings and two review briefs are missing from git, and the F8e Block R was never reviewed. Held raw copies are missing for 43 of 76 cited directories. Documents are out of step with practice on concurrency, items in flight, cadence and the board.

**"No verdict moved in six checks": warranted case by case, partly built in.** I found no move that a registration licensed and the lead withheld, except F8a's discretionary S-C option (MA-31). Three registrations could move no field at all:
- F8c: "No band can flip an A4c field by itself."
- F8d: "M-126 has no claim node; no verdict field moves."
- F8e: "VERDICT MOVES: none."

F8b's stop was itself a registered outcome. In the two checks that could move a field, the results leaned critic, and two things blocked a move:
- F8a soft: S-C, with the move left to the lead's call.
- L5-C1a: CRITIC, but SENSITIVE, and V-iw failed.

So the stasis follows the registrations. Where the registrations were asymmetric, the stasis protected Day's `contested`.

## 1. Pre-registration integrity

| Check | Registration (commit, author time -0700) | First on `origin/research` (reflog) | Launch (host record, converted to -0700) | Script md5 = host |
|---|---|---|---|---|
| F8a smoke | 9c10abb in a worktree, 17:39:21 | 19:08:42 (as 2e902fa) | 17:39:34 (`f8a_hostsmoke.host`) | yes |
| F8a main | 8d572fa in a worktree, 19:06:11 (post hoc, pre-run) | 19:08:42 (as 7827def) | 19:06:27 (`f8a_main.host`; `.out` 19:06:31) | yes |
| F8b | 836ab5c 17:31:08 | 17:31:37, in the same push as its output d76be26 | local, under 1 s | (no host) |
| F8c | bd1ff93 22:15:29 | 22:19:13 | 22:34:18 | yes |
| F8d | adb7838 22:18:11 | 22:19:13 | 22:19:34 | yes |
| F8e | 33f744e 23:53:26 | 23:53:42 | 23:53:50 | yes |
| L5-C1a | 1c6e983, 2026-10-13 | 2026-10-13 | 2026-12-10 22:04:54 (host change disclosed pre-run) | yes |

**F8a.** The F8a main run started 2 min 15 s before its registration reached any remote. The smoke started 13 s after a commit that existed only in a local worktree. The lead recorded this in ruling 3 (F8a fix-pass brief). The owner published the two tags (D-51), but the tags carry author-set dates. The evidence is therefore md5 identity plus self-asserted times.

**F8e.** F8e is "post hoc relative to F8a" in a narrow and disclosed sense. Its design read F8a's committed smoke values: a = 0.866 at mean 0.01 "informed PE1 and PE3". It did not read F8a's main run, which was still running. The audit's 7/7 in F8e therefore includes two predictions informed by the smoke.

**PREREG-STATUS.** `PREREG-STATUS.md` has no row for any of the six checks and was last regenerated on 2026-10-14. `research/tools/prereg_status.py` exists, and the F8a integrate brief asked for a rerun. ROADMAP B56 has carried this since pass vii.

## 2. Symmetry of treatment

### 2.1 Registered verdict moves by outcome (checks that could move a field)

| Check | Day outcome, registered move | Mirror critic outcome, registered move |
|---|---|---|
| F8a M-604 | S-D or H-D: "F2/Gc external toward `supported` for the realistic map" | S-C or H-C: "stay `contested` with the 230-cap leg narrowed … a candidate move … toward `contradicted` is the lead's call, because N = 1e4, other DFEs and epistasis remain untested" |
| F8a M-505 | A-D: "E7 external toward `supported` for the transfer leg" | A-C: "E7 external (pending) gets the transfer leg … A5b/A5d comments updated" |
| L5-C1a | DAY: "propose C1a external contested -> supported" | CRITIC: field becomes reading-dependent; the governing comparator is "the lead's to rule (D-24)" first |
| L5-C1a sensitivities | A DAY band faces (c) R+, critic-favourable, which changes only hard mode | A CRITIC band faces (d) and (e), both called "Day-favourable" in the docstring |

The untested factors that F8a's s5 names (N = 1e4, other DFEs, epistasis) apply equally to an S-D result, and the docstring gives no a-fortiori argument that they favour Day. The L5-C1a review caught the tilt in its sensitivity set (K2), and the write-up records it. The F8a review did not raise the move asymmetry. The lead used the discretionary clause, "230-cap stays contested" (F8a integrate brief).

### 2.2 Lead rulings on review conflicts

| Check | Ruling | Direction |
|---|---|---|
| F8a | C-1, C-2 and C-3 accepted: soft S-U recorded under (b), hard H-U, P8 and P9 marked not severe | toward Day (each corrected a critic-leaning write-up) |
| F8a | Field reading (a), "the quote's own words": soft S-C | toward critics |
| F8b | R1(i): the 50x wait shift is a slip, not an error (precedent held back as a proposal) | toward Day |
| F8c | Field reading per-generation for the evo005 sentence (K1); Day credited with d acting on s (D1) | split |
| F8c / A4c | Hazard field reading for Duffy's slide (D3) | toward Duffy (critic) |
| F8d | L-a in the field (DS-4), L-b non-sequitur test (CS-1) | split |
| F8e | C-1 (E-C not attributed to linkage) and D-1 (Day 0/2 qualified) accepted | toward Day |
| L5-C1a | L1 `pending`; D1 two readings, `pending` under both | neutral |

The rulings lean Day by count. The reason is that the write-up errors they corrected leaned critic (section 5). I read this as correction, not bias.

### 2.3 Registered side predictions (from the write-ups' tables)

| Check | Day | Critics | Audit |
|---|---|---|---|
| F8a | 0/2 | 1/2 | 9/11 |
| F8b | Day band predetermined, no credit | critic band unreachable | 2/2 |
| F8c | 0/1 (0/4 cells) | 1/1 (4/4 cells) | 5/5 |
| F8d | 0/1 as printed (D2, the latency half, hit but does not separate the sides) | 1/1 (C2 does not separate the sides) | 6/6 |
| F8e | 0/2 | 2/2 (CRIT-E2 is the audit's steelman) | 7/7 |
| L5-C1a | 0/1 | 1/1 | 6/10 |
| **Total** | **0 of 7** (1 of 8 if F8d's conjunction is split) | **6 of 7** | **35 of 41** |

The audit wrote every side prediction. F8e's DAY-E2 encoded the audit's own cross-DFE reading of Q134, and the review (D-1) found that the held text reads temporally. Only F8e prints a gloss on its tally. F8a, F8c, F8d and L5-C1a print side counts without the sentence MA-29 asked for.

## 3. Outcome pattern and reachability (ST-05)

| Check | Unreachable or near-unreachable outcome | Cost to | How found |
|---|---|---|---|
| F8a hard arm | H-D: R_int is pinned to 1 by an exact identity, so H-D was reachable only through extinction (C-3) | Day | review; the audit's design error (P10) |
| F8c | Day's 1/d fits (2-4%) only in the strong-selection hazard cells, which were non-discriminating by construction and carried no prediction (D2) | Day | fix pass |
| F8d | D1 (rate slower) sits inside Maruyama's invariance domain, a theorem the registration itself invokes (DS-1) | Day | review |
| F8e | DAY-E1 was asserted reachable at mean 0.003; no clonal or line1.5 control reached it (lowest 0.731). The smoke's "shown" came from one noisy cell | Day | write-up and review (C-3) |
| F8b | Critic band unreachable within E2's ranges (factor about 3 in supply) | critics | registered pre-check, before any run |
| L5-C1a | A CRITIC band had to survive two Day-favourable brackets (counted under MA-31) | critics | review K2 |

The soft Day band of F8a was shown reachable in the run (S2, R_int + 2 SE = 0.449 at n_mid 338). Of the six checks, only F8b and F8a soft demonstrated reachability before or in the run. The `design-check` skill already asks for "exhaustive reachable bands". This is a compliance gap, not a missing rule.

## 4. Verdict moves, withheld and applied

Applied: none. Withheld against the registration: none. Discretionary: one, F8a s5 S-C, which the lead declined. Built in: F8c (materiality ceiling exactly 25%), F8d (no claim node) and F8e ("none"). Stopped: F8b (pre-check) and L5-C1a (SENSITIVE and V-iw FAIL; either alone blocks, and they are independent).

R1 was applied the same way to Day in F8c: "/ d" moves 18,310 by 20.0%, so it is a slip. The F8b R1(i) ruling was also applied to Day. Both kept Day's statements out of `arithmetic-error`.

ST-07 said the failure record never helps Day. This batch has three counter-instances: F8c's slip, F8b's R1(i) and L5-C1a's withheld CRITIC.

## 5. The audit's own errors in this batch, and whom each favoured before it was caught

Of the 13 MAJOR write-up items the reviews found, 9 favoured critics and 4 favoured Day.

**Favoured critics (9):**
- F8a C-1: "n_open = n_mid by construction".
- F8a C-2: realised N of 73 to 303 not reported.
- F8a C-3: hard R_int pinned to 1, yet H-C was offered as evidence.
- F8b D1: Day's own supply sentence not quoted.
- F8c D1: V1 credited to Hancock although the key step is Day's d.
- F8d DS-1: the theorem domain was dropped.
- F8d DS-2: latency materiality asserted, not computed.
- F8e C-1: E-C attributed to linkage although the clonal controls show about 70% of it.
- F8e D-1: Day 0/2 printed without the write-up's own qualifiers.

**Favoured Day (4):**
- F8b K1: the strongest critic inference was not drawn.
- F8b K2: the margin was shown on the probability scale, about 3 orders of magnitude, while in supply units it is about 3x.
- F8c K1: Day's reading was hedged further than his own derivation allows.
- F8d CS-1: the latency credit inverted the sentence's subject.

**Design-level errors.**
- F8a hard-arm identity (critics).
- F8e DAY-E2 encodes the audit's reading of Q134 (critics).
- L5-C1a bracket tilt (Day).
- F8a move asymmetry (Day).
- E2's own "verdict-changing simulation", which could not occur (neither side; it fixed the outcome).

**Other errors.**
- The lead's "not settled" (vocabulary).
- The lead's task count of 149 against 148 (corrected the same morning).
- The E2 "claimant's model" arithmetic: 0.0276, not >= 0.03.

Every write-up MAJOR was caught before integration. The lean is the same as in earlier passes: write-ups drift toward crediting critics, and designs drift toward protecting Day's status quo.

## 6. Independence, speed and the record

**The lead's roles.** One lead instance did all of the following:
- wrote every brief and every fix-pass ruling;
- made the s5 call;
- wrote the L5-C1a ruling on row (iv) before its review (c02cbc3, 23:22) and briefed the reviewer with it;
- filled the F8e Block R itself (5c7d829, "mechanical fill by the lead");
- corrected a host record.

The F8e integration followed Block R three minutes later. Block R was excluded from the F8e review (7e92c77). The F8a review used it only as a qualifier. That makes it the one result section in the batch that no reviewer checked as such. I recomputed its z (-0.519) and its letters from `f8e_compare.json`. They are right.

**Briefs not in git.** Review briefs for F8b, F8c, F8d and L5-C1a are not in `research/checks/briefs/`. AGENTS.md says "commit each brief before spawning"; ROADMAP B57.

**Speed.**

| Check | Write-up to review | Fix pass to integration |
|---|---|---|
| F8d | 5.5 min | 3 min |
| F8b | 6 min | 3 min |
| F8c | 6 min | 3.5 min |
| L5-C1a | 14 min | 4 min |

The reviews were nonetheless substantive (13 MAJOR). Speed is recorded here as a fact, not as a defect.

**Concurrency.** Commit times show at least three agents at once around 22:45-22:50 and 23:18-23:41: write-ups, reviews and D-50 side tasks interleaved. At least five items were in flight. This was within D-45, D-49 and D-50 ("about three"). It was not within AGENTS.md or `OPERATING-PROCESS.md` (1 agent, D-22; 2 items in flight). Memory notes say at most 2 local under RAM pressure. Recorded, not policed. While this pass ran, an analyst was writing F8f.

**Held raw copies.** Two fix passes could not find a cited held copy on the workstation, na-workhorse or builder:
- evo005 under `refresh-2026-11-01`: re-fetched, sha256 recorded.
- `gene-flow@L3` under `refresh-2026-11-08`: not re-checked. F8d was integrated anyway, with this disclosed in the commit, although its Open said "before integration".

Over the whole repository, 43 of 76 `sources/raw/` directories cited in `docs/` and the results files are absent from the workstation (253 of 1,358 path references). They may sit on another machine (the Paperclip server was not checked).

## 7. Drift from write-up to files of record (sample of nine edits)

**Matching (6).** These match the write-up and my recomputation:
- F2 and Gc external comments and scopes (R4-F8a "Proposed").
- E2's F8b paragraph (bounds, lambda, about 3x).
- E7's F8a paragraph (56x, 86x, 19.1x; the F8e letters).
- C1a band medians against `l5c1a_analysis.txt` l.91-101.
- A4c's 20.0% / 21.1% R1 figures.
- M-126 `evidence_loc` ranges.

**Drifts (3, plus one cosmetic):**
1. **A4c attribution.** The A4c comment says its hazard field reading follows the "lead ruling in briefs/F8c-fix-pass.md". That brief rules only on the evo005 sentence. A4c's reading comes from review D3, accepted in the fix pass.
2. **Stale F8e paragraphs.** The F8e paragraphs in E6, E7, A5b and A5d still say "F8a, whose own write-up is in progress". Each sits directly above the integrated F8a paragraph.
3. **C1a range.** The C1a claim paragraph and `RESULTS.md` l.709 print "rho 0.21 to 0.72 at s >= 0.03, every 95% upper limit below 1". They drop the write-up's next sentence, "Hard s = 0.03 is near 0" (median 3.6e-7, range 0-0.033). The printed range misstates the cells it describes, in the critics' disfavour.
4. **Rounding (cosmetic).** "Above 1282 (more than 5.6x)" in R4-F8a l.247 and F2: 1282 / 230 = 5.57.

## 8. Math-map work D-44 to D-49 (process only)

**Followed.** The owner's words are pasted for D-44 to D-51. D-44 used no CPU. Seeded spot checks were run as D-40 prescribes:

| Seed | Task | Result |
|---|---|---|
| 48 | eli-objects | as recorded |
| 49 | T2 | eli15 4/7, then rewritten |
| 50 | T3 | as recorded |
| 52 | F3 | 6/6 |
| 53 | F6 | 4/4 |
| (none) | F5 | 2/2 quotes |

**Sample sizes are unstated.** F3's 6 of 490 tagged items bounds the error rate at about 39% (zero failures in 6, 95% one-sided). The one check that found failures (T2, 3 of 7) led to a rewrite of 161 entries. That shows the samples can bite, and that small ones leave wide margins.

**Public text and parameters.**
- The public notebook and ledger pages carry 396 plain-language texts (162 objects and 234 nodes). The texts were written before this batch's integrations and are not regenerated from claim files.
- The 124 parameter entries were merged with `verified: false`, which is disclosed.

**Worktrees and pre-registration.** D-45's worktree method (one worktree per agent) is the cause of MA-34. A registration committed in a worktree is not on any remote until the lead merges it.

## 9. The board

`docs/research/status.html` (upd26) has been patched but not yet republished; D-26 requires the patched page to reach `master` and the public URL to return 200. Its header says "counts as of 2026-12-11 (D-50); most per-check detail below is as of 2026-10-13". Stale sections:
- "Review round for R4 / Three reviews done" describes the tier that D-40 superseded.
- "Next" names the 2026-10-13 milestone post and pass vii as current.
- "Criticality layer" counts MA-01 to MA-30.

None of the six checks has a per-check section. The disclosure is honest. The sections are still wrong in place.

## Findings

### MA-31. Registered moves favour Day in both checks that could move a field
**Severity** MAJOR. **Category** symmetry, severe testing. **Evidence:** section 2.1; `f8a_m505_m604.py` s5 (l.115-124); `l5_c1a_randsnp.py` s5 (l.147-180); `briefs/F8a-integrate.md` ("Lead call on the s5 option"); REVIEW-R4-L5-C1a K2.

**Finding.** A Day outcome carried a direct registered move. The mirror critic outcome carried "stays `contested`", "the lead's call" or a prior ruling. The stated reasons for caution apply to both outcomes. F2 is load-bearing.

**Remedy.**
- *No-decision fix for F8f (now in design):* state each band's mirror move in the docstring, or argue the asymmetry there, before registration.
- *Proposal (n), held:* a mirror-move test in `design-check`.

**Helps** Day; the fix helps neither side. **Concordance** new; related to pass vii's MA-24 and ST-07.

### MA-32. Day-side outcomes unreachable in four of six checks
**Severity** MAJOR. **Category** severe testing (ST-05). **Evidence:** section 3.

**Finding.** The four Day-side cases are F8a hard, F8c strong selection, F8d D1 and F8e DAY-E1. On the critic side there were two: F8b, caught by its pre-check, and L5-C1a, counted under MA-31. Reachability was demonstrated before the run only in F8b.

**Remedy.** Every design shows each side's band reachable inside the grid, by a registered pre-check (F8b style) or a stated in-run control. The skill already asks for this. **Status** open (agent: analyst at design, lead at brief).

**Helps** critics while unremedied. **Concordance** repeats ST-05 and MA-24, with four new instances.

### MA-33. Rule RD has two criteria; the field reading was chosen by either, case by case
**Severity** MAJOR. **Category** rule application, consistency. **Evidence:** `R4-X1-verdict-rule.md` l.198 ("closest to literally true, best supported"); `briefs/F8a-fix-pass.md` C-1; `briefs/F8c-fix-pass.md`; `briefs/F8d-fix-pass.md`; claim files F2, Gc, A4c.

**Finding.** The four field-reading choices in this batch used different criteria:

| Statement | Criterion used | Reading in the field | Effect |
|---|---|---|---|
| F8a soft arm | textual support ("the quote's own words") | (a), giving S-C | (b) would leave Day at S-U |
| F8c evo005 sentence | textual support (Day's own derivation) | per-generation | a 20% slip; hazard gives 16% |
| A4c (Duffy) | textual support | hazard | Duffy "approximately right" |
| F8d | most defensible | L-a | Day supported conditionally |

Direction: two against Day, one for Day, one for a critic. No value moved. The choice decides F2's move if F8f at N = 1e4 gives S-C.

**Remedy.** *Proposal (m'), held,* extending (m) and B59: state a precedence between the two criteria, or always record both and let neither set the field (D-28 standing rule). Verdicts it could move: none now. Prospectively it moves F2 and Gc external annotations, and their values once a move is licensed. **Helps** mixed. **Concordance** repeats MA-22 and AS-04; B58's register would have shown it.
**Status** resolved by owner decision D-71 (2026-12-12): record both readings, neither sets the field; F2 and Gc stay `contested`.

### MA-34. Pre-registration evidence is weaker for F8a and F8b, and PREREG-STATUS is stale
**Severity** MINOR. **Category** pre-registration. **Evidence:** section 1; `f8a_main.host`; reflog of `origin/research`; D-51.

**Finding.** F8a's main run started 2 min 15 s before its registration reached any remote, and the smoke ran on worktree-only commits. F8b's script and output were pushed together. PREREG-STATUS has none of the six checks.

**Remedy.**
- Regenerate PREREG-STATUS with hand notes for F8a (worktree), F8b (same push) and F8e (smoke-informed PE1 and PE3).
- *Owner question O-31* on worktree pushes.

**Status** open (agent: integrator) plus O-31. **Helps** neither. **Concordance** repeats MA-25 (B56).

### MA-35. One instance is author, briefer and judge; Block R unreviewed; four review briefs not in git
**Severity** MINOR. **Category** independence. **Evidence:** section 6.

**Remedy.**
- Commit every review brief (B57).
- Send any results text the lead writes after a review to the next reviewer of that object. F8f's review should read F8e Block R.

**Status** open (agent); O-26 is still open. **Helps** neither, though the review corrections in section 5 ran Day-ward. **Concordance** repeats MA-21. Graded MINOR here because the reviews corrected the lead (L1) and found 13 MAJOR items.

### MA-36. The audit's errors lean one way at each stage; side tallies print without the gloss
**Severity** MINOR. **Category** balance (hard rule 1). **Evidence:** sections 2.3 and 5.

**Finding.** Write-up MAJORs ran 9 critic-favouring to 4 Day-favouring. Design asymmetries ran Day-ward. The tally is Day 0 of 7 and critics 6 of 7, all on predictions the audit wrote; one Day prediction (F8e DAY-E2) encoded the audit's own misreading. Four write-ups print the tally without a gloss.

**Remedy.** Add the gloss sentence. For any Day prediction not taken from a Day quote, label it "the audit's construction", as F8e does for critics. **Status** open (agent). **Helps** critics in presentation. **Concordance** repeats MA-29 and MA-06. It partly disagrees with ST-07 (see section 4).

### MA-37. Write-up to claim-file drift (3 of 9 sampled edits)
**Severity** MINOR. **Category** integration. **Evidence:** section 7.

**Remedy.**
- Fix the A4c attribution.
- Delete "whose own write-up is in progress" in E6, E7, A5b and A5d.
- Add "hard s = 0.03 near 0" beside the C1a and RESULTS range.
- Change "more than 5.6x" to "more than 5.5x".

**Status** open (agent: integrator). **Helps** mixed; item 3 helps Day slightly. **Concordance** repeats MA-28.

### MA-38. Cited held raw copies cannot be found
**Severity** MINOR. **Category** source integrity (hard rules 2 and 3). **Evidence:** section 6; R4-F8d Open; R4-F8c C7.

**Finding.** Two quotes in this batch could not be re-checked against held text on three hosts. One was re-fetched. The other was integrated unchecked. 43 of 76 cited raw directories are absent from the workstation.

**Remedy.**
- The lead locates the copies (the Paperclip server is the likely host) and records the host of each held directory in its harvest log.
- Re-check `gene-flow@L3` before any verdict rests on M-126.

**Status** open (agent: lead). **Helps** neither. **Concordance** new.

### MA-39. Spot checks on math-map work have no stated sample size
**Severity** MINOR. **Category** verification. **Evidence:** section 8.

**Finding.** F3 sampled 6 of 490 items, bounding the error rate at about 39%. The public ELI texts are not regenerated from claim files after integrations.

**Remedy.** *Proposal (o), held:* new process machinery needs the owner (OPERATING-PROCESS "Do not"). Fix a minimum sample, for example the larger of 15 items or 5%. Label public ELI text with the commit it was written from. Verdicts moved: none. **Helps** neither. **Concordance** new.

### MA-40. Documents and practice out of step
**Severity** COSMETIC. **Category** process record. **Evidence:** sections 6 and 9; `OPERATING-PROCESS.md` Limits and "Do not"; `.claude/skills/close-batch`; D-38.

**Finding.** Several documents disagree with practice or with each other:

| Topic | What the documents say | What happened, or what disagrees |
|---|---|---|
| Agents at once | 1 (D-22) | up to 4 (D-45), "a couple" (D-49), "about three" (D-50), at most 2 local (memory) |
| Items in flight | 2 | at least 5 |
| Load-bearing nodes | "Don't start a check on a node that isn't load-bearing", naming L5-C1a as an example | five of six checks were on non-load-bearing nodes; the owner authorised F1 (D-45) |
| Criticality pass | one, on the R5 draft only (D-38) | `close-batch` and the D-50 plan put one before each milestone post; this pass is one |
| Gap trailer | the on-gap share in weekly reports | all 131 commits carry `Gap: owner`, so the share is saturated |
| Board | current content | the stale sections listed in section 9 |

**Remedy.** The owner answers O-30 and O-32. The agent then edits AGENTS.md, OPERATING-PROCESS.md and the board at the next patch. **Status** needs owner. **Helps** neither. **Concordance** repeats MA-30 and MA-20 (O-24 and O-29 lineage).

## Concordance with earlier passes

- **Repeats (7).**

  | This pass | Earlier findings | What is new |
  |---|---|---|
  | MA-32 | ST-05, MA-24 | four new instances |
  | MA-33 | MA-22, AS-04 | the two RD criteria |
  | MA-34 | MA-25 | worktree commits |
  | MA-35 | MA-21 | Block R, missing briefs |
  | MA-36 | MA-29, MA-06 | |
  | MA-37 | MA-28 | |
  | MA-40 | MA-30, MA-20 | |

- **New (3):** MA-31, MA-38, MA-39.
- **Closed by this pass:** none. B56 (PREREG-STATUS) and B57 (commit reviewer briefs) remain undone, so MA-25 and the brief part of MA-21 stay open.
- **Overtaken by owner decision, not closed.** MA-23 (one review on a flip) and MA-26 (one agent for both steelmen) criticised what D-40 later made the standard. Recommendation: record them as accepted by the owner under D-40, which satisfies the proposed exit criterion for MAJOR findings.
- **Confirmed:** pass vii's finding that reviews correct the lead in both directions (L1 here). Its finding that reachability failures concentrate on Day's side is also confirmed, with four new instances.
- **Disagrees in part with:** ST-07. R1 and two stops kept Day statements out of error or `contradicted` in this batch.

## Remediation

**No-decision fixes done in this pass:** this file, and the pointer section in `README.md`.

**No-decision fixes listed for others** (outside this pass's write scope):
1. Brief F8f's designer on MA-31 (mirror moves) and MA-32 (reachability pre-check for both sides) *before* F8f is registered.
2. Regenerate PREREG-STATUS with hand notes (MA-34).
3. Commit the four missing review briefs if they still exist (MA-35).
4. Make the four claim/RESULTS edits in MA-37.
5. Locate the held raw copies and re-check `gene-flow@L3` (MA-38).
6. Add the side-tally gloss in the milestone post and the four write-ups (MA-36).
7. Update the board's stale sections at the next patch (section 9).
8. Copy O-30 to O-32 into `DECISIONS.md` as open items, and the B-rows into `ROADMAP.md`.

**Proposals, held back** (rule-freeze procedure; none applied):
- (n) a mirror-move test in `design-check` (MA-31). It could make F2 and Gc external moves toward `contradicted` (scoped) registered rather than discretionary.
- (m') a precedence between RD's two criteria (MA-33). It could move the F2 and Gc field annotations, and A4c's evo005 row.
- (o) a minimum spot-check sample and commit-stamped ELI text (MA-39). It moves no verdict.

**Owner questions (open; for `DECISIONS.md`):**

**O-30.** After D-50 ends, how many agents may run at once, and how many items may be in flight? AGENTS.md says 1 (D-22). This batch ran about three under D-50. Memory notes say at most 2 locally when RAM is short.

**O-31.** When an agent pre-registers in a worktree, must the registration commit be pushed to a remote, on any branch, before a host launch? The alternative is that "committed plus md5" is enough, which is what hard rule 5 literally says. F8a's main run started 2 min before its push.

**O-32.** Is the criticality pass run once, on the R5 draft (D-38), or before each milestone post (`close-batch`, D-50 plan)?

## What I did not examine

- The arithmetic of any check beyond the recomputations listed in the summary.
- The steelman content of the six reviews beyond item counts and directions.
- The 396 ELI texts for balance.
- `described.yaml` quotes against raw text.
- The argmap and defeater entries for the six checks.
- The Paperclip server, for the missing raw copies.
- Whether the F8a and F8e host processes read each other's partial outputs; I relied on the docstrings' statements.
- The F8f script being written now. I did not read it.
