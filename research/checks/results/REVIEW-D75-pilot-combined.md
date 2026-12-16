# Combined review: D-75 judge-arguments pilot (rollout step 3, part 2)

Reviewer: fresh `reviewer` instance (Opus), 2026-12-16. One combined review (D-40). Brief: `research/checks/briefs/owner-D75-judge-arguments-review-1.md` (aa510fd). Under review: commit 23af6ad (six entries in `docs/research/math/judgements.yaml`, object M-938 in `objects.yaml`, "Judged this week" table in `docs/digest/2026-12-16.md`). Standard: `.claude/skills/judge-arguments/SKILL.md`, `docs/research/math/MATH-TEAM.md`, `docs/research/math/README.md` (dedup rule, l.55), the verdict rule in `AGENTS.md`, D-60 and D-75 in `DECISIONS.md`. Gap: `owner` (D-75). Nothing here moves a verdict field.

## What I recomputed (all post hoc, local, seconds)
- **Quotes.** All six quotes are verbatim in the held body texts. The sha256 values match the pinned values: `naughty/body.txt` 38666fba…3974 (L2, L3); `bodies/gorillas.txt` 70ae7023…d3d2 (L2-L3); `bodies/dembski.txt` 1c54ce5c…af27 (L3, L5). Every id resolves with `arg_map.py show`, and no alias was needed.
- **M-933 record.** `research/.venv/bin/python -I docs/research/math/records/M-933.py` returns rc 0: "all asserts pass; raw quotes checked 3, unchecked 0". The JSON is current. I re-derived the identity d(X,C) = F + h(X) with F shared and the triangle bound |d(X,C) − d(Y,C)| ≤ d(X,Y). Both are correct. The group-mean bound follows by averaging over pairs, so it is also correct. The exhaustive counts are 2^18 = 262,144 triples and 16^2 × 6^2 = 9,216 group pairs, and both match.
- **"About 7%".** 8.8e-4 / 0.0123 = 0.07154, so the record's 0.0715 and "about 7%" are right as arithmetic. The numerator and denominator are both SNV-only, so they are like-for-like. For the wording, see C3.
- **M-933 status.** `resolution: derivation, status: resolved` (840e972, 2026-12-15 17:20 UTC). `used_by: []`, so no hierarchy node rests on these three rows, and the pilot correctly reported no pre-freeze disagreement lines.
- **Gates.** `math_map.py --lint` runs clean here. The lead's re-run of `arg_map.py index`, `lint_research.py` and `exit_gap.py --lint` is recorded on EVOA-146, and I did not repeat the writing runs.

## 1. Correctness

**C1 (MAJOR). AR-db478e cites an object that does not carry its maths, and the same situation got a different route on the Day row.** The pilot's own note calls M-934 a "partial fit": "M-934 counts fixations, Denton argues from typological gaps." The dedup rule (README l.55) shares an object only when two claims "need the same maths", and `variant_of` applies only when an input alone differs. Here the quantity differs: M-934 is the number of fixations a phenotype requires, while dd@L5 is whether EES/TWE mechanisms bridge discontinuous Types. If M-934 were resolved either way, AR-db478e would still be open. So `record: M-934` is not "the record or open object behind math_support" (schema header). AR-fab6cf was in the same position: the implied maths was missing from the map and the source was not held. For that row the pilot opened a purpose-built object (M-938), whose test names a null (incomplete lineage sorting). AR-db478e's implied maths names no test at all ("no measure of either side is stated"). The fields match across the two rows, but the depth of the test and the route do not (hard rule 1, D-75 "same fields, wording and depth").
*Fix:* apply one route to both rows (see recommendation (a)). Either open a lookup object for dd@L5 or give an explicit dedup argument for M-934. A lookup object would be `resolution: lookup`, `status: blocked` on the essay "An Unresolved Crisis" being held, with the test stated at the same depth as M-938's. An example test: intermediates between the named Types are absent beyond what fossil-record incompleteness gives, or the EES/TWE mechanisms deliver less novelty than a named Type-to-Type transition requires. Then give AR-db478e an implied line that names the test.

**C2 (MINOR). AR-747d91: the RD readings are incomplete in two places.** The note lists (a) fixed differences, (b) all sites and (c) PCA, and it names (a) as most defensible, which is correct. But two plausible sub-readings are missing:
- (a1)/(a2). "The known number of different fixations" reads naturally as "the known number of fixed differences" (a1). On that reading, Day's stated reason and his conclusion both hold. The note's caveat "the step's premise that the count differs by group fails" holds only on (a2), "groups have different fixation counts". That premise comes from the source map's paraphrase (P2, "it must differ by group") and from M-933's statement, not from the quoted words.
- (b-strict)/(b-loose). Read strictly, "not even remotely possible … closer" is not supported on reading (b). The record permits a small difference of either sign, so "closer" is not excluded. Read as "not meaningfully closer" (rule C), the bound and the zero expected difference support it. The note's "neither excludes nor shows" covers only the first.
*Fix:* list the four sub-readings in the note, each with its value. The headline does not change: (a1) supports, and it is the most defensible reading.

**C3 (MINOR). AR-747d91 note: the "about 7%" figure is attached to the wrong quantity.** The note says "bounded by the between-group distance (about 7% of the chimp distance on the held pi)". The 7% is π, the mean pairwise diversity at one 10-kb locus (Zhao 2000), set against SNV divergence. It is not a between-group d_XY. Between-group d_XY is not held, and it is at least the within-group diversity of the more diverse group, so the bound on the held data is "of the order of 7%", not 7%. The record says this correctly ("pi-scale … illustrates the scale and sets no verdict"). The triangle bound is also a worst case: the expected difference is 0.
*Fix:* "bounded by the between-group distance d_XY (not held; π-scale, about 7% of the chimpanzee distance at one held locus)".

**C4 (MINOR). AR-fab6cf / M-938: the test leaves out *Pan* as a comparator.** "Closer to gorilla than to any hominin lineage" does not exclude a segment that is closer to chimpanzee or bonobo than to gorilla, because *Pan* is not a hominin. For "it's Gorilla" to hold, the segment must be closer to *Gorilla* than to *Pan* and to every hominin lineage, beyond the ILS rate at a random locus. Tract length is the usual way to tell introgression from ILS, and it is worth naming as the second question for the lookup.
*Fix:* reword the `implied` line, M-938's `statement` and the digest cell.

**C5 (MINOR). M-938 is a valid, non-duplicate object, but its `new_claim:` field is post-freeze.** On validity: a grep of `objects.yaml` finds no introgression, ghost-ancestry or gorilla-source object. ILS appears only inside the ROOT mechanism catalogue, so README l.55 ("a new source adds an object only if no existing object fits") licenses a new id. The required fields (kind empirical, resolution lookup, status blocked, `blocked_on` naming the owner input, positions for both sides) pass `math_map.py --lint`. However, D-75 step 5 puts `new_claim:` objects first in the backlog, and D-60 keeps post-freeze material in the appendix. A post-freeze `new_claim` would therefore enter the head of the backlog queue without anyone deciding that it should.
*Fix:* drop `new_claim:` from M-938, or prefix it "post-freeze (D-60), appendix only". See recommendation (a).

**C6 (NOTE). These hold as written:**
- AR-4947c5 is `no-maths` with an omitted `record`, as the schema allows.
- Arithmetic is `n/a` on all six rows. No speaker states a number, and AR-fab6cf is a relay (rule U).
- AR-0092fd's `supports` is correct for the mapped fragment (but see K1).
- AR-6f3e6a's readings (i)/(ii) are complete, and (ii) is correctly named most defensible under RD.
- The four RH rows are listed and not judged.
- The pre-freeze and post-freeze routing is correct.
- `depends-on-reading` is a value the owner approved in D-75. The table names the most defensible reading inline, which meets RD's requirement to name it.

## 2. Day-side steelman

**D1 (MINOR; the Day half of C2).** AR-747d91 charges Day with a failed premise that is not in his words. Under rule C, the sentence is: the human–ape count of fixed differences is known; it is one number; so no human group can be closer. That argument is valid, and its premise is true by the record's own identity. The note should credit both the reason and the conclusion on (a1). "Premise fails" belongs only to the (a2) reading.

**D2 (MINOR). Day's own hedge on the relay is not recorded.** gor@L1, the line before the quoted relay, reads: "Well, that's a bit awkward, if it turns out to be true." The source map does not quote L1. Because of that, M-938 says "the relay reports a measured finding" (Day position), and its `new_claim` attributes "traces to gorilla" to Day without the condition he attached to it. The steelman's point is that Day relayed the report as unconfirmed and conditional. Holding him to it as a firm claim is less charitable than rule C allows.
*Fix:* quote gor@L1 in the AR-fab6cf note and in M-938's Day position. If `new_claim` stays, word it "conditionally relayed".

**D3 (the Day half of C1).** The Day relay got the full machinery: a new object, a `new_claim` under Day's name, and a specified null. The ally row got a borrowed object with no test. The burden falls unevenly: a reader of `objects.yaml` sees a Day-side proposal queued and no Denton/Dembski counterpart. C1's fix removes the imbalance.

**D4 (NOTE).** AR-fab6cf's implied maths adds "and absent outside Africa" as a condition. That is the relay's recalled premise ("found in all sub-Saharan Africans, but is NOT FOUND in … other races"), not part of the conclusion "it's Gorilla". Making it a condition turns the test into a conjunction, which is harder on Day than the conclusion needs. Mark it as the premise, or drop it.

**D5 (NOTE). What is credited, and what it costs Day.** Credit is not withheld. Two `supports` values (AR-0092fd, and AR-747d91 on reading (a)) appear in the digest table as prominently as the negatives. The cost: under every reading, M-933 shows that human groups cannot differ much in distance to an ape (F is shared, and h is bounded by d_XY). That cuts against the thrust of nau@L2 ("total nonsense") and the expectation the source map reads into nau@L3. The record states this in its critic position, and the judgements carry it only through AR-6f3e6a (i). A Day-side reader should know this. See K1.

## 3. Critic-side steelman

**K1 (MINOR). AR-0092fd's `supports` covers only a fragment of the sentence, and the note does not say so.** The held sentence continues: "… and the “we’re all the same under the skin” is finally seen as the total nonsense that it has always been" (nau@L2). That consequent is the substantive claim, a claim about the size of between-group distances. It lies outside the mapped quote, and M-933 does not test it (d_XY is not held). Under rule S, only the mapped quote is scored, so the value is correct. But read alone, `supports` suggests the maths backs the post's point, when it backs only "the distance is computable". D2 is the mirror case: a context line that changes the force of the quote belongs in the note, on either side.
*Fix:* add "the sentence's consequent ('same under the skin … nonsense') is outside the mapped quote and is not tested; M-933 does not hold d_XY".

**K2 (MINOR; the critic half of C2).** On (a), AR-747d91's support is definitional: a species-wide count cannot differ by group. The sentence was written against a "PCA distance by cluster" claim, and on that quantity, reading (c), it "does not bear". So the most defensible reading wins by switching to a quantity on which the disputed claim cannot even be stated. The note should say "supports, trivially (one species-wide count)", so that the table's `supports` is not read as empirical support for Day's view of group distances. On (b-strict), the record permits "closer" by a small margin, so "not even remotely possible" is not supported on that sub-reading.

**K3 (NOTE).** AR-6f3e6a's most defensible value, `not-yet-computed`, assumes that "the conventional mainstream beliefs" name a measurable target. The sentence does not name them, so a critic could argue for `no-maths: beliefs not named`. However, the L2 link ("same under the skin") supplies a target, and AR-db478e is treated the same way (no measure stated → `not-yet-computed`). The two rows are consistent, so no change is needed.

**K4 (the critic half of C1).** The ally row is judged at less depth than Day's relay. Dembski writes that the essay "shows how" EES/TWE "have failed". That is a claim of demonstration, and its implied line names no test and no null, while Day's relay is given one (ILS). Equal depth means stating what would show that the crisis is "unresolved" (C1's fix) and recording that the source is not held. A soft `not-yet-computed` against an object about something else lets the claim of demonstration stand untested and unexamined.

**K5 (NOTE). Findings against the critics' side: none in this window.** M-938's critic position, "not addressed (no critic item in the window)", is accurate. M-934's critic claim is not judged here.

## 4. Recommendations on the pilot's four skill findings (for the lead to rule on once)

**(a) A missing lookup in the implied maths: open an object, under conditions.** The schema requires `record` for every value except `no-maths`, and README l.55 says a new source adds an object when none fits. A "note only" route leaves `record` empty, or forces a misfit, as M-934 shows (C1). Conditions:
1. Run the dedup check first and state it in the object's `note`.
2. Word the `statement` as the test, with its null.
3. Use `resolution: lookup`, `status: blocked`, with `blocked_on` naming the missing input. A lookup does not go in `compute-manifest.md`.
4. Add no `new_claim:` for post-freeze material, or flag it as post-freeze (C5).
5. Apply the same route on every side (C1).

The skill's step 3 needs one line for this: "A lookup object: append to `objects.yaml` (resolution lookup, blocked on the named input); not the manifest." Opening M-938 reverses the 12-16 digest's "noted, not opened". That is acceptable, because the digest skill does not judge, and the judge skill needs a record.

**(b) A test for "if there truly is none".** Write `implied: none` only if the conclusion holds or fails whatever value any quantity takes. Any comparative or adequacy term in the conclusion implies an inequality: "more", "closer", "enough", "failed to resolve", "can't", "only a matter of time". AR-4947c5 (praise and an announcement) passes as `none`. AR-db478e ("have failed to resolve the crisis") does not, so the pilot's choice was right. Add this as one line to step 1.

**(c) A judgement citing an object that the source-map row does not list (M-934 on AR-db478e; also M-938 on AR-fab6cf).** Allow it, because judgements must not edit source maps. Two requirements:
- The `note` must say "source-map row lists no object".
- `arg_map.py show` should print the judgement's `record` as an object line. At present it shows neither M-934 nor M-938, although M-938's `sources:` lists gor@L2-L3.

The `show` change is tooling. It is for the lead to schedule, not for this fix pass.

**(d) The stale "M-933 still open" line: only the 12-16 digest is stale.** The 12-13 digest (ced71c2, 12-13 15:00) was correct when it was written. M-933 was settled later (840e972, 12-15 17:20). The 12-16 digest (f702956, 12-16 01:48) repeated the line after M-933 was settled. Dated digests are snapshots, so leave 12-13 as it is. In the fix pass, add one dated correction to the 12-16 digest: "Correction 2026-12-16: M-933 was settled 12-15 (840e972)". One-line idea, not queued: the weekly-digest step should read object status from `objects.yaml`, not from the previous digest.

## Counts
BLOCKER 0 · MAJOR 1 (C1) · MINOR 8 (C2, C3, C4, C5, D1, D2, K1, K2; C2 overlaps D1 and K2) · NOTE 5 (C6, D4, D5, K3, K5). D3 and K4 are the two sides of C1 and are not counted separately.
Wrong numbers (old → right): none. 0.0715 and "about 7%" are right as arithmetic. The C3 fix only reattaches the figure to π.

**Pass line: yes after fixes.** Rollout step 4 can start after one fix pass that answers C1 and the MINORs and applies the lead's rulings on (a) to (d) to the skill text.
