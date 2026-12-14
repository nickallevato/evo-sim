# Brief: X-SEVERE host step 1: collect A21, relaunch A20 --diploid (operator, skill run-on-host)

Lead, 2026-12-14 (EVOA-139). Context: run summary in `research/checks/briefs/RUN-2026-12-12-inline-plan.md` (bottom table, "Next session" 1).

## Gap item
X-SEVERE. No field moves in this step; it provides the raw outputs the A21 and A20 write-ups need.

## Deliverable
One commit of host records and raw outputs:
1. **A21 collected.** `research/checks/a21_linked_sites.py` (registered c79cc0d) was running on na-workhorse at the 2026-12-12 stop (15 tasks, 5 workers). Confirm zero processes (`pgrep -fc "[a]21_linked_sites"`) and that the log ends with its completion line; rsync `raw/a21_linked_sites*` (and any `raw/a21*/` directory it wrote) back; append finish time and md5s to `raw/a21_linked_sites.host`.
2. **A20 --diploid relaunched detached** on na-workhorse (or builder if it has the msprime venv; record which). The 2026-12-12 attempt was killed by a `timeout 1500` with no output. Launch with `setsid -f nohup ... --diploid > raw/a20_ancestral_pipe_diploid.out 2>&1 < /dev/null`, **no timeout wrapper**. Before launch: md5 of the script on the host equals local HEAD (`7dceb81e...` per `raw/a20_ancestral_pipe.host`; if it differs, stop and report). Append the launch line to `raw/a20_ancestral_pipe.host`. Check once after ~2 min that it is alive; do not poll. If it finishes within this task, collect `raw/a20_ancestral_pipe_diploid.{json,out}` too; otherwise report the expected finish and leave it running.

## Allowed paths
- `research/checks/results/raw/a21_linked_sites*`, `research/checks/results/raw/a21*/`
- `research/checks/results/raw/a20_ancestral_pipe.host`, `research/checks/results/raw/a20_ancestral_pipe_diploid.*`

## Skill
`run-on-host`.

## Budget
2 commits max. No fix passes involved.

## Stop when
The raw files and host records are committed and pushed to `origin research`; OR A21 is still running / crashed / incomplete (report the log tail and process state, commit nothing partial); OR the A20 script md5 differs; OR the hosts are over the limits (≤11 busy processes on na-workhorse, RAM < 12 GB; builder ≤6 workers).

## Not in scope
Writing R4-A21 or R4-A20 (the next task, analyst), launching F8g, reviews, integration, board. No script edits. Never commit or push from a host.

## Commit trailer
`Gap: X-SEVERE` plus the attribution lines your issue gives you, one final block. Commit with explicit paths. Report ≤300 words: commits, A21 completion line and task count, A20 launch host/time/PID or result.
