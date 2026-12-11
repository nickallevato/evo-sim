# Brief: deref follow-ups (operator)

Lead, 2026-12-11, D-52. After 73ce571.
1. **Speaker sides are the owner's call (F13d).** In `docs/research/math/people.yaml` set `side: unknown` for john-harshman, okhoneydew6808 and square-ring3208 (the schema already uses `unknown`, e.g. jnpha), with a comment "side pending owner (F13d)"; add the three to the F13d list in ROADMAP and in REMAINING. Regenerate math views; `math_map_v2.py --check` must pass.
2. **arg_map.py alias matching:** speaker aliases matched by substring ("Jon" caught "John_Harshman"). Change to whole-token / exact alias matching; run `arg_map.py test --run` on a sample of 10 existing AR- ids plus AR-38d000, AR-33dbba, AR-0ad2fa and confirm no attribution changes except the fixed one (list any that change; if others change, stop and report instead of committing).
3. **records/M-109.py:** correct the "gives 84,672" line (missing x2 for two lineages: 2 x 38.4 x ... ) exactly as 73ce571's comment states; rerun the record (`arg_map.py test` / its finish()), commit its .json.
4. Regenerate `docs/people/` with `people_pages.py`.
Lint, `argmap_check.py`. Explicit paths; push origin research and origin research:master. Don't touch `R4-F8f-L.md` or f8f/l5c files. RAM: one process, no browsers. Report ≤300 words.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn` (one block, last paragraph).
