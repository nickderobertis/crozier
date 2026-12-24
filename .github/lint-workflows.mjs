// Propagate actionlint status (0 clean, 1 findings); missing tooling exits 1.
// actionlint is a local focused check. Hosted CI installs the same binary before
// the project runs; missing tooling is an error, never a silently skipped lint.
import { spawnSync } from 'node:child_process';
const run=spawnSync('actionlint',['.github/workflows/ci.yml','.github/workflows/release.yml','.github/workflows/golden-reach-base.yml','.github/workflows/ci-caches.yml','.github/workflows/visual-docs-gallery.yml','.github/workflows/visual-docs.yml','.github/workflows/budget-history.yml'],{stdio:'inherit'});
if (run.error) console.error(`actionlint unavailable: install it before github-workflows:lint (${run.error.message})`);
process.exitCode=run.status ?? 1;
