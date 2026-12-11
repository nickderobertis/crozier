#!/usr/bin/env node
// Ties the coverage report's objects to the build `crozier:test` collected with (crozier#476).
//
//   node scripts/prune-instrumented-objects.mjs collect -- <the collection's cargo llvm-cov command>
//   node scripts/prune-instrumented-objects.mjs recorded
//
// `cargo llvm-cov report` reads every executable under target/llvm-cov-gate/debug whose
// name is a workspace target's, whichever build left it: a test binary from before a
// version bump (a new crate hash), or one a reach recipe linked into the shared build
// (scripts/share-instrumented-build.mjs). Those objects have no profile in this
// collection, so the report counts their code as never run: one tree read 62.50%, with
// ir.rs counted twice, and 96.46% once the stale objects were gone.
//
// `collect` runs before collection. It runs the collection's own command with no test
// selected (`-E none()`), so cargo builds exactly what the collection then reuses and
// names each object; it records those, and removes every other object the report would
// read. `recorded` runs before the report and removes every object the record does not
// name, so a build cache restored since, or a replayed `crozier:test`, cannot put an
// unmatched binary back in front of it. The rule for "an object the report reads" is
// cargo-llvm-cov 0.8.7's (src/report.rs `object_files`, default flags).
//
// CARGO_LLVM_COV_TARGET_DIR is the directory the report reads (the targets set it);
// CROZIER_SHARED_BUILD_ROOT replaces the repository root and CROZIER_COVERAGE_CARGO (a
// JSON argv prefix) replaces `cargo`, for tests. Quiet on success (one line). Exits 0
// when only the collection's objects remain, 1 when it cannot establish or apply that
// (the failure and the next step are printed), 2 on a command line it does not take.
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, readdirSync, readFileSync, realpathSync, rmSync, statSync, writeFileSync } from "node:fs";
import { basename, dirname, extname, isAbsolute, join, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const NAME = "prune-instrumented-objects";
const root = process.env.CROZIER_SHARED_BUILD_ROOT ?? resolve(dirname(fileURLToPath(import.meta.url)), "..");
const gate = resolve(root, process.env.CARGO_LLVM_COV_TARGET_DIR ?? join("target", "llvm-cov-gate"));
// The collection builds the default (`dev`/`test`) profile, which cargo-llvm-cov reads under `debug`.
const profile = join(gate, "debug");
const record = join(gate, "collection-objects.json");
const windows = process.platform === "win32";

function fail(lines, status = 1) {
  for (const line of lines) console.error(`${NAME}: ${line}`);
  process.exit(status);
}

function cargoPrefix() {
  const raw = process.env.CROZIER_COVERAGE_CARGO;
  if (raw === undefined) return ["cargo"];
  let prefix;
  try {
    prefix = JSON.parse(raw);
  } catch {
    prefix = undefined;
  }
  if (!Array.isArray(prefix) || prefix.length === 0 || !prefix.every((word) => typeof word === "string" && word)) {
    fail(["CROZIER_COVERAGE_CARGO must be a nonempty JSON array of nonempty argv strings", "ACTION: unset it to run cargo"], 2);
  }
  return prefix;
}

/** Run cargo (or its stand-in) with `args`; its stdout, or the failure with `action`. */
function cargo(args, action) {
  const [program, ...rest] = [...cargoPrefix(), ...args];
  const run = spawnSync(program, [...rest], { cwd: root, encoding: "utf8", maxBuffer: 512 * 1024 * 1024, stdio: ["ignore", "pipe", "pipe"] });
  if (run.status !== 0) {
    const output = `${run.stderr ?? ""}${run.error ? run.error.message : ""}`.trim().split("\n").slice(-20);
    fail([`\`cargo ${args.join(" ")}\` failed (${run.error ? "not runnable" : `exit ${run.status}`}):`, ...output, `ACTION: ${action}`]);
  }
  return run.stdout;
}

/** Every workspace target's name, as cargo-llvm-cov matches object names against them. */
function workspaceNames() {
  let metadata;
  try {
    metadata = JSON.parse(cargo(["metadata", "--format-version", "1", "--no-deps", "--locked"], "fix the Cargo.toml the message names (`cargo metadata --no-deps` reproduces it)"));
  } catch (error) {
    fail([`\`cargo metadata\` answered no JSON: ${error.message}`, "ACTION: check the cargo on PATH"]);
  }
  const packages = metadata?.packages;
  if (!Array.isArray(packages) || !packages.every((pkg) => typeof pkg?.name === "string" && Array.isArray(pkg.targets) && pkg.targets.every((t) => typeof t?.name === "string"))) {
    fail(["`cargo metadata` packages are not a list of { name, targets: [{ name }] }", "ACTION: check `cargo metadata --format-version 1 --no-deps` and the cargo on PATH"]);
  }
  const names = new Set(packages.flatMap((pkg) => [pkg.name, ...pkg.targets.map((t) => t.name)]));
  const escape = (name) => name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/-/g, "(-|_)");
  return new RegExp(`^(lib)?(${[...names].map(escape).join("|")})(-[0-9a-f]+)?$`);
}

/** A name with every extension stripped, as cargo-llvm-cov's `file_stem_recursive`. */
function stem(name) {
  let current = name;
  while (extname(current) && extname(current) !== current) current = current.slice(0, -extname(current).length);
  return current;
}

/** Each file under the profile directory the report would read as an object. */
function reportObjects(pattern) {
  const found = [];
  const walk = (directory, top) => {
    for (const entry of readdirSync(directory, { withFileTypes: true })) {
      const path = join(directory, entry.name);
      if (entry.isDirectory()) {
        // Incremental state, fingerprints, and (at the top) build scripts and their OUT_DIRs, which the report skips.
        if (["incremental", ".fingerprint", "fingerprint"].includes(entry.name) || (top && entry.name === "build")) continue;
        walk(path, false);
        continue;
      }
      if (!entry.isFile()) continue;
      const ext = extname(entry.name).slice(1).toLowerCase();
      if (["d", "rlib", "rmeta"].includes(ext) || entry.name.endsWith(".cargo-lock") || entry.name.endsWith(".cargo-build-lock")) continue;
      if (windows ? !["exe", "dll"].includes(ext) : (statSync(path).mode & 0o111) === 0) continue;
      if (pattern.test(stem(entry.name))) found.push(path);
    }
  };
  if (existsSync(profile)) walk(profile, true);
  return found;
}

const digest = (path) => createHash("sha256").update(readFileSync(path)).digest("hex");

/** Whether `a` and `b` are one file: a hard link, or the copy cargo uplifts when it cannot link. */
function sameFile(a, b) {
  const [x, y] = [statSync(a, { bigint: true }), statSync(b, { bigint: true })];
  if (x.ino !== 0n && x.ino === y.ino && x.dev === y.dev) return true;
  return x.size === y.size && digest(a) === digest(b);
}

// An object's place in the profile directory, through the shared-build link: the record's and the walk's one name for it.
const key = (path) => relative(realpathSync(profile), realpathSync(path)).split(sep).join("/");

/** Remove every report object not in `kept` (profile-relative paths); the counts. */
function prune(pattern, kept) {
  let removed = 0;
  for (const path of reportObjects(pattern)) {
    if (kept.has(key(path))) continue;
    try {
      rmSync(path, { force: true });
    } catch (error) {
      fail([`cannot remove ${path}: ${error.message}`, "ACTION: free it (no build may hold it), or delete target/llvm-cov-gate by hand, then rerun"]);
    }
    removed += 1;
  }
  return removed;
}

function collect(command) {
  if (command[0] !== "cargo" || !command.includes("llvm-cov") || !command.includes("nextest")) {
    fail([`collect takes the collection's \`cargo llvm-cov ... nextest ...\` command after --, got ${JSON.stringify(command.join(" "))}`, "ACTION: pass the command the target collects with"], 2);
  }
  // The collection's own build, every test filtered out: cargo names each object it builds or reuses.
  const stdout = cargo([...command.slice(1), "--cargo-message-format", "json", "-E", "none()", "--no-tests", "pass"], "fix the build error above; `just test --sweep` reproduces it");
  const built = [];
  for (const line of stdout.split(/\r?\n/)) {
    if (!line.startsWith("{")) continue;
    let message;
    try {
      message = JSON.parse(line);
    } catch {
      continue;
    }
    if (message?.reason !== "compiler-artifact") continue;
    for (const path of [message.executable, ...(Array.isArray(message.filenames) ? message.filenames : [])]) {
      if (typeof path === "string" && isAbsolute(path) && existsSync(path) && !/\.(rlib|rmeta|d)$/i.test(path)) built.push(path);
    }
  }
  if (built.length === 0) {
    fail(["the collection's build named no object", "ACTION: check that the collection command still builds test binaries (`cargo llvm-cov nextest --cargo-message-format json`)"]);
  }
  const pattern = workspaceNames();
  const objects = reportObjects(pattern);
  const builtKeys = new Set(built.map(key));
  const kept = new Set(builtKeys);
  // A binary cargo uplifted keeps its original under deps/: the same file, and cargo's to keep.
  for (const path of objects) {
    const name = key(path);
    if (kept.has(name)) continue;
    const uplifted = built.find((other) => stem(basename(other)) === stem(basename(path)).replace(/-[0-9a-f]+$/, "") && sameFile(path, other));
    if (uplifted) kept.add(name);
  }
  writeFileSync(record, `${JSON.stringify({ objects: [...kept].sort() }, null, 2)}\n`);
  const removed = prune(pattern, kept);
  console.log(`${NAME}: the report reads the collection's ${kept.size} object(s); removed ${removed} from other builds`);
}

function recorded() {
  let kept;
  try {
    const data = JSON.parse(readFileSync(record, "utf8"));
    if (!Array.isArray(data?.objects) || !data.objects.every((path) => typeof path === "string")) throw new Error("its `objects` is not a list of paths");
    kept = new Set(data.objects);
  } catch (error) {
    fail([`no record of the collection's objects at ${record} (${error.code === "ENOENT" ? "absent" : error.message})`, "ACTION: run the collection again (`just test --sweep`), which writes it"]);
  }
  const removed = prune(workspaceNames(), kept);
  console.log(`${NAME}: the report reads the ${kept.size} recorded object(s); removed ${removed} from other builds`);
}

const [mode, ...rest] = process.argv.slice(2);
if (mode === "collect" && rest[0] === "--" && rest.length > 1) collect(rest.slice(1));
else if (mode === "recorded" && rest.length === 0) recorded();
else fail(["usage: prune-instrumented-objects.mjs collect -- <cargo llvm-cov command> | recorded", "ACTION: run it as src/project.json and tools/workspace/project.json do"], 2);
