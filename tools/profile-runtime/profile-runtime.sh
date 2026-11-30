#!/usr/bin/env bash
# Where one spec's `crozier generate` time goes: `just profile-runtime <spec> [repeat]`.
#
# Builds crozier as users get it (the release profile), runs `crozier generate
# --no-config` over <spec> into a temporary directory <repeat> times (default 5)
# with CROZIER_PROFILE set (docs/configuration.md#profiling-crozier-itself), and
# prints the table profile-summary.sh makes of the profiles. Its last line names
# the directory that keeps them. CROZIER_BIN names a built crozier to profile
# instead of building one, as scripts/smoke.sh takes it.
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

here=$(cd "$(dirname "$0")" && pwd) || die "cannot resolve this script's directory; run it as tools/profile-runtime/profile-runtime.sh"
root=$(cd "$here/../.." && pwd) || die "cannot resolve the repository root from $here"
# A native Windows crozier reads Windows paths; Git Bash's cygpath writes them.
native() {
  if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf '%s\n' "$1"; fi
}

work=$(mktemp -d 2>/dev/null) || work=$(mktemp -d -t crozier-profile-runtime) ||
  die "cannot create a temporary directory; free space in \$TMPDIR (or point TMPDIR at a writable directory) and rerun"
# Removed on any failure; kept, for the profiles, once the table is printed.
trap 'rm -rf "$work" || echo "profile-runtime: could not remove $work; delete it by hand" >&2' EXIT
profiles=$work/profiles
mkdir "$profiles" || die "cannot create $profiles; free space in \$TMPDIR and rerun"

if [ -n "${CROZIER_BIN:-}" ]; then
  bin=$CROZIER_BIN
  [ -f "$bin" ] || [ -f "$bin.exe" ] || die "CROZIER_BIN names no file ('$bin'); unset it to build the release crozier, or point it at a built one"
else
  # The release build, as `cargo install` and the published archives build it.
  if ! (cd "$root" && cargo build --release --locked --bin crozier) >"$work/build.log" 2>&1; then
    cat "$work/build.log" >&2
    die "the release build failed (output above); fix what it names, then rerun"
  fi
  bin=$root/target/release/crozier
fi

spec_dir=$(cd "$(dirname "$spec")" && pwd) || die "cannot enter the directory of '$spec'; check its permissions"
spec_path=$(native "$spec_dir/$(basename "$spec")") || die "cannot convert '$spec' to a native path; check cygpath, then rerun"
profile_dir=$(native "$profiles") || die "cannot convert $profiles to a native path; check cygpath, then rerun"
out_dir=$(native "$work/out") || die "cannot convert $work/out to a native path; check cygpath, then rerun"
for ((run = 1; run <= repeat; run++)); do
  if ! CROZIER_PROFILE=$profile_dir "$bin" generate --no-config \
    --spec "$spec_path" --output "$out_dir" >"$work/run.log" 2>&1; then
    cat "$work/run.log" >&2
    die "run $run of crozier generate failed (its output is above); fix the spec or crozier as it says, then rerun"
  fi
  rm -rf "$work/out" || die "cannot remove $work/out between runs; check its permissions"
done

shopt -s nullglob
files=("$profiles"/crozier-profile-*.json)
[ "${#files[@]}" -eq "$repeat" ] ||
  die "crozier wrote ${#files[@]} profiles over $repeat runs; point CROZIER_BIN at a crozier that writes CROZIER_PROFILE profiles, or unset it to build this tree's"
"$here/profile-summary.sh" "${files[@]}"
trap - EXIT
rm -f "$work/run.log" "$work/build.log" ||
  echo "profile-runtime: could not remove the run logs in $work (the profiles are unaffected); delete run.log and build.log there by hand" >&2
echo "profiles: $profile_dir"
