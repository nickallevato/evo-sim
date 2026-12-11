#!/bin/sh
cd ~/projects/evo-sim
P=research/.venv/bin/python
$P -I research/checks/l5_adna_power.py main 5 research/checks/results/raw/l5b > research/checks/results/raw/l5b.out 2>&1 && \
$P -I research/checks/l5_adna_power.py analyse research/checks/results/raw/l5b > research/checks/results/raw/l5b_analysis.txt 2>&1
date -u > research/checks/results/raw/l5b.done
