// Holds .github/budget-results.json to what it describes: every budgets file and budget of the
// repository, the Nx target and ci.yml step that measure each, the report that target saves,
// the upload that keeps it whatever the check said, the collecting steps that close the job,
// and the push-to-main workflow that keeps the base history. `budgetWiringProblems` returns
// one sentence per difference; `readRepository` gathers its inputs from the checkout, so a test
// can plant a difference in a copy of them.
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { posix, resolve } from 'node:path';
import { data } from '@actions/expressions';
import { parse } from 'yaml';
import { root, workflows, expression } from './workflow-graph.mjs';

export const INVENTORY = '.github/budget-results.json';
const ACTION = 'nickderobertis/onebudgetspec-github-action@';
const UPLOAD = 'actions/upload-artifact@';
const PREFIX = 'budget-check-results-';
// The action's own default budget-files glob leaves these directories out (its README's inputs).
const FIXTURE_DIRECTORY = /(^|\/)(fixture|fixtures|__fixtures__|testdata|conformance)\//;

const isMapping = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const isText = value => typeof value === 'string' && value.trim() !== '';
// The report path stays inside the workspace, where the job's upload path can hold it.
const isMeasured = value => isMapping(value) && /^[\w-]+:[\w-]+$/.test(value.target ?? '') && isText(value.step) && isText(value.job)
  && typeof value.report === 'string' && /^[\w-]+(\/[\w.-]+)*\.json$/.test(value.report) && !value.report.split('/').includes('..')
  && Array.isArray(value.budgets) && value.budgets.every(isText);
const jsonc = text => JSON.parse(text.replace(/^\s*\/\/.*$/gm, ''));

/** Everything the check reads, from the checkout at `root`. */
export function readRepository() {
  const read = path => readFileSync(resolve(root, path), 'utf8');
  const listed = spawnSync('git', ['ls-files', '-co', '--exclude-standard', '-z', '--', '*budgets.yaml', '*project.json'], { cwd: root, encoding: 'utf8' });
  if (listed.status !== 0) throw new Error(`git ls-files failed: ${listed.stderr}`);
  const paths = listed.stdout.split('\0').filter(Boolean);
  const budgetFiles = {};
  for (const path of paths.filter(p => posix.basename(p) === 'budgets.yaml' && !FIXTURE_DIRECTORY.test(p))) {
    const budgets = parse(read(path))?.budgets;
    if (!Array.isArray(budgets) || !budgets.every(b => isMapping(b) && isText(b.id))) throw new Error(`${path} needs a budgets list whose every entry has a string id`);
    budgetFiles[path] = budgets.map(b => b.id);
  }
  const projects = {};
  for (const path of paths.filter(p => posix.basename(p) === 'project.json')) {
    let project;
    try { project = jsonc(read(path)); } catch { continue; }
    if (typeof project?.name === 'string') projects[project.name] = { root: posix.dirname(path), ...project };
  }
  const targetDefaults = jsonc(read('nx.json')).targetDefaults ?? {};
  if (!isMapping(targetDefaults)) throw new Error('nx.json targetDefaults is not a mapping');
  return {
    inventory: JSON.parse(read(INVENTORY)),
    budgetFiles,
    projects,
    targetDefaults,
    justfile: read('justfile'),
    workflows: Object.fromEntries(workflows().map(w => [w.path, w.value])),
  };
}

// A workflow this check can read: jobs of steps whose fields it reads are of the types Actions
// gives them. One that is not is reported and read as absent.
const STEP_TEXT = ['run', 'uses', 'name', 'if'];
const isStep = step => isMapping(step) && STEP_TEXT.every(key => step[key] === undefined || typeof step[key] === 'string') && (step.with === undefined || isMapping(step.with));
const isWorkflow = workflow => isMapping(workflow) && isMapping(workflow.jobs)
  && Object.values(workflow.jobs).every(job => isMapping(job) && (job.steps === undefined || (Array.isArray(job.steps) && job.steps.every(isStep))));

/** Each difference between the inventory and the repository it describes, as one sentence. */
export function budgetWiringProblems(repository) {
  const { inventory, budgetFiles, projects, targetDefaults, justfile } = repository;
  const problems = [];
  const graph = {};
  for (const [path, workflow] of Object.entries(repository.workflows)) {
    if (isWorkflow(workflow)) graph[path] = workflow;
    else problems.push(`${path}: needs a mapping of jobs whose steps are mappings with string run, uses, name and if`);
  }
  const files = isMapping(inventory?.files) ? inventory.files : {};
  if (!isMapping(inventory?.files)) problems.push(`${INVENTORY} needs a files mapping`);

  for (const path of Object.keys(budgetFiles)) if (!files[path]) problems.push(`${path}: a budgets file ${INVENTORY} does not list`);
  for (const path of Object.keys(files)) if (!budgetFiles[path]) problems.push(`${path}: listed in ${INVENTORY}, but no such budgets file exists`);

  const uploadsByJob = {};
  for (const [path, entry] of Object.entries(files)) {
    if (!isMapping(entry) || (entry.measured === undefined && entry.notMeasured === undefined)) {
      problems.push(`${path}: needs measured, notMeasured or both`);
      continue;
    }
    if (entry.measured !== undefined && !isMeasured(entry.measured)) {
      problems.push(`${path}: measured needs a project:target, a step, a job, a relative .json report and a list of budget ids`);
      continue;
    }
    if (entry.notMeasured !== undefined && !isMapping(entry.notMeasured)) {
      problems.push(`${path}: notMeasured needs a mapping of budget id to reason`);
      continue;
    }
    const measured = entry.measured;
    const reasons = entry.notMeasured ?? {};
    const named = [...(measured?.budgets ?? []), ...Object.keys(reasons)];
    for (const id of budgetFiles[path] ?? []) if (!named.includes(id)) problems.push(`${path}: budget ${id} is not in ${INVENTORY}`);
    for (const id of named) {
      if (budgetFiles[path] && !budgetFiles[path].includes(id)) problems.push(`${path}: ${INVENTORY} names budget ${id}, which the file does not hold`);
      if (named.indexOf(id) !== named.lastIndexOf(id)) problems.push(`${path}: budget ${id} is listed twice`);
    }
    for (const [id, reason] of Object.entries(reasons)) if (!isText(reason)) problems.push(`${path}: budget ${id} is not measured, and gives no reason`);
    if (measured) problems.push(...measuredProblems(path, measured, { projects, targetDefaults, justfile, ci: graph['.github/workflows/ci.yml'], uploadsByJob }));
  }
  problems.push(...collectProblems(graph, uploadsByJob));
  problems.push(...historyProblems(graph));
  return [...new Set(problems)];
}

function measuredProblems(path, measured, { projects, targetDefaults, justfile, ci, uploadsByJob }) {
  const problems = [];
  const { target: entrypoint, step: command, report, job } = measured;
  const [name, target] = String(entrypoint).split(':');
  const project = projects[name];
  const spec = project?.targets?.[target];
  if (!isMapping(spec)) return [`${path}: its target ${entrypoint} is gone`];
  if (project.tags !== undefined && !(Array.isArray(project.tags) && project.tags.every(isText))) return [`${path}: ${name}'s tags are not a list of strings`];
  if (project.root !== posix.dirname(path)) problems.push(`${path}: ${entrypoint} belongs to ${project.root}, not this file's project`);
  if (typeof spec.options?.command !== 'string') return [...problems, `${path}: ${entrypoint} has no options.command string to save its report from`];
  const run = spec.options.command.split(/\s+/);
  const saveAt = run.indexOf('--save-results');
  if (saveAt < 0 || run[saveAt + 1] !== report) problems.push(`${path}: ${entrypoint} no longer saves its report to ${report} (--save-results)`);
  const defaults = targetDefaults[target] ?? {};
  const cached = spec.cache ?? defaults.cache ?? false;
  const outputs = spec.outputs ?? defaults.outputs ?? [];
  if (typeof cached !== 'boolean' || !Array.isArray(outputs)) return [...problems, `${path}: ${entrypoint}'s cache must be a boolean and its outputs a list`];
  if (cached && !outputs.some(output => [`{workspaceRoot}/${report}`, `{workspaceRoot}/${posix.dirname(report)}`].includes(output))) {
    problems.push(`${path}: Nx caches ${entrypoint}, whose outputs do not name ${report}, so a cached run would restore no report`);
  }

  const steps = ci?.jobs?.[job]?.steps;
  if (!Array.isArray(steps)) return [...problems, `${path}: its job ${job} is not a ci.yml job`];
  const measuring = steps.findIndex(step => step.run?.trim() === command);
  if (measuring < 0) problems.push(`${path}: ${job} has no step \`${command}\``);
  else if (!stepStarts(command, project, target, justfile)) problems.push(`${path}: \`${command}\` does not start ${entrypoint} on Linux`);

  const artifact = `${PREFIX}${job}`;
  const upload = steps.findIndex((step, index) => index > measuring && step.uses?.startsWith(UPLOAD)
    && evaluate(step.with?.name, { github: { job } }) === artifact
    && report.startsWith(String(step.with?.path ?? '').replace(/\/?$/, '/')));
  if (upload < 0) problems.push(`${path}: ${job} uploads no ${artifact} holding ${report} after \`${command}\``);
  else {
    if (steps[upload].if !== 'always()') problems.push(`${path}: ${job}'s ${artifact} upload is skipped after a failure; it needs if: always()`);
    (uploadsByJob[job] ??= new Set()).add(artifact);
  }
  return problems;
}

// Whether the lane recipe a ci.yml step calls starts `target` of `project` on Linux, by the
// justfile's own target lists and the step's project selection.
function stepStarts(command, project, target, justfile) {
  const tags = project.tags ?? [];
  const promoted = tags.includes('tier:promoted');
  if (command === 'just ci-budgets-host') {
    return (/^lane-budgets-host \*args:\n.*--targets=(\S+)$/m.exec(justfile)?.[1].split(',') ?? []).includes(target);
  }
  const linux = /^lane_test_targets := .* else \{ "([^"]+)" \}$/m.exec(justfile)?.[1].split(',') ?? [];
  if (!linux.includes(target)) return false;
  if (command === 'just ci-test --exclude=tag:tier:promoted') return !promoted;
  const lane = /^just ci-test --projects=tag:(\S+)$/.exec(command)?.[1];
  return Boolean(lane) && promoted && tags.includes(lane);
}

function evaluate(value, context) {
  if (typeof value !== 'string' || !value.includes('${{')) return value;
  return value.replace(/\$\{\{(.*?)\}\}/g, (_, source) => String(JSON.parse(JSON.stringify(expression(source, context), data.replacer))));
}

const glob = pattern => new RegExp(`^${pattern.replace(/[.+^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*').replace(/\?/g, '.')}$`);

// The steps that close each uploading job: its uploads and then the collect-only report, last,
// whatever ran before them, unable to fail the job, reading every upload the inventory names.
function collectProblems(graph, uploadsByJob) {
  const problems = [];
  const ci = graph['.github/workflows/ci.yml'];
  if (ci?.on?.push !== undefined) problems.push('ci.yml runs on push; it stays a pull request workflow (docs/ci-lanes.md)');
  for (const [job, names] of Object.entries(uploadsByJob)) {
    const spec = ci.jobs[job];
    const steps = spec.steps;
    const first = steps.findIndex(step => step.uses?.startsWith(UPLOAD) && String(step.with?.name ?? '').startsWith(PREFIX));
    const closing = steps.slice(first);
    const report = closing.at(-1);
    if (!report?.uses?.startsWith(ACTION)) {
      problems.push(`${job}: its last step is not the collect-only report (${ACTION}…)`);
      continue;
    }
    for (const step of closing.slice(0, -1)) {
      if (!(step.uses?.startsWith(UPLOAD) && String(step.with?.name ?? '').startsWith(PREFIX))) problems.push(`${job}: \`${step.name ?? step.run ?? step.uses}\` runs between its budget uploads and its report; the collecting steps run last`);
    }
    for (const step of closing) {
      const label = step.name ?? step.uses;
      if (step.if !== 'always()') problems.push(`${job}: \`${label}\` does not run whatever ran before it; it needs if: always()`);
      if (step['continue-on-error'] !== true) problems.push(`${job}: \`${label}\` can fail this required job; it needs continue-on-error: true`);
      if (!Number.isInteger(step['timeout-minutes'])) problems.push(`${job}: \`${label}\` has no timeout-minutes, so a hang would reach the job's own limit and fail it`);
    }
    if (String(report.with?.['collect-only']) !== 'true') problems.push(`${job}: its report is not collect-only, so it could run a budget command`);
    if (report.with?.['budget-files'] !== undefined) problems.push(`${job}: its report narrows budget-files, so it would not read every budgets file`);
    const pattern = String(report.with?.['saved-results-artifacts'] ?? '');
    for (const name of names) if (!pattern || !glob(pattern).test(name)) problems.push(`${job}: its report does not read the ${name} upload (saved-results-artifacts: ${pattern || 'unset'})`);
    const permissions = JSON.stringify(spec.permissions ?? null);
    if (permissions !== JSON.stringify({ contents: 'read', actions: 'read', 'pull-requests': 'write' })) problems.push(`${job}: its permissions are ${permissions}, not contents: read, actions: read and pull-requests: write`);
  }
  return problems;
}

// The one collect-only job a push to main runs, in a workflow of its own whose groups, at the
// workflow and at the job, are that push's commit.
function historyProblems(graph) {
  const problems = [];
  const holders = Object.entries(graph).filter(([path]) => path !== '.github/workflows/ci.yml')
    .filter(([, workflow]) => Object.values(workflow.jobs ?? {}).some(job => (job.steps ?? []).some(step => step.uses?.startsWith(ACTION))));
  if (holders.length !== 1) return [`a push to main needs exactly one workflow holding the collect-only report, not ${holders.length}`];
  const [path, workflow] = holders[0];
  if (JSON.stringify(workflow.on) !== JSON.stringify({ push: { branches: ['main'] } })) problems.push(`${path}: runs on ${JSON.stringify(workflow.on)}, not on push to main alone`);
  const jobs = Object.entries(workflow.jobs);
  if (jobs.length !== 1) return [...problems, `${path}: holds ${jobs.length} jobs; the base push's run is the one collect-only job`];
  const [id, job] = jobs[0];
  const report = job.steps.find(step => step.uses?.startsWith(ACTION));
  if (String(report.with?.['collect-only']) !== 'true') problems.push(`${path}: ${id}'s report is not collect-only`);
  if (job.permissions?.actions !== 'read') problems.push(`${path}: ${id} cannot read the merged pull request's run without actions: read`);
  const checkout = job.steps.find(step => step.uses?.startsWith('actions/checkout@'));
  if (checkout?.with?.['fetch-depth'] !== 0) problems.push(`${path}: ${id} needs the full history (fetch-depth: 0) to prove each saved commit's ancestry`);
  for (const [where, concurrency] of [['the workflow', workflow.concurrency], [`job ${id}`, job.concurrency]]) {
    const group = sha => evaluate(concurrency?.group, { github: { sha, workflow: workflow.name, ref: 'refs/heads/main' } });
    const [first, second] = ['1'.repeat(40), '2'.repeat(40)].map(group);
    if (!first || first === second || !first.includes('1'.repeat(40))) problems.push(`${path}: ${where}'s concurrency group is not its push's commit, so one base push could cancel or replace another's`);
    if (concurrency?.['cancel-in-progress'] !== false) problems.push(`${path}: ${where} must not cancel a run in progress`);
  }
  return problems;
}
