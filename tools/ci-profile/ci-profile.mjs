#!/usr/bin/env node
// Where a lane's time goes: per CI step, per Nx target and per test case, for one
// `ci.yml` run or a local gate run, with every lane side by side.
//
//   node tools/ci-profile/ci-profile.mjs run <run-id> [--baseline <run-id> | --job-pair <baseline-job>:<change-job>...] [--cache-dir DIR] [--format json|markdown]
//   node tools/ci-profile/ci-profile.mjs local [<gate log>...] [--format json|markdown]
//
// `--job-pair` compares two jobs of the one run instead (a controlled baseline job beside the
// job running a change), and may be repeated: the report's lanes are the change jobs, each with
// its baseline job's figures on its own steps, targets and cases.
//
// `run` reads the run's jobs (per-step seconds), each lane's job log (the gate's
// `gate: task` lines: per-target seconds, on any past run) and each test lane's
// `test-timings-<job>` artifact (the gate logs, holding every case a runner printed).
// Every fetch is cached under DIR (default ${XDG_CACHE_HOME:-~/.cache}/crozier/ci-profile)
// and the cache is read first; a run still in progress is never cached. It refuses to
// fetch with under 40% of the GitHub core rate limit left unless the reset is under a
// minute away, which it waits out. `local` reads gate logs, by default the newest
// .nx/logs/gate-*.log.
//
// Exit: 0 report written; 1 a read failed or was refused; 2 an invocation it does not take.
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync, readdirSync, readFileSync, realpathSync, renameSync, rmSync, statSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { basename, dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { command, readText, REPOSITORY, validateAttempt, validateQuota, validateRun, validTimestamp } from "../ci/gate-timing/core.mjs";
import { gateTasks, mergeTargets, parseGateLog, reconcile, sum } from "./parse.mjs";

export const SCHEMA_VERSION = 1;
const TOOL = "ci-profile";
const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..", "..");
/** The lanes a report covers, in the order it shows them; the test lanes keep a timings artifact. */
export const LANES = Object.freeze(["lint", "test-linux", "test-windows", "test-macos"]);
const TEST_LANES = new Set(LANES.slice(1));
const QUOTA_FLOOR = 0.4;
const RESET_WAIT_MS = 60_000;
const USAGE = `usage: node tools/ci-profile/ci-profile.mjs run <run-id> [--baseline <run-id> | --job-pair <baseline-job>:<change-job>...] [--cache-dir DIR] [--format json|markdown]
       node tools/ci-profile/ci-profile.mjs local [<gate log>...] [--format json|markdown]`;

class Refusal extends Error {
  constructor(message, action, code = 1) {
    super(message);
    this.action = action;
    this.code = code;
  }
}

const sleep = (ms) => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, Math.max(0, ms));

/** Before any fetch: refuse under 40% of the core limit, unless its reset is moments away. */
function guardQuota() {
  const core = validateQuota(command("gh", ["api", "rate_limit"]));
  if (core.remaining >= core.limit * QUOTA_FLOOR) return;
  const wait = core.reset * 1000 - Date.now();
  const reset = new Date(core.reset * 1000).toISOString();
  if (wait <= RESET_WAIT_MS) {
    console.error(`${TOOL}: ${core.remaining}/${core.limit} of the GitHub core rate limit remains; waiting for its reset at ${reset}`);
    sleep(wait + 1000);
    return;
  }
  throw new Refusal(
    `only ${core.remaining}/${core.limit} of the GitHub core rate limit remains (under 40%); no fetch made`,
    `rerun after its reset at ${reset}, or read runs already in the cache`,
  );
}

function fetched(path, fetch) {
  if (existsSync(path)) return readFileSync(path, "utf8");
  guardQuota();
  const body = fetch();
  writeFileSync(path, body);
  return body;
}

function parseJson(text, path, what) {
  try {
    return JSON.parse(text);
  } catch (error) {
    throw new Refusal(`the ${what} at ${path} is not JSON (${error.message})`, `delete ${path} and rerun to fetch it again`);
  }
}
const readCachedJson = (path, what) => parseJson(readFileSync(path, "utf8"), path, `cached ${what}`);

// A span's timestamps are GitHub's, and it never ends before it starts.
const spanOk = (s) => ["started_at", "completed_at"].every((k) => s[k] == null || validTimestamp(s[k])) && !(s.started_at && s.completed_at && Date.parse(s.completed_at) < Date.parse(s.started_at));
const stepOk = (s) => s && typeof s.name === "string" && spanOk(s);
const labelsOk = (j) => j.labels === undefined || (Array.isArray(j.labels) && j.labels.every((l) => typeof l === "string"));

/** The run's metadata and the jobs named `names` (by default its lanes), validated with gate-timing's read boundary. */
function readRun(runId, dir, names = LANES) {
  const runPath = join(dir, "run.json");
  let run;
  if (existsSync(runPath)) run = readCachedJson(runPath, "run");
  else {
    guardQuota();
    run = command("gh", ["api", "--method", "GET", `repos/${REPOSITORY}/actions/runs/${runId}`]);
  }
  try {
    validateRun(run);
  } catch (error) {
    throw new Refusal(`run ${runId}'s metadata is not a workflow run: ${error.message}`, `delete ${runPath} if it is cached, then rerun`);
  }
  if (run.id !== Number(runId)) throw new Refusal(`GitHub answered run ${run.id} for run ${runId}`, `delete ${runPath} and rerun`);
  if (run.path.split("@")[0] !== ".github/workflows/ci.yml") throw new Refusal(`run ${runId} is a run of ${run.path}, not of .github/workflows/ci.yml`, "pass a ci.yml run id");
  if (run.status !== "completed") throw new Refusal(`run ${runId} is ${run.status}`, "read it once it completes; a new push cancels a run in progress");
  if (!existsSync(runPath)) writeFileSync(runPath, JSON.stringify(run, null, 2));
  const jobsPath = join(dir, "jobs.json");
  const jobs = parseJson(fetched(jobsPath, () => {
    const all = [];
    for (let page = 1; ; page++) {
      const answer = command("gh", ["api", "--method", "GET", `repos/${REPOSITORY}/actions/runs/${runId}/jobs?filter=latest&per_page=100&page=${page}`]);
      if (!Array.isArray(answer?.jobs)) throw new Refusal(`run ${runId}'s jobs answer holds no jobs`, "rerun; if it repeats, read the run in the GitHub UI");
      all.push(...answer.jobs);
      if (answer.jobs.length < 100) break;
    }
    return JSON.stringify({ jobs: all }, null, 2);
  }), jobsPath, "jobs answer").jobs;
  if (!Array.isArray(jobs)) throw new Refusal(`run ${runId}'s jobs answer at ${jobsPath} holds no jobs`, `delete ${jobsPath} and rerun`);
  // A job a pair names is one job of this run: refused by name before the answer is read whole.
  if (names !== LANES) {
    for (const name of names) {
      const found = jobs.filter((j) => j?.name === name);
      if (found.length === 0) {
        const held = [...new Set(jobs.map((j) => j?.name))].sort().join(", ");
        throw new Refusal(`run ${runId} has no job named '${name}' (its jobs: ${held})`, "name a job of that run in --job-pair, as its jobs list spells it");
      }
      if (found.length > 1) throw new Refusal(`run ${runId} has ${found.length} jobs named '${name}'`, "a pair compares two single jobs; name jobs the run holds once");
      if (found[0].run_id !== run.id) throw new Refusal(`job '${name}' (${found[0].id}) belongs to run ${found[0].run_id}, not run ${runId}`, `delete ${jobsPath} and rerun to fetch run ${runId}'s own jobs`);
    }
  }
  // A rerun of some jobs leaves the others on their earlier attempt: validate each attempt's jobs as that attempt.
  try {
    const attempts = new Set(jobs.map((j) => j?.run_attempt));
    for (const attempt of attempts) if (!(attempt <= run.run_attempt)) throw new Error(`a job of attempt ${attempt} in a run of ${run.run_attempt}`);
    for (const attempt of attempts) validateAttempt({ run: { ...run, run_attempt: attempt }, jobs: jobs.filter((j) => j?.run_attempt === attempt) });
    for (const job of jobs) if (!spanOk(job) || !Array.isArray(job.steps) || !job.steps.every(stepOk) || !labelsOk(job)) throw new Error(`job ${job.id} has a span, steps or labels that are not GitHub's`);
  } catch (error) {
    throw new Refusal(`run ${runId}'s jobs are not GitHub jobs of that run: ${error.message}`, `delete ${jobsPath} and rerun`);
  }
  return { run, jobs: names.flatMap((name) => jobs.filter((j) => j.name === name)) };
}

/** The run's artifacts by name, as GitHub lists them. */
function readArtifacts(runId, dir) {
  const path = join(dir, "artifacts.json");
  // Every page, cached whole only once read whole: GitHub states the total on each page.
  const answer = parseJson(fetched(path, () => {
    const all = [];
    for (let page = 1; ; page++) {
      const one = command("gh", ["api", "--method", "GET", `repos/${REPOSITORY}/actions/runs/${runId}/artifacts?per_page=100&page=${page}`]);
      if (!Array.isArray(one?.artifacts)) return JSON.stringify(one);
      all.push(...one.artifacts);
      if (one.artifacts.length < 100) return JSON.stringify({ total_count: one.total_count, artifacts: all });
    }
  }), path, "artifact list");
  const list = answer?.artifacts;
  if (!Array.isArray(list) || !list.every((a) => Number.isSafeInteger(a?.id) && typeof a.name === "string" && typeof a.expired === "boolean")) {
    throw new Refusal(`run ${runId}'s artifact list is not GitHub's`, `delete ${path} and rerun`);
  }
  if (answer.total_count !== list.length) {
    throw new Refusal(`run ${runId}'s artifact list holds ${list.length} of the ${answer.total_count} artifacts GitHub counts`, `delete ${path} and rerun to read it whole`);
  }
  return new Map(list.map((a) => [a.name, a]));
}

/** One artifact's files, downloaded whole beside the cache and moved in, so a failed download retries. */
function downloadArtifact(runId, name, dir) {
  const target = join(dir, "artifacts", name);
  if (existsSync(target)) return target;
  const partial = `${target}.partial`;
  rmSync(partial, { recursive: true, force: true });
  mkdirSync(partial, { recursive: true });
  guardQuota();
  readText("gh", ["run", "download", String(runId), "--repo", REPOSITORY, "--name", name, "--dir", partial]);
  renameSync(partial, target);
  return target;
}

const jobSeconds = (a, b) => (a && b ? (Date.parse(b) - Date.parse(a)) / 1000 : null);
const osOf = (job) => {
  const label = [...(job.labels ?? []), job.name].join(" ");
  return /windows/i.test(label) ? "windows" : /macos/i.test(label) ? "macos" : "linux";
};

/** A log's gate lines, or a refusal naming the log a line in it does not read as. */
function tasksOf(text, path) {
  try {
    return gateTasks(text);
  } catch (error) {
    throw new Refusal(`${path} is not a log this reader knows: ${error.message}`, "read it by hand, or report the line if Nx or the gate changed what it prints");
  }
}

/** Every gate-*.log under a directory, in name order. */
function gateLogs(dir) {
  return readdirSync(dir, { recursive: true })
    .map(String)
    .filter((f) => /(^|[\\/])gate-\d+\.log$/.test(f))
    .sort()
    .map((f) => join(dir, f));
}

/** The cases and reconciliation of a set of gate logs, merged into one lane's rows. */
function laneCases(logs) {
  const cases = new Map();
  const missing = [];
  for (const path of logs) {
    const text = readFileSync(path, "utf8");
    const tasks = tasksOf(text, path);
    if (tasks.length === 0) {
      missing.push(`${basename(path)}: no gate: task lines, so its per-case seconds are unattributed (the gate did not finish)`);
      continue;
    }
    let parsed;
    try {
      parsed = parseGateLog(text, tasks.map((t) => t.target));
    } catch (error) {
      throw new Refusal(`${path} is not a log this reader knows: ${error.message}`, "read it by hand, or report the line if a runner changed what it prints");
    }
    missing.push(...reconcile(parsed));
    for (const c of parsed.cases) {
      const key = `${c.target}\u0000${c.case}`;
      const row = cases.get(key);
      if (row) row.seconds = sum(row.seconds, c.seconds);
      else cases.set(key, { target: c.target, case: c.case, seconds: c.seconds });
    }
  }
  return { cases: [...cases.values()], missing };
}

const bySeconds = (a, b) => (b.seconds ?? -1) - (a.seconds ?? -1);
const round = (n) => Math.round(n * 1000) / 1000;

function runLane(runId, job, dir, artifacts, keepsCases = TEST_LANES.has(job.name)) {
  const steps = job.steps.map((s) => ({ name: s.name, seconds: jobSeconds(s.started_at, s.completed_at) }));
  const ran = job.steps.some((s) => s.started_at);
  const logPath = join(dir, `job-${job.id}.log`);
  const log = ran ? fetched(logPath, () => readText("gh", ["api", "--allow-escape-sequences", `repos/${REPOSITORY}/actions/jobs/${job.id}/logs`])) : "";
  const targets = mergeTargets(tasksOf(log, logPath)).sort(bySeconds);
  const missing = [];
  let cases = [];
  if (keepsCases) {
    const name = `test-timings-${job.name}`;
    const artifact = artifacts.get(name);
    if (!artifact) missing.push(`per-case seconds: run ${runId} kept no ${name} artifact`);
    else if (artifact.expired && !existsSync(join(dir, "artifacts", name))) missing.push(`per-case seconds: run ${runId}'s ${name} artifact has expired`);
    else {
      const logs = gateLogs(downloadArtifact(runId, name, dir));
      if (logs.length === 0) missing.push(`per-case seconds: run ${runId}'s ${name} artifact holds no gate-<pid>.log`);
      const read = laneCases(logs);
      cases = read.cases;
      missing.push(...read.missing);
    }
  }
  return { job: job.name, os: osOf(job), seconds: jobSeconds(job.started_at, job.completed_at), steps, targets, cases: cases.sort(bySeconds), missing };
}

export function readRunReport(runId, cacheRoot, pairs) {
  const dir = join(cacheRoot, String(runId));
  mkdirSync(dir, { recursive: true });
  const names = pairs ? [...new Set(pairs.flatMap((p) => [p.baseline, p.change]))] : LANES;
  const { run, jobs } = readRun(runId, dir, names);
  // A paired job's cases are read wherever it kept them: a controlled job is no ci.yml lane.
  const keepsCases = (job) => Boolean(pairs) || TEST_LANES.has(job.name);
  const artifacts = jobs.some(keepsCases) ? readArtifacts(runId, dir) : new Map();
  const lanes = jobs.map((job) => runLane(runId, job, dir, artifacts, keepsCases(job)));
  const report = { schema_version: SCHEMA_VERSION, source: { kind: "run", run_id: run.id, head_sha: run.head_sha }, lanes };
  if (!pairs) return report;
  // Each change job, its baseline job's figures on its own rows.
  const byName = new Map(lanes.map((l) => [l.job, l]));
  report.job_pairs = pairs.map((p) => ({ baseline: p.baseline, change: p.change }));
  report.lanes = pairs.map((p) => {
    const lane = structuredClone(byName.get(p.change));
    const base = byName.get(p.baseline);
    lane.baseline_job = p.baseline;
    if (lane.seconds !== null && base.seconds !== null) Object.assign(lane, { baseline_seconds: base.seconds, delta: round(lane.seconds - base.seconds) });
    for (const step of lane.steps) {
      const b = base.steps.find((x) => x.name === step.name);
      if (!b) lane.missing.push(`baseline: job ${p.baseline} has no step ${step.name}`);
      else if (step.seconds !== null && b.seconds !== null) Object.assign(step, { baseline_seconds: b.seconds, delta: round(step.seconds - b.seconds) });
    }
    compareRows(lane, base, `job ${p.baseline}`);
    return lane;
  });
  return report;
}

/** `lane`'s targets and cases with `base`'s figures beside them; `label` names the baseline in what is missing. */
function compareRows(lane, base, label) {
  for (const t of lane.targets) {
    const b = base.targets.find((x) => x.target === t.target);
    if (!b) lane.missing.push(`baseline: ${label} has no ${t.target} in ${lane.job}`);
    else Object.assign(t, { baseline_seconds: b.seconds, delta: round(t.seconds - b.seconds) });
  }
  if (lane.cases.length > 0 && base.cases.length === 0) {
    lane.missing.push(`baseline: ${label} recorded no per-case seconds in ${lane.job}`);
    return;
  }
  const baseCases = new Map(base.cases.map((c) => [`${c.target}\u0000${c.case}`, c]));
  for (const c of lane.cases) {
    const b = baseCases.get(`${c.target}\u0000${c.case}`);
    if (!b) lane.missing.push(`baseline: ${label} has no case ${c.case} of ${c.target} in ${lane.job}`);
    else Object.assign(c, { baseline_seconds: b.seconds, delta: round(c.seconds - b.seconds) });
  }
}

/** Each lane's baseline figures on its own rows, matched by job, target and case. */
export function applyBaseline(report, baseline) {
  report.baseline_run_id = baseline.source.run_id;
  const id = baseline.source.run_id;
  for (const lane of report.lanes) {
    const base = baseline.lanes.find((l) => l.job === lane.job);
    if (!base) lane.missing.push(`baseline: run ${id} has no ${lane.job} lane`);
    else compareRows(lane, base, `run ${id}`);
  }
  return report;
}

/** Wall seconds of one gate run, from the Nx profile it leaves beside its log. */
function profileSeconds(log) {
  const path = log.replace(/\.log$/, ".profile.json");
  if (!existsSync(path)) return null;
  const events = parseJson(readFileSync(path, "utf8"), path, "Nx profile");
  if (!Array.isArray(events)) throw new Refusal(`${path} is not an Nx profile (a list of trace events)`, "rerun the gate to write a fresh profile, or delete it to read the log alone");
  const tasks = events.filter((e) => e?.ph === "X");
  if (!tasks.every((e) => Number.isFinite(e.ts) && Number.isFinite(e.dur) && e.dur >= 0)) {
    throw new Refusal(`${path} holds a task event without a start and a non-negative duration`, "rerun the gate to write a fresh profile, or delete it to read the log alone");
  }
  if (tasks.length === 0) return null;
  return round((Math.max(...tasks.map((e) => e.ts + e.dur)) - Math.min(...tasks.map((e) => e.ts))) / 1e6);
}

export function readLocalReport(logs) {
  if (logs.length === 0) {
    const dir = join(ROOT, ".nx", "logs");
    const newest = (existsSync(dir) ? readdirSync(dir) : [])
      .filter((f) => /^gate-\d+\.log$/.test(f))
      .map((f) => join(dir, f))
      .sort((a, b) => statSync(b).mtimeMs - statSync(a).mtimeMs)[0];
    if (!newest) throw new Refusal(`no gate log in ${dir}`, "run a gate recipe (just test, just check) first, or name the gate logs to read");
    logs = [newest];
  }
  for (const log of logs) if (!existsSync(log) || !statSync(log).isFile()) throw new Refusal(`no gate log at ${log}`, "name a .nx/logs/gate-<pid>.log file", 2);
  const steps = logs.map((log) => ({ name: basename(log, ".log"), seconds: profileSeconds(log) }));
  const read = laneCases(logs);
  const targets = mergeTargets(logs.flatMap((log) => tasksOf(readFileSync(log, "utf8"), log))).sort(bySeconds);
  const head = spawnSync("git", ["rev-parse", "HEAD"], { cwd: ROOT, encoding: "utf8" });
  const platform = { win32: "windows", darwin: "macos" }[process.platform] ?? "linux";
  const total = steps.every((s) => s.seconds !== null) ? round(steps.reduce((sum, s) => sum + s.seconds, 0)) : null;
  return {
    schema_version: SCHEMA_VERSION,
    source: { kind: "local", run_id: null, head_sha: head.status === 0 ? head.stdout.trim() : null },
    lanes: [{ job: "local", os: platform, seconds: total, steps, targets, cases: read.cases.sort(bySeconds), missing: read.missing }],
  };
}

const cell = (v) => String(v).replaceAll("|", "\\|").replaceAll("\n", " ");
const secs = (v) => (v === null || v === undefined ? "" : `${v.toFixed(1)}s`);
const signed = (v) => `${v >= 0 ? "+" : ""}${v.toFixed(1)}s`;

/** The same data as tables: lanes side by side, slowest first. */
export function markdown(report) {
  const lanes = report.lanes;
  const head = (first) => [`| ${first.join(" | ")} | ${lanes.map((l) => cell(l.job)).join(" | ")} |`, `|${" --- |".repeat(first.length + lanes.length)}`];
  const rows = (keyOf, rowsOf, first, render) => {
    const keys = new Map();
    for (const lane of lanes) for (const row of rowsOf(lane)) {
      const key = keyOf(row);
      const seen = keys.get(key);
      keys.set(key, { max: Math.max(seen?.max ?? -1, row.seconds ?? -1), row: seen?.row ?? row });
    }
    const ordered = [...keys.entries()].sort((a, b) => b[1].max - a[1].max);
    return [...head(first), ...ordered.map(([key, { row }]) => `| ${first.map((f) => cell(row[f])).join(" | ")} | ${lanes.map((lane) => {
      const r = rowsOf(lane).filter((x) => keyOf(x) === key);
      return r.length ? r.map(render).join("; ") : "";
    }).join(" | ")} |`)];
  };
  const withDelta = (r) => `${secs(r.seconds)}${r.cached ? " (cached)" : ""}${r.delta === undefined ? "" : ` (${signed(r.delta)} vs ${secs(r.baseline_seconds)})`}`;
  const { kind, run_id, head_sha } = report.source;
  const pairs = report.job_pairs ? `, job pairs ${report.job_pairs.map((p) => `${p.baseline} -> ${p.change}`).join(", ")}` : "";
  const out = [
    `# ci-profile: ${kind === "run" ? `run ${run_id}` : "local gate run"}${head_sha ? ` at ${head_sha.slice(0, 12)}` : ""}${report.baseline_run_id ? `, against baseline run ${report.baseline_run_id}` : ""}${cell(pairs)}`,
    "",
    "## Lanes",
    "",
    ...head(["lane"]),
    `| os | ${lanes.map((l) => l.os).join(" | ")} |`,
    `| seconds | ${lanes.map((l) => withDelta(l)).join(" | ")} |`,
    `| targets | ${lanes.map((l) => l.targets.length).join(" | ")} |`,
    `| cases | ${lanes.map((l) => l.cases.length).join(" | ")} |`,
    "",
    "## Steps",
    "",
    ...rows((r) => r.name, (l) => l.steps, ["name"], withDelta),
    "",
    "## Targets",
    "",
    ...rows((r) => r.target, (l) => l.targets, ["target"], withDelta),
    "",
    "## Cases",
    "",
    ...rows((r) => `${r.target}\u0000${r.case}`, (l) => l.cases, ["target", "case"], withDelta),
    "",
    "## Missing",
    "",
    ...lanes.flatMap((l) => [`### ${l.job}`, "", ...(l.missing.length ? l.missing.map((m) => `- ${cell(m)}`) : ["(nothing)"]), ""]),
  ];
  return `${out.join("\n").trimEnd()}\n`;
}

/** `<baseline-job>:<change-job>`: two different job names, neither holding the `:` that parts them. */
function jobPair(value) {
  const parts = value.split(":");
  if (parts.length !== 2 || parts.some((part) => part.trim() === "" || part !== part.trim())) {
    throw new Refusal(`--job-pair takes <baseline-job>:<change-job>, two job names, not '${value}'`, USAGE, 2);
  }
  if (parts[0] === parts[1]) throw new Refusal(`--job-pair names '${parts[0]}' as both its baseline and its change job`, USAGE, 2);
  return { baseline: parts[0], change: parts[1] };
}

const isRunId = (value) => /^[1-9]\d*$/.test(value) && Number.isSafeInteger(Number(value));

export function parseArgs(argv) {
  const verb = argv[0];
  if (verb === "-h" || verb === "--help") return { help: true };
  if (verb !== "run" && verb !== "local") throw new Refusal(`expected run or local, not '${verb ?? ""}'`, USAGE, 2);
  const options = { verb, format: "json", positional: [], cacheDir: join(process.env.XDG_CACHE_HOME || join(homedir(), ".cache"), "crozier", "ci-profile") };
  const takes = verb === "run" ? ["--baseline", "--job-pair", "--cache-dir", "--format"] : ["--format"];
  // The flags that may be given more than once, each time adding to a list.
  const repeatable = new Set(["--job-pair"]);
  const seen = new Set();
  for (let i = 1; i < argv.length; i++) {
    const arg = argv[i];
    if (!arg.startsWith("--")) {
      options.positional.push(arg);
      continue;
    }
    if (!takes.includes(arg) || (seen.has(arg) && !repeatable.has(arg))) throw new Refusal(`${verb} does not take '${arg}'${seen.has(arg) ? " twice" : ""}`, USAGE, 2);
    seen.add(arg);
    const value = argv[++i];
    if (value === undefined || value.startsWith("--")) throw new Refusal(`${arg} takes a value`, USAGE, 2);
    if (arg === "--format") options.format = value;
    else if (arg === "--cache-dir") options.cacheDir = resolve(value);
    else if (arg === "--job-pair") (options.jobPairs ??= []).push(jobPair(value));
    else options.baseline = value;
  }
  if (!["json", "markdown"].includes(options.format)) throw new Refusal(`--format takes json or markdown, not '${options.format}'`, USAGE, 2);
  if (verb === "run") {
    if (options.positional.length !== 1 || !isRunId(options.positional[0])) throw new Refusal("run takes one run id (a positive integer)", USAGE, 2);
    if (options.baseline !== undefined && !isRunId(options.baseline)) throw new Refusal("--baseline takes a run id (a positive integer)", USAGE, 2);
    if (options.baseline !== undefined && options.jobPairs) throw new Refusal("--baseline compares two runs and --job-pair two jobs of one run; pass one", USAGE, 2);
    const changes = (options.jobPairs ?? []).map((p) => p.change);
    const twice = changes.find((name, i) => changes.indexOf(name) !== i);
    if (twice !== undefined) throw new Refusal(`--job-pair names '${twice}' as the change job of two pairs`, USAGE, 2);
  }
  return options;
}

export function main(argv = process.argv.slice(2)) {
  try {
    const options = parseArgs(argv);
    if (options.help) {
      console.log(USAGE);
      return 0;
    }
    let report;
    if (options.verb === "run") {
      report = readRunReport(options.positional[0], options.cacheDir, options.jobPairs);
      if (options.baseline) applyBaseline(report, readRunReport(options.baseline, options.cacheDir));
    } else report = readLocalReport(options.positional);
    process.stdout.write(options.format === "markdown" ? markdown(report) : `${JSON.stringify(report, null, 2)}\n`);
    return 0;
  } catch (error) {
    console.error(`${TOOL}: ${error.message}`);
    console.error(`${TOOL}: ${error instanceof Refusal ? error.action : "check `gh auth status` and the run id, then rerun"}`);
    return error instanceof Refusal ? error.code : 1;
  }
}

if (process.argv[1] && existsSync(process.argv[1]) && realpathSync(process.argv[1]) === fileURLToPath(import.meta.url)) process.exitCode = main();
