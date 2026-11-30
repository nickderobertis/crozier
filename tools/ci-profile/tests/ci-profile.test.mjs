// The real ci-profile CLI as a subprocess. Only the GitHub HTTP boundary is doubled: a
// `gh` on PATH that answers from run 45434125778's recorded jobs response and job-log
// excerpts, and serves recorded gate logs as a run's `test-timings-<job>` artifacts.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { chmodSync, cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";
import { LANES } from "../ci-profile.mjs";

const CLI = fileURLToPath(new URL("../ci-profile.mjs", import.meta.url));
const FIXTURES = fileURLToPath(new URL("./fixtures/", import.meta.url));
const RUN = "45434125778";
const RUN_DIR = join(FIXTURES, `run-${RUN}`);
// Recorded on GitHub's Linux runner by the spike (run 45840622476): real nextest, pytest and
// Node TAP output, each task's output inside Nx's `::group::` lines, then the gate's own lines.
const CI_GATE_LOG = join(FIXTURES, "gate-ci-linux.log");
// Recorded by `just test` on a developer's Linux host: unittest's per-case durations.
const LOCAL_GATE_LOG = join(FIXTURES, "gate-local-linux.log");
const ROOT = fileURLToPath(new URL("../../../", import.meta.url));
const JOB_IDS = { lint: 138689334636, "test-linux": 138689260963, "test-windows": 138689256759, "test-macos": 138689352919 };
const TEST_LANES = ["test-linux", "test-windows", "test-macos"];
// The unittest suites that print per-case durations (or say why they cannot).
const UNITTEST_SUITES = ["tools/golden-reach/tests/golden_reach_test.py", "tools/repin-cost/tests/run.py"];
// The stub is a POSIX executable on PATH; Windows resolves `gh` to gh.exe only.
const POSIX = { skip: process.platform === "win32" };

const STUB = `#!/usr/bin/env node
const fs = require("fs");
const path = require("path");
const a = JSON.parse(fs.readFileSync(process.env.ANSWERS, "utf8"));
const args = process.argv.slice(2);
fs.appendFileSync(process.env.CALLS, JSON.stringify(args) + "\\n");
const say = (body) => { process.stdout.write(typeof body === "string" ? body : JSON.stringify(body)); process.exit(0); };
if (args[0] === "api" && args.includes("rate_limit")) say(a.quota);
if (args[0] === "run" && args[1] === "download") {
  const files = a.downloads?.[args[2]]?.[args[args.indexOf("--name") + 1]];
  if (!files) { console.error("no valid artifacts found to download"); process.exit(1); }
  const dir = args[args.indexOf("--dir") + 1];
  for (const [name, from] of Object.entries(files)) fs.writeFileSync(path.join(dir, name), fs.readFileSync(from));
  process.exit(0);
}
const route = args.at(-1);
let m;
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/runs\\/(\\d+)$/.exec(route)) && a.runs[m[1]]) say(fs.readFileSync(a.runs[m[1]].run, "utf8"));
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/runs\\/(\\d+)\\/jobs\\?/.exec(route)) && a.runs[m[1]]) say(fs.readFileSync(a.runs[m[1]].jobs, "utf8"));
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/runs\\/(\\d+)\\/artifacts\\?/.exec(route)) && a.runs[m[1]]) say({ total_count: a.runs[m[1]].artifacts.length, artifacts: a.runs[m[1]].artifacts });
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/jobs\\/(\\d+)\\/logs$/.exec(route)) && a.logs[m[1]]) say(fs.readFileSync(a.logs[m[1]], "utf8"));
console.error("unexpected request: " + args.join(" "));
process.exit(1);
`;

const plenty = { resources: { core: { limit: 5000, remaining: 5000, reset: 0, used: 0 } } };

/** A scratch PATH whose `gh` answers from `answers`, and the CLI run against it. */
function replay(t, answers) {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-replay-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const bin = join(root, "bin");
  mkdirSync(bin);
  writeFileSync(join(bin, "gh"), STUB);
  chmodSync(join(bin, "gh"), 0o755);
  const answerFile = join(root, "answers.json");
  const calls = join(root, "calls.jsonl");
  const write = (next) => writeFileSync(answerFile, JSON.stringify({ quota: plenty, ...next }));
  write(answers);
  const cache = join(root, "cache");
  const run = (args) =>
    spawnSync(process.execPath, [CLI, ...args, ...(args[0] === "run" ? ["--cache-dir", cache] : [])], {
      encoding: "utf8",
      env: { ...process.env, PATH: `${bin}:${process.env.PATH}`, ANSWERS: answerFile, CALLS: calls },
    });
  const fetches = () => (existsSync(calls) ? readFileSync(calls, "utf8").trim().split("\n").map((l) => JSON.parse(l)).filter((c) => !c.includes("rate_limit")) : []);
  return { root, run, write, fetches, cache };
}

/** The recorded run, with its test lanes' artifacts served from `gateLogs` (job -> file). */
function recordedRun(gateLogs = {}) {
  const artifacts = Object.keys(gateLogs).map((job, i) => ({ id: 900 + i, name: `test-timings-${job}`, expired: false }));
  return {
    runs: { [RUN]: { run: join(RUN_DIR, "run.json"), jobs: join(RUN_DIR, "jobs.json"), artifacts } },
    logs: Object.fromEntries(Object.values(JOB_IDS).map((id) => [id, join(RUN_DIR, `job-${id}.log`)])),
    downloads: { [RUN]: Object.fromEntries(Object.entries(gateLogs).map(([job, file]) => [`test-timings-${job}`, { "gate-4242.log": file }])) },
  };
}

const json = (result) => {
  assert.equal(result.status, 0, result.stderr);
  return JSON.parse(result.stdout);
};
const lane = (report, job) => report.lanes.find((l) => l.job === job);
const target = (l, name) => l.targets.find((t) => t.target === name);

// What each runner's own output in a gate log says it executed, read with nothing of the
// reader's: nextest's PASS lines and run summary, pytest's duration lines and result
// summary, the TAP test points and `# tests` total.
function executed(log) {
  const lines = readFileSync(log, "utf8").split("\n").map((l) => l.replace(/\u001b\[[0-9;]*m/g, "").replace(/\r$/, ""));
  const section = (name) => {
    const start = lines.findIndex((l) => l.endsWith(`nx run ${name}`));
    const end = lines.findIndex((l, i) => i > start && l === "::endgroup::");
    return lines.slice(start, end);
  };
  const nextest = section("ci:test");
  const pytest = section("llmlint-resolution:test");
  const tap = section("github-workflows:test");
  return {
    "ci:test": {
      ids: new Set(nextest.filter((l) => /^\s+PASS \[/.test(l)).map((l) => l.replace(/^\s+PASS \[\s*[\d.]+s\]\s+/, ""))),
      count: Number(/(\d+) tests run/.exec(nextest.find((l) => l.includes("Summary [")))[1]),
    },
    "llmlint-resolution:test": {
      ids: new Set(pytest.filter((l) => /^[\d.]+s (setup|call|teardown) /.test(l)).map((l) => l.replace(/^[\d.]+s \w+\s+/, ""))),
      count: [...pytest.at(-1).matchAll(/(\d+) (passed|skipped|failed)/g)].reduce((n, m) => n + Number(m[1]), 0),
    },
    "github-workflows:test": {
      ids: new Set(tap.filter((l) => /^ok \d+ - /.test(l)).map((l) => l.replace(/^ok \d+ - /, ""))),
      count: Number(/^# tests (\d+)$/.exec(tap.find((l) => l.startsWith("# tests ")))[1]),
    },
  };
}

test("a run before per-case recording: per-step seconds, per-target seconds with cached, and what it lacks", POSIX, (t) => {
  const r = replay(t, recordedRun());
  const report = json(r.run(["run", RUN]));
  assert.equal(report.schema_version, 1);
  assert.deepEqual(report.source, { kind: "run", run_id: Number(RUN), head_sha: "51283284af5143aafc92464981007a8683970468" });
  assert.equal(report.baseline_run_id, undefined);
  assert.deepEqual(report.lanes.map((l) => [l.job, l.os, l.seconds]), [
    ["lint", "linux", 1155],
    ["test-linux", "linux", 5366],
    ["test-windows", "windows", 7979],
    ["test-macos", "macos", 8493],
  ]);
  const step = (l, name) => l.steps.find((s) => s.name === name).seconds;
  assert.equal(step(lane(report, "test-windows"), "Test the affected projects"), 7204);
  assert.equal(step(lane(report, "test-windows"), "Test the affected SDK environments"), 207);
  assert.equal(step(lane(report, "test-linux"), "Live e2e, corpus byte-match and census fallback"), 1825);
  assert.equal(step(lane(report, "test-macos"), "Test the affected projects"), 6236);
  assert.equal(step(lane(report, "lint"), "Format, lint, type-check and audit the affected projects"), 36);
  assert.deepEqual(report.lanes.map((l) => l.steps.length), [34, 29, 25, 23]);
  // One row per target: the gate steps' `gate: task` lines, a target run in two steps summed.
  assert.deepEqual(report.lanes.map((l) => l.targets.length), [151, 76, 78, 64]);
  assert.deepEqual(target(lane(report, "test-windows"), "crozier-e2e:test"), { target: "crozier-e2e:test", seconds: 3379.639, status: "success", cached: false });
  assert.deepEqual(target(lane(report, "test-windows"), "crozier:build"), { target: "crozier:build", seconds: 47.422, status: "success", cached: false });
  assert.deepEqual(target(lane(report, "test-linux"), "llmlint-tooling:test-plugins"), { target: "llmlint-tooling:test-plugins", seconds: 0.001, status: "remote-cache", cached: true });
  assert.deepEqual(target(lane(report, "test-macos"), "crozier-e2e:test"), { target: "crozier-e2e:test", seconds: 3352.935, status: "success", cached: false });
  assert.deepEqual(lane(report, "lint").targets.slice(0, 2).map((x) => [x.target, x.seconds]), [["crozier-e2e:lint", 24.142], ["crozier:lint", 19.721]]);
  for (const l of report.lanes) assert.deepEqual(l.cases, []);
  assert.deepEqual(lane(report, "lint").missing, []);
  for (const job of TEST_LANES) assert.deepEqual(lane(report, job).missing, [`per-case seconds: run ${RUN} kept no test-timings-${job} artifact`]);
  // Run, jobs, the artifact list and four job logs; the second read is the cache's alone.
  assert.equal(r.fetches().length, 7);
  assert.deepEqual(json(r.run(["run", RUN])), report);
  assert.equal(r.fetches().length, 7);
});

test("the markdown report sets the lanes side by side, slowest first", POSIX, (t) => {
  const r = replay(t, recordedRun());
  const result = r.run(["run", RUN, "--format", "markdown"]);
  assert.equal(result.status, 0, result.stderr);
  const md = result.stdout;
  assert.match(md, /^# ci-profile: run 45434125778 at 51283284af51\n/);
  assert.match(md, /\| lane \| lint \| test-linux \| test-windows \| test-macos \|\n/);
  assert.match(md, /\| seconds \| 1155\.0s \| 5366\.0s \| 7979\.0s \| 8493\.0s \|/);
  assert.match(md, /\| Test the affected projects \| {2}\| 2971\.0s \| 7204\.0s \| 6236\.0s \|/);
  assert.match(md, /\| crozier-e2e:test \| {2}\| 794\.5s \| 3379\.6s \| 3352\.9s \|/);
  assert.match(md, /\| llmlint-tooling:test-plugins \| {2}\| 0\.0s \(cached\) \| {2}\| 0\.0s \(cached\) \|/);
  const targets = md.slice(md.indexOf("## Targets"), md.indexOf("## Cases")).split("\n").filter((l) => l.startsWith("| ") && !l.startsWith("| target") && !l.startsWith("| ---"));
  assert.equal(targets[0].split(" | ")[0], "| crozier-e2e:test");
  assert.match(md, /### test-windows\n\n- per-case seconds: run 45434125778 kept no test-timings-test-windows artifact/);
});

test("per-case seconds from each lane's artifact match exactly the cases each runner reports it executed", POSIX, (t) => {
  const r = replay(t, recordedRun(Object.fromEntries(TEST_LANES.map((job) => [job, CI_GATE_LOG]))));
  const report = json(r.run(["run", RUN]));
  const expected = executed(CI_GATE_LOG);
  for (const job of TEST_LANES) {
    const l = lane(report, job);
    assert.deepEqual(l.missing, [], job);
    for (const [name, { ids, count }] of Object.entries(expected)) {
      const cases = l.cases.filter((c) => c.target === name);
      assert.equal(cases.length, count, `${job} ${name}`);
      assert.deepEqual(new Set(cases.map((c) => c.case)), ids, `${job} ${name}`);
    }
    assert.deepEqual(new Set(l.cases.map((c) => c.target)), new Set(Object.keys(expected)), job);
    // A case's seconds are the runner's: nextest's, pytest's phases summed, TAP's duration_ms.
    const c = (n) => l.cases.find((x) => x.case === n);
    assert.equal(c("crozier-ci::release_workflow release::yaml::tests::a_large_document_replaying_more_than_a_million_events_parses").seconds, 18.864);
    assert.equal(c("the reader refuses a usage error, missing telemetry and a subset plan").seconds, 1.562717865);
    assert.ok(l.cases.every((x, i) => i === 0 || l.cases[i - 1].seconds >= x.seconds), "slowest first");
  }
  assert.equal(r.fetches().length, 10);
});

test("a case line the reader cannot find is named as that target's shortfall", (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-drop-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const log = readFileSync(CI_GATE_LOG, "utf8").split("\n");
  const drops = [
    ["ci:test", (l) => l.includes("PASS") && l.includes("marking_a_draft_ready_does_not_rerun_ci"), "ci:test: 79 nextest case(s) parsed where the runner reports 80 executed"],
    ["github-workflows:test", (l) => l.startsWith("ok 6 - "), "github-workflows:test: 34 node case(s) parsed where the runner reports 35 executed"],
  ];
  // A pytest case is every duration line naming it: drop them all, as a lost case would be.
  const pytestCase = "tools/llmlint-resolution/tests/llmlint_resolution_test.py::TheGateAndTheRequiredCheckRunThisSuite::test_check_runs_this_file";
  drops.push(["llmlint-resolution:test", (l) => l.endsWith(pytestCase), "llmlint-resolution:test: 9 pytest case(s) parsed where the runner reports 10 executed"]);
  const whole = json(spawnSync(process.execPath, [CLI, "local", CI_GATE_LOG], { encoding: "utf8" })).lanes[0];
  assert.deepEqual(whole.missing, []);
  for (const [name, drop, message] of drops) {
    const kept = log.filter((l) => !drop(l));
    assert.ok(kept.length < log.length, name);
    const path = join(root, `${name.replace(":", "-")}.log`);
    writeFileSync(path, kept.join("\n"));
    const l = json(spawnSync(process.execPath, [CLI, "local", path], { encoding: "utf8" })).lanes[0];
    assert.deepEqual(l.missing, [message]);
    assert.equal(l.cases.length, whole.cases.length - 1, name);
  }
});

test("a baseline's figures sit on each lane's own rows, matched by job, target and case", POSIX, (t) => {
  const BASE = "45434125770";
  const root = mkdtempSync(join(tmpdir(), "ci-profile-baseline-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  // The baseline: the same recorded run under another id, with crozier-e2e:test and one
  // nextest case taking a different time on each lane.
  const shift = { "test-linux": 100, "test-windows": -250, "test-macos": 40 };
  const caseShift = { "test-linux": 2, "test-windows": 5, "test-macos": 0.5 };
  const run = JSON.parse(readFileSync(join(RUN_DIR, "run.json"), "utf8"));
  writeFileSync(join(root, "run.json"), JSON.stringify({ ...run, id: Number(BASE) }));
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ ...jobs, jobs: jobs.jobs.map((j) => ({ ...j, run_id: Number(BASE), id: j.id + 1 })) }));
  const logs = {};
  const gateLogs = {};
  const gate = readFileSync(CI_GATE_LOG, "utf8");
  for (const [job, id] of Object.entries(JOB_IDS)) {
    const text = readFileSync(join(RUN_DIR, `job-${id}.log`), "utf8");
    const moved = job === "lint" ? text : text.replace(/gate: task crozier-e2e:test: ([\d.]+)s/, (_, s) => `gate: task crozier-e2e:test: ${(Number(s) + shift[job]).toFixed(3)}s`);
    logs[id + 1] = join(root, `job-${id + 1}.log`);
    writeFileSync(logs[id + 1], moved);
    if (job === "lint") continue;
    gateLogs[job] = join(root, `gate-${job}.log`);
    writeFileSync(gateLogs[job], gate.replace(/\[ {3}0\.044s\](.*marking_a_draft_ready_does_not_rerun_ci)/, (_, rest) => `[   ${(0.044 + caseShift[job]).toFixed(3)}s]${rest}`));
  }
  const current = recordedRun(Object.fromEntries(TEST_LANES.map((job) => [job, CI_GATE_LOG])));
  const base = recordedRun(gateLogs);
  const r = replay(t, {
    runs: { ...current.runs, [BASE]: { run: join(root, "run.json"), jobs: join(root, "jobs.json"), artifacts: base.runs[RUN].artifacts } },
    logs: { ...current.logs, ...logs },
    downloads: { ...current.downloads, [BASE]: base.downloads[RUN] },
  });
  const report = json(r.run(["run", RUN, "--baseline", BASE]));
  assert.equal(report.baseline_run_id, Number(BASE));
  const own = { "test-linux": 794.45, "test-windows": 3379.639, "test-macos": 3352.935 };
  const draftReady = "crozier-ci::ci_workflow marking_a_draft_ready_does_not_rerun_ci";
  for (const job of TEST_LANES) {
    const l = lane(report, job);
    const e2e = target(l, "crozier-e2e:test");
    assert.equal(e2e.seconds, own[job], job);
    assert.equal(e2e.baseline_seconds, Math.round((own[job] + shift[job]) * 1000) / 1000, job);
    assert.equal(e2e.delta, -shift[job], job);
    const c = l.cases.find((x) => x.case === draftReady);
    assert.deepEqual([c.seconds, c.baseline_seconds, c.delta], [0.044, Math.round((0.044 + caseShift[job]) * 1000) / 1000, -caseShift[job]], job);
    // Every other row matches its baseline exactly.
    assert.ok(l.targets.filter((x) => x.target !== "crozier-e2e:test").every((x) => x.delta === 0), job);
    assert.ok(l.cases.filter((x) => x.case !== draftReady).every((x) => x.delta === 0), job);
    assert.deepEqual(l.missing, [], job);
  }
  assert.ok(target(lane(report, "lint"), "crozier:lint").delta === 0);
  // A baseline row the baseline lacks is named, not guessed.
  const md = r.run(["run", RUN, "--baseline", BASE, "--format", "markdown"]).stdout;
  assert.match(md, /\| crozier-e2e:test \| {2}\| 794\.5s \(-100\.0s vs 894\.5s\) \| 3379\.6s \(\+250\.0s vs 3129\.6s\) \| 3352\.9s \(-40\.0s vs 3392\.9s\) \|/);
});

test("a baseline without per-case data, or lacking a row, is named in the lane's missing", POSIX, (t) => {
  const BASE = "45434125771";
  const root = mkdtempSync(join(tmpdir(), "ci-profile-baseline-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const run = JSON.parse(readFileSync(join(RUN_DIR, "run.json"), "utf8"));
  writeFileSync(join(root, "run.json"), JSON.stringify({ ...run, id: Number(BASE) }));
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ ...jobs, jobs: jobs.jobs.filter((j) => j.name !== "test-macos").map((j) => ({ ...j, run_id: Number(BASE) })) }));
  const current = recordedRun({ "test-linux": CI_GATE_LOG });
  const linux = readFileSync(join(RUN_DIR, `job-${JOB_IDS["test-linux"]}.log`), "utf8").replace(/^.*gate: task crozier-e2e:test: .*$\n/m, "");
  const linuxLog = join(root, "linux.log");
  writeFileSync(linuxLog, linux);
  const r = replay(t, {
    runs: { ...current.runs, [BASE]: { run: join(root, "run.json"), jobs: join(root, "jobs.json"), artifacts: [] } },
    logs: { ...current.logs },
    downloads: current.downloads,
  });
  // The baseline shares the recorded job ids; its Linux log lacks crozier-e2e:test.
  const answers = JSON.parse(readFileSync(join(r.root, "answers.json"), "utf8"));
  mkdirSync(join(r.cache, BASE), { recursive: true });
  writeFileSync(join(r.cache, BASE, `job-${JOB_IDS["test-linux"]}.log`), linux);
  r.write(answers);
  const report = json(r.run(["run", RUN, "--baseline", BASE]));
  const l = lane(report, "test-linux");
  assert.ok(l.missing.includes(`baseline: run ${BASE} has no crozier-e2e:test in test-linux`), l.missing.join("\n"));
  assert.ok(l.missing.includes(`baseline: run ${BASE} recorded no per-case seconds in test-linux`));
  assert.equal(target(l, "crozier-e2e:test").delta, undefined);
  assert.ok(l.cases.every((c) => c.delta === undefined));
  assert.deepEqual(lane(report, "test-macos").missing, [`per-case seconds: run ${RUN} kept no test-timings-test-macos artifact`, `baseline: run ${BASE} has no test-macos lane`]);
});

test("under 40% of the core rate limit it refuses to fetch and names the reset", POSIX, (t) => {
  const reset = Math.floor(Date.now() / 1000) + 3600;
  const r = replay(t, { ...recordedRun(), quota: { resources: { core: { limit: 5000, remaining: 1999, reset, used: 3001 } } } });
  const result = r.run(["run", RUN]);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /only 1999\/5000 of the GitHub core rate limit remains \(under 40%\); no fetch made/);
  assert.ok(result.stderr.includes(`rerun after its reset at ${new Date(reset * 1000).toISOString()}`), result.stderr);
  assert.deepEqual(r.fetches(), []);
  // A reset due before the fetches would run is waited out instead.
  r.write({ ...recordedRun(), quota: { resources: { core: { limit: 5000, remaining: 10, reset: Math.floor(Date.now() / 1000), used: 4990 } } } });
  const waited = r.run(["run", RUN]);
  assert.equal(waited.status, 0, waited.stderr);
  assert.match(waited.stderr, /waiting for its reset/);
  // Exactly 40% left is enough.
  rmSync(r.cache, { recursive: true, force: true });
  r.write({ ...recordedRun(), quota: { resources: { core: { limit: 5000, remaining: 2000, reset, used: 3000 } } } });
  assert.equal(r.run(["run", RUN]).status, 0);
});

test("a run in progress, a run of another workflow and a bad invocation are refused", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-refuse-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const run = JSON.parse(readFileSync(join(RUN_DIR, "run.json"), "utf8"));
  writeFileSync(join(root, "running.json"), JSON.stringify({ ...run, status: "in_progress", conclusion: null }));
  writeFileSync(join(root, "other.json"), JSON.stringify({ ...run, id: 2, path: ".github/workflows/release.yml" }));
  const r = replay(t, { runs: { [RUN]: { run: join(root, "running.json") }, 2: { run: join(root, "other.json") } }, logs: {} });
  const running = r.run(["run", RUN]);
  assert.equal(running.status, 1);
  assert.match(running.stderr, /run 45434125778 is in_progress/);
  assert.equal(existsSync(join(r.cache, RUN, "run.json")), false, "a run in progress is never cached");
  assert.match(r.run(["run", "2"]).stderr, /not of \.github\/workflows\/ci\.yml/);
  for (const args of [["run"], ["run", "12x"], ["run", RUN, "--format", "html"], ["run", RUN, "--baseline"], ["local", "--cache-dir", root], ["walk"]]) {
    assert.equal(r.run(args).status, 2, args.join(" "));
  }
  assert.equal(r.run(["local", join(root, "absent.log")]).status, 2);
});

test("a cached jobs answer that is not GitHub's is refused, naming the file to delete", POSIX, (t) => {
  const r = replay(t, recordedRun());
  mkdirSync(join(r.cache, RUN), { recursive: true });
  cpSync(join(RUN_DIR, "run.json"), join(r.cache, RUN, "run.json"));
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  jobs.jobs[0].run_id = 1;
  writeFileSync(join(r.cache, RUN, "jobs.json"), JSON.stringify(jobs));
  const result = r.run(["run", RUN]);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /jobs are not GitHub jobs of that run/);
  assert.ok(result.stderr.includes(join(r.cache, RUN, "jobs.json")));
  writeFileSync(join(r.cache, RUN, "jobs.json"), "{");
  const torn = r.run(["run", RUN]);
  assert.equal(torn.status, 1);
  assert.match(torn.stderr, /the jobs answer at .*jobs\.json is not JSON/);
  assert.match(torn.stderr, /delete .*jobs\.json and rerun/);
  assert.deepEqual(r.fetches(), []);
});

test("a local gate log lists every unittest case's seconds, reconciled against what unittest ran", (t) => {
  const report = json(spawnSync(process.execPath, [CLI, "local", LOCAL_GATE_LOG], { encoding: "utf8" }));
  assert.equal(report.source.kind, "local");
  const l = report.lanes[0];
  assert.equal(l.job, "local");
  assert.deepEqual(l.missing, []);
  const text = readFileSync(LOCAL_GATE_LOG, "utf8");
  // unittest's own record of each suite: the cases in its durations block, and `Ran N` with
  // its skips (a decorator-skipped case runs no code, so has no duration).
  const plain = text.replace(/\u001b\[[0-9;]*m/g, "");
  for (const name of ["repin-cost:test", "golden-reach:test-reach"]) {
    const section = plain.slice(plain.indexOf(`> nx run ${name}\n`)).split(/\n> nx run /)[0];
    const ids = new Set([...section.matchAll(/^[\d.]+s\s+\S+ \((\S+)\)$/gm)].map((m) => m[1]));
    const ran = Number(/^Ran (\d+) tests? in /m.exec(section)[1]);
    const skipped = Number(/skipped=(\d+)/.exec(section)?.[1] ?? 0);
    const cases = l.cases.filter((c) => c.target === name);
    assert.deepEqual(new Set(cases.map((c) => c.case)), ids, name);
    assert.equal(cases.length, ids.size, name);
    assert.ok(cases.length >= ran - skipped && cases.length <= ran, `${name}: ${cases.length} of ${ran}`);
  }
  // The same log's nextest and Node cases (Node 23+ prints its spec reporter into a pipe).
  assert.equal(l.cases.filter((c) => c.target === "ci:test").length, Number(/(\d+) tests run/.exec(plain)[1]));
  assert.equal(l.cases.filter((c) => c.target === "gate-timing:test").length, Number(/^ℹ tests (\d+)$/m.exec(plain)[1]));
  // An interpreter before 3.12 runs the cases but prints no durations, saying so in the
  // words each unittest suite prints (read from its source): the target is named.
  const said = UNITTEST_SUITES.map((file) => {
    const message = /f"(unittest: per-case durations need Python 3\.12 or later; this is )\{sys\.version\.split\(\)\[0\]\}"/.exec(readFileSync(join(ROOT, file), "utf8"));
    assert.ok(message, `${file} no longer prints the message the reader names a target by`);
    return message[1];
  });
  const old = text.replace(/Slowest test durations\n-+\n(?:[\d.]+s .*\n)+/, `${said[0]}3.11.9\n`);
  const root = mkdtempSync(join(tmpdir(), "ci-profile-unittest-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  writeFileSync(join(root, "gate-1.log"), old);
  const missing = json(spawnSync(process.execPath, [CLI, "local", join(root, "gate-1.log")], { encoding: "utf8" })).lanes[0].missing;
  assert.ok(missing.some((m) => /: unittest on Python 3\.11\.9 reports no per-case durations \(3\.12 or later does\)$/.test(m)), missing.join("\n"));
});

test("the lanes the reader reports are ci.yml's jobs, and its test lanes the ones keeping timings", () => {
  const workflow = readFileSync(join(ROOT, ".github/workflows/ci.yml"), "utf8");
  const body = workflow.slice(workflow.indexOf("\njobs:\n"));
  const jobs = [...body.matchAll(/^ {2}([a-z][a-z0-9-]*):$/gm)].map((m) => [m[1], m.index]);
  assert.deepEqual(jobs.map(([name]) => name), [...LANES]);
  const keeping = jobs.filter(([, at], i) => body.slice(at, jobs[i + 1]?.[1]).includes("name: test-timings-${{ github.job }}")).map(([name]) => name);
  assert.deepEqual(keeping, TEST_LANES);
});
