// The gate recipes' base selection and tiers, driven through the real recipes
// over a scratch repository: which base the affected tier keys off, that a
// hostile or unresolvable NX_BASE runs nothing, and that `--sweep` runs all.
// The scratch projects define only `test`, whose marker file shows exactly
// which projects the tier selected and ran.
import assert from "node:assert/strict";
import { test } from "node:test";
import { chmodSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, symlinkSync, unlinkSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { spawnSync } from "node:child_process";
import { taskTimings } from "../../ci/gate-timing.mjs";
import { NX_DEFAULT_PARALLEL } from "../../ci/gate.mjs";
import { commitChange, git, just, project, ran, REPO, scratchWorkspace, write } from "./support.mjs";

test("with NX_BASE unset the affected tier keys off the merge base with origin/main", (t) => {
  const root = scratchWorkspace(t);
  const base = git(root, "rev-parse", "HEAD");
  commitChange(root, "a/src.txt", "a changed\n");

  const run = just(root, ["check"], { NX_BASE: undefined });

  assert.equal(run.status, 0, run.output);
  assert.match(run.stdout, new RegExp(`affected tier against ${base.slice(0, 12)} \\(merge base with origin/main\\)`));
  assert.match(run.stdout, /gate: projects: a\n/);
  assert.ok(ran(root, "a"), run.output);
  assert.ok(!ran(root, "b"), "b was not changed, so its test must not run");
});

test("NX_BASE set to a commit SHA is the affected base", (t) => {
  const root = scratchWorkspace(t);
  const afterA = commitChange(root, "a/src.txt", "a changed\n");
  commitChange(root, "b/src.txt", "b changed\n");

  const run = just(root, ["check"], { NX_BASE: afterA });

  assert.equal(run.status, 0, run.output);
  assert.match(run.stdout, new RegExp(`affected tier against ${afterA.slice(0, 12)} \\(NX_BASE=${afterA}\\)`));
  assert.match(run.stdout, /gate: projects: b\n/);
  assert.ok(ran(root, "b") && !ran(root, "a"), run.output);
});

test("NX_BASE set to a branch name is the affected base", (t) => {
  const root = scratchWorkspace(t);
  const afterA = commitChange(root, "a/src.txt", "a changed\n");
  git(root, "branch", "release/base", afterA);
  commitChange(root, "b/src.txt", "b changed\n");

  const run = just(root, ["check"], { NX_BASE: "release/base" });

  assert.equal(run.status, 0, run.output);
  assert.match(run.stdout, new RegExp(`affected tier against ${afterA.slice(0, 12)} \\(NX_BASE=release/base\\)`));
  assert.match(run.stdout, /gate: projects: b\n/);
  assert.ok(ran(root, "b") && !ran(root, "a"), run.output);
});

test("a change not yet committed, staged or not, or a new file, is affected too", (t) => {
  const root = scratchWorkspace(t);
  write(root, { "a/src.txt": "a edited, unstaged\n" });
  const unstaged = just(root, ["check"], { NX_BASE: undefined });
  assert.equal(unstaged.status, 0, unstaged.output);
  assert.match(unstaged.stdout, /gate: projects: a\n/);
  assert.ok(ran(root, "a") && !ran(root, "b"), unstaged.output);

  git(root, "checkout", "--", "a/src.txt");
  rmSync(join(root, "ran-a"), { force: true });
  write(root, { "b/new.txt": "untracked\n" });
  const untracked = just(root, ["check"], { NX_BASE: undefined });
  assert.equal(untracked.status, 0, untracked.output);
  assert.match(untracked.stdout, /gate: projects: b\n/);
  assert.ok(ran(root, "b") && !ran(root, "a"), untracked.output);

  rmSync(join(root, "b", "new.txt"));
  rmSync(join(root, "ran-b"), { force: true });
  write(root, { "a/src.txt": "a edited, staged\n" });
  git(root, "add", "a/src.txt");
  const staged = just(root, ["check"], { NX_BASE: undefined });
  assert.equal(staged.status, 0, staged.output);
  assert.match(staged.stdout, /gate: projects: a\n/);
  assert.ok(ran(root, "a") && !ran(root, "b"), staged.output);
});

test("an inherited NX_HEAD never moves the affected tier's head off the checkout", (t) => {
  const root = scratchWorkspace(t);
  const afterA = commitChange(root, "a/src.txt", "a changed\n");
  commitChange(root, "b/src.txt", "b changed\n");

  // Read as Nx reads it, NX_HEAD=afterA against NX_BASE=afterA would leave
  // nothing affected, and b's change would never be tested.
  const run = just(root, ["check"], { NX_BASE: afterA, NX_HEAD: afterA });

  assert.equal(run.status, 0, run.output);
  assert.match(run.stdout, /gate: projects: b\n/);
  assert.ok(ran(root, "b") && !ran(root, "a"), run.output);
});

test("NX_BASE that is neither a ref name nor a SHA fails closed and runs no target", (t) => {
  const root = scratchWorkspace(t);
  commitChange(root, "a/src.txt", "a changed\n");

  for (const hostile of ["main;touch pwned", "$(touch pwned)", "HEAD~1", "a b"]) {
    const run = just(root, ["check"], { NX_BASE: hostile });
    assert.equal(run.status, 2, `${hostile}: ${run.output}`);
    assert.match(run.stderr, /NX_BASE '.*' is neither a plain ref name nor a commit SHA; no target ran/);
  }
  assert.ok(!ran(root, "a") && !ran(root, "b"));
  assert.ok(!git(root, "status", "--porcelain", "--ignored").includes("pwned"));
});

test("NX_BASE naming no commit in the checkout fails closed and runs no target", (t) => {
  const root = scratchWorkspace(t);
  commitChange(root, "a/src.txt", "a changed\n");

  for (const missing of ["no-such-branch", "0123456789abcdef0123456789abcdef01234567"]) {
    const run = just(root, ["check"], { NX_BASE: missing });
    assert.equal(run.status, 1, run.output);
    assert.match(run.stderr, new RegExp(`NX_BASE '${missing}' does not name a commit in this checkout; no target ran`));
  }
  assert.ok(!ran(root, "a") && !ran(root, "b"));
});

test("with no origin/main and no NX_BASE the affected tier refuses rather than guessing", (t) => {
  const root = scratchWorkspace(t);
  git(root, "update-ref", "-d", "refs/remotes/origin/main");

  const run = just(root, ["check"], { NX_BASE: undefined });

  assert.equal(run.status, 1, run.output);
  assert.match(run.stderr, /no merge base between HEAD and origin\/main/);
  assert.ok(!ran(root, "a") && !ran(root, "b"));
});

test("--sweep runs every project's targets whatever changed", (t) => {
  const root = scratchWorkspace(t);

  const run = just(root, ["check", "--sweep"]);

  assert.equal(run.status, 0, run.output);
  assert.match(run.stdout, /broader tier \(--sweep\)/);
  assert.ok(ran(root, "a") && ran(root, "b"), run.output);
});

test("a promoted project leaves the affected tier unless --projects names it", (t) => {
  const root = scratchWorkspace(t);
  commitChange(root, "b/project.json", JSON.stringify({
    name: "b", tags: ["type:tooling", "tier:promoted"],
    targets: { test: { command: "node -e \"require('fs').writeFileSync('ran-b', '')\"" } },
  }));

  const skipped = just(root, ["check"]);
  assert.equal(skipped.status, 0, skipped.output);
  assert.match(skipped.stdout, /promoted, run by their own lane steps: b/);
  assert.ok(!ran(root, "b"));

  const named = just(root, ["check", "--projects=b"]);
  assert.equal(named.status, 0, named.output);
  assert.ok(ran(root, "b"), named.output);
});

test("--every-project takes both projects with no base to resolve, keeps the cache, and refuses --sweep", (t) => {
  const root = scratchWorkspace(t);
  git(root, "remote", "remove", "origin");
  const run = just(root, ["check", "--every-project"]);
  assert.equal(run.status, 0, run.output);
  assert.match(run.stdout, /every project \(--every-project\), through the cache/);
  assert.match(run.stdout, /gate: projects: a, b/);
  assert.ok(ran(root, "a") && ran(root, "b"));
  const both = just(root, ["check", "--every-project", "--sweep"]);
  assert.equal(both.status, 2, both.output);
  assert.match(both.stderr, /--sweep skips the cache and --every-project keeps it/);
});

test("--sweep runs a promoted project without --projects naming it", (t) => {
  const root = scratchWorkspace(t);
  commitChange(root, "b/project.json", JSON.stringify({
    name: "b", tags: ["type:tooling", "tier:promoted"],
    targets: { test: { command: "node -e \"require('fs').writeFileSync('ran-b', '')\"" } },
  }));

  const run = just(root, ["check", "--sweep"]);

  assert.equal(run.status, 0, run.output);
  assert.match(run.stdout, /gate: projects: a, b\n/);
  assert.doesNotMatch(run.stdout, /promoted, run by their own CI legs/);
  assert.ok(ran(root, "a") && ran(root, "b"), run.output);
});

test("an unknown argument or project is refused before anything runs", (t) => {
  const root = scratchWorkspace(t);
  for (const args of [["check", "--sweap"], ["check", "--projects=nope"], ["check", "--targets=te;st"]]) {
    const run = just(root, args);
    assert.equal(run.status, 2, `${args}: ${run.output}`);
  }
  assert.ok(!ran(root, "a") && !ran(root, "b"));
  // A switch given a value is refused, not read as set: `--plan=false` would
  // otherwise run nothing, and `--sweep=false` would sweep.
  for (const flag of ["--plan", "--sweep", "--every-project"]) {
    const run = just(root, ["check", `${flag}=false`]);
    assert.equal(run.status, 2, run.output);
    assert.match(run.output, new RegExp(`${flag} takes no value, not 'false'`));
  }
  assert.ok(!ran(root, "a") && !ran(root, "b"));
});

test("--platform holds the selection to what a project's own tags owe that platform", (t) => {
  const root = scratchWorkspace(t);
  write(root, { "a/project.json": project("a", { tags: ["type:tooling", "platform:linux"] }), "b/project.json": project("b", { tags: ["type:tooling", "platform:linux", "platform:macos"] }) });
  commitChange(root, "a/src.txt", "a changed\n");
  commitChange(root, "b/src.txt", "b changed\n");
  const base = git(root, "rev-parse", "origin/main");
  const selected = (platform) => /gate: projects: (.*)\n/.exec(just(root, ["check", "--plan", `--platform=${platform}`], { NX_BASE: base }).stdout)[1];
  assert.equal(selected("linux"), "a, b");
  assert.equal(selected("macos"), "b");
  assert.equal(selected("windows"), "(none)");
  const host = { linux: "a, b", darwin: "b", win32: "(none)" }[process.platform];
  assert.equal(selected("host"), host);
  const untagged = just(root, ["check", "--plan", "--sweep", "--projects=a", "--platform=windows"]);
  assert.match(untagged.stdout, /gate: projects: \(none\)/);
  const refused = just(root, ["check", "--plan", "--platform=solaris"], { NX_BASE: base });
  assert.equal(refused.status, 2, refused.output);
  assert.match(refused.stderr, /--platform takes host, linux, macos or windows, not 'solaris'/);
});

test("--plan prints the selection and the command, and runs nothing", (t) => {
  const root = scratchWorkspace(t);
  commitChange(root, "a/src.txt", "a changed\n");

  const run = just(root, ["check", "--plan"], { NX_BASE: undefined });

  assert.equal(run.status, 0, run.output);
  assert.match(run.stdout, /gate: projects: a\n/);
  assert.match(run.stdout, /gate: would run: nx run-many --targets=format,lint,typecheck,test,build,coverage,budgets,supply-chain,doc --projects=a /);
  assert.ok(!ran(root, "a") && !ran(root, "b"));
});

// A stand-in `nx` in place of the scratch workspace's linked install: `graph
// --file=` writes `graph`, and `show projects --affected` prints `affected`.
function standInNx(root, graph, affected) {
  // Unlink, never recurse: the link leads to this checkout's own install.
  unlinkSync(join(root, "node_modules"));
  mkdirSync(join(root, "node_modules", ".bin"), { recursive: true });
  const script = join(root, "node_modules", ".bin", "nx");
  writeFileSync(script, `#!/usr/bin/env node
const fs = require("fs");
const file = process.argv.find((arg) => arg.startsWith("--file="));
if (file) fs.writeFileSync(file.slice("--file=".length), ${JSON.stringify(JSON.stringify({ graph }))});
else process.stdout.write(${JSON.stringify(JSON.stringify(affected))});
`, { mode: 0o755 });
}

test("an Nx answer of the wrong shape stops the gate before any target runs", { skip: process.platform === "win32" }, (t) => {
  const good = { nodes: { a: { data: { root: "a", tags: ["type:tooling"] } } }, dependencies: {} };
  for (const [graph, affected, message] of [
    [{ nodes: { a: { data: { tags: [1] } } } }, ["a"], /nodes are not projects with string tags/],
    [{ nodes: "a" }, ["a"], /nodes are not projects with string tags/],
    [{ nodes: { a: { data: { root: "a" } } } }, ["a"], /nodes are not projects with string tags/],
    [{ nodes: { a: null } }, ["a"], /nodes are not projects with string tags/],
    [good, { a: true }, /answered \{"a":true\}, not a list of this graph's projects/],
    [good, ["a", "ghost"], /answered \["ghost"\], not a list of this graph's projects/],
    // A name that is not a string is refused, not coerced to the project it spells.
    [good, [["a"]], /answered \[\["a"\]\], not a list of this graph's projects/],
  ]) {
    const root = scratchWorkspace(t);
    commitChange(root, "a/src.txt", "a changed\n");
    standInNx(root, graph, affected);
    const run = just(root, ["check"], { NX_BASE: undefined });
    assert.equal(run.status, 1, run.output);
    assert.match(run.stderr, message);
    assert.match(run.stderr, /just bootstrap/);
    assert.doesNotMatch(run.stderr, /TypeError/);
    assert.ok(!ran(root, "a") && !ran(root, "b"));
  }
});

test("a project name that is no name --projects takes stops the gate before any target runs", { skip: process.platform === "win32" }, (t) => {
  // It would reach Nx's command line, which Windows runs through a shell.
  // A tag selector is list syntax, never a project's name.
  for (const name of ["a&calc", "tag:x", "a,b"]) {
    const root = scratchWorkspace(t);
    commitChange(root, "a/src.txt", "a changed\n");
    standInNx(root, { nodes: { [name]: { data: { root: "a", tags: [] } } }, dependencies: {} }, ["a"]);
    const run = just(root, ["check"], { NX_BASE: undefined });
    assert.equal(run.status, 1, run.output);
    assert.match(run.stderr, new RegExp(`names project\\(s\\) \\[${JSON.stringify(name)}\\], which are not project names`));
    assert.match(run.stderr, /rename the project in its project.json/);
    assert.ok(!ran(root, "a") && !ran(root, "b"));
  }
});

test("a missing Nx or a failing target exits 1, apart from an invocation error's 2", (t) => {
  const root = scratchWorkspace(t);
  commitChange(root, "a/project.json", project("a", { targets: { test: { command: "node -e \"process.exit(3)\"" } } }));
  const failed = just(root, ["check", "--projects=a"]);
  assert.equal(failed.status, 1, failed.output);
  assert.match(failed.stderr, /a target failed/);

  // Unlink, never recurse: the link leads to this checkout's own install.
  unlinkSync(join(root, "node_modules"));
  const missing = just(root, ["check", "--sweep"]);
  assert.equal(missing.status, 1, missing.output);
  assert.match(missing.stderr, /Nx is not installed/);
  assert.match(missing.stderr, /just bootstrap/);
  assert.ok(!ran(root, "a") && !ran(root, "b"));
});

test("a failing target's whole output reaches a slow reader before the gate exits", { skip: process.platform === "win32" }, (t) => {
  // CI reads the gate through a pipe that holds one buffer (64 KiB on Linux).
  // A reader slower than the gate must still get the whole replay of the run's
  // log, not the first buffer of it. The target exits only once its own output
  // has drained, so the log is past one buffer whatever the load — and only
  // just past it on macOS, where Nx kept 65,904 bytes of this run's log.
  const root = scratchWorkspace(t);
  const noisy = "node -e \"process.stdout.write(Array.from({ length: 4000 }, (_, i) => 'line ' + i + ' ' + '.'.repeat(60) + '\\\\n').join(''), () => process.exit(3))\"";
  commitChange(root, "a/project.json", project("a", { targets: { test: { command: noisy } } }));
  const env = { ...process.env, NX_DAEMON: "false", NX_NO_CLOUD: "true" };
  delete env.NX_SKIP_NX_CACHE;
  // Nx supplies FORCE_COLOR to its tests while the host sets NO_COLOR. Node
  // emits their conflict warning asynchronously before the captured replay.
  // This journey measures replay drainage, so isolate its startup diagnostics.
  delete env.FORCE_COLOR;
  const slow = spawnSync("sh", ["-c", "just check --projects=a 2>&1 >/dev/null | { sleep 2; cat; }"], { cwd: root, env, encoding: "utf8" });
  const log = /gate: a target failed \(full output above and in (\S+)\)/.exec(slow.stdout);
  assert.ok(log, slow.stdout.slice(-2000));
  const replay = readFileSync(log[1], "utf8");
  assert.ok(replay.length > 64 * 1024, `the run's log holds ${replay.length} bytes`);
  assert.ok(slow.stdout.startsWith(replay), `${slow.stdout.length} of the log's ${replay.length} bytes reached the reader; received prefix=${JSON.stringify(slow.stdout.slice(0,600))}; log prefix=${JSON.stringify(replay.slice(0,600))}`);
});

test("--projects=tag:<tag> selects that tag's carriers and --exclude drops one, in either tier", (t) => {
  const root = scratchWorkspace(t);
  write(root, {
    "a/project.json": project("a", { tags: ["type:tooling", "lang:rust"] }),
    "b/project.json": project("b", { tags: ["type:tooling", "lang:python"] }),
  });
  git(root, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "--quiet", "-am", "tag a and b");

  // Both projects changed since origin/main, so the affected tier reaches both
  // and the selection alone decides what runs, as it does under --sweep.
  for (const tier of [[], ["--sweep"]]) {
    for (const name of ["a", "b"]) rmSync(join(root, `ran-${name}`), { force: true });
    const tagged = just(root, ["check", ...tier, "--projects=tag:lang:python"], { NX_BASE: undefined });
    assert.equal(tagged.status, 0, tagged.output);
    assert.match(tagged.stdout, tier.length ? /gate: broader tier/ : /gate: affected tier against/);
    assert.match(tagged.stdout, /gate: projects: b\n/);
    assert.ok(ran(root, "b") && !ran(root, "a"), tagged.output);

    rmSync(join(root, "ran-b"), { force: true });
    const excluded = just(root, ["check", ...tier, "--exclude=b"], { NX_BASE: undefined });
    assert.equal(excluded.status, 0, excluded.output);
    assert.match(excluded.stdout, /gate: projects: a\n/);
    assert.ok(ran(root, "a") && !ran(root, "b"), excluded.output);

    const none = just(root, ["check", ...tier, "--projects=tag:lang:go"], { NX_BASE: undefined });
    assert.equal(none.status, 2, none.output);
    assert.match(none.stderr, /no project carries the tag 'lang:go'/);
  }
});

test("--sweep reruns a target the affected tier replays from cache, nested Nx included", (t) => {
  const root = scratchWorkspace(t);
  const marker = (name) => `node -e "require('fs').writeFileSync('ran-${name}', '')"`;
  write(root, {
    // `a`'s test is cached; `n`'s runs `a`'s through a nested Nx, as a target can.
    "a/project.json": JSON.stringify({ name: "a", tags: ["type:tooling"],
      targets: { test: { command: marker("a"), cache: true, inputs: ["default"] } } }),
    "n/project.json": JSON.stringify({ name: "n", tags: ["type:tooling"],
      targets: { test: { command: "node node_modules/nx/dist/bin/nx.js run a:test --outputStyle=static", cache: false } } }),
  });
  git(root, "-c", "user.name=t", "-c", "user.email=t@example.com", "add", "-A");
  git(root, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "--quiet", "-m", "cache a");

  const warm = just(root, ["check", "--projects=a"], { NX_BASE: undefined });
  assert.equal(warm.status, 0, warm.output);
  assert.ok(ran(root, "a"), warm.output);
  rmSync(join(root, "ran-a"));
  const replayed = just(root, ["check", "--projects=a"], { NX_BASE: undefined });
  assert.equal(replayed.status, 0, replayed.output);
  assert.ok(!ran(root, "a"), "the affected tier was meant to replay a from cache, not rerun it");

  const swept = just(root, ["check", "--sweep", "--projects=a"]);
  assert.equal(swept.status, 0, swept.output);
  assert.ok(ran(root, "a"), `the sweep replayed a from cache: ${swept.output}`);
  rmSync(join(root, "ran-a"));
  // Outside the sweep the nested Nx replays a from cache, so the rerun below
  // is the sweep's doing.
  const nestedReplay = just(root, ["check", "--projects=n"], { NX_BASE: undefined });
  assert.equal(nestedReplay.status, 0, nestedReplay.output);
  assert.ok(!ran(root, "a"), `the nested Nx was meant to replay a from cache: ${nestedReplay.output}`);
  const nested = just(root, ["check", "--sweep", "--projects=n"]);
  assert.equal(nested.status, 0, nested.output);
  assert.ok(ran(root, "a"), `the nested Nx under --sweep replayed a from cache: ${nested.output}`);
});

test("the gate loads Nx's plugins in its own process, not in workers that a busy runner can starve", (t) => {
  const root = scratchWorkspace(t);
  write(root, {
    "a/record.cjs": "require('fs').writeFileSync('isolate-plugins', String(process.env.NX_ISOLATE_PLUGINS))\n",
    "a/project.json": JSON.stringify({ name: "a", tags: ["type:tooling"], targets: { test: { command: "node a/record.cjs" } } }),
  });
  commitChange(root, "a/src.txt", "a changed\n");

  const run = just(root, ["check"], { NX_BASE: undefined, NX_ISOLATE_PLUGINS: undefined });

  assert.equal(run.status, 0, run.output);
  assert.equal(readFileSync(join(root, "isolate-plugins"), "utf8"), "false", run.output);
});

test("the gate hands every pytest the options that print each case's durations, after the caller's own", (t) => {
  const root = scratchWorkspace(t);
  write(root, {
    "a/record.cjs": "require('fs').appendFileSync('pytest-addopts', `${process.env.PYTEST_ADDOPTS}\\n`)\n",
    "a/project.json": JSON.stringify({ name: "a", tags: ["type:tooling"], targets: { test: { command: "node a/record.cjs", cache: false } } }),
  });
  commitChange(root, "a/src.txt", "a changed\n");

  const bare = just(root, ["check"], { NX_BASE: undefined, PYTEST_ADDOPTS: undefined });
  const set = just(root, ["check"], { NX_BASE: undefined, PYTEST_ADDOPTS: "-p no:cacheprovider" });

  assert.equal(bare.status, 0, bare.output);
  assert.equal(set.status, 0, set.output);
  assert.equal(readFileSync(join(root, "pytest-addopts"), "utf8"), "--durations=0 --durations-min=0\n-p no:cacheprovider --durations=0 --durations-min=0\n");
});

test("the gate's log is what ci-profile reads: each target's seconds and every case its runner printed", (t) => {
  const root = scratchWorkspace(t);
  write(root, {
    "a/cases.test.mjs": "import { test } from 'node:test';\ntest('a first case', () => {});\ntest('a second case', () => {});\n",
    "a/project.json": JSON.stringify({ name: "a", tags: ["type:tooling"], targets: { test: { command: "node --test a/cases.test.mjs" } } }),
  });
  commitChange(root, "a/src.txt", "a changed\n");

  // The test runner's own context would make the target's runner report to this one.
  const run = just(root, ["check"], { NX_BASE: undefined, NODE_TEST_CONTEXT: undefined });
  assert.equal(run.status, 0, run.output);
  const log = /output in (.+gate-\d+\.log)\)/.exec(run.stdout)?.[1];
  assert.ok(log, run.output);
  const read = spawnSync(process.execPath, [join(REPO, "tools/ci-profile/ci-profile.mjs"), "local", log], { encoding: "utf8" });

  assert.equal(read.status, 0, read.stderr);
  const lane = JSON.parse(read.stdout).lanes[0];
  assert.deepEqual(lane.targets.map(({ target, status, cached }) => ({ target, status, cached })), [{ target: "a:test", status: "success", cached: false }]);
  assert.deepEqual(lane.cases.map((c) => [c.target, c.case]).sort(), [["a:test", "a first case"], ["a:test", "a second case"]]);
  assert.ok(lane.cases.every((c) => c.seconds > 0), read.stdout);
  assert.deepEqual(lane.missing, []);
});

test("a pytest the gate runs prints every case's seconds, which ci-profile reads and reconciles", (t) => {
  const root = scratchWorkspace(t);
  // pytest from this repository's own locked workspace, run where the target runs.
  const pytest = `uv run --locked --all-packages --project ${JSON.stringify(REPO)} pytest -p no:cacheprovider a/cases_test.py`;
  write(root, {
    "a/cases_test.py": "import pytest\n\ndef test_passes():\n    pass\n\n@pytest.mark.parametrize('n', [1, 2])\ndef test_each(n):\n    assert n\n\n@pytest.mark.skip(reason='kept for the count')\ndef test_skipped():\n    pass\n",
    "a/project.json": JSON.stringify({ name: "a", tags: ["type:tooling"], targets: { test: { command: pytest } } }),
  });
  commitChange(root, "a/src.txt", "a changed\n");

  const run = just(root, ["check"], { NX_BASE: undefined, PYTEST_ADDOPTS: undefined });
  assert.equal(run.status, 0, run.output);
  const log = /output in (.+gate-\d+\.log)\)/.exec(run.stdout)?.[1];
  assert.ok(log, run.output);
  const read = spawnSync(process.execPath, [join(REPO, "tools/ci-profile/ci-profile.mjs"), "local", log], { encoding: "utf8" });

  assert.equal(read.status, 0, read.stderr);
  const lane = JSON.parse(read.stdout).lanes[0];
  assert.deepEqual(lane.cases.map((c) => c.case).sort(), ["a/cases_test.py::test_each[1]", "a/cases_test.py::test_each[2]", "a/cases_test.py::test_passes", "a/cases_test.py::test_skipped"]);
  assert.ok(lane.cases.every((c) => c.target === "a:test" && c.seconds >= 0), read.stdout);
  assert.deepEqual(lane.missing, []);
});

// A rustup that records each call, and whether a target had already run by then.
function standInRustup(root, { fail = false } = {}) {
  const bin = join(root, "stand-in-bin");
  mkdirSync(bin);
  writeFileSync(join(bin, "rustup"), `#!/bin/sh
ls ran-* >/dev/null 2>&1 && after=after-a-target || after=before-any-target
echo "rustup $* ($after)" >> rustup-calls
${fail ? "echo 'error: could not download file from static.rust-lang.org' >&2; exit 1" : "echo 'info: the active toolchain is installed' >&2"}
`, { mode: 0o755 });
  return { PATH: `${bin}:${process.env.PATH}`, NX_BASE: undefined };
}

const rustupCalls = (root) => (existsSync(join(root, "rustup-calls")) ? readFileSync(join(root, "rustup-calls"), "utf8") : "");

test("the gate installs the pinned Rust toolchain once, before any target can race to", { skip: process.platform === "win32" }, (t) => {
  const root = scratchWorkspace(t);
  write(root, { ".gitignore": "/node_modules\n/.nx\nran-*\nrustup-calls\nstand-in-bin\n" });
  commitChange(root, "rust-toolchain.toml", "[toolchain]\nchannel = \"1.96.0\"\n");
  const env = standInRustup(root);

  const run = just(root, ["check", "--sweep"], env);

  assert.equal(run.status, 0, run.output);
  assert.ok(ran(root, "a") && ran(root, "b"), run.output);
  assert.equal(rustupCalls(root), "rustup toolchain install --no-self-update (before-any-target)\n");
  const log = readFileSync(/output in (\S+)\)/.exec(run.stdout)[1], "utf8");
  assert.match(log, /^\$ rustup toolchain install --no-self-update\ninfo: the active toolchain is installed\n\$ nx run-many/);

  // --plan runs nothing, and a checkout pinning no toolchain needs none.
  rmSync(join(root, "rustup-calls"));
  assert.equal(just(root, ["check", "--sweep", "--plan"], env).status, 0);
  git(root, "rm", "--quiet", "rust-toolchain.toml");
  assert.equal(just(root, ["check", "--sweep"], env).status, 0);
  assert.equal(rustupCalls(root), "");
});

test("a toolchain that will not install stops the gate before any target runs", { skip: process.platform === "win32" }, (t) => {
  const root = scratchWorkspace(t);
  write(root, { ".gitignore": "/node_modules\n/.nx\nran-*\nrustup-calls\nstand-in-bin\n" });
  commitChange(root, "rust-toolchain.toml", "[toolchain]\nchannel = \"1.96.0\"\n");

  const run = just(root, ["check", "--sweep"], standInRustup(root, { fail: true }));

  assert.equal(run.status, 1, run.output);
  assert.match(run.stderr, /error: could not download file from static\.rust-lang\.org/);
  assert.match(run.stderr, /could not install the Rust toolchain rust-toolchain\.toml pins .*; no target ran/);
  assert.match(run.stderr, /rustup self update/);
  assert.ok(!ran(root, "a") && !ran(root, "b"), run.output);
});

for (const exit of [0, 1]) {
  test(`task timings survive exit ${exit} without repeating the task`, (t) => {
    const root = scratchWorkspace(t);
    write(root, {
      "a/project.json": project("a", { targets: { test: { command: `node once.cjs ${exit}` } } }),
      "once.cjs": "const fs = require('fs'); fs.appendFileSync('ran-a', 'once\\n'); process.exit(Number(process.argv[2]));",
    });
    const run = just(root, ["test", "--sweep", "--projects=a"]);
    assert.equal(run.status, exit, run.output);
    assert.equal(readFileSync(join(root, "ran-a"), "utf8"), "once\n");
    assert.match(run.output, /gate: task a:test: [0-9.]+s \((success|failure)\)/);
    const log = run.output.match(/(?:output in |and in )([^\s)]+\.log)/)?.[1];
    assert.ok(log, run.output);
    assert.match(readFileSync(log, "utf8"), /gate: task a:test:/);
  });
}

for (const damage of ['missing', 'malformed', 'invalid', 'invalid-event']) for (const exit of [0, 1]) {
  test(`gate retains exit ${exit} and diagnoses ${damage} telemetry`, { skip: process.platform === 'win32' }, (t) => {
    const root = scratchWorkspace(t);
    // Forward every call to the installed Nx, then damage only its telemetry.
    // Both the gate and target still execute their real subprocess boundaries.
    unlinkSync(join(root, 'node_modules'));
    mkdirSync(join(root, 'node_modules', '.bin'), { recursive: true });
    symlinkSync(join(REPO, 'node_modules', 'nx'), join(root, 'node_modules', 'nx'), 'junction');
    const wrapper = `#!/usr/bin/env node
const { spawnSync } = require('node:child_process');
const fs = require('node:fs');
const run = spawnSync(process.execPath, [${JSON.stringify(join(REPO, 'node_modules', 'nx', 'dist', 'bin', 'nx.js'))}, ...process.argv.slice(2)], { stdio: 'inherit', env: process.env });
if (process.argv[2] === 'run-many') {
  const profile = process.env.NX_PROFILE;
  ${damage === 'missing' ? "fs.unlinkSync(profile);" : `fs.writeFileSync(profile, ${JSON.stringify(damage === 'malformed' ? '{' : damage === 'invalid-event' ? '[{"ph":"X","name":"a:test","dur":"wrong","args":{"status":"success"}}]' : '{}')});`}
}
process.exit(run.status ?? 1);
`;
    writeFileSync(join(root, 'node_modules', '.bin', 'nx'), wrapper);
    chmodSync(join(root, 'node_modules', '.bin', 'nx'), 0o755);
    write(root, {
      'a/project.json': project('a', { targets: { test: { command: `node once.cjs ${exit}` } } }),
      'once.cjs': "require('fs').appendFileSync('ran-a', 'once'); process.exit(Number(process.argv[2]));",
    });
    const run = just(root, ['test', '--sweep', '--projects=a']);
    assert.equal(run.status, exit, run.output);
    assert.equal(readFileSync(join(root, 'ran-a'), 'utf8'), 'once');
    assert.match(run.stderr, /gate: task timings unavailable:/);
    assert.doesNotMatch(run.stdout, /task timings unavailable/);
    const log = run.output.match(/(?:output in |and in )([^\s)]+\.log)/)?.[1];
    assert.ok(log, run.output);
    assert.match(readFileSync(log, 'utf8'), /task timings unavailable:/);
  });
}


test('gate emits exact profile conversion and cache-replay status without executing again', (t) => {
  const root = scratchWorkspace(t);
  write(root, { 'a/project.json': project('a', { targets: { test: { cache:true, command:"node -e \"require('fs').appendFileSync('ran-a','once')\"" } } }) });
  commitChange(root,'a/src.txt','changed');
  const first = just(root,['test','--projects=a'],{NX_BASE:undefined});
  assert.equal(first.status,0,first.output);
  const firstLog = first.output.match(/output in ([^\s)]+\.log)/)[1];
  const profile = JSON.parse(readFileSync(firstLog.replace(/\.log$/,'.profile.json'),'utf8'));
  const event = profile.find((e) => e.ph === 'X' && e.name === 'a:test');
  assert.ok(first.stdout.includes(`gate: task a:test: ${(event.dur/1000000).toFixed(3)}s (${event.args.status})`));
  assert.deepEqual(taskTimings([{ph:'X',name:'a:test',dur:1500000,args:{status:'success'}}]),[{name:'a:test',seconds:1.5,status:'success'}]);
  // Select a on both calls while leaving its target inputs unchanged.
  const second = just(root,['test','--projects=a'],{NX_BASE:undefined});
  assert.equal(second.status,0,second.output);
  assert.match(second.stdout,/gate: task a:test: [0-9.]+s \((local-cache|local-cache-kept-existing|remote-cache)\)/);
  assert.equal(readFileSync(join(root,'ran-a'),'utf8'),'once');
});

test("an Nx panic reruns the targets once, and only that run's status decides", (t) => {
  const root = scratchWorkspace(t);
  // Nx itself is the one thing doubled, and only its first `run-many` calls, because no input
  // provokes the panic: everything else, the rerun included, is the real Nx.
  rmSync(join(root, "node_modules"), { recursive: true, force: true });
  mkdirSync(join(root, "node_modules/.bin"), { recursive: true });
  for (const entry of readdirSync(join(REPO, "node_modules"))) {
    if (entry !== ".bin") symlinkSync(join(REPO, "node_modules", entry), join(root, "node_modules", entry), "junction");
  }
  const stub = join(root, "node_modules/.bin/nx-stub.cjs");
  writeFileSync(stub, `const fs = require("fs");
const { spawnSync } = require("child_process");
const args = process.argv.slice(2);
if (args[0] === "run-many") {
  const calls = fs.existsSync("nx-calls") ? fs.readFileSync("nx-calls", "utf8").length : 0;
  fs.appendFileSync("nx-calls", "x");
  if (calls < Number(process.env.STUB_PANICS)) {
    console.log(" NX   Successfully ran targets test");
    console.error(" NX   Panic in async function");
    process.exit(1);
  }
}
const real = spawnSync(process.execPath, [${JSON.stringify(join(REPO, "node_modules/nx/dist/bin/nx.js"))}, ...args], { stdio: "inherit" });
process.exit(real.status ?? 1);
`);
  if (process.platform === "win32") {
    writeFileSync(join(root, "node_modules/.bin/nx.cmd"), `@"${process.execPath}" "${stub}" %*\r\n`);
  } else {
    writeFileSync(join(root, "node_modules/.bin/nx"), `#!/bin/sh\nexec "${process.execPath}" "${stub}" "$@"\n`);
    chmodSync(join(root, "node_modules/.bin/nx"), 0o755);
  }
  write(root, { ".gitignore": "/node_modules\n/.nx\nran-*\nnx-calls\n" });
  const failing = project("a", { targets: { test: { command: `node -e "console.error('the real failure'); process.exit(3)"` } } });
  const scenario = (panics, projectJson) => {
    rmSync(join(root, "nx-calls"), { force: true });
    rmSync(join(root, "ran-a"), { force: true });
    write(root, { "a/project.json": projectJson });
    const run = just(root, ["check", "--every-project", "--projects=a"], { STUB_PANICS: String(panics) });
    return { ...run, calls: readFileSync(join(root, "nx-calls"), "utf8").length };
  };

  const recovered = scenario(1, project("a"));
  assert.equal(recovered.status, 0, recovered.output);
  assert.equal(recovered.calls, 2, recovered.output);
  assert.match(recovered.stderr, /gate: Nx itself panicked/);
  assert.ok(ran(root, "a"), "the rerun ran the target for real");

  const twice = scenario(2, project("a"));
  assert.equal(twice.status, 1, "a second panic is a failure, not a further rerun");
  assert.equal(twice.calls, 2, twice.output);
  assert.match(twice.output, /Panic in async function/);
  assert.match(twice.output, /gate: a target failed/);

  const realFailure = scenario(1, failing);
  assert.equal(realFailure.status, 1, "the rerun's real failure stands");
  assert.equal(realFailure.calls, 2, realFailure.output);
  assert.match(realFailure.output, /the real failure/);

  const noPanic = scenario(0, failing);
  assert.equal(noPanic.status, 1, noPanic.output);
  assert.equal(noPanic.calls, 1, "an ordinary failure is not rerun");
});

test("a result-cache transfer that fails at the connection is a miss, not a failed lane", (t) => {
  const root = scratchWorkspace(t);
  // The real gate serves its real result cache; only the first `run-many` is pointed at a loopback
  // port that drops every connection, so the real Nx meets a real transfer error there.
  rmSync(join(root, "node_modules"), { recursive: true, force: true });
  mkdirSync(join(root, "node_modules/.bin"), { recursive: true });
  for (const entry of readdirSync(join(REPO, "node_modules"))) {
    if (entry !== ".bin") symlinkSync(join(REPO, "node_modules", entry), join(root, "node_modules", entry), "junction");
  }
  const stub = join(root, "node_modules/.bin/nx-stub.cjs");
  writeFileSync(stub, `const fs = require("fs");
const net = require("net");
const { spawn } = require("child_process");
const args = process.argv.slice(2);
const real = (env) => spawn(process.execPath, [${JSON.stringify(join(REPO, "node_modules/nx/dist/bin/nx.js"))}, ...args], { stdio: "inherit", env }).on("close", (code) => process.exit(code ?? 1));
const first = args[0] === "run-many" && !fs.existsSync("nx-calls");
if (args[0] === "run-many") fs.appendFileSync("nx-calls", process.env.NX_SELF_HOSTED_REMOTE_CACHE_SERVER ? "c" : "-");
if (!first) real(process.env);
else {
  const dropping = net.createServer((socket) => socket.destroy()).listen(0, "127.0.0.1", () => {
    dropping.unref();
    real({ ...process.env, NX_SELF_HOSTED_REMOTE_CACHE_SERVER: "http://127.0.0.1:" + dropping.address().port });
  });
}
`);
  if (process.platform === "win32") {
    writeFileSync(join(root, "node_modules/.bin/nx.cmd"), `@"${process.execPath}" "${stub}" %*\r\n`);
  } else {
    writeFileSync(join(root, "node_modules/.bin/nx"), `#!/bin/sh\nexec "${process.execPath}" "${stub}" "$@"\n`);
    chmodSync(join(root, "node_modules/.bin/nx"), 0o755);
  }
  write(root, { ".gitignore": "/node_modules\n/.nx\nran-*\nnx-calls\n.results\n" });
  const scenario = (projectJson) => {
    rmSync(join(root, "nx-calls"), { force: true });
    rmSync(join(root, "ran-a"), { force: true });
    write(root, { "a/project.json": projectJson });
    const run = just(root, ["check", "--every-project", "--projects=a"], { CROZIER_RESULT_CACHE: ".results" });
    return { ...run, calls: readFileSync(join(root, "nx-calls"), "utf8") };
  };

  const cached = (command) => project("a", { targets: { test: { command, cache: true } } });
  const recovered = scenario(cached(`node -e "require('fs').writeFileSync('ran-a', '')"`));
  assert.equal(recovered.status, 0, recovered.output);
  const log = /gate: ok \(.*; output in (\S+)\)/.exec(recovered.stdout)[1];
  assert.match(readFileSync(log, "utf8"), /Failed to send request: error sending request for url \(http:\/\/127\.0\.0\.1:\d+\/v1\/cache\//, "the first run met a real transfer error");
  assert.equal(recovered.calls, "c-", "one rerun, without the carried results");
  assert.match(recovered.stderr, /gate: a result-cache transfer failed; rerunning once/);
  assert.ok(ran(root, "a"), recovered.output);

  const realFailure = scenario(cached(`node -e "console.error('the real failure'); process.exit(3)"`));
  assert.equal(realFailure.status, 1, "the rerun's real failure stands");
  assert.match(realFailure.output, /the real failure/);
  assert.match(realFailure.output, /gate: a target failed/);
});

test("--comparison-first starts the chain first, an exclusive task alone, and skips what a failure blocks (#1021)", (t) => {
  const root = scratchWorkspace(t);
  // Each task records when it starts and ends, so the order the real Nx ran them in is read back.
  write(root, {
    ".gitignore": "/node_modules\n/.nx\nran-*\nevents\n",
    "step.cjs": `const fs = require("fs");
const [name, fail] = process.argv.slice(2);
fs.appendFileSync("events", "start " + name + "\\n");
setTimeout(() => {
  fs.appendFileSync("events", "end " + name + "\\n");
  process.exit(fail === "fail" && process.env.STEP_FAIL === name ? 3 : 0);
}, 400);
`,
  });
  const step = (name, extra = {}) => ({ command: `node step.cjs ${name} fail`, ...extra });
  write(root, {
    "a/project.json": project("a", { targets: { test: step("a") } }),
    "b/project.json": project("b", { targets: { test: step("b") } }),
    "x/project.json": project("x", { targets: { test: step("x", { parallelism: false }) } }),
    "x/src.txt": "x\n",
    "d/project.json": project("d", { targets: { test: step("d") } }),
    "d/src.txt": "d\n",
    "c/project.json": project("c", { targets: { test: step("c", { dependsOn: [{ projects: ["d"], target: "test" }] }) } }),
    "c/src.txt": "c\n",
  });
  const scenario = (env = {}) => {
    rmSync(join(root, "events"), { force: true });
    const run = just(root, ["check", "--sweep", "--comparison-first=c"], { NX_PARALLEL: "2", ...env });
    const events = existsSync(join(root, "events")) ? readFileSync(join(root, "events"), "utf8").trim().split("\n") : [];
    return { ...run, events };
  };

  const plan = just(root, ["check", "--plan", "--sweep", "--comparison-first=c"], { NX_PARALLEL: "2" });
  assert.equal(plan.status, 0, plan.output);
  assert.match(plan.stdout, /the comparison chain first: c:test, d:test\n/);
  assert.match(plan.stdout, /gate: schedule 0-1: d:test \(chain; beside a:test\)\n/);
  assert.match(plan.stdout, /gate: schedule (\d+)-\d+: x:test \(exclusive; alone\)\n$/);

  const passed = scenario();
  assert.equal(passed.status, 0, passed.output);
  const starts = passed.events.filter((line) => line.startsWith("start ")).map((line) => line.slice(6));
  assert.deepEqual([...starts].sort(), ["a", "b", "c", "d", "x"], passed.output);
  // Two slots: the chain's prerequisite takes one at once, the first other task the second.
  // (Which of two tasks started together writes first is the processes' race.)
  assert.deepEqual(starts.slice(0, 2).sort(), ["a", "d"], `the chain's prerequisite starts in the first step: ${passed.events}`);
  assert.ok(passed.events.indexOf("start c") > passed.events.indexOf("end d"), `the chain waits on its prerequisite: ${passed.events}`);
  const x = passed.events.indexOf("start x");
  assert.equal(passed.events[x + 1], "end x", `nothing ran beside the exclusive task: ${passed.events}`);
  assert.ok(passed.events.slice(0, x).filter((line) => line.startsWith("start ")).length === passed.events.slice(0, x).filter((line) => line.startsWith("end ")).length,
    `the exclusive task started with nothing running: ${passed.events}`);
  for (const name of ["a", "b", "c", "d", "x"]) assert.match(passed.stdout, new RegExp(`gate: task ${name}:test: [0-9.]+s \\(success\\)`));

  const failed = scenario({ STEP_FAIL: "d" });
  assert.equal(failed.status, 1, failed.output);
  assert.match(failed.stderr, /gate: a target failed/);
  assert.ok(!failed.events.includes("start c"), `a task waiting on a failed one never starts: ${failed.events}`);
  for (const name of ["a", "b", "x"]) assert.ok(failed.events.includes(`end ${name}`), `${name} still runs: ${failed.events}`);
  assert.match(failed.output, /gate: task c:test: 0\.000s \(skipped\)/);

  const tagged = just(root, ["check", "--sweep", "--comparison-first=tag:lane:x"]);
  assert.equal(tagged.status, 2, tagged.output);
  assert.match(tagged.stderr, /--comparison-first takes project names/);
});

test("--comparison-first naming no project is refused before anything runs", (t) => {
  const root = scratchWorkspace(t);
  const run = just(root, ["check", "--sweep", "--comparison-first=nope"]);
  assert.equal(run.status, 2, run.output);
  assert.match(run.stderr, /no project named 'nope'/);
  assert.ok(!ran(root, "a") && !ran(root, "b"));
});

test("the gate's slot count is the installed Nx's own default parallelism", () => {
  // Nx sizes its pool in getThreadPoolSize: `--parallel` unset reads `maxParallel || <default>`.
  const orchestrator = readFileSync(join(REPO, "node_modules/nx/dist/src/tasks-runner/task-orchestrator.js"), "utf8");
  const found = orchestrator.match(/options\['parallel'\] = Number\(options\['maxParallel'\] \|\| (\d+)\)/);
  assert.ok(found, "Nx's task orchestrator no longer reads its default parallelism where this test looks: find it and update NX_DEFAULT_PARALLEL's check");
  assert.equal(Number(found[1]), NX_DEFAULT_PARALLEL, "Nx's default parallelism moved: update NX_DEFAULT_PARALLEL in tools/ci/gate.mjs");
});
