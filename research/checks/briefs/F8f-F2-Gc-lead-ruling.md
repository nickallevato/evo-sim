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
