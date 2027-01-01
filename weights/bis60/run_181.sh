#!/bin/sh
# One build's whole run on simulator v1.0.181 (31 Dec 2026), through bis181.py: the pre-raid search for the chain
# stopped after stage 3 (pre3), then the raid search. The raid screening does not depend on pre3 and runs beside it.
# Run from the repo root:  sh weights/bis60/run_181.sh A   (and B, in a second shell if wanted)
# Every step prints into results-v1.0.181/<mode>/<step>_<build>.log and stops the chain when it fails.
# A step that was stopped is run again by the same command; finished sims come from the cache.
B="$1"
case "$B" in A|B) ;; *) echo "usage: sh weights/bis60/run_181.sh A|B"; exit 2;; esac
R="weights/bis60/results-v1.0.181"
mkdir -p "$R/pre3" "$R/raid"
step() {  # step <mode> <command>
  echo "$(date '+%Y-%m-%d %H:%M:%S') start $2 $B $1" >> "$R/run_$B.log"
  python -I weights/bis60/bis181.py "$2" "$B" "$1" > "$R/$1/$2_$B.log" 2>&1 || { echo "$(date '+%Y-%m-%d %H:%M:%S') FAILED $2 $B $1" >> "$R/run_$B.log"; exit 1; }
  echo "$(date '+%Y-%m-%d %H:%M:%S') done  $2 $B $1" >> "$R/run_$B.log"
}
step raid screen &
SCREEN=$!
for s in screen ascend enchants packs final weights; do step pre3 "$s"; done
wait "$SCREEN" || exit 1
for s in ascend screen2 ascend2 enchants packs final weights; do step raid "$s"; done
echo "$(date '+%Y-%m-%d %H:%M:%S') ALL DONE $B" >> "$R/run_$B.log"
