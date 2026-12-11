# Brief: F8f design and pre-registration (analyst, skill design-check)

Lead, 2026-12-11, owner "Do more" (D-50 run, stop by 20:40 UTC). Gap: owner.

**Question.** F8a (R4-F8a, review #104) left the 230-cap statement (claims F2, Gc; object M-604) `contested` because (1) the soft arm ran only at N = 1000, s = 0.01, one DFE; (2) the hard arm cannot test the cap: its R_int is pinned to 1 by H2's re-seeding bookkeeping, its realised N was 72-303, and the Day band was reachable only through extinction. Design F8f to close what compute can close:
- **Arm S (soft, scale):** the soft n_mid window test at N = 1e4 (M = 20000 gene copies) on the human-length map, plus at least one s and one DFE bracket, so the n_mid* crossing can be compared with F8a's 3006-4791 at N = 1000. Report both readings (n_mid, n_seg) as F8a's fix pass defined them.
- **Arm L (hard, load):** a finite-supply / load metric that CAN show a cap: e.g. sustained substitution rate under hard selection at fixed realised N with no re-seeding, or the max number of concurrent sweeps sustainable before mean fitness collapses (Haldane-style load), on the 36.8 M map vs free recombination. The registration must show, by a reachability smoke, that Day's band is reachable in this metric (ST-05), and fix bands in advance.
- Reuse engines without editing them where possible (`wf_f2.py`, `f8a_m505_m604.py`, `h2_hard_selection_multilocus.py`); new code goes in `research/checks/f8f_m604_scale_load.py`.

**Must have (design-check skill):** verbatim target quotes with locators (Gc/F2 230 quotes, critic quotes), each side's prediction, exhaustive bands, verdict moves (what would move F2/Gc toward `contradicted` or `supported`), a local smoke (<500 MB, <1 min, one process) and a cost/RAM estimate per cell for the hosts: builder (8 vCPU, 7.8 GB; ≤6 workers) and na-workhorse (12 cores, 14 GB; user has other processes there, ≤6 workers, RAM ≤8 GB for us). Target ≤ 6 h wall per host. Include `hostsmoke`, `gate`, `main auto`, `analyse` stages like f8e.
**Deliverable:** one pre-registration commit of the script alone (pushed before any host run), report ≤300 words with commit, bands, cost estimate, host split. Do not launch on hosts; the lead launches.
**Allowed paths:** `research/checks/f8f_m604_scale_load.py`; scratch in the session scratchpad only.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn`.
