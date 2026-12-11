# Method audit, 2026-12-11 (b): catch-up on reviews #81 to #98, the O-5 work and the weekly refreshes of 2026-10-14 to 2026-12-09

*Pass ix. Reviewer: a fresh same-model instance (Claude). It is not blind to the project and it is not the integrator. It took no part in any check, review, ruling, fix pass, integration or refresh under review. Brief: `research/checks/briefs/criticality-81-98.md` (b568a4a). Scope: commits `cb5ed16..cf9e0b0` (400 commits, 2026-10-13 to 2026-12-09). I examined the commits that belong to the nine checks of reviews #81 to #98 (Q93close, B2f, VID-01-score, L2, B1e-Q2, L3, A2e-fidelity, B3-internal, E5-external), the O-5 work that falls in the same days (the D-21 revert, its six reviews, the lead's rulings and six ruling checks), the F1a fix pass and the eleven weekly refreshes (2026-10-14, -15, -17, -18, 11-01, -08, -15, -22, -29, 12-06, -09). The procedure is the same as pass viii (`METHOD-AUDIT-2026-12-11.md`). This pass changed no verdict, rule, vocabulary, claim file or shared file. Proposals are held back. Owner questions are numbered O-33 to O-35 and are written here only. Moving them into `DECISIONS.md` and rows into `ROADMAP.md` is the lead's job.*

## Executive summary

**Sound.**
- **Scripts match the host records.** All five checks that have a host record match it. I recomputed each md5 from the registration blob: B2f `bbe870a5…` (4213c5e), B1e-Q2 `196b3c78…` (68fcefb), L2 `1d3b20f1…` (ade0542), L3 `ae4a764e…` (f5b7e5e) and E5-external `50567901…` (4cfe7e5).
- **Registrations reached a remote before launch wherever I could check.** B2f's registration was pushed at 19:32:53Z and its run is dated 19:33:23Z, 30 s later (reflog of `origin/research`). The E5 host record names research HEAD `090b04e`, which descends from the registration `4cfe7e5`. L3's host record says "script commit f5b7e5e (pushed)".
- **The review log's totals reproduce.** Over #81 to #98 I count 0 BLOCKER and 48 MAJOR (47 distinct; #97's K-1 shares C-1's fix), as in the catch-up post. I also recounted the post's corrections table: 9 errors favoured critics and 4 favoured Day before they were caught. That reproduces too.
- **Spot recomputations agree.**
  - E5: D_min = 708 − 455/2 = 480.5. Band B2's bar is 2 × (708 + 906) = 3,228. Both match `raw/e5_external.out`.
  - VID-01-score: 252,000 / 27,600 = 9.13. Against the printed 8 that is a 12.4% gap on 9.13, or 14.1% on 8.
  - L3: 28,565 / 29,925 = 0.955. 2,631 / 191 = 13.8.
  - A2e external: 798 / 191 = 4.18.
  - Q93close: 7,000 / 25 / 4 = 70, and 2 My / 25 / 4 = 20,000.
  - Day's concession: 398,673,272 / 2 = 199,336,636, which is 2.76% under 205 M.
  - Cambridge Rate Equation: 3.58 / 2.597 = 1.379 and 5.96 / 4.328 = 1.377. At 20 years per generation, 2.597 M generations is 51.9 My.
- **Rulings came before fix passes in five of the six checks with a ruled conflict**: VID-01-score (9699aa9 before 88c444d), L3 (19abd40 before e5e1a7d), A2e-fidelity (25af01a before da89938), B3-internal (177c68f before 4360f38) and E5-external (7899b32 before 3269481). B1e-Q2 is the exception (MA-48).
- **Most review briefs are now in git.** 12 of the 18 reviews have a committed brief, which is progress on B57. The six without one are #81, #82 and #87 to #90. The O-5 review brief states the lead's suspicions in a labelled section ("What the lead already suspects"). Both suspicions aim at audit steps that had gone against Day.
- **RD was applied to the most defensible reading on Q93 and B1e, in Day's favour both times.** On Q93 the status-first reading is TRUE with slack. On B1e, reading A is the relay of Hard Limits' asymptote. On both nodes "closest to literally true" and "best supported" pick the same reading, so MA-33's precedence problem does not arise.
- **The D-21 premise error was caught three times independently and recorded, not quietly fixed** (`DECISIONS.md` l.109).
- **E5's registration disclosed its own reachability limits** (docstring l.75-77).

**Not sound.**
- **D-21 rested on a misstated premise, and the decision never came back to the owner (MA-41).** The owner reverted two load-bearing fields on a question that said both values favoured Day. Both had gone against him. The lead, not the owner, ruled that the answer stands. D-21's condition, three reviews per field, was met on 2026-10-13 and then superseded by D-40. Neither field has a route back to a value. One of the two owner items they wait on (O-17) has no row in `DECISIONS.md`.
- **The checks of lead rulings were removed on a question that did not give their record (MA-42).** Three of the six checks overturned a lead ruling, and each overturned ruling had erred against Day. The owner was asked whether to drop "checks of the Lead's rulings" (D-38) without being told this. After D-38, all three rulings in the window went to the critic-side or correctness section over the Day section, unchecked.
- **A2e fidelity, a load-bearing field, moved to `unverifiable` on the less charitable reading (MA-43).** The lead ruled against the correctness section's own MAJOR and against the record's precedent at A2. The field is marked "not reading-dependent". It was integrated "PENDING OWNER APPROVAL", and that approval stage was then dropped by an owner decision that `DECISIONS.md` does not record.
- **16 review and ruling-check files in the window are missing from the numbered review log (MA-44).** At least three BLOCKERs exist only in those files. FMnull-S4 has had a Day-side steelman and no critic-side section since 2026-10-19.
- **Reachability and registered moves are again tilted against Day (MA-45):**
  - E5: Day's `contradicted` was unreachable.
  - L3: critic rows reach `contradicted`, while Day's best row stops at a lean.
  - B1e-Q2: Day's Q1 bands rested on identities and could not fail.
- **Process.**
  - Weekly refreshes walked Day's venues in 11 of 11 passes and the critics' watch-list venues in 0 of 11 (MA-46).
  - None of the nine checks has a PREREG-STATUS row (MA-47).
  - On B1e-Q2 the D-24 order was broken, and the lead's own commit silently reverted a fix pass (MA-48).
  - Three drifts turned up in ten sampled edits (MA-49).
  - Five triggers for a criticality pass, and 53 days without a board patch, passed without a pass or a post (MA-50).

**The window's verdict moves, in one line.** Seven fields changed (counted below as six moves, the two B1e fields being one). Each traces to a registered band, a reading table or an owner decision, and none was applied against its registration. By direction:
- **The two against Day are on load-bearing nodes.** A2e fidelity and E5 external moved on one combined review each, under D-40.
- **The four for Day are not.** Two were the D-21 reverts, which are procedural and removed against-Day values. The others are B1e internal and Ge internal, and neither node is load-bearing.
- **B1e external is mixed.**

## 1. Pre-registration integrity

| Check | Registration (commit) | Launch / run | Script md5 = host | Registration before run | Label |
|---|---|---|---|---|---|
| Q93close | 0ee6292, 13:32:52 -0600 | local; write-up 33580df at 13:34 | no host record | committed and pushed (13:32:53, with 4213c5e) before the write-up; no md5 tie | none in PREREG-STATUS |
| B2f | 4213c5e, pushed 19:32:53Z | 19:33:23Z (`b2f.host`) | yes `bbe870a5` | yes, 30 s | criterion-only (docstring l.5); no row |
| VID-01-score | e857d1f (markdown), 23:12 | scoring 31d7f0d, 23:19, after the MITTENS 3.0 re-fetch | n/a (no script) | yes for the re-fetch; the harvest had been read and reviewed (38a1950) | no row |
| L2 | ade0542, 22:17Z | 23:36 UTC (`l2_main.host`) | yes `1d3b20f1` | yes | no row |
| B1e-Q2 | 68fcefb, 21:41Z | b50b6d9, 00:19Z | yes `196b3c78` | yes | criterion-only (RESULTS l.685); no row |
| L3 | f5b7e5e, 10-13 22:43Z | 10-19 01:17 UTC (`l3_amk.host`) | yes `ae4a764e` | yes, "pushed" | no row |
| A2e-fidelity | criterion 0fd4581, 08:25:41Z | scoring 0f8f64a, 08:27 | n/a | 2 min before, by the agent that had read the material (brief A2e-analyst-3 step 1) | no row |
| B3-internal | none | write-up 26dabc8 proposes a value directly | n/a | no registration | no row |
| E5-external | 4cfe7e5, 07:57:25Z | 07:59:48Z (`e5_external.host`) | yes `50567901` | yes; host HEAD 090b04e descends from it | criterion-only, "disclosed, not blind" (l.33-35); the only PREREG-STATUS row is the old `E5 / E6` |

Committed outputs I hashed: `e5_external.json` `bc70c46e…` and `.out` `efadb2c3…` match the host record.

## 2. The verdict moves of the window, against MA-31, MA-32 and MA-33

| Move | Licensed by | Mirror moves symmetric (MA-31) | Reachable both ways (MA-32) | RD-consistent (MA-33) | Helps |
|---|---|---|---|---|---|
| **B internal → `pending`** (D-21, `2740ded`) | owner decision on a misstated premise (MA-41) | the tier rule reverts either direction | **no route back**: the re-ruled scoped `holds` (B-R11..B-R19) is held behind EVO-83 MAJOR-7/8, an owner item | the reverted value's RD use was overturned by EVO-73 (B-R4 BLOCKER); the re-ruling applied RD as written | Day in effect (removed `non-sequitur`); withholds a re-ruled scoped `holds` |
| **A2e external → `pending`** (D-21) | as above | as above | **no route back**: waits on O-17, which has no row in `DECISIONS.md` (ROADMAP C21: "proposed, not yet recorded") | count reading, not reading-dependent (owner-approved 2026-10-11); consistent | Day in effect (removed scoped `contradicted`; EVO-74 found A-R5 survives) |
| **B1e internal `holds`, external `contested`** (B2f, `1d0bf6c`) | the B2f registration's reading map (l.125-147), moved to B1e by #82 C2 | yes: reading B maps directly to `non-sequitur` / `contradicted` | yes: P3 could hit or miss | yes: reading A is both the most defensible and the closest to literally true | Day (internal); mixed (external) |
| **Ge internal `holds`** (VID-01-score, `cc0a750`) | band 4a, registered in e857d1f before the re-fetch | mild tilt toward Day: 4a/4b give a direct `holds`, 4c gives "re-derived, `pending` or lower" | 4c was reachable by the text search; both sides predicted 4a, and Ge's file already stated the fact, so this was a lookup rather than a test | n/a | Day |
| **A2e fidelity → `unverifiable`** (`97299d8`) | criterion K3 plus the lead's ruling on conflict 1 | the criterion is symmetric; the ruling went to the critic section against both the correctness section and the Day section | `accurate` was unreachable on held material (nothing cited is held); `pending` was reachable only through the ruling the lead declined | **no** (MA-43) | critics |
| **E5 external → `supported`, scoped** (`199276b`) | registered bands A2 \| G5; ruling K-1 = the registered band | the form is symmetric (a conjunction each way) | **no**: Day's `contradicted` needs C2 and D5, both ruled out by L6 (disclosed); `contested` needs B2, i.e. 3,228 of Ara-2's 3,488 PASS mutations at mid frequency (measured: 455) | n/a; the Day point survives in the scope note | critics |

Checks in the window that moved no field, read against the same tests:
- **L3.** Critic rows B1 and B2 give `contradicted`. Day's best row, B6, stops at "contested, leaning supported" because of HM7, and needed P of about −0.107 (#94 D1). The registration states L3 cannot end D-21's `pending` by itself (l.215-216), so it could move no field.
- **B1e-Q2.** The Day-side Q1 bands rested on identities and could not fail (#90 C3, #91 D4). The registered X flip toward `misread` fired on the audit's float bug (#90 C2) and was withdrawn (B-R34).
- **VID-01-score Q2.** This is the one critic-side instance: the registered criterion was stricter than the audit's operative `contested` (#85 M5), so A5h external stayed `pending` (R-14).

## 3. Lead rulings and the checks of them

**Rulings and their direction.** For each ruling I give the direction the record states. Where none is stated, the column says "not stated".

| Rulings | Commit | Conflict / subject | Direction | Checked? |
|---|---|---|---|---|
| R-8..R-15 (VID-01-score) | 9699aa9 | 3 reviews | R-8 critics (regrade of (c) declined); R-12 and R-15 Day (qualifications carried; Open list rebalanced); R-13 critics (audit error recorded); R-9, R-11 and R-14 not stated | R-9 by #86: sound |
| B-R1..B-R10 (B internal) | 35b196a | O-5 reviews | against Day (`non-sequitur` kept) | EVO-73: **B-R4 fails (BLOCKER-1)**; field takes scoped `holds` |
| A-R1..A-R9 (A2e external) | 35b196a | O-5 reviews | against Day (scoped `contradicted`) | EVO-74: survive; margin "too wide" |
| L-R2 (L5 / claim C) | 35b196a | L5 steelmen | against Day | EVO-75: survives in its conditions, 3 MAJOR |
| B-R11..B-R19 (B re-ruling) | 9f863fd | after EVO-73 | Day (scoped `holds`) | EVO-83: no BLOCKER; **B-R12's second ground false** |
| L-R11..L-R16 (L5 / claim C) | 588943f | registered owner question | against Day (R-d refused) | EVO-82: **BLOCKER-5**, "asymmetric use of RD's second sentence; false precedent" |
| B-R31..B-R34 (B1e-Q2) | 44a1c60 | D1 against SC1, D3 against SC4, P7 | B-R32 against Day (QB `contradicted`); B-R34 Day (P7 mis-specified) | EVO-94: **B-R32 rejected**; B-R35 sets `contested` |
| R1-R6 (L3) | 19abd40 | 3 reviews | not examined | no (D-38) |
| conflict 1 (A2e-fidelity) | 25af01a | MAJOR-1/MAJOR-2 against the critic section | critics | no (D-38) |
| C-1/K-1 against D-1 (B3-internal) | 177c68f | `holds` against `pending` | correctness and critic sections over Day's | no (D-38) |
| K-1 against D-1 (E5-external) | 7899b32 | `supported` against `contested` | critic section over Day's | no (D-38) |

**What the checks found.** Six checks ran (EVO-73, EVO-74, EVO-75, EVO-82, EVO-83 and EVO-94):
- **Three overturned a lead ruling:** B-R4, L-R11/L-R12 and B-R32. Each of the three had erred against Day.
- **One found a false ground** in a ruling that favoured Day (B-R12).
- **Two let their rulings stand.**

On 2026-11-01 the owner was asked: "Should the team switch to the leaner review rules: … no checks of the Lead's rulings …?" (D-38, verbatim). The question did not give this record. After D-38, three of three rulings in the window went against the Day section:
- **E5:** the registered band governs under hard rule 5. I judge this sound.
- **B3:** rule RD ranks readings of a quote, not ways of joining several quotes. I judge this sound on the text.
- **A2e-fidelity:** I judge this one not sound (MA-43).

## 4. The audit's own errors, recounted

The catch-up post's table reproduces as 9 for critics and 4 for Day. That table leaves out the lead's errors that only the unlogged ruling checks caught (MA-44). Adding them:
- B-R4 kept `non-sequitur` on a false textual ground. It favoured critics.
- L-R11/L-R12 refused a Day-favourable reading by a test that B-R13 did not apply to B. It favoured critics.
- A-R5 stated its margin too wide. It favoured critics.
- B-R12 rested on a false input-list ground. It favoured Day.

With these the count is **12 for critics and 5 for Day**, so the lean holds.

The D-21 premise error moved no value by itself. The owner decision taken on it did move two values, and both reverts removed a value unfavourable to Day. The post's line "not a verdict error" is true of the premise, but it does not say that the decision rested on it (MA-41).

## 5. Independence, speed and the record

- **Same-model loop.** Every review, ruling, fix pass and approval in the window was written by an instance of one model. From 11-01, the lead approved each worker's task within one to two minutes ("EVOA-NN approved").
- **Cycle times.** Measured from first commit to integration:
  - A2e-fidelity: 18 min (criterion 08:25 to integration 08:43).
  - B3-internal: 18 min.
  - E5-external: 34 min, including a 7-min review (6f8f565 08:07 to cf1fbf1 08:13) and a 1-min ruling.
- **The numbered log is incomplete (MA-44).** None of these files appears in `REVIEW.md`:
  - the six O-5 reviews (`research/checks/REVIEW-R4-B-internal-{correctness-2,steelman-day,steelman-critic}.md` and `REVIEW-R4-A2e-external-{correctness-2,steelman-day,steelman-critic}.md`);
  - the two L5 D-23 steelmen (`results/REVIEW-R4-L5-steelman-{day,critic}.md`);
  - the six ruling checks (`REVIEW-R4-B-internal-ruling-check{,-2}.md`, `REVIEW-R4-A2e-external-ruling-check.md`, `REVIEW-R4-L5-C-external-ruling-check.md`, `REVIEW-R4-L5-C-ruling-check-2.md`, `results/REVIEW-R4-B1e-Q2-ruling-check.md`);
  - the two FMnull-S4 reviews (`results/REVIEW-R4-FMnull-S4-{correctness,steelman-day}.md`).

  Eleven of these sit in `research/checks/` rather than `results/`.
- **Owner questions framed by the lead.** Two questions in the window carried the lead's framing. O-5/D-21 misstated a direction. D-38 omitted the base rate of the safeguard it proposed to drop. A third owner decision (2026-11-26, "drop the second stage … Verdict moves get the Lead review only", commit c9695b9) has no entry in `DECISIONS.md`.

## 6. Drift from write-up to files of record (sample of ten edits)

| # | Edit | Agrees? |
|---|---|---|
| 1-3 | R4-L2 placement paragraphs in H, H5, H8 ("sourced proxies for h"; external stays `contested`) | yes |
| 4 | E5 external comment and `verdict_scope` against `raw/e5_external.out` (708, 480.5, 57,500, 14) | yes |
| 5 | Ge internal against R4-VID-01-score band 4a | yes |
| 6 | B3 internal against R4-B3-internal (lead ruling, `pending`) | yes |
| 7 | B1e fields and scopes against B2f readings and B-R35 | yes |
| 8 | RH-29 and slips l.105 against R4-Q93close (two leading readings, `dialectic`) | yes |
| 9 | A2e fidelity: the claim file and `verdict_scope` say "PENDING OWNER APPROVAL", and so does the catch-up post; `gap-blockers.yaml` l.19 says "EVOA-17 done … lead-approved; owner approval stage dropped" | **no** |
| 10 | `DECISIONS.md` O-5 row l.59 still says "both moves are in Day's favour until re-reviewed", with no pointer to the l.109 correction | **no** |
| (outside the sample) | `R5-draft.md` l.49 gives E5 as "pending / accurate / pending"; the record is `holds / accurate / supported` | **no** |

## 7. The weekly refreshes (2026-10-14 to 2026-12-09)

- **Coverage is one-sided.** Eleven passes ran. Each one walked Day's blog and Zenodo. Steps 4, 6 and 7 of `HOWTO-refresh.md` (the Pharyngula and Camestros feeds, Reddit, Peaceful Science) are critics' venues, and the refresh files record them as "not walked" in all eleven passes (for example `refresh-2026-10-14.md` l.10 and `refresh-2026-11-15.md` l.10). Bluesky was walked once, on 10-14. "No new critic text on MITTENS" is therefore a statement about the venues that were checked. The post says so in its refresh section, but not in its lead bullet.
- **Two Day items have no owner question behind them.**
  - Day's concession of 205 M → 199,336,636 (blog, 2026-10-15) is in `refresh-2026-10-15.md` and `-10-17.md` only. It is described as "held for the owner", but it has no O-row, no ROADMAP row, and no entry in `parameters.yaml` or `ledgers/versions.md`. Recording a correction by Day in the versions ledger is bookkeeping and needs no owner decision.
  - The ally paper (Hössjer, Zenodo 23421901) was not downloaded.

## Findings

### MA-41. D-21 was decided on a misstated premise, and the reverted fields have no route back
**Severity** MAJOR. **Category** owner process; verdict moves.

**Evidence**
- The question put to the owner said "Two results moved in Day's favour" (D-21, `DECISIONS.md` l.37). The effect column said "Both reverts remove a Day-favourable value". Both statements are false: l.109 records the moves as `holds` → `non-sequitur` and `contested` → `contradicted`.
- The l.109 correction says "D-21 stands: the tier rule asks for three reviews whichever way". That is the lead's judgement about what the owner would have answered. The owner was not asked again.
- D-21's condition, three reviews each, was met on 2026-10-13 (O5 1/6 to 6/6: 124ce23, f5104a4, f66ce55, 2662fed, 2897d2f, 5258b36). D-38 and D-40 then superseded "the tier parts of D-21".
- Neither field has returned to a value. B waits on EVO-83 MAJOR-7/8 (`gap-blockers.yaml` l.22-23). A2e external waits on O-17, which ROADMAP C21 calls "proposed, not yet recorded".
- The O-5 row (l.59) still states the false premise.

**Whom it helps**
- Day, on A2e external: the scoped `contradicted` survived EVO-74 and stays withheld.
- Critics, on B: the re-ruled scoped `holds` stays withheld.

**Remedy**
- O-33.
- Put a pointer to l.109 in the O-5 row.
- Record O-17 as an open row.

### MA-42. Checks of lead rulings were dropped on a question that did not give their record; every ruling since went against the Day section
**Severity** MAJOR. **Category** independence; symmetry.

**Evidence**
- The record of the six checks is in section 3. Three overturned a ruling, and every overturned ruling had erred against Day.
- D-38's question (verbatim at l.775) does not mention this.
- After D-38, three rulings out of three were made in one to two minutes, unchecked, and each went over the Day section (25af01a, 177c68f, 7899b32).

**Whom it helps** Critics, on the record so far. Two of the three later rulings look sound on their merits.

**Remedy**
- O-34.
- Proposal (p).

### MA-43. A2e fidelity was set on the less charitable reading of Day's reference list, against the record's precedent, and its approval was dropped
**Severity** MAJOR. **Category** verdict move; RD and rule C; load-bearing.

**Evidence**
- `REVIEW-R4-A2e-fidelity-combined.md` l.11 (correctness MAJOR-1) and l.24 (Day MAJOR-2) found the following:
  - Lenski 2023, "Revisiting the Design of the LTEE", is in the reference list (l.732-733) with no in-text call, and it is "the obvious candidate source" for Ne ≈ 3 × 10⁷.
  - `A2-ltee-gf.md` l.54 (the review says l.53) already counts the uncalled Barrick 2009 as a cited work of the same paper.
  - On that reading K3 gives "stop", not `unverifiable`.
- The ruling (brief A2e-analyst-4) held that an uncalled entry "is not a citation under rule F". It distinguished A2 because A2's table "does not use an uncalled entry to source a specific Day number". Rule F does not draw that distinction, and A2 does not state it.
- The value turns on how the citation structure is read, yet the claim file says "not reading-dependent" and gives no Readings table.
- The criterion's own K2 says cited works not held "are not `unverifiable` … nobody has tried".
- The value was integrated "PENDING OWNER APPROVAL" (97299d8). The approval stage was then removed by the owner's 2026-11-26 decision, which appears only in the c9695b9 commit message and `lead.md`. The documents disagree on the field's status (section 6, row 9).

**Whom it helps** Critics.

**Remedy**
- Proposal (q).
- O-35.

### MA-44. Sixteen reviews and ruling checks are missing from the numbered log
**Severity** MAJOR. **Category** record.

**Evidence**
- Section 5 lists the files.
- They hold at least three BLOCKERs: the B internal reviews ("1+1 BLOCKER", 54adad7), EVO-73 BLOCKER-1 and EVO-82 BLOCKER-5.
- The catch-up post's "18 reviews logged 0 BLOCKER" is true of the log and not of the window.
- FMnull-S4 (ROOT-FM, load-bearing) has had correctness and Day-side reviews since 10-19 (c2ae429, 9cf7521) and no critic-side section (`QUEUE.md` l.168). That breaks hard rule 1's equal steelman while it stands.

**Whom it helps** Neither side directly. It hides the record behind MA-42.

**Remedy** No-decision fix 2.

### MA-45. Reachability and registered moves tilt against Day again
**Severity** MAJOR. **Category** design.

**Evidence** Section 2.
- E5: `contradicted` was unreachable and `contested` near-unreachable.
- L3: critic rows reach the endpoint, while Day's best row stops at a lean, on a stated reason (HM7).
- B1e-Q2: Day's Q1 bands rested on identities.
- On the critic side there is one instance (VID-01-score Q2) and one tilt in Day's favour (Ge 4c).
- E5's registration printed a Day prediction at an outcome it had itself declared unreachable. Side tallies then score that prediction as a Day miss.

**Whom it helps** Critics.

**Remedy** Proposal (r) and pass viii's (n).

### MA-46. Refreshes walk Day's venues and not the critics'
**Severity** MINOR. **Category** search.

**Evidence** Section 7: 11 of 11 passes against 0 of 11. Day's 199,336,636 concession is not recorded anywhere a decision could be taken on it.

**Whom it helps** Mixed. Day's new text gets scrutinised and mapped. Critics' new text is neither credited nor checked.

**Remedy**
- No-decision fix 4: walk steps 4, 6 and 7, or state the unwalked range in the lead line of each post.
- Add a versions-ledger row for the concession.

### MA-47. The pre-registration record is thin for all nine checks
**Severity** MINOR. **Category** pre-registration.

**Evidence** Section 1.
- None of the nine checks has a PREREG-STATUS row.
- Q93close has no host record.
- B3-internal proposed a verdict with no registration.
- A2e-fidelity's criterion was written 2 min before scoring, by the agent that had read the material. Its analyst had expected `unverifiable`, and that is what it got.

**Whom it helps** Neither side.

**Remedy** Regenerate PREREG-STATUS (B56).

### MA-48. On B1e-Q2 the D-24 order was broken, and the lead's own commit silently reverted a fix pass
**Severity** MINOR. **Category** process.

**Evidence**
- Fix pass 3c9df34 says "no lead ruling written". Rulings B-R31..B-R34 came four days later (44a1c60), after integration "as bookkeeping only" (80ca7f1). B-R32 was then rejected (EVO-94).
- The lead's 9f863fd reverted R4-B1e-Q2.md to its pre-fix state from a second worktree. It was restored in 34535d2 (`DECISIONS.md` l.200).

**Whom it helps** B-R32 favoured critics until it was caught.

**Remedy** Recorded already. The open item is the pull-before-commit rule for worktrees, which is O-31's territory.

### MA-49. Write-up to record drift: three of ten sampled edits
**Severity** MINOR. **Category** consistency.

**Evidence** Section 6, rows 9 and 10, and the R5-draft E5 row.

**Remedy** No-decision fix 3.

### MA-50. Triggers for a criticality pass and a board patch passed by
**Severity** MINOR. **Category** cadence.

**Evidence**
- Standing-procedure item 3 calls for a pass after any change to the review tiers. Five such changes passed without one: D-23 (10-13), D-24's check safeguard and its removal (D-38, 11-01), D-40 (11-01) and the dropped approval stage (11-26).
- No board patch ran between upd24 (10-18) and upd25 (12-10). In that gap two load-bearing fields moved: A2e fidelity on 11-01 (off the board for 39 days) and E5 external on 11-26 (14 days).

**Whom it helps** Neither side.

**Remedy** O-32 (pending) covers the cadence.

### MA-51. The audit's error count is incomplete, and side tallies print audit-written predictions
**Severity** MINOR. **Category** reporting.

**Evidence**
- Section 4: the count is 12 for critics and 5 for Day once the ruling-check catches are included.
- The E5 Day prediction was registered at an outcome declared unreachable (l.68-77).

**Whom it helps** Critics, in the direction of the errors.

**Remedy** No-decision fix 5.

## Concordance with earlier passes

| This pass | Earlier findings | What is new |
|---|---|---|
| MA-41 | MA-03 (the one-review move that D-21 answered) | **new**: the premise, and the missing route back |
| MA-42 | MA-21, MA-35 | the ruling checks' catch record, and the D-38 framing |
| MA-43 | MA-33, MA-22, AS-04 | RD and rule C applied case by case to a citation reading; the unrecorded approval decision |
| MA-44 | none | **new** |
| MA-45 | MA-31, MA-32, ST-05, MA-24 | three new instances (E5, L3, B1e-Q2) |
| MA-46 | AR-05, AR-06, AS-09 | eleven passes measured |
| MA-47 | MA-34, MA-25 | nine checks |
| MA-48 | MA-35 | the silent revert |
| MA-49 | MA-37, MA-28 | |
| MA-50 | MA-40, MA-30, MA-20 | the five missed triggers |
| MA-51 | MA-36, MA-29, MA-06 | the count with the ruling checks included |

- **New: 2** (MA-41, MA-44). **Repeats: 9.**
- **Closed by this pass:** none. The briefs part of MA-21 and MA-35 is remediated in part, not closed: 12 of 18 briefs are in git.
- **Confirmed:** pass vii's and pass viii's finding that ordinary reviews correct the lead in both directions. Here that is 12 errors corrected for critics and 5 for Day.
- **Disagrees in part:**
  - **With pass viii's wording "reviews correct the lead in both directions".** In this window the ruling checks corrected the lead in one direction only, toward Day.
  - **With the catch-up post's "not a verdict error" for the D-21 premise.** The premise set no value itself, but an owner decision that moved two values rested on it.

## Remediation

**No-decision fixes done in this pass:** this file, and the pointer section in `README.md`.

**No-decision fixes listed for others** (outside this pass's write scope):
1. In `DECISIONS.md`:
   - Put a pointer from the O-5 row (l.59) to the l.109 correction.
   - Record O-17 and the 199,336,636 parameter question as open rows.
   - Record the 2026-11-26 owner decision (c9695b9) verbatim.
   - Copy O-33 to O-35 in.
2. In `REVIEW.md`:
   - Log the 16 unlogged reviews and ruling checks with their BLOCKER and MAJOR counts.
   - Move the eleven files from `research/checks/` into `results/`, or log their paths as they are.
   - Queue FMnull-S4's critic-side section.
3. Correct the three drifts in MA-49. The A2e fidelity wording should follow O-35.
4. Walk refresh steps 4, 6 and 7 at the next weekly refresh, or put the unwalked range in each post's lead line. Add a versions-ledger row for Day's 2026-10-15 concession.
5. Correct the catch-up post's error count to include the ruling-check catches (12 for critics, 5 for Day), or note that they are excluded. Gloss the E5 Day prediction as registered at an unreachable outcome.
6. Regenerate PREREG-STATUS (B56).

**Proposals, held back** (rule-freeze procedure; none applied):
- **(p) Ruling checks for governing readings on load-bearing fields.** A lead ruling that sets the value or the governing reading of a load-bearing field gets one fresh check before integration. This reverses D-38's item 2 in part, so it needs the owner (O-34).
  - **Would move:** A2e fidelity (through the check), and any later B or A2e external ruling.
  - **Helps:** Day, on the record so far.
  - **Cost:** one review per ruling.
- **(q) RD for citation readings.** Where a fidelity value depends on how a source's citations are read (an uncalled reference entry, an ambiguous call), record each reading and its value. The field takes the reading under which Day's use is most defensible, with a `reading-dependent:` comment.
  - **Would move:** A2e fidelity `unverifiable` → `pending` (load-bearing), and possibly A2's Barrick row.
  - **Helps:** Day.
- **(r) Reachable side predictions.** A registration that declares a side's predicted outcome unreachable must also register that side's best reachable outcome, and tallies score that one.
  - **Would move:** no verdict; side tallies only (E5, and L3 if it applies).
  - **Helps:** Day in the tallies.

**Owner questions (open; for `DECISIONS.md`):**

**O-33.** The question behind D-21 said the two values favoured Day. Both had gone against him. Three reviews each were then done, and D-40 has since replaced the three-review rule. What should happen to B internal and A2e external now?
- (a) Each gets a value from the reviews already done, through one integration task.
- (b) They stay `pending` until O-17 and the B tooling question are answered.
- (c) Something else.

**O-34.** Between 10-13 and 10-18, checks of the lead's rulings overturned three of six rulings. All three had erred against Day. Since D-38 removed those checks, three of three rulings have gone against the Day-side section. Should a lead ruling that sets a load-bearing field be checked once by a fresh reviewer again?

**O-35.** On 2026-11-26 you dropped the owner-approval stage ("Verdict moves get the Lead review only"). That decision is not in `DECISIONS.md`. A2e fidelity moved to `unverifiable` on 2026-11-01 "subject to owner approval", and you were never asked. Does the value stand, or does it go back to `pending` until you approve it?

## What I did not examine

- The arithmetic of any check beyond the spot recomputations in the summary. I did not recompute B2f's 400-digit values, Q93's F(4) = 0.606, L2's h values or L3's fits.
- The content of the six O-5 reviews and the six ruling checks beyond their verdict lines and directions.
- L3's rulings R1-R6 (19abd40), and whether the L5 critic steelman's "reason 1 contradicts the pre-run note" was accepted.
- The "Who this helps" bullet counts of the nine write-ups.
- Argmap and defeater entries for the nine checks.
- The D-41 neutral critic reviews and the math-map, digest and people-page work in the same commit range. These are off this brief.
- The Paperclip server, including whether an owner card for O-17 or the A2e fidelity approval exists there.
