// Real producers' per-case output — the unittest suites under the interpreters their targets
// run, and cargo nextest — read by the real ci-profile, so a change in what they print
// fails here. Apart from tools/ci-profile's offline suite: these drive host tools.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";

const ROOT = fileURLToPath(new URL("../../../", import.meta.url));
const CLI = join(ROOT, "tools/ci-profile/ci-profile.mjs");

// Runs a program the way Nx's run-commands does, so Windows resolves `python3` as the lanes do.
const runProgram = (program, args) => spawnSync(program, args, { cwd: ROOT, encoding: "utf8", shell: process.platform === "win32" });

test("the unittest suites print every case's seconds where the reader finds them", (t) => {
  const suites = [
    ["repin-cost:test", ["python3", "tools/repin-cost/tests/run.py", "-k", "test_committed_identifiers_are_digests"], "harness_test.CommittedMeasurementTest.test_committed_identifiers_are_digests"],
    ["golden-reach:test-reach", ["uv", "run", "--locked", "--all-packages", "python", "tools/golden-reach/tests/golden_reach_test.py", "ArmSearchOutcomeTests.test_a_settled_search_on_an_unmoved_src_is_exhausted"], "__main__.ArmSearchOutcomeTests.test_a_settled_search_on_an_unmoved_src_is_exhausted"],
  ];
  let log = "";
  for (const [target, [program, ...args]] of suites) {
    const run = runProgram(program, args);
    assert.equal(run.status, 0, run.stderr);
    log += `> nx run ${target}\n\n${run.stdout}${run.stderr}\n`;
  }
  log += suites.map(([target]) => `gate: task ${target}: 1.000s (success)`).join("\n");
  const root = mkdtempSync(join(tmpdir(), "ci-profile-producers-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  writeFileSync(join(root, "gate-1.log"), log);
  const read = spawnSync(process.execPath, [CLI, "local", join(root, "gate-1.log")], { encoding: "utf8" });
  assert.equal(read.status, 0, read.stderr);
  const lane = JSON.parse(read.stdout).lanes[0];
  // Before Python 3.12 unittest has no durations: the suite says so and the reader names it.
  const modern = !/per-case durations need Python 3\.12 or later/.test(log);
  for (const [target, , id] of suites) {
    assert.deepEqual(lane.cases.filter((c) => c.target === target).map((c) => c.case), modern ? [id] : [], target);
  }
  if (modern) assert.deepEqual(lane.missing, []);
  else for (const [target] of suites) assert.ok(lane.missing.some((m) => m.startsWith(`${target}: unittest on Python`)), lane.missing.join("\n"));
  // No case ran, which unittest fails from 3.12: the wrapper passes that status on.
  const none = runProgram("python3", ["tools/repin-cost/tests/run.py", "-k", "no_case_has_this_name"]);
  if (modern) assert.notEqual(none.status, 0, none.stderr);
});

test("cargo nextest's own output reads as every case it ran, a skipped one left out", (t) => {
  // A crate of its own, built into its own target directory: nothing of this checkout's.
  const root = mkdtempSync(join(tmpdir(), "ci-profile-nextest-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  writeFileSync(join(root, "Cargo.toml"), '[package]\nname = "cases"\nversion = "0.0.0"\nedition = "2021"\n\n[workspace]\n');
  mkdirSync(join(root, "src"));
  writeFileSync(join(root, "src", "lib.rs"), "#[cfg(test)]\nmod tests {\n    #[test]\n    fn passes() {}\n\n    #[test]\n    fn also_passes() {}\n\n    #[test]\n    #[ignore]\n    fn ignored() {}\n}\n");
  const run = spawnSync("cargo", ["nextest", "run", "--manifest-path", join(root, "Cargo.toml")], { cwd: root, encoding: "utf8", env: { ...process.env, CARGO_TARGET_DIR: join(root, "target") }, shell: process.platform === "win32" });
  assert.equal(run.status, 0, run.stderr);
  writeFileSync(join(root, "gate-1.log"), `> nx run cases:test\n\n${run.stdout}${run.stderr}\ngate: task cases:test: 1.000s (success)\n`);
  const read = spawnSync(process.execPath, [CLI, "local", join(root, "gate-1.log")], { encoding: "utf8" });
  assert.equal(read.status, 0, read.stderr);
  const lane = JSON.parse(read.stdout).lanes[0];
  assert.deepEqual(lane.cases.map((c) => c.case).sort(), ["cases tests::also_passes", "cases tests::passes"]);
  assert.deepEqual(lane.missing, []);
});
