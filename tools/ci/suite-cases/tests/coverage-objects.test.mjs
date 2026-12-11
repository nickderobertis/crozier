// The coverage report reads only the objects the collection built (crozier#476), through
// the real steps `crozier:test` and `workspace:coverage` run before collecting and before
// reporting, as each target states them. No instrumented build: a stand-in for cargo
// names the planted objects as its build's, the way the real build's JSON messages name
// its own, and answers `cargo metadata` with the workspace's real target names.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { chmodSync, existsSync, linkSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..", "..", "..", "..");
const EXE = process.platform === "win32" ? ".exe" : "";
const options = (project, name) => JSON.parse(readFileSync(join(ROOT, project, "project.json"), "utf8")).targets[name].options;
const collection = options("src", "test");
const report = options("tools/workspace", "coverage");
const COLLECT = "cargo llvm-cov --locked --no-report nextest -p crozier";

/** A target's `node scripts/...` step, as argv after `node`. */
function step(commands, script) {
  const found = commands.filter((command) => command.startsWith(`node ${script}`));
  assert.equal(found.length, 1, `exactly one step runs ${script}: ${JSON.stringify(commands)}`);
  return found[0].split(" ").slice(1);
}

test("the collection prunes before it collects, with the command it collects with, and the report re-applies that before it reads", () => {
  const commands = collection.commands;
  const at = (prefix) => commands.findIndex((command) => command.startsWith(prefix));
  assert.ok(at("node scripts/share-instrumented-build.mjs") < at("node scripts/prune-instrumented-objects.mjs collect"), "the shared build is linked first");
  assert.ok(at("node scripts/prune-instrumented-objects.mjs collect") < at("cargo llvm-cov clean --profraw-only"), "pruning lists the build before any profile is cleared");
  assert.equal(commands.at(-1), COLLECT, "the collection's command");
  assert.deepEqual(step(commands, "scripts/prune-instrumented-objects.mjs").slice(3), COLLECT.split(" "), "the step builds with the collection's own command");
  assert.equal(report.commands[0], "node scripts/prune-instrumented-objects.mjs recorded", "the report applies the record first");
  assert.match(report.commands[1], /^cargo llvm-cov report /);
  assert.equal(report.env.CARGO_LLVM_COV_TARGET_DIR, collection.env.CARGO_LLVM_COV_TARGET_DIR, "both read one directory");
});

/** A scratch root with the shared build linked by the real share step, and a stand-in cargo. */
function workspace(t) {
  const root = mkdtempSync(join(tmpdir(), "crozier-coverage-objects-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const env = { ...process.env, CROZIER_SHARED_BUILD_ROOT: root, CARGO_LLVM_COV_TARGET_DIR: collection.env.CARGO_LLVM_COV_TARGET_DIR };
  const share = spawnSync(process.execPath, [join(ROOT, "scripts/share-instrumented-build.mjs")], { cwd: root, env, encoding: "utf8" });
  assert.equal(share.status, 0, share.stderr);
  const gate = join(root, collection.env.CARGO_LLVM_COV_TARGET_DIR, "debug");
  const plant = (path, text = path) => {
    mkdirSync(dirname(join(gate, path)), { recursive: true });
    writeFileSync(join(gate, path), text);
    chmodSync(join(gate, path), 0o755);
    return join(gate, path);
  };
  const log = join(root, "cargo-calls.jsonl");
  const standIn = join(root, "cargo-stand-in.mjs");
  writeFileSync(standIn, [
    "import { appendFileSync, readFileSync } from 'node:fs';",
    "const args = process.argv.slice(2);",
    `appendFileSync(${JSON.stringify(log)}, JSON.stringify(args) + '\\n');`,
    "if (process.env.STAND_IN_FAIL) { console.error('error: could not compile `crozier`'); process.exit(101); }",
    "if (args[0] === 'metadata') process.stdout.write(readFileSync(process.env.STAND_IN_METADATA, 'utf8'));",
    "else process.stdout.write(readFileSync(process.env.STAND_IN_BUILD, 'utf8'));",
  ].join("\n"));
  // The real workspace's targets: the names the report matches objects against.
  const metadata = join(root, "metadata.json");
  const real = spawnSync("cargo", ["metadata", "--format-version", "1", "--no-deps", "--locked"], { cwd: ROOT, encoding: "utf8", maxBuffer: 64 * 1024 * 1024 });
  assert.equal(real.status, 0, real.stderr);
  writeFileSync(metadata, real.stdout);
  const run = (args, extra = {}) => spawnSync(process.execPath, [join(ROOT, args[0]), ...args.slice(1)], {
    cwd: root,
    encoding: "utf8",
    env: { ...env, CROZIER_COVERAGE_CARGO: JSON.stringify([process.execPath, standIn]), STAND_IN_METADATA: metadata, STAND_IN_BUILD: join(root, "build.jsonl"), ...extra },
  });
  const built = (paths) => writeFileSync(join(root, "build.jsonl"), `   Compiling crozier v0.0.0\n${paths.map((path) => JSON.stringify({ reason: "compiler-artifact", package_id: "path+file:///crozier#0.0.0", executable: path, filenames: [path], fresh: true })).join("\n")}\n{"reason":"build-finished","success":true}\n`);
  const calls = () => readFileSync(log, "utf8").trim().split("\n").map((line) => JSON.parse(line));
  return { root, gate, plant, run, built, calls };
}

test("an object an earlier build left is out of the report's set after the collection's own step, and the build's objects stay", (t) => {
  const { gate, plant, run, built, calls } = workspace(t);
  // The current collection's objects: the lib's and an integration suite's test binaries, and the
  // binary cargo uplifts, whose original under deps/ is a hard link to it.
  const current = [plant(`deps/crozier-1111111111111111${EXE}`), plant(`deps/cli-2222222222222222${EXE}`)];
  const uplifted = plant(`crozier${EXE}`, "the binary");
  linkSync(uplifted, join(gate, `deps/crozier-3333333333333333${EXE}`));
  // Left by an earlier build: the lib's test binary under the crate hash before a version bump,
  // and another workspace member's test binary a reach recipe linked into the shared build.
  const stale = [plant(`deps/crozier-0123456789abcdef${EXE}`, "pre-bump"), plant(`deps/e2e-4444444444444444${EXE}`)];
  // Never objects of the report: a dependency's, intermediates, and incremental state.
  const kept = [plant(`deps/libserde_derive-5555555555555555${process.platform === "win32" ? ".dll" : ".so"}`), plant("deps/libcrozier-6666666666666666.rlib"), plant("deps/crozier-1111111111111111.d"), plant(`incremental/crozier-7777777777777777${EXE}`)];
  built([...current, uplifted]);

  const done = run(step(collection.commands, "scripts/prune-instrumented-objects.mjs"));
  assert.equal(done.status, 0, done.stderr);
  assert.match(done.stdout, /the report reads the collection's 4 object\(s\); removed 2 from other builds/);
  for (const path of stale) assert.ok(!existsSync(path), `${path} is out of the report's set`);
  for (const path of [...current, uplifted, join(gate, `deps/crozier-3333333333333333${EXE}`), ...kept]) assert.ok(existsSync(path), `${path} stays`);
  const [build] = calls().filter((args) => args[0] === "llvm-cov");
  assert.deepEqual(build, [...COLLECT.split(" ").slice(1), "--cargo-message-format", "json", "-E", "none()", "--no-tests", "pass"], "it builds with the collection's command and runs no test");

  // A build cache restored since puts the pre-bump object back; the report's own step takes it out again.
  const restored = plant(`deps/crozier-0123456789abcdef${EXE}`, "restored");
  const reported = run(step(report.commands, "scripts/prune-instrumented-objects.mjs"));
  assert.equal(reported.status, 0, reported.stderr);
  assert.match(reported.stdout, /the report reads the 4 recorded object\(s\); removed 1 from other builds/);
  assert.ok(!existsSync(restored), "the restored object is out of the report's set");
  for (const path of [...current, uplifted]) assert.ok(existsSync(path), `${path} stays`);
});

test("a failed build or a missing record removes nothing and names the next step", (t) => {
  const { plant, run, built } = workspace(t);
  const stale = plant(`deps/crozier-0123456789abcdef${EXE}`);
  built([plant(`deps/crozier-1111111111111111${EXE}`)]);
  const recorded = run(step(report.commands, "scripts/prune-instrumented-objects.mjs"));
  assert.equal(recorded.status, 1, recorded.stdout);
  assert.match(recorded.stderr, /no record of the collection's objects .*\(absent\)\n.*ACTION: run the collection again \(`just test --sweep`\)/);
  const failed = run(step(collection.commands, "scripts/prune-instrumented-objects.mjs"), { STAND_IN_FAIL: "1" });
  assert.equal(failed.status, 1, failed.stdout);
  assert.match(failed.stderr, /failed \(exit 101\):\n.*could not compile `crozier`\n.*ACTION: fix the build error above/);
  assert.ok(existsSync(stale), "nothing is removed on a build that did not finish");
  const usage = run(["scripts/prune-instrumented-objects.mjs", "collect", "--", "cargo", "build"]);
  assert.equal(usage.status, 2, usage.stdout);
  assert.match(usage.stderr, /collect takes the collection's `cargo llvm-cov \.\.\. nextest \.\.\.` command/);
});
