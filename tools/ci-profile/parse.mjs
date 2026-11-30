// What a gate log or a job log says about where time went: the gate's per-target
// seconds and every test case a runner printed, reconciled against the case count
// that same runner reports. Pure: text in, records out.

const ANSI = /\u001b\[[0-9;?]*[A-Za-z]/g;
const STAMP = /^\d{4}-\d\d-\d\dT[\d:.]+Z /;

/** One log line as a reader sees it: no colour, no CR, no BOM, no GitHub timestamp. */
export function clean(line) {
  return line.replace(/^﻿/, "").replace(ANSI, "").replace(/\r$/, "").replace(STAMP, "");
}

/** A duration as a runner printed it, refused unless it is a plain finite decimal. */
function duration(text) {
  const value = Number(text);
  if (!/^\d+(\.\d+)?$/.test(text) || !Number.isFinite(value)) throw new Error(`'${text}' is not a duration a runner prints`);
  return value;
}

const GATE_TASK = /^gate: task (\S+): (\d+(?:\.\d+)?)s \(([^)]+)\)$/;
// Nx's TaskStatus (nx/dist/src/tasks-runner/tasks-runner.d.ts, held to it by the tests); the
// gate prints it as Nx's profile records it. The cache statuses are results Nx replayed.
export const NX_STATUSES = Object.freeze(["success", "failure", "skipped", "stopped", "local-cache-kept-existing", "local-cache", "remote-cache"]);
const REPLAYED = new Set(["local-cache-kept-existing", "local-cache", "remote-cache"]);

/** The gate's `gate: task <target>: <seconds>s (<status>)` lines, in order. */
export function gateTasks(log) {
  const tasks = [];
  for (const raw of log.split("\n")) {
    const line = clean(raw);
    const m = GATE_TASK.exec(line);
    if (!m) {
      // Every other `gate: task` line is the gate's notice that it read no profile.
      if (line.startsWith("gate: task ") && !line.startsWith("gate: task timings unavailable: ")) throw new Error(`'${line}' is not a gate: task line`);
      continue;
    }
    if (!NX_STATUSES.includes(m[3])) throw new Error(`'${m[3]}' (for ${m[1]}) is not a status Nx reports a task with`);
    tasks.push({ target: m[1], seconds: duration(m[2]), status: m[3], cached: REPLAYED.has(m[3]) });
  }
  return tasks;
}

/** One row per target: a target the lane ran more than once sums, cached only if every run was. */
export function mergeTargets(tasks) {
  const rows = new Map();
  for (const t of tasks) {
    const row = rows.get(t.target);
    if (!row) rows.set(t.target, { ...t });
    else {
      row.seconds = Math.round((row.seconds + t.seconds) * 1000) / 1000;
      if (!row.status.split("+").includes(t.status)) row.status = `${row.status}+${t.status}`;
      row.cached = row.cached && t.cached;
    }
  }
  return [...rows.values()];
}

// nextest's per-test outcome line, with or without its retry and progress counters.
const NEXTEST = /^\s*(?:TRY \d+ )?(PASS|FAIL|FLAKY|TIMEOUT|SIGSEGV|SIGABRT|SIGBUS|SIGILL|ABORT|LEAK|LEAK-FAIL)(?: \d+\/\d+)?\s+\[\s*(\d+(?:\.\d+)?)s\]\s+(?:\(\s*\d+\/\s*\d+\)\s+)?(\S+)\s+(.+?)\s*$/;
const NEXTEST_SUMMARY = /^\s*Summary \[\s*\d+(?:\.\d+)?s\]\s+(\d+)(?:\/\d+)? tests? run:/;
const PYTEST_BANNER = /^=+ slowest durations =+$/;
const PYTEST_DURATION = /^(\d+(?:\.\d+)?)s (setup|call|teardown)\s+(\S.*?)\s*$/;
const PYTEST_SUMMARY = /^=+ (.+?) in \d+(?:\.\d+)?s(?: \([\d:]+\))? =+$/;
const PYTEST_COUNTED = ["passed", "failed", "skipped", "xfailed", "xpassed"];
const TAP_SUBTEST = /^((?: {4})*)# Subtest: (.*)$/;
const TAP_RESULT = /^((?: {4})*)(?:not )?ok \d+ - (.*?)(?: # (?:SKIP|TODO)\b.*)?$/;
const TAP_DURATION = /^\s+duration_ms: (\d+(?:\.\d+)?)$/;
const TAP_TYPE = /^\s+type: '(test|suite)'$/;
const TAP_TOTAL = /^# tests (\d+)$/;
// Node's spec reporter (a Node from 23 prints it into a pipe too): a test or suite with
// children opens with ▶ and closes with its own result line, one level of indent per two spaces.
const SPEC_OPEN = /^((?: {2})*)▶ (.*)$/;
const SPEC_RESULT = /^((?: {2})*)[✔✖﹣] (.*?) \((\d+(?:\.\d+)?)ms\)(?: # .*)?$/;
const SPEC_TOTAL = /^ℹ (tests|suites) (\d+)$/;
const UNITTEST_BANNER = /^Slowest test durations$/;
const UNITTEST_DURATION = /^(\d+(?:\.\d+)?)s\s+\S+ \((\S+)\)$/;
const UNITTEST_RAN = /^Ran (\d+) tests? in /;
const UNITTEST_RESULT = /^(?:OK|FAILED)(?: \((.*)\))?$/;
// What the unittest suites print when their Python cannot report durations (before 3.12).
const UNITTEST_NO_DURATIONS = /^unittest: per-case durations need Python 3\.12 or later; this is (\S+)$/;

const TAP_UNESCAPE = (name) => name.replace(/\\(.)/g, "$1");
/** Seconds added without binary-fraction noise: runners print at most nanoseconds. */
export const sum = (a, b) => Math.round((a + b) * 1e9) / 1e9;

/**
 * Every test case a gate log's Nx output records, attributed to the task whose output it
 * is in, with each runner's own case count beside it. `tasks` is the set of targets the
 * gate ran (from its `gate: task` lines): a `> nx run` line naming anything else is a
 * nested Nx's, whose output belongs to the task that ran it.
 */
export function parseGateLog(log, tasks) {
  const known = new Set(tasks);
  const cases = new Map();
  // Per target and runner kind: how many cases the runner says it executed.
  const reported = new Map();
  const notes = [];
  const seen = new Set();
  let target;
  let mode;
  // Node: a case is a leaf test (a test with subtests or a suite only groups them), so the
  // runner's count of cases is its tests less those with subtests.
  let tap;
  let subtests = [];
  let childSeen = [];
  let parents = 0;
  let spec = [];
  let closers = 0;
  let specTests;
  let unittestRan;
  const report = (kind, count, upTo = count) => {
    if (![count, upTo].every((n) => Number.isSafeInteger(n) && n >= 0) || count > upTo) {
      throw new Error(`${target}'s ${kind} output counts ${count === upTo ? count : `${count} to ${upTo}`} cases, which no run executes`);
    }
    const key = `${target}\u0000${kind}`;
    const r = reported.get(key) ?? { target, kind, count: 0, upTo: 0 };
    r.count += count;
    r.upTo += upTo;
    reported.set(key, r);
  };
  const add = (kind, name, seconds) => {
    const key = `${target}\u0000${name}`;
    const c = cases.get(key);
    if (c) c.seconds = sum(c.seconds, seconds);
    else cases.set(key, { target, case: name, seconds, kind });
  };
  const flushTap = () => {
    if (tap && tap.type !== "suite") {
      if (tap.parent) parents += 1;
      else if (tap.seconds === undefined) {
        // Counted as run, but with no time to report: named rather than read as zero.
        add("node", tap.name, 0);
        notes.push({ target, note: `node case '${tap.name}' printed no duration_ms` });
      } else add("node", tap.name, tap.seconds);
    }
    tap = undefined;
  };
  for (const raw of log.split("\n")) {
    const line = clean(raw);
    // On GitHub, Nx opens each task's output as a log group with its status icon (and
    // leaves a failed task's open). A task's first header opens its section; a header
    // naming a task already seen, or none the gate ran, is a nested Nx's.
    const header = /^(?:::group::\S*\s*)?>\s+nx run (\S+?)(?:\s.*)?$/.exec(line);
    if (header && known.has(header[1]) && !seen.has(header[1])) {
      flushTap();
      seen.add(header[1]);
      target = header[1];
      mode = undefined;
      subtests = [];
      childSeen = [];
      spec = [];
      continue;
    }
    if (line === "::endgroup::") {
      flushTap();
      continue;
    }
    if (!target) continue;
    if (GATE_TASK.test(line)) {
      target = undefined;
      continue;
    }
    let m;
    if (tap) {
      if ((m = TAP_DURATION.exec(line))) {
        tap.seconds = duration(m[1]) / 1000;
        continue;
      }
      if ((m = TAP_TYPE.exec(line))) {
        tap.type = m[1];
        continue;
      }
      if (/^\s+\.\.\.$/.test(line)) {
        flushTap();
        continue;
      }
    }
    if ((m = NEXTEST.exec(line)) && !line.includes("SLOW [")) {
      add("nextest", `${m[3]} ${m[4]}`, duration(m[2]));
      continue;
    }
    if ((m = NEXTEST_SUMMARY.exec(line))) {
      report("nextest", Number(m[1]));
      continue;
    }
    if (PYTEST_BANNER.test(line)) {
      mode = "pytest";
      continue;
    }
    if (mode === "pytest" && (m = PYTEST_DURATION.exec(line))) {
      add("pytest", m[3], duration(m[1]));
      continue;
    }
    if ((m = PYTEST_SUMMARY.exec(line)) && /\b(passed|failed|skipped|deselected|error|errors|xfailed|xpassed|no tests ran)\b/.test(m[1])) {
      const counts = Object.fromEntries([...m[1].matchAll(/(\d+) (\w+)/g)].map(([, n, word]) => [word, Number(n)]));
      const counted = PYTEST_COUNTED.reduce((sum, word) => sum + (counts[word] ?? 0), 0);
      report("pytest", counted, counted + (counts.error ?? 0) + (counts.errors ?? 0));
      mode = undefined;
      continue;
    }
    if ((m = TAP_SUBTEST.exec(line))) {
      flushTap();
      const level = m[1].length / 4;
      subtests = [...subtests.slice(0, level), TAP_UNESCAPE(m[2])];
      continue;
    }
    if ((m = TAP_RESULT.exec(line))) {
      flushTap();
      const level = m[1].length / 4;
      tap = { name: [...subtests.slice(0, level), TAP_UNESCAPE(m[2])].join(" > "), parent: Boolean(childSeen[level + 1]) };
      childSeen = [...childSeen.slice(0, level), true];
      subtests = subtests.slice(0, level + 1);
      continue;
    }
    if ((m = TAP_TOTAL.exec(line))) {
      flushTap();
      report("node", Number(m[1]) - parents);
      subtests = [];
      childSeen = [];
      parents = 0;
      continue;
    }
    if (mode !== "spec-recap" && (m = SPEC_OPEN.exec(line))) {
      const level = m[1].length / 2;
      spec = [...spec.slice(0, level), m[2]];
      continue;
    }
    if (line === "✖ failing tests:") {
      // The failures again, after the totals: no new cases until the next run's output.
      mode = "spec-recap";
      continue;
    }
    if ((m = SPEC_RESULT.exec(line))) {
      if (mode === "spec-recap" && line.startsWith("✖")) continue;
      if (mode === "spec-recap") mode = undefined;
      const level = m[1].length / 2;
      if (spec.length === level + 1 && spec[level] === m[2]) {
        closers += 1;
        spec = spec.slice(0, level);
      } else add("node", [...spec.slice(0, level), m[2]].join(" > "), duration(m[3]) / 1000);
      continue;
    }
    if ((m = SPEC_TOTAL.exec(line))) {
      // Every closer is a suite or a test with subtests: leaves = tests + suites - closers.
      if (m[1] === "tests") specTests = Number(m[2]);
      else if (specTests !== undefined) {
        report("node", specTests + Number(m[2]) - closers);
        specTests = undefined;
        closers = 0;
        spec = [];
      }
      continue;
    }
    if (UNITTEST_BANNER.test(line)) {
      mode = "unittest";
      continue;
    }
    if (mode === "unittest" && (m = UNITTEST_DURATION.exec(line))) {
      add("unittest", m[2], duration(m[1]));
      continue;
    }
    if ((m = UNITTEST_RAN.exec(line))) {
      mode = "unittest-result";
      unittestRan = Number(m[1]);
      continue;
    }
    if (mode === "unittest-result" && (m = UNITTEST_RESULT.exec(line))) {
      // A test skipped by its decorator never runs, so it has no duration: the count
      // executed lies between what ran less what was skipped, and what ran.
      const skipped = Number(/skipped=(\d+)/.exec(m[1] ?? "")?.[1] ?? 0);
      report("unittest", unittestRan - skipped, unittestRan);
      mode = undefined;
      continue;
    }
    if ((m = UNITTEST_NO_DURATIONS.exec(line))) {
      notes.push({ target, note: `unittest on Python ${m[1]} reports no per-case durations (3.12 or later does)` });
    }
  }
  flushTap();
  return { cases: [...cases.values()], reported: [...reported.values()], notes, sections: [...seen] };
}

/**
 * What a lane's parsed cases leave out: each target and runner whose case count falls
 * short of (or exceeds) what the runner reported, each runner that printed cases but no
 * count, and each test target whose output (a section Nx printed) holds no case at all.
 */
export function reconcile({ cases, reported, notes, sections }) {
  const missing = notes.map(({ target, note }) => `${target}: ${note}`);
  const parsed = new Map();
  for (const c of cases) {
    const key = `${c.target}\u0000${c.kind}`;
    parsed.set(key, (parsed.get(key) ?? 0) + 1);
  }
  for (const r of reported) {
    const found = parsed.get(`${r.target}\u0000${r.kind}`) ?? 0;
    const expected = r.count === r.upTo ? `${r.count}` : `${r.count} to ${r.upTo}`;
    if (found === 0 && r.count > 0) missing.push(`${r.target}: ${r.kind} reports ${expected} executed but printed no per-case durations`);
    else if (found < r.count || found > r.upTo) missing.push(`${r.target}: ${found} ${r.kind} case(s) parsed where the runner reports ${expected} executed`);
  }
  for (const key of parsed.keys()) {
    const [target, kind] = key.split("\u0000");
    if (!reported.some((r) => r.target === target && r.kind === kind)) missing.push(`${target}: ${kind} printed cases but no case count to reconcile them against`);
  }
  const accounted = new Set([...cases.map((c) => c.target), ...reported.map((r) => r.target), ...notes.map((n) => n.target)]);
  // Nx prints no section for a target with no command (an `nx:noop` aggregate).
  for (const target of sections) {
    if (/^[^:]+:test/.test(target) && !accounted.has(target)) missing.push(`${target}: its output holds no test runner's per-case durations`);
  }
  return missing;
}
