#!/usr/bin/env node
// Report the `golden-generate-compare-seconds` budget (crates/crozier-e2e/budgets.yaml).
//
// Reads the records `crozier-e2e:test-goldens` leaves, one per golden test process, each
// `{"schema": 1, "spec": <registered golden>, "seconds": <generate + compare>}`, and
// measures nothing itself. The figure is the largest of them; the detail names the spec
// that set it, how many records were read, and the slowest few. Both go to the file
// `ONEBUDGETSPEC_RESULT` names: onebudgetspec's reporter contract.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const NAME = "golden-generate-compare-seconds";
const RECORDER = "crozier-e2e:test-goldens";
const SHOWN = 5;

function refuse(message) {
  console.error(`${NAME}: ${message}; run \`just nx run ${RECORDER}\` to record it`);
  process.exit(1);
}

const flag = process.argv.indexOf("--telemetry");
const dir = flag > 0 ? process.argv[flag + 1] : undefined;
if (!dir || process.argv.length !== 4) {
  console.error(`usage: node golden-seconds-budget.mjs --telemetry <directory of ${RECORDER}'s records>`);
  process.exit(2);
}

let files;
try {
  files = readdirSync(dir).filter((name) => name.endsWith(".json")).sort();
} catch (error) {
  refuse(`${dir} is unreadable (${error.code ?? error.message})`);
}
if (files.length === 0) refuse(`${dir} holds no golden's seconds (incomplete telemetry)`);

const records = files.map((name) => {
  let record;
  try {
    record = JSON.parse(readFileSync(join(dir, name), "utf8"));
  } catch (error) {
    refuse(`${join(dir, name)} is unreadable (${error.message})`);
  }
  const valid = record !== null && typeof record === "object" && record.schema === 1 &&
    typeof record.spec === "string" && record.spec !== "" && Number.isFinite(record.seconds) && record.seconds >= 0;
  if (!valid) refuse(`${join(dir, name)} is not a schema-1 record of one golden's seconds`);
  return { spec: record.spec, seconds: record.seconds };
});
records.sort((a, b) => b.seconds - a.seconds || a.spec.localeCompare(b.spec));

const round = (seconds) => Math.round(seconds * 1000) / 1000;
const slowest = records[0];
const value = round(slowest.seconds);
const detail = {
  slowest: slowest.spec,
  records: records.length,
  top: records.slice(0, SHOWN).map((record) => ({ spec: record.spec, seconds: round(record.seconds) })),
};
if (process.env.ONEBUDGETSPEC_RESULT) {
  writeFileSync(process.env.ONEBUDGETSPEC_RESULT, JSON.stringify({ value, detail: JSON.stringify(detail) }));
}
console.log(`${NAME}: ${value} s (${slowest.spec}, the slowest of ${records.length})`);
