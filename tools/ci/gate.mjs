#!/usr/bin/env node
// The gate: one recipe (`just check`), two tiers, chosen by a flag.
//
//   node tools/ci/gate.mjs [--sweep] [--every-project] [--include-promoted] [--platform=host|linux|macos|windows]
//     [--projects=p,q] [--exclude=p,q] [--dispatch-first=p,q] -- nx run-many --targets=a,b
//
// The recipe names the Nx command it runs (`just check`, `just test` and `just
// lint` differ only in their target list); this driver validates the base,
// selects the projects for the tier, and runs that command over them.
//
// The affected tier (the default) runs the gate targets of every project a
// change can reach, keyed off an explicitly derived base:
//   * `NX_BASE`, when set — a plain ref name or a commit SHA, validated here at
//     the boundary because it reaches git as an argument; anything else, or a
//     ref that names no commit in this checkout, fails closed naming it;
//   * otherwise the merge base of HEAD with `origin/main`.
// The selection compares that base with the working tree, so uncommitted work
// is included. Projects tagged `tier:promoted` (the suites that leave the
// affected tier because of what they touch) run only when `--projects` names
// them, which is how CI's test lanes run each one under its own toolchain and
// credential policy, or when `--include-promoted` asks for all of them, which is how
// the lint lane reads every affected project once.
//
// `--platform` holds the selection to what a platform owes: a project carrying
// `platform:<name>` tags runs only on those platforms, so which platform proves what
// is the project's own declaration, never a list here or in a workflow.
//
// The broader tier (`--sweep`) runs the same targets over every project,
// promoted ones included, with the cache skipped: it exists to catch what
// affected detection or a stale cache could miss.
//
// `--dispatch-first` changes how the selected tasks are scheduled, never which run:
// the gate reads the task graph Nx would run and starts each task itself, as its
// own `nx run-many --excludeTaskDependencies`, once its dependencies have passed,
// in as many slots as Nx would use (NX_PARALLEL, else Nx's default of 3). The
// named projects' tasks start first, then every task Nx marks `parallelism: false`,
// then the rest in the graph's order. A `parallelism: false` task is held apart
// from the others like it only: Nx would run it alone and start nothing beside
// it, which on the Windows lane left one task running alone for 41% of the step
// (run 45840622476). What holds those tasks apart is a shared build directory and
// instrumented-measurement lock (tools/surface-reach/AGENTS.md), which only they
// take; a step holding a task that must run truly alone (the corpus proofs) does not pass it.
// Named projects the graph lacks are passed over.
//
// `--every-project` selects like the broader tier but keeps the cache, promoted
// projects still needing `--projects` or `--include-promoted`: main's cache writer
// (ci-caches.yml) replays what an earlier push proved and adds what this one changed.
//
// Exit status: 0 when every selected target passed (or none was selected); 2
// for an invocation it does not take — an unknown flag, a list that is not
// project names, a project or tag the graph lacks, an NX_BASE that is not a ref
// name or SHA; 1 for everything else — a failed target, a base that names no
// commit here, a missing or failing Nx.
//
// Quiet on success: the tier and the selected projects (and any promoted ones
// left to their own legs), each task's existing duration/status, then one
// completion line. Nx's own output goes to a
// log that is printed in full when a target fails.
import { taskTimings } from "./gate-timing.mjs";
import { serveResults } from "./result-cache.mjs";
import { execFileSync, spawn, spawnSync } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..", "..");
const TOOL = "gate";
const PROMOTED_TAG = "tier:promoted";
const DEFAULT_BASE_REF = "origin/main";
const NX_PANIC = "Panic in async function";

function die(message, action, code = 1) {
  console.error(`${TOOL}: ${message}`);
  if (action) console.error(`${TOOL}: ${action}`);
  process.exit(code);
}

const USAGE = `usage: just check|test|lint [--sweep] [--projects=p,q] [--exclude=p,q]
  (default)    affected tier: the projects a change since the base can reach;
               the base is NX_BASE (a ref name or commit SHA) or the merge base
               of HEAD with ${DEFAULT_BASE_REF}
  --sweep      broader tier: every project, promoted tiers included, uncached
  --every-project  every project, through the cache; no base is compared against
  --plan       print the selection and the Nx command, and run nothing
  --include-promoted  promoted tiers too, when the change reaches them
  --platform   only what this platform owes (host, linux, macos or windows),
               by each project's platform:<name> tags
  --projects   only these projects (promoted ones run only when named)
  --exclude    never these projects
  --dispatch-first  start each task from the gate, these projects' first, and
               hold parallelism: false tasks apart only from each other
  Each list takes project names and tag:<tag> patterns.`;

// A project or target name, or `tag:<tag>` for every project carrying it:
// what project.json allows, and nothing a shell or an Nx pattern would read as
// syntax.
const PROJECT = String.raw`[a-z0-9][a-z0-9-]*`;
const LIST_ITEM = String.raw`(?:tag:[a-z0-9][a-z0-9:-]*|${PROJECT})`;
const NAME_LIST = new RegExp(`^${LIST_ITEM}(,${LIST_ITEM})*$`);
const PROJECT_NAME = new RegExp(`^${PROJECT}$`);

// The one command a recipe may hand over: `nx run-many --targets=<names>`.
const COMMAND = /^--targets=(.+)$/;
const PLATFORMS = new Map([["linux", "linux"], ["darwin", "macos"], ["win32", "windows"]]);
const PLATFORM_TAG = "platform:";

function parseArgs(argv) {
  const options = { sweep: false, everyProject: false, plan: false, includePromoted: false, platform: undefined, targets: undefined, projects: undefined, exclude: [], dispatchFirst: undefined };
  const split = argv.indexOf("--");
  const command = split < 0 ? [] : argv.slice(split + 1);
  const targets = command.length === 3 && command[0] === "nx" && command[1] === "run-many" && COMMAND.exec(command[2]);
  if (!targets || !NAME_LIST.test(targets[1]) || targets[1].includes("tag:")) {
    die("the recipe must end its arguments with `-- nx run-many --targets=a,b`", USAGE, 2);
  }
  options.targets = targets[1].split(",");
  argv = argv.slice(0, split);
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    const [flag, inline] = arg.includes("=") ? [arg.slice(0, arg.indexOf("=")), arg.slice(arg.indexOf("=") + 1)] : [arg, undefined];
    const value = () => {
      const v = inline ?? argv[++i];
      if (v === undefined || !NAME_LIST.test(v)) {
        die(`${flag} takes a comma-separated list of project or target names, not '${v ?? ""}'`, USAGE, 2);
      }
      return v.split(",");
    };
    if ((flag === "--sweep" || flag === "--every-project" || flag === "--plan" || flag === "--include-promoted") && inline !== undefined) {
      die(`${flag} takes no value, not '${inline}'`, USAGE, 2);
    }
    switch (flag) {
      case "--sweep":
        options.sweep = true;
        break;
      case "--every-project":
        options.everyProject = true;
        break;
      case "--plan":
        options.plan = true;
        break;
      case "--include-promoted":
        options.includePromoted = true;
        break;
      case "--platform": {
        const named = inline ?? argv[++i];
        const platform = named === "host" ? PLATFORMS.get(process.platform) : named;
        if (![...PLATFORMS.values()].includes(platform)) {
          die(`--platform takes host, linux, macos or windows, not '${named ?? ""}'`, USAGE, 2);
        }
        options.platform = platform;
        break;
      }
      case "--projects":
        options.projects = value();
        break;
      case "--exclude":
        options.exclude = value();
        break;
      case "--dispatch-first":
        options.dispatchFirst = value();
        if (options.dispatchFirst.some((name) => name.startsWith("tag:"))) die("--dispatch-first takes project names, not tag:<tag> patterns", USAGE, 2);
        break;
      case "-h":
      case "--help":
        console.log(USAGE);
        process.exit(0);
        break;
      default:
        die(`unknown argument '${arg}'`, USAGE, 2);
    }
  }
  if (options.sweep && options.everyProject) die("--sweep skips the cache and --every-project keeps it; pass one", USAGE, 2);
  return options;
}

function git(args) {
  const result = spawnSync("git", args, { cwd: ROOT, encoding: "utf8" });
  return { ok: result.status === 0, out: (result.stdout ?? "").trim(), err: (result.stderr ?? "").trim() };
}

// A plain ref name — what `git check-ref-format --allow-onelevel` accepts, held
// to a character set with no shell, glob or revision syntax in it — or a SHA.
const SHA = /^[0-9a-f]{7,64}$/;
const REF_NAME = /^[A-Za-z0-9][A-Za-z0-9._/-]*$/;

/** The commit the affected tier compares against, and how it was chosen. */
export function resolveBase(env = process.env) {
  const raw = env.NX_BASE;
  if (raw !== undefined && raw !== "") {
    const plain = SHA.test(raw) || (REF_NAME.test(raw) && !raw.includes("..") && git(["check-ref-format", "--allow-onelevel", raw]).ok);
    if (!plain) {
      die(
        `NX_BASE '${raw}' is neither a plain ref name nor a commit SHA; no target ran`,
        "set NX_BASE to a branch, tag or commit SHA (e.g. NX_BASE=origin/main), or unset it to use the merge base with origin/main",
        2,
      );
    }
    const commit = git(["rev-parse", "--verify", "--quiet", "--end-of-options", `${raw}^{commit}`]);
    if (!commit.ok || !SHA.test(commit.out)) {
      die(
        `NX_BASE '${raw}' does not name a commit in this checkout; no target ran`,
        "fetch it first (e.g. git fetch origin main), or unset NX_BASE to use the merge base with origin/main",
      );
    }
    return { sha: commit.out, how: `NX_BASE=${raw}` };
  }
  const base = git(["merge-base", DEFAULT_BASE_REF, "HEAD"]);
  if (!base.ok || !SHA.test(base.out)) {
    die(
      `no merge base between HEAD and ${DEFAULT_BASE_REF}${base.err ? ` (${base.err})` : ""}; no target ran`,
      `run 'git fetch origin main', set NX_BASE to the commit to compare against, or run the broader tier with 'just check --sweep'`,
    );
  }
  return { sha: base.out, how: `merge base with ${DEFAULT_BASE_REF}` };
}

function nxBin() {
  for (const candidate of ["nx", "nx.exe", "nx.cmd"]) {
    const path = join(ROOT, "node_modules", ".bin", candidate);
    if (existsSync(path)) return path;
  }
  return die("Nx is not installed (no node_modules/.bin/nx)", "run 'just bootstrap', which installs the pinned Nx from bun.lock");
}

// Nx reads NX_BASE / NX_HEAD from its environment on its own, and hands them to a
// shell: the gate passes the base it validated explicitly instead, so Nx never
// sees the raw value. Nx's built-in plugins load in its own process, not in
// workers: a gate nested in a busy Windows runner's tasks saw a worker miss Nx's
// fixed 10-second load deadline (scripts/check-project-boundaries.mjs has the
// same cause). nx.json adds no plugin.
const NX_ENV = { ...process.env, NX_DAEMON: process.env.NX_DAEMON ?? "false", NX_ISOLATE_PLUGINS: process.env.NX_ISOLATE_PLUGINS ?? "false", NX_NO_CLOUD: "true", NX_TUI: "false" };
delete NX_ENV.NX_BASE;
delete NX_ENV.NX_HEAD;
// Every pytest a target runs prints each case's setup, call and teardown seconds, all of
// them, so the log keeps where test time went (tools/ci-profile reads it); options the
// caller already set stay ahead of these.
NX_ENV.PYTEST_ADDOPTS = [process.env.PYTEST_ADDOPTS, "--durations=0 --durations-min=0"].filter(Boolean).join(" ");

function nx(args) {
  try {
    return execFileSync(nxBin(), args, { cwd: ROOT, env: NX_ENV, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"], maxBuffer: 64 * 1024 * 1024, shell: process.platform === "win32" });
  } catch (error) {
    return die(`'nx ${args.join(" ")}' failed: ${String(error.stderr || error.stdout || error.message).trim()}`, "fix the project.json or nx.json it names, then rerun");
  }
}

function nxJson(args) {
  const out = nx(args);
  try {
    return JSON.parse(out);
  } catch {
    return die(`'nx ${args.join(" ")}' printed no JSON: ${out.trim()}`, "run it by hand (just nx ...) to see why");
  }
}

/** Every project's tags, as Nx computes the graph for this checkout. */
function projectTags() {
  const scratch = mkdtempSync(join(tmpdir(), "crozier-gate-"));
  try {
    const file = join(scratch, "graph.json");
    nx(["graph", `--file=${file}`]);
    let nodes;
    try {
      nodes = JSON.parse(readFileSync(file, "utf8"))?.graph?.nodes;
    } catch (error) {
      die(`'nx graph' wrote no readable graph: ${error.message}`, "run 'just nx graph --file=graph.json' by hand to see why");
    }
    // Every node carries its tags, an empty list when it has none; one without them is no project.
    const tagsOf = (node) => node?.data?.tags;
    if (
      nodes === null || typeof nodes !== "object" || Array.isArray(nodes) ||
      !Object.values(nodes).every((node) => Array.isArray(tagsOf(node)) && tagsOf(node).every((tag) => typeof tag === "string"))
    ) {
      die("'nx graph' wrote a graph whose nodes are not projects with string tags", "run 'just bootstrap' to reinstall the pinned Nx, then rerun");
    }
    // A project name reaches Nx's command line, through a shell on Windows: it is held to the names --projects takes.
    const unnamed = Object.keys(nodes).filter((name) => !PROJECT_NAME.test(name));
    if (unnamed.length > 0) {
      die(`'nx graph' names project(s) ${JSON.stringify(unnamed)}, which are not project names (lower-case letters, digits and '-')`,
        "rename the project in its project.json, then rerun");
    }
    return Object.fromEntries(Object.entries(nodes).map(([name, node]) => [name, tagsOf(node)]));
  } finally {
    rmSync(scratch, { recursive: true, force: true });
  }
}

// Every cargo a target runs auto-installs the toolchain rust-toolchain.toml pins
// when it is missing, into the one rustup home they share; two targets doing so
// at once (crozier:build and live-e2e's release build, on a runner that never
// bootstrapped) break each other's install. So the gate installs it once, before
// any target starts, and offline when it is already there. Without rustup no
// cargo installs anything, so there is nothing to do.
function onPath(name) {
  const names = process.platform === "win32" ? [`${name}.exe`, `${name}.cmd`] : [name];
  return (process.env.PATH ?? "").split(process.platform === "win32" ? ";" : ":").some((dir) => dir && names.some((n) => existsSync(join(dir, n))));
}

function ensureRustToolchain() {
  if (!existsSync(join(ROOT, "rust-toolchain.toml")) || !onPath("rustup")) return "";
  const args = ["toolchain", "install", "--no-self-update"];
  const run = spawnSync("rustup", args, { cwd: ROOT, encoding: "utf8", shell: process.platform === "win32" });
  const output = `$ rustup ${args.join(" ")}\n${run.stdout ?? ""}${run.stderr ?? ""}${run.error ? `${run.error.message}\n` : ""}`;
  if (run.status !== 0) {
    process.stderr.write(output);
    die(
      "could not install the Rust toolchain rust-toolchain.toml pins (rustup's output above); no target ran",
      "check that static.rust-lang.org is reachable and rustup is 1.28 or later ('rustup self update'), then rerun",
    );
  }
  return output;
}

/** What a child printed and how it ended, with this process's event loop still running. */
function runCaptured(command, args, options) {
  return new Promise((done) => {
    const child = spawn(command, args, { ...options, stdio: ["ignore", "pipe", "pipe"] });
    const out = [];
    const err = [];
    child.stdout.on("data", (chunk) => out.push(chunk));
    child.stderr.on("data", (chunk) => err.push(chunk));
    child.on("error", (error) => done({ status: 1, stdout: "", stderr: `${error.message}\n` }));
    child.on("close", (status) => done({ status, stdout: Buffer.concat(out).toString("utf8"), stderr: Buffer.concat(err).toString("utf8") }));
  });
}

// Nx's own default when neither --parallel nor NX_PARALLEL names a count (nx.json names none).
const NX_DEFAULT_PARALLEL = 3;

/** How many tasks Nx would run at once here, which a dispatching gate keeps to. */
function parallelSlots(env = process.env) {
  const raw = env.NX_PARALLEL;
  if (raw === undefined || raw === "") return NX_DEFAULT_PARALLEL;
  if (!/^[1-9][0-9]{0,2}$/.test(raw)) die(`NX_PARALLEL '${raw}' is not a count of tasks`, "set it to a whole number from 1, or unset it for Nx's default of 3", 2);
  return Number(raw);
}

/**
 * The tasks `nx <args>` would run, as Nx plans them: each task's project, target and
 * configuration, whether Nx lets it run beside others, and the tasks it waits for.
 */
function taskGraph(args) {
  const scratch = mkdtempSync(join(tmpdir(), "crozier-gate-tasks-"));
  try {
    const file = join(scratch, "tasks.json");
    nx([...args.filter((arg) => arg !== "--skipNxCache"), `--graph=${file}`]);
    let graph;
    try {
      graph = JSON.parse(readFileSync(file, "utf8"))?.tasks;
    } catch (error) {
      die(`'nx run-many --graph' wrote no readable task graph: ${error.message}`, "run the recipe's nx command with --graph=tasks.json by hand to see why");
    }
    const isMap = (value) => value !== null && typeof value === "object" && !Array.isArray(value);
    const ids = isMap(graph?.tasks) ? Object.keys(graph.tasks) : [];
    const names = (list) => Array.isArray(list) && list.every((id) => typeof id === "string" && Object.hasOwn(graph.tasks, id));
    const wellFormed = ids.length > 0 && isMap(graph.dependencies) && ids.every((id) => {
      const task = graph.tasks[id];
      const target = task?.target;
      return isMap(task) && task.id === id && isMap(target) && PROJECT_NAME.test(target.project ?? "") && /^[A-Za-z0-9][A-Za-z0-9:_-]*$/.test(target.target ?? "") &&
        (target.configuration === undefined || /^[A-Za-z0-9][A-Za-z0-9_-]*$/.test(target.configuration)) &&
        (task.parallelism === undefined || typeof task.parallelism === "boolean") && names(graph.dependencies[id]);
    });
    if (!wellFormed) die("'nx run-many --graph' wrote a task graph whose tasks are not named project targets with known dependencies", "run 'just bootstrap' to reinstall the pinned Nx, then rerun");
    // A continuous task (a server another waits on) has no end to wait for; nothing here declares one.
    const continuous = ids.filter((id) => (graph.continuousDependencies?.[id] ?? []).length > 0);
    if (continuous.length > 0) die(`--dispatch-first cannot start ${continuous.join(", ")}, which wait on a continuous task`, "run without --dispatch-first, which leaves scheduling to Nx");
    return ids.map((id) => ({ id, ...graph.tasks[id].target, held: graph.tasks[id].parallelism === false, dependsOn: graph.dependencies[id] }));
  } finally {
    rmSync(scratch, { recursive: true, force: true });
  }
}

/** The order a dispatching gate starts ready tasks in: the named projects', then held ones, then the graph's order. */
export function dispatchOrder(tasks, first) {
  const lead = new Set(first);
  const rank = (task) => (lead.has(task.project) ? 0 : task.held ? 1 : 2);
  return tasks.map((task, index) => ({ task, index })).sort((a, b) => rank(a.task) - rank(b.task) || a.index - b.index).map(({ task }) => task);
}

/**
 * Run every task in `order`, each as its own Nx invocation, at most `slots` at once
 * and never two held tasks together; a task starts once all it depends on passed,
 * and is skipped once one of them failed or was skipped. Resolves to the combined
 * output and each task's profile events, in the order the tasks ended.
 */
async function dispatch(order, { slots, sweep, env, profiles }) {
  const state = new Map();
  const running = new Map();
  const pending = [...order];
  const chunks = [];
  const events = [];
  let failed = false;
  let timingError;
  let started = 0;
  const run = async (task) => {
    const args = ["run-many", `--targets=${task.target}`, `--projects=${task.project}`, ...(task.configuration ? [`--configuration=${task.configuration}`] : []),
      "--excludeTaskDependencies", "--parallel=1", "--outputStyle=static", ...(sweep ? ["--skipNxCache"] : [])];
    const profile = `${profiles}-${++started}.profile.json`;
    const once = () => runCaptured(nxBin(), args, { cwd: ROOT, env: { ...env, NX_PROFILE: profile }, shell: process.platform === "win32" });
    let result = await once();
    let panicked = "";
    if (result.status !== 0 && `${result.stdout}${result.stderr}`.includes(NX_PANIC)) {
      panicked = `${result.stdout}${result.stderr}\n${TOOL}: Nx itself panicked; the rerun follows\n`;
      result = await once();
    }
    chunks.push(`$ nx ${args.join(" ")}\n${panicked}${result.stdout}${result.stderr}`);
    try {
      events.push(...JSON.parse(readFileSync(join(ROOT, profile), "utf8")));
    } catch (error) {
      timingError ??= `${task.id}: ${error.message}`;
    }
    rmSync(join(ROOT, profile), { force: true });
    return { task, ok: result.status === 0 };
  };
  while (pending.length > 0 || running.size > 0) {
    for (let i = 0; i < pending.length; i++) {
      const task = pending[i];
      if (task.dependsOn.some((id) => state.get(id) === "failed" || state.get(id) === "skipped")) {
        state.set(task.id, "skipped");
        events.push({ ph: "X", name: task.id, dur: 0, args: { status: "skipped" } });
        pending.splice(i, 1);
        i = -1;
      }
    }
    for (let i = 0; i < pending.length && running.size < slots; i++) {
      const task = pending[i];
      if (!task.dependsOn.every((id) => state.get(id) === "passed")) continue;
      if (task.held && [...running.keys()].some((other) => other.held)) continue;
      pending.splice(i--, 1);
      running.set(task, run(task));
    }
    if (running.size === 0) {
      if (pending.length > 0) die(`the task graph leaves ${pending.map((task) => task.id).join(", ")} waiting on each other`, "run without --dispatch-first, which leaves scheduling to Nx");
      break;
    }
    const done = await Promise.race(running.values());
    running.delete(done.task);
    state.set(done.task.id, done.ok ? "passed" : "failed");
    failed ||= !done.ok;
  }
  return { failed, output: chunks.join(""), events, timingError };
}

async function main() {
  const options = parseArgs(process.argv.slice(2));
  const base = options.sweep || options.everyProject ? undefined : resolveBase();
  const tags = projectTags();
  const expand = (list) =>
    list.flatMap((entry) => {
      if (entry.startsWith("tag:")) {
        const tag = entry.slice("tag:".length);
        const carriers = Object.keys(tags).filter((name) => tags[name].includes(tag));
        if (carriers.length === 0) die(`no project carries the tag '${tag}'`, USAGE, 2);
        return carriers;
      }
      if (!Object.hasOwn(tags, entry)) {
        die(`no project named '${entry}' (projects: ${Object.keys(tags).sort().join(", ")})`, USAGE, 2);
      }
      return [entry];
    });
  if (options.projects) options.projects = expand(options.projects);
  options.exclude = expand(options.exclude);

  let candidates;
  let tierLine;
  if (options.sweep) {
    candidates = Object.keys(tags);
    tierLine = "broader tier (--sweep): every project, cache skipped";
  } else if (options.everyProject) {
    candidates = Object.keys(tags);
    tierLine = "every project (--every-project), through the cache";
  } else {
    candidates = nxJson(["show", "projects", "--affected", `--base=${base.sha}`, "--json"]);
    const unknown = Array.isArray(candidates) ? candidates.filter((name) => typeof name !== "string" || !Object.hasOwn(tags, name)) : [];
    if (!Array.isArray(candidates) || unknown.length > 0) {
      die(
        `'nx show projects --affected' answered ${JSON.stringify(Array.isArray(candidates) ? unknown : candidates)}, not a list of this graph's projects`,
        "run 'just bootstrap' to reinstall the pinned Nx, then rerun",
      );
    }
    tierLine = `affected tier against ${base.sha.slice(0, 12)} (${base.how})`;
  }
  const named = options.projects ? new Set(options.projects) : undefined;
  const everyPromoted = options.sweep || options.includePromoted;
  const owedHere = (name) => {
    const owners = tags[name].filter((tag) => tag.startsWith(PLATFORM_TAG));
    return !options.platform || owners.length === 0 || owners.includes(`${PLATFORM_TAG}${options.platform}`);
  };
  const selected = candidates
    .filter((name) => (named ? named.has(name) : everyPromoted || !tags[name].includes(PROMOTED_TAG)))
    .filter((name) => !options.exclude.includes(name))
    .filter(owedHere)
    .sort();
  const skippedPromoted = named || everyPromoted ? [] : candidates.filter((name) => tags[name].includes(PROMOTED_TAG)).sort();
  console.log(`${TOOL}: ${tierLine}`);
  console.log(`${TOOL}: projects: ${selected.join(", ") || "(none)"}`);
  if (skippedPromoted.length > 0) {
    console.log(`${TOOL}: promoted, run by their own lane steps: ${skippedPromoted.join(", ")}`);
  }
  if (selected.length === 0) {
    console.log(`${TOOL}: ok (nothing to run)`);
    return;
  }

  const args = ["run-many", `--targets=${options.targets.join(",")}`, `--projects=${selected.join(",")}`, "--outputStyle=static"];
  // The broader tier trusts no cache, including the nested Nx a target runs.
  if (options.sweep) {
    args.push("--skipNxCache");
    NX_ENV.NX_SKIP_NX_CACHE = "true";
  }
  const slots = options.dispatchFirst ? parallelSlots() : undefined;
  const order = options.dispatchFirst ? dispatchOrder(taskGraph(args), options.dispatchFirst) : undefined;
  if (options.plan) {
    if (!order) {
      console.log(`${TOOL}: would run: nx ${args.join(" ")}`);
      return;
    }
    console.log(`${TOOL}: would dispatch each task of: nx ${args.join(" ")}`);
    console.log(`${TOOL}: dispatch order (${slots} at once): ${order.map((task) => task.id).join(", ")}`);
    console.log(`${TOOL}: held apart from each other: ${order.filter((task) => task.held).map((task) => task.id).join(", ") || "(none)"}`);
    return;
  }
  const toolchain = ensureRustToolchain();
  const logDir = join(ROOT, ".nx", "logs");
  mkdirSync(logDir, { recursive: true });
  const log = join(logDir, `gate-${process.pid}.log`);
  const profile = `.nx/logs/gate-${process.pid}.profile.json`;
  // Set by CI's lanes: results earlier runners left, which this run may replay and add to.
  const results = process.env.CROZIER_RESULT_CACHE && !options.sweep ? await serveResults(resolve(ROOT, process.env.CROZIER_RESULT_CACHE)) : undefined;
  let failed;
  let events;
  let profileError;
  if (order) {
    const dispatched = await dispatch(order, { slots, sweep: options.sweep, env: { ...NX_ENV, ...results?.env }, profiles: profile.replace(/\.profile\.json$/, "") });
    await results?.stop();
    writeFileSync(log, `${toolchain}$ nx ${args.join(" ")} (each task dispatched by the gate, ${slots} at once)\n${dispatched.output}`);
    ({ failed, events } = dispatched);
    profileError = dispatched.timingError && `no Nx profile for ${dispatched.timingError}`;
  } else {
    // Asynchronous, unlike every other child here: this process serves the cache Nx calls.
    const nxRun = () => runCaptured(nxBin(), args, { cwd: ROOT, env: { ...NX_ENV, ...results?.env, NX_PROFILE: profile }, shell: process.platform === "win32" });
    let run = await nxRun();
    // Nx 23's tracing layer can panic inside a native async call, cache calls included, and then
    // Nx exits 1 whatever its targets did: lint saw it print success first. It says nothing about
    // the targets, so one rerun answers for them: what passed replays and what failed fails again.
    let panicked = "";
    if (run.status !== 0 && `${run.stdout}${run.stderr}`.includes(NX_PANIC)) {
      console.error(`${TOOL}: Nx itself panicked (${NX_PANIC}); rerunning once, and that run's status decides`);
      panicked = `${run.stdout}${run.stderr}\n${TOOL}: Nx itself panicked; the rerun follows\n`;
      run = await nxRun();
    }
    await results?.stop();
    writeFileSync(log, `${toolchain}$ nx ${args.join(" ")}\n${panicked}${run.stdout}${run.stderr}`);
    failed = run.status !== 0;
    try {
      events = JSON.parse(readFileSync(join(ROOT, profile), "utf8"));
    } catch (error) {
      profileError = error.message;
    }
  }
  let timing;
  let timingError = false;
  try {
    if (profileError) throw new Error(profileError);
    timing = taskTimings(events).map((event) =>
      `${TOOL}: task ${event.name}: ${event.seconds.toFixed(3)}s (${event.status})`,
    ).join("\n");
  } catch (error) {
    timingError = true;
    timing = `${TOOL}: task timings unavailable: ${error.message}`;
  }
  writeFileSync(log, `${readFileSync(log, "utf8")}\n${timing}\n`);
  if (failed) {
    // Exit only once the replay has drained: a pipe takes one buffer's worth
    // (64 KiB on Linux) and an exit drops the rest — the failing target's own
    // message, which comes last.
    process.stderr.write(readFileSync(log, "utf8"), () =>
      die(`a target failed (full output above and in ${log})`, "fix what it reports, then rerun the same recipe"),
    );
    return;
  }
  if (timingError) console.error(timing);
  else console.log(timing);
  console.log(`${TOOL}: ok (${options.targets.join(", ")}; output in ${log})`);
}

// Node names its main module by its real path, so the path it was started by is
// resolved the same way: through macOS's /var -> /private/var, say.
if (process.argv[1] && existsSync(process.argv[1]) && realpathSync(process.argv[1]) === fileURLToPath(import.meta.url)) await main();
