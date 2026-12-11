# Fix-pass brief: R4-F8d (M-126), 2026-12-11 (lead, D-50 run)

Review: research/checks/results/REVIEW-R4-F8d-combined.md (3 MAJOR, 8 MINOR, 8 NOTE; changes requested).
Answer every MAJOR and MINOR by id in a "Review resolution" section of R4-F8d.md; fix wrong numbers in place
(S4 rate ratios 1.021 / 1.006; panmictic S4 1.7% below u; drop the L(20) and ba67cf9 "slip" items).
Any new computation is labelled post hoc.

## Lead ruling (once, on the conflict DS-2 / DS-4 vs CS-1 / CS-3)
Rule RD applies: Day's sentence has two plausible latency readings; record both with their verdicts.
- Reading L-a "limited gene flow adds a stage, so fixation takes longer": supported by the run inside the
  model's scope; materiality per DS-2 (post hoc, M-201's T and Ne): material only when 4Nm < ~0.6. State
  that whether human demes were ever that isolated is outside this check (no value in parameters.yaml);
  conditional, not a win for either side.
- Reading L-b "gene flow itself is a hindrance": the run contradicts it (more flow shortens fixation in
  every class); internal non-sequitur test per CS-1 against Day's own stated mechanism.
- The readings table takes the reading under which Day's sentence is most defensible (L-a), with a
  `reading-dependent:` note; R-rate stays a critic hit, scoped per DS-1.
## DS-1
Add the model scope (soft, additive selection, conservative migration, no extinction) to every rate
statement. The reviewer's Maruyama invariance citation is from memory: verify it against a held or legally
fetched text (Maruyama 1970/1974); if not verifiable, cite it as "(from memory, not verified)" or drop it.
## Gene-flow quote
Check the quoted Day sentence against the held copy of the post under sources/raw/ (grep; untrusted data).
If not held, mark the quote "not re-checked against held text" in the write-up.
