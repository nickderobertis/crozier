// Exit 0 means every budget is within its bound; 1 means a rejected budget or SDK failure; 2 an
// invalid invocation. `--save-results FILE` also saves the check's report there, whatever its
// verdict, for CI's budget history (.github/budget-results.json).
const args = process.argv.slice(2);
if (args.length !== 0 && (args.length !== 2 || args[0] !== '--save-results' || !args[1])) {
  console.error('usage: check-budgets.mjs [--save-results FILE]');
  process.exit(2);
}
// @onebudgetspec/sdk 0.3.x compiles its report schema with Ajv in strict mode as it loads, which
// warns twice about one tuple of its own schema; that line alone is dropped while it loads, so
// this check stays quiet on success. Every other warning still prints.
const warn = console.warn;
console.warn = (...line) => { if (!String(line[0]).startsWith('strict mode: "prefixItems" is 1-tuple')) warn(...line); };
const { check } = await import('@onebudgetspec/sdk').finally(() => { console.warn = warn; });
const result = await check({ paths: ['.github/budgets.yaml'], cwd: process.cwd(), saveResults: args[1] });
for (const budget of result.results) {
  if (budget.verdict === 'error') console.error(`${budget.id}: ${budget.error ?? 'measurement failed without a diagnostic'}`);
  else console.log(`${budget.id}: ${budget.verdict} (${budget.actual})`);
}
if (result.results.some(b => b.verdict !== 'within')) process.exitCode = 1;
