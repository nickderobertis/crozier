#!/usr/bin/env bash
# Where one spec's `crozier generate` time goes: `just profile-runtime <spec> [repeat]`.
#
# Builds crozier as users get it (the release profile), runs `crozier generate
# --no-config` over <spec> into a temporary directory <repeat> times (default 5)
# with CROZIER_PROFILE set (docs/configuration.md#profiling-crozier-itself), and
# prints one table summarising the profiles: per phase, the median and minimum
# seconds across runs and the median's share of the median total; then `ruff`'s
# median spawns per run and the median, across runs, of that run's milliseconds
# per spawn. Its last line names the directory that keeps the profiles. A phase a
# run never entered counts as 0 s in that run. CROZIER_BIN names a built crozier
# to profile instead of building one, as scripts/smoke.sh takes it.
set -euo pipefail

die() {
  echo "profile-runtime: $1" >&2
  exit 1
}

[ "$#" -ge 1 ] && [ "$#" -le 2 ] || die "usage: just profile-runtime <spec> [repeat]; name an OpenAPI document, then optionally how many runs (default 5)"
spec=$1
repeat=${2:-5}
case "$repeat" in
  '' | *[!0-9]* | 0*) die "repeat must be a positive whole number, not '$repeat'; pass e.g. 5" ;;
esac
[ -f "$spec" ] || die "no OpenAPI document at '$spec'; pass the path of a spec file"

root=$(cd "$(dirname "$0")/.." && pwd)
# A native Windows crozier reads Windows paths; Git Bash's cygpath writes them.
native() {
  if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf '%s\n' "$1"; fi
}

if [ -n "${CROZIER_BIN:-}" ]; then
  bin=$CROZIER_BIN
  [ -f "$bin" ] || [ -f "$bin.exe" ] || die "CROZIER_BIN names no file ('$bin'); unset it to build the release crozier, or point it at a built one"
else
  build_log=$(mktemp)
  if ! (cd "$root" && cargo build --release --locked --bin crozier) >"$build_log" 2>&1; then
    cat "$build_log" >&2
    rm -f "$build_log"
    die "the release build failed (output above); fix it, then rerun"
  fi
  rm -f "$build_log"
  bin=$root/target/release/crozier
fi

work=$(mktemp -d 2>/dev/null || mktemp -d -t crozier-profile-runtime)
profiles=$work/profiles
mkdir -p "$profiles"
spec_path=$(native "$(cd "$(dirname "$spec")" && pwd)/$(basename "$spec")")
for run in $(seq 1 "$repeat"); do
  out=$work/out-$run
  if ! CROZIER_PROFILE=$(native "$profiles") "$bin" generate --no-config \
    --spec "$spec_path" --output "$(native "$out")" >"$work/run-$run.log" 2>&1; then
    cat "$work/run-$run.log" >&2
    die "run $run of crozier generate failed (output above); its profile is in $(native "$profiles")"
  fi
  rm -rf "$out" "$work/run-$run.log"
done

shopt -s nullglob
files=("$profiles"/crozier-profile-*.json)
[ "${#files[@]}" -eq "$repeat" ] || die "expected $repeat profiles in $(native "$profiles"), found ${#files[@]}; is CROZIER_PROFILE set elsewhere for this crozier?"

# Each profile is one line crozier writes itself (src/profile.rs), so its records
# split on the fixed punctuation below; an unexpected line fails loudly.
awk '
  function median(list, n,    sorted, i, j, t) {
    for (i = 1; i <= n; i++) sorted[i] = list[i]
    for (i = 2; i <= n; i++) {
      t = sorted[i]
      for (j = i - 1; j >= 1 && sorted[j] > t; j--) sorted[j + 1] = sorted[j]
      sorted[j + 1] = t
    }
    if (n % 2) return sorted[(n + 1) / 2]
    return (sorted[n / 2] + sorted[n / 2 + 1]) / 2
  }
  function minimum(list, n,    m, i) {
    m = list[1]
    for (i = 2; i <= n; i++) if (list[i] < m) m = list[i]
    return m
  }
  {
    runs++
    if (!match($0, /"total_seconds":[0-9.]+/)) { print "profile-runtime: no total_seconds in " FILENAME > "/dev/stderr"; bad = 1; exit 1 }
    total[runs] = substr($0, RSTART + 16, RLENGTH - 16) + 0
    rest = $0
    while (match(rest, /"name":"[a-z-]+","seconds":[0-9.]+/)) {
      record = substr(rest, RSTART, RLENGTH)
      rest = substr(rest, RSTART + RLENGTH)
      split(record, parts, "\"")
      name = parts[4]
      sub(/^:/, "", parts[7]); seconds = parts[7] + 0
      if (!(name in seen)) { seen[name] = 1; order[++phases] = name }
      at[name, runs] += seconds
    }
    spawns[runs] = 0; per_spawn[runs] = 0
    if (match($0, /"program":"ruff","spawns":[0-9]+,"seconds":[0-9.]+/)) {
      split(substr($0, RSTART, RLENGTH), parts, /[:,]/)
      spawns[runs] = parts[4] + 0
      if (spawns[runs] > 0) per_spawn[runs] = (parts[6] * 1000) / spawns[runs]
    }
  }
  END {
    if (bad) exit 1
    median_total = median(total, runs)
    printf "%-16s %12s %12s %8s\n", "phase", "median s", "min s", "share"
    for (p = 1; p <= phases; p++) {
      name = order[p]
      for (r = 1; r <= runs; r++) values[r] = at[name, r] + 0
      m = median(values, runs)
      share = median_total > 0 ? (m / median_total) * 100 : 0
      printf "%-16s %12.6f %12.6f %7.1f%%\n", name, m, minimum(values, runs), share
    }
    printf "%-16s %12.6f %12.6f %7.1f%%\n", "total", median_total, minimum(total, runs), 100
    printf "ruff: %g spawns per run (median), %.2f ms per spawn (median)\n", median(spawns, runs), median(per_spawn, runs)
  }
' "${files[@]}"
echo "profiles: $(native "$profiles")"
