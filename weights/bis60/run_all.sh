#!/bin/sh
# One build's whole run on the pinned simulator: the pre-raid re-check, then the raid search (21 Dec 2026).
# Run from the repo root:  sh weights/bis60/run_all.sh A   (and B, in a second shell if wanted)
# Every step prints into results-<TAG>/<mode>/<step>_<build>.log and stops the chain when it fails.
# A step that was stopped is run again by the same command; finished sims come from the cache.
B="$1"
case "$B" in A|B) ;; *) echo "usage: sh weights/bis60/run_all.sh A|B"; exit 2;; esac
TAG=$(python -I -c "import sys; sys.path.insert(0, 'weights/bis60'); import bis; print(bis.TAG)") || exit 1
R="weights/bis60/results-$TAG"
mkdir -p "$R/pre" "$R/raid"
step() {  # step <mode> <command>
  echo "$(date '+%Y-%m-%d %H:%M:%S') start $2 $B $1" >> "$R/run_$B.log"
  python -I weights/bis60/bis.py "$2" "$B" "$1" > "$R/$1/$2_$B.log" 2>&1 || { echo "$(date '+%Y-%m-%d %H:%M:%S') FAILED $2 $B $1" >> "$R/run_$B.log"; exit 1; }
  echo "$(date '+%Y-%m-%d %H:%M:%S') done  $2 $B $1" >> "$R/run_$B.log"
}
for s in screen ascend enchants final weights; do step pre "$s"; done
for s in screen ascend screen2 ascend2 enchants final weights; do step raid "$s"; done
echo "$(date '+%Y-%m-%d %H:%M:%S') ALL DONE $B" >> "$R/run_$B.log"
