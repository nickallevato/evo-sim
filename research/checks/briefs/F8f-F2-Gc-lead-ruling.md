# Lead ruling: F2 and Gc external field after F8f (both arms), 2026-12-12 (D-70 run)

The one-time F8f decision (both arms), taken after the Arm S fix pass (ff52527) and the Arm L fix pass (ce46d2b) and addendum (c8dacf5). It needs one fresh-reviewer check (D-54), because F2 is load-bearing.

**Ruling: no value move.** F2 and Gc external stay `contested`, reading-dependent. Scope and the Readings table are updated to F8a + F8f. The C1 and D1 objections stand side by side.

## Grounds
1. **Rule RD.** The field takes the reading under which the quoted statement ("approximately 230 simultaneous sweeps") is most defensible. That is not the reading that gives either side the best verdict.
   - **Reading (a), n_mid** (the quote's own words): F8a (N 1000) and F8f Arm S (N 1e4) give SUM-C in every family (s 0.003, 0.01, 0.03 and the exponential DFE). Both bands were reached in-run (SP control in the Day band, SN in the critic band), so the test could have failed for either side. The registered mirror move is toward `contradicted`, at the stated scope. R1: the model's crossing is at 12.8-20.4x 230.
   - **Reading (b), n_seg:** the critic band was observed (S-C in all four families at N 1e4; S-U leaning critic at N 1000). The Day band was not shown reachable in-run (MA-32 not met in-run; review K1). Move 2 is comment-only (fix-pass ruling D1, 3d9b4e9).
   - **Reading (d), count cap:** CC-C, low severity.
   - **Hard selection (Arm L):** MAP L-N, toward `contradicted`, low severity, weak test, held (Arm L ruling D1). LOC and S61 are comment-only.
   - Under (b) the statement has not been shown false by a test that could have failed for Day. (b) is therefore the reading under which it is most defensible, and (b) does not license `contradicted`. The value stays `contested`.
2. **Symmetry.** No reading shows the Day band on a human-length map at any tested N. Day gains no credit either: the comment says the evidence runs one way (critic) under every reading, and that what is missing is a test of (b) able to fail, not a contrary result.
3. **Consistency.** This is the same default applied to Arm L's L-N and to move 2: a registered flip is withheld when the test could not be shown to come out the other way.

## What changes in the files (for the integrator)
- **Comment and scope:** F8a + F8f Arm S (N 1e4, three s values plus the DFE, one 36.8 M line) + Arm L (hard selection, N 1000, with the post hoc unscored N 1e4 addendum).
- **Readings table:** rows for (a), (b), (d) and hard selection, as above, each with its verdict and status (proposed or comment-only).
- **Review note C6:** the CRIT-S hit is the audit's construction (B66), not Good et al. 2017's. AR-17b727 is a relay (rule U).
- **Open item, to ROADMAP:** a registered reading-(b) Day-band control at N 1e4 (n_seg in [230, 690]) would reopen move 2 and could move the field.
- **No change** to the reading-dependent count: F2 and Gc are already counted.

## Objections recorded, not ruled against on the merits
- **Critic side (Arm S review C1):** the s6 proviso is met as worded, and the band exists on this engine. Move 2 should be a move.
- **Day side (Arm S review D1):** no (b) control at N 1e4 exists. Separately, N 1e4 lowered R_int by 0.7-3.3% (5.5% on the 1.5 M control), in Day's direction but not material under R1.

---

## Revision after the D-54 check (REVIEW-F8f-F2-Gc-ruling.md, af0b893: UPHOLD WITH CHANGES), 2026-12-12
The lead accepts R1-R4 in full. This revision **supersedes grounds 1-3 above**. The value is unchanged, the grounds are not. (Adopting the reviewer's dispositions serves as the D-54 check, as for L5d.)

**Revised ruling.** F2 and Gc external stay `contested`, reading-dependent, **held pending the owner's answer to MA-33**. Rule RD's two criteria disagree here, and neither the lead nor any agent may settle MA-33. Both outcomes are recorded:
- **"Closest to literally true" sets the field: reading (a).** Move 1 is licensed: toward `contradicted` for the 230-cap leg, at the Arm S scope. Both bands were reached in-run, and R1 gives >1000%. This matches F8a C-1, which put (a) in the field by the quote's text.
- **"Best supported" sets the field: arguably reading (b).** No move. The throughput test under (b) was never shown able to fail for Day (K1, D1). The count support under (b) favours Day (Arm L, all comment-only and low severity): the count at the hard-selection cap is C-in at all four R (95-283); n_seg* is 296-302 at N 1e4; S61 agrees within 3x; the one N 1e4 MAP pair has d = +1. That support comes from the cost of selection (branch H), not from the throughput mechanism F2#q1 names.

**Withdrawn:**
- my "not shown false by a test that could fail for Day" test (R1). It is neither of RD's criteria.
- ground 2's "evidence runs one way (critic) under every reading" (R2). That holds for the mechanism (every soft window is S-C), not for the count under (b).

**Recorded:**
- **R4:** the F8a C-1 precedent points to (a). Neither placement is final until MA-33 is answered.
- **R5:** the withhold-when-not-shown-able-to-fail default lives only in briefs (precedent: F8a hard H-U). It is listed for the owner card beside MA-33, not adopted as a rule here.

**For the integrator (R3):**
- (i) Remove the "**in the field**" marker from (a) in both Readings tables (F2 l.68, Gc l.70). Each row instead carries its verdict and status; the note above the table reads "field held `contested` pending MA-33 (owner); (a) licenses a move toward `contradicted` at scope, (b) licenses none".
- (ii) **Scope line** (both files): "Scope: R4 F8a (review #104) + F8f Arm S (N 1e4, s 0.003/0.01/0.03 and exponential DFE, one 36.8 M line, soft, haploid) + F8f Arm L (hard selection, N 1000; N 1e4 addendum post hoc, unscored); reading (a) S-C at both N, both bands reached in-run; reading (b) S-C, Day band not shown reachable in-run; value held `contested` pending MA-33; diploidy, epistasis, other DFEs untested".
- (iii) **Comment:** start from R4-F8f-S's draft comment text (the one text; R4-F8f-L's l.109 draft contributes only its Arm L clause: MAP L-N toward `contradicted`, low severity, held; LOC and S61 comment-only; the (b) count support listed above). Add D2's wording: R_int < 0.5 is the audit's F2 l.32 falsifier, not Day's. Add C6: the CRIT-S hit is the audit's construction (B66), not Good et al. 2017's; AR-17b727 is a relay (rule U).
- (iv) **ROADMAP:** annotate B64 / MA-33 "now decides F2 and Gc (F8f, 2026-12-12)". Add the open item: a registered reading (b) Day-band control at N 1e4.
- (v) No recount of reading-dependent verdicts.

## Owner decision D-71 (2026-12-12): MA-33 answered, "Record both, neither"
"Held pending MA-33" becomes **final under D-71**: (a) and (b) disagree, so neither sets the field; F2 and Gc external stay `contested`, reading-dependent. Integrator: in (i), (ii) and (iv) read "held pending MA-33" as "neither reading sets the field (D-71)"; the ROADMAP annotation is "MA-33 resolved by D-71; F2/Gc stay `contested`". The open item (registered reading-(b) Day-band control at N 1e4) stays: it could bring (a) and (b) into agreement. R5's withhold default stays listed for the owner card, unadopted.
