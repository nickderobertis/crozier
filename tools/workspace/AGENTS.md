# workspace

- `coverage` reports on the profiles `crozier:test` left in
  `target/llvm-cov-gate`, under the same cache key. Under a warm Nx cache with a
  cleaned target dir those profiles are gone, so it fails rather than report on
  nothing — rerun with `just test --sweep`.
- The report reads only the objects `crozier:test`'s collection built:
  `scripts/prune-instrumented-objects.mjs collect` records them and removes every
  other object cargo-llvm-cov would read (a pre-bump test binary, a reach recipe's),
  and `coverage` re-applies that record first, so a restored build cache cannot
  put one back (crozier#476). A missing record fails the same way as missing profiles.
