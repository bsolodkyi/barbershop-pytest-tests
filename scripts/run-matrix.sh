#!/usr/bin/env bash
set -u

tag="${1:-all}"
case "$tag" in
  all|api|ui|smoke) ;;
  *) echo "Usage: bash scripts/run-matrix.sh [all|api|ui|smoke]" >&2; exit 2 ;;
esac

result=0

run_profile() {
  local profile="$1"
  shift
  local output="test-results/$profile"
  uv run --locked pytest --output "$output/artifacts" \
    --junitxml "$output/junit.xml" --html "$output/index.html" "$@" || result=1
}

if [[ "$tag" == all || "$tag" == api ]]; then
  run_profile api -m api
fi
if [[ "$tag" != api ]]; then
  marker=ui
  if [[ "$tag" == smoke ]]; then
    marker='ui and smoke'
  fi
  run_profile chromium -m "$marker" --browser chromium
  run_profile webkit-393 -m "$marker" --browser webkit --device "iPhone 14 Pro" --mobile-width 393
  run_profile webkit-440 -m "$marker" --browser webkit --device "iPhone 14 Pro" --mobile-width 440
fi

exit "$result"
