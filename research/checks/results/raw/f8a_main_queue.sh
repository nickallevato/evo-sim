#!/bin/sh
# F8a main, two phases (commit 8d572fa). Phase 2 starts when phase 1 exits.
cd ~/projects/evo-sim
research/.venv/bin/python -I research/checks/f8a_m505_m604.py main 4 "skip:S1|line36.8|M2000|MU1024" > research/checks/results/raw/f8a_main.out 2>&1 < /dev/null
research/.venv/bin/python -I research/checks/f8a_m505_m604.py main 2 "only:S1|line36.8|M2000|MU1024" > research/checks/results/raw/f8a_main_p2.out 2>&1 < /dev/null
research/.venv/bin/python -I research/checks/f8a_m505_m604.py analyse > research/checks/results/raw/f8a_analyse.txt 2>&1 < /dev/null
