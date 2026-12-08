#!/usr/bin/env bash
# Measure what the committed Fern goldens reach in src/, separately from what
# crozier's own tests reach: the golden-only, all-e2e and non-e2e tiers, against
# one instrumented build. What the tiers mean and how to read the split when
# choosing the next fixture is tests/fixtures/AGENTS.md ("Where the goldens are
# BLIND"); what makes the numbers honest is the docstring of
# tools/surface-census/fixtures-coverage-report.py. Neither is restated here.
#
# The one thing only this script knows: the golden tier runs first and is
# exported BEFORE the journey tier runs without an intervening clean, so the
# second export is the accumulated union — the all-e2e tier — and the corpus is
# generated once rather than twice.
#
# NOT part of `just check`: runs the committed corpus instrumented.
set -euo pipefail

script_dir="$(cd "$(dirname "$0")" && pwd)" || {
  echo "fixtures-coverage: cannot enter the directory holding $0; run it from a readable checkout" >&2
  exit 1
}
repo_root="$(cd "$script_dir/../.." && pwd)" || {
  echo "fixtures-coverage: cannot enter the repository root above $script_dir; run it from a readable checkout" >&2
  exit 1
}

invocation=("$@")
scope=""
out_dir="$repo_root/.local/fixtures-coverage"

usage() {
  cat >&2 <<'USAGE'
Usage: tools/surface-census/fixtures-coverage.sh [--no-fetch] [--out DIR] [SCOPE]

  SCOPE      cargo-nextest filter expression ANDed into every tier, to measure
             one corpus quickly, e.g. 'test(/frankfurter/) or test(/wrap/)'.
             Every tier must still select at least one test.
  --no-fetch Compatibility option; committed sources are always used.
  --out DIR  Where to write the per-tier llvm-cov JSON exports.
USAGE
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --no-fetch) : ;;
    --out)
      shift
      [ "$#" -gt 0 ] || { echo "fixtures-coverage: --out needs a directory" >&2; exit 1; }
      out_dir="$1"
      ;;
    -h | --help) usage; exit 0 ;;
    --*) echo "fixtures-coverage: unknown argument '$1'" >&2; usage; exit 1 ;;
    *)
      [ -z "$scope" ] || {
        echo "fixtures-coverage: more than one SCOPE expression was provided — combine them into one" \
             "nextest filter (for example 'test(=a) or test(=b)'), then re-run" >&2
        exit 1
      }
      scope="$1"
      ;;
  esac
  shift
done

need() { # need MESSAGE COMMAND... — the command's own words follow the message
  local message="$1" output
  shift
  if ! output="$("$@" 2>&1)"; then
    echo "fixtures-coverage: $message" >&2
    if [ -n "$output" ]; then
      printf "fixtures-coverage: '%s' said:\n%s\n" "$*" "$output" >&2
    fi
    exit 1
  fi
}

need "cargo-llvm-cov did not answer --version — run 'just bootstrap' if it is not installed, \
otherwise fix the error it reports below" \
  cargo llvm-cov --version
need "cargo-nextest did not answer --version — run 'just bootstrap' if it is not installed, \
otherwise fix the error it reports below" \
  cargo nextest --version
need "python3 is not on PATH — it renders the report (tools/surface-census/fixtures-coverage-report.py). \
Install Python 3 (apt install python3, brew install python, or uv python install) and put python3 on \
PATH, then re-run" \
  command -v python3
need "ruff is not on PATH — 'crozier generate' shells out to it, so every tier would \
fail to generate. Run 'just bootstrap'" \
  command -v ruff

# Everything below builds, runs or clears instrumented binaries, so it runs under
# the host's measurement lease: once the invocation is known to be runnable, the
# script starts itself again beneath the lease holder, which marks its children.
lease="${CROZIER_INSTRUMENTED_MEASUREMENT_LEASE:-}"
if [ "${lease%%:*}" != "$PPID" ]; then
  exec python3 "$script_dir/measurement-lease.py" fixtures-coverage "$BASH" "$0" ${invocation[@]+"${invocation[@]}"}
fi

mkdir -p "$out_dir" || {
  echo "fixtures-coverage: cannot create the output directory $out_dir — pass a writable" \
       "--out DIR, then re-run" >&2
  exit 1
}
log="$out_dir/run.log"
: >"$log" || {
  echo "fixtures-coverage: cannot write the run log $log — make $out_dir writable (and" \
       "remove anything named run.log in the way), or pass another --out DIR, then re-run" >&2
  exit 1
}

step() { # step DESCRIPTION NEXT-ACTION COMMAND...
  local description="$1" next_action="$2"
  shift 2
  if ! "$@" >>"$log" 2>&1; then
    echo "fixtures-coverage: $description failed. $next_action" >&2
    echo "--- last 40 lines of $log ---" >&2
    tail -n 40 "$log" >&2
    exit 1
  fi
}

scoped() { # scoped EXPRESSION
  if [ -n "$scope" ]; then printf '(%s) and (%s)' "$1" "$scope"; else printf '%s' "$1"; fi
}

golden_expr="$(scoped 'binary(e2e) and test(/matches_fern_output/)')"
journey_expr="$(scoped 'binary(e2e) and not test(/matches_fern_output/)')"
unit_expr="$(scoped 'not binary(e2e)')"

count_tests() { # count_tests LABEL EXPRESSION
  local label="$1" expression="$2" listing count
  if ! listing="$(cd "$repo_root" && cargo nextest list --workspace --locked -E "$expression" 2>>"$log")"; then
    echo "fixtures-coverage: cargo nextest could not resolve the $label selection" \
         "'$expression'. Fix the filter expression (see 'cargo nextest list --help')" \
         "or the SCOPE argument." >&2
    tail -n 20 "$log" >&2
    exit 1
  fi
  count="$(printf '%s' "$listing" | grep -c . || true)"
  if [ "$count" -eq 0 ]; then
    echo "fixtures-coverage: the $label selection '$expression' matched no tests," \
         "so its coverage figure would be a meaningless 0%. Widen the SCOPE argument." >&2
    exit 1
  fi
  printf '%s' "$count"
}

# The committed corpus is the golden tier's input: refuse a missing or changed
# source before anything is built or listed.
python3 "$repo_root/tools/corpus/corpus_sources.py" check
golden_tests="$(count_tests golden-only "$golden_expr")"
journey_tests="$(count_tests all-e2e "$journey_expr")"
unit_tests="$(count_tests non-e2e "$unit_expr")"
e2e_tests=$((golden_tests + journey_tests))

cd "$repo_root" || {
  echo "fixtures-coverage: cannot enter the repository root $repo_root; run it from a readable checkout" >&2
  exit 1
}

# CROZIER_REQUIRE_CORPUS turns an unfetched corpus spec from a silent skip into a
# hard failure, so the golden denominator can never quietly shrink.
export CROZIER_REQUIRE_CORPUS=1

corpus_next_action="A byte-match test failed or a corpus spec is unfetched. Run \
'just test-corpus-match' to see which, then 'just fixtures-diff <corpus>' for the diff."

# `cargo llvm-cov report` reads every instrumented binary the target directory
# holds, so a workspace test binary an earlier build left under another hash
# would add its own source's line mapping to these exports. Clearing the
# workspace's artifacts (and every profile) first means each export reads only
# what this run built; dependencies stay cached.
step "clearing stale coverage profiles and workspace binaries" \
  "Remove target/llvm-cov-target by hand and retry." \
  cargo llvm-cov clean --workspace

# The e2e suite keeps a copy of crozier per nextest run beside the build profile
# and prunes it by age alone, so one another branch built is still instrumented
# and still read by every export; the clean above does not know the directory.
pinned="${CARGO_LLVM_COV_TARGET_DIR:-${CARGO_TARGET_DIR:-$repo_root/target}/llvm-cov-target}/debug/crozier-e2e-pinned"
step "clearing pinned end-to-end binaries" \
  "Remove $pinned by hand and retry." \
  rm -rf "$pinned"

step "measuring the non-e2e tier" \
  "Run 'just test' to see the failure on its own." \
  cargo llvm-cov --locked --no-report nextest --workspace -E "$unit_expr"
step "exporting the non-e2e tier" "Retry; if it persists, upgrade cargo-llvm-cov." \
  cargo llvm-cov report --locked --json --output-path "$out_dir/non-e2e.json"

step "clearing the non-e2e profiles" \
  "Remove target/llvm-cov-target by hand and retry." \
  cargo llvm-cov clean --profraw-only

step "measuring the golden-only tier" "$corpus_next_action" \
  cargo llvm-cov --locked --no-report nextest --workspace -E "$golden_expr"
step "exporting the golden-only tier" "Retry; if it persists, upgrade cargo-llvm-cov." \
  cargo llvm-cov report --locked --json --output-path "$out_dir/golden-only.json"

# No clean here: the journey run accumulates onto the golden profiles, so the
# next export is the union — the all-e2e tier.
step "measuring the e2e journey tests" \
  "Run 'just test-e2e' to see the failure on its own." \
  cargo llvm-cov --locked --no-report nextest --workspace -E "$journey_expr"
step "exporting the all-e2e tier" "Retry; if it persists, upgrade cargo-llvm-cov." \
  cargo llvm-cov report --locked --json --output-path "$out_dir/all-e2e.json"

# JSON-encode each tier: an export path and a nextest filter expression can both
# contain any delimiter a flat string would need, so let python3 (already a hard
# dependency here) do the quoting.
tier() { # tier NAME EXPORT TESTS EXPRESSION
  python3 -c 'import json,sys; n,e,t,s=sys.argv[1:5]; print(json.dumps({"name":n,"export":e,"tests":int(t),"selection":s}))' "$@"
}

# The multi-line report goes to a file beside the exports, so a successful run
# prints one line; the reporter's own refusals still reach stderr.
report="$out_dir/report.txt"
status=0
python3 "$script_dir/fixtures-coverage-report.py" \
  --repo-root "$repo_root" \
  --golden-tier golden-only \
  --subprocess-file src/main.rs \
  --subprocess-tier golden-only \
  --subprocess-tier all-e2e \
  --tier "$(tier golden-only "$out_dir/golden-only.json" "$golden_tests" "$golden_expr")" \
  --tier "$(tier all-e2e "$out_dir/all-e2e.json" "$e2e_tests" "$(scoped 'binary(e2e)')")" \
  --tier "$(tier non-e2e "$out_dir/non-e2e.json" "$unit_tests" "$unit_expr")" \
  >"$report" || status=$?
if [ "$status" -ne 0 ]; then
  echo "fixtures-coverage: rendering the report into $report failed (the reason is above)." \
       "The per-tier llvm-cov exports are in $out_dir; fix the cause, then re-run" >&2
  exit "$status"
fi

echo "fixtures-coverage: wrote the report to $report (per-tier llvm-cov exports beside it)" >&2
