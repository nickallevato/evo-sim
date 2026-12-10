# Brief owner-D44-lit-search-1: literature roots for the math families (search only)

Owner decision D-44 (2026-12-10): "rooted" means each math object rests on (a) a published paper with the maths (derivation or model), (b) a paper with experiments or data, where the object is a quantity, and (c) a recorded search for other research with maths on the same argument. This task runs searches only. It produces a candidate list, which the math team turns into `literature:` fields card by card (`docs/research/math/WORKLIST.md`).

**Agent:** general-purpose, model Sonnet. **Gap:** owner (D-44). **Budget:** about 60 web searches and page reads; stop at 16 families or when the budget is spent. **No CPU.**

## Deliverable
One file, `docs/research/math/literature-candidates.md`. Nothing else is written.

For each family below, one section with:
- **Maths source(s):** the paper(s) where the formula or model originates or is standardly derived. Give the full citation, DOI, the equation or section if a page shows it, and open-access status: an OA URL, or "paywalled", or "OA but bot-blocked".
- **Experimental or data papers:** experiments or empirical estimates of the quantity, with the same fields.
- **Related research with maths:** extensions, critiques and alternatives from **both** sides. Mainstream population genetics, and the ID or creationist literature (for example ReMine, Sanford, Hössjer, Behe, Axe, Gauger), with the same scrutiny (hard rule 1).
- **Already in bib-literature.md?** The key if yes. Check by grep (`docs/research/sources/bib-literature.md`); do not read it whole.
- **Search record:** the date, the engines or databases used, the queries, and "none found" where true.

## Families (math objects in brackets; grep `id: M-NNN` in `docs/research/math/objects.yaml` for a statement, read only that entry)
1. Neutral fixation probability and time: 1/(2N), 4Ne, its variance [M-203, M-606, M-209]
2. Beneficial fixation probability and sweep time: about 2s, (2/s) ln(2Ns), overlapping generations [M-601, M-602, M-105, M-411, M-708]
3. Substitution rate k = mu: finite windows, transients after size change, fluctuating census [M-201, M-204, M-208, M-210, M-111]
4. Ne from census and offspring variance Vk; Ne/N ratios [M-205, M-206, M-217]
5. Sweepstakes reproduction, Cannings and multiple-merger models [M-216, M-507]
6. Divergence = 2 mu T + theta_anc; Jukes-Cantor [M-219, M-912, M-921]
7. Haldane's cost of selection, substitution load, Nunney 2003 [M-801, M-802, M-803, M-804, M-807]
8. Clonal interference, Hill-Robertson, parallel sweeps, adaptation-rate limits [M-604, M-106, M-808, M-505, M-605]
9. LTEE mutation and fixation counts and their counting rules [M-122, M-503, M-504, M-502, M-003]
10. Waiting time for coordinated or multiple mutations [M-413, M-406, M-409, M-410]
11. Protein function rarity and fitness-landscape connectivity [M-415, M-416, M-405]
12. Human per-site mutation rate and generation time [M-923, M-108]
13. Selection scans in ancient DNA: power, panel ascertainment [M-301, M-302, M-303]
14. Fixation in structured populations under gene flow [M-126]
15. Selection-visibility threshold and the DFE in humans [M-120]
16. Rate-limit arguments against evolution (Haldane's dilemma and its descendants) [M-001, M-711]

## Rules
- Hard rules 1, 2, 3, 4, 6 and 8 of `AGENTS.md` apply.
- Download nothing into the repo. Execute nothing you fetch. Bypass no paywall or bot challenge, and use no shadow library: record "OA but bot-blocked" and move on.
- Write no quote unless it is copied verbatim from a page you fetched, with the URL and the date. Anything else is a candidate, not a finding.
- Material after June 2026 only from fetched pages.
- Do not edit objects.yaml, bib files, claim files or any other file of record.
- Commit only the deliverable, with explicit paths, on branch `research`, with the trailer `Gap: owner` and "D-44" in the body. Do not push.
- Report in at most 300 words: the commit, families done, count of candidates (maths / experiment / related, by side), the papers most needed but not open access (for the owner's fetch list), and failures.
