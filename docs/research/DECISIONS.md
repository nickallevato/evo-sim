# Owner decisions log

*Started 2026-10-12 in answer to finding MA-03 (remedy 4) of [`criticality/METHOD-AUDIT-2026-10-12.md`](criticality/METHOD-AUDIT-2026-10-12.md).*

**How to read this.** The owner's decisions were given in chat, and the chat is not in the repository. Every row below was reconstructed from committed text: commit messages, `(user, date)` notes in `AGENTS.md`, `QUEUE.md`, the verdict rule file and claim-file comments. The "Decision" column is therefore an agent's record of what the owner said, not the owner's words. Where the committed text quotes or paraphrases the owner it is given in quotation marks with its file. The last column says how good the evidence is:

- **recorded same day**: a commit of that date attributes the decision to the owner or user.
- **recorded later**: the attribution appears only in a later commit.
- **unevidenced (chat only)**: the repository says a decision was made but not what was said, or the attribution rests on one agent's word with nothing else to check it against.

By that standard every row is weaker than a verbatim record. From now on, new rows should carry the owner's own words, pasted, with the date.

## Decisions

| # | Date | Decision | Where recorded | What it changed | Evidence |
|---|---|---|---|---|---|
| D-01 | 2026-10-07 | The owner supplies PDFs of Kimura 1962 and Kimura & Ohta 1969. | Commit `dea3da5` ("from user-downloaded PDFs") | Fidelity ledger rows for both papers verified against full text. | recorded same day |
| D-02 | by 2026-10-07 | The owner decides whether to buy *Probability Zero*; until then book-only claims are `secondhand`. | `PLAN.md` l.277 ("the user decides whether to buy it") | Book-only claims (Day 7, critics 8, allies 4 files) stay `secondhand`. Still open, see O-1. | recorded; no decision yet |
| D-03 | by 2026-10-09 | No outward actions without approval (no Wayback saves, contact, posting); no paywall bypass. | `AGENTS.md` hard rule 6, first written in `eb1943f` (2026-10-09 01:13); `HOWTO-refresh.md` l.9 | No author has been contacted; no right of reply. | unevidenced (chat only): the rule is not attributed to the owner in any commit |
| D-04 | 2026-10-09 | Rule RH: rhetoric is handled rhetorically. Tag each quoted statement `dialectic` or `rhetoric` before scoring; rhetoric is not literal-fact-checked and changes no verdict; "Rhetoric is answered with better rhetoric". | Commit `2d13149` (14:43, "user directive"); `R4-X1-verdict-rule.md` l.171, l.185 ("user directive 2026-10-09"); `docs/research/README.md` rule 8 | New section RH in the verdict rule after the X1 reviews; rhetoric ledger in `ledgers/slips.md` (RH-1 on); RH pass over all Statement quotes on 10-10 (`b2396ec`). | recorded same day |
| D-05 | 2026-10-09 | Token budget: never read the big files whole; model by task (Sonnet, Haiku, Opus); subagent reports of 300 words or fewer; do not poll long runs. | Commit `d439337` (16:17, "user directive"); `AGENTS.md` "Token budget (user directive, 2026-10-09)" | `AGENTS.md` cut from 13.1 to 8.2 KB; queue moved to `QUEUE.md`. | recorded same day |
| D-06 | 2026-10-09 | Review tiers: three reviews for load-bearing checks (those that move a ROOT-path node), one combined review for low-stakes checks. | Same commit and section as D-05 | From review #14 on, most checks get one combined review (24 single reviews against 8 three-review sets by the audit's count). | recorded same day |
| D-07 | 2026-10-09 | No computation on the workstation; heavy runs go to `na-workhorse`. | `AGENTS.md` "How to run" ("it ran out of RAM on 2026-10-09"); the sentence first appears in commit `d439337` | Run procedure (commit, rsync, launch over ssh, collect). | unevidenced (chat only): the text gives the reason, not an owner attribution |
| D-08 | 2026-10-09 | Workhorse limits: keep the host near full, at most 11 busy processes in total across agents, RAM under about 12 GB; launch asynchronously and return. | Commit `16d521d` (17:40, "user directive"); `AGENTS.md` step 2 ("user, 2026-10-09") | Launch procedure. | recorded same day |
| D-09 | 2026-10-10 | FM10 stays `pending` until Day releases his method. | Commit `ea8adb8` (17:48, "FM10 owner decision (pending until Day releases method)"); `QUEUE.md` l.10 ("flagged for the user") | FM10 internal verdict left `pending`. | recorded same day |
| D-10 | 2026-10-11 | The "remotely close" test for B9: grade Q104 `dialectic` if the literal claim is remotely close when mathed out under the most charitable reading, `rhetoric` if not. | `R4-B9.md` l.19 ("Owner decision (2026-10-11, in chat)"); commit `e95f0d3` (18:53, "owner rule 2026-10-11") | B9 pre-registered and run under this criterion with a 10x band; the review tightened the band to 3x. | recorded same day; the owner's wording is paraphrase |
| D-11 | 2026-10-11 | At most two subagents at a time. | Commit `366a217` (20:20); `AGENTS.md` "Current state" ("user, 2026-10-11") | Concurrency limit for agents. | recorded same day |
| D-12 | 2026-10-11 | A2e external: the owner accepts the scoping (`contradicted`, scoped). | `claims/A2e-ltee-as-ceiling.md` l.14 ("owner accepted the scoping 2026-10-11"); commit `3b55d1d` (20:34, "scoped contradicted PROPOSED, owner confirmation required") | A2e external moved from `contested` to `contradicted` (scoped) on a post hoc addendum with one combined review (#64). Audit MA-03 asks for this to be re-opened, see O-5. | recorded same day; the confirmation itself is chat only |
| D-13 | 2026-10-11 | Rule RD: where a verdict or RH tag depends on how a quote is read, do not pick one reading; record every plausible reading with its verdict. The verdict field takes the most charitable reading (rule C); such verdicts are counted separately. | Commit `e03f516` (21:20, "owner decisions 2026-10-11"); `R4-X1-verdict-rule.md` l.196-198; `QUEUE.md` l.64 ("Owner directive 2026-10-11") | Readings tables in B9, C7, B and three critic entries; B9 internal moved to `holds` on reading A. | recorded same day |
| D-14 | 2026-10-11 | Rule RH6: the "remotely close" test becomes the standing criterion for unclear RH tags on both sides; band fixed in advance (3x); all plausible readings reported. | Same commit as D-13; `R4-X1-verdict-rule.md` l.194 ("owner decision, 2026-10-11; standing criterion for unclear tags, both sides") | Applied in R4-B9, R4-RHclose, R4-RHclose-critics. | recorded same day |
| D-15 | 2026-10-11 | RD consistency fix approved: "most charitable" means the reading under which the quoted statement is most defensible (closest to literally true), not the reading that gives the speaker the best verdict. | Commit `3f881b0` (21:24, "owner-approved RD consistency fix"); `R4-X1-verdict-rule.md` l.198; `QUEUE.md` l.64 | **B internal `holds` -> `non-sequitur`** (B is load-bearing); A2e marked SCOPED, no longer reading-dependent. Committed four minutes after integration, with no review file (audit MA-03). | recorded same day; the approval itself is chat only |
| D-16 | 2026-10-11 | L5's review tier is one combined review, not the three its pre-registered docstring states. | `QUEUE.md` l.66 ("Process notes (owner, 2026-10-11)") | L5's tier lowered after registration; the script was not edited. | recorded same day |
| D-17 | 2026-10-11 | H8 extra replicates at K = 16k/64k skipped for now; H4 (provenance of Day's s and N_e for Hancock's "predict" reading) skipped. | `QUEUE.md` l.66 (same note) | Two queue items dropped. | recorded same day |
| D-18 | 2026-10-12 | A review of the method was commissioned as a "neutral third-party" review. | `criticality/METHOD-AUDIT-2026-10-12.md` l.5; commit `640aafa` | The method audit; quick fixes `255c9b8`. The audit states it is not third-party (written by a Claude instance inside the project's session). | recorded same day; commissioning words are chat only |
| D-19 | 2026-10-12 | Rule and vocabulary changes proposed by the audit are held back and prepared as proposals only; items that change no rule, vocabulary or verdict are carried out. | This file; [`criticality/METHOD-AUDIT-proposals.md`](criticality/METHOD-AUDIT-proposals.md); the commits that add them | `DECISIONS.md`, `criticality/METHODS-AND-LIMITATIONS.md`, `research/checks/PREREG-STATUS.md`, DN1-DN3 comments. | unevidenced (chat only): relayed to the agent that wrote this file as its brief |
| D-20 | 2026-10-13 | The audit is run out of Paperclip. The owner ticked seven of nine options on the plan card of task EVO-1, verbatim: "Hire three agents: operator, analyst, reviewer"; "Make the project and a new checkout"; "Daily watch of the runs and the hosts"; "Weekly source refresh"; "Weekly status report to you"; "Start the work that is already in the queue"; "Post a card with your open decisions". Left unticked: a second reviewer seat, and a backup of the 26 GB raw corpus off `na-workhorse`. | Paperclip task EVO-1; checkbox card resolved 2026-10-13 21:11 UTC; this row | Three standing agents hired against the role paragraphs in `.claude/agents/` (Operator on Sonnet, Analyst and Reviewer on Opus); this checkout at `/home/na/projects/evo-sim` on branch `research`, `origin` pushing to gitea and GitHub; three routines; the queued work started. The unticked options are not refusals, only not-now: O-26 keeps its interim handling (the lead writes each steelman ruling into the brief before the fix pass), and `sources/raw` stays single-copy on `na-workhorse`. | recorded same day; the option labels are the owner's ticked choices, pasted |
| D-21 | 2026-10-13 | **O-5 answered.** Question put to the owner, verbatim: "Two results moved in Day's favour on 2026-10-11 after only one review. The rule asks for three reviews for results of this importance. What do I do?" Owner's chosen option, verbatim: **"Put them back to `pending` until three reviews are done"**. | Paperclip task EVO-1; question card resolved 2026-10-13 21:22 UTC; this row; the O-5 row in "Owner replies to O-5 and O-24 to O-27" below | B internal (`non-sequitur`) and A2e external (`contradicted`, scoped) go back to `pending`, each with the superseded value and its basis kept in the claim file, until three reviews (correctness, steelman-day, steelman-critic) are done on each. Both reverts remove a Day-favourable value, so neither is applied by the lead alone: each is an integration task with a committed brief. | recorded same day; the option label is the owner's ticked choice, pasted |
| D-22 | 2026-10-13 | **O-24 answered.** Question put to the owner, verbatim: "How many agents may work at the same time? Your rule of 2026-10-11 says two. On 2026-10-13 three agents ran at the same time." Owner typed his own answer, verbatim: **"our agents cacn run 1 concurrency"**. | Paperclip task EVO-1; question card resolved 2026-10-13 21:22 UTC; this row; `AGENTS.md` "Current state"; `docs/research/TEAM-BRIEF.md` | The concurrency cap drops from two (D-11) to **one**: one agent works at a time, the rest wait. D-11 is superseded. The three that ran on 2026-10-13 are recorded as the excess MA-30 found, now closed by a lower cap rather than a higher one. Consequences: tasks are released one at a time, never in a batch; the operator's routines R1 and R2 count as an agent while they run; parallel steelman reviews are impossible, so the three reviews of a load-bearing check run one after another. | recorded same day; the owner's own words, pasted with his spelling |
| D-23 | 2026-10-13 | **O-25 answered.** Question put to the owner, verbatim: "A check is not marked important, but it changes an important result. How many reviews does it get?" Owner's chosen option, verbatim: **"Three reviews"**. | Paperclip task EVO-1; question card resolved 2026-10-13 21:22 UTC; this row; the tier rule in `AGENTS.md` | The tier rule gains a clause: a check whose registration carries a verdict-field flip, or whose node is a listed feeder of a load-bearing node (`R5-draft.md` 1.3), gets three reviews even where `hierarchy.yaml` does not mark it `load_bearing`. This is a tier change, so standing procedure item 3 applies: a criticality pass. It also supersedes D-16 (L5's tier lowered to one combined review, owner 2026-10-11), because L5 is the very case the question described. L5 has one review of the three; the lead's reading is that it gets the two missing ones before its C-external flip is integrated. The owner was not asked that sub-question and may overrule it. | recorded same day; the option label is the owner's ticked choice, pasted |
| D-24 | 2026-10-13 | **O-26 answered.** Question put to the owner, verbatim: "Two reviewers argue one for each side of a question. Who decides between them?" Owner's chosen option, verbatim: **"Me, the lead"**. | Paperclip task EVO-1; question card resolved 2026-10-13 21:22 UTC; this row; lifecycle steps 4 and 5 of `AGENTS.md` | The lead rules a Day-side / critic-side steelman conflict, as on 2026-10-13. The safeguard stays and is now the rule, not an interim: the ruling is written down and committed in the brief **before** the fix pass, and where it moves the governing reading of a verdict field a fresh reviewer task checks it before integration. The second reviewer seat is not hired (D-20). Two sub-questions of O-26 were not put to the owner and stay open: whether a reviewer's brief may name the issues the lead already suspects, and whether one agent may write both steelman reviews. | recorded same day; the option label is the owner's ticked choice, pasted |
| D-25 | 2026-10-13 | **O-27 answered.** Question put to the owner, verbatim: "The test for claim FM10 used a rule that was hard on Day's side. A fairer rule is written and ready. Do I use it?" Owner's chosen option, verbatim: **"Yes. Use the fairer rule"**. | Paperclip task EVO-1; question card resolved 2026-10-13 21:22 UTC; this row; `ROADMAP.md` B60 / C30 | Proposal (l) (`criticality/METHOD-AUDIT-2026-10-13.md` section 7b) is taken up under the rule-freeze procedure of O-6 (accepted 2026-10-12, "6-7 seem poltical an dits fine"): the written proposal exists; the 24-hour cooling-off runs from 2026-10-13 21:22 UTC, so the earliest pre-registration is 2026-10-14 21:22 UTC; then pre-registration, run, three reviews. It may move FM10 external and ROOT-FM external (both load-bearing) and FM3's annotation. FM10 **internal** stays `pending` under D-09 until Day releases his method; D-25 does not touch it. The data have been seen, which is a stated weakness of the re-score and goes in the write-up's limitations. | recorded same day; the option label is the owner's ticked choice, pasted |

**Note on D-15 (2026-12-11, integration per D-56).** D-15's effect column records 'B internal `holds` -> `non-sequitur`'. That effect was the definition applied to the readings then on the table. After the fresh checks EVO-73 and EVO-83, the governing reading of Q157 is S_L (B-R11..B-R13), and under the same definition B internal is `holds`, scoped to the census ceiling (B2's content), with B's title claim taking RH3. The definition D-15 approved is unchanged; its recorded effect on B is reversed, and the whole ground of the difference is SL4 (EVO-83 MAJOR-4). The owner is told (EVO-83 l.72: a report, not a question).

### Decisions the repository mentions but does not record

- **"Owner choices" in the RHclose-critics fix pass** (commit `3c0dccb`, 20:45 on 10-11). The commit message names them; which choices the owner made is not stated there. unevidenced (chat only).
- **Compute hosts other than workhorse** (`builder` and others, named in `AGENTS.md` "Current state"). The limits on them are not in any committed file. unevidenced (chat only).
- **The 25% materiality line, the load-bearing list and the branch decomposition** were set by agents (rule file l.3-5, l.36; `hierarchy.yaml`; `PLAN.md`). No commit attributes them to the owner. They are listed here so that a reader does not assume they were owner decisions.

## Open decisions for the owner

These are the items the method audit says only the owner can settle, with the finding each comes from. Nothing below has been decided.

| # | Decision needed | Audit finding | If yes, what changes |
|---|---|---|---|
| O-1 | Buy *Probability Zero*, both editions, and supply the text. | MA-09 | The `secondhand` nodes are re-sourced. Until then the object of audit is "Day's Zenodo papers and blog posts". |
| O-2 | Give the audited authors a right of reply: send each named author the verdicts on his own claims with locators and a fixed reply window (the audit suggests 21 days), and publish replies verbatim beside the verdict. This needs **hard rule 6 lifted for that purpose**. | MA-10 | First contact with anyone outside the project. |
| O-3 | Recruit a human population geneticist for the five checks that carry the most (B3/B7 k = μ, B4a ancestral polymorphism, H8/HF cost, A2e, GAP-07 counts), and one reader from each camp as adversarial collaborators on the rule text and the load-bearing list, their disagreement recorded and not resolved by the owner. | MA-01, MA-10 | The first review not done by the auditing model family. |
| O-4 | Authorise a model from a different family for one review seat on load-bearing checks. | MA-01 | Reduces, without removing, correlated reviewer error. |
| O-5 | **Answered 2026-10-13, see D-21: "Put them back to `pending` until three reviews are done".** Revert B (internal) and A2e (external) to `pending`, or to their values before 2026-10-11, until each has had the three reviews that the tier rule requires for a load-bearing node. | MA-03 | Two load-bearing Day verdicts move back; both moves are in Day's favour until re-reviewed. **Correction: both moves were against Day; see "Correction to the premise of the O-5 question" below (l.109), and O-33.** |
| O-6 | Freeze the verdict rule (version it as rev 3; any later change is committed with the list of verdicts it would move before it is applied) and adopt a cooling-off rule: no rule change and no load-bearing verdict move is integrated on the day it is proposed. | MA-03, MA-10 | Ends same-day rule changes. Proposals (a) to (d) in `criticality/METHOD-AUDIT-proposals.md` would be the content of rev 3. |
| O-7 | **Answered 2026-12-11, see D-60.** Decide whether the audit keeps following Day's new posts or freezes its corpus at a date, with later material in an appendix only. | MA-11 | A stopping rule becomes possible; see proposal (e). |
| O-8 | Drop the Day-versus-critic comparative error rates and all Fisher p-values from the public pages (README, `HANDOFF.md`, status board); keep the sentence that the gap is not robust. | MA-06 | Public tallies change presentation; no verdict changes. |
| O-9 | Add a LICENSE, and a conflict-of-interest and priors statement in the owner's own words (who pays, relation to either camp, the project icon). | MA-19 | Fills the "Interests" paragraph of `criticality/METHODS-AND-LIMITATIONS.md`. |
| O-24 | **Answered 2026-10-13, see D-22: "our agents cacn run 1 concurrency" (cap of one, D-11 superseded).** Proposed 2026-10-13 by criticality pass vii. Is the cap of two concurrent subagents (D-11, `AGENTS.md` "Current state") raised permanently, and to what number? On 2026-10-13 three ran at once after the owner asked in chat whether another could be used; that exchange is not in the repository, and D-11 still reads two. | MA-30 | `AGENTS.md` and D-11 state the new number, or the cap of two is confirmed and the 2026-10-13 excess is recorded as a one-off. |
| O-25 | **Answered 2026-10-13, see D-23: "Three reviews".** Proposed 2026-10-13 by pass vii. Which review tier applies when a check's registration carries a verdict-field flip, or its node is a listed feeder of a load-bearing node, although `hierarchy.yaml` does not mark it load-bearing? L5 registered three reviews and the flip of C external; the owner's process note of 2026-10-11 set one combined review; one was done and found 7 MAJOR; the flip was withheld. | MA-23 | If three: the tier rule in `AGENTS.md` gains the clause (a tier change calls for a criticality pass, standing procedure item 3), and the owner says whether L5 gets its two missing reviews. If one: the L5 note becomes the rule. No verdict value moves either way. |
| O-26 | **Answered in part 2026-10-13, see D-24: "Me, the lead". The two sub-questions below (what a brief may name; one agent for both steelmen) were not put to the owner and stay open.** Proposed 2026-10-13 by pass vii. Who rules a conflict between the Day-side and critic-side steelman reviews: the author of the write-up (the lead, as on 2026-10-13), a separate instance that wrote neither, or the owner? With it: may a reviewer's brief name the issues the lead already suspects, or does one reviewer per check go in unbriefed; and may one agent write both steelman reviews (done for L1c to save tokens)? | MA-21, MA-26 | The lifecycle in `AGENTS.md` (steps 4 and 5) states the answer. Briefs are committed beside reviews in any case (no decision needed). No verdict moves. |
| O-27 | **Answered 2026-10-13, see D-25: "Yes. Use the fairer rule".** Proposed 2026-10-13 by pass vii. Take up proposal (l), a fairer Day-side criterion for FM10 (`criticality/METHOD-AUDIT-2026-10-13.md` section 7b), under the rule-freeze procedure of O-6, or leave FMnull's criteria as run with the S2 defect on record? | ST-10; MA-24; FMnull critic-side review K12 | If taken up: written proposal (exists), 24-hour cooling-off, pre-registration, three reviews. It could move FM10 external and ROOT-FM external (both load-bearing) and FM3's annotation. If not: nothing changes. |
| O-30 | **Answered 2026-12-11, see D-57.** Proposed 2026-12-11 by criticality pass viii. After D-50 ends, how many agents may run at once, and how many items may be in flight? `AGENTS.md` says 1 (D-22). The D-50 batch ran about three. Memory notes say at most 2 locally when RAM is short. | MA-40; MA-30 | AGENTS.md and OPERATING-PROCESS.md are edited to the answer. |
| O-31 | **Answered 2026-12-11, see D-64.** Proposed 2026-12-11 by criticality pass viii. When an agent pre-registers in a worktree, must the registration commit be pushed to a remote, on any branch, before a host launch? The alternative is that "committed plus md5" is enough, which is what hard rule 5 literally says. F8a's main run started 2 min 15 s before its push (see D-51). | MA-34 | If yes: `run-on-host` gains a push-first step and PREREG-STATUS labels unpushed registrations. If no: nothing changes. |
| O-32 | **Answered 2026-12-11, see D-65.** Proposed 2026-12-11 by criticality pass viii. Is the criticality pass run once, on the R5 draft (D-38), or before each milestone post (`close-batch`, D-50 plan)? | MA-40 | `close-batch` or D-38 is edited to match. |
| O-17 | **Answered 2026-12-11, see D-55.** Proposed 2026-10-12 by the severe-testing pass (ST-03; ROADMAP C21); never entered here until 2026-12-11 (MA-41). For B internal, A2e external, F1a internal and B6 external, whose deciding probes are WEAK or BENT: leave the present values with a "weak probe" note, or return them to `pending` / `contested` until a severe probe has run (A12, A20, B37)? | ST-03; MA-41 | If values are returned: rule-freeze procedure (O-6). A2e external waits on this. |
| O-17b | **OPEN, owner's answer pending (not a decision).** Recorded 2026-12-11 (pass ix, refresh section 7). Day conceded an error in the 205 M divergence input on 2026-10-15 and gave 199,336,636 (blog "Erika and the Evo-Avengers 002"; `sources/refresh-2026-10-15.md`). Should the 199,336,636 figure enter `parameters.yaml` as a Day-side value, and does the owner need to decide, or is a versions-ledger row bookkeeping only? (The audit's view: the ledger row needs no decision.) | pass ix s.7 | `parameters.yaml` gains a row; registered divergence claims that use 205 M are re-read. No verdict moves by this entry. |
| O-33 | **Answered 2026-12-11, see D-56.** Proposed 2026-12-11 by pass ix (MA-41). The question behind D-21 said the two values favoured Day. Both had gone against him. Three reviews each were then done, and D-40 has since replaced the three-review rule. What should happen to B internal and A2e external now? (a) Each gets a value from the reviews already done, through one integration task. (b) They stay `pending` until O-17 and the B tooling question are answered. (c) Something else. | MA-41 | See the correction below (l.109). No verdict moves by this entry. |
| O-34 | **Answered 2026-12-11, see D-54.** Proposed 2026-12-11 by pass ix (MA-42; proposal (p)). Between 10-13 and 10-18, checks of the lead's rulings overturned three of six rulings. All three had erred against Day. Since D-38 removed those checks, three of three rulings have gone against the Day-side section. Should a lead ruling that sets a load-bearing field be checked once by a fresh reviewer again? | MA-42 | Reverses D-38 item 2 in part. No verdict moves by this entry. |
| O-35 | **Answered 2026-12-11, see D-56.** Proposed 2026-12-11 by pass ix (MA-43; proposal (q)). On 2026-11-26 the owner-approval stage was dropped (see D-53). A2e fidelity moved to `unverifiable` on 2026-11-01 "subject to owner approval", and the owner was never asked. Does the value stand, or does it go back to `pending` until the owner approves it? The A2e fidelity wording in the claim file and post waits on this. | MA-43 | No verdict moves by this entry. |

*O-10 to O-23 were proposed by criticality passes ii to vi on 2026-10-12 and are carried in [`ROADMAP.md`](ROADMAP.md) section C (rows C14 to C26); they have not been entered in this table. O-24 to O-27 continue that numbering so that no id is used twice.*

## Owner replies to O-1 to O-9

Recorded 2026-10-12, in the owner's own words as relayed to the agent that wrote this section (the chat itself is not in the repository). The full reply, verbatim:

> "where buy pdf of prob zero? 1-4 we can get moving. 5 i dont get. 6-7 seem poltical an dits fine. 8 is fine? why? and 9 seems fine"

Nothing below goes beyond those words except where a cell says "parent agent's reading, owner to correct".

| # | Date | Owner's words | Recorded as | Status | What happens next |
|---|---|---|---|---|---|
| O-1 | 2026-10-12 | "where buy pdf of prob zero?" | Approved in principle; the owner will purchase. The owner asked where to buy a PDF. | Open: owner to purchase | Listings already recorded in [`sources/bib-day.md`](sources/bib-day.md) (grep `K-PZ`): Amazon Kindle ebook, ASIN B0GF8RQFY4 (1st edition; the 2nd edition is the same ASIN, an update of the Kindle edition); hardcover (Castalia AG, Amazon dp 3039440675, NDM Express, listed "sold out" on 2026-10-07); Signed Special Edition (leatherbound, NDM Express, $250, "sold out"). **No PDF or DRM-free edition is recorded anywhere in the repository.** The audit will not bypass DRM (hard rule 6). How the owner supplies the text once bought (a legitimate export, a scan of the owner's own copy, or typed excerpts) is for the owner to say. |
| O-2 | 2026-10-12 | "1-4 we can get moving" | Prepare the right-of-reply process. | Drafts only | Drafts in [`outreach/`](outreach/): `right-of-reply-day.md`, `right-of-reply-critics.md`. **Nothing is sent until the owner approves the exact text and the channel for each recipient.** Hard rule 6 stands until then. |
| O-3 | 2026-10-12 | "1-4 we can get moving" | Prepare the human-reviewer recruitment. | Drafts only | [`outreach/reviewer-brief.md`](outreach/reviewer-brief.md). Nothing is sent; no person has been approached. |
| O-4 | 2026-10-12 | "1-4 we can get moving" | Prepare the non-Claude review seat. | Drafts only | [`outreach/non-claude-review-packet.md`](outreach/non-claude-review-packet.md). No non-Claude model is installed on this machine; the owner must run the packet or provide access. |
| O-5 | 2026-10-12 | "5 i dont get" | The owner did not understand the question. | **Open: an explanation was asked for** | Not decided, not applied. B (internal) and A2e (external) keep the values they have. A plain-language explanation is in the agent report that accompanies this commit. |
| O-6 | 2026-10-12 | "6-7 seem poltical an dits fine" | Accepted ("fine"). | Accepted; interpretation below | **Parent agent's reading, owner to correct:** the verdict-rule freeze takes effect once the three audit-remediation proposals (a) `unexamined`, (b) `external_basis`, (c) the `contested` split in [`criticality/METHOD-AUDIT-proposals.md`](criticality/METHOD-AUDIT-proposals.md) are applied or declined. After that, any rule change needs a written proposal, a 24-hour cooling-off, and a three-review re-score of every load-bearing verdict it moves. |
| O-7 | 2026-10-12 | "6-7 seem poltical an dits fine" | Accepted ("fine"). | Accepted; interpretation below | **Parent agent's reading, owner to correct:** the corpus freezes at 2026-10-12. Material dated after that is logged in the refresh files but not scored until R5 is drafted, except (i) replies received under the right-of-reply process and (ii) code or data releases that a registered check is waiting on. |
| O-8 | 2026-10-12 | "8 is fine? why?" | Accepted ("fine"), with a question mark and a "why?". Applied now on the parent agent's instruction. | Applied; the "why" is answered here and in the report | Day-versus-critic comparative error rates and all Fisher p-values removed from README, HANDOFF, `arguments/README.md` and the status board (`research/tools/board/upd18.py`). Why: the rate compares unequal things (volume, claim precision, share checked, routing; MA-06), and the test assumes independent exchangeable units that claim nodes are not. Per-side raw counts stay. If the owner wanted the question answered before this was applied, the change can be reverted with `git revert`. |
| O-9 | 2026-10-12 | "9 seems fine" | Accepted in principle. | Waiting on the owner | Drafts in [`outreach/coi-and-licence-draft.md`](outreach/coi-and-licence-draft.md). The licence choice and the conflict-of-interest facts are still needed from the owner; no LICENSE file has been added. |


## Owner replies to O-5 and O-24 to O-27

Given 2026-10-13 on the question card of Paperclip task EVO-1 and resolved at 21:22 UTC. Unlike every row above, these are **not** reconstructed from commit text: the questions and the owner's answers are stored by the control plane with the owner's user id and a timestamp, and the option labels below are pasted from that record. Four were ticked options written by the lead in plain language; O-24 the owner typed himself.

| # | Question as put to the owner, verbatim | Owner's answer, verbatim | Recorded as | What happens next |
|---|---|---|---|---|
| O-5 | "Two results moved in Day's favour on 2026-10-11 after only one review. The rule asks for three reviews for results of this importance. What do I do?" | "Put them back to `pending` until three reviews are done" | D-21 | B internal and A2e external revert to `pending`, superseded values kept in the claim files; three reviews each, run one after another under the new cap; the stale "most charitable to Day" comments in C7 and B9 (ROADMAP B7) are fixed in the same pass. |
| O-24 | "How many agents may work at the same time? Your rule of 2026-10-11 says two. On 2026-10-13 three agents ran at the same time." | "our agents cacn run 1 concurrency" | D-22 | Cap of one. `AGENTS.md` and `TEAM-BRIEF.md` updated; tasks released one at a time; routines count against the cap. |
| O-25 | "A check is not marked important, but it changes an important result. How many reviews does it get?" | "Three reviews" | D-23 | The tier rule in `AGENTS.md` gains the flip-or-feeder clause; a criticality pass is due for the tier change; the lead reads it as giving L5 its two missing reviews before the C-external flip is integrated, which the owner may overrule. |
| O-26 | "Two reviewers argue one for each side of a question. Who decides between them?" | "Me, the lead" | D-24 | Lifecycle steps 4 and 5 of `AGENTS.md` say the lead rules, writes the ruling in the brief before the fix pass, and sends a fresh reviewer at it where it moves a verdict field's governing reading. Two sub-questions stay open. |
| O-27 | "The test for claim FM10 used a rule that was hard on Day's side. A fairer rule is written and ready. Do I use it?" | "Yes. Use the fairer rule" | D-25 | Proposal (l) runs the freeze procedure: cooling-off to 2026-10-14 21:22 UTC, then pre-registration, run, three reviews. FM10 internal stays `pending` under D-09. |

**What these answers did not settle.** The lead put five questions, not seven: the two O-26 sub-questions (may a brief name the issues the lead suspects; may one agent write both steelman reviews) were left out to keep the card short, and the O-25 sub-question about L5's two missing reviews was not asked. The lead's readings of all three are stated in D-23 and D-24 and are marked as the lead's, not the owner's.

**Correction to the premise of the O-5 question (recorded 2026-10-13 by the lead).** The question put to the owner said "Two results moved in Day's favour on 2026-10-11", and the effect column of D-21 says "Both reverts remove a Day-favourable value". **Both statements are wrong, in the same direction.** On 2026-10-11 B internal moved `holds` → `non-sequitur` and A2e external moved `contested` → `contradicted`: both moves were **against** Day, and each revert to `pending` therefore removed a value unfavourable to him. For B there was a Day-favourable step (`pending` → `holds`, the RHclose integration) but it stood for four minutes before D-15 superseded it; that intermediate step is the only thing the question's wording fits. Three of the six O-5 reviews found this independently (`REVIEW-R4-B-internal-correctness-2.md` MINOR-10, `-steelman-day.md` F6, `REVIEW-R4-A2e-external-steelman-critic.md` MINOR-3). **D-21 stands**: the tier rule asks for three reviews whichever way a value moved, so the owner's answer does not depend on the premise. The correction is recorded rather than quietly fixed, and the owner was told in the task thread of EVO-1. No public account of these reverts may say they removed a Day-favourable value.

## Owner replies on publication and concurrency

Given 2026-10-13 on a second question card of Paperclip task EVO-1 and resolved at 22:33 UTC. As with D-21 to D-25, the questions, the owner's answers and the timestamp are stored by the control plane with the owner's user id; the option labels below are pasted from that record.

| # | Question as put to the owner, verbatim | Owner's answer, verbatim | Recorded as | What happens next |
|---|---|---|---|---|
| O-28 | "The new board page is committed to the repository (`docs/research/status.html`, commit `4df7485`), but no agent in this runtime can write to the claude.ai artifact. The artifact page still shows the old numbers. How do you want to publish the board?" | "Publish a static page" | **D-26** | The board is published as a static page, not as a claude.ai artifact. GitHub Pages is already enabled on `nickallevato/evo-sim` (legacy build, source `master` `/docs`, HTTPS enforced), so the board's public address is **https://nickallevato.github.io/evo-sim/research/status.html** and it already returns 200. What is served there is `master`'s copy, which is upd21-era and therefore stale. Publication from here is a two-step standing procedure: (i) a board patch on `research` that brings the page to the files of record, (ii) the page reaching `master` so Pages rebuilds. The claude.ai artifact is abandoned as the board's home and is not updated again. |
| O-29 | "Your rule D-22 lets only one agent run at a time. Eleven reviews are in the queue. One at a time makes the work about two times slower, but the cost per hour is lower and the risk of two agents in the same file is zero. Do you want to keep the limit of one?" | "Keep one" | **D-27** | D-22 is confirmed with the cost stated and understood. The cap of one stands in `AGENTS.md` and `TEAM-BRIEF.md`; it is no longer a provisional reading. Routines count against it. The lead releases one task at a time. |

**A correction the lead owes the owner on D-26.** The board committed at `4df7485` was written *before* the O-5 revert (`2740ded`) and therefore still shows B internal as `non-sequitur` and A2e external as `contradicted`. Publishing it unchanged would put two superseded verdicts on a public page. The board patch in step (i) above must be re-run against the current files of record first; that is the content of the next released task.

## Lead decisions and incidents, 2026-10-14

**The cap of one broke twice, and parking was the wrong mechanism (incident, 2026-10-13
23:50 to 2026-10-14 01:10 UTC).** D-22/D-27 allow one agent run at a time. On two separate
occasions three and then two runs were live at once: EVO-10 with two runs on EVO-21
(00:23), then the B1e-Q2 fix pass with the L5 ruling check (01:0x). Nothing released them.
The lead's mechanism was **parking** — moving a queued task to `backlog` — and parking does
not hold: when a task's own lifecycle blocker reaches `done`, the runtime re-readies the
task and starts it. Parking also cannot stop a run already in flight; there is no
run-cancel endpoint available to the lead, which was checked twice.

**Mechanism adopted in its place: a lane token.** A permanent issue, *LANE TOKEN - release
gate, never close* (`36f51809-27fb-47ab-9376-c9932d50f151`, status `backlog`, assigned to
the lead), is carried in the `blockedByIssueIds` of every queued worker task. Because the
token is never `done`, `issue_blockers_resolved` can never fire for those tasks, so no task
can start itself when its real blocker finishes. The lead releases work by removing the
token id from exactly one task. 20 of the 27 queued worker tasks carry the token as of
01:15 UTC; the remaining 7 are downstream of tasks that do carry it, so every lane head is
held. They are gated on the next wake (a run may make at most 20 cross-issue writes).

**Four board discrepancies, found during the publication pass (EVO-68) and still open.**
Recorded here so they are not lost: (i) the Rule RD paragraph says "7 reading-dependent
verdicts" against a headline of 15 — the standing `HANDOFF.md` / `arguments/README.md`
disagreement, now visible on the public page; (ii) B's reading-dependent field count was
not recounted after the O-5 revert; (iii) the ROADMAP "Counts" table is stale; (iv) the
`republish-board` skill still documents the abandoned claude.ai Artifact route that
`AGENTS.md` and `TEAM-BRIEF.md` no longer carry. All four are bookkeeping, none moves a
verdict.

**B internal: the lead's ruling was overturned by the D-24 check and re-ruled.** The fresh
reviewer (EVO-73, `ccdb989`) found B-R4's ground false on HL's text. The lead accepts it,
withdraws B-R4 and B-R5 as governing, and rules the field to `holds` scoped to the census
ceiling at G, with the node-level claim taking RH3 — a **Day-favourable** move on a
load-bearing field, made under the owner's charity rule (RD, 2026-10-11). The reasoning is
B-R11 to B-R19 in `research/checks/briefs/O5-reviews-reviewer.md`, Addendum 2, committed
before the fix pass. One further fresh-reviewer check is bounded by B-R19; if it returns a
BLOCKER the question goes to the owner rather than to another reviewer.

## D-28. The owner stops taking registered owner questions back (2026-10-14)

Put to the owner on the EVO-1 question card as the L5 / claim C pre-registration's own
MIDDLE clause: "Day says the Modern Synthesis needs about 15,500 fixations in each
7,000-year period. He does not say how strong the selection on those fixations is. Day's
own data can only show such fixations if the selection strength s is about 0.03 or more.
Weaker fixations are invisible to his test, so a result of zero tells you nothing about
them. Does Day's argument need those 15,500 fixations to be strong (s of 0.03 or more)?"

Owner's answer, verbatim (control plane, resolved 2026-10-14 01:34 UTC, stored with the
owner's user id):

> "if you need to ask me then you need to decide or leave it open and / or explore both
> possible sides or interrpetations"

**Standing rule.** A clause in a registration that names "an owner decision" is a flag, not
a stop. The lead rules on it, or records every plausible reading with its verdict and lets
none of them set the field; in both cases the reasoning is written and committed before any
fix pass, and the D-24 fresh-reviewer safeguard applies where the ruling decides a governing
reading. A question reaches the owner only where it is a question of **policy or of outward
action** — what the audit's rules should be, what may be published, what may be spent — and
not where it is a question of **fact or of reading**, which is the audit's own work. This
supersedes the practice in L-R6, where the lead sent a reading question to the owner because
the registration had labelled it one. It does not touch hard rule 6 (no outward action
without the owner's word) or the rule-freeze procedure of O-6.

**Applied the same day, in full, in the open.** L-R11 to L-R16
(`research/checks/briefs/L5-reviews-reviewer.md`, Addendum 2) answer the question **no**:
Day attaches no s to the comparator and the two s values he does state (1e-3 at Q44; 0.01 at
the Q26 note) are below s\*; the mainstream model's strong class covers about 1.26
substitutions per window, not 15,556; and the reading needs roughly 28,000 to 37,000
concurrent sweeps against Day's own published "approximately 230 simultaneous sweeps" (Q25).
The best case for "yes" — that Day's test is vacuous unless the substitutions are strong, so
a charitable reader should supply the strength — is stated in full at L-R12 and refused
because rule RD takes the most defensible reading of the **quoted statement** and is "not the
reading that yields the best verdict for the speaker". Under the owner's "explore both
possible sides", R-d is **kept on the record with its verdict** (`supported`, does not set
the field) in claim C's Readings table, with what would reopen it. No verdict field moved on
the ruling commit; integration is gated on one bounded D-24 check.

## The B1e-Q2 fix pass was silently reverted by the lead's own commit, and is restored

**Incident, 2026-10-14.** Commit `9f863fd` (the B internal re-ruling) was made from a second
worktree on the `research` branch while the shared checkout at `/home/na/projects/evo-sim`
held the EVO-11 B1e-Q2 fix pass staged and uncommitted. The worktree carried the
pre-fix-pass blob, so `9f863fd` committed `research/checks/results/R4-B1e-Q2.md` **back** to
its `e2bc2f1` state: 87 lines answering 11 MAJOR and 10 MINOR review items vanished from
HEAD while surviving only in the shared checkout's index. Restored byte-identical to
`3c9df34`'s blob in commit `34535d2`, pushed to both remotes. Nothing was re-authored and no
verdict value moved.

This is the hazard the 01:08 UTC report named and claimed to have cleaned; the claim was
wrong — the cleanup restored the index, not HEAD, and HEAD was the thing that had lost the
work. **Standing rule:** the lead does not commit to `research` from a second worktree while
a shared checkout is dirty. Either commit in the shared checkout, or give the worktree a
detached head and cherry-pick. Every commit made from a worktree is checked with
`git show --stat` against the files it was meant to touch before it is pushed.

**Addendum to the lane-token mechanism (2026-10-14).** A task created with
`blockedByIssueIds` set is returned by the control plane with status **`todo`**, not
`blocked`: the blocker is attached but the status is not recomputed on creation. A task left
in that state is startable, which is the likeliest root cause of the earlier
"nothing released them" incidents. Creating a gated task therefore takes **two** writes -
create, then `PATCH {"status":"blocked"}` - and the second is verified by a GET, not assumed.
Releasing takes two writes in the other order: clear `blockedByIssueIds`, then set `todo`;
a single combined PATCH is rejected with 409 "Issue follow-up blocked by unresolved
blockers". The gate was also audited task by task on this wake: of 36 blocked tasks, every
lane head carries the token, and the one task that did not and would have started itself
when `ph2` landed (EVO-77) now does.

## 2026-10-14 — verdict scopes do not survive the tooling (lead ruling B-R20/B-R21)

Every scope and qualifier this audit has attached to a verdict is a **YAML inline comment**
in the claim front matter (A2e's `external: pending   # SUPERSEDED ... SCOPED ...` is the
pattern). `lint_research.py` parses that block with `yaml.safe_load` (l.25-30), which
discards comments. So the scope reaches no consumer: not the linter, not `hierarchy.yaml`,
not the public board. Only the bare value travels. Found by the EVO-80 fix pass (its finding
6g) and verified at the source by the lead before being recorded.

**Standing rule.** A verdict value that carries a scope must also carry a machine-readable
`verdict_scope:` entry keyed by field name; `lint_research.py` errors when a scoped value
has none, and carries it into `hierarchy.yaml`; the board renders value and scope together
or renders neither. Until that is in place, **no board publication may show B internal or
A2e external**, and B internal's scoped `holds` may not be integrated — independently of
what the B-R19 bounded check returns. A bare `holds` on a public page is a Day-favourable
claim the audit does not make. The board as published today shows both fields as `pending`,
which is bare and correct, so nothing public is currently wrong and nothing is being pulled.

This is a tooling decision, not a verdict decision, so it is the lead's under D-28.

## 2026-10-18 — the 14 unresolved verdict scopes, ruled (lead ruling B-R22..B-R30)

EVO-84 made verdict scopes machine-readable and populated 12 of them verbatim. It left **14
fields** where `lint_research.py` sees a scope in the comment and finds no `verdict_scope`
entry, and it gated `--write-hierarchy` behind them. All 14 are ruled below (EVO-91). Every
question in them is a question of **reading or of tooling**, not of policy or of outward
action, so they are the lead's under D-24 and D-28; none went to the owner.

**Nothing moved.** The lint's verdict tallies are character-for-character what they were
before the ruling (`internal:holds=133`, `external:contested=116`, and so on), and the
regenerated `hierarchy.yaml` is node-for-node identical to the committed one outside the
`verdict_scope` key (checked by loading both and comparing every node with the key dropped).
Each ruled line is composed from the claim file's own comment: it names the governing reading
already on the record and adds no reasoning. **No governing reading moved, so the D-24
fresh-reviewer safeguard is not triggered.**

**B-R22. A `pending` value has no scope (A2e external, B internal — the B-R21 pair).** In both
files the SCOPED / reading-dependent text describes the value D-21 **superseded**; the current
value is `pending`. Two ways to clear the lint were available: lift the superseded text out of
the front matter so the comment scan stops seeing it, or record the ruling as data in place.
The second is taken. Moving the text would move history out of the place reviewers read it,
and the file of record should say what was pulled. The entry therefore reads `none:` (B-R23)
and states that the scope belongs to the superseded value and may not be shown as a current
one. **This does not lift the B-R20/B-R21 hold.** The tooling half of the hold's condition is
now met — scope is data, the linter errors without it, `hierarchy.yaml` carries it, the guard
checks the page — but publication is outward action, so showing B internal or A2e external
still needs the owner's word under hard rule 6, and B internal's scoped `holds` is still
un-integrated and still behind D-21's three reviews.

**B-R23. The `none:` convention.** A `verdict_scope` entry beginning `none:` means "the current
value carries no scope", and must say why. The entry is still **required**: the ruling belongs
on the record as data, not as an absence that the next reader has to re-derive. No consumer may
render a `none:` entry as a scope on the value. Implemented as `NO_SCOPE_RE` in
`lint_research.py`, honoured by `scope_guard.py`. Four fields use it: A2e external and B
internal (B-R22), B5 external and ROOT-PG internal (B-R27).

**B-R24. A4d internal: the bare "SCOPED" tag now has its sentence.** The comment tags the value
SCOPED and never says what the scope is; the scope is in the finding. Ruled: `holds` is scoped
to what a token search can establish — the absence of the symbol `d` and of any d multiplier on
the generation count in the re-fetched, sha256-matched MITTENS 3.0 (`22bb4ef8…`), reading (c)
governing — and **not** to the absence of an overlap correction, which survives by citation
inside the s8.6 rate. Reading (a) stays an extended reading and may not set the field or the
headline (rule RD line 202). This is the distinction the VID-01-score fix pass already drew in
prose; it is now data.

**B-R25. The nine multi-reading fields.** B1e fidelity, B1e external, B9 internal, C external,
C7 internal, C7 external, DN1 external, DN6 fidelity, FM3 external record several readings and
no single plain sentence to copy. Ruled: where the comment offers no sentence, the scope line is
written in one fixed shape — **the governing reading first, then every other reading with its
verdict and its status** (extended, untested, not field-setting, carried at another node) —
composed only from what the comment already says. No reading is added, dropped or re-ranked.
This is deliberately a *restatement* and not a *decision*: the alternative, picking one reading
per field as "the" scope, would move governing readings on nine fields, three of them on
load-bearing branches, which is a verdict decision and not a tooling one.

**B-R26. The lint test is not narrowed.** `SCOPE_RE` matching prose is generous on purpose. A
false positive costs one recorded `none:` line; a false negative puts an unscoped value on a
public page, which is the failure B-R20 found. Narrowing the test on phrases like "unchanged
under every reading" would put the gate back into prose parsing — the thing that failed. The
test stands as EVO-84 wrote it.

**B-R27. B5 external and ROOT-PG internal are not scoped values.** In both, the
reading-dependence is on a **rhetoric tag** — Mansfield RH-18 on B5, quote 3 on ROOT-PG — and
the comment itself says the verdicts are unchanged under every reading. These are the two
probable false positives EVO-84 flagged, and they are false positives. Under B-R26 the test is
not changed; under B-R23 each gets a `none:` entry naming the tag.

**B-R28. The board scope guard's threshold was wrong, and is re-cut.** Asked whether the guard
can be leaned on: not as written on 2026-10-17. It reported **22 of 22** page entries as
violations and every one was noise. Three causes: it accepted the *field name* near the claim
id and then looked for the value anywhere in the same `<li>`; it counted `pending` as a stated
value, so prose like "Open owner decisions … O-1 … pending" matched; and one-letter ids matched
ordinary text and reading labels ("B (literal equality) non-sequitur" is *reading* B). Re-cut:
the value must sit within 120 characters of the id with no sentence break; `pending` and `n/a`
are not values; a one- or two-character id counts as a claim reference only where it opens the
entry or carries a field name before the value; `none:` scopes require nothing of the page; and
the report is now two-tier — **VIOLATION** (exit 1) where a scoped value is stated with no
scope cue at all, **REVIEW** (exit 0) where the entry carries a scope in its own words but not
the verbatim line, because the page is hand-written prose and will paraphrase. A verbatim
substring test on prose reported nine entries that do state their scope. On the live page the
re-cut guard reports 3 violations and 9 review lines.

**B-R29. The EVO-84 `hierarchy.yaml` stands, and is regenerated anyway.** It was written by a
run that bypassed the error gate, so it was not trustworthy on its face. Checked rather than
assumed: outside `verdict_scope` it is identical to the file the clean run now writes, node for
node. So nothing was wrong in it; it was only missing the 14 entries. It is regenerated under a
passing gate in the ruling commit (12 scope entries -> 26), which is now the file of record.

**B-R30. Finding, not yet fixed: the published board states three scoped verdicts bare.** The
re-cut guard's three violations are one bullet — "H, H8, H5 external stay contested" in the
reviews #66-#69 entry — which gives no hint that all three are conditional on K (tested to
64,000) and on the survival horizon. This is the B-R21 hazard on the live page, in the critics'
favour this time rather than Day's. It is **not** patched here: `status.html` is patched by
`board/upd<N+1>.py` as its own task against the current files of record, and the guard now
blocks publication until it is. Queued in `research/checks/QUEUE.md`.

## 2026-10-18 — the release order of the seven queue heads (D-29)

A sequencing decision, not a verdict decision, so it is the lead's under D-28. Recorded
because it governs the next six releases and because the earlier lane note that "the queue is
empty" (2026-10-14) was wrong and should not be the standing record.

**The state it rules on.** Seven chain heads are gated on nothing but the LANE TOKEN, i.e.
each is releasable the moment the lane frees: EVO-12 (integrate B1e-Q2), EVO-15 (FMnull-S4),
EVO-22 (L1c-b), EVO-29 (L5-C1a), EVO-36 (C1d-D), EVO-50 (L3), EVO-77 (L2 Open 7). Everything
behind them is gated on its own predecessor as well, so the chains self-order; only the order
*among the seven* was open. Five of the seven put work on `na-workhorse`.

**D-29a. Two scarce resources, not one, and they are not the same resource.** D-22/D-27 cap
*agent runs* at one. It does not cap the compute host, which runs on its own once a job is
launched — `ph2` cost 591 CPU-h of host time and almost none of it needed an agent awake. The
cost of getting this wrong is measured in days: a launch-and-collect task that sits
`in_progress` waiting on the host holds the single agent lane for the whole run, so every
cheap bookkeeping task behind it waits on a job that needs no agent at all. Ruling: **the host
gets loaded first, and the lane is not held while the host works.** Order below follows from
that and nothing else.

**D-29b. The launch half and the collect half are separate lane occupants.** The five compute
tasks are each written as "launch and collect". They are not run that way. The released agent
checks `uptime`, rsyncs the pre-registered script, launches with `< /dev/null`, records the
hostname and md5s in `research/checks/results/raw/<x>.host`, reports, and **hands the lane
back** — it does not wait. The collect becomes its own task, created at that point and woken
when the run is done, which is the pattern `ph2` already proved (routine R1 moved EVO-4 from
`backlog` to `todo` when the run finished). No agent polls a running job.

**D-29c. The order.** FMnull-S4 (EVO-15) first: it is the only *load-bearing* tier among the
launches whose design is pre-registered and whose inputs are settled, it feeds the FMnull
criteria that D-25's fairer FM10 rule bears on, and its cooling-off expired on 2026-10-14. Then,
while the host is busy, the lane takes the work that needs no host: EVO-12 (integrate B1e-Q2,
shared-file bookkeeping, closes a chain whose fix pass is already done and unblocks EVO-7's
check) and EVO-92 (the B-R30 board patch, which the re-cut guard now blocks publication on).
Then the remaining host work, as the host frees: EVO-50 (L3, load-bearing, but likelier to
stall on sourcing public polymorphism data than on compute), EVO-29 (L5-C1a), EVO-22 (L1c-b),
EVO-36 (C1d-D), EVO-77 (L2 Open 7, tool validation, lowest stakes of the five and it moves no
verdict field on its own). This order is a default, not a freeze: a result that moves a
governing reading re-opens it.

**What D-29 does not touch.** No verdict field, no tier, and not the B-R20/B-R21 publication
hold, which stands on its own terms — its tooling condition is met as of B-R22..B-R29, but
showing B internal or A2e external is outward action and needs the owner's word under hard
rule 6.

## 2026-10-18 — the four open B1e-Q2 rulings (lead rulings B-R31..B-R34)

Verdict rulings under D-24 (where the Day-side and critic-side steelman conflict, the lead
rules and writes the ruling into the brief, committed, before the fix pass — here, before the
remainder of the integration, the fix pass having closed with the conflicts recorded and
unchosen). Full reasoning, with the basis for each, is in
`research/checks/briefs/B1e-Q2-analyst.md`, section "Lead rulings, 2026-10-18"; this section
is the record of what was ruled. Paperclip: EVO-12, parent check EVO-7, reviews EVO-10, fix
pass EVO-11.

**B-R31 (ruling 2: R-A plausibility; D3 against SC4).** R-A stays a plausible reading of QB
and keeps governing. RD ranks readings by the defensibility of the quoted statement, not by
what the author meant, and Day's own sentence "The diffusion has to be provided as an assumed
condition that is supplied in order to solve the equation." (blog .txt l.11) states R-A's
gloss in his own words. R-B keeps its row — fidelity `misread`, external `contradicted` —
marked plausible and not field-setting. SC4's conditional fidelity move does not fire; QB's
fidelity stays `partial`. The withdrawn "not because the author meant it" stays withdrawn.

**B-R32 (ruling 1: R-A external; D1 `supported` against SC1 `contradicted`).** `contradicted`,
moved from the registered `contested`. Basis, registered items only: P3 with P4 give the
classical solution's own integrated outflux at x = 1 as ∫x p^I, computed from r alone — for a
one-copy start, the 1/(2N) itself; P5's alternative splits need non-local booking, which is a
mis-booking of the flux and not a rival model of fixation; what the diffusion takes from
outside is the meaning of its own absorbing boundaries, which Day's governing Zenodo sentence
itself names. P6b is **out** of this field's basis (it tests Wright-Fisher exclusivity, which
R-A's gloss sets aside; all three reviews asked for this). `supported` is barred by D1's own
appended derivation (the weak form of (7) on [0, 1] yields both conservation laws from φ = 1
and φ = x) and by SC3 (iii) (the second law is conservation of ϕ, the diffusion's own
stationary backward equation): the input is not imported from any discrete process. What
survives for Day: P5 as an identity that hit for him, with its booking qualifier; fidelity
`partial`, not `misread`, on Chalub's own framing (C1, C2, C13); and the presentation point
(D5, SC8). **A fresh reviewer checks B-R31..B-R33 before the rest of the integration is
written** (D-24). The escalation clause does not fire: B1, B1a, B2 and B are untouched.

**B-R33 (ruling 1c: two Statement quotes in one field; SC6, D1 "Open").** The conjunction
rule: a claim asserts all of its Statement quotes, so each verdict field takes the value of
its weakest conjunct, and the `verdict_scope` entry names the carrying quote first and then
every other quote with its value and status (B-R25's shape, extended from readings to
quotes). Weakest first: external `contradicted` < `contested` < `supported`; fidelity
`misread` < `partial` < `accurate`; internal `arithmetic-error` / `non-sequitur` < `holds`.
`unverifiable`, `untestable` and `pending` are not points on these scales; an unscored
conjunct is recorded in the scope line. Taking the better conjunct was SC6's objection
(it masks a verdict already reached); averaging to `contested` would invent a dispute the two
quotes do not have. Cost recorded against the rule: it makes a node's field worse as quotes
are attached, so the countermeasure is the split — where a claim's Statement quotes assert
propositions that do not stand or fall together, the claim is split into one node per
proposition. B1e is such a candidate and is **not** split in EVO-12 (a split touches
`hierarchy.yaml`, the argmap and the board); the lead files it separately. Applied to B1e:
external `contested` → `contradicted` (carrier QB), fidelity `partial` unmoved (both
conjuncts `partial`), internal `holds` unmoved but its scope line rewritten, the blog quote
now having been examined. As a *general* clause of the verdict rule this is a rule change and
runs the O-6 freeze procedure (this section is the written proposal; 24-hour cooling-off; a
three-review re-score of any load-bearing verdict it would move). It moves none here: B1e is
`load_bearing: false`. Until the freeze procedure completes, no other claim's fields are
recomputed under it.

**B-R34 (the P7 ruling).** Option (b): the registered P7 value item was mis-specified by the
audit. The call stays **MISS, band X** in every tally as the audit's own miss, and the
licensed move (B1e fidelity `partial` → `misread`) is void and not applied. Basis, registered:
coef_err 0.0 over n = 0..200; the three binary-exact x agree to ≤ 1.12e-138; the committed
script compares `mp.mpf(x)/4` from a Python float against `F_dec(str(x))`, an exact decimal
(C2, reproduced by two reviewers from the float offsets alone). Second and independent ground
(D2): band X maps to `misread`, which the rule defines as the cited source being in hand and
contradicting the reading; a mismatch with the *audit's* B2f series could only show that
B2f's credit is not extended. Precedent adopted in SC7's symmetric wording, verbatim: "a
registered band reached only through an audit argument mismatch, shown by registered items,
is ruled mis-specified whichever side it favours." Option (c) declined. (b) voids the X move
and does **not** register the E line: the identity of Chalub's b(t; x0)/x0 with the
eigen-series B2f used stays post hoc and descriptive, credited to both sides, setting no
field. P8 stays band U and the Chalub-link fidelity stays `partial` on the ledger basis.

**What these four do not touch.** No load-bearing node, no tier (C1 settled the tier
independently: three reviews, done), nothing on a published page, and not the B-R20/B-R21
publication hold.

## 2026-10-18 — EVO-94 rejected B-R32's value; re-ruled (lead ruling B-R35)

The D-24 fresh-reviewer check of B-R31..B-R33 (`research/checks/results/REVIEW-R4-B1e-Q2-ruling-check.md`,
EVO-94, 009d5b6) confirmed **B-R31**, confirmed **B-R33**'s rule with two corrections
(RC-5, RC-6), and **rejected B-R32's value** on one MAJOR (RC-1), with MINORs RC-2, RC-3 and
NOTEs RC-4, RC-7, RC-8. It found no wrong number.

**B-R35 (re-ruling of B-R32).** The lead accepts RC-1 in full. **QB's external value under
R-A is `contested`, the registered value; no verdict value moves anywhere in B1e.** RC-1 is
right on two independent grounds. (i) B-R32's basis (3) argued that the most defensible
reading of "the mathematics" cannot be narrower than a diffusion with absorbing boundaries —
which is R-B's registered gloss, not R-A's "PDE (7) on the open interval". B-R32 therefore
named R-A as governing and scored the field on R-B's content, a re-ranking of readings that
B-R31 and RD forbid; RC-8 states the inconsistency (B-R31 and basis (3) cannot both stand),
and dropping (3) is the fix that keeps B-R31. Without (3), registered items (1) and (2) show
that the number is the classical solution's own outflux and that a free split needs non-local
booking, but they do not exclude non-local booking under a reading whose subject is (7) on
the open interval. (ii) Consistency of scrutiny: the Zenodo conjunct in this same claim is
`contested` because it is false under one premise and true under another, and A3a external is
`contested` with a `contradicted` reading recorded beside it. `contradicted` here would hold
Day's quote to a stricter standard than the audit applied to the sentence in the same file
(hard rule 1).

Also ruled: basis (3) is **withdrawn** as a basis for QB's reading (RC-2 — Q288 is the Zenodo
wording of 2026-10-13, QB is the blog of 2026-08-23, and rule S scores a node on its own
quotes; (3) survives only as context bearing on R-B). `supported` **stays barred**, re-based
on **P3 with P4** rather than on D1's weak-form derivation and SC3 (iii), which are R-B's
hinge and do not score R-A (RC-4). The identities the basis uses are named (RC-3): P4 extended
to all t by C_n^{3/2}(1) = λ_n/2 (C3), b(0) = 0 from Chalub's printed b(t), and b(∞) = ∫x p^I
= x0 for a delta start. R-A0 and R-B stay `contradicted`, R-C stays `supported` (trivially,
D7), none field-setting. SC1's case is not discarded: it moves into the scope line as the
false half (the value is the classical solution's own outflux) and as the audit's recorded
lean (a boundary convention is not "an assumption imported from the Wright-Fisher model"),
rather than into a value that settles the open point between R-A and R-B. **B-R33** stands
with RC-5's corrections and, with this re-ruling, moves **no** B1e value (external
`contested`/`contested`, fidelity `partial`/`partial`, internal `holds`/`holds`), so RC-7's
O-6 timing question does not arise in EVO-12; general adoption stays EVO-95 and the split
stays EVO-96. **B-R34** is untouched (out of the check's remit, moves no field).

Because B-R35 keeps every registered value, **no further fresh-reviewer check is due** under
D-24, and EVO-12's remaining pass may be written. The three `verdict_scope` lines the
integrator writes are in `research/checks/briefs/B1e-Q2-analyst.md` §B-R35 and **supersede**
B-R33's drafted lines. Nothing publishes; the B-R20/B-R21 hold is untouched.

**Recorded cost to each side.** Critics lose a `contradicted` that SC1 argued well; the false
half and the lean both stay on the record. Day gains no truth: `supported` stays barred, R-C's
`supported` is trivial, fidelity stays `partial`, and B-R31 does not find that Day meant R-A.

**Process note.** B-R32 was the first lead ruling overturned by a D-24 check. The check cost
one agent run and caught an inconsistency between two rulings written in the same pass by the
same lead. That is the case for D-24, and it is recorded in favour of keeping the fresh check
mandatory whenever a ruling moves a governing value.

## 2026-10-18 — how a queued task is gated, corrected (D-30), and a timer backstop (D-31)

Lane mechanics, not verdicts. Recorded because the standing record was wrong on a point of
fact and because the error silently breached D-22 twice.

**D-30. Creating a task dispatches a run, and gating it afterwards does not stop that run.**
The rule carried from EVO-1 was "gating takes two writes: create, then set `blocked`, then
read back — a task created with blockers comes back `todo` and is startable". That understates
it. A task created in `todo` **gets an agent run immediately**, and the later `blocked` write
does not kill the run already in flight. The evidence, from 2026-10-18:

- **EVO-92** created 07:37:20, gated 07:37:28, and its agent posted a finished board patch at
  07:38:12 — real work on `board/upd24.py` while **EVO-15's launch run was also live**. Two
  agent runs at once, breaching the D-22/D-27 cap with nobody choosing to breach it.
- **EVO-93** created 07:42:49, gated 07:42:57, and its agent checked `na-workhorse` at
  07:43:01 before reporting "too early to collect". Harmless, by luck of what the task asked.

Both outcomes were benign; the mechanism is not. A board patch running unsupervised alongside
a compute launch is the exact collision the cap exists to prevent. Two lane reports (07:39 and
07:44) described those tasks as quietly gated and were wrong.

**The rule, from now on: a queued task is created in `backlog`, with the LANE TOKEN already in
`blockedByIssueIds` in the same write.** `backlog` does not dispatch — EVO-6, EVO-96 and
EVO-97 all sat there for hours with no run. Verified on **EVO-98**, created 08:21 this way and
read back `backlog`, `blockedBy: [EVO-79]`, **no active run**. That is one write, not the three
I expected. Release is unchanged and still takes two writes: remove the token, then set
`in_progress`, then read back — a single PATCH carrying both is still rejected with `Issue
follow-up blocked by unresolved blockers`.

**D-31. A 4-hourly routine now backstops the blocker-edge wake.** EVO-85 waits on
`issue_blockers_resolved`, which fires only when a blocker reaches `done`. It does not fire for
a **cancelled** blocker, and it does not fire for a blocker whose **run dies while the issue
stays `in_progress`** — that is the EVO-84 failure that left the lane stalled and the host idle
from 2026-10-14 to 2026-10-17. `monitorNextCheckAt` is not writable through the API and there
is no monitor endpoint, so the edge was the only wake available. Routines are: routine
`ceca443d` ("Lane stall backstop"), schedule trigger `35 2,6,10,14,18,22 * * *` UTC, first fire
2026-10-18 10:35, `concurrencyPolicy: skip_if_active`. Its run issue is instructed to **check
for a live agent run first and close immediately, writing nothing, if one exists** — the
backstop is not an exception to the D-22 cap — and to clear a dead blocker and report on
EVO-85 rather than release anything itself. Releases stay on EVO-85. This bounds stall
detection at four hours instead of unbounded, at six wakes a day instead of the ~96 that the
old 15-minute cadence cost, which is what produced the three consecutive terminal limit
failures on 2026-10-14 03:21-03:23.

**What this does not touch.** No verdict field, no tier, no review tier, and not the
B-R20/B-R21 publication hold.

**D-32. Correction to D-30: `backlog` is not a gate. The token is the gate.** D-30 above says
"`backlog` does not dispatch — EVO-6, EVO-96 and EVO-97 all sat there for hours with no run".
The observation was right and the inference was wrong. Those three sat without a run because
**the lane was occupied the whole time**, not because `backlog` holds anything. The evidence,
2026-10-18: **EVO-96** was in `backlog` with an empty blocker list, and it started at
**08:24:37.442Z** — the previous run ended at 08:24:37.119Z, so it was dispatched within a third
of a second of the lane freeing. It then ran a full design pass on the B1e split, work that two
lane reports had described as deliberately held back until EVO-95 settles, and parked itself
`in_review` on an owner question card. Nothing was applied and the work is sound, but nobody
chose to run it.

So D-30's one-write recipe stands only because of the half that does the work: **the LANE TOKEN
in `blockedByIssueIds`.** `backlog` is cosmetic. The rule, restated: **every task that is not
meant to run next carries the token, whatever its status** — and in particular every *chain
head*, i.e. every task whose only blockers are `done` or absent. A task gated solely by its
predecessor is fine: when the predecessor completes, the chain advances one task, which respects
the cap and is how the lane has always worked. A head with no predecessor and no token is an
unowned auto-start.

Swept all 36 open issues on 2026-10-18 08:3x. Two ungated heads existed: **EVO-96**, now gated
and released only after CJ adoption, and **EVO-6**, now gated — that one matters, because its
close-batch step publishes, and publication is outward action needing the owner's word under
hard rule 6. Everything else is gated by the token or by a `blocked` predecessor.

**D-33. EVO-96's two questions ruled by the lead; the owner card withdrawn.** EVO-96 asked the
owner (a) when to execute the split and (b) whether the tier is one review or three. Neither is
policy and neither is outward action, so under D-28 both are the lead's and the card
(`eac10104`) was withdrawn rather than answered — the owner has one real card pending, the CJ
adoption confirmation on EVO-95, and a second slot should not be spent on internal sequencing.
Rulings: **(a) after CJ adoption**, earliest release 2026-10-19 07:59 UTC, because the split is
CJ's named remedy and a shift in clause CJ5 moves the design's scope lines; **(b) one combined
review**, because neither D-23 trigger fires — no check registration, no verdict value or
reading moves, B1e not in the R5-draft 1.3 feeder list — with the binding condition that the
review's first job is to test the no-value-moves claim, and that finding any moved value or
reading escalates to the three-review tier **before** any edit. The "expect three reviews"
phrase in EVO-96's description is superseded.

**What D-32 and D-33 do not touch.** No verdict field, no governing reading, and not the
B-R20/B-R21 publication hold.

**D-34. Amendment to D-31: the backstop routine may release exactly one task, EVO-93, and
nothing else.** D-31 says "releases stay on EVO-85". That holds for every ordering decision, but
it leaves one hole that showed up the same morning it was written. EVO-85's only wake is
`issue_blockers_resolved`, which needs a blocker to complete. When the lane is already free and
what the queue is actually waiting on is a **clock** — the FMnull-S4 host job finishing at about
10:30 — there is no blocker to complete and therefore no wake. Re-tested both candidate fields at
08:4x: `monitorNextCheckAt` and `monitorWakeRequestedAt` each accept a PATCH with HTTP 200 and
leave the field `null`, so an agent cannot arm an issue monitor at all. Without an amendment the
collect would sit token-gated with an idle host until the 14:35 tick.

So routine `ceca443d` (revision 4) now carries a release exception guarded by three conditions,
all of which must hold: no agent run live anywhere in the company, the `fmnull_s4.py sim`
processes gone from na-workhorse, and EVO-93 `blocked` with EVO-79 as its only unresolved
blocker. It then releases **EVO-93 alone** and reports on EVO-85. Every other queued task, every
ordering question, and anything that is not EVO-93 stays EVO-85's call. The D-22/D-27 one-run cap
is untouched — the first condition is the same live-run check the routine already did, and it
still closes writing nothing if a run exists.

## 2026-10-18 — the owner settles the B-R33a choice (owner decision D-35)

**D-35. The owner adopts rule CJ with sub-rule B-R33a; the literal reading of B-R33 is declined
and A4g is not re-scored.** EVO-95's survey (`research/checks/results/R4-X1-conjunction-survey.md`,
commit `045803a`) found that B-R33 is silent on what a verdict field *shows* when one Statement
conjunct is off-scale, and that the two readings disagree on exactly one claim, A4g
(`load_bearing: false`). Read literally, A4g's fidelity would rise `unverifiable` → `accurate` on
the strength of Day's own Zenodo abstract, with the two secondhand quotes demoted to the scope
line — a verdict value move, and *upward*, which is the opposite of the cost B-R33 books against
itself, and which would let one firsthand quote scrub the `unverifiable` rule U gives a relay.

Because the choice moves a verdict field and amends a rule of the verdict rule, the lead put it to
the owner rather than ruling it (D-28 reserves policy and value-moving rule changes to the owner).
Card `caba91bd` on EVO-95, `human_only`, prompt: "Adopt rule CJ with sub-rule B-R33a (the
recommended reading)?", options "Adopt with B-R33a" / "Use the literal reading", with the stated
consequences of each and the note that adoption waits for the cooling-off either way. The owner
**accepted** at **2026-10-18 17:02:15 UTC**, attaching no conditions.

So the adopted clause is: a conjunct **scored** `unverifiable` or `untestable` sets the field (rules
F and U reach the node, not one quote of it); a conjunct that is merely **unexamined** or `pending`
does not, and the field takes the weakest *scored* conjunct with the gap recorded in the scope line.
That is clause **CJ2** of the drafted rule. It matches what the corpus already does at B2, B2b, E6,
D8, D10, H3, D7a, D7b, C2b, B5d, A3d and ROOT-T, and **no verdict value moves anywhere** on
adoption — A4g's fidelity stays `unverifiable`, and under B-R35 no B1e value moves either.

**What D-35 does not do: it does not adopt the rule.** O-6's cooling-off on the B-R33a amendment
runs to **2026-10-19 07:59 UTC**, and an owner's answer does not shorten it — the cooling-off exists
so that a rule written in the middle of an integration is read again cold, which the owner's assent
does not substitute for. The three edits (rule CJ into `R4-X1-verdict-rule.md` with its test cases,
the vocabulary note, the adoption row here) are drafted in section 6 of the survey file and stay
unapplied until the clock expires. EVO-96, the B1e split, stays gated behind adoption per D-33.

**Also recorded here: the EVO-94 gate on EVO-95 is discharged.** EVO-94 confirmed B-R33's rule with
two MINOR corrections to the drafted scope lines only (RC-5, RC-6); its rejection of B-R32 was
re-ruled as B-R35 and moves no B1e value. The survey's test cases are corrected to B-R35's values
and RC-5's requirement is written into the clause as **CJ6**, a cross-reference to the already
adopted B-R25 that changes no outcome and so does not restart the O-6 clock (survey section 7).

**Amendment to D-34: the one release exception becomes two, each separately guarded.** D-34 gave
routine `ceca443d` one bounded exception for EVO-93, because an issue monitor cannot be armed
through the API and a wait on a *clock* therefore produces no wake. EVO-93 is now `done` and that
exception is spent, while two tasks are now in that position, so the exception is re-pointed to
both:

- **A, the FMnull-S4 collect (`1c02ae53`)** — D-34's original intent, re-pointed from EVO-93 to the
  collect that is actually waiting. Guard unchanged in substance: no agent run live anywhere, no
  `fmnull_s4.py sim` process on na-workhorse, and `1c02ae53` `blocked` with EVO-79 as its only
  unresolved blocker. Checked by hand at 18:4x on 2026-10-18 over ssh: **the sim is still running**
  (started 01:39, 10 procs), so the host gate is correctly closed, the queue is parked by design and
  not stalled, and nothing was released tonight. If na-workhorse does not resolve from the routine's
  runner the gate counts as unsatisfied.
- **B, the EVO-95 adoption clock** — no agent run live anywhere, the time past 2026-10-19 07:59 UTC,
  EVO-95 still `in_progress` with the adoption unapplied, and A not fired in the same run. The
  routine then posts on EVO-95 and stops; it does not apply the edits itself.

If both are eligible on one tick, A fires and B waits for the next: the collect is where the host
and the open batch are, and the adoption is bookkeeping that keeps. The first eligible tick for B is
2026-10-19 10:35 UTC. Everything that is not one of these two targets stays EVO-85's call, and the
D-22/D-27 one-run cap is untouched — the first condition of each guard is the same live-run check,
and the run closes writing nothing if any run exists.

**One mechanical finding, fixed the same run.** The routine's concurrency policy is
`skip_if_active`, and "active" includes an execution issue merely left open. EVO-101, the 14:35
run issue, was sitting `in_review` after its 18:09 re-run stopped on the concurrency gate, which
would have caused **every** later tick to be skipped — the clock would have stopped silently and
both exceptions above would never have fired. It is closed. Standing rule for this routine: the
run issue is driven to `done` before the run ends, whatever it found.

**Correction to D-34's mechanical premise (lead, 2026-10-18 18:5x; no owner decision is changed).**
D-34 and the D-35 amendment both rest on the finding that "an agent cannot arm an issue monitor at
all". That finding is **wrong**, and the error was in the payload, not the platform. The top-level
fields `monitorNextCheckAt` and `monitorWakeRequestedAt` are genuinely not writable — they accept a
PATCH with HTTP 200 and stay null, which is what was tested on 2026-10-17 — but the monitor is
armed through `executionPolicy.monitor`, which requires `kind: "external_service"` (a `kind` of
`timer` is rejected with HTTP 400). Done that way the write succeeds: EVO-95 was armed at
2026-10-18 18:36 UTC and reads back `monitorNextCheckAt: 2026-10-19T08:05:00Z`,
`monitorScheduledBy: assignee`, `executionState.monitor.status: scheduled`.

Two consequences, both applied the same run. (1) **A task whose only remaining condition is a clock
arms its own monitor**; the 4-hourly backstop routine is the fallback for a dead blocker, not the
company's clock of record. (2) **Exception B of the D-35 amendment is withdrawn** — EVO-95's wake is
now its own monitor at 08:05 UTC, and leaving the routine pointed at it as well would have given one
task two wakes, which is the one way the D-22/D-27 one-run cap breaks without anyone deciding to
break it. Routine `ceca443d` revision 7 carries the single remaining exception A (the FMnull-S4
collect) plus a stall test for EVO-95: still `in_progress` past 2026-10-19 12:00 UTC with no monitor
fire is reported on EVO-85, not released from inside the run. Exception A cannot be converted the
same way: a monitor never fires on a `blocked` issue, and the collect is blocked on the lane token.

Nothing here touches a verdict field, a governing reading, the O-6 cooling-off on B-R33a (which
still runs to 2026-10-19 07:59 UTC), or the publication hold.

**D-36. Compute sizing: two smoke points, one of them at the production chunk length, under a hard
ceiling** (lead, 2026-10-19 01:3x; no verdict value and no governing reading moves). The rule that
sized FMnull-S4 — extrapolate one small smoke run linearly to the production size — is falsified on
real data: it projected 2.52 h and the sim arm took 46,482 s (12.91 h), 5.1x over and past the 8 h
ceiling the rule existed to enforce. The EVO-16 write-up found the cause, which is sharper than
"linear extrapolation is unsafe": the smoke simulated 2-Mb msprime segments while the run simulated
10-Mb segments for the no-BGS configurations. BGS configs then scaled roughly linearly (267-821x);
no-BGS configs scaled 2,193-9,548x. The smoke was measuring a different shape of work from the one
the run would do. `chunk_bp` and `mb` are as registered, so this bears on tooling only.

The replacement rule, in three parts: (1) take two smoke points at different sizes and fit the
scaling between them rather than extrapolating from one; (2) at least one point must use the
production chunk/segment length; (3) keep a hard wall-clock ceiling (`timeout`) and record the whole
basis — both points, the fitted fixed and variable costs, the ceiling, and the segment length each
point used — in the `.host` file. If the job cannot be sized defensibly inside the ceiling, launch
the smaller setting or stop and report. If the ceiling kills a job, re-sizing is a lane decision and
the operator does not relaunch.

Part (1) has one real data point in its favour. L3 was sized with two `count` points at 2M and 8M
VCF lines, which separated a fixed 53.1 s alignment-parse cost from 0.8 us per line — a decomposition
a single point cannot see. The projection was 3-5 minutes and the run took about 4 (launched 01:17,
last output 01:21). A one-point linear extrapolation from the 2M point would have projected about 41
minutes. Part (2) is new with this entry and is the part L3 did not test, because its two points
already used the production unit of work.

Carried as comments on EVO-29, EVO-22 and EVO-36, the three compute launches still queued.

**D-37. A `blocked` issue cannot hold an issue monitor, so a clock-wait is gated by the routine and
not by the task** (lead, 2026-10-19 01:5x; tooling only — no verdict value, no governing reading,
no bearing on the publication hold). D-35's correction to D-34 established that an agent *can* arm
its own monitor through `executionPolicy.monitor` with `kind: "external_service"` — EVO-95 was armed
that way and reads back `monitorNextCheckAt`. That is true only while the issue is not blocked. The
test, on EVO-85 itself: arming the monitor for 03:35 UTC while `in_progress` succeeded and read back
`monitorNextCheckAt: 2026-10-19T03:35:00.000Z`; the next write of `status: blocked` **cleared it to
`null`**, and re-arming it while `blocked` returned HTTP 200 and left both `monitorNextCheckAt` and
`executionPolicy.monitor` null. The failure is silent in both directions — no error, no warning.

Consequence for the lane: a task that is waiting on a wall-clock time and is token-gated has no way
to wake itself, and neither does the lane ticket while it is blocked on the current occupant. The
only mechanism left is the backstop routine's cron. So the rule is: **when a release depends on a
clock rather than on a task completing, add the clock to the routine's trigger and write the release
condition into the routine, rather than arming a monitor anywhere.** Applied immediately — routine
`ceca443d` is at revision 8 with its trigger moved from `35 2,6,10,14,18,22` to
`35 2,3,4,6,10,14,18,22` UTC, and Exception A re-pointed from the spent FMnull-S4 collect to EVO-108
(collect L5-C1a) with a fourth condition, "at or after 2026-10-19 03:30 UTC", alongside the
one-run cap, the host-idle check and the token-only blocker shape.

**D-37b. A collect task split out of a launch must carry the token in the same write that creates
it.** EVO-108 was created at 01:47 UTC in `backlog` with an **empty** blocker list, which under D-32
is an ungated chain head — and `backlog` gates nothing. Had the lane freed, it would have been
dispatched onto a job that was still running: `pgrep -af l5_c1a` at 01:49 showed pid 2644932 alive
with 7 workers and the first sweep output written at 01:46. That is the premature collect the clock
in its own description exists to prevent, and the task would have been powerless to stop it. Gated
at 01:5x; D-30's one-write create (`status: backlog` plus `blockedByIssueIds` together) is the form
to use, and the D-32 sweep for ungated heads is what caught it.


## 2026-11-01 — lean review; the math is recorded as reusable code (owner decision D-38)

**D-38.** Question put to the owner, verbatim: "Should the team switch to the leaner review rules: 1 combined review by default, 3 separate reviews only when a gating claim would change, no checks of the Lead's rulings, one audit-of-the-audit before the final synthesis, and spot-checks only for mapping and arithmetic?" Owner's answer, verbatim: **"yes lean, we want to audit their arguments and their claims using math (recording the math code+results to refer to later more efficiently)."** Context, owner the same day: "it feels like we do to much pointless review"; review files were 1.86 MB against 2.0 MB of write-ups, plus 0.73 MB of criticality passes.

Applied: (1) default review is ONE combined file (correctness plus both steelman sections); three separate reviews only when the result would change a verdict field of a load-bearing node (the exit gap); this supersedes the tier parts of D-21 and D-23. (2) No fresh-reviewer check of lead rulings (supersedes D-24's check): one changes-requested round, then the owner (Paperclip `maxReviewRounds: 1`). (3) One criticality pass, on the R5 draft only. (4) Math-map work, lookups and arithmetic get a seeded spot check, not a review. (5) Every settled math object has a self-contained script and its saved output (`docs/research/math/README.md`, "Records"), which later checks cite instead of recomputing.

**D-39 (2026-11-01).** The owner, verbatim: "its like, i would expect to see each person arumgnet and the summary of the arguments each day as they happen, and references to math and tickets for new math or variations and ushc". Asked whether to do this daily (replacing D-20's weekly refresh and opening the O-7 freeze for mapping), the owner chose, verbatim: **"Weekly instead of daily"** (option text: "Same digest and person pages, produced once a week on the existing Sunday routine."). Applied: the Sunday routine runs skill `weekly-digest` (refresh, map new arguments with `deref-source`, `docs/digest/YYYY-MM-DD.md`, person pages under `docs/people/`). New math becomes open objects in `objects.yaml` (variants carry `variant_of`), which the Lead schedules in its loop. O-7 is opened for mapping only; verdict scoring of new statements still goes through checks.

**D-40 (2026-11-01).** The owner paused all agents while the three L3 reviews ran ("i paused it since it's doing pointless reivew imo"), then chose, verbatim: **"Always one combined review"** ("Every check gets exactly one review file covering the math plus both sides. No three-review exception, even for the gating claims.") and, for L3, **"Short critics' section, then move on"** ("One quick reviewer run writes only the critics'-side section, so both sides were argued. Then the fix pass and integration."). Applied: D-38's three-review exception is removed. Every check gets exactly one combined review (correctness plus a Day-side and a critic-side section, by one fresh reviewer). Supersedes the tier parts of D-21, D-23 and D-38. Equal scrutiny (hard rule 1) is kept inside the one file: both steelman sections get the same depth.

**D-41 (2026-11-26).** Off-gap series of critic-rebuttal reviews (EVOA-104; plan in that issue's `plan` document, revision 99282a82). The owner's request, verbatim: "look at ticket evoa-102 and see how it went, because i think it should be a model of future work and tickets. [...] can you review our existing work and see if we can backfill some arguments against mittens in the style of evoa-102?" Three questions were put on a card (interaction b18924e9, answered 2026-11-26 18:02 UTC). Verbatim, with the option chosen:
1. "Do you approve the plan in the Plan document? The plan makes EVOA-102 the template. Then the team writes one review page for each critic source, one at a time. This work is not on the exit gap, so your answer becomes decision D-41." Chosen: **"Yes, start"** ("I record D-41, commit the template, and start item 0 (the EVOA-102 repair). Then items 1 to 10, one at a time.").
2. "Which side does each review attack first? EVOA-102 found errors from Day's side and gave the critics a steelman. Both sides always get equal depth (hard rule 1)." Chosen: **"Neutral"** ("Each page lists errors and valid points of the critic without a side. This can make the pages less pointed.").
3. "Can each review go on the GitHub site after its spot check, without a new approval each time?" Chosen: **"Yes, publish each one after its spot check"** ("Each page goes on the site automatically. I tell you the link.").

Applied: one review page per critic source under `docs/reviews/`, one analyst issue at a time, in the plan's order (item 0 = EVOA-102 repair, then items 1–10). Pages are neutral: errors and valid points of the source on its own terms, a Day-side and a critic-side steelman of equal depth. New maths becomes `M-` objects with records; reused maths cites the record. A seeded spot check (D-40) replaces a review; a page then goes on the site with one link in `docs/index.html`, and the owner is told the link. Reviews never move a claim verdict, status field or count; a candidate change goes on an owner card. Exit-gap work, when any is workable, goes first. Commits carry `Gap: owner` and cite D-41.

**D-42 (2026-12-03).** The owner, verbatim (Paperclip task EVOA-122): **"modify our routines and instrucitons to run a weekly digest. daily is too much."** The digest routine was already weekly (Sunday, D-39); the only daily routine was the Lead's loop restart, which opened one issue a day. Applied: that routine is now "Weekly loop restart", schedule `0 7 * * 1` America/Denver (Monday). No routine runs daily. The weekly set is Friday status, Sunday digest, Monday loop restart (`PAPERCLIP-SETUP.md` §4).

**D-43 (2026-12-05).** The owner, on the Paperclip card "Creation Myths: next step" (task EVOA-132, answered 2026-12-05 06:32 UTC). Question, verbatim: "The mock analysis found 3 new claims that we can check: D4 (sweep sign), D5 (beneficial allele count), D9 (waiting-time lineage). A formal analysis is outside the exit gap. Select the next step." Chosen, verbatim: **"Do a formal deref-source of this video only. Result: quotes with timestamps, checked by a person, go into the math map. No scores."** The video is Creation Myths, "Final Thoughts on Vox Day" (YouTube `2QeUVmYRUXs`, 2026-12-03). Applied: one analyst task, brief `research/checks/briefs/owner-D43-analyst-1.md`: a source map under `docs/research/math/sources/`, a bib-critics row, new objects only where no record fits. No review page, no verdicts, no claim-file edits. "Checked" means every quote grep-matches the held caption file, and the lead re-reads every quote against it, not a sample. The captions are auto-generated (ASR); nobody checks them against the audio unless the owner asks. Commits carry `Gap: owner` and cite D-43.

**D-44 (2026-12-10).** The owner, verbatim (Claude Code session): **"do a pull. i want to review the math and ensure we have a plan and all the math behind all the claims is rooted in studies tht we have math files for and have simluated. this is a review pass, and the deliverable is a report and updated match framework, but not the math itself (we cant spare the cpu right now). pure planning and mapping"**. Applied: the read-only traceability review `docs/research/math/REVIEW-2026-12-10-traceability.md` (findings TR-1..TR-9), the tool `research/tools/math_trace.py` and its generated `TRACEABILITY.md`, the proposed traceability standard and two schema fields (`evidence:`, `required_tier:`) in `docs/research/math/README.md`, the plan P6a-P6f in `REMAINING.md`, and compute-manifest part 2 (simulation cross-checks, nothing registered). No verdict field, claim file, object or parameter was changed, and no CPU was spent. Open for the owner: (1) X-TRACE as a gap item, (2) approval of the required-tier standard, (3) P6f run order when CPU frees up. Commits carry `Gap: owner` and cite D-44.

**D-44, continued (2026-12-10).** The owner, verbatim, in the same session: **"to me rooted is: a paper with experiements, and math, and whatever other research is our there that has math related to this argumen"**; **"i want the math objects and the arguments mapped. i want each argument made to be referencable to math and more quicily tested"**; **"another agent team will run the math if you set up the project well enough, but they will do it slowly as issues come up (you can note that too)"**; **"you can use a subgagent or subagents for search (sonnet?) or math prep (sonnet?) or more complex coordination with opus on an effort level you choose if you need it"**. Applied: the rooting axis R0-R3 and the `literature:` field (`docs/research/math/README.md`); argument ids and the show/test/index/cards tool (`research/tools/arg_map.py`); the work cards (`WORKLIST.md`, `worklist/`) and `MATH-TEAM.md` (one card at a time, as issues come up); one Sonnet literature search under brief `owner-D44-lit-search-1`.

**D-45 (2026-12-10).** The owner, verbatim: **"go ahead with F1 and F2 with a a team of up to 4 subagents with a model opus or sonnet and effort level you choose. look for spare CPU and run some math"**. Applied: up to 4 concurrent agents for this batch only (overrides D-22's single concurrency for this batch). Each agent works in its own git worktree, and no two agents share a file. The lead merges the branches. Hosts as found at 17:27: builder idle (8 vCPU, 7.2 GB free), na-workhorse load about 4.8 of 12 with 5.4 GB free, dh01 unreachable. Team, under brief `research/checks/briefs/owner-D45-team.md`: F1 M-301 on builder (operator, Sonnet); F2 reproduce pilot (analyst, Opus); F8a M-505 + M-604 design and run on na-workhorse (analyst, Opus); F8b M-506 design and run (analyst, Opus). Commits carry `Gap: owner` and cite D-45.


**D-46 to D-48 (2026-12-10).** The owner, verbatim, same session: **"have a subagent genrate a visual, browsable, scrollable, zoomable, clickable 'map' of the 'math tree'"** (D-46: `docs/research/math/tree.html`); **"more, and build some ELI5 and ELI12 ELI15 and ELI21 'level switches' and make it more 'aehstic' and visually easting to understand (mock a couple)"** (D-47: three mock-ups, `eli-objects.yaml`); **"Build both a field notebook and c debate lender"** (D-48: `notebook.html`, `ledger.html`, `eli-nodes.yaml`). The owner also asked for per-person avatars including caricatures of named critics; the lead declined the caricatures under hard rule 1 and built neutral avatars, identical in style for everyone, side shown by position only.

**D-49 (2026-12-10).** The owner, verbatim, answering the lead's list (roadmap F3-F12, map polish, a verbatim "what they have been called" tab, F8 designs) and the pending question "Should I install the pinned research Python packages (including scipy) into builder's Python environment and run M-301 there?": **"do it all, use a couple subagents"**. Applied: builder venv gets the pinned `research/requirements.txt` (run-on-host skill's owner-approval condition met); F1 runs on builder; F3, F4, F5, F6, F8 (designs and pre-registration, runs on free host slots), F9, F11, F12, map polish and the "called" tab, in two batches of up to four agents. F13 decisions stay with the owner.

**D-50 (2026-12-11).** The owner, verbatim: **"plan to run for 15 hours"**, then **"stop after 15 hours is what i mean."** Applied: the lead works the D-49 queue unattended from 05:41 UTC and stops by 20:40 UTC 2026-12-11, at most about three subagents at a time ("a couple subagents", D-49). Plan: `research/checks/briefs/owner-D50-15h-plan.md`.

**D-51 (2026-12-11).** The owner, verbatim, answering the lead's question "Should I push the two F8a pre-registration tags (f8a-prereg-worktree-9c10abb and f8a-posthoc-worktree-8d572fa) to the public repo?": **"Yes"**. Applied: both tags pushed to origin (gitea and GitHub); R4-F8a, REVIEW #104 note and math/REMAINING.md updated. The tags carry author-set dates, so they show content and lineage, not an independent timestamp.

**D-52 (2026-12-11).** The owner, verbatim, after the lead reported the run queue (F8f Arm S to ~07:30 UTC 2026-12-12, L5c queued behind F8f Arm L on builder) and the 20:40 UTC stop: **"Run for 8 hours"**. Applied: the lead keeps working from 16:54 UTC (time of the message) and stops by 00:54 UTC 2026-12-12 (supersedes the D-50 stop time). Same limits: at most 2 local subagents (RAM), host caps, hard rules.

**D-53 (2026-11-26, recorded 2026-12-11 from commit c9695b9).** The only held text is the lead's commit message (c9695b9, `.claude/agents/lead.md`, author Big Sim, 2026-11-26 07:26 UTC), which reads: **"Owner decision 2026-11-26: drop the second stage. Verdict moves get the Lead review only. A rule change or publish gets an owner card before the task is scoped."** This is the lead's record of the decision. The owner's own words and the question put are not in the repository, and none is invented here. Context given in the same message: EVOA-17 was stuck because a user approval stage has no Approve button in Paperclip (paperclipai/paperclip#4143). Open consequence: A2e fidelity, integrated "subject to owner approval" on 2026-11-01, is not covered by the owner's own approval (O-35). Recorded per MA-41/MA-43 of pass ix.

**D-54 (2026-12-11), answers O-34.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~19:30 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Question: should a lead ruling that sets a load-bearing verdict field get one fresh-reviewer check before it lands (this also handles EVO-82 BLOCKER-5 on claim C)? Owner: "Yes, one check (Recommended)". Applied: every lead ruling that sets or keeps the value of a load-bearing field gets one check by a fresh reviewer before integration; the first is EVO-82 BLOCKER-5 on claim C. Partly supersedes D-38 ("No checks of lead rulings").

**D-55 (2026-12-11), answers O-17.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~19:30 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Question: B internal, A2e external, F1a internal and B6 external rest on WEAK or BENT probes: keep with a note, or return to pending? Owner: "Keep + 'weak probe' note (Recommended)". Applied: values unchanged; each claim file and the board carry a visible "weak probe" note until a severe probe runs (A12, A20, B37).

**D-56 (2026-12-11), answers O-33 and O-35.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~19:30 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Owner: "Integrate B and A2e; approve A2e fidelity (Recommended)". Applied: one integration task sets B internal and A2e external from the reviews already done (subject to D-54: the lead's rulings that set them get one fresh check before they land); A2e fidelity `unverifiable` stands with the owner's approval recorded here.

**D-57 (2026-12-11), answers O-30.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~19:30 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Question: how many agents at once after this run? Owner: "2 local + host runs (Recommended)". Applied: at most 2 local agents at once, plus recorded host runs within host caps; AGENTS.md and OPERATING-PROCESS.md edited. Supersedes D-22's cap of one.

**D-58 (2026-12-11), fetch approvals (H5, E6).** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~20:25 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Question: may the lead fetch, read-only (nothing executed, sha256 recorded), the Hössjer PDF on billdembski.substack.com (H5) and the Good et al. 2017 LTEE clade-aware state timecourses (E6)? Owner: "Fetch Hössjer PDF (H5)" and "Fetch Good 2017 data (E6)". Applied: one fetch each into a new directory under `sources/raw/`; then one H5 fidelity check and the E6 strict count. No paywall bypass.

**D-59 (2026-12-11), umbrella aggregation (B3; ROADMAP B5).** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~20:25 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Question: what rule should umbrella nodes use when their quotes can be joined convergently (holds) or conjunctively (non-sequitur)? Owner: "Record both, field pending (Recommended)". Applied: umbrella fields stay `pending` with both joinings and their verdicts shown; R5 rolls up from the children, not the umbrella. B3 internal stays `pending`, recorded as decided.

**D-60 (2026-12-11), answers O-7 (corpus).** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~20:25 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Owner: "Freeze at 2026-12-11 (Recommended)". Applied: R5 scores material dated up to 2026-12-11; later posts go to an appendix and the weekly digest and do not move R5 verdicts.

**D-61 (2026-12-11), H8 texts.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~20:25 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Question: H8 fidelity needs Wallace 1975, Maynard Smith 1968, Crow and Kimura 1970, Charlesworth 1994, Lynch 2010/2016, Haldane 1957 (not held). Owner: "Fetch open ones only (Recommended)". Applied: fetch only legally open copies; record the rest as inaccessible (exit criterion "recorded inaccessible"); no paywall bypass, no shadow libraries.

**D-62 (2026-12-11), rule F exempt list.** The owner answered a multiple-choice question from the lead (2026-12-11 ~20:50 UTC); the option label is quoted verbatim. Question: extend rule F's exempt list with the E. coli per-site mutation rate (H5, Hössjer's uncited ~1e-10) and LTEE Ne (A2e, Day's uncited value), both together with held-source bands? Owner: "Keep the list closed (Recommended)". Applied: no rule change; H5 and A2e fidelity both stay `unverifiable` on rule F; the lead's H5 ruling that read the list as illustrative (brief f75c3e1) is withdrawn after the D-54 check (`REVIEW-R4-H5-fidelity-check.md`, f86763a, MAJOR-1) found it asymmetric with A2e.

**D-63 (2026-12-11), H8 fidelity.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~22:15 UTC; options given without a recommendation this time); the option label chosen is quoted verbatim, the question as put is summarised. Question: no cited work for H8 could be fetched as an open copy by script (Lynch 2010 PMC captcha; Haldane 1957 host refused). Owner: "Record unverifiable now". Applied: H8 fidelity `unverifiable` (cited works not held), recorded inaccessible for exit criterion X-GAPS.

**D-64 (2026-12-11), answers O-31.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~22:15 UTC; options given without a recommendation this time); the option label chosen is quoted verbatim, the question as put is summarised. Owner: "Committed + md5 is enough". Applied: hard rule 5 stands as written; the host file records the md5; the push may follow the launch.

**D-65 (2026-12-11), answers O-32.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~22:15 UTC; options given without a recommendation this time); the option label chosen is quoted verbatim, the question as put is summarised. Owner: "Once, on the R5 draft". Applied: D-38 stands; the `close-batch` skill's per-milestone criticality pass is removed.

**D-66 (2026-12-11), recommendations in owner questions.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~22:15 UTC; options given without a recommendation this time); the option label chosen is quoted verbatim, the question as put is summarised. Question: the owner had picked the lead's "(Recommended)" option in all eight questions so far; keep marking recommendations? Owner: "Keep recommending". Applied: owner questions keep one "(Recommended)" option.

**D-67 (2026-12-11), outside review before R5.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~22:50 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Owner: "Yes, plan for it (Recommended)". Applied: the lead prepares a reviewer packet (the load-bearing checks, raw data and scripts, both sides' cases); the owner chooses whom to ask and sends it. No contact by agents (hard rule 6).

**D-68 (2026-12-11), X-GAPS / Probability Zero.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~22:50 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Owner: "I'll supply the book". Applied: the owner provides their own copy (held under gitignored `sources/raw/`, never committed or shared, sha256 recorded); one fidelity pass over the claims that cite it runs before R5. The paywalled papers stay as before (ROADMAP D4).

**D-69 (2026-12-11), host choice.** The owner answered by picking options in a multiple-choice question from the lead (2026-12-11 ~22:50 UTC); the option label chosen is quoted verbatim, the question as put is summarised. Owner: "Prefer builder (Recommended)". Applied: new runs go to builder first (at most 6 workers, ~5 GB RAM); na-workhorse only for jobs needing more RAM, within its caps.


**D-70 (2026-12-12).** The owner, verbatim, after the lead explained the D-52 stop: "Let's do a new run. Two subagents. Use the assigned computer to run your math". Applied: a new run starts now (supersedes the D-52 stop); at most 2 subagents at once (D-57); all computation on the assigned hosts (builder first, D-69; na-workhorse for large RAM), none on the workstation beyond trivial checks. No end time was given: the lead works the queue and stops when nothing workable remains, reporting as it goes.

**D-71 (2026-12-12), MA-33 (rule RD precedence).** The owner answered by picking options in a multiple-choice question from the lead (2026-12-12); the option label chosen is quoted verbatim, the question as put is summarised (RD's "closest to literally true, best supported" are two criteria with no precedence; after F8f they disagree on F2/Gc: (a) licenses a move toward `contradicted` at scope, (b) none). Owner: "Record both, neither (Recommended)". Applied, for every claim on every side: when RD's two criteria pick different readings, every reading is recorded with its verdict and neither sets the field; the field keeps its value (here F2 and Gc stay `contested`, reading-dependent) and the comment states what each reading licenses. Resolves MA-33 (proposal m', second branch). Earlier field placements made by one criterion (F8a C-1, F8c, A4c, F8d) are re-checked against this rule at the next pass over those claims; none moves a value now. Lead ruling `briefs/F8f-F2-Gc-lead-ruling.md` revised accordingly.

**D-72 (2026-12-12), autonomous inline run.** The owner, verbatim, after the lead listed the map's gaps and five analyses (severe-test pass; variables and link pass; wider-scope simulations; queued checks A8/A19/A9; outside review seat): "Get a plan doing and do it all inline with no subagents, plan to work autmously for 8 hors", then "Just do it, don't ask me for anything". Applied: the lead works ~8 hours alone, no subagents, plan `research/checks/briefs/RUN-2026-12-12-inline-plan.md`. Exit-gap rows X-SEVERE (severe-test pass: A22, A19, F8f (b) control, A21, A20) and X-TRACE (math-map variables and link pass, P6b/P6a) opened with blocker `none`. Because D-40 requires a *fresh* reviewer and subagents are excluded, every check in this run is designed, pre-registered, run on builder (D-69) and written up, but its review is **pending**: no verdict value moves in this run; write-ups say "review pending (D-72)" and proposed moves wait for a fresh combined review in a later session. The outside review seat (D3/C4) cannot be done inline and is not attempted. No outward actions; public read-only data fetches follow HOWTO-refresh's rules (own directory, sha256, untrusted).

**D-73 (2026-12-14), EVOA-141: done conditions.** The owner answered a two-question card from the lead (2026-12-14 ~23:55 UTC); answers quoted verbatim, questions summarised. Q1: approve the D-44 required-tier standard (the level of proof each math object needs)? Owner (free text): "i have no idea. do a low standard and high standard version". Q2: write one short page `docs/research/DONE.md` with one measurable test per exit criterion? Owner: "Yes, write the page". Applied: `DONE.md` and `research/tools/done_tests.py` give a LOW ("checked") and a HIGH ("rooted") test for each PLAN.md exit criterion and for the math tier; both are proposed, and PLAN.md is unchanged until the owner approves the tests and says which standard gates exit. D-44 open item 2 stays open.

**D-74 (2026-12-15), EVOA-141: which standard decides done.** The owner answered a two-question card from the lead (2026-12-15 ~03:11 UTC); the option labels chosen are quoted verbatim, the questions summarised. Q1: which standard (LOW "checked" or HIGH "rooted", `DONE.md`) must be met before the research phase stops? Owner: "LOW stops the phase; R5 shows HIGH status for each verdict (Recommended)". Q2: put the `DONE.md` tests into `PLAN.md` as the exit tests? Owner: "Yes, put the tests in PLAN.md (Recommended)". Applied: `PLAN.md` stage R5 exit criteria now refer to the LOW column of `DONE.md` (tests C1-C5 and M) and to `research/tools/done_tests.py`; `DONE.md` status set to approved; X-TRACE's done line in `gap-blockers.yaml` is test M at LOW. This confirms the C5 criticality-pass criterion that `PLAN.md` had marked "proposed, owner to confirm". D-44 open item 2 (required-tier standard) is answered: LOW is the tier that gates exit; the D-44 default (`required_for()` in `math_trace.py`) is the HIGH standard, reported per verdict in R5 but not required. No verdict field moves.

**D-75 (2026-12-16), EVOA-144: a weekly math-judgement step.** The owner answered a confirmation card from the lead (2026-12-16 02:27 UTC); the button chosen is quoted verbatim, the question as put is quoted verbatim. Question: "Do you approve the plan to add a weekly math-judgement step after the digest?" Owner: "Approve the plan". The card targeted plan revision 1 on EVOA-144 (document `plan`, revision `40750879`). Applied, as that plan states: one analyst run per week after the digest derives the maths each argument implies (including arguments that state no number; `implied: none` with a reason when there is none), checks coverage with `arg_map.py show`, writes no-CPU records under `MATH-TEAM.md` (CPU objects go to `compute-manifest.md`), and judges each argument with two argument-level fields, `arithmetic:` (holds / error / n/a, under the verdict rule R1, C, RD) and `math_support:` (`supports | does-not-support | depends-on-reading | not-yet-computed | no-maths`, with the record id); both sides get the same fields, wording and depth (hard rule 1); rhetoric keeps its RH tag and is not judged. No R5 claim field moves from this step (the `MATH-TEAM.md` "Never" rule stands); a pre-freeze judgement that disagrees with a load-bearing node verdict goes on the owner card and through a normal check; post-freeze material (D-60) is judged in the digest appendix only. Rollout, one Lead-reviewed task at a time: (1) this entry; (2) an analyst task writes skill `judge-arguments`, the two fields in `arg_map.py index` and the README schema, and a "judged" count in `ARGUMENTS.md`; (3) a pilot on the 12-13 and 12-16 digests plus M-933's argument, with one fresh combined review (D-40); (4) after the pilot passes, one Monday step is added to the loop-restart routine (the plan put this approval as lifting the lead's "never change routine settings" rule for this one change only); (5) a backlog of 25 arguments per week, oldest load-bearing first (the 9 `new_claim:` proposals, the 32 no-object arguments, the 208 arguments with no node). Runs as `owner` work beside the gap loop; no new `PLAN.md` gap item; no simulation runs; the freeze is unchanged.

**D-76 (2026-12-26), EVOA-157: re-pin three math records.** The owner answered a confirmation card from the lead (2026-12-26 06:49 UTC); the button chosen and the question as put are quoted verbatim. Question: "Fix three stale math records?" ("Three math records (M-801, M-804, M-903) fail their self-test. The cause is old text pins, not wrong maths. The values (300 generations, 1.1e-8) did not change. The process permits tool fixes only when a gate fails, and this test is not a gate."). Owner: "Yes, fix the pins". Applied: one operator task (`research/checks/briefs/upkeep-repin-M801-M804-M903-operator-1.md`) updates the `parameters.yaml` pins in the three records to the current lines (changed by D-50 4a, c5dde2f), regenerates their JSON, and confirms `arg_map.py test` passes. No value, record result or verdict moves; this is a one-off exception to the "tool fixes only on a failing gate" limit, not a rule change.

**D-77 (2026-12-27), build the guide now.** In a Claude Code session the owner stated the intent, verbatim: "my intent is/was a visual or web/visua guide with sliders in the spirit of a museum guide with patron controrllable 'variagbles' that they can use to adjust the 'results' of evolution (humans obviously) based on the math behind it". Later the session explained that the team's goal, the exit-gap rule and the "no simulator code" rule excluded that work, proposed the change below, and asked: "Do you approve changing the Paperclip goal and the project rules this way, so the team starts on the three-calculation page?" Owner: "yes". Applied, as proposed: (1) the main goal is "Build the interactive guide where visitors change the numbers and see what the math says"; (2) building is allowed now, with unsettled maths labelled "contested"; (3) `BUILD-LIST.md` replaces the exit gap as the work list; (4) audit work runs only when a page needs a number checked; (5) existing agents do it (Analyst builds, Reviewer checks maths and fairness, Operator keeps the digests), with no hires and no custom tools. Supersedes the build ban in `AGENTS.md`/`PLAN.md` and the exit-gap-only rule in `OPERATING-PROCESS.md`. Unchanged: neutrality, quotes, sourcing, review and outward-action rules; `DONE.md` still defines when the audit is finished. Same session: the argument digest runs twice a week, Sunday and Wednesday 08:00 America/Denver ("twice a week is fine"); a 30-minute watcher was declined.

**D-78 (2026-12-28), EVOA-169: the scene stays public; the eight scene changes approved.** The lead's comment on EVOA-169 (2026-12-28 19:54 UTC) asked for four answers: (1) keep `docs/guide/scene.html` public or take it down until the owner's yes; (2) yes or no on each of the eight look/control items in `research/checks/results/FIX-BUILD-4.md` §4, including the headline choice in item 3 ("Wrong ancestor" or "It fits, with the wrong ancestor"); (3) the owner's yes on the finished scene; (4) the next scene (step 5, owner with Claude). Owner, verbatim (2026-12-28 19:57 UTC): "yes make it public. all changes approved. go on all things you have". Applied: (1) the scene stays on `master`; scene updates reach `master` after the lead's review, with no further owner yes; (2) all eight items are built (build item 3a, new step 4b), and item 3 takes the proposed headline "It fits, with the wrong ancestor"; (3) the owner's yes on the scene is given once step 4b passes the lead's review; (4) the team goes on down `BUILD-LIST.md`. Not read as deciding the older audit items C11, C25/B48 or B73, which the comment said could be left.
