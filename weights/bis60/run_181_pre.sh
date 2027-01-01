#!/bin/sh
# The full-chain pre-raid search on simulator v1.0.181 (31 Dec 2026, after run_181.sh), through bis181.py mode "pre".
# Run from the repo root:  sh weights/bis60/run_181_pre.sh A   (then B; one at a time while the game is open)
# Every step prints into results-v1.0.181/pre/<step>_<build>.log and stops the chain when it fails.
# A step that was stopped is run again by the same command; finished sims come from the cache.
B="$1"
case "$B" in A|B) ;; *) echo "usage: sh weights/bis60/run_181_pre.sh A|B"; exit 2;; esac
R="weights/bis60/results-v1.0.181"
mkdir -p "$R/pre"
step() {  # step <command>
  echo "$(date '+%Y-%m-%d %H:%M:%S') start $1 $B pre" >> "$R/run_$B.log"
  python -I weights/bis60/bis181.py "$1" "$B" pre > "$R/pre/$1_$B.log" 2>&1 || { echo "$(date '+%Y-%m-%d %H:%M:%S') FAILED $1 $B pre" >> "$R/run_$B.log"; exit 1; }
  echo "$(date '+%Y-%m-%d %H:%M:%S') done  $1 $B pre" >> "$R/run_$B.log"
}
for s in screen ascend enchants packs final weights; do step "$s"; done
echo "$(date '+%Y-%m-%d %H:%M:%S') ALL DONE $B pre" >> "$R/run_$B.log"
