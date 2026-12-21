# Brief: X-SEVERE host step 2: collect A20 --diploid (operator, skill run-on-host)

Lead, 2026-12-21 (EVOA-153, weekly loop restart). Step 1 (EVOA-139/140) collected A21 (c72e73d) and relaunched A20 `--diploid` detached on na-workhorse at 2026-12-14 14:01 UTC (`raw/a20_ancestral_pipe.host`). Lead check 2026-12-21: PID 957932 is gone; the host has `raw/a20_ancestral_pipe_diploid.json` (1374 B) and `.out` (974 B), both dated Dec 14 07:11 host time.

## Gap item
X-SEVERE. No field moves in this step; it provides the last raw outputs that the A21 and A20 write-ups need.

## Deliverable
One commit of the A20 `--diploid` raw outputs and the host record:
1. Confirm zero processes (`pgrep -fc "[a]20_ancestral_pipe"`) and that `raw/a20_ancestral_pipe_diploid.out` ends with its completion line (no traceback).
2. Confirm that the md5 of `research/checks/a20_ancestral_pipe.py` on the host is still `7dceb81e2e89687ac3ced9ae2c91905a` (the value in the host record). If it differs, stop and report.
3. Rsync `research/checks/results/raw/a20_ancestral_pipe_diploid.{json,out}` back. Append the finish time (the file mtime) and both md5s to `raw/a20_ancestral_pipe.host`. Append only; never edit earlier lines (see 3fe5e25).

## Allowed paths
- `research/checks/results/raw/a20_ancestral_pipe.host`
- `research/checks/results/raw/a20_ancestral_pipe_diploid.json`
- `research/checks/results/raw/a20_ancestral_pipe_diploid.out`

## Skill
`run-on-host` (the collect part only).

## Budget
1 commit (2 at most). No fix passes involved.

## Stop when
The files are committed and pushed to `origin research`; OR the run is incomplete, crashed or still running (report the log tail and the process state, commit nothing partial); OR the script md5 differs.

## Not in scope
Writing R4-A20 or R4-A21 (the next task, analyst), launching F8g, any rerun, reviews, integration, board, `gap-blockers.yaml`. No script edits. Never commit or push from a host.

## Commit trailer
`Gap: X-SEVERE` plus the attribution lines your issue gives you, in one final block. Commit with explicit paths. Report ≤300 words: the commit, the completion line, and the md5s.
