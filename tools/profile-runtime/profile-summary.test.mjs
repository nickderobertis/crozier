// profile-summary.sh over synthetic profiles: its statistics and its refusals,
// offline. The recipe's journeys over a real crozier are crozier-tool-journeys'.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { delimiter, dirname, join, resolve } from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";

const SCRIPT = join(dirname(fileURLToPath(import.meta.url)), "profile-summary.sh");

// Run as the recipe runs it: by its shebang, or on Windows by the Git Bash `sh`
// the lanes' `just` uses, found in PATH's order.
function summary(files) {
  if (process.platform !== "win32") return spawnSync(SCRIPT, files, { encoding: "utf8" });
  const sh = (process.env.PATH ?? "")
    .split(delimiter)
    .map((dir) => join(dir, "sh.exe"))
    .find((candidate) => existsSync(candidate));
  assert.ok(sh, "sh.exe on PATH (Git Bash)");
  return spawnSync(sh, [SCRIPT, ...files], { encoding: "utf8" });
}

// One `generate` profile line, as crozier writes one.
function profile(total, phases, ruff) {
  const named = phases.map(([name, seconds]) => `{"name":"${name}","seconds":${seconds},"count":1}`);
  const spawns = ruff ? `{"program":"ruff","spawns":${ruff[0]},"seconds":${ruff[1]}}` : "";
  return `{"schema_version":1,"command":"generate","total_seconds":${total},"phases":[${named.join(",")}],"subprocesses":[${spawns}]}\n`;
}

function scratch(t) {
  const dir = mkdtempSync(join(tmpdir(), "profile-summary-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  return (name, body) => {
    const path = resolve(dir, name);
    writeFileSync(path, body);
    return path;
  };
}

test("an even count's median is the mean of the middle two, and a skipped phase or ruff counts as zero", (t) => {
  const file = scratch(t);
  const a = file(
    "a.json",
    profile("1.000000000", [["settings", "0.100000000"], ["emit", "0.600000000"], ["format", "0.500000000"]], [10, "0.500000000"]),
  );
  // The second run entered `write`, which the first never did, and started no ruff.
  const b = file(
    "b.json",
    profile("3.000000000", [["settings", "0.300000000"], ["emit", "1.200000000"], ["format", "1.000000000"], ["write", "0.400000000"]]),
  );
  const run = summary([a, b]);
  assert.equal(run.status, 0, run.stderr);
  assert.deepEqual(
    run.stdout.trimEnd().split("\n").map((line) => line.trim().split(/\s+/)),
    [
      ["phase", "median", "s", "min", "s", "share"],
      ["settings", "0.200000", "0.100000", "10.0%"],
      ["emit", "0.900000", "0.600000", "45.0%"],
      ["format", "0.750000", "0.500000", "37.5%"],
      ["write", "0.200000", "0.000000", "10.0%"],
      ["total", "2.000000", "1.000000", "100.0%"],
      ["ruff:", "5", "spawns", "per", "run", "(median),", "50.00", "ms", "per", "spawn", "(median)"],
    ],
  );
  const alone = summary([b]);
  assert.equal(alone.status, 0, alone.stderr);
  assert.match(alone.stdout, /ruff: 0 spawns per run \(median\), no run started ruff\n$/);
});

test("anything but a crozier generate profile is refused by name, with no table", (t) => {
  const file = scratch(t);
  const good = file("good.json", profile("1.0", [["emit", "0.5"]], [1, "0.1"]));
  const cases = {
    "compare.json": [profile("1.0", []).replace('"generate"', '"compare"'), "not the schema_version 1 shape"],
    "version-2.json": [profile("1.0", []).replace('"schema_version":1', '"schema_version":2'), "not the schema_version 1 shape"],
    "truncated.json": [profile("1.0", [["emit", "0.5"]]).slice(0, 60), "not the schema_version 1 shape"],
    "not-a-number.json": [profile("1.0", [["emit", "0.5x"]]), "not the schema_version 1 shape"],
    "zero-count.json": [profile("1.0", [["emit", "0.5"]]).replace('"count":1', '"count":0'), "not the schema_version 1 shape"],
    "zero-spawns.json": [profile("1.0", [], [0, "0.0"]), "not the schema_version 1 shape"],
    "two-lines.json": [profile("1.0", []).repeat(2), "more than one line"],
    "twice.json": [profile("1.0", [["emit", "0.5"], ["emit", "0.5"]]), 'names "name":"emit" twice'],
  };
  for (const [name, [body, why]] of Object.entries(cases)) {
    const bad = file(name, body);
    const run = summary([good, bad]);
    assert.equal(run.status, 1, `${name}: ${run.stderr}`);
    assert.ok(run.stderr.includes(`${name} is no crozier generate profile (${why})`), `${name}: ${run.stderr}`);
    assert.equal(run.stdout, "", `${name}: no table from a bad profile`);
  }
  const empty = summary([good, file("empty.json", "")]);
  assert.equal(empty.status, 1);
  assert.match(empty.stderr, /an empty file is among the profiles/);
  const absent = summary([good, join(tmpdir(), "no-such-profile.json")]);
  assert.equal(absent.status, 1);
  assert.match(absent.stderr, /cannot read .*no-such-profile\.json/);
  assert.equal(absent.stdout, "");
  const none = summary([]);
  assert.equal(none.status, 1);
  assert.match(none.stderr, /usage: profile-summary\.sh/);
});
