// The real ci-profile CLI as a subprocess. Only the GitHub HTTP boundary is doubled: a
// `gh` on PATH that answers from run 45434125778's recorded jobs response and job-log
// excerpts, and serves recorded gate logs as a run's `test-timings-<job>` artifacts.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { chmodSync, cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, utimesSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";
import { LANES } from "../ci-profile.mjs";
import { NX_STATUSES } from "../parse.mjs";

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
// The answer to this request, or undefined for one no recording answers.
function answer() {
const say = (body) => (typeof body === "string" ? body : JSON.stringify(body));
if (args[0] === "api" && args.includes("rate_limit")) return say(a.quota);
if (args[0] === "run" && args[1] === "download") {
  const failed = process.env.CALLS + ".failed";
  if (a.failDownloadOnce && !fs.existsSync(failed)) { fs.writeFileSync(failed, ""); console.error("HTTP 502: Bad Gateway"); process.exit(1); }
  const files = a.downloads?.[args[2]]?.[args[args.indexOf("--name") + 1]];
  if (!files) { console.error("no valid artifacts found to download"); process.exit(1); }
  const dir = args[args.indexOf("--dir") + 1];
  for (const [name, from] of Object.entries(files)) fs.writeFileSync(path.join(dir, name), fs.readFileSync(from));
  return "";
}
const route = args.at(-1);
// A read that fails once: a 502 for the first request whose route holds one of these.
for (const [i, part] of (a.failOnce ?? []).entries()) {
  const marker = process.env.CALLS + ".failed-" + i;
  if (route.includes(part) && !fs.existsSync(marker)) { fs.writeFileSync(marker, ""); console.error("HTTP 502: Bad Gateway (" + part + ")"); process.exit(1); }
}
let m;
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/runs\\/(\\d+)$/.exec(route)) && a.runs[m[1]]) return say(fs.readFileSync(a.runs[m[1]].run, "utf8"));
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/runs\\/(\\d+)\\/jobs\\?.*\\bpage=(\\d+)/.exec(route)) && a.runs[m[1]]) {
  const recorded = JSON.parse(fs.readFileSync(a.runs[m[1]].jobs, "utf8"));
  // GitHub's pages: per_page jobs each, the last one short.
  const size = Number(/per_page=(\\d+)/.exec(route)[1]);
  return say({ ...recorded, jobs: recorded.jobs.slice((m[2] - 1) * size, m[2] * size) });
}
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/runs\\/(\\d+)\\/artifacts\\?/.exec(route)) && a.badArtifacts) return say({ artifacts: "none" });
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/runs\\/(\\d+)\\/artifacts\\?.*[?&]page=(\\d+)/.exec(route)) && a.runs[m[1]]) {
  const list = a.runs[m[1]].artifacts;
  return say({ total_count: a.runs[m[1]].totalCount ?? list.length, artifacts: list.slice((m[2] - 1) * 100, m[2] * 100) });
}
if ((m = /^repos\\/nickderobertis\\/crozier\\/actions\\/jobs\\/(\\d+)\\/logs$/.exec(route)) && a.logs[m[1]]) return say(fs.readFileSync(a.logs[m[1]], "utf8"));
}
const body = answer();
if (body === undefined) { console.error("unexpected request: " + args.join(" ")); process.exit(1); }
// A pipe drains asynchronously on macOS: exit only once the whole answer is written.
process.stdout.write(body, () => process.exit(0));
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

/** The recorded run, with its test lanes' artifacts served from `gateLogs` (job -> file, or name -> file). */
function recordedRun(gateLogs = {}, { expired = [] } = {}) {
  const artifacts = Object.keys(gateLogs).map((job, i) => ({ id: 900 + i, name: `test-timings-${job}`, expired: expired.includes(job) }));
  const files = (logs) => (typeof logs === "string" ? { "gate-4242.log": logs } : logs);
  return {
    runs: { [RUN]: { run: join(RUN_DIR, "run.json"), jobs: join(RUN_DIR, "jobs.json"), artifacts } },
    logs: Object.fromEntries(Object.values(JOB_IDS).map((id) => [id, join(RUN_DIR, `job-${id}.log`)])),
    downloads: { [RUN]: Object.fromEntries(Object.entries(gateLogs).map(([job, logs]) => [`test-timings-${job}`, files(logs)])) },
  };
}

/** The reader over one gate log written from `text`, as `local` reads it. */
function readLog(t, text, name = "gate-1.log") {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-log-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  writeFileSync(join(root, name), text);
  return json(spawnSync(process.execPath, [CLI, "local", join(root, name)], { encoding: "utf8" })).lanes[0];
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
  // Markdown carries each lane's delta beside its own seconds.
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
  jobs.jobs[0].run_id = Number(RUN);
  jobs.jobs[0].steps[3].completed_at = "2026-11-24T18:00:00Z";
  writeFileSync(join(r.cache, RUN, "jobs.json"), JSON.stringify(jobs));
  const reversed = r.run(["run", RUN]);
  assert.equal(reversed.status, 1);
  assert.match(reversed.stderr, /job 138689256759 has a span, steps or labels that are not GitHub's/);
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

test("artifacts the run lost, a download that failed and several gate logs in one artifact", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-artifacts-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  // A gate cut off before it finished writes no `gate: task` lines.
  writeFileSync(join(root, "unfinished.log"), readFileSync(CI_GATE_LOG, "utf8").replace(/^gate: task .*\n/gm, ""));
  const answers = recordedRun(
    { "test-linux": { "gate-1.log": CI_GATE_LOG, "gate-2.log": LOCAL_GATE_LOG }, "test-windows": CI_GATE_LOG, "test-macos": { "gate-3.log": join(root, "unfinished.log"), "notes.txt": CI_GATE_LOG } },
    { expired: ["test-windows"] },
  );
  const r = replay(t, { ...answers, failDownloadOnce: true });
  const failed = r.run(["run", RUN]);
  assert.equal(failed.status, 1);
  assert.match(failed.stderr, /HTTP 502/);
  assert.equal(existsSync(join(r.cache, RUN, "artifacts", "test-timings-test-linux")), false, "a failed download leaves nothing cached");
  const report = json(r.run(["run", RUN]));
  const linux = lane(report, "test-linux");
  // Both of the lane's gate logs: the CI run's targets and the local run's unittest ones.
  assert.deepEqual(new Set(linux.cases.map((c) => c.target)), new Set(["ci:test", "github-workflows:test", "llmlint-resolution:test", "gate-timing:test", "repin-cost:test", "golden-reach:test-reach"]));
  assert.deepEqual(linux.missing, []);
  assert.deepEqual(lane(report, "test-windows").missing, [`per-case seconds: run ${RUN}'s test-timings-test-windows artifact has expired`]);
  assert.deepEqual(lane(report, "test-macos").missing, ["gate-3.log: no gate: task lines, so its per-case seconds are unattributed (the gate did not finish)"]);
  assert.deepEqual(lane(report, "test-macos").cases, []);
  // An artifact already cached is read even once GitHub has expired it.
  cpSync(join(r.cache, RUN, "artifacts", "test-timings-test-linux"), join(r.cache, RUN, "artifacts", "test-timings-test-windows"), { recursive: true });
  assert.deepEqual(lane(json(r.run(["run", RUN])), "test-windows").cases, linux.cases);
});

test("an artifact list that is not GitHub's is refused, naming the file to delete", POSIX, (t) => {
  const r = replay(t, { ...recordedRun(), badArtifacts: true });
  const result = r.run(["run", RUN]);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /run 45434125778's artifact list is not GitHub's/);
  assert.ok(result.stderr.includes(`delete ${join(r.cache, RUN, "artifacts.json")}`), result.stderr);
});

test("a case the baseline run lacks is named, and the rest of the lane still compares", POSIX, (t) => {
  const BASE = "45434125772";
  const root = mkdtempSync(join(tmpdir(), "ci-profile-baseline-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const run = JSON.parse(readFileSync(join(RUN_DIR, "run.json"), "utf8"));
  writeFileSync(join(root, "run.json"), JSON.stringify({ ...run, id: Number(BASE) }));
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ ...jobs, jobs: jobs.jobs.map((j) => ({ ...j, run_id: Number(BASE) })) }));
  const dropped = "crozier-ci::ci_workflow marking_a_draft_ready_does_not_rerun_ci";
  writeFileSync(join(root, "gate.log"), readFileSync(CI_GATE_LOG, "utf8").split("\n").filter((l) => !l.includes("marking_a_draft_ready_does_not_rerun_ci")).join("\n"));
  const current = recordedRun({ "test-linux": CI_GATE_LOG });
  const r = replay(t, {
    runs: { ...current.runs, [BASE]: { run: join(root, "run.json"), jobs: join(root, "jobs.json"), artifacts: [{ id: 1, name: "test-timings-test-linux", expired: false }] } },
    logs: current.logs,
    downloads: { ...current.downloads, [BASE]: { "test-timings-test-linux": { "gate-1.log": join(root, "gate.log") } } },
  });
  const l = lane(json(r.run(["run", RUN, "--baseline", BASE])), "test-linux");
  assert.ok(l.missing.includes(`baseline: run ${BASE} has no case ${dropped} of ci:test in test-linux`), l.missing.join("\n"));
  assert.equal(l.cases.find((c) => c.case === dropped).delta, undefined);
  assert.ok(l.cases.filter((c) => c.case !== dropped).every((c) => c.delta === 0));
});

test("a local run's newest gate log is the default, its Nx profile gives its seconds, and several logs read as one lane", (t) => {
  // The tool as a checkout lays it out, so it finds that checkout's .nx/logs.
  const root = mkdtempSync(join(tmpdir(), "ci-profile-checkout-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  for (const file of ["tools/ci-profile/ci-profile.mjs", "tools/ci-profile/parse.mjs", "tools/ci/gate-timing/core.mjs"]) {
    mkdirSync(join(root, file, ".."), { recursive: true });
    cpSync(join(ROOT, file), join(root, file));
  }
  const cli = join(root, "tools/ci-profile/ci-profile.mjs");
  const local = (...args) => spawnSync(process.execPath, [cli, "local", ...args], { encoding: "utf8", cwd: root });
  const none = local();
  assert.equal(none.status, 1);
  assert.match(none.stderr, /no gate log in .*logs/);
  assert.match(none.stderr, /run a gate recipe \(just test, just check\) first/);
  const logs = join(root, ".nx", "logs");
  mkdirSync(logs, { recursive: true });
  cpSync(CI_GATE_LOG, join(logs, "gate-1.log"));
  cpSync(LOCAL_GATE_LOG, join(logs, "gate-2.log"));
  utimesSync(join(logs, "gate-1.log"), new Date(2026, 0, 1), new Date(2026, 0, 1));
  // Nx's trace: two tasks, 0-90 s and 30-120 s, so the gate ran 120 s.
  writeFileSync(join(logs, "gate-2.profile.json"), JSON.stringify([{ ph: "X", name: "ci:test", ts: 1e6, dur: 90e6 }, { ph: "X", name: "repin-cost:test", ts: 31e6, dur: 90e6 }, { ph: "M", name: "thread_name" }]));
  const newest = json(local()).lanes[0];
  assert.deepEqual(newest.steps, [{ name: "gate-2", seconds: 120 }]);
  assert.equal(newest.seconds, 120);
  assert.ok(newest.cases.some((c) => c.target === "repin-cost:test") && !newest.cases.some((c) => c.target === "github-workflows:test"));
  const both = json(local(join(logs, "gate-1.log"), join(logs, "gate-2.log"))).lanes[0];
  assert.deepEqual(both.steps, [{ name: "gate-1", seconds: null }, { name: "gate-2", seconds: 120 }]);
  assert.equal(both.seconds, null, "a gate run without its profile has no wall time to add");
  // ci:test ran in both: one row, its seconds and each shared case's seconds summed.
  const first = json(local(join(logs, "gate-1.log"))).lanes[0];
  const key = (c) => `${c.target}\u0000${c.case}`;
  assert.equal(both.targets.length, 7);
  assert.equal(target(both, "ci:test").seconds, Math.round((target(first, "ci:test").seconds + target(newest, "ci:test").seconds) * 1000) / 1000);
  assert.equal(both.cases.length, new Set([...first.cases, ...newest.cases].map(key)).size);
  const shared = "crozier-ci::ci_workflow marking_a_draft_ready_does_not_rerun_ci";
  const secs = (l) => l.cases.find((c) => c.case === shared).seconds;
  assert.equal(secs(both), Math.round((secs(first) + secs(newest)) * 1e9) / 1e9);
  writeFileSync(join(logs, "gate-2.profile.json"), JSON.stringify([{ ph: "X", name: "ci:test", ts: 1e6, dur: -5 }]));
  const bad = local();
  assert.equal(bad.status, 1);
  assert.match(bad.stderr, /gate-2\.profile\.json holds a task event without a start and a non-negative duration/);
  writeFileSync(join(logs, "gate-2.profile.json"), JSON.stringify({ traceEvents: [] }));
  const shape = local();
  assert.equal(shape.status, 1);
  assert.match(shape.stderr, /gate-2\.profile\.json is not an Nx profile \(a list of trace events\)/);
});

test("a failed task's open group, nested Nx headers and output without counts are attributed and named", (t) => {
  const log = readFileSync(CI_GATE_LOG, "utf8");
  const lines = log.split("\n");
  // Nx leaves a failed task's group open; a nested Nx inside ci:test prints its own headers.
  const end = lines.findIndex((l, i) => i > lines.findIndex((x) => x.endsWith("nx run\u001b[22m llmlint-resolution:test")) && l === "::endgroup::");
  const nested = lines.findIndex((l) => l.includes("Starting") && l.includes("80"));
  const reworked = [...lines.slice(0, end), ...lines.slice(end + 1)];
  reworked.splice(nested - 1, 0, "::group::✅ \u001b[2m> \u001b[22m\u001b[2mnx run\u001b[22m crozier:build", "> nx run elsewhere:test", "::endgroup::");
  const whole = readLog(t, log);
  const moved = readLog(t, reworked.join("\n"));
  assert.deepEqual(moved.cases, whole.cases);
  assert.deepEqual(moved.missing, []);
  // More cases than the runner counted, cases with no count, a TAP case with no time, and a
  // test target whose output holds no runner at all.
  const tap = log.slice(log.indexOf("# Subtest: unknown runners"), log.indexOf("# Subtest: shorthand triggers"));
  const extra = log.replace("# Subtest: shorthand triggers", `${tap.replaceAll("unknown runners", "another runner")}# Subtest: shorthand triggers`);
  assert.deepEqual(readLog(t, extra).missing, ["github-workflows:test: 36 node case(s) parsed where the runner reports 35 executed"]);
  assert.deepEqual(readLog(t, log.replace(/^# tests 35$/m, "")).missing, ["github-workflows:test: node printed cases but no case count to reconcile them against"]);
  const untimed = log.replace(/(ok 6 - unknown runners[^\n]*\n {2}---\n) {2}duration_ms: [\d.]+\n/, "$1");
  assert.notEqual(untimed, log);
  assert.deepEqual(readLog(t, untimed).missing, ["github-workflows:test: node case 'unknown runners, calls, matrices and cycles fail loudly; real matrix include/exclude expands' printed no duration_ms"]);
  const scripted = log.replace("gate: task ci:test:", "gate: task docs:test: 1.000s (success)\ngate: task ci:test:").replace("::group::✅ \u001b[2m> \u001b[22m\u001b[2mnx run\u001b[22m crozier:build", "::group::✅ > nx run docs:test\n\n> bash docs/check.sh\nall documents link\n::endgroup::\n::group::✅ \u001b[2m> \u001b[22m\u001b[2mnx run\u001b[22m crozier:build");
  assert.deepEqual(readLog(t, scripted).missing, ["docs:test: its output holds no test runner's per-case durations"]);
});

test("Node's TAP and spec reporters give the same leaf cases, suites and parents left out", (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-node-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  writeFileSync(join(root, "suite.test.mjs"), `import { describe, it, test } from "node:test";
describe("a suite", () => { it("a leaf", () => {}); describe("an inner suite", () => { it("a deeper leaf", () => {}); }); });
test("a parent", async (t) => { await t.test("its child", () => {}); });
test("a plain test", () => {});
test("a skipped test", { skip: true }, () => {});
test("a failing test", () => { throw new Error("as it should"); });
`);
  // This runner's own context would turn the inner runner into its child.
  const env = { ...process.env };
  delete env.NODE_TEST_CONTEXT;
  const leaves = ["a suite > a leaf", "a suite > an inner suite > a deeper leaf", "a parent > its child", "a plain test", "a skipped test", "a failing test"];
  for (const reporter of ["tap", "spec"]) {
    const run = spawnSync(process.execPath, ["--test", `--test-reporter=${reporter}`, "suite.test.mjs"], { cwd: root, encoding: "utf8", env });
    assert.equal(run.status, 1, `${reporter}: the failing test fails the run`);
    const l = readLog(t, `> nx run a:test\n\n${run.stdout}\ngate: task a:test: 1.000s (failure)\n`);
    assert.deepEqual(new Set(l.cases.map((c) => c.case)), new Set(leaves), reporter);
    assert.equal(l.cases.length, leaves.length, reporter);
    assert.deepEqual(l.missing, [], reporter);
  }
});

test("a run with more jobs than one page reads its lanes from every page", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-pages-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  // 146 other jobs ahead of the four lanes, so the lanes fall on GitHub's second page.
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  const others = Array.from({ length: 146 }, (_, i) => ({ ...jobs.jobs[2], id: 1000 + i, name: `matrix-leg-${i}`, steps: [] }));
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ total_count: 150, jobs: [...others, ...jobs.jobs] }));
  const answers = recordedRun();
  answers.runs[RUN].jobs = join(root, "jobs.json");
  const r = replay(t, answers);
  const report = json(r.run(["run", RUN]));
  assert.deepEqual(report.lanes.map((l) => l.job), ["lint", "test-linux", "test-windows", "test-macos"]);
  const pages = r.fetches().filter((c) => c.at(-1).includes("/jobs?")).map((c) => /[?&]page=(\d+)/.exec(c.at(-1))[1]);
  assert.deepEqual(pages, ["1", "2"]);
});

test("nextest's retries and failures and pytest's failures, expected failures and errors reconcile", (t) => {
  // nextest prints each try of a retried test; one case is all its tries.
  const nextest = [
    "> nx run crate:test",
    "",
    "    Starting 3 tests across 1 binary",
    "   TRY 1 FAIL [   0.400s] crate::suite a_flaky_case",
    "   TRY 2 PASS [   0.250s] crate::suite a_flaky_case",
    "        PASS [   0.010s] crate::suite a_passing_case",
    "        SLOW [> 60.000s] crate::suite a_failing_case",
    "        FAIL [  61.500s] crate::suite a_failing_case",
    "------------",
    "     Summary [  62.200s] 3 tests run: 2 passed (1 flaky), 1 failed, 0 skipped",
    "",
    "gate: task crate:test: 63.000s (failure)",
  ].join("\n");
  const n = readLog(t, nextest);
  assert.deepEqual(n.cases.map((c) => [c.case, c.seconds]), [["crate::suite a_failing_case", 61.5], ["crate::suite a_flaky_case", 0.65], ["crate::suite a_passing_case", 0.01]]);
  assert.deepEqual(n.missing, []);
  assert.deepEqual(readLog(t, nextest.replace(/^.*a_passing_case\n/m, "")).missing, ["crate:test: 2 nextest case(s) parsed where the runner reports 3 executed"]);
  // pytest counts a teardown error beside the case's own outcome, so errors widen the range.
  const pytest = (summary, ...ids) => readLog(t, [
    "> nx run py:test",
    "",
    "============================== slowest durations ===============================",
    ...ids.flatMap((id) => [`0.20s call     tests/t_test.py::${id}`, `0.01s setup    tests/t_test.py::${id}`]),
    `==== ${summary} in 1.10s ====`,
    "",
    "gate: task py:test: 2.000s (failure)",
  ].join("\n"));
  const ids = ["test_passes", "test_fails", "test_xfails", "test_xpasses", "test_errors_in_teardown", "test_errors_in_setup"];
  const p = pytest("1 failed, 2 passed, 1 xfailed, 1 xpassed, 2 errors", ...ids);
  assert.deepEqual(p.missing, []);
  assert.equal(p.cases.length, 6);
  assert.deepEqual(p.cases.find((c) => c.case === "tests/t_test.py::test_fails").seconds, 0.21);
  assert.deepEqual(pytest("1 failed, 2 passed, 1 xfailed, 1 xpassed, 2 errors", ...ids.slice(0, 4)).missing, ["py:test: 4 pytest case(s) parsed where the runner reports 5 to 7 executed"]);
});

test("run metadata that is not a ci.yml run of that id is refused, and a fresh fetch recovers", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-metadata-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const run = JSON.parse(readFileSync(join(RUN_DIR, "run.json"), "utf8"));
  writeFileSync(join(root, "malformed.json"), JSON.stringify({ ...run, head_sha: "not a sha" }));
  writeFileSync(join(root, "other-id.json"), JSON.stringify({ ...run, id: 45434125779 }));
  const answers = recordedRun();
  const r = replay(t, { ...answers, runs: { [RUN]: { ...answers.runs[RUN], run: join(root, "malformed.json") } } });
  const malformed = r.run(["run", RUN]);
  assert.equal(malformed.status, 1);
  assert.match(malformed.stderr, /run 45434125778's metadata is not a workflow run: missing or invalid run metadata/);
  r.write({ ...answers, runs: { [RUN]: { ...answers.runs[RUN], run: join(root, "other-id.json") } } });
  const other = r.run(["run", RUN]);
  assert.equal(other.status, 1);
  assert.match(other.stderr, /GitHub answered run 45434125779 for run 45434125778/);
  assert.equal(existsSync(join(r.cache, RUN, "run.json")), false, "a refused answer is never cached");
  // A bad cached copy is refused the same way; deleting it, as the message says, recovers.
  mkdirSync(join(r.cache, RUN), { recursive: true });
  writeFileSync(join(r.cache, RUN, "run.json"), JSON.stringify({ ...run, path: 7 }));
  r.write(answers);
  const cached = r.run(["run", RUN]);
  assert.equal(cached.status, 1);
  assert.ok(cached.stderr.includes(`delete ${join(r.cache, RUN, "run.json")} if it is cached, then rerun`), cached.stderr);
  rmSync(join(r.cache, RUN, "run.json"));
  assert.equal(r.run(["run", RUN]).status, 0);
});

test("--help prints the usage on stdout, and an option given twice is refused", () => {
  const cli = (...args) => spawnSync(process.execPath, [CLI, ...args], { encoding: "utf8" });
  const help = cli("--help");
  assert.equal(help.status, 0);
  assert.match(help.stdout, /^usage: node tools\/ci-profile\/ci-profile\.mjs run <run-id> \[--baseline <run-id> \| --job-pair <baseline-job>:<change-job>\.\.\.\] \[--cache-dir DIR\] \[--format json\|markdown\]\n {7}node tools\/ci-profile\/ci-profile\.mjs local \[<gate log>\.\.\.\] \[--format json\|markdown\]\n$/);
  assert.equal(help.stderr, "");
  const twice = cli("run", RUN, "--format", "json", "--format", "markdown");
  assert.equal(twice.status, 2);
  assert.equal(twice.stdout, "");
  assert.match(twice.stderr, /^ci-profile: run does not take '--format' twice\nci-profile: usage:/);
});

test("a rerun's jobs from earlier attempts read as their lanes, and a job that never started fetches no log", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-attempts-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  // Attempt 2 reran the test lanes only: lint stays on attempt 1, and test-macos was skipped.
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  const edited = jobs.jobs.map((j) => {
    if (j.name === "lint") return { ...j, run_attempt: 1 };
    if (j.name === "test-macos") return { ...j, conclusion: "skipped", started_at: j.created_at, completed_at: j.created_at, steps: [] };
    return j;
  });
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ ...jobs, jobs: edited }));
  const answers = recordedRun();
  answers.runs[RUN].jobs = join(root, "jobs.json");
  const r = replay(t, answers);
  const report = json(r.run(["run", RUN]));
  assert.deepEqual(report.lanes.map((l) => l.job), LANES);
  assert.equal(lane(report, "lint").targets.length, 151);
  assert.deepEqual(lane(report, "test-macos"), { job: "test-macos", os: "macos", seconds: 0, steps: [], targets: [], cases: [], missing: [`per-case seconds: run ${RUN} kept no test-timings-test-macos artifact`] });
  assert.ok(!r.fetches().some((c) => c.at(-1).endsWith(`/jobs/${JOB_IDS["test-macos"]}/logs`)), "no log read for a job that never ran");
  // A job from an attempt the run has not reached is not this run's.
  rmSync(r.cache, { recursive: true, force: true });
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ ...jobs, jobs: jobs.jobs.map((j) => (j.name === "lint" ? { ...j, run_attempt: 3 } : j)) }));
  const ahead = r.run(["run", RUN]);
  assert.equal(ahead.status, 1);
  assert.match(ahead.stderr, /a job of attempt 3 in a run of 2/);
});

test("a gate status Nx does not report is refused, and the statuses are Nx's own", (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-status-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  writeFileSync(join(root, "gate-1.log"), readFileSync(CI_GATE_LOG, "utf8").replace("gate: task ci:test: 51.489s (success)", "gate: task ci:test: 51.489s (cached-somewhere)"));
  const read = spawnSync(process.execPath, [CLI, "local", join(root, "gate-1.log")], { encoding: "utf8" });
  assert.equal(read.status, 1);
  assert.match(read.stderr, /gate-1\.log is not a log this reader knows: 'cached-somewhere' \(for ci:test\) is not a status Nx reports a task with/);
  // The pinned Nx's own declaration of the statuses its profile records.
  const declared = readFileSync(join(ROOT, "node_modules/nx/dist/src/tasks-runner/tasks-runner.d.ts"), "utf8");
  const union = /export type TaskStatus = ([^;]+);/.exec(declared)[1];
  assert.deepEqual([...union.matchAll(/'([^']+)'/g)].map((m) => m[1]).sort(), [...NX_STATUSES].sort());
});

test("a target replayed in one gate run and run in another is one uncached row with both statuses", (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-merge-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const log = readFileSync(CI_GATE_LOG, "utf8");
  writeFileSync(join(root, "gate-1.log"), log);
  writeFileSync(join(root, "gate-2.log"), log.replace("gate: task ci:test: 51.489s (success)", "gate: task ci:test: 0.004s (remote-cache)"));
  writeFileSync(join(root, "gate-3.log"), log.replace("gate: task ci:test: 51.489s (success)", "gate: task ci:test: 0.002s (local-cache)"));
  const read = (...names) => json(spawnSync(process.execPath, [CLI, "local", ...names.map((n) => join(root, n))], { encoding: "utf8" })).lanes[0];
  assert.deepEqual(target(read("gate-1.log", "gate-2.log"), "ci:test"), { target: "ci:test", seconds: 51.493, status: "success+remote-cache", cached: false });
  assert.deepEqual(target(read("gate-2.log", "gate-3.log"), "ci:test"), { target: "ci:test", seconds: 0.006, status: "remote-cache+local-cache", cached: true });
  // A `gate: task` line that is not one is refused, not skipped; the gate's own notice is not one.
  writeFileSync(join(root, "gate-4.log"), log.replace("gate: task ci:test: 51.489s (success)", "gate: task ci:test: soon (success)"));
  const torn = spawnSync(process.execPath, [CLI, "local", join(root, "gate-4.log")], { encoding: "utf8" });
  assert.equal(torn.status, 1);
  assert.match(torn.stderr, /gate-4\.log is not a log this reader knows: 'gate: task ci:test: soon \(success\)' is not a gate: task line/);
  writeFileSync(join(root, "gate-5.log"), `${log}gate: task timings unavailable: ENOENT\n`);
  assert.deepEqual(read("gate-5.log").targets, read("gate-1.log").targets);
});

test("markdown escapes a pipe or a line break in a name, so each row stays one row", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-markdown-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  const windows = jobs.jobs.find((j) => j.name === "test-windows");
  windows.steps.find((s) => s.name === "Bootstrap").name = "Bootstrap | the tools\nand the venv";
  writeFileSync(join(root, "jobs.json"), JSON.stringify(jobs));
  writeFileSync(join(root, "gate.log"), readFileSync(CI_GATE_LOG, "utf8").replaceAll("unknown runners, calls", "unknown runners | calls"));
  const answers = recordedRun({ "test-windows": join(root, "gate.log") });
  answers.runs[RUN].jobs = join(root, "jobs.json");
  const md = replay(t, answers).run(["run", RUN, "--format", "markdown"]).stdout;
  assert.match(md, /^\| Bootstrap \\\| the tools and the venv \| {2}\| {2}\| 18\.0s \| {2}\|$/m);
  assert.match(md, /^\| github-workflows:test \| unknown runners \\\| calls, matrices and cycles fail loudly; real matrix include\/exclude expands \| {2}\| {2}\| 0\.0s \| {2}\|$/m);
  const rows = md.slice(md.indexOf("## Cases"), md.indexOf("## Missing")).split("\n").filter((l) => l.startsWith("|"));
  assert.ok(rows.every((l) => l.replaceAll("\\|", "").split("|").length === 8), "every case row has its 6 cells: target, case and four lanes");
});

test("an artifact with no gate log in it is named, not read as a lane with nothing missing", POSIX, (t) => {
  const r = replay(t, recordedRun({ "test-linux": { "gate-1.profile.json": CI_GATE_LOG, "notes.txt": CI_GATE_LOG } }));
  const l = lane(json(r.run(["run", RUN])), "test-linux");
  assert.deepEqual(l.cases, []);
  assert.deepEqual(l.missing, [`per-case seconds: run ${RUN}'s test-timings-test-linux artifact holds no gate-<pid>.log`]);
});

test("a runner count or duration no run prints is refused, naming the log", (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-counts-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const log = readFileSync(CI_GATE_LOG, "utf8");
  const refused = (text) => {
    writeFileSync(join(root, "gate-1.log"), text);
    const read = spawnSync(process.execPath, [CLI, "local", join(root, "gate-1.log")], { encoding: "utf8" });
    assert.equal(read.status, 1, read.stdout);
    return read.stderr;
  };
  assert.match(refused(log.replace(/80(\u001b\[0m tests run:)/, "9".repeat(20) + "$1")), /gate-1\.log is not a log this reader knows: ci:test's nextest output counts \d+ cases, which no run executes/);
  // A TAP stream whose parents outnumber its tests (a torn total) leaves a negative count.
  assert.match(refused(log.replace(/^# tests 35$/m, "# tests 0").replace("ok 6 - unknown runners", "    # Subtest: nested\n    ok 1 - nested\n      ---\n      duration_ms: 1\n      type: 'test'\n      ...\nok 6 - unknown runners")), /github-workflows:test's node output counts -1 cases/);
  assert.match(refused(log.replace(/^0\.06s call( {5}tools\/llmlint-resolution)/m, `${"9".repeat(400)}.0s call$1`)), /is not a duration a runner prints/);
});

test("an Nx profile with no task in it leaves the gate run's seconds unknown", (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-empty-profile-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  cpSync(CI_GATE_LOG, join(root, "gate-7.log"));
  writeFileSync(join(root, "gate-7.profile.json"), JSON.stringify([{ ph: "M", name: "process_name", pid: 1 }]));
  const l = json(spawnSync(process.execPath, [CLI, "local", join(root, "gate-7.log")], { encoding: "utf8" })).lanes[0];
  assert.deepEqual(l.steps, [{ name: "gate-7", seconds: null }]);
  assert.equal(l.seconds, null);
  assert.equal(l.cases.length, 125);
});

test("a GitHub read that fails leaves no partial cache, and the next run recovers", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-recover-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  // The lanes on the jobs answer's second page, so a page-2 failure strands page 1's.
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  const others = Array.from({ length: 100 }, (_, i) => ({ ...jobs.jobs[2], id: 2000 + i, name: `matrix-leg-${i}`, steps: [] }));
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ total_count: 104, jobs: [...others, ...jobs.jobs] }));
  const answers = recordedRun();
  answers.runs[RUN].jobs = join(root, "jobs.json");
  const r = replay(t, { ...answers, failOnce: [`actions/runs/${RUN}`, "&page=2", `/jobs/${JOB_IDS["test-windows"]}/logs`] });
  const dir = join(r.cache, RUN);
  const first = r.run(["run", RUN]);
  assert.equal(first.status, 1);
  assert.match(first.stderr, /HTTP 502: Bad Gateway \(actions\/runs\/45434125778\)/);
  assert.equal(existsSync(join(dir, "run.json")), false);
  const second = r.run(["run", RUN]);
  assert.equal(second.status, 1);
  assert.match(second.stderr, /HTTP 502: Bad Gateway \(&page=2\)/);
  assert.equal(existsSync(join(dir, "jobs.json")), false, "page 1 alone is never cached as the run's jobs");
  const third = r.run(["run", RUN]);
  assert.equal(third.status, 1);
  assert.match(third.stderr, /HTTP 502: Bad Gateway \(\/jobs\/138689256759\/logs\)/);
  assert.equal(existsSync(join(dir, `job-${JOB_IDS["test-windows"]}.log`)), false);
  const report = json(r.run(["run", RUN]));
  assert.deepEqual(report.lanes.map((l) => [l.job, l.targets.length]), [["lint", 151], ["test-linux", 76], ["test-windows", 78], ["test-macos", 64]]);
});

test("every outcome nextest ends a case with is one case, and a slow notice is none", (t) => {
  const outcomes = ["PASS", "FAIL", "FLAKY 2/3", "TIMEOUT", "SIGSEGV", "SIGABRT", "SIGBUS", "SIGILL", "ABORT", "LEAK", "LEAK-FAIL"];
  const lines = outcomes.map((o, i) => `        ${o} [   ${(i + 1).toFixed(3)}s] crate::suite case_${i}`);
  const log = ["> nx run crate:test", "", `    Starting ${outcomes.length} tests across 1 binary`, "        SLOW [> 60.000s] crate::suite case_3", ...lines, `     Summary [  66.000s] ${outcomes.length} tests run: 3 passed (1 flaky, 1 leaky), 8 failed, 0 skipped`, "", "gate: task crate:test: 70.000s (failure)"].join("\n");
  const l = readLog(t, log);
  assert.deepEqual(l.cases.map((c) => [c.case, c.seconds]).sort((a, b) => a[1] - b[1]), outcomes.map((_, i) => [`crate::suite case_${i}`, i + 1]));
  assert.deepEqual(l.missing, []);
});

test("a runner that prints its count but no per-case durations is named for that", (t) => {
  // unittest without --durations, as a suite that never asked for them prints it.
  const log = ["> nx run old:test", "", "test_a (suite.Tests.test_a) ... ok", "", "----------------------------------------------------------------------", "Ran 6 tests in 0.010s", "", "OK", "", "gate: task old:test: 1.000s (success)"].join("\n");
  assert.deepEqual(readLog(t, log).missing, ["old:test: unittest reports 6 executed but printed no per-case durations"]);
});

test("an artifact list read across pages is read whole, and one short of GitHub's count is refused", POSIX, (t) => {
  // 150 other artifacts ahead of the timings, so the timings sit on the second page.
  const answers = recordedRun({ "test-linux": CI_GATE_LOG });
  const others = Array.from({ length: 150 }, (_, i) => ({ id: 5000 + i, name: `coverage-${i}`, expired: false }));
  answers.runs[RUN].artifacts = [...others, ...answers.runs[RUN].artifacts];
  const r = replay(t, answers);
  const l = lane(json(r.run(["run", RUN])), "test-linux");
  assert.equal(l.cases.length, 125);
  assert.deepEqual(r.fetches().filter((c) => c.at(-1).includes("/artifacts?")).map((c) => /[?&]page=(\d+)/.exec(c.at(-1))[1]), ["1", "2"]);
  // GitHub counting more than its pages hold is a list read short.
  rmSync(r.cache, { recursive: true, force: true });
  answers.runs[RUN].totalCount = 152;
  r.write(answers);
  const short = r.run(["run", RUN]);
  assert.equal(short.status, 1);
  assert.match(short.stderr, /run 45434125778's artifact list holds 151 of the 152 artifacts GitHub counts/);
});

test("a run with no test lane reports its lint lane and asks for no artifacts", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-lint-only-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ total_count: 1, jobs: jobs.jobs.filter((j) => j.name === "lint") }));
  const answers = recordedRun();
  answers.runs[RUN].jobs = join(root, "jobs.json");
  const r = replay(t, answers);
  const report = json(r.run(["run", RUN]));
  assert.deepEqual(report.lanes.map((l) => [l.job, l.targets.length, l.missing]), [["lint", 151, []]]);
  assert.ok(!r.fetches().some((c) => c.at(-1).includes("/artifacts")), "no artifact read for a run without a test lane");
});

test("--job-pair compares jobs of one run: each change job's steps, targets and cases beside its baseline job's (#1019)", POSIX, (t) => {
  const r = replay(t, recordedRun(Object.fromEntries(TEST_LANES.map((job) => [job, CI_GATE_LOG]))));
  const report = json(r.run(["run", RUN, "--job-pair", "test-linux:test-windows", "--job-pair", "test-macos:test-linux"]));
  assert.equal(report.schema_version, 1);
  assert.deepEqual(report.job_pairs, [{ baseline: "test-linux", change: "test-windows" }, { baseline: "test-macos", change: "test-linux" }]);
  assert.equal(report.baseline_run_id, undefined);
  // The lanes are the change jobs, in the order the pairs name them.
  assert.deepEqual(report.lanes.map((l) => [l.job, l.baseline_job, l.seconds, l.baseline_seconds, l.delta]), [
    ["test-windows", "test-linux", 7979, 5366, 2613],
    ["test-linux", "test-macos", 5366, 8493, -3127],
  ]);
  const windows = lane(report, "test-windows");
  const step = windows.steps.find((s) => s.name === "Test the affected projects");
  assert.deepEqual([step.seconds, step.baseline_seconds, step.delta], [7204, 2971, 4233]);
  const e2e = target(windows, "crozier-e2e:test");
  assert.deepEqual([e2e.seconds, e2e.baseline_seconds, e2e.delta], [3379.639, 794.45, 2585.189]);
  // Both jobs kept the same gate log, so every case pairs with itself.
  assert.ok(windows.cases.length > 0);
  assert.ok(windows.cases.every((c) => c.delta === 0 && c.baseline_seconds === c.seconds));
  // A step or target only the change job has is named, never dropped.
  const recorded = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8")).jobs;
  const linuxSteps = new Set(recorded.find((j) => j.name === "test-linux").steps.map((x) => x.name));
  const onlyWindows = windows.steps.filter((s) => !linuxSteps.has(s.name));
  assert.ok(onlyWindows.length > 0);
  for (const s of onlyWindows) assert.ok(windows.missing.includes(`baseline: job test-linux has no step ${s.name}`), s.name);
  for (const x of windows.targets.filter((x) => x.delta === undefined)) assert.ok(windows.missing.includes(`baseline: job test-linux has no ${x.target} in test-windows`), x.target);
  // Only the three named jobs' logs were read: lint was not.
  assert.ok(!r.fetches().some((c) => c.at(-1).endsWith(`/jobs/${JOB_IDS.lint}/logs`)));
  const md = r.run(["run", RUN, "--job-pair", "test-linux:test-windows", "--format", "markdown"]).stdout;
  assert.match(md, /^# ci-profile: run 45434125778 at 51283284af51, job pairs test-linux -> test-windows\n/);
  assert.match(md, /\| seconds \| 7979\.0s \(\+2613\.0s vs 5366\.0s\) \|/);
  assert.match(md, /\| Test the affected projects \| 7204\.0s \(\+4233\.0s vs 2971\.0s\) \|/);
});

test("--job-pair refuses a job the run lacks or another run's job, naming it, and a pair it cannot read (#1019)", POSIX, (t) => {
  const root = mkdtempSync(join(tmpdir(), "ci-profile-pairs-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const r = replay(t, recordedRun());
  const absent = r.run(["run", RUN, "--job-pair", "test-linux:test-windows-baseline"]);
  assert.equal(absent.status, 1);
  assert.match(absent.stderr, /^ci-profile: run 45434125778 has no job named 'test-windows-baseline' \(its jobs: lint, test-linux, test-macos, test-windows\)\n/);
  assert.equal(absent.stdout, "");
  // A jobs answer holding a job of another run: the pair naming it is refused by that job's name.
  const jobs = JSON.parse(readFileSync(join(RUN_DIR, "jobs.json"), "utf8"));
  writeFileSync(join(root, "jobs.json"), JSON.stringify({ ...jobs, jobs: jobs.jobs.map((j) => (j.name === "test-windows" ? { ...j, run_id: 45434125700 } : j)) }));
  const answers = recordedRun();
  answers.runs[RUN].jobs = join(root, "jobs.json");
  rmSync(r.cache, { recursive: true, force: true });
  r.write(answers);
  const foreign = r.run(["run", RUN, "--job-pair", "test-linux:test-windows"]);
  assert.equal(foreign.status, 1);
  assert.match(foreign.stderr, new RegExp(`job 'test-windows' \\(${JOB_IDS["test-windows"]}\\) belongs to run 45434125700, not run ${RUN}`));
  // Invocations it does not take.
  for (const pair of ["test-linux", "test-linux:", ":test-linux", "a:b:c", "test-linux:test-linux", " test-linux:test-windows"]) {
    const bad = r.run(["run", RUN, "--job-pair", pair]);
    assert.equal(bad.status, 2, pair);
  }
  assert.match(r.run(["run", RUN, "--job-pair", "lint:test-linux", "--job-pair", "test-macos:test-linux"]).stderr, /names 'test-linux' as the change job of two pairs/);
  assert.match(r.run(["run", RUN, "--job-pair", "lint:test-linux", "--baseline", RUN]).stderr, /pass one/);
  assert.equal(r.run(["local", "--job-pair", "lint:test-linux"]).status, 2);
});

test("without --job-pair the report keeps its schema: the default lanes and no pair fields (#1019)", POSIX, (t) => {
  const r = replay(t, recordedRun({ "test-linux": CI_GATE_LOG }));
  const report = json(r.run(["run", RUN]));
  assert.deepEqual(Object.keys(report), ["schema_version", "source", "lanes"]);
  assert.deepEqual(report.lanes.map((l) => l.job), LANES);
  for (const l of report.lanes) {
    assert.deepEqual(Object.keys(l), ["job", "os", "seconds", "steps", "targets", "cases", "missing"]);
    for (const s of l.steps) assert.deepEqual(Object.keys(s), ["name", "seconds"]);
  }
  assert.ok(lane(report, "test-linux").cases.every((c) => !("delta" in c)));
});
