# Integration plan: B internal and A2e external (D-56)

Analyst, 2026-12-11. Brief `research/checks/briefs/B-A2e-integration-plan.md` (147f5b2). **This file sets no verdict and edits no claim file, gap-blocker row or shared file.** For each field it gives: (1) the value the reviews already done support, with every reading and the governing one; (2) the lead rulings it depends on, their fresh checks (D-54), and the open findings to answer first; (3) a Day-side and a critic-side paragraph of equal depth; (4) the exact field and scope text; (5) the files the integration touches. New judgments are drafted as "needs ruling N-x" for the lead (section 3). Paths are under `research/checks/` unless they start with `docs/` or `sources/`.

Inputs read (by line, not whole): `docs/research/gap-blockers.yaml` l.18-29; claim files B l.1-40, l.84-92 and A2e l.1-40; `docs/research/criticality/unlogged-blockers-2026-12-11.md` (rows 1-8, 23-29, 34-35); `briefs/O5-reviews-reviewer.md` l.193-289 (A-R1..A-R9) and l.290-462 (B-R11..B-R21); `docs/research/DECISIONS.md` l.31 (D-15), l.37 (D-21), l.114 (O-5 premise correction), l.235-290 (B-R20..B-R23), l.71-75 (O-17, O-33, O-35), l.818-822 (D-54..D-56); `REVIEW-R4-B-internal-ruling-check.md` (EVO-73) l.1-21; `REVIEW-R4-B-internal-ruling-check-2.md` (EVO-83, all 72 lines); `REVIEW-R4-A2e-external-ruling-check.md` (EVO-74, all 194 lines); `results/R4-B-internal.md` sections 1-6; `results/R4-A2e-alpha.md` l.225-260; `results/R4-L3.md` sections 2, 6 and Review resolution; `l3_amk.py` l.200-228 (registered combination rule); `R4-X1-verdict-rule.md` l.196-202; `briefs/B-analyst-1.md`; `docs/research/ROADMAP.md` A12 (l.32), B37 (l.89), C21 (l.154). Tool state checked by grep: `lint_research.py` l.35-38, l.104-160; `board/scope_guard.py` l.71; `gen_mermaid.py`, `board/snap.py`, `argmap_render.py`, `readme_figs.py`, `method_audit_stats.py`, `grade_certainty.py` (no `verdict_scope` read in any of them).

## Summary

| Field | Today | Value the reviews already done support | Governing reading / scope | Blocked by | New ruling needed |
|---|---|---|---|---|---|
| B internal | `pending` (D-21) | **`holds`, scoped, reading-dependent** | S_L: census ceiling at G = the lineage duration (B2's content); title claim RH3 | EVO-83 MAJOR-1, MAJOR-4(i), MAJOR-5, MINOR-2, NOTE-3 (fix pass 3, unused brief B-analyst-1); EVO-83 MAJOR-7/8 (renderers and tallies carry the scope bare: upkeep task, lead reading (a)); B-R21(5) | N-1 (errata are not new rulings), N-3 (publication) |
| A2e external | `pending` (D-21) | **`contested`, leaning contradicted** (stored `contested`, lean in comment and scope) | A2e's formal statement (count reading): not reading-dependent; strong-only and fitness-weighted readings `contested` | EVO-74 MAJOR-2 (qualifier must travel: same upkeep task); the L3 registered rule's "proposed to the owner with the discrepancy stated" | N-2 (L3 combination rule applies; EVO-74 MAJOR-1 moot), N-3 (publication) |

**Order proposed:** (i) the lead rules N-1..N-3; (ii) the upkeep task scopes the renderers and tallies (closes EVO-83 MAJOR-7/8 and the tooling half of EVO-74 MAJOR-2); (iii) fix pass 3 on B under `briefs/B-analyst-1.md`, with one path amended (see the audit's own errors); (iv) one integration task (operator, `integrate-check`) sets both fields with the text in sections 1.4 and 2.4. Step (iii) can run before (ii), but B-analyst-1's own stop condition ("If any of MAJOR-6/7/8 is not closed … stop there") fires again unless (ii) has landed. So run (ii) first, or amend that line of the brief.

---

## 1. B internal

### 1.1 Value and readings

**Value: `holds`, scoped to the census ceiling at G = the lineage duration (B2's content), reading-dependent.** It is set on Q157 (HL l.453-456, a Statement quote by B-R2) under its governing reading S_L. B's title claim, that neutral theory cannot rescue the shortfall over the lineage, is asserted by no governing reading and takes RH3 "no dialectical support offered".

Grounds:
- EVO-73 l.21: "What the field takes instead, on the record as it stands: `holds`, reading-dependent. It is set on Q157 under reading S_L … The value is scoped and never displayed bare."
- B-R13 (`briefs/O5-reviews-reviewer.md` l.346-369): S_L is the reading under which Q157 is most defensible (D-15/RD, `R4-X1-verdict-rule.md` l.198).
- EVO-83 l.5 ("No BLOCKER. S_L is supplied by the source") and l.27-35 (1(c): "I therefore cannot say S_L is a reading the source does not supply, and the field does not return to `non-sequitur` on this ground").
- Source text checked here, read-only: the HL copy at `sources/raw/day/zenodo-22129121.txt` has sha256 `3182a5b6cd3a8ac822017d6d7f509c234ab147b334546d62f88623142d9dbfe2`, the hash every review used. l.167-169 ("A neutral mutation arising in any of these populations today cannot reach fixation by drift before the lineage carrying it is either extinct or no longer recognizable as the same species"), l.252 ("seventy-two thousand times over the enlarged ceiling"), l.354 ("The channel is not slow, it is empty") and l.437-438 ("the only census population that fills the pipe in time is one too small to sustain a viable species") match what EVO-83 quotes.

Readings (RD; `results/R4-B-internal.md` section 2 table, unchanged by any review after 722769f):

| Reading of Q157 | Verdict | Governing? | Ground |
|---|---|---|---|
| **S_L** census over the lineage duration | **`holds`**, scoped (B2's content); title claim RH3 | **yes** (B-R13) | SL1-SL5; EVO-83 1(a)-(c) |
| C completion, lineage-actual (HL's test 4Nₑ < G) | `non-sequitur` (clause false at 6.5 and 6.3 My; inference excluded by k(T) = μF(T)) | no | C0-C4; B-R15 (EVO-73 MAJOR-2 accepted) |
| 2 My window | `non-sequitur` | no (needs a window HL gave up, l.252) | B-R3 |
| F degree, 6.5 My (0.697, 2.32x edge) | `n/a` (rhetoric, RH6) | no | B-R6 |
| D delivered share; Takahata 1e5; Yoo 1.98e5 | N2b not shown (extended or external) | no | RD l.202; N1 |
| fieldNe (sourced N_e rows) | `n/a` internal (external question) | no | B1c, B4a |
| S (Q158 "near end") | `holds` scoped to B2 | no (Q158 is not a Statement quote, B-R2) | B-R2, B-R16 |
| C′ (weak inference) | not admitted as plausible | — | NOTE-5 of EVO-73 |

Reading-dependent count: B stays reading-dependent in value (B-R18), so the reading-dependent count does not change if B was counted before D-21. The operator recounts rather than assumes (the board's 7-against-15 discrepancy is still open, DECISIONS l.148).

### 1.2 Rulings the value depends on, their fresh checks, and what is still open

| Ruling | Text (short) | Fresh check (D-24/D-54) | Status |
|---|---|---|---|
| B-R1..B-R3, B-R6, B-R10 (35b196a) | C plausible; Q157 adopted, Q158 refused; 2 My excluded; F rhetoric → `n/a`; costs recorded | EVO-73 (ccdb989) l.19 onward: B-R2 survives | checked |
| B-R4, B-R5 | S_L excluded; clause true in every window | EVO-73 BLOCKER-1, MAJOR-2 | **withdrawn** (B-R11, B-R15) |
| B-R11 | B-R4 withdrawn; S_L keeps "lineage duration" | EVO-83 Q1 | checked; **MINOR-2** (wording "the only place …" false), **NOTE-3** (cite l.166-169, l.436-438), **MAJOR-5** ("Day's own computation" → "HL states it") open |
| B-R12 | S_L not an extended reading | EVO-83 Q1 | checked: outcome stands on "not wider"; **MAJOR-1** open (second ground "not the inputs of C" false) |
| B-R13 | governing reading S_L, `holds`, scoped | EVO-83 1(c), 1(d) | checked; **MAJOR-4(i)** open (one sentence naming the reversal of D-15's recorded effect, SL4 its sole ground) |
| B-R14 | never bare; RH3 on the title claim; drainage beside it | EVO-83 Q2 | condition "scope travels into every table, tally and board row" **not met**: MAJOR-7/8 open |
| B-R15, B-R16 | C non-sequitur on corrected basis; MINOR-3/4 | adopt EVO-73's findings | no separate check needed (they adopt the reviewer's text) |
| B-R17, B-R18 | aggregation sentence is an O-6 proposal; count unchanged | EVO-83 (in scope by reference) | nothing depends on B-R17 (R4-B-internal section 1) |
| B-R19 | one more check, then stop | — | EVO-83 is that check; it returned no BLOCKER, so "the fix pass and the integration proceed" (B-R19, l.418-426), "but only after B-R21's tooling lands with the fixes in MAJOR-6/7/8" (EVO-83 l.72) |
| B-R20, B-R21 | scope must be data; publication hold; B internal `holds` not integrated before tooling | EVO-83 Q2 | MAJOR-6 closed (18e9b91; `lint_research.py` l.104-119, l.160 carries `verdict_scope`); **MAJOR-7, MAJOR-8 open** (checked today: no `verdict_scope` read in `gen_mermaid.py`, `board/snap.py`, `argmap_render.py`, `readme_figs.py`, `method_audit_stats.py`, `grade_certainty.py`; lint tally `verdict_counts[(k, str(val).split()[0])]`, l.144-150, still bare) |
| B-R22 | `pending` has no scope; "tooling half … now met" | none | the lead's reading (a) in the brief: not ruled met over EVO-83 MAJOR-7/8; D-56 authorises the upkeep task |

**D-54.** Every ruling that sets the value (B-R11..B-R13) has had its one fresh check (EVO-83). The open findings are answered by the errata E1-E4 already drafted in `briefs/B-analyst-1.md` (7565cea). They adopt EVO-83's own wording and change no governing reading, so they are not new rulings and need no further check. The lead confirms this in **N-1**.

How each open finding is answered (in order):
1. **EVO-83 MAJOR-1, MINOR-2, NOTE-3, MAJOR-4(i), MAJOR-5 (B half):** fix pass 3 under `briefs/B-analyst-1.md`, errata E1-E4 as written. It edits `results/R4-B-internal.md` sections 3a and 4 only. Its hash check names a path that no longer exists (see the audit's own errors). The same bytes are held at `sources/raw/day/zenodo-22129121.txt`.
2. **EVO-83 MAJOR-5 (L5 half):** out of scope (claim C, EVO-82 BLOCKER-5, ROADMAP B72). B is robust to both branches (EVO-83 l.48-50).
3. **EVO-83 MAJOR-4(ii)/(iii):** integration bookkeeping (lead's reading (b)). Drafted text is in 1.4(c).
4. **EVO-83 MAJOR-7/8, MINOR-9:** the upkeep task (lead's reading (a)), before integration. Done means: every reader listed in EVO-83 MAJOR-7 prints the `verdict_scope` beside the value or omits the value; lint and `readme_figs.py` count scoped values separately (`holds (scoped)`); and a grep of `docs/` for B internal or A2e external without the scope string comes back empty. The task should also grep for readers added since 2026-10-14 (the D-46..D-48 pages; `research/tools/math_tree_html.py` l.57 already carries `vs`). MINOR-9 (hand-written prose) is answered at integration by a grep before the push to master.
5. **The D-15 reversal is reported to the owner as a notice, not a question** (EVO-83 l.72: "MAJOR-4(ii) is a report to the owner and not an owner question"). The O-33 question did not say that B's value would be `holds`.

### 1.3 Day side and critic side on `holds` (scoped)

**Day side.** The value is the one the source's own words carry. HL states S_L's proposition three times, in passages that do not depend on Q157 (l.167-169, l.251-253, l.437-438), and l.437-438 uses Q157's own verb "fills" with a census subject 15 lines earlier. Under RD the field takes the reading under which the quoted statement is most defensible, and under S_L the clause is literally true by a factor of 72,000. The superseded `non-sequitur` was reached by carrying one R4-B2 derivation to four readings (all three O5 reviews), and S was given "non-sequitur at lineage level" with no derivation (correctness-2 BLOCKER-1). So the Day-adverse value was the audit's error, and B-R13 is its correction. Two further points work for Day and should be stated at integration:
- The D-55 note on the claim file ends "read this field as resting on a BENT probe, which leans to the critics' side". The BENT probe is RHclose's band (F ≤ 0.10, edge 0.30). S_L has F ≈ 0, so no edge in any band changes its verdict. The note's direction sentence was written for a `pending` field, and it would describe a `holds` wrongly. The note stays (D-55), but a dated line beside it should say so (1.4(a)).
- The RH3 rider ("no dialectical support offered" for the title claim) is the audit's reading. Day's two-channel paragraph (l.444-457) offers the census computation as settling the lineage objection (l.252: "the conclusion is not changed"), so a Day-side reader would call RH3 an understatement. That is external ground (B1c, B4a, pending), and it does not move the internal value.

**Critic side.** The value is true of a claim that does no work in Day's argument. S_L is a counterfactual about a census held for about 400 generations (l.329-330). It says nothing about whether drift produced the observed divergence, and HL's own drainage concession (l.354-356) concedes the mechanism critics rely on. On the two-channel frame of Q157 itself ("closes on the same window" as the adaptive channel, which concerns the lineage's actual divergence, l.388-389, l.444), the natural object of "the neutral substitutions" is the lineage's actual ones. That is reading C, and under it Q157 is `non-sequitur` on a basis stronger than the superseded one: HL's own criterion says the hominid pipe fills at 6.5 My. RD picks the most defensible reading of the statement, not of the argument. So an author who wraps a lineage conclusion around a true census sentence collects a `holds`, and only the scope and RH3 keep that from being read as support. Three process points also cut for the critics:
- One of the lead's two grounds for admitting S_L was false (EVO-83 MAJOR-1), and it came from a reviewer (EVO-73 (iii)).
- The value reverses the recorded effect of an owner decision (D-15) without the owner having been told (MAJOR-4).
- A bare `holds` would add one to an unqualified Day-favourable tally. That is why MAJOR-7/8 must close first, and why B-R21(5) bars integration until they do.

Both paragraphs leave the value as it is. Each sets a condition on how it is shown: the scope and RH3 (critics), and the corrected probe note (Day).

### 1.4 Exact text to write (after fix pass 3 and the upkeep task)

**(a) Front matter** of `docs/research/claims/B-neutral-theory-cannot-rescue.md`. Replace l.10 and l.12-18. Keep l.13 (the D-55 note) verbatim, and keep the superseded comment as a dated line.

```yaml
status: reviewed
verdicts:
  internal: holds   # reading-dependent: SCOPED, NEVER BARE (B-R14): holds ONLY for the census ceiling at G = the lineage duration (B2's content). B's title claim (neutral theory cannot rescue the shortfall over the lineage) is asserted by NO governing reading -> 'no dialectical support offered' (RH3). Set on Q157 (Statement quote by lead ruling B-R2, 2026-10-13) under its governing reading S_L (D-15/RD; B-R11..B-R13 as corrected by fix pass 3, EVO-83): at the current census the neutral pipe cannot fill inside HL's lineage duration; HL states it at l.167-169, l.251-253 and l.437-438 ('the only census population that fills the pipe in time is one too small to sustain a viable species'); census Ne/G ~2e4, F ~0 ('seventy-two thousand times over the enlarged ceiling', l.252) -> dialectic -> holds; inference on HL's closure words for the census regime, 'The channel is not slow, it is empty' (l.354). S_L is a counterfactual about a census held ~400 generations (l.329-330) and says nothing on whether drift produced the observed divergence; HL's concession beside it: 'The small number of fixations we observe are just drainage: the completions of mutations that entered the pipe long ago' (l.354-356). Other readings (R4-B-internal.md section 2), not governing: C (lineage-actual completion, HL's test 4Ne < G) -> non-sequitur (clause false at 6.5 and 6.3 My: census 1e5 < X 113,750 / 110,250, x 4.55 / 4.41 > 4, l.97-98, l.437-438; inference excluded by k(T) = mu F(T), 0.70 mu, l.287-291, l.362-363, l.419, l.439-441); 2 My F 0.025 -> non-sequitur (window HL gave up, l.252); F 0.697 (2.32x the 0.30 edge) rhetoric -> n/a (B-R6); D 0.256 (Q34), Takahata 1e5, Yoo 1.98e5: N2b not shown (extended / external); S (Q158) holds scoped to B2, Q158 not a Statement quote. Quote 1 rhetoric (RH2, RH-10): no verdict; quote 2 is B2's. This reverses the effect recorded for D-15 (R4-X1-verdict-rule.md l.198, 'B internal moves from holds to non-sequitur'); its whole ground is SL4, the inference read at census level (EVO-83 MAJOR-4). Basis: B-R1..B-R3, B-R6, B-R10 (35b196a), B-R11..B-R18 (9f863fd); B-R4 withdrawn, B-R5 superseded; checks EVO-73 (ccdb989), EVO-83 (36617f9); fix pass 3 <commit>; integrated per D-56 (2026-12-11).
  # SUPERSEDED 2026-10-13 (D-21), then superseded again by D-56 integration 2026-12-?? : was non-sequitur (2026-10-11, D-15) on a mapping that does not survive the reviews (B-R3, B-R6; R4-B-internal.md section 4)
  # weak probe (D-55): BENT per severe-testing ST-03 (docs/research/criticality/severe-testing-2026-10-12.md); severe probe pending: B37
  # Note on the D-55 line (integration, 2026-12-??): the BENT probe is RHclose's band (F <= 0.10, edge 0.30); S_L has F ~ 0, so no edge changes this value; the D-55 note's 'leans to the critics' side' was written for a pending field
  fidelity: partial
  external: contested
verdict_scope:
  internal: "holds only for the census ceiling at G = the lineage duration (B2's content: Q157 read as S_L, B-R13); reading-dependent: the lineage-actual reading C is non-sequitur; B's title claim over the lineage has no dialectical support offered (RH3)"
```

The comment begins `reading-dependent:`, as RD l.198 requires. The fix pass 2 draft (R4-B-internal section 4) began "SCOPED, NEVER BARE", which the lint accepts but RD's convention does not. The **"## Weak probe (D-55)" body section** gets the same dated note as a last sentence. Its text otherwise stays (owner wording).

**(b) Claim body.** Apply R4-B-internal 6a, locating the text by string, not by line: the D-55 section added 7 lines, so 6a's l.29, l.32 and l.78-85 are now l.36, l.39 and l.84-92. The R4 paragraph is 6a's, plus "corrected by fix pass 3 (EVO-83)".

**(c) Bookkeeping for MAJOR-4(ii)/(iii)** (lead's reading (b)). Drafted, for the operator to paste:
- `docs/research/DECISIONS.md`, a dated note directly under the decisions table (D-15 is a table row, l.31): "**Note on D-15 (2026-12-??, integration per D-56).** D-15's effect column records 'B internal `holds` -> `non-sequitur`'. That effect was the definition applied to the readings then on the table. After the fresh checks EVO-73 and EVO-83, the governing reading of Q157 is S_L (B-R11..B-R13), and under the same definition B internal is `holds`, scoped to the census ceiling (B2's content), with B's title claim taking RH3. The definition D-15 approved is unchanged; its recorded effect on B is reversed, and the whole ground of the difference is SL4 (EVO-83 MAJOR-4). The owner is told (EVO-83 l.72: a report, not a question)."
- `R4-X1-verdict-rule.md` l.198, an annotation appended after the parenthesis, not an edit of rule text: "[Annotation 2026-12-??: the B effect stated here was reversed on re-reading (B-R11..B-R13, EVO-83 MAJOR-4); B internal is `holds`, scoped, reading-dependent. See the note under D-15 in DECISIONS.md. Rule text unchanged.]" EVO-83 says this goes "by the freeze procedure". The lead's reading (b) makes it bookkeeping. If the lead holds that any change in a rule file is under the freeze, the annotation goes in DECISIONS.md only and l.198 gets a pointer at the next freeze.

### 1.5 Files the B integration touches
`docs/research/claims/B-neutral-theory-cannot-rescue.md`; `docs/research/DECISIONS.md` (D-15 note); `research/checks/results/R4-X1-verdict-rule.md` l.198 (annotation); `docs/research/ledgers/slips.md` (RH-10, RH-26, RH3 line: 6b); `docs/research/ledgers/versions.md` l.33 (6c); argmap: `docs/research/argmap/defeaters.yaml`, `NOTES.md`, `standard-forms.md` Bchk row (6d); `results/R4-RHclose.md` l.16, l.79, l.117, l.119, l.160 and `results/R4-B2.md` l.37 (6e number corrections, plus the superseded pointer); `research/checks/REVIEW.md`, `QUEUE.md`, `RESULTS.md`; `docs/research/gap-blockers.yaml` row B (delete when the node closes, per `exit_gap.py --lint`); `docs/research/hierarchy.yaml` and `hierarchy/*.md` (regenerated); `docs/arguments/` (render); counts in `README.md`, `docs/HANDOFF.md`, `docs/arguments/README.md`; `research/tools/readme_figs.py` output; board `research/tools/board/upd<N+1>.py` and `docs/research/status.html`, then `scope_guard.py`; `docs/research/ROADMAP.md` (B internal lines); `research/checks/PREREG-STATUS.md` unchanged (no new check). Before the push to master: grep `B internal` near `holds` across `docs/` and `research/checks/*.md` for any bare value (EVO-83 MINOR-9).

---

## 2. A2e external

### 2.1 Value and readings

**Value: `contested`, leaning contradicted** (stored as the vocabulary word `contested`, with the lean in the comment and in `verdict_scope`). It is scoped to A2e's formal statement (a per-generation count of adaptive fixations of any effect size, coding-only, on model-inferred alpha). Not reading-dependent: RD l.198 names A2e as the case where "a claim whose formal statement fixes the reading … is `SCOPED`, not reading-dependent; other scopes are recorded as contested".

How the reviews already done produce it, step by step:
1. **A-R5** (`briefs/O5-reviews-reviewer.md` l.235-245) rules `contradicted`, scoped, with a certainty qualifier. **EVO-74** (3840bee) l.40-46: "The field takes the value A-R5 proposes, `contradicted` (scoped) … Two conditions apply". (a) is the O-17 choice (MAJOR-1). (b) is that the qualifier travels (MAJOR-2).
2. **L3** (A12, the registered severe probe for A2e external; ROADMAP l.32, "Done 2026-11-01") reports P = -0.0200, interval [-0.0743, 48.9101], **band B5, licensed `contested`** (`results/R4-L3.md` l.55-60). Three reviews (#93-#95) and fix pass e5e1a7d left band and licensed value unchanged.
3. **L3's registered combination rule** (`l3_amk.py` l.215-224, registered f5b7e5e before A-R5): "licensed value below F: … In rows B4-B6 … one step down (B4, B5) … proposed to the owner with the discrepancy stated; and the line 'aMK baseline (alpha 0.076) 4.4x' is struck from any `contradicted` basis … L3 alone never takes the field below its licensed value." Applied to F = `contradicted`: one step down gives **`contested, leaning contradicted`**, stored as `contested` (R4-L3 section 6 row 1; L3 correctness NOTE-8, accepted in fix pass 1).
4. **EVO-74 MAJOR-1 no longer forks the value.** Under O-17 option 1 (now D-55, "Keep + 'weak probe' note"), EVO-74 gives `contradicted` "conditional on L3, registered f5b7e5e" and says L3's rows B4-B6 can move it down (l.143). L3 reported B5, so the condition operates: one step down. Under option 2 the field waits for L3 and "L3's registered combination rule then applies" (l.45). Both branches reach `contested, leaning contradicted`. The lead confirms this in **N-2**.

Readings and scopes (formal statement fixed; RD l.198):

| Scope | Value | Ground |
|---|---|---|
| **any-effect-size count, coding-only, model-inferred alpha (formal statement)** | **`contested`, leaning contradicted** | relays clear Day's flip of 191 by 5.6x at the basis (Uricchio lower HPD 0.096 × N2 11,090 = 1,065; EVO-74 recomputation table) and by 1.57x at the narrowest stacked sensitivity (Boyko lower CL at a 25% human share, 299; EVO-74 MINOR-3); the audit's own aMK (L3) puts the point below the flip, B5 |
| strong-effect-only | `contested` | posterior mean 455 (2.4x), lower HPD 0.0 (R4-A2e-alpha); L3 makes no move on this reading (`l3_amk.py` l.224) |
| fitness-weighted | `contested` | unchanged; L3 makes no move |
| per-year | out of scope (rule S; credited to A2i) | claim file l.16 |

Every scope gives the same word, so a bare `contested` misstates the direction of no reading. What it loses is the lean and the qualifier on the governing scope, and those are critic-side and Day-side disclosures respectively (EVO-74 MAJOR-2).

### 2.2 Rulings the value depends on, their fresh checks, and what is still open

| Ruling | Text (short) | Fresh check | Status |
|---|---|---|---|
| A-R1, A-R2 | 25% haircut withdrawn; owner told D-12's summary misdescribed the stack | EVO-74 (accepted findings, not re-checked) | stands; A-R2's owner note: verify it was delivered (R4-A2e-alpha "Note for the owner"); if not, the integration report carries it |
| A-R3 | N2 is the verdict denominator; own base reported only | EVO-74: survives | checked; NOTE-9 wording |
| A-R4 | "bias-corrected" restored; not a D-12 narrowing | EVO-74: survives | checked; MINOR-6, MINOR-7 wording |
| A-R5 | `contradicted`, scoped, certainty qualifier | EVO-74: survives on value; integration gated | MAJOR-1: moot after L3 (2.1 step 4; N-2). MAJOR-2: half closed in tooling (18e9b91 `verdict_scope`, ea7ddfd `scope_guard.py`); the readers in EVO-83 MAJOR-7 (incl. `grade_certainty.py`, which reads `fm["verdicts"]["external"]` bare) are open, so it waits on the upkeep task. MINOR-3, MINOR-5 wording |
| A-R6..A-R8 | estimator wording; reproduction label; accepted items | EVO-74 (by reference) | stand |
| A-R9 | what would overturn A-R5 | EVO-74 MINOR-4: L3 also moves it | **superseded in effect**: L3 has run and moved it |
| L3 registered rule (not a lead ruling) | one step down at B5; strike aMK 0.076 line | L3 three reviews #93-#95, fix pass e5e1a7d | applies; "proposed to the owner with the discrepancy stated": see N-2 |

**D-54.** The only lead rulings that set the value are A-R3..A-R5, and EVO-74 checked them. The step from `contradicted` to `contested` comes from a registered and reviewed rule, not from a lead ruling. If the lead reads N-2 as itself a ruling that sets a load-bearing value, D-54 asks for one bounded fresh check of N-2. It would have one question: does L3's combination rule, applied to A-R5's value, give `contested, leaning contradicted`, and is the owner clause met?

EVO-74's MINORs are not answered by any commit (`git log -S "EVO-74"` shows only reviews, audits and this brief), but every one of them is a correction to the field text. The text in 2.4 applies them: MINOR-3 (margins 5.6x and 1.57x), MINOR-4 (L3 named), MINOR-5 (GRADE mapping M0, a row dated before D-21), MINOR-6 (GV is a null withdrawn as a count), MINOR-7 (both EK clauses set aside), NOTE-9 ("in the direction of the verdict being set"; gene count verified, uniform density assumed). The integration's REVIEW.md line records them as answered at integration.

### 2.3 Day side and critic side on `contested`, leaning contradicted

**Day side.** The audit's own probe, the only estimate it computed itself, puts the human-lineage alpha at -0.02, below the 1.72% flip. The `contradicted` that A-R5 proposed rests on relays of published model-based estimates (Uricchio's HPD from one post hoc source, read before the "registration", gathered with no search strategy: AR-05; A-R7 relabelled it a reproduction). The GRADE pass rates A2e very low under every mapping and lists it among the eight verdicts "over-stated" (§5.6). So `contested` is the honest word, and the step down follows from a rule written before A-R5 and applied as written, not from a certainty cap reserved for Day-adverse nodes (EVO-74's like-for-like concern does not arise). Two further Day points:
- The lean "leaning contradicted" survives only on the relays L3 failed to confirm. The audit's own pipeline did not reproduce aMK 0.076, and that basis line is struck (B5, as registered).
- Day's formal statement is a ceiling on humans *per generation*. Both sides of the inequality are model inferences (D6; Day's G_f is an HMM call with a 20-50% rule dependence), so a `contested` that names its model dependence on both sides is the fair statement.

The internal `non-sequitur` and fidelity `unverifiable` are untouched.

**Critic side.** L3's interval is uninformative: the Monte Carlo upper bound is 48.9 on a fraction, and the bootstrap interval [-0.074, 0.092] spans the flip several times over. A probe that cannot exclude either side has pulled a 5.6x margin down a step. Three further critic points:
- aMK is documented to underestimate (HM7), and Uricchio attributes 72% of human alpha to weakly adaptive variants that aMK does not correct for (R4-L3 section 6, SC2). The registration itself stated that asymmetry before the run, and it is why B6 was capped at a lean.
- The registered edge rule raised the critics' edge 2.62x and lowered Day's 1.17x (R4-L3 l.64-66).
- Storing a lean as `contested` is one of the five uses MA-08 says make `contested` uninformative, and in a bare tally A2e becomes one more `contested`. The lean and the margin must therefore travel in `verdict_scope`, and the upkeep task must land first (EVO-74 MAJOR-2).

The critic side would add one more point: the registration says "proposed to the owner with the discrepancy stated", and the owner's D-56 card did not state it.

Both paragraphs leave the value as it is. The critics' point sets a condition on display (the lean in the scope) and a notice to the owner (N-2). The Day side's point sets the qualifier and the struck aMK line.

### 2.4 Exact text to write (after the upkeep task)

**(a) Front matter** of `docs/research/claims/A2e-ltee-as-ceiling.md`. Replace l.14 and l.21. Keep l.15 (D-55 note), l.16 (R4 A2e) and l.17 (R4 L3) verbatim. Move the old l.14 comment to a dated `# SUPERSEDED` line. Edit l.13 and l.20 for O-35 only (see (b)).

```yaml
  external: contested   # SCOPED (A2e's formal statement fixes the reading, RD l.198; not reading-dependent): contested, LEANING CONTRADICTED, for rate_human <= 1/G_f read as a per-generation count of adaptive fixations of any effect size, coding-only, on model-inferred alpha. Set by L3's registered combination rule (l3_amk.py l.215-224, f5b7e5e) applied to the value the D-21 chain yields (A-R5 `contradicted`, scoped; checked EVO-74, 3840bee): L3 (A12; asymptotic MK, P -0.0200 [-0.0743, 48.9101], band B5, licensed contested) -> one step down; the line 'aMK on the same data (alpha 0.076), 843 (4.4x)' struck as registered (B5). The lean: on the bias-corrected estimates gathered (Boyko 2008, Uricchio 2019), Uricchio 2019 lower edge of the 95% HPD (alpha 0.096; in-model, conditional on ABC-MK) gives 1,065, 5.6x Day's flip of 191, on the smallest denominator (N2 11,090); A2e survives only if at least 82% of that count is model artefact; narrowest stacked sensitivity on record 299 (1.57x: Boyko lower CL, pooled over both lineages, an assumed 25% human share); unsourced further 25% cut 798 (4.2x); non-VIP lower HPD (0.09) 998 (5.2x); none reaches 191. Two data sets, one model family (MK/SFS). Set aside, with reasons: Gaya-Vidal 2014's 0.2%, a null (FI 1.00) withdrawn as a count on 2026-10-10 (M1), frequency-filtered MK with no DFE correction, flagged by its authors as a possible underestimate; Eyre-Walker & Keightley 2009, both clauses ('little evidence'; 'as high as 40%', conditional), abstract only, human-macaque. Reported only (P4): paper's own 29,925 base, 2,873 at the lower HPD (15x), 4,040 at the posterior mean (21x); gene count verified (17,028), uniform per-gene density assumed. Against the lean: the audit's own aMK point is below the flip (L3), though aMK is documented to underestimate (HM7) and Uricchio attributes 72% of alpha to weakly adaptive variants. Certainty: single post hoc source for the HPD, in-model interval, very-low GRADE certainty (M0; row of 2026-10-12, not re-rated after D-21), evidence set gathered with no search strategy (AR-05); a reproduction of a published interval, not a pre-registered test (A-R7). Other scopes: strong-effect-only contested (posterior mean 455 = 2.4x, lower HPD 0.0; marginal interval, components not separately identified), fitness-weighted contested; L3 moves neither. Could move it: RG-03 (structured two-directional search; non-coding); severe probe status per the D-55 line below. Integrated per D-56 (2026-12-??); discrepancy between A-R5 and L3 stated to the owner (N-2).
  # SUPERSEDED 2026-10-13 (D-21), then by D-56 integration 2026-12-??: <old l.14 comment verbatim>
```

```yaml
  external: "contested, leaning contradicted, for the per-generation any-effect-size adaptive count (A2e's formal statement): bias-corrected relays clear Day's flip of 191 by 5.6x (Uricchio lower HPD, N2; 1.57x at the narrowest stacked sensitivity), the audit's own aMK (L3) puts the point below it (band B5); very-low certainty (M0), a reproduction; strong-only and fitness-weighted readings contested"
```

**(b) O-35 / D-56 bookkeeping on fidelity**, part of D-56 and in the same task. At l.13, "PENDING OWNER APPROVAL" becomes "owner-approved D-56, 2026-12-11", and the trailing NOTE becomes "O-35 answered by D-56". At l.20, the `verdict_scope.fidelity` clause "owner approval pending" becomes "owner-approved (D-56)". No value moves.

**(c) D-55 note correction (audit's own error, see below).** l.15 and the "## Weak probe (D-55)" body say "severe probe pending: A12". ROADMAP l.32 records A12 (L3) as done on 2026-11-01. Add a dated line without editing the owner-worded note: "# Note (integration 2026-12-??): A12 is L3 (ROADMAP l.32), run 2026-11-01, band B5; it is what moves the value from A-R5's contradicted to contested. Whether L3 counts as the severe probe ST-03 asked for is not ruled here."

**(d) Readings table in the claim body**, first row: "lower HPD on N2: 1,065 (5.6x); narrowest stacked 299 (1.57x); unsourced further 25% cut 798 (4.2x); reported only (P4), paper's own base 2,873-4,040 (15-21x); L3 aMK point -0.020, band B5: governing value contested, leaning contradicted". R4 paragraph: one sentence citing R4-A2e-alpha, EVO-74, R4-L3 section 6 and D-56.

### 2.5 Files the A2e integration touches
`docs/research/claims/A2e-ltee-as-ceiling.md`; `docs/research/gap-blockers.yaml` rows A2e (delete when the node closes) and **F1a** (its `next` says F1a external "waits on A2e's integration": rewrite it to "score + write-up pass now workable"); `research/checks/REVIEW.md` (EVO-74 MINOR-3..7 and NOTE-9 answered at integration; MAJOR-1 moot, N-2), `QUEUE.md`, `RESULTS.md`; argmap `defeaters.yaml` (Day side: L3 below the flip; critic side: relays at 5.6x, aMK downward bias), `NOTES.md`, `standard-forms.md`; `docs/research/ROADMAP.md` A12 (open item "section 6 proposal … (owner)" closed), C21; `docs/research/criticality/grade-certainty-2026-10-12.md` is **not** edited (row dated; the field text names its date); `docs/research/ledgers/fidelity.md` l.37 stays upkeep (NOTE-3, gap-blockers row A2e); hierarchy, renders, counts, board, `scope_guard.py` as for B. The integration task does both fields: one lint, one render, one board patch.

---

## 3. Drafts for the lead (needs ruling)

**N-1 (B: fix pass 3 errata are not new rulings).** Draft: "Errata E1-E4 in `briefs/B-analyst-1.md` adopt EVO-83's own fixes word for word (MINOR-2, MAJOR-1, NOTE-3 with MAJOR-5, MAJOR-4(i)). They change no governing reading and no value, so EVO-83 stands as the one fresh check D-54 asks for on B-R11..B-R13, and no further check is opened (B-R19). B-analyst-1 is released as written, with one amendment: the hash-check path becomes `sources/raw/day/zenodo-22129121.txt` (same sha256 `3182a5b6…dbfe2`), because `sources/raw/b-steelday-2026-10-13/` is no longer on the workstation. It is released after the upkeep task, so that its MAJOR-6/7/8 stop condition does not fire." *If the lead instead reads E2 (striking a ground) as a re-ruling:* one bounded fresh check, one question: "does B-R12 stand on 'not wider' and HL's own statements alone?" EVO-83 1(c) already answers it, yes.

**N-2 (A2e: L3's combination rule sets the value; EVO-74 MAJOR-1 moot).** Draft: "With L3 reported (B5), both branches of EVO-74 MAJOR-1 reach the same value. Option 1 (D-55) gives `contradicted` conditional on L3, which L3's row B5 then moves one step down. Option 2 gives L3's rule applied to the D-21 value. So A2e external takes `contested, leaning contradicted`, stored `contested`, under the rule registered at f5b7e5e, and the aMK 0.076 line is struck. The registration's 'proposed to the owner with the discrepancy stated' is met by D-56 (integrate from the reviews already done, which include L3's three reviews and its section 6), together with a plain-words notice in the integration report: 'A-R5 proposed `contradicted`; the audit's own estimate (L3) was below the flip; by the rule written before A-R5 the field goes one step down to `contested`, leaning contradicted.'" *Alternative the lead may prefer:* put the discrepancy to the owner as a one-line card before integration. That costs one owner turn and changes nothing if the owner agrees.

**N-3 (publication: is D-56 the owner's word for showing B internal and A2e external?).** B-R21(4) and B-R22 (DECISIONS l.271-282) hold that showing either field publicly "still needs the owner's word under hard rule 6". Integration lands in `docs/`, and `docs/` is public once merged to master (D-26). Two drafts:
- *(a)* "D-56 ('Integrate B and A2e') covers the routine merge to master that ends every integration (lifecycle step 6), once the upkeep task has closed EVO-83 MAJOR-7/8 and `scope_guard.py` passes. B-R21(4) is lifted for these two fields."
- *(b)* "D-56 covers integration on `research` only. The merge to master waits for one owner card ('publish B internal `holds` (scoped) and A2e external `contested` (leaning contradicted)?')."

The plan does not choose. Under (b), the board and `docs/` on master keep showing `pending`, which is bare and correct.

## 4. Both sides / the audit's own errors

- **B-R12's second ground came from a reviewer and was false.** "They are not the inputs of C" is EVO-73's (iii), adopted by the lead in B-R12 and repeated in fix pass 2 (SL2). EVO-83 MAJOR-1 showed that the input list fits C as well as S_L. The value survives on the remaining grounds. The error favoured Day in its ground, not in its outcome.
- **B-R22 called the tooling condition met** (2026-10-18), four days after EVO-83 (2026-10-14) had listed three public renderers and the tallies that carry scopes bare. Those findings are still open today, checked by grep. B-R22 tested lint, `hierarchy.yaml` and the board guard, not the other readers. No wrong value was shown, because both fields are `pending` (EVO-83 NOTE-11). The lead's reading (a) does not rule it met.
- **The D-55 note on A2e names A12 as pending.** ROADMAP l.32 has A12 done (L3, 2026-11-01), and EVO-74 l.140 calls L3 the registered severe probe. One of the two records is wrong, or "severe probe" means something other than A12 there. Flagged; correction drafted in 2.4(c) as a dated line beside the owner-worded note.
- **The D-55 note on B says "leans to the critics' side".** That was true of the field's state when written (`pending`, with a superseded Day-adverse value). It does not fit a `holds`, and the BENT band cannot change S_L's verdict (F ≈ 0). Correction drafted in 1.4(a).
- **Stale paths and lines.** `briefs/B-analyst-1.md` E3 names `sources/raw/b-steelday-2026-10-13/hl.txt`, which is gone from the workstation. The same bytes (sha256 matched here) are at `sources/raw/day/zenodo-22129121.txt`. R4-B-internal 6a's claim-file line numbers are 7 lines off since the D-55 section was inserted.
- **RD's comment convention.** The fix pass 2 draft comment for B began "SCOPED, NEVER BARE" instead of `reading-dependent:` (RD l.198). Fixed in 1.4(a).
- **EVO-74's five MINORs and NOTE-9 sat unanswered for eight weeks** because no fix pass followed the ruling check. They are wording, all in the field text, and applied in 2.4(a).
- **O-33 did not tell the owner which values the reviews support.** For B that value reverses D-15's recorded effect in Day's favour. For A2e it is a step down from the ruled `contradicted`. Both are reported to the owner as notices (1.2 item 5; N-2), not re-asked.
- **Both fields benefit from the same tooling fix.** A bare B `holds` would overstate in Day's favour. A bare A2e `contested` hides a lean against Day and a certainty qualifier in Day's favour. MAJOR-7/8 is a neutral defect with errors in both directions, which is why the upkeep task comes first for both fields.

## 5. Not in this plan (one line each)
- Claim C / EVO-82 BLOCKER-5 (ROADMAP B72): separate.
- B-R17 aggregation proposal (O-6): untouched; nothing here depends on it.
- F1a external score pass: becomes workable after A2e integrates (gap-blockers row F1a).
- GRADE proposal k / a written definition of `contradicted` (EVO-74 NOTE-10): next criticality pass.
