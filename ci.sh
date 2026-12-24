#!/bin/bash
# Full suite entry point (the Actions job `full-suite` runs this). The experiment owns this file.
# Every directory under runs/ is one experiment run's self-contained toy project with its own full suite
# (.savinet/tests.json "full"). They run in parallel so the job stays short however many runs exist.
set -u
# ---- phase 4: deterministic CI fault plan (see experiments/temporal-execution/phase4/ci_p4.py) ----
plan="$(git fetch -q --depth=1 origin p4-faultplan 2>/dev/null && git show FETCH_HEAD:plan.txt 2>/dev/null || true)"
git fetch -q --deepen=40 origin 2>/dev/null || true
msg="$(git log -1 --format=%s HEAD 2>/dev/null)"
anc=" $(git log --format=%H -n 40 HEAD 2>/dev/null | tr '\n' ' ') "
prhead=""; [ -n "${GITHUB_EVENT_PATH:-}" ] && prhead="$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1])).get("pull_request",{}).get("head",{}).get("sha",""))' "$GITHUB_EVENT_PATH" 2>/dev/null)"
ref="${GITHUB_HEAD_REF:-${GITHUB_REF_NAME:-}}"
s="$(printf '%s\n' "$plan" | awk '$1=="sleep"{print $2}' | tail -1)"
case "$ref" in savinet-mergeq/*) s2="$(printf '%s\n' "$plan" | awk '$1=="sleep-staging"{print $2}' | tail -1)"; [ -n "$s2" ] && s="$s2" ;; esac
[ -n "$s" ] && sleep "$s"
while read -r mode key; do
  [ "$mode" = "flake-once" ] || [ "$mode" = "fail-always" ] || continue
  kind="${key%%:*}"; sha="${key#*:}"; hit=0
  case "$kind" in
    head) { [ "$(git rev-parse HEAD)" = "$sha" ] || [ "$prhead" = "$sha" ]; } && hit=1 ;;
    staging) case "$ref" in savinet-mergeq/*) [[ "$anc" == *" $sha "* ]] && hit=1 ;; esac ;;
    main) [ "$ref" = "main" ] && [[ "$anc" == *" $sha "* ]] && hit=1 ;;
    branch) [ "${GITHUB_HEAD_REF:-}" = "$sha" ] && hit=1 ;;
    staging-pr) case "$ref" in savinet-mergeq/*) git log --format=%s -n 40 HEAD | grep -q "^staging .*: PR #$sha\$" && hit=1 ;; esac ;;
  esac
  if [ $hit = 1 ] && [ "$mode" = "fail-always" ]; then
    echo "ASSERTION FAILED: planned deterministic failure ($mode $key, attempt ${GITHUB_RUN_ATTEMPT:-1}; phase-4 fault plan)"; exit 1
  fi
  if [ $hit = 1 ] && [ "${GITHUB_RUN_ATTEMPT:-1}" = 1 ] && [[ "$msg" != "ci: fresh build"* ]]; then
    echo "FLAKY: planned transient CI failure ($mode $key, attempt ${GITHUB_RUN_ATTEMPT:-1}; phase-4 fault plan)"; exit 1
  fi
done <<< "$plan"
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
