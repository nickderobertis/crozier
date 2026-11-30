#!/usr/bin/env bash
# The table `just profile-runtime` prints, from the `generate` profiles it names:
# `profile-summary.sh <profile.json>...`.
#
# Per phase, the median and minimum seconds across the profiles and the median's
# share of the median total; then `ruff`'s median spawns per run and the median,
# across runs, of that run's milliseconds per spawn. A phase or program a run never
# entered counts as 0 in that run, and a run that started no `ruff` adds no
# milliseconds-per-spawn figure. A median of an even count is the mean of the two
# middle values. Each file must be exactly the one-line `schema_version` 1 profile
# crozier writes (src/profile.rs): positive counts, each phase and program once.
# Any other is refused by name.
set -euo pipefail

[ "$#" -ge 1 ] || {
  echo "profile-summary: usage: profile-summary.sh <profile.json>...; name the profiles a CROZIER_PROFILE directory holds" >&2
  exit 1
}

for file in "$@"; do
  [ -f "$file" ] && [ -r "$file" ] || {
    echo "profile-summary: cannot read $file; pass the profile files CROZIER_PROFILE wrote, readable by you" >&2
    exit 1
  }
done

# llmlint: ignore[tool_output_is_signal] The table is this command's deliverable, as `crozier config`'s listing is: `just profile-runtime` exists to print it, so a quieter success would be no answer at all.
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
  BEGIN {
    num = "[0-9]+\\.[0-9]+"
    phase = "\\{\"name\":\"[a-z-]+\",\"seconds\":" num ",\"count\":[1-9][0-9]*\\}"
    spawn = "\\{\"program\":\"[a-z]+\",\"spawns\":[1-9][0-9]*,\"seconds\":" num "\\}"
    shape = "^\\{\"schema_version\":1,\"command\":\"generate\",\"total_seconds\":" num \
      ",\"phases\":\\[(" phase "(," phase ")*)?\\],\"subprocesses\":\\[(" spawn "(," spawn ")*)?\\]\\}$"
  }
  FNR == 1 { runs++ }
  function refuse(why) {
    printf "profile-summary: %s is no crozier generate profile (%s); pass only the files CROZIER_PROFILE wrote for crozier generate\n", FILENAME, why > "/dev/stderr"
    bad = 1
    exit 1
  }
  FNR > 1 { refuse("more than one line") }
  $0 !~ shape { refuse("not the schema_version 1 shape") }
  {
    split("", named)
    rest = $0
    while (match(rest, /"(name|program)":"[a-z-]+"/)) {
      key = substr(rest, RSTART, RLENGTH)
      rest = substr(rest, RSTART + RLENGTH)
      if (key in named) refuse("names " key " twice")
      named[key] = 1
    }
  }
  {
    match($0, /"total_seconds":[0-9.]+/)
    total[runs] = substr($0, RSTART + 16, RLENGTH - 16) + 0
    rest = $0
    while (match(rest, /"name":"[a-z-]+","seconds":[0-9.]+/)) {
      split(substr(rest, RSTART, RLENGTH), parts, "\"")
      rest = substr(rest, RSTART + RLENGTH)
      name = parts[4]
      sub(/^:/, "", parts[7])
      if (!(name in seen)) { seen[name] = 1; order[++phases] = name }
      at[name, runs] += parts[7]
    }
    spawns[runs] = 0
    if (match($0, /"program":"ruff","spawns":[0-9]+,"seconds":[0-9.]+/)) {
      split(substr($0, RSTART, RLENGTH), parts, /[:,]/)
      spawns[runs] = parts[4] + 0
      if (spawns[runs] > 0) per_spawn[++ruff_runs] = (parts[6] * 1000) / spawns[runs]
    }
  }
  END {
    if (bad) exit 1
    if (runs != ARGC - 1) {
      print "profile-summary: an empty file is among the profiles named; pass only the files CROZIER_PROFILE wrote for crozier generate" > "/dev/stderr"
      exit 1
    }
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
    if (ruff_runs) printf "ruff: %g spawns per run (median), %.2f ms per spawn (median)\n", median(spawns, runs), median(per_spawn, ruff_runs)
    else print "ruff: 0 spawns per run (median), no run started ruff"
  }
' "$@" || {
  echo "profile-summary: no table; fix or remove the profile the error above names, then rerun" >&2
  exit 1
}
