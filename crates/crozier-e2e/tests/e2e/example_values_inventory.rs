//! The committed inventory of worked-example values Fern writes that their own
//! schema rejects, `docs/departures/evidence/invalid-example-values/inventory.tsv`.
//!
//! Every golden comparison holds its golden's rows to what it observes, as it
//! holds the departure ledger's: a recording `crozier generate` writes each
//! rejected value at crozier's line ([`crozier::example_values::RECORD_ENV`]),
//! the comparison pairs that line with Fern's through the engine's alignment,
//! and under [`RECORD_ENV`] records the rows for `just departures-ledger` to
//! merge instead of checking them. No second pass over the corpus is made.

use std::collections::{BTreeMap, BTreeSet};
use std::path::Path;

use crozier::departures::Context;
use crozier::example_values::{
    python_value, Disposition, ExampleValue, Mechanism, ValueConstraints, Verdict,
};

use super::departures_ledger::{self, GoldenLedger, Observed};

/// The inventory, relative to the repository root.
pub const INVENTORY: &str = "docs/departures/evidence/invalid-example-values/inventory.tsv";

/// The inventory's first line.
pub const HEADER: &str =
    "golden\tfile\tline\targument\tfern_value\tconstraint\tmechanism\tdisposition";

/// The recipe that regenerates it, in the same pass as the departure ledger.
pub const REGENERATE: &str = "just departures-ledger";

/// The directory a recording run's comparisons write their rows under.
pub const RECORD_ENV: &str = departures_ledger::EXAMPLE_INVENTORY_ENV;

/// One inventory row; rows sort by golden, file, line and argument.
#[derive(Debug, Clone, PartialEq, Eq, PartialOrd, Ord)]
pub struct Row {
    pub golden: String,
    pub file: String,
    pub line: usize,
    pub argument: String,
    pub fern_value: String,
    pub constraint: String,
    pub mechanism: String,
    pub disposition: String,
}

impl Row {
    /// The row as the inventory writes it.
    pub fn render(&self) -> String {
        [
            self.golden.as_str(),
            &self.file,
            &self.line.to_string(),
            &self.argument,
            &self.fern_value,
            &self.constraint,
            &self.mechanism,
            &self.disposition,
        ]
        .join("\t")
    }

    fn parse(line: &str) -> Option<Self> {
        let [golden, file, number, argument, fern_value, constraint, mechanism, disposition] =
            line.split('\t').collect::<Vec<_>>()[..]
        else {
            return None;
        };
        Some(Self {
            golden: golden.to_string(),
            file: file.to_string(),
            line: number.parse().ok().filter(|line| *line > 0)?,
            argument: argument.to_string(),
            fern_value: fern_value.to_string(),
            constraint: constraint.to_string(),
            mechanism: mechanism.to_string(),
            disposition: disposition.to_string(),
        })
    }
}

/// The inventory's rows, or every way its text breaks the format: the header,
/// eight fields per row, a disposition from the vocabulary, a mechanism that is
/// a catalog id or `-`, and rows sorted and unique.
pub fn parse(text: &str) -> Result<Vec<Row>, Vec<String>> {
    let mut lines = text.lines();
    if lines.next() != Some(HEADER) {
        return Err(vec![format!(
            "{INVENTORY}: the first line is not `{HEADER}`"
        )]);
    }
    let mut failures = Vec::new();
    let mut rows: Vec<Row> = Vec::new();
    for line in lines {
        let Some(row) = Row::parse(line) else {
            failures.push(format!(
                "{INVENTORY}: `{line}` is not eight tab-separated fields"
            ));
            continue;
        };
        if Disposition::parse(&row.disposition).is_none() {
            failures.push(format!(
                "{INVENTORY}: `{line}` has no disposition of the vocabulary"
            ));
        }
        if row.mechanism != "-" && Mechanism::parse(&row.mechanism).is_none() {
            failures.push(format!(
                "{INVENTORY}: `{line}` names no mechanism's departure"
            ));
        }
        if rows.last().is_some_and(|last| *last >= row) {
            failures.push(format!("{INVENTORY}: `{line}` is out of order or repeated"));
        }
        rows.push(row);
    }
    if failures.is_empty() {
        Ok(rows)
    } else {
        Err(failures)
    }
}

/// The text of `rows`.
pub fn render(rows: &BTreeSet<Row>) -> String {
    let mut text = format!("{HEADER}\n");
    for row in rows {
        text.push_str(&row.render());
        text.push('\n');
    }
    text
}

/// The committed rows, loaded once per test process.
fn committed() -> &'static [Row] {
    static ROWS: std::sync::OnceLock<Vec<Row>> = std::sync::OnceLock::new();
    ROWS.get_or_init(|| {
        let text = std::fs::read_to_string(crate::repo_root().join(INVENTORY))
            .unwrap_or_else(|error| panic!("{INVENTORY}: {error}"));
        parse(&text).unwrap_or_else(|failures| panic!("{}", failures.join("\n")))
    })
}

/// The directory every `crozier` this process runs records its example
/// values under, one file per output directory.
pub fn records_dir() -> &'static Path {
    static DIR: std::sync::OnceLock<tempfile::TempDir> = std::sync::OnceLock::new();
    DIR.get_or_init(|| tempfile::tempdir().expect("example-value records directory"))
        .path()
}

/// The values a recording `crozier generate` wrote into `out`; empty when it
/// recorded none.
fn recorded(out: &Path) -> Result<Vec<ExampleValue>, String> {
    let path = records_dir().join(crozier::example_values::record_file_name(out));
    let text = match std::fs::read_to_string(&path) {
        Ok(text) => text,
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => return Ok(Vec::new()),
        Err(error) => return Err(format!("{}: {error}", path.display())),
    };
    text.lines()
        .map(|line| {
            ExampleValue::parse(line)
                .ok_or_else(|| format!("{}: `{line}` is not a record", path.display()))
        })
        .collect()
}

/// The Fern line the comparison pairs each crozier line with, by file: the
/// `reference_lines` of the [`crozier::parity::FileComparisonWithOrigins`] a
/// gate already made.
pub type Pairings = BTreeMap<String, Vec<Option<usize>>>;

/// The inventory rows of crozier's tree `out` against the Fern tree
/// `expected_root`: each recorded value in a file `compared` admits, at Fern's
/// line. Fern's line must hold Fern's value; a repaired value must be one
/// `departures` shows its mechanism's rule applied at, which validated it
/// against the source document. A file `pairings` holds is not compared again.
/// `source` is that document, read only for a departure no recorded value backs
/// ([`dropped_example_row`]).
#[allow(clippy::too_many_arguments)] // Each is one half of a comparison its three callers already hold; a struct would only rename them.
pub fn observed_rows(
    ledger: &GoldenLedger,
    context: &Context,
    expected_root: &Path,
    out: &Path,
    departures: &[Observed],
    compared: &dyn Fn(&str) -> bool,
    pairings: &Pairings,
    source: Option<&Path>,
) -> Result<BTreeSet<Row>, Vec<String>> {
    let values = recorded(out).map_err(|error| vec![error])?;
    let mut by_file: BTreeMap<&str, Vec<&ExampleValue>> = BTreeMap::new();
    for value in &values {
        if compared(&value.file) {
            by_file.entry(&value.file).or_default().push(value);
        }
    }
    let mut rows = BTreeSet::new();
    let mut failures = Vec::new();
    let generated_lines: BTreeMap<&str, Vec<String>> = by_file
        .keys()
        .filter_map(|rel| {
            let text = std::fs::read_to_string(out.join(rel)).ok()?;
            Some((*rel, text.split('\n').map(str::to_string).collect()))
        })
        .collect();
    for (rel, values) in by_file {
        let read = |path: std::path::PathBuf| {
            std::fs::read_to_string(&path).map_err(|error| format!("{}: {error}", path.display()))
        };
        let (generated, reference) = match (read(out.join(rel)), read(expected_root.join(rel))) {
            (Ok(generated), Ok(reference)) => (generated, reference),
            (Err(error), _) | (_, Err(error)) => {
                failures.push(format!(
                    "{rel}: a recorded value's file cannot be read: {error}"
                ));
                continue;
            }
        };
        let mapped = match pairings.get(rel) {
            Some(mapped) => std::borrow::Cow::Borrowed(mapped),
            None => match crozier::parity::compare_file_with_origins(
                context, rel, &generated, &reference,
            ) {
                Ok(mapped) => std::borrow::Cow::Owned(mapped.reference_lines),
                Err(error) => {
                    failures.push(format!("{rel}: {error}"));
                    continue;
                }
            },
        };
        let fern_lines: Vec<&str> = reference.split('\n').collect();
        let crozier_lines: Vec<&str> = generated.split('\n').collect();
        for value in values {
            let line = value.line.get();
            // A declared list crozier keeps where Fern writes its placeholder
            // (ruling 2) is no value of Fern's to inventory: the departure on its
            // line already accounts for it. (A declared scalar its schema
            // rejects is repaired instead, below.)
            if value.finding.disposition == Disposition::DeclaredInSpec
                && departures.iter().any(|(file, departure_line, id)| {
                    file == rel
                        && *departure_line == line
                        && id == "declared-example-over-placeholder"
                })
            {
                continue;
            }
            // A repaired list too long for one line, its one item or the first of
            // those `minItems` asks for (Immich's `asset_ids`): the region pairs
            // from its `name=[` opener, the line ahead of the value, with Fern's
            // one line. A second item repeating the first (gatcha-games' two
            // `items`) pairs from that opener too.
            let wrapped = wrapped_list_opener(&crozier_lines, line).filter(|opener| {
                mapped.get(line - 1).copied().flatten().is_none()
                    && (*opener + 2 < line
                        || value.finding.argument.ends_with("[0]")
                        || crozier_lines
                            .get(line)
                            .is_some_and(|close| close.trim() == "],"))
            });
            let paired = wrapped.unwrap_or(line - 1);
            // A value of an argument only crozier's call passes, because the
            // body's schema demands it (`unsatisfied-body-example-arguments`),
            // or of a field only crozier's model holds, because an empty one
            // sends a required query parameter as nothing
            // (`empty-object-query-example`), is no value of Fern's: every
            // line from that departure's to it is crozier's alone, below the
            // line the departure opens on, or the departure opens on the value's
            // own line (the harvester API's `email`).
            if mapped.get(paired).copied().flatten().is_none()
                && departures.iter().any(|(file, departure_line, id)| {
                    file == rel
                        && matches!(
                            id.as_str(),
                            "unsatisfied-body-example-arguments" | "empty-object-query-example"
                        )
                        && *departure_line <= line
                        && (*departure_line + 1..=line)
                            .all(|at| mapped.get(at - 1).copied().flatten().is_none())
                })
            {
                continue;
            }
            // A seeded list that is an item of another opens on a bare `[`
            // its siblings above it also open on, where Fern writes one `[],`
            // each: it pairs with Fern's sibling as many lines below the
            // first sibling's pair as it stands siblings below that sibling
            // (short-io's `[enum-key, value]` pairs).
            let sibling = || {
                let opener = crozier_lines[line - 1];
                if opener.trim() != "[" {
                    return None;
                }
                let indent = opener.len() - opener.trim_start().len();
                let mut count = 0;
                for at in (0..line - 1).rev() {
                    let text = crozier_lines[at];
                    let own = text.len() - text.trim_start().len();
                    if own < indent {
                        return None;
                    }
                    if own > indent || text.trim() != "[" {
                        continue;
                    }
                    count += 1;
                    if let Some(first) = mapped.get(at).copied().flatten() {
                        let target = first + count;
                        let fern = fern_lines.get(target)?;
                        return (fern.len() - fern.trim_start().len() == indent
                            && fern.trim().starts_with('['))
                        .then_some(target);
                    }
                }
                None
            };
            let Some(fern_line) = mapped.get(paired).copied().flatten().or_else(|| {
                (value.finding.mechanism == Some(Mechanism::Array))
                    .then(sibling)
                    .flatten()
            }) else {
                failures.push(format!(
                    "{rel}:{}: the comparison pairs crozier's line holding {} with no Fern line",
                    value.line, value.finding.argument
                ));
                continue;
            };
            // The same argument written last in its call, in a region that spans
            // the call: it pairs with the `)` that ends Fern's shorter call, where
            // Fern writes no value.
            if fern_lines[fern_line].trim() == ")"
                && departures.iter().any(|(file, departure_line, id)| {
                    file == rel
                        && (call_opener(&crozier_lines, line)..=line).contains(departure_line)
                        && id == "unsatisfied-body-example-arguments"
                })
            {
                continue;
            }
            // A declared value its schema rejects, which crozier writes where
            // Fern writes its own valid construction (the apifox lab's empty
            // `bucket`), gives way to that construction: crozier's validated
            // line is Fern's, so Fern wrote no invalid value there.
            // So is any repaired value whose line Fern's tree already holds
            // byte for byte without the value crozier replaced (a
            // hand-written fixture's tree crozier wrote, whose raw
            // `format: email` body crozier repairs): no Fern value stands
            // there to inventory. A list crozier lengthens keeps its opening
            // line, Fern's short value and all, so it stays inventoried.
            let held = |fern: &str| {
                fern_lines[fern_line].contains(fern)
                    || compact(&fern_lines[fern_line..=list_end(&fern_lines, fern_line)].join("\n"))
                        .contains(&compact(fern))
            };
            if value.finding.disposition == Disposition::Repaired
                && fern_lines[fern_line] == crozier_lines[line - 1]
                && (value.finding.mechanism == Some(Mechanism::Declared)
                    || !held(&value.finding.fern))
            {
                continue;
            }
            // An object `unsatisfied-body-example-arguments` gives the fields
            // Fern's own construction leaves out (Mailscript's `Criteria()`,
            // whose `minProperties` is 1) is no value of Fern's either, though
            // the union it is written for accepts no object: the departure on
            // its line accounts for it.
            if value.finding.disposition == Disposition::UnsatisfiableSchema
                && !held(&value.finding.fern)
                && departures.iter().any(|(file, departure_line, id)| {
                    file == rel
                        && *departure_line == line
                        && id == "unsatisfied-body-example-arguments"
                })
            {
                continue;
            }
            // A declared value crozier keeps where Fern writes its own
            // construction (ruling 2), which the schema rejects as well: Fern's
            // value is that construction, which the departure on the line
            // names, and crozier's repair replaces both (the apifox lab's
            // `request_id="X-Request-Id"` beneath `format: uuid`, declared `""`).
            let mut finding = value.finding.clone();
            if finding.mechanism == Some(Mechanism::Declared)
                && !fern_lines[fern_line].contains(&finding.fern)
            {
                let construction = departures.iter().find_map(|(file, departure_line, id)| {
                    Mechanism::parse(id).filter(|mechanism| {
                        file == rel
                            && *departure_line == line
                            && Mechanism::SCALAR.contains(mechanism)
                            && *mechanism != Mechanism::Declared
                    })
                });
                let literal = crozier::departures::differing_literal(
                    fern_lines[fern_line],
                    crozier_lines[line - 1],
                );
                if let (Some(mechanism), Some(literal)) = (construction, literal) {
                    finding.mechanism = Some(mechanism);
                    finding.fern = literal;
                }
            }
            let value = &ExampleValue {
                finding,
                ..(*value).clone()
            };
            if !fern_lines[fern_line].contains(&value.finding.fern)
                && !compact(&fern_lines[fern_line..=list_end(&fern_lines, fern_line)].join("\n"))
                    .contains(&compact(&value.finding.fern))
            {
                failures.push(format!(
                    "{rel}:{}: Fern's line {} does not hold {} for {}",
                    value.line,
                    fern_line + 1,
                    value.finding.fern,
                    value.finding.argument
                ));
                continue;
            }
            // A list's departure stands on the line its added items begin, and
            // a one-line list's covers the items it holds, so a repaired value
            // is accounted for by a rejected-example departure on its line or,
            // for a list, anywhere in its lines.
            let end = if value.finding.mechanism == Some(Mechanism::Array) {
                list_end(&crozier_lines, line - 1) + 1
            } else {
                line
            };
            // A list that is itself an item opens on a bare `[` below the
            // line opening the list that holds it, where a nested list's
            // departure stands.
            let opened = if value.finding.mechanism == Some(Mechanism::Array) {
                opening_line(&crozier_lines, line).min(enclosing_list(&crozier_lines, line))
            } else {
                line
            };
            if value.finding.disposition == Disposition::Repaired
                && !departures.iter().any(|(file, departure_line, id)| {
                    file == rel
                        && ((opened..=end).contains(departure_line)
                            || wrapped.is_some_and(|opener| *departure_line == opener + 1))
                        && (Mechanism::parse(id).is_some()
                            // A path parameter's scalar `anyOf` repaired to
                            // its declared example is that departure's (Supabase's
                            // `branch_id_or_ref`).
                            || id == "anyof-path-param-schema-example"
                                && matches!(
                                    value.finding.constraint,
                                    crozier::example_values::Keyword::AnyOf(_)
                                        | crozier::example_values::Keyword::OneOf(_)
                                ))
                })
            {
                failures.push(format!(
                    "{rel}:{}: crozier writes {} for {}, but no `{}` departure accounts for it \
                     against the source document",
                    value.line,
                    value.finding.crozier,
                    value.finding.argument,
                    value.finding.mechanism.map_or("-", Mechanism::id)
                ));
                continue;
            }
            // A schema crozier calls unsatisfiable is proved so again from the
            // source document: a schema of the argument accepts no value of
            // Fern's value's kind.
            if value.finding.disposition == Disposition::UnsatisfiableSchema
                && !context.admits_nothing(&value.finding.argument, &value.finding.fern)
            {
                failures.push(format!(
                    "{rel}:{}: {} for {} is called unsatisfiable, but no schema the source \
                     document declares for it is shown to accept nothing",
                    value.line, value.finding.fern, value.finding.argument
                ));
                continue;
            }
            rows.insert(Row {
                golden: ledger.owner_of(rel).0.to_string(),
                file: rel.to_string(),
                line: fern_line + 1,
                argument: value.finding.argument.clone(),
                fern_value: value.finding.fern.clone(),
                constraint: value.finding.constraint.to_string(),
                mechanism: value
                    .finding
                    .mechanism
                    .map_or("-", Mechanism::id)
                    .to_string(),
                disposition: value.finding.disposition.as_str().to_string(),
            });
        }
    }
    // And every line a rejected-example departure accounts for holds a
    // repaired value of the inventory: the departure is applied nowhere else.
    for (file, line, id) in departures {
        if !Mechanism::parse(id).is_some_and(|found| Mechanism::REPAIRED.contains(&found))
            || !compared(file)
        {
            continue;
        }
        let backed = values.iter().any(|value| {
            value.file == *file
                && value.finding.disposition == Disposition::Repaired
                && (value.line.get() == *line
                    // The wrapped one-item list above: the departure stands on
                    // the opener, and the value on the next line.
                    || value.line.get() == *line + 1
                        && generated_lines
                            .get(file.as_str())
                            .and_then(|lines| lines.get(*line - 1))
                            .is_some_and(|opener| opener.trim_end().ends_with("=["))
                    || value.finding.mechanism == Some(Mechanism::Array)
                        && generated_lines.get(file.as_str()).is_some_and(|lines| {
                            let lines: Vec<&str> = lines.iter().map(String::as_str).collect();
                            opening_line(&lines, value.line.get()) <= *line
                                // The example's import line, of a model the
                                // seeded list constructs, stands above it.
                                || lines.get(*line - 1).is_some_and(|text| {
                                    text.trim_start().starts_with("from ")
                                        && text.contains(" import ")
                                }) && *line < value.line.get()
                                    && value.line.get() <= *line + 60
                        })
                        && *line <= value.line.get() + 400)
        });
        if backed {
            continue;
        }
        let read = |root: &Path| std::fs::read_to_string(root.join(file)).ok();
        let dropped = read(out).zip(read(expected_root)).and_then(|(own, fern)| {
            let mapped = match pairings.get(file) {
                Some(mapped) => mapped.clone(),
                None => {
                    crozier::parity::compare_file_with_origins(context, file, &own, &fern)
                        .ok()?
                        .reference_lines
                }
            };
            let fern_line = mapped.get(line.checked_sub(1)?).copied().flatten()?;
            let (argument, fern_value, constraint) = (id == Mechanism::Name.id())
                .then(|| {
                    dropped_example(
                        source?,
                        fern.split('\n').nth(fern_line)?,
                        own.split('\n').nth(line - 1)?,
                    )
                })
                .flatten()?;
            Some(Row {
                golden: ledger.owner_of(file).0.to_string(),
                file: file.clone(),
                line: fern_line + 1,
                argument,
                fern_value,
                constraint,
                mechanism: id.clone(),
                disposition: Disposition::Repaired.as_str().to_string(),
            })
        });
        if let Some(row) = dropped {
            rows.insert(row);
        } else {
            failures.push(format!(
                "{file}:{line}: `{id}` is applied where no repaired value of the inventory stands"
            ));
        }
    }
    if failures.is_empty() {
        Ok(rows)
    } else {
        Err(failures)
    }
}

/// The argument, Fern's value and the keyword rejecting it, where Fern drops the
/// declared example of a path parameter it renamed and passes the renamed name
/// (`id_path_param="idPathParam"`). crozier writes the declared example as it
/// writes any other, a value it never repaired and so never recorded; Fern's
/// is proved invalid, and crozier's valid, from the `source` document instead.
fn dropped_example(source: &Path, fern: &str, own: &str) -> Option<(String, String, String)> {
    let fern_value = crozier::departures::differing_literal(fern, own)?;
    let (argument, own_value) = own.trim().trim_end_matches(',').split_once('=')?;
    let (fern_text, own_text) = (python_value(&fern_value)?, python_value(own_value)?);
    let document = crozier::openapi::load(source).ok()?;
    let parameters = document.paths.values().flat_map(|item| {
        item.parameters.iter().chain(
            item.operations()
                .into_iter()
                .flat_map(|(_, operation)| &operation.parameters),
        )
    });
    parameters
        .filter(|parameter| {
            parameter.location == Some(crozier::openapi::ParameterLocation::Path)
                && argument
                    == format!(
                        "{}_path_param",
                        crozier::naming::field_name(&parameter.name)
                    )
                && fern_text == format!("{}PathParam", parameter.name).as_str()
        })
        .find_map(|parameter| {
            let constraints = ValueConstraints::of_parameter(parameter, &document)?;
            let Verdict::Rejected(keyword) = constraints.verdict(&fern_text) else {
                return None;
            };
            (constraints.verdict(&own_text) == Verdict::Accepted).then(|| {
                (
                    argument.to_string(),
                    fern_value.clone(),
                    keyword.to_string(),
                )
            })
        })
}

/// The 1-based line opening the call whose argument is on the 1-based `line`:
/// the nearest line above it indented less. `line` itself where none is.
fn call_opener(lines: &[&str], line: usize) -> usize {
    let indent = |text: &str| text.len() - text.trim_start().len();
    let own = indent(lines[line - 1]);
    (0..line - 1)
        .rev()
        .find(|&at| !lines[at].trim().is_empty() && indent(lines[at]) < own)
        .map_or(line, |at| at + 1)
}

/// The index of the `name=[` opener of the wrapped list whose item is on the
/// 1-based `line`, where that item is the list's first or repeats every item
/// above it.
fn wrapped_list_opener(lines: &[&str], line: usize) -> Option<usize> {
    let item = *lines.get(line.checked_sub(1)?)?;
    let opener = (0..line - 1).rev().find(|&at| lines[at] != item)?;
    lines[opener].trim_end().ends_with("=[").then_some(opener)
}

/// The 1-based line at or above `line` where the lists `line` opens inside
/// begin: each line above whose trimmed text ends with a `[`, a list opening
/// on it whose first item is the list below.
fn opening_line(lines: &[&str], line: usize) -> usize {
    let mut at = line;
    while at >= 2 && lines[at - 2].trim_end().ends_with('[') {
        at -= 1;
    }
    at
}

/// The 1-based line opening the list a bare `[` at `line` is a later item
/// of: the nearest shallower line above it ending with `[` (short-io's
/// second `[enum-key, value]` pair, below `request=[`). `line` itself where
/// it is no such item.
fn enclosing_list(lines: &[&str], line: usize) -> usize {
    let indent = |text: &str| text.len() - text.trim_start().len();
    let Some(text) = lines.get(line - 1).filter(|text| text.trim() == "[") else {
        return line;
    };
    let own = indent(text);
    (1..line)
        .rev()
        .find(|&at| indent(lines[at - 1]) < own)
        .filter(|&at| lines[at - 1].trim_end().ends_with('['))
        .unwrap_or(line)
}

/// `text` with whitespace outside string literals and a comma before a
/// closing bracket dropped: a list spread over lines and its one-line
/// spelling read alike.
fn compact(text: &str) -> String {
    let mut out = String::new();
    let mut quote = None;
    let mut escaped = false;
    for character in text.chars() {
        if let Some(delimiter) = quote {
            out.push(character);
            if escaped {
                escaped = false;
            } else if character == '\\' {
                escaped = true;
            } else if character == delimiter {
                quote = None;
            }
        } else if matches!(character, '"' | '\'') {
            quote = Some(character);
            out.push(character);
        } else if matches!(character, ')' | ']' | '}') && out.ends_with(',') {
            out.pop();
            out.push(character);
        } else if !character.is_whitespace() {
            out.push(character);
        }
    }
    out
}

/// The 0-based line the bracket the line `start` first opens closes on, or
/// `start` when it opens none or never closes.
fn list_end(lines: &[&str], start: usize) -> usize {
    let (mut depth, mut quote, mut escaped, mut opened) = (0usize, None, false, false);
    for (index, line) in lines.iter().enumerate().skip(start) {
        for character in line.chars() {
            if let Some(delimiter) = quote {
                if escaped {
                    escaped = false;
                } else if character == '\\' {
                    escaped = true;
                } else if character == delimiter {
                    quote = None;
                }
                continue;
            }
            match character {
                '"' | '\'' => quote = Some(character),
                '[' | '(' | '{' => {
                    depth += 1;
                    opened = true;
                }
                ']' | ')' | '}' => {
                    depth = depth.saturating_sub(1);
                    if opened && depth == 0 {
                        return index;
                    }
                }
                _ => {}
            }
        }
    }
    start
}

/// Hold `observed`, a comparison's rows over the files `compared` admits, to
/// the committed rows of its goldens: one failure per stale and per
/// unrecorded row. Under [`RECORD_ENV`], record them there instead and pass;
/// a [`departures_ledger::perturbed`] comparison records nothing and passes.
pub fn check(
    ledger: &GoldenLedger,
    observed: &BTreeSet<Row>,
    compared: &dyn Fn(&str) -> bool,
) -> Vec<String> {
    let goldens = ledger.goldens();
    if let Some(dir) = std::env::var_os(RECORD_ENV) {
        if !departures_ledger::recording_eligible() {
            return Vec::new();
        }
        if let Err(error) = departures_ledger::recording_destinations() {
            return vec![error];
        }
        return match record_to(Path::new(&dir), &goldens, observed) {
            Ok(()) => Vec::new(),
            Err(error) => vec![error],
        };
    }
    let expected: BTreeSet<Row> = committed()
        .iter()
        .filter(|row| {
            goldens.iter().any(|(golden, _)| *golden == row.golden)
                && ledger.owner_of(&row.file).0 == row.golden
                && compared(&row.file)
        })
        .cloned()
        .collect();
    let stale = expected.difference(observed).map(|row| {
        format!(
            "{INVENTORY}: `{}` is stale: the comparison no longer finds that value there — \
             regenerate the inventory with `{REGENERATE}` if that is intended",
            row.render()
        )
    });
    let unrecorded = observed.difference(&expected).map(|row| {
        format!(
            "{INVENTORY}: `{}` is unrecorded: the comparison finds that value, but the \
             inventory has no such row — regenerate it with `{REGENERATE}`",
            row.render()
        )
    });
    stale.chain(unrecorded).collect()
}

/// Write `rows` under `dir`, one directory per golden, with an empty record
/// for each of `goldens` the inventory of compared goldens records, so a
/// golden whose values all went away loses its rows at the merge. `dir` must
/// be a [`departures_ledger::scratch_destination`], checked before anything is
/// written.
fn record_to(dir: &Path, goldens: &[(&str, bool)], rows: &BTreeSet<Row>) -> Result<(), String> {
    departures_ledger::scratch_destination(RECORD_ENV, dir)?;
    let mut by_golden: BTreeMap<&str, String> = goldens
        .iter()
        .filter(|(_, known)| *known)
        .map(|(golden, _)| (*golden, String::new()))
        .collect();
    for row in rows {
        if let Some(text) = by_golden.get_mut(row.golden.as_str()) {
            text.push_str(&row.render());
            text.push('\n');
        }
    }
    for (golden, text) in by_golden {
        let target = dir.join(golden.replace('/', "%"));
        std::fs::create_dir_all(&target)
            .map_err(|error| format!("{RECORD_ENV}: {}: {error}", target.display()))?;
        let mut file = tempfile::Builder::new()
            .suffix(".tsv")
            .tempfile_in(&target)
            .map_err(|error| format!("{RECORD_ENV}: {}: {error}", target.display()))?;
        std::io::Write::write_all(&mut file, text.as_bytes())
            .map_err(|error| format!("{RECORD_ENV}: {error}"))?;
        file.keep()
            .map_err(|error| format!("{RECORD_ENV}: {error}"))?;
    }
    Ok(())
}

/// Merge the records under `dir` into `root`'s inventory: each recorded
/// golden's rows become exactly what its comparisons recorded; every other
/// golden keeps its rows. Returns the merged text.
pub fn merge_records(root: &Path, dir: &Path) -> Result<String, String> {
    let text = match std::fs::read_to_string(root.join(INVENTORY)) {
        Ok(text) => text,
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => format!("{HEADER}\n"),
        Err(error) => return Err(format!("{INVENTORY}: {error}")),
    };
    let current = parse(&text).map_err(|failures| failures.join("\n"))?;
    let mut recorded: BTreeMap<String, BTreeSet<Row>> = BTreeMap::new();
    let entries = std::fs::read_dir(dir).map_err(|error| format!("{}: {error}", dir.display()))?;
    for entry in entries {
        let entry = entry.map_err(|error| format!("{}: {error}", dir.display()))?;
        let golden = entry.file_name().to_string_lossy().replace('%', "/");
        let rows = recorded.entry(golden.clone()).or_default();
        let files = std::fs::read_dir(entry.path())
            .map_err(|error| format!("{}: {error}", entry.path().display()))?;
        for file in files {
            let path = file
                .map_err(|error| format!("{}: {error}", entry.path().display()))?
                .path();
            let text = std::fs::read_to_string(&path)
                .map_err(|error| format!("{}: {error}", path.display()))?;
            for line in text.lines() {
                let row = Row::parse(line)
                    .ok_or_else(|| format!("{}: `{line}` is not a row", path.display()))?;
                // A record's directory names the golden whose rows it replaces;
                // a row of another golden would replace the wrong ones.
                if row.golden != *golden {
                    return Err(format!(
                        "{}: `{line}` is a row of {}, recorded under {golden}",
                        path.display(),
                        row.golden
                    ));
                }
                rows.insert(row);
            }
        }
    }
    let mut merged: BTreeSet<Row> = current
        .into_iter()
        .filter(|row| !recorded.contains_key(&row.golden))
        .collect();
    merged.extend(recorded.into_values().flatten());
    Ok(render(&merged))
}

/// `just departures-ledger`'s merge of the inventory: what its recording pass
/// wrote under [`RECORD_ENV`], into the committed inventory.
#[test]
#[ignore = "the inventory's regeneration step; run via `just departures-ledger`"]
fn write_example_values_inventory() {
    let root = crate::repo_root();
    let records =
        std::env::var_os(RECORD_ENV).unwrap_or_else(|| panic!("set {RECORD_ENV} to the records"));
    let merged = merge_records(root, Path::new(&records)).unwrap_or_else(|error| panic!("{error}"));
    parse(&merged).unwrap_or_else(|failures| panic!("{}", failures.join("\n")));
    std::fs::write(root.join(INVENTORY), merged).expect("write the inventory");
}

/// The committed inventory holds to its format, and every golden it names is
/// one the comparisons read: the rows of a golden no comparison reads could
/// never be checked.
#[test]
fn the_inventory_holds_to_its_format_and_names_only_compared_goldens() {
    let root = crate::repo_root();
    let text = std::fs::read_to_string(root.join(INVENTORY)).expect("the inventory");
    let rows = parse(&text).unwrap_or_else(|failures| panic!("{}", failures.join("\n")));
    let ledger = crate::departure_ledger();
    let unread: BTreeSet<&str> = rows
        .iter()
        .map(|row| row.golden.as_str())
        .filter(|golden| !ledger.compares(golden))
        .collect();
    assert!(
        unread.is_empty(),
        "{INVENTORY} names goldens no comparison reads: {unread:?}"
    );
    for row in &rows {
        let named = match Disposition::parse(&row.disposition).expect("parsed") {
            Disposition::Repaired => row.mechanism != "-",
            Disposition::DeclaredInSpec | Disposition::OutOfScopeKeyword => row.mechanism == "-",
            Disposition::ResidualUndecidable
            | Disposition::ResidualUnconstructible
            | Disposition::UnsatisfiableSchema => true,
        };
        assert!(
            named,
            "a repaired row names its mechanism's departure, and a value Fern did not \
             construct names none: `{}`",
            row.render()
        );
    }
}

/// A renamed path parameter's dropped example is a row only where the source
/// document proves it: Fern's value is the renamed name, which the schema
/// rejects, beside a value of crozier's the schema accepts.
#[test]
fn a_dropped_example_is_inventoried_only_as_the_document_proves_it() {
    let source = super::repo_root()
        .join("docs/fern-measurements/worked-examples/spec-pool-departures/openapi.yml");
    let line = |argument: &str, value: &str| format!("    {argument}=\"{value}\",");
    let of = |fern: String, own: String| dropped_example(&source, &fern, &own);
    let ulid = "01G65Z755AFWAKHE12NY0CQ9FH";
    assert_eq!(
        of(
            line("id_path_param", "idPathParam"),
            line("id_path_param", ulid)
        ),
        Some((
            "id_path_param".to_string(),
            "\"idPathParam\"".to_string(),
            "pattern=^[0-7][0-9A-HJKMNP-TV-Z]{25}$".to_string()
        ))
    );
    // Another value of Fern's, an invalid one of crozier's, and an argument
    // that is no renamed path parameter are no such row.
    for (argument, fern, own) in [
        ("id_path_param", "id", ulid),
        ("id_path_param", "idPathParam", "app-1"),
        ("id", "idPathParam", ulid),
    ] {
        assert_eq!(of(line(argument, fern), line(argument, own)), None);
    }
}

/// A repeated item of a wrapped list pairs from the list's opener; one below a
/// different item, or in no list of an argument, does not. An argument belongs to
/// the call opening above it.
#[test]
fn a_value_finds_the_list_and_the_call_that_open_above_it() {
    let lines = [
        "client.create(",
        "    items=[",
        "        \"a\",",
        "        \"a\",",
        "        \"b\",",
        "    ],",
        ")",
    ];
    assert_eq!(wrapped_list_opener(&lines, 3), Some(1));
    assert_eq!(wrapped_list_opener(&lines, 4), Some(1));
    assert_eq!(wrapped_list_opener(&lines, 5), None);
    assert_eq!(wrapped_list_opener(&lines, 2), None);
    assert_eq!(wrapped_list_opener(&lines, 1), None);
    assert_eq!(wrapped_list_opener(&lines, 9), None);
    assert_eq!(call_opener(&lines, 2), 1);
    assert_eq!(call_opener(&lines, 4), 2);
    assert_eq!(call_opener(&lines, 1), 1);
}

#[test]
fn the_inventory_format_refuses_broken_rows() {
    let row = "g\tREADME.md\t3\tid\t\"id\"\tformat=uuid\tschema-rejected-name-example\trepaired";
    assert_eq!(
        parse(&format!("{HEADER}\n{row}\n")).map(|rows| rows.len()),
        Ok(1)
    );
    for (broken, says) in [
        (format!("{row}\textra"), "eight tab-separated fields"),
        (row.replace("\trepaired", "\tfixed"), "no disposition"),
        (
            row.replace("schema-rejected-name-example", "made-up"),
            "names no mechanism",
        ),
        (format!("{row}\n{row}"), "out of order or repeated"),
    ] {
        let failures = parse(&format!("{HEADER}\n{broken}\n")).unwrap_err();
        assert!(
            failures.iter().any(|failure| failure.contains(says)),
            "{failures:?}"
        );
    }
    assert!(parse("golden\tfile\n").is_err());
}

/// A scratch repository whose inventory holds `rows`, after the header.
fn scratch_inventory(rows: &[&str]) -> tempfile::TempDir {
    let root = tempfile::tempdir().expect("scratch repository");
    let path = root.path().join(INVENTORY);
    std::fs::create_dir_all(path.parent().expect("a parent")).expect("mkdir");
    let mut text = format!("{HEADER}\n");
    for row in rows {
        text.push_str(row);
        text.push('\n');
    }
    std::fs::write(path, text).expect("write the inventory");
    root
}

/// Record `rows` for `golden` under `dir`, as a comparison's [`record_to`]
/// does, through that function.
fn record(dir: &Path, golden: &str, rows: &[&str]) {
    let rows: BTreeSet<Row> = rows
        .iter()
        .map(|line| Row::parse(line).expect("a row"))
        .collect();
    record_to(dir, &[(golden, true)], &rows).expect("record");
}

#[test]
fn the_merge_replaces_recorded_goldens_and_keeps_every_other() {
    let kept = "b\tREADME.md\t1\tid\t\"id\"\tformat=uuid\tschema-rejected-name-example\trepaired";
    let stale = "a\tREADME.md\t2\tid\t\"id\"\tformat=uuid\tschema-rejected-name-example\trepaired";
    let fresh = "a\tREADME.md\t3\tid\t\"id\"\tformat=uuid\tschema-rejected-name-example\trepaired";
    let gone = "c\tREADME.md\t4\tid\t\"id\"\tformat=uuid\tschema-rejected-name-example\trepaired";
    let root = scratch_inventory(&[stale, kept, gone]);
    let records = tempfile::tempdir().unwrap();
    // `a` is recorded with a new row, `c` with none, `b` not at all.
    record(records.path(), "a", &[fresh]);
    record(records.path(), "c", &[]);
    let merged = merge_records(root.path(), records.path()).expect("merges");
    assert_eq!(merged, format!("{HEADER}\n{fresh}\n{kept}\n"));
    // A row recorded under another golden's directory, or a line that is no
    // row, is refused rather than merged.
    let misplaced = tempfile::tempdir().unwrap();
    std::fs::create_dir_all(misplaced.path().join("b")).unwrap();
    std::fs::write(misplaced.path().join("b/x.tsv"), format!("{fresh}\n")).unwrap();
    assert!(merge_records(root.path(), misplaced.path())
        .unwrap_err()
        .contains("is a row of a, recorded under b"));
    let broken = tempfile::tempdir().unwrap();
    std::fs::create_dir_all(broken.path().join("a")).unwrap();
    std::fs::write(broken.path().join("a/x.tsv"), "README.md\t3\n").unwrap();
    assert!(merge_records(root.path(), broken.path())
        .unwrap_err()
        .contains("is not a row"));
    // The recovered record merges.
    std::fs::write(broken.path().join("a/x.tsv"), format!("{fresh}\n")).unwrap();
    assert!(merge_records(root.path(), broken.path()).is_ok());
}

/// The inventory's README states the columns and the disposition vocabulary
/// the loader and the recorder use, and the recipe that regenerates it.
#[test]
fn the_documented_inventory_format_is_the_loaders() {
    let readme = std::fs::read_to_string(
        crate::repo_root().join("docs/departures/evidence/invalid-example-values/README.md"),
    )
    .expect("the inventory's README");
    for column in HEADER.split('\t') {
        assert!(
            readme.contains(&format!("| `{column}` |")),
            "the README's column table lacks `{column}`"
        );
    }
    for disposition in Disposition::ALL {
        assert!(
            readme.contains(&format!("- `{}`:", disposition.as_str())),
            "the README does not define the disposition `{}`",
            disposition.as_str()
        );
    }
    // Every keyword and format in scope, and nothing the README calls in
    // scope beyond them.
    for keyword in crozier::example_values::Keyword::NAMES {
        assert!(
            readme.contains(&format!("`{keyword}`")),
            "the README omits `{keyword}`"
        );
    }
    for format in crozier::example_values::Format::ALL {
        assert!(
            readme.contains(&format!("`{}`", format.as_str())),
            "the README omits the `{}` format",
            format.as_str()
        );
    }
    let scope = readme
        .split("A value is rejected when it fails one of these:")
        .nth(1)
        .and_then(|rest| rest.split("Any other keyword").next())
        .expect("the README's in-scope list");
    for spelled in scope.split('`').skip(1).step_by(2) {
        assert!(
            crozier::example_values::Keyword::NAMES.contains(&spelled)
                || crozier::example_values::Format::parse(spelled).is_some()
                || spelled == "true",
            "the README calls `{spelled}` in scope, which crozier does not read"
        );
    }
    assert!(
        readme.contains(REGENERATE),
        "the README does not name `{REGENERATE}`"
    );
    assert!(
        readme.contains(RECORD_ENV),
        "the README does not name `{RECORD_ENV}`"
    );
}

sdk_env_full_schema!("example_values_inventory.rs";
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    the_inventory_holds_to_its_format_and_names_only_compared_goldens,
    a_dropped_example_is_inventoried_only_as_the_document_proves_it,
    a_value_finds_the_list_and_the_call_that_open_above_it,
    the_inventory_format_refuses_broken_rows,
    the_merge_replaces_recorded_goldens_and_keeps_every_other,
    the_documented_inventory_format_is_the_loaders,
);
