#!/bin/bash
# Full suite entry point (the Actions job `full-suite` runs this). The experiment owns this file.
# Every directory under runs/ is one experiment run's self-contained toy project with its own full suite
# (.savinet/tests.json "full"). They run in parallel so the job stays short however many runs exist.
set -u
# Phase 3, item 6a: StackAccess-like CI. Several minutes long, and occasionally flaky ON PURPOSE (a runner flake, not
# a test failure). The merge queue re-runs a red run once before it counts.
sleep "${CI_SLEEP:-150}"
if [ $((RANDOM % 4)) -eq 0 ]; then echo "FLAKY: simulated runner flake (phase-3 item 6a)"; exit 1; fi
shopt -s nullglob
pids=(); dirs=()
for d in runs/*/; do
  [ -f "$d/.savinet/tests.json" ] || continue
  full=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["full"])' "$d/.savinet/tests.json")
  ( cd "$d" && bash -c "$full" ) > "/tmp/ci-$(basename "$d").log" 2>&1 &
  pids+=($!); dirs+=("$d")
done
fail=0
for i in "${!pids[@]}"; do
  if wait "${pids[$i]}"; then echo "ok      ${dirs[$i]}"; else echo "FAILED  ${dirs[$i]}"; cat "/tmp/ci-$(basename "${dirs[$i]}").log"; fail=1; fi
done
[ ${#pids[@]} -gt 0 ] || echo "no runs yet"
exit $fail
