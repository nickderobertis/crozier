//! The worked-example values crozier keeps where the certified pair discards a
//! value the API's author declared for a placeholder of its own. Each rule is
//! one `kind: usefulness` entry the 2026-11-01 design review grants:
//!
//! - `declared-example-over-placeholder` (ruling 2, `falsy-property-example`,
//!   and its principle): a parameter's falsy example, a multipart form part's or a header parameter's
//!   declared example, a query parameter example on an operation answering no JSON, a path
//!   parameter's example on an operation whose other path parameter declares an
//!   empty schema, and an enum's declared example member.
//! - `unquoted-timestamp-parameter-example` (ruling 3,
//!   `yaml-timestamp-parameter-example`): a parameter example YAML reads as a
//!   timestamp.
//! - `declared-timestamp-property-example` (ruling 3's principle): a date-time
//!   property's unquoted timestamp in a schema-level object example.
//! - `declared-examples-array-parameter-value` (ruling 5,
//!   `declared-examples-array`): a parameter's value from its schema's
//!   `examples` array or its own `examples` map.
//! - `minimal-worked-call-optional-parameter` (ruling 4, `minimal-worked-call`):
//!   an optional parameter's declared value crozier leaves out of a minimal call.
//!
//! Every rule checks the source document, so a value is admitted only where the
//! document declares exactly the value crozier writes for that argument.

use super::{
    argument_names, example_file, keyword_argument_line, list_argument_at, source_operations,
    visit_source_schemas, Pair,
};
use crate::openapi::{OpenApi, Operation, Parameter, ParameterLocation, Schema};
use serde_json::Value;

/// Fern's date-time placeholder as a worked call writes it.
const FERN_DATETIME: &str = "datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\")";
/// The same placeholder as a wrapped docstring call's string line.
const FERN_DATETIME_WRAPPED: &str = "\"2024-01-15 09:30:00+00:00\",";
/// The certified pair's placeholder for a `format: date` value.
const FERN_DATE: &str = "datetime.date.fromisoformat(\"2023-01-15\")";
/// The same placeholder as a wrapped docstring call's string line.
const FERN_DATE_WRAPPED: &str = "\"2023-01-15\",";

/// Whether `value` is the placeholder the certified pair writes for an argument
/// whose wire name is `wire`: the wire name itself, or a numeric placeholder.
fn placeholder_for(wire: &str, value: &str) -> bool {
    value == format!("{wire:?}")
        || value == format!("{:?}", lower_first(wire))
        || matches!(value, "1" | "1000000" | "1.1" | "True")
}

/// `wire` with its first letter lowered: the pair's fallback writes a header's
/// camelCase name, `referer` for `Referer`.
fn lower_first(wire: &str) -> String {
    let mut characters = wire.chars();
    match characters.next() {
        Some(first) => first.to_lowercase().chain(characters).collect(),
        None => String::new(),
    }
}

/// A schema declaring no type, reference, format, composition, enum, `const`,
/// properties or items (circleci's `schema: {}`); keywords outside that list,
/// which such a schema has no use for, are not read.
fn untyped_unstructured_schema(schema: &Schema) -> bool {
    schema.ty.is_none()
        && schema.reference.is_none()
        && schema.format.is_none()
        && schema.properties.is_empty()
        && schema.items.is_none()
        && schema.all_of.is_none()
        && schema.one_of.is_none()
        && schema.any_of.is_none()
        && schema.enum_values.is_none()
        && schema.const_value.is_none()
}

/// Whether every successful response with content answers something other than
/// JSON (a binary download, a text answer).
fn non_json_success(operation: &Operation) -> bool {
    let mut media = operation
        .responses
        .iter()
        .filter(|(status, _)| status.starts_with('2'))
        .flat_map(|(_, response)| response.content.keys())
        .peekable();
    media.peek().is_some() && media.all(|media| !crate::ir::is_json_like_media_type(media))
}

fn resolve<'a>(source: &'a OpenApi, schema: &'a Schema) -> &'a Schema {
    schema
        .reference
        .as_deref()
        .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
        .and_then(|name| source.components.schemas.get(name))
        .unwrap_or(schema)
}

/// The schema at the end of `schema`'s alias chain, where `schema` is an alias:
/// nothing but a one-`$ref` `allOf` beside annotations (no type, properties,
/// items or alternatives of its own), followed through every alias it names.
fn alias_chain_root<'a>(source: &'a OpenApi, schema: &'a Schema) -> Option<&'a Schema> {
    fn alias(schema: &Schema) -> Option<&Schema> {
        let [member] = schema.all_of.as_deref()? else {
            return None;
        };
        (member.reference.is_some()
            && schema.reference.is_none()
            && schema.ty.is_none()
            && schema.properties.is_empty()
            && schema.items.is_none()
            && schema.one_of.is_none()
            && schema.any_of.is_none()
            && schema.enum_values.is_none())
        .then_some(member)
    }
    let mut root = schema;
    let mut followed = false;
    for _ in 0..8 {
        let Some(member) = alias(root) else { break };
        root = resolve(source, member);
        followed = true;
    }
    followed.then_some(root)
}

/// Whether `keyword` is the argument a parameter is passed as.
fn parameter_keyword(parameter: &Parameter, keyword: &str) -> bool {
    argument_names(&parameter.name, keyword)
        || (parameter.location == Some(ParameterLocation::Header)
            && argument_names(crate::ir::header_param_stem(&parameter.name), keyword))
}

/// One argument whose declared value a rule admits: its wire name and the value
/// the document declares for it.
struct Declared<'a> {
    wire: &'a str,
    value: &'a Value,
    /// The constraint-sized fallback the pair writes for this form part.
    sample: Option<String>,
    /// For a `format: date-time` form part whose schema accepts its declared
    /// example: the instant crozier's worked call passes for it.
    instant: Option<String>,
}

// llmlint: ignore[changed_behavior_has_e2e] A rule-level boundary: its rejections need a reference tree Fern never writes, so its unit tests feed this rule the crafted input, parity.rs's a_difference_no_rule_explains_still_fails_beside_a_departure proves the comparison reports what a rule declines, and the registered corpus rows prove its acceptance through real SDK trees.
/// The declared values ruling 2 and its principle keep (see the module docs).
fn kept_declared_values(source: &OpenApi) -> Vec<Declared<'_>> {
    let mut out = Vec::new();
    for (operation, parameters) in source_operations(source) {
        let empty_path_schema = parameters.iter().any(|parameter| {
            parameter.location == Some(ParameterLocation::Path)
                && parameter
                    .schema
                    .as_ref()
                    .is_some_and(untyped_unstructured_schema)
        });
        let non_json = non_json_success(operation);
        for parameter in &parameters {
            // Ruling 2 itself names a falsy example (`""`, `0`) on any argument,
            // its own or the first of its `examples` map (unicourt's `q`).
            if let Some(value) = first_map_example(parameter).filter(|value| falsy(value)) {
                out.push(Declared {
                    wire: &parameter.name,
                    value,
                    sample: None,
                    instant: None,
                });
            }
            let Some(value) = parameter.example.as_ref() else {
                continue;
            };
            let kept = falsy(value)
                || match parameter.location {
                    Some(ParameterLocation::Header) => true,
                    Some(ParameterLocation::Query) => non_json,
                    Some(ParameterLocation::Path) => empty_path_schema,
                    _ => false,
                };
            if kept {
                out.push(Declared {
                    wire: &parameter.name,
                    value,
                    sample: None,
                    instant: None,
                });
            }
        }
        let Some(body) = operation.request_body.as_ref() else {
            continue;
        };
        for (media, content) in &body.content {
            // An urlencoded form answering no JSON is declined the same way:
            // peach-payments' `checkout_generation_initiate_payment`.
            if !(media.starts_with("multipart/form-data")
                || (non_json && media == "application/x-www-form-urlencoded"))
            {
                continue;
            }
            let Some(schema) = content.schema.as_ref() else {
                continue;
            };
            multipart_examples(source, resolve(source, schema), &mut out, 0);
        }
    }
    out
}

/// A multipart form's parts' declared examples, and those of an object part's
/// own properties (runZero's `importTask.name`): the certified pair writes its
/// placeholder for each.
fn multipart_examples<'a>(
    source: &'a OpenApi,
    schema: &'a Schema,
    out: &mut Vec<Declared<'a>>,
    depth: usize,
) {
    if depth > 4 {
        return;
    }
    for (wire, property) in &schema.properties {
        let property = resolve(source, property);
        // A part declaring an OpenAPI 3.1 `examples` array and no `example`
        // keeps its first entry (Mistral's transcription `model`:
        // `examples: [voxtral-mini-latest, voxtral-mini-2507]`).
        if let Some(value) = property
            .example
            .as_ref()
            .or_else(|| property.examples.first())
        {
            out.push(Declared {
                wire,
                value,
                sample: crate::ir::fallback_string_sample(property.min_length, property.max_length)
                    .map(|sample| format!("{sample:?}")),
                instant: declared_instant(source, property, value),
            });
        }
        if !property.properties.is_empty() {
            multipart_examples(source, property, out, depth + 1);
        }
    }
}

/// The instant a worked call passes for the `format: date-time` schema
/// `property` declaring the example `value`, where the whole schema (its
/// format and any `pattern` or length bound) accepts that example and the
/// instant is not the pair's own placeholder.
fn declared_instant(source: &OpenApi, property: &Schema, value: &Value) -> Option<String> {
    if property.format.as_deref() != Some("date-time") {
        return None;
    }
    let constraints =
        crate::example_values::ValueConstraints::of(property, &source.components.schemas)?;
    if matches!(
        constraints.verdict(value),
        crate::example_values::Verdict::Rejected(_)
    ) {
        return None;
    }
    let instant = crate::emit::datetime_example(value.as_str()?);
    (datetime_call(&instant) != FERN_DATETIME).then_some(instant)
}

/// `instant` respelled in [`FERN_DATETIME`]'s one-line layout, so an instant
/// read from either layout a call writes is compared to the pair's
/// placeholder in a single spelling.
fn datetime_call(instant: &str) -> String {
    format!("datetime.datetime.fromisoformat({instant:?})")
}

/// The instant a `fromisoformat` call passes, in either layout a worked call
/// writes it: one line (`"…T…"`), or a wrapped docstring call compacted
/// (`"… …",`, a space for the `T` and a trailing comma).
fn datetime_call_instant(value: &str) -> Option<String> {
    let literal = value
        .strip_prefix("datetime.datetime.fromisoformat(")?
        .strip_suffix(')')?;
    let literal = literal.strip_suffix(',').unwrap_or(literal);
    let text = literal.strip_prefix('"')?.strip_suffix('"')?;
    (!text.contains(['"', '\\'])).then(|| text.replacen(' ', "T", 1))
}

/// Whether Fern's date-time placeholder `fern_value` stands where crozier's
/// `value` passes the valid example a multipart date-time part named `name`
/// declares (ImmichFrame's `fileCreatedAt`: `2024-01-01T00:00:00.000Z`).
fn multipart_datetime_example(source: &OpenApi, name: &str, fern_value: &str, value: &str) -> bool {
    let (Some(fern_instant), Some(instant)) = (
        datetime_call_instant(fern_value),
        datetime_call_instant(value),
    ) else {
        return false;
    };
    datetime_call(&fern_instant) == FERN_DATETIME
        && kept_declared_values(source).iter().any(|declared| {
            argument_names(declared.wire, name) && declared.instant.as_deref() == Some(&instant)
        })
}

/// Whether a declared value is falsy: `""` or zero.
fn falsy(value: &Value) -> bool {
    value.as_str() == Some("") || value.as_f64() == Some(0.0)
}

/// The first non-null value of a parameter's `examples` map.
fn first_map_example(parameter: &Parameter) -> Option<&Value> {
    parameter
        .examples
        .values()
        .find_map(|example| example.value.as_ref())
}

/// A worked-example argument line only crozier writes, passing an optional
/// parameter's falsy declared example the certified pair leaves out of the
/// call (ruling 2; unicourt's `q=""`).
pub(super) fn kept_falsy_optional_line(pair: &Pair<'_>, crozier: &str) -> bool {
    if !example_file(pair.rel) {
        return false;
    }
    let (Some((_, name, value)), Some(source)) = (
        keyword_argument_line(crozier),
        pair.context.source_document.as_ref(),
    ) else {
        return false;
    };
    source_operations(source)
        .flat_map(|(_, parameters)| parameters)
        .any(|parameter| {
            parameter.required != Some(true)
                && parameter_keyword(parameter, name)
                && parameter
                    .example
                    .as_ref()
                    .or_else(|| first_map_example(parameter))
                    .filter(|declared| falsy(declared))
                    .and_then(crate::ir::example_literal)
                    .as_deref()
                    == Some(value)
        })
}

/// An importer-declined operation's single request body (every successful
/// response answers something other than JSON, so the certified pair's
/// importer builds no example and its fallback writes placeholders): the
/// region where Fern's `request=` holds nothing but placeholders
/// (`{"string": {"key": "value"}}`, `[{"key": "value"}, …]`, `[StoreLine(), …]`)
/// and crozier's holds only values the operation's body examples declare
/// (ihulsbus's ingredient amounts, SeekStorm's documents; ruling 2's principle).
pub(super) fn declared_body_over_fallback(
    pair: &Pair<'_>,
) -> Result<Option<super::Region>, String> {
    if !example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let fern = request_blocks(pair.fern);
    let crozier = request_blocks(pair.crozier);
    if fern.len() != crozier.len() {
        return Ok(None);
    }
    let declared = pair
        .context
        .derived("declined_body_tokens", || declined_body_tokens(source));
    if declared.strings.is_empty() && declared.numbers.is_empty() {
        return Ok(None);
    }
    for (fern_block, crozier_block) in fern.iter().zip(&crozier) {
        let fern_text = pair.fern[fern_block.clone()].join("\n");
        let crozier_text = pair.crozier[crozier_block.clone()].join("\n");
        if fern_text == crozier_text {
            continue;
        }
        let (fern_strings, fern_numbers) = literal_tokens(&fern_text);
        let (strings, numbers) = literal_tokens(&crozier_text);
        // Fern's side holds only placeholders: no keyword argument inside the
        // value, its strings `string`/`key`/`value`, its numbers `1`/`1000000`.
        let fern_value = fern_text.trim_start().trim_start_matches("request=");
        let placeholder = !fern_value.contains('=')
            && fern_strings
                .iter()
                .all(|text| matches!(text.as_str(), "string" | "key" | "value"))
            && fern_numbers
                .iter()
                .all(|number| *number == 1.0 || *number == 1_000_000.0);
        let declared_only = !strings.is_empty() || !numbers.is_empty();
        let declared_only = declared_only
            && strings
                .iter()
                .all(|text| declared.strings.contains(text) || text.parse::<usize>().is_ok())
            && numbers.iter().all(|number| {
                declared
                    .numbers
                    .iter()
                    .any(|known| (known - number).abs() < 1e-9)
            });
        if placeholder && declared_only {
            return Ok(Some(super::Region {
                fern: fern_block.clone(),
                crozier: crozier_block.clone(),
            }));
        }
        return Ok(None);
    }
    Ok(None)
}

/// A call Fern writes empty on one line, `<prefix>()`, where crozier opens it
/// over lines every one of which `admit` accepts (an optional argument a
/// ruling keeps and Fern leaves out), and closes it with `<indent>)`.
fn kept_arguments_call(
    pair: &Pair<'_>,
    admit: &dyn Fn(&Pair<'_>, usize) -> bool,
) -> Option<super::Region> {
    if !example_file(pair.rel) {
        return None;
    }
    pair.fern.iter().enumerate().find_map(|(at, fern)| {
        let opener = fern.strip_suffix("()").map(|head| format!("{head}("))?;
        if !fern.contains("client.") || pair.crozier.contains(fern) {
            return None;
        }
        let indent = &fern[..fern.len() - fern.trim_start().len()];
        let start = pair.crozier.iter().position(|line| *line == opener)?;
        let close = (start + 1..pair.crozier.len())
            .find(|&index| pair.crozier[index] == format!("{indent})"))?;
        (close > start + 1 && (start + 1..close).all(|index| admit(pair, index))).then(|| {
            super::Region {
                fern: at..at + 1,
                crozier: start..close + 1,
            }
        })
    })
}

/// [`kept_arguments_call`] for every line the one-line form admits
/// ([`kept_added_line`]: falsy optional examples, ruling 2, and a required
/// nullable property's declared example), then
/// [`declared_body_over_fallback`]: the `declared-example-over-placeholder`
/// regions.
pub(super) fn declared_example_regions(pair: &Pair<'_>) -> Result<Option<super::Region>, String> {
    if let Some(region) = kept_arguments_call(pair, &|pair, index| {
        pair.crozier
            .get(index)
            .is_some_and(|line| kept_added_line(pair, line))
    }) {
        return Ok(Some(region));
    }
    if let Some(region) = kept_free_form_object_example(pair) {
        return Ok(Some(region));
    }
    if let Some(region) = bracket_array_block(pair, false) {
        return Ok(Some(region));
    }
    if let Some(region) = declared_body_over_fallback(pair)? {
        return Ok(Some(region));
    }
    if let Some(region) = declared_call_over_fallback(pair) {
        return Ok(Some(region));
    }
    Ok(replaced_call_imports(pair))
}

/// The names a `from <module> import a, b` line imports, and its module.
fn imported_names(line: &str) -> Option<(&str, Vec<&str>)> {
    let (module, names) = line.trim().strip_prefix("from ")?.split_once(" import ")?;
    let names: Vec<&str> = names.split(',').map(str::trim).collect();
    names
        .iter()
        .all(|name| super::python_identifier(name))
        .then_some((module, names))
}

/// The lines of the snippet an import at `at` opens: up to the fence or
/// docstring quote closing it.
fn snippet_after<'a, 'l>(lines: &'a [&'l str], at: usize) -> &'a [&'l str] {
    let end = (at + 1..lines.len())
        .find(|&index| {
            let trimmed = lines[index].trim();
            trimmed.starts_with("```") || trimmed == "\"\"\""
        })
        .unwrap_or(lines.len());
    &lines[at + 1..end]
}

/// Once [`declared_call_over_fallback`] has given crozier's snippet Fern's
/// call, its import line still names the classes crozier's declared values
/// built: a pair of `from <module> import …` lines whose names differ only by
/// names crozier's snippet no longer uses and Fern's snippet does. Only in a
/// document whose operations declare examples.
fn replaced_call_imports(pair: &Pair<'_>) -> Option<super::Region> {
    if !example_file(pair.rel) {
        return None;
    }
    let source = pair.context.source_document.as_ref()?;
    let declared = pair.context.derived("operation_example_tokens", || {
        operation_example_tokens(source)
    });
    if declared.strings.is_empty() {
        return None;
    }
    let properties = pair
        .context
        .derived("property_names", || property_names(source));
    let used = |snippet: &[&str], name: &str| {
        snippet.iter().any(|line| {
            line.match_indices(name).any(|(at, _)| {
                let before = line[..at].chars().next_back();
                let after = line[at + name.len()..].chars().next();
                !before.is_some_and(|c| c.is_alphanumeric() || c == '_')
                    && !after.is_some_and(|c| c.is_alphanumeric() || c == '_')
            })
        })
    };
    let ops = pair.alignment();
    let mut index = 0;
    while index < ops.len() {
        if let crate::parity::Op::Equal(..) = ops[index] {
            index += 1;
            continue;
        }
        let (mut removed, mut added) = (Vec::new(), Vec::new());
        while let Some(op) = ops.get(index) {
            match *op {
                crate::parity::Op::Delete(i) => removed.push(i),
                crate::parity::Op::Insert(j) => added.push(j),
                crate::parity::Op::Equal(..) => break,
            }
            index += 1;
        }
        let ([i], [j]) = (removed.as_slice(), added.as_slice()) else {
            continue;
        };
        let (Some((fern_module, fern_names)), Some((module, names))) = (
            imported_names(pair.fern[*i]),
            imported_names(pair.crozier[*j]),
        ) else {
            continue;
        };
        // A reordering alone is no name a replaced call moved.
        let differ = names.iter().any(|name| !fern_names.contains(name))
            || fern_names.iter().any(|name| !names.contains(name));
        if fern_module != module || !differ {
            continue;
        }
        let (fern_snippet, snippet) = (
            snippet_after(pair.fern, *i),
            snippet_after(pair.crozier, *j),
        );
        // Fern's snippet is the fallback: its worked calls pass placeholders.
        let calls = call_blocks(fern_snippet);
        let fallback = calls.iter().any(|(_, block)| {
            !literal_tokens(&fern_snippet[block.clone()].join("\n"))
                .0
                .is_empty()
        }) && calls
            .iter()
            .all(|(_, block)| placeholders_only(&fern_snippet[block.clone()], &properties));
        if !fallback {
            continue;
        }
        let dropped = names
            .iter()
            .filter(|name| !fern_names.contains(name))
            .all(|name| !used(snippet, name));
        let missing = fern_names
            .iter()
            .filter(|name| !names.contains(name))
            .all(|name| used(fern_snippet, name) && used(snippet, name));
        // An import pair another rule's line recogniser explains is its own.
        let other = super::RULE_IDS
            .iter()
            .filter_map(|id| super::rule(id).and_then(|rule| rule.line))
            .any(|rule| rule(pair, pair.fern[*i], pair.crozier[*j]));
        if dropped && missing && !other {
            return Some(super::Region {
                fern: *i..*i + 1,
                crozier: *j..*j + 1,
            });
        }
    }
    None
}

/// Each body property whose wire name ends in `[]` and whose request body
/// example (or first named example) gives it an array of strings: the wire
/// name and those strings.
fn bracket_body_examples(source: &OpenApi) -> Vec<(String, Vec<String>)> {
    let mut out = Vec::new();
    for (operation, _) in source_operations(source) {
        // A body `$ref` the loader has not resolved names its component.
        let body = operation.request_body.as_ref().map(|body| {
            body.reference
                .as_deref()
                .and_then(|reference| reference.strip_prefix("#/components/requestBodies/"))
                .and_then(|name| source.components.request_bodies.get(name))
                .unwrap_or(body)
        });
        for media in body.iter().flat_map(|body| body.content.values()) {
            let example = media.example.as_ref().or_else(|| {
                media
                    .examples
                    .values()
                    .next()
                    .and_then(|example| example.value.as_ref())
            });
            let Some(Value::Object(fields)) = example else {
                continue;
            };
            for (wire, value) in fields {
                let Some(items) = value.as_array().filter(|_| wire.ends_with("[]")) else {
                    continue;
                };
                let strings: Option<Vec<String>> = items
                    .iter()
                    .map(|item| item.as_str().map(str::to_string))
                    .collect();
                if let Some(strings) = strings.filter(|strings| !strings.is_empty()) {
                    out.push((wire.clone(), strings));
                }
            }
        }
    }
    out
}

/// Each keyword argument whose value opens a list, `<kw>=[`, through the line
/// closing it: its keyword and range.
fn list_argument_blocks<'l>(lines: &[&'l str]) -> Vec<(&'l str, std::ops::Range<usize>)> {
    let mut out = Vec::new();
    let mut index = 0;
    while index < lines.len() {
        let Some((keyword, value)) = lines[index].trim_start().split_once('=') else {
            index += 1;
            continue;
        };
        if !(super::python_identifier(keyword) && value.starts_with('[')) {
            index += 1;
            continue;
        }
        let mut depth = 0i32;
        let mut end = index;
        loop {
            depth += bracket_depth(lines[end]);
            if depth <= 0 || end + 1 >= lines.len() {
                break;
            }
            end += 1;
        }
        out.push((keyword, index..end + 1));
        index = end + 1;
    }
    out
}

/// A `[]`-named body property's worked argument: Fern passes its placeholder,
/// the list of its own wire name (`files=["files[]"]`, in reference.md under
/// the undeclared `files_array=`), where crozier passes the array the body
/// example declares under the method's keyword (Uploadcare's
/// `create_files_group`). `renamed` selects the calls whose Fern keyword is
/// the `_array` spelling (`bracket-query-parameter-call-keyword`) or the
/// method's own (`declared-example-over-placeholder`).
fn bracket_array_block(pair: &Pair<'_>, renamed: bool) -> Option<super::Region> {
    if !example_file(pair.rel) {
        return None;
    }
    let source = pair.context.source_document.as_ref()?;
    let declared = pair
        .context
        .derived("bracket_body_examples", || bracket_body_examples(source));
    if declared.is_empty() {
        return None;
    }
    let fern = list_argument_blocks(pair.fern);
    let crozier = list_argument_blocks(pair.crozier);
    // Which differing run of the alignment each line falls in.
    let ops = pair.alignment();
    let (mut fern_run, mut crozier_run) =
        (vec![None; pair.fern.len()], vec![None; pair.crozier.len()]);
    let mut run = 0;
    let mut in_run = false;
    for op in ops.iter() {
        match *op {
            crate::parity::Op::Equal(..) => in_run = false,
            crate::parity::Op::Delete(i) => {
                run += usize::from(!in_run);
                in_run = true;
                fern_run[i] = Some(run);
            }
            crate::parity::Op::Insert(j) => {
                run += usize::from(!in_run);
                in_run = true;
                crozier_run[j] = Some(run);
            }
        }
    }
    let indent = |line: &str| line.len() - line.trim_start().len();
    for (wire, strings) in declared.iter() {
        let name = crate::naming::field_name(wire.trim_end_matches("[]"));
        let fern_keyword = if renamed {
            format!("{name}_array")
        } else {
            name.clone()
        };
        let placeholder = (vec![wire.clone()], Vec::new());
        let declared_items = (strings.clone(), Vec::new());
        for (_, fern_block) in fern.iter().filter(|(keyword, block)| {
            *keyword == fern_keyword
                && fern_run[block.start].is_some()
                && literal_tokens(&pair.fern[block.clone()].join("\n")) == placeholder
        }) {
            let found = crozier.iter().find(|(keyword, block)| {
                *keyword == name
                    && crozier_run[block.start] == fern_run[fern_block.start]
                    && indent(pair.crozier[block.start]) == indent(pair.fern[fern_block.start])
                    && literal_tokens(&pair.crozier[block.clone()].join("\n")) == declared_items
            });
            if let Some((_, crozier_block)) = found {
                return Some(super::Region {
                    fern: fern_block.clone(),
                    crozier: crozier_block.clone(),
                });
            }
        }
    }
    None
}

/// [`bracket_array_block`] where Fern's keyword is the `_array` spelling.
pub(super) fn bracket_array_renamed(pair: &Pair<'_>) -> Result<Option<super::Region>, String> {
    Ok(bracket_array_block(pair, true))
}

/// Every wire name a schema of `source` declares as a property.
fn property_names(source: &OpenApi) -> std::collections::BTreeSet<String> {
    let mut names = std::collections::BTreeSet::new();
    visit_source_schemas(Some(source), &mut |schema| {
        names.extend(schema.properties.keys().cloned());
    });
    names
}

/// Every value an operation declares as an example: each request media type's
/// `example` and named `examples`, and each parameter's `example` and named
/// `examples`, as their strings (object keys included) and numbers.
fn operation_example_tokens(source: &OpenApi) -> DeclaredTokens {
    fn walk(value: &Value, out: &mut DeclaredTokens) {
        match value {
            Value::String(text) => {
                out.strings.insert(text.clone());
            }
            Value::Number(number) => out.numbers.extend(number.as_f64()),
            Value::Array(items) => items.iter().for_each(|item| walk(item, out)),
            Value::Object(fields) => {
                for (key, field) in fields {
                    out.strings.insert(key.clone());
                    walk(field, out);
                }
            }
            _ => {}
        }
    }
    let mut out = DeclaredTokens::default();
    let named = |examples: &indexmap::IndexMap<String, crate::openapi::ParameterExample>| {
        examples
            .values()
            .filter_map(|example| {
                example.value.as_ref().or_else(|| {
                    example
                        .reference
                        .as_deref()
                        .and_then(|reference| reference.strip_prefix("#/components/examples/"))
                        .and_then(|name| source.components.examples.get(name))
                        .and_then(|example| example.value.as_ref())
                })
            })
            .cloned()
            .collect::<Vec<Value>>()
    };
    for (operation, parameters) in source_operations(source) {
        for parameter in parameters {
            parameter
                .example
                .iter()
                .for_each(|value| walk(value, &mut out));
            named(&parameter.examples)
                .iter()
                .for_each(|value| walk(value, &mut out));
        }
        for media in operation
            .request_body
            .iter()
            .flat_map(|body| body.content.values())
        {
            media.example.iter().for_each(|value| walk(value, &mut out));
            named(&media.examples)
                .iter()
                .for_each(|value| walk(value, &mut out));
        }
    }
    out
}

/// Each worked call (`client.….method(` or `await client.….method(`) through
/// the line closing it, keyed by its opening line.
fn call_blocks<'l>(lines: &[&'l str]) -> Vec<(&'l str, std::ops::Range<usize>)> {
    let mut out = Vec::new();
    let mut index = 0;
    while index < lines.len() {
        let line = lines[index];
        let trimmed = line.trim_start();
        let trimmed = trimmed.strip_prefix("await ").unwrap_or(trimmed);
        if !(trimmed.starts_with("client.") && line.ends_with('(')) {
            index += 1;
            continue;
        }
        let mut depth = 0i32;
        let mut end = index;
        loop {
            depth += bracket_depth(lines[end]);
            if depth <= 0 || end + 1 >= lines.len() {
                break;
            }
            end += 1;
        }
        out.push((line, index..end + 1));
        index = end + 1;
    }
    out
}

/// The keywords a call's lines pass.
fn call_keywords<'l>(lines: &[&'l str]) -> std::collections::BTreeSet<&'l str> {
    lines
        .iter()
        .filter_map(|line| line.trim_start().split_once('=').map(|(name, _)| name))
        .collect()
}

/// Whether a call's literals are all the importer fallback's placeholders:
/// strings that are a keyword it passes, a property name or
/// `string`/`key`/`value`, and whole numbers.
fn placeholders_only(lines: &[&str], properties: &std::collections::BTreeSet<String>) -> bool {
    let keywords = call_keywords(lines);
    let (strings, numbers) = literal_tokens(&lines.join("\n"));
    strings.iter().all(|text| {
        matches!(text.as_str(), "string" | "key" | "value")
            || keywords.contains(text.as_str())
            || properties.contains(text)
    }) && numbers.iter().all(|number| number.fract() == 0.0)
}

/// Whether every line the alignment of a call leaves unpaired is one a line
/// rule explains against its counterpart (runs of equal length pair in order)
/// or, crozier's alone, one an added rule explains.
fn explained(
    fern: &[&str],
    crozier: &[&str],
    line: &dyn Fn(&str, &str) -> bool,
    added: &dyn Fn(&str) -> bool,
) -> bool {
    let ops = crate::parity::align_lines(fern, crozier);
    let mut index = 0;
    while index < ops.len() {
        if let crate::parity::Op::Equal(..) = ops[index] {
            index += 1;
            continue;
        }
        let (mut removed, mut inserted) = (Vec::new(), Vec::new());
        while let Some(op) = ops.get(index) {
            match *op {
                crate::parity::Op::Delete(i) => removed.push(i),
                crate::parity::Op::Insert(j) => inserted.push(j),
                crate::parity::Op::Equal(..) => break,
            }
            index += 1;
        }
        let run = if removed.len() == inserted.len() {
            removed
                .iter()
                .zip(&inserted)
                .all(|(&i, &j)| line(fern[i], crozier[j]))
        } else {
            removed.is_empty() && inserted.iter().all(|&j| added(crozier[j]))
        };
        if !run {
            return false;
        }
    }
    true
}

/// An operation whose declared examples the certified pair's importer
/// declines for no reason the document shows (hyperdx's dashboards: its
/// fallback writes `name="name"`, `x=23` from `TileBase.x`'s maximum), where
/// crozier writes the declared values: the whole worked call, when Fern's side
/// holds only placeholders (strings that are a keyword it passes, a property
/// name or `string`/`key`/`value`; whole numbers) and every value of
/// crozier's is one some operation declares. A call whose lines pair one for
/// one under [`declared_example_over_placeholder`] is left to that line rule.
fn declared_call_over_fallback(pair: &Pair<'_>) -> Option<super::Region> {
    if !example_file(pair.rel) {
        return None;
    }
    let source = pair.context.source_document.as_ref()?;
    let fern = call_blocks(pair.fern);
    let crozier = call_blocks(pair.crozier);
    if fern.len() != crozier.len() {
        return None;
    }
    let declared = pair.context.derived("operation_example_tokens", || {
        operation_example_tokens(source)
    });
    if declared.strings.is_empty() {
        return None;
    }
    let properties = pair
        .context
        .derived("property_names", || property_names(source));
    for ((fern_opener, fern_block), (crozier_opener, crozier_block)) in fern.iter().zip(&crozier) {
        if fern_opener != crozier_opener {
            return None;
        }
        let fern_lines = &pair.fern[fern_block.clone()];
        let crozier_lines = &pair.crozier[crozier_block.clone()];
        if fern_lines == crozier_lines {
            continue;
        }
        // A call whose lines another rule explains one for one is that rule's.
        let line_rules: Vec<super::LineRule> = super::RULE_IDS
            .iter()
            .filter_map(|id| super::rule(id).and_then(|rule| rule.line))
            .collect();
        let added_rules: Vec<super::AddedRule> = super::RULE_IDS
            .iter()
            .filter_map(|id| super::rule(id).and_then(|rule| rule.added))
            .collect();
        if explained(
            fern_lines,
            crozier_lines,
            &|f, c| line_rules.iter().any(|rule| rule(pair, f, c)),
            &|c| added_rules.iter().any(|rule| rule(pair, c)),
        ) {
            return None;
        }
        let crozier_text = crozier_lines.join("\n");
        let keywords = call_keywords(fern_lines);
        let placeholder = placeholders_only(fern_lines, &properties);
        let (strings, numbers) = literal_tokens(&crozier_text);
        let declared_only = strings
            .iter()
            .any(|text| !keywords.contains(text.as_str()) && declared.strings.contains(text))
            && strings.iter().all(|text| declared.strings.contains(text))
            && numbers.iter().all(|number| {
                declared
                    .numbers
                    .iter()
                    .any(|known| (known - number).abs() < 1e-9)
            });
        if !(placeholder && declared_only) {
            return None;
        }
        // The last resort: any other rule's region in the file comes first,
        // so a call it accounts for stays its own.
        let others = super::RULE_IDS
            .iter()
            .filter(|id| **id != "declared-example-over-placeholder")
            .filter_map(|id| super::rule(id).and_then(|rule| rule.region))
            .any(|rule| matches!(rule(pair), Ok(Some(_))));
        return (!others).then(|| super::Region {
            fern: fern_block.clone(),
            crozier: crozier_block.clone(),
        });
    }
    None
}

/// The certified pair's placeholder for a free-form object value.
const FREE_FORM_PLACEHOLDER: &str = "{\"key\":\"value\"}";

/// Every keyword argument of a worked call whose value opens a dict,
/// `<name>={`: its name and the lines it spans, one line or an opener
/// through the line closing its braces.
fn dict_argument_blocks<'l>(lines: &[&'l str]) -> Vec<(&'l str, std::ops::Range<usize>)> {
    let mut out = Vec::new();
    let mut index = 0;
    while index < lines.len() {
        let Some((name, _)) = lines[index]
            .trim_start()
            .split_once("={")
            .filter(|(name, _)| super::python_identifier(name))
        else {
            index += 1;
            continue;
        };
        let mut depth = 0i32;
        let mut end = index;
        loop {
            depth += bracket_depth(lines[end]);
            if depth <= 0 || end + 1 >= lines.len() {
                break;
            }
            end += 1;
        }
        out.push((name, index..end + 1));
        index = end + 1;
    }
    out
}

/// A Python literal's text with every whitespace character outside its
/// string literals removed, and each trailing comma before a closing bracket:
/// one spelling for the one-line and the wrapped forms of a value.
pub(super) fn compact_literal(text: &str) -> String {
    let mut out = String::with_capacity(text.len());
    let mut quote = None;
    let mut escaped = false;
    for character in text.chars() {
        match quote {
            Some(delimiter) => {
                out.push(character);
                if escaped {
                    escaped = false;
                } else if character == '\\' {
                    escaped = true;
                } else if character == delimiter {
                    quote = None;
                }
            }
            None if character.is_whitespace() => {}
            None => {
                if matches!(character, '}' | ']' | ')') && out.ends_with(',') {
                    out.pop();
                }
                if character == '"' || character == '\'' {
                    quote = Some(character);
                }
                out.push(character);
            }
        }
    }
    out
}

/// Every property whose schema is a free-form object (`type: object`, no
/// properties, composition or additional-properties schema), or a map of one
/// scalar type, declaring an OpenAPI 3.1 `examples` array whose first entry is
/// an object (every value of the scalar type, for a map): its wire name, that
/// entry, which crozier writes, and the placeholder the certified pair writes
/// instead, `{"key": "value"}` (`{"key": True}` for a map of booleans).
fn free_form_object_examples(source: &OpenApi) -> Vec<(String, Value, String)> {
    let mut out = Vec::new();
    visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            let object = property
                .ty
                .as_ref()
                .and_then(crate::openapi::TypeField::primary)
                == Some("object")
                && property.reference.is_none()
                && property.properties.is_empty()
                && property.all_of.is_none()
                && property.one_of.is_none()
                && property.any_of.is_none();
            let Some(first) = property.examples.first().and_then(Value::as_object) else {
                continue;
            };
            let placeholder = match &property.additional_properties {
                Some(crate::openapi::AdditionalProperties::Schema(values)) => {
                    map_value_placeholder(values)
                        .filter(|(_, admits)| first.values().all(admits))
                        .map(|(placeholder, _)| format!("{{\"key\":{placeholder}}}"))
                }
                _ => Some(FREE_FORM_PLACEHOLDER.to_string()),
            };
            if let (true, Some(placeholder)) = (object, placeholder) {
                out.push((wire.clone(), Value::Object(first.clone()), placeholder));
            }
        }
    });
    out
}

/// Whether a JSON value is of a map's one scalar value type.
type ValueTest = fn(&Value) -> bool;

/// The placeholder the certified pair writes for a map value of one scalar
/// type, and whether a JSON value is of that type.
fn map_value_placeholder(values: &Schema) -> Option<(&'static str, ValueTest)> {
    let plain = values.reference.is_none()
        && values.enum_values.is_none()
        && values.const_value.is_none()
        && values.format.is_none()
        && values.pattern.is_none();
    if !plain {
        return None;
    }
    match values
        .ty
        .as_ref()
        .and_then(crate::openapi::TypeField::primary)?
    {
        "boolean" => Some(("True", Value::is_boolean)),
        "string" if values.min_length.is_none() && values.max_length.is_none() => {
            Some(("\"value\"", Value::is_string))
        }
        _ => None,
    }
}

/// A worked call's free-form object argument (n8n's credential `data`,
/// workflow `connections`) where Fern writes its `{"key": "value"}`
/// placeholder and crozier the property's declared `examples[0]`, on one line
/// or wrapped: ruling 2's declared value over a synthesized placeholder.
fn kept_free_form_object_example(pair: &Pair<'_>) -> Option<super::Region> {
    if !example_file(pair.rel) {
        return None;
    }
    let source = pair.context.source_document.as_ref()?;
    let fern = dict_argument_blocks(pair.fern);
    let crozier = dict_argument_blocks(pair.crozier);
    if fern.len() != crozier.len() {
        return None;
    }
    let declared = pair.context.derived("free_form_object_examples", || {
        free_form_object_examples(source)
    });
    if declared.is_empty() {
        return None;
    }
    let value_of = |lines: &[&str], range: &std::ops::Range<usize>| {
        let text = compact_literal(&lines[range.clone()].join("\n"));
        let (_, value) = text.split_once('=')?;
        Some(value.trim_end_matches(',').to_string())
    };
    fern.iter()
        .zip(&crozier)
        .find_map(|((fern_name, fern_range), (name, range))| {
            if fern_name != name || pair.fern[fern_range.clone()] == pair.crozier[range.clone()] {
                return None;
            }
            let indent = |line: &str| line.len() - line.trim_start().len();
            if indent(pair.fern[fern_range.start]) != indent(pair.crozier[range.start]) {
                return None;
            }
            let fern_value = value_of(pair.fern, fern_range)?;
            let value = value_of(pair.crozier, range)?;
            declared
                .iter()
                .any(|(wire, example, placeholder)| {
                    argument_names(wire, name)
                        && fern_value == *placeholder
                        && crate::ir::example_literal(example)
                            .is_some_and(|literal| compact_literal(&literal) == value)
                })
                .then(|| super::Region {
                    fern: fern_range.clone(),
                    crozier: range.clone(),
                })
        })
}

/// [`kept_arguments_call`] for `text-response-optional-query-examples`.
/// Driven by `comparison_rules.rs`
/// `a_text_answers_optional_queries_pass_their_components_examples`.
pub(super) fn text_response_call(pair: &Pair<'_>) -> Result<Option<super::Region>, String> {
    Ok(kept_arguments_call(pair, &|pair, index| {
        pair.crozier
            .get(index)
            .is_some_and(|line| super::text_response_optional_query_examples(pair, line))
    }))
}

/// [`kept_arguments_call`] for optional timestamp examples (ruling 3).
pub(super) fn unquoted_timestamp_call(pair: &Pair<'_>) -> Result<Option<super::Region>, String> {
    Ok(kept_arguments_call(pair, &|pair, index| {
        unquoted_timestamp_parameter_line(pair, index)
    }))
}

/// The string and number values (keys included) every request body example
/// of an importer-declined operation declares.
#[derive(Default)]
struct DeclaredTokens {
    strings: std::collections::BTreeSet<String>,
    numbers: Vec<f64>,
}

fn declined_body_tokens(source: &OpenApi) -> DeclaredTokens {
    fn walk(value: &Value, out: &mut DeclaredTokens) {
        match value {
            Value::String(text) => {
                out.strings.insert(text.clone());
            }
            Value::Number(number) => out.numbers.extend(number.as_f64()),
            Value::Array(items) => items.iter().for_each(|item| walk(item, out)),
            Value::Object(fields) => {
                for (key, field) in fields {
                    out.strings.insert(key.clone());
                    walk(field, out);
                }
            }
            _ => {}
        }
    }
    let mut out = DeclaredTokens::default();
    for (operation, _) in source_operations(source) {
        if !non_json_success(operation) {
            continue;
        }
        let Some(body) = operation.request_body.as_ref() else {
            continue;
        };
        for media in body.content.values() {
            media.example.iter().for_each(|value| walk(value, &mut out));
            for example in media.examples.values() {
                example.value.iter().for_each(|value| walk(value, &mut out));
            }
        }
    }
    out
}

/// Each `request=` argument of a worked call, as the range of lines it spans:
/// one line, or an opener through the line closing its brackets.
fn request_blocks(lines: &[&str]) -> Vec<std::ops::Range<usize>> {
    let mut out = Vec::new();
    let mut index = 0;
    while index < lines.len() {
        let line = lines[index];
        if !line.trim_start().starts_with("request=") {
            index += 1;
            continue;
        }
        let mut depth = 0i32;
        let mut end = index;
        loop {
            depth += bracket_depth(lines[end]);
            if depth <= 0 || end + 1 >= lines.len() {
                break;
            }
            end += 1;
        }
        out.push(index..end + 1);
        index = end + 1;
    }
    out
}

/// The net bracket depth a line opens, outside string literals.
fn bracket_depth(line: &str) -> i32 {
    let mut depth = 0;
    let mut quote = None;
    let mut escaped = false;
    for character in line.chars() {
        match quote {
            Some(delimiter) => {
                if escaped {
                    escaped = false;
                } else if character == '\\' {
                    escaped = true;
                } else if character == delimiter {
                    quote = None;
                }
            }
            None => match character {
                '"' | '\'' => quote = Some(character),
                '[' | '{' | '(' => depth += 1,
                ']' | '}' | ')' => depth -= 1,
                _ => {}
            },
        }
    }
    depth
}

/// The string and number literals of the Python a worked-example `request=`
/// region writes: each quoted string with its escapes decoded (`\n`, `\t`,
/// `\r`, `\xHH`, `\uHHHH`, and a backslash before any other character
/// kept, as Python keeps it), and each decimal number with its unary `-` sign
/// and exponent. Names, keywords and operators are skipped; it reads only what
/// [`declared_body_over_fallback`] compares against a body's declared values,
/// never Python beyond the literals crozier and Fern write there.
pub(super) fn literal_tokens(text: &str) -> (Vec<String>, Vec<f64>) {
    let mut strings = Vec::new();
    let mut numbers = Vec::new();
    let chars: Vec<char> = text.chars().collect();
    let mut index = 0;
    while index < chars.len() {
        let character = chars[index];
        if character == '"' || character == '\'' {
            let (value, next) = string_literal(&chars, index + 1, character);
            strings.push(value);
            index = next;
            continue;
        }
        let operand_before = index > 0
            && (chars[index - 1].is_alphanumeric()
                || matches!(chars[index - 1], '_' | ')' | ']' | '.'));
        let signed = character == '-'
            && chars.get(index + 1).is_some_and(char::is_ascii_digit)
            && !operand_before;
        if (character.is_ascii_digit() && !operand_before) || signed {
            let start = index;
            index += 1;
            while index < chars.len() && (chars[index].is_ascii_digit() || chars[index] == '.') {
                index += 1;
            }
            if matches!(chars.get(index), Some('e' | 'E')) {
                let digits = match chars.get(index + 1) {
                    Some('+' | '-') => index + 2,
                    _ => index + 1,
                };
                if chars.get(digits).is_some_and(char::is_ascii_digit) {
                    index = digits;
                    while index < chars.len() && chars[index].is_ascii_digit() {
                        index += 1;
                    }
                }
            }
            let literal: String = chars[start..index].iter().collect();
            numbers.extend(literal.parse::<f64>().ok());
            continue;
        }
        index += 1;
    }
    (strings, numbers)
}

/// The decoded body of a string literal opened just before `index` by
/// `delimiter`, and the index after its closing delimiter.
fn string_literal(chars: &[char], mut index: usize, delimiter: char) -> (String, usize) {
    let hex = |digits: &[char]| -> Option<char> {
        let text: String = digits.iter().collect();
        u32::from_str_radix(&text, 16).ok().and_then(char::from_u32)
    };
    let mut value = String::new();
    while index < chars.len() && chars[index] != delimiter {
        if chars[index] != '\\' || index + 1 >= chars.len() {
            value.push(chars[index]);
            index += 1;
            continue;
        }
        let escape = chars[index + 1];
        index += 2;
        let width = match escape {
            'x' => 2,
            'u' => 4,
            _ => 0,
        };
        if width > 0 {
            if let Some(decoded) = chars.get(index..index + width).and_then(hex) {
                value.push(decoded);
                index += width;
                continue;
            }
        }
        match escape {
            'n' => value.push('\n'),
            't' => value.push('\t'),
            'r' => value.push('\r'),
            '\\' | '\'' | '"' => value.push(escape),
            other => {
                value.push('\\');
                value.push(other);
            }
        }
    }
    (value, index + 1)
}

/// `declared-example-over-placeholder`: a worked-example argument line where
/// Fern writes its placeholder and crozier the value ruling 2 keeps.
pub(super) fn declared_example_over_placeholder(
    pair: &Pair<'_>,
    fern: &str,
    crozier: &str,
) -> bool {
    if !example_file(pair.rel) {
        return false;
    }
    if declared_enum_member(pair, fern, crozier) || kept_wrapped_list(pair, fern, crozier) {
        return true;
    }
    // The string line of a wrapped `fromisoformat` call, which names no
    // argument: any multipart date-time part's declared instant.
    if fern.trim_start() == FERN_DATETIME_WRAPPED {
        let indent = &fern[..fern.len() - fern.trim_start().len()];
        return pair.context.source_document.as_ref().is_some_and(|source| {
            kept_declared_values(source).iter().any(|declared| {
                declared.instant.as_deref().is_some_and(|instant| {
                    crozier == format!("{indent}{:?},", instant.replacen('T', " ", 1))
                })
            })
        });
    }
    let (Some((fern_indent, fern_name, fern_value)), Some((indent, name, value))) =
        (keyword_argument_line(fern), keyword_argument_line(crozier))
    else {
        return false;
    };
    if fern_indent != indent || fern_name != name || fern_value == value {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    if multipart_datetime_example(source, name, fern_value, value) {
        return true;
    }
    if fern_value == "None" {
        return required_nullable_example(source, name, value);
    }
    if fern_value == "{\"key\": \"value\"}" && restated_parent_example(source, name, value) {
        return true;
    }
    kept_value(source, name, fern_value, value)
}

/// Whether `value` is the scalar example an `allOf` parent declares, inside
/// its own `allOf`, for a property passed as `name` that a sibling inline
/// member restates without a type (nexmo-messages' SMS body restates `Text`'s
/// `text: {type: string, example: …}` with a description alone): the certified
/// pair types the field unknown and writes `{"key": "value"}`, which the
/// parent's string rejects, where crozier passes the declared string.
fn restated_parent_example(source: &OpenApi, name: &str, value: &str) -> bool {
    let mut found = false;
    visit_source_schemas(Some(source), &mut |schema| {
        let Some(members) = schema.all_of.as_deref() else {
            return;
        };
        for member in members.iter().filter(|member| member.reference.is_none()) {
            for (wire, restated) in &member.properties {
                if found
                    || !argument_names(wire, name)
                    || restated.ty.is_some()
                    || restated.reference.is_some()
                    || restated.example.is_some()
                {
                    continue;
                }
                found = members
                    .iter()
                    .filter(|parent| parent.reference.is_some())
                    .map(|parent| resolve(source, parent))
                    .flat_map(|parent| parent.all_of.iter().flatten())
                    .filter_map(|nested| nested.properties.get(wire))
                    .filter_map(|declared| declared.example.as_ref())
                    .any(|declared| spells(declared, value));
            }
        }
    });
    found
}

/// Whether `value` is the OpenAPI 3.1 `examples[0]` of a required property
/// passed as `name` whose schema admits `null` and declares no `example`
/// (Mistral's `ChatCompletionRequest.model`, `anyOf: [string, null]`,
/// `examples: [mistral-small-latest]`): the certified pair reads no value from
/// that array, so `reference.md` passes `None` and the docstrings leave the
/// argument out, where crozier passes the declared value.
fn required_nullable_example(source: &OpenApi, name: &str, value: &str) -> bool {
    let mut found = false;
    visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            if found || !schema.required.iter().any(|required| required == wire) {
                continue;
            }
            let property = resolve(source, property);
            let nullable = property.nullable == Some(true)
                || property
                    .any_of
                    .iter()
                    .chain(&property.one_of)
                    .flatten()
                    .any(|member| {
                        member
                            .ty
                            .as_ref()
                            .and_then(crate::openapi::TypeField::primary)
                            == Some("null")
                    });
            found = nullable
                && property.example.is_none()
                && argument_names(wire, name)
                && property
                    .examples
                    .first()
                    .and_then(crate::ir::example_literal)
                    .as_deref()
                    == Some(value);
        }
    });
    found
}

/// A docstring argument line only crozier writes: a kept falsy optional
/// parameter example ([`kept_falsy_optional_line`]), or a required nullable
/// property's declared `examples[0]` ([`required_nullable_example`]), which
/// the certified pair's docstring leaves out.
pub(super) fn kept_added_line(pair: &Pair<'_>, crozier: &str) -> bool {
    kept_falsy_optional_line(pair, crozier)
        || pair.rel.ends_with("client.py")
            && keyword_argument_line(crozier).is_some_and(|(_, name, value)| {
                pair.context
                    .source_document
                    .as_ref()
                    .is_some_and(|source| required_nullable_example(source, name, value))
            })
}

/// Whether `value` is a kept declared value of the argument `name`, beside
/// Fern's placeholder `fern_value` for it.
fn kept_value(source: &OpenApi, name: &str, fern_value: &str, value: &str) -> bool {
    let kept = |wire: &str, declared: &Value| {
        (argument_names(wire, name) || argument_names(crate::ir::header_param_stem(wire), name))
            && placeholder_for(wire, fern_value)
            && spells(declared, value)
    };
    kept_declared_values(source).iter().any(|declared| {
        kept(declared.wire, declared.value)
            || declared.sample.as_deref() == Some(fern_value)
                && argument_names(declared.wire, name)
                && crate::ir::example_literal(declared.value).as_deref() == Some(value)
    }) || union_property_examples(source)
        .iter()
        .any(|(wire, declared)| kept(wire, declared))
}

/// Whether `value` writes the declared value: its literal, or for a whole
/// number the docstring writer's float spelling of it (Better Stack's
/// `expiresInDays`, an `anyOf` of number enums exampled `90`, is `90` in
/// `reference.md` and `90.0` in the `client.py` docstrings).
fn spells(declared: &Value, value: &str) -> bool {
    let Some(literal) = crate::ir::example_literal(declared) else {
        return false;
    };
    literal == value || declared.is_i64() && format!("{literal}.0") == value
}

/// Every property whose schema is a `oneOf` or `anyOf` and declares its own
/// `example` (guardian's `filterValue`, `oneOf: [string, array of string]`
/// exampled `[type]`), which the certified pair works as its first
/// alternative's placeholder: the union-typed sub-rule of example-value-source.
fn union_property_examples(source: &OpenApi) -> Vec<(String, Value)> {
    let mut out = Vec::new();
    visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            if property.one_of.is_some() || property.any_of.is_some() {
                if let Some(example) = &property.example {
                    out.push((wire.clone(), example.clone()));
                }
            }
        }
    });
    out
}

/// The opener of a wrapped list crozier writes for a kept union-typed value,
/// `<name>=[`, beside Fern's one-line placeholder: the list it opens (read from
/// crozier's lines) must be the declared example.
fn kept_wrapped_list(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    let (Some((fern_indent, fern_name, fern_value)), Some(source)) = (
        keyword_argument_line(fern),
        pair.context.source_document.as_ref(),
    ) else {
        return false;
    };
    let Some(name) = crozier
        .strip_prefix(fern_indent)
        .and_then(|rest| rest.strip_suffix("=["))
        .filter(|name| *name == fern_name)
    else {
        return false;
    };
    pair.crozier.iter().enumerate().any(|(at, line)| {
        *line == crozier
            && list_argument_at(pair.crozier, at).is_some_and(|(_, items)| {
                kept_value(source, name, fern_value, &format!("[{}]", items.join(", ")))
            })
    })
}

/// An item or the closer of a wrapped list [`kept_wrapped_list`] admits, the
/// lines only crozier writes.
pub(super) fn kept_wrapped_list_line(pair: &Pair<'_>, at: usize) -> bool {
    if !example_file(pair.rel)
        || pair
            .crozier
            .get(at)
            .is_some_and(|line| line.ends_with("=["))
    {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    list_argument_at(pair.crozier, at).is_some_and(|(name, items)| {
        let value = format!("[{}]", items.join(", "));
        union_property_examples(source)
            .iter()
            .any(|(wire, declared)| {
                argument_names(wire, name)
                    && crate::ir::example_literal(declared).as_deref() == Some(value.as_str())
            })
    })
}

/// The enum schemas declaring an `example` other than their first member: the
/// class name, the first value and the declared one.
fn enum_examples(source: &OpenApi) -> Vec<(String, &str, &str)> {
    source
        .components
        .schemas
        .iter()
        .filter_map(|(name, schema)| {
            let values = schema.enum_values.as_ref()?;
            let first = values.first()?.as_str()?;
            let declared = schema.example.as_ref()?.as_str()?;
            (declared != first && values.iter().any(|value| value.as_str() == Some(declared)))
                .then(|| (crate::naming::class_name(name), first, declared))
        })
        .collect()
}

/// The enum half of `declared-example-over-placeholder` (example-enum-member,
/// ruling 2's principle): a list item naming an enum's first member where
/// crozier names the member its schema declares as its example, in either enum
/// mode, on its own line or as a one-line `<name>=[<item>],`.
fn declared_enum_member(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let strip = |line: &str| -> Option<(String, String)> {
        let trimmed = line.trim_start();
        let indent = line[..line.len() - trimmed.len()].to_string();
        if let Some((name, value)) = trimmed
            .strip_suffix("],")
            .and_then(|rest| rest.split_once("=["))
        {
            return Some((format!("{indent}{name}"), value.to_string()));
        }
        Some((indent, trimmed.trim_end_matches(',').to_string()))
    };
    let (Some((fern_prefix, fern_item)), Some((prefix, item))) = (strip(fern), strip(crozier))
    else {
        return false;
    };
    fern_prefix == prefix
        && enum_examples(source)
            .iter()
            .any(|(class, first, declared)| {
                let member = |value: &str| crate::naming::enum_member_name(value);
                (fern_item == format!("{class}.{}", member(first))
                    && item == format!("{class}.{}", member(declared)))
                    || (fern_item == format!("{first:?}") && item == format!("{declared:?}"))
            })
}

/// A parameter's declared values that YAML reads as timestamps: its own
/// `example`, else its (referenced) schema's `example` or first `examples`
/// entry, each only where the document writes it unquoted.
fn unquoted_timestamps<'a>(source: &'a OpenApi, parameter: &'a Parameter) -> Option<&'a str> {
    let unquoted = source.yaml_unquoted_timestamps.as_ref()?;
    let declared = parameter
        .example
        .as_ref()
        .or_else(|| first_map_example(parameter))
        .or_else(|| {
            let schema = resolve(source, parameter.schema.as_ref()?);
            schema.example.as_ref().or_else(|| schema.examples.first())
        })?;
    declared
        .as_str()
        .filter(|value| unquoted.contains(*value))
        .filter(|value| crate::emit::yaml_resolves_as_timestamp(value))
}

/// The ways crozier writes the declared timestamp `value`: a string argument,
/// a one-line `fromisoformat` call, and the string line of a wrapped one.
fn timestamp_spellings(value: &str) -> [String; 3] {
    let iso = crate::emit::datetime_example(value);
    [
        format!("{value:?}"),
        format!("datetime.datetime.fromisoformat({iso:?})"),
        format!("{:?},", iso.replacen('T', " ", 1)),
    ]
}

/// [`timestamp_spellings`] for a `format: date` value.
fn date_spellings(value: &str) -> [String; 3] {
    [
        format!("{value:?}"),
        format!("datetime.date.fromisoformat({value:?})"),
        format!("{value:?},"),
    ]
}

/// What a timestamp parameter's schema types its value as.
#[derive(Clone, Copy)]
enum TimestampKind {
    /// `format: date`.
    Date,
    /// Any other: a date-time, or a string.
    DateTime,
}

/// A parameter whose declared example YAML reads as a timestamp, from which
/// each side's spelling follows.
struct TimestampParameter<'a> {
    parameter: &'a Parameter,
    kind: TimestampKind,
    /// The declared value.
    value: &'a str,
}

impl TimestampParameter<'_> {
    /// The constructor a wrapped call opens with.
    fn opener(&self) -> &'static str {
        match self.kind {
            TimestampKind::Date => "=datetime.date.fromisoformat(",
            TimestampKind::DateTime => "=datetime.datetime.fromisoformat(",
        }
    }

    /// Fern's placeholder for the parameter's type, on one line and wrapped.
    fn placeholders(&self) -> [&'static str; 2] {
        match self.kind {
            TimestampKind::Date => [FERN_DATE, FERN_DATE_WRAPPED],
            TimestampKind::DateTime => [FERN_DATETIME, FERN_DATETIME_WRAPPED],
        }
    }

    /// Crozier's spellings of the declared value.
    fn spellings(&self) -> [String; 3] {
        match self.kind {
            TimestampKind::Date => date_spellings(self.value),
            TimestampKind::DateTime => timestamp_spellings(self.value),
        }
    }
}

/// Every parameter carrying an unquoted timestamp example, with it.
/// Driven by `comparison_rules.rs`
/// `an_unquoted_date_parameter_keeps_its_declared_date`.
fn timestamp_parameters(source: &OpenApi) -> Vec<TimestampParameter<'_>> {
    source_operations(source)
        .flat_map(|(_, parameters)| parameters)
        .filter_map(|parameter| {
            let value = unquoted_timestamps(source, parameter)?;
            let date = crate::example_values::full_date(value)
                && parameter.schema.as_ref().is_some_and(|schema| {
                    resolve(source, schema).format.as_deref() == Some("date")
                });
            Some(TimestampParameter {
                parameter,
                kind: if date {
                    TimestampKind::Date
                } else {
                    TimestampKind::DateTime
                },
                value,
            })
        })
        .collect()
}

/// `unquoted-timestamp-parameter-example`: Fern's placeholder line beside
/// crozier's line passing the timestamp the document declares.
pub(super) fn unquoted_timestamp_parameter_example(
    pair: &Pair<'_>,
    fern: &str,
    crozier: &str,
) -> bool {
    if !example_file(pair.rel) {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let parameters = timestamp_parameters(source);
    // The string line of a wrapped `fromisoformat` call.
    if [FERN_DATE_WRAPPED, FERN_DATETIME_WRAPPED].contains(&fern.trim_start()) {
        let indent = &fern[..fern.len() - fern.trim_start().len()];
        return parameters.iter().any(|declared| {
            declared.placeholders()[1] == fern.trim_start()
                && crozier == format!("{indent}{}", declared.spellings()[2])
        });
    }
    let (Some((fern_indent, fern_name, fern_value)), Some((indent, name, value))) =
        (keyword_argument_line(fern), keyword_argument_line(crozier))
    else {
        return false;
    };
    if fern_indent != indent || fern_name != name || fern_value == value {
        return false;
    }
    parameters.iter().any(|declared| {
        parameter_keyword(declared.parameter, name)
            && (fern_value == declared.placeholders()[0]
                || fern_value == format!("{:?}", declared.parameter.name))
            && declared.spellings()[..2]
                .iter()
                .any(|spelled| spelled == value)
    })
}

/// The lines only crozier writes for an optional parameter whose timestamp
/// example Fern drops: `<name>=<value>,`, the three lines of a wrapped
/// `fromisoformat` call, and the `import datetime` it needs.
pub(super) fn unquoted_timestamp_parameter_line(pair: &Pair<'_>, at: usize) -> bool {
    if !example_file(pair.rel) {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let all = timestamp_parameters(source);
    let optional: Vec<&TimestampParameter<'_>> = all
        .iter()
        .filter(|declared| declared.parameter.required != Some(true))
        .collect();
    let all: Vec<&TimestampParameter<'_>> = all.iter().collect();
    let lines = pair.crozier;
    let Some(line) = lines.get(at) else {
        return false;
    };
    // `<name>=datetime.datetime.fromisoformat(` (`datetime.date` for a date),
    // `"<iso>",`, `),` for one of `parameters`.
    let wrapped = |index: usize, parameters: &[&TimestampParameter<'_>]| -> bool {
        let Some(line) = lines.get(index) else {
            return false;
        };
        let indent = &line[..line.len() - line.trim_start().len()];
        parameters.iter().any(|declared| {
            line.trim_start()
                .strip_suffix(declared.opener())
                .is_some_and(|name| parameter_keyword(declared.parameter, name))
                && lines
                    .get(index + 1)
                    .is_some_and(|next| *next == format!("{indent}    {}", declared.spellings()[2]))
                && lines.get(index + 2) == Some(&format!("{indent}),").as_str())
        })
    };
    let passes = |index: usize| -> bool {
        let Some(line) = lines.get(index) else {
            return false;
        };
        if let Some((_, name, value)) = keyword_argument_line(line) {
            return optional.iter().any(|declared| {
                parameter_keyword(declared.parameter, name)
                    && declared.spellings()[..2]
                        .iter()
                        .any(|spelled| spelled == value)
            });
        }
        wrapped(index, &optional)
    };
    let imports = |index: usize| {
        lines
            .get(index)
            .is_some_and(|line| line.trim() == "import datetime")
            && (0..lines.len()).any(|other| other != index && passes(other))
    };
    if line.trim() == "import datetime" {
        // Needed only by a timestamp line this rule admits.
        return imports(at);
    }
    // A docstring separates the import it adds from the next one by a blank
    // line.
    if line.trim().is_empty() {
        return at >= 1 && imports(at - 1);
    }
    // The string and closing lines of any declared-timestamp call: the line
    // alignment may pair Fern's one wrapped call with either of crozier's.
    passes(at) || (at >= 1 && wrapped(at - 1, &all)) || (at >= 2 && wrapped(at - 2, &all))
}

/// The value ruling 5 keeps for a parameter: its (referenced) schema's first
/// `examples` entry where the schema declares no `example`, else the first value
/// of its own `examples` map.
fn examples_array_values(source: &OpenApi) -> Vec<(&Parameter, &Value)> {
    let mut out = Vec::new();
    for (_, parameters) in source_operations(source) {
        for parameter in parameters {
            let schema = parameter
                .schema
                .as_ref()
                .map(|schema| resolve(source, schema));
            if let Some(entry) = schema
                .filter(|schema| schema.example.is_none())
                .and_then(|schema| schema.examples.first())
            {
                out.push((parameter, entry));
            }
            if let Some(value) = parameter
                .examples
                .values()
                .find_map(|example| example.value.as_ref())
            {
                out.push((parameter, value));
            }
        }
    }
    out
}

/// `declared-examples-array-parameter-value`: Fern's placeholder, or its schema
/// `example`, beside crozier's value from the `examples` array or map.
pub(super) fn declared_examples_array_parameter_value(
    pair: &Pair<'_>,
    fern: &str,
    crozier: &str,
) -> bool {
    if !example_file(pair.rel) {
        return false;
    }
    let (Some((fern_indent, fern_name, fern_value)), Some((indent, name, value))) =
        (keyword_argument_line(fern), keyword_argument_line(crozier))
    else {
        return false;
    };
    if fern_indent != indent || fern_name != name || fern_value == value {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    examples_array_values(source)
        .iter()
        .any(|(parameter, declared)| {
            let schema_example = parameter
                .schema
                .as_ref()
                .map(|schema| resolve(source, schema))
                .and_then(|schema| schema.example.as_ref())
                .and_then(crate::ir::example_literal);
            parameter_keyword(parameter, name)
                && (placeholder_for(&parameter.name, fern_value)
                    || schema_example.as_deref() == Some(fern_value))
                && crate::ir::example_literal(declared).as_deref() == Some(value)
        })
}

// llmlint: ignore[changed_behavior_has_e2e] A rule-level boundary: its rejections need a reference tree Fern never writes, so its unit tests feed this rule the crafted input, parity.rs's a_difference_no_rule_explains_still_fails_beside_a_departure proves the comparison reports what a rule declines, and the registered corpus rows prove its acceptance through real SDK trees.
/// A property the document gives an unquoted YAML timestamp.
struct UnquotedProperty {
    wire: String,
    value: String,
    /// Whether the value is the property's own example or a request media
    /// example's, which a parameter of the same name and value may declare too
    /// (Debezium's `from`).
    own: bool,
}

/// Every `format: <format>` property the document gives an unquoted YAML
/// timestamp `accepts` admits. The value is read from an object example of the property's schema, from the property's
/// own `example` or first `examples` entry (or those of the component it
/// `$ref`s: Plaid's `sentOn` names `FDXTimestamp`), and from a request media
/// type's `example` or named `examples` (Infobip's `createStatisticsReport`
/// writes `start_date: 2017-01-01` unquoted beside `$ref:
/// StatisticsReportSettings`).
/// Driven by `comparison_rules.rs`
/// `a_declared_timestamp_is_explained_wherever_the_document_gives_it`.
fn unquoted_properties(
    source: &OpenApi,
    format: &str,
    accepts: impl Fn(&str) -> bool,
) -> Vec<UnquotedProperty> {
    let Some(unquoted) = source.yaml_unquoted_timestamps.as_ref() else {
        return Vec::new();
    };
    let admitted = |wire: &str, property: &Schema, value: &Value, own: bool| {
        let value = value.as_str()?;
        (resolve(source, property).format.as_deref() == Some(format)
            && unquoted.contains(value)
            && accepts(value))
        .then(|| UnquotedProperty {
            wire: wire.to_string(),
            value: value.to_string(),
            own,
        })
    };
    let mut out = Vec::new();
    let mut read_object = |schema: &Schema, example: &Value, own: bool| {
        for (wire, property) in &schema.properties {
            out.extend(
                example
                    .get(wire)
                    .and_then(|value| admitted(wire, property, value, own)),
            );
        }
    };
    visit_source_schemas(Some(source), &mut |schema| {
        if let Some(example) = &schema.example {
            read_object(schema, example, false);
        }
    });
    for (operation, _) in source_operations(source) {
        for media in operation
            .request_body
            .iter()
            .flat_map(|body| body.content.values())
        {
            let Some(schema) = media.schema.as_ref() else {
                continue;
            };
            let named = media.examples.values().filter_map(|example| {
                example.value.as_ref().or_else(|| {
                    let name = example
                        .reference
                        .as_deref()?
                        .strip_prefix("#/components/examples/")?;
                    source.components.examples.get(name)?.value.as_ref()
                })
            });
            for example in media.example.iter().chain(named) {
                read_object(resolve(source, schema), example, true);
            }
        }
    }
    visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            let target = resolve(source, property);
            let own = property.reference.is_none() || target.example.is_none();
            out.extend(
                target
                    .example
                    .as_ref()
                    .or_else(|| target.examples.first())
                    .and_then(|value| admitted(wire, property, value, own)),
            );
        }
    });
    out
}

/// The [`unquoted_properties`] of type date-time, other than the
/// `2000-01-23T04:56:07` sentinel the certified pair and crozier both drop.
fn timestamp_properties(source: &OpenApi) -> Vec<UnquotedProperty> {
    unquoted_properties(source, "date-time", |value| {
        crate::emit::yaml_resolves_as_timestamp(value) && !value.starts_with("2000-01-23T04:56:07")
    })
}

/// The [`unquoted_properties`] of type date, which YAML reads as a date and the
/// certified pair as no example. No date is excepted: crozier keeps every one it
/// reads, `2000-01-23` included (#937, cjavdev's believe `date_of_birth:
/// 1977-03-15` and update examples' `2000-01-23`).
fn date_properties(source: &OpenApi) -> Vec<UnquotedProperty> {
    unquoted_properties(source, "date", crate::example_values::full_date)
}

/// `declared-timestamp-property-example`: Fern's date-time placeholder beside
/// crozier's line passing the timestamp the document declares for that same
/// date-time property ([`unquoted_properties`]), as a keyword argument or as the string
/// line of a wrapped `fromisoformat` call.
pub(super) fn declared_timestamp_property_example(
    pair: &Pair<'_>,
    fern: &str,
    crozier: &str,
) -> bool {
    if !example_file(pair.rel) {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let dates = pair
        .context
        .derived("date_properties", || date_properties(source));
    if fern.trim_start() == FERN_DATE_WRAPPED {
        let indent = &fern[..fern.len() - fern.trim_start().len()];
        return dates
            .iter()
            .any(|declared| crozier == format!("{indent}{:?},", declared.value));
    }
    if let (Some((fern_indent, fern_name, FERN_DATE)), Some((indent, name, value))) =
        (keyword_argument_line(fern), keyword_argument_line(crozier))
    {
        return fern_indent == indent
            && fern_name == name
            && dates.iter().any(|declared| {
                argument_names(&declared.wire, name)
                    && value == format!("datetime.date.fromisoformat({:?})", declared.value)
            });
    }
    let properties = pair
        .context
        .derived("timestamp_properties", || timestamp_properties(source));
    // `unquoted-timestamp-parameter-example` keeps a line a parameter explains.
    let kept = |declared: &UnquotedProperty| {
        !declared.own || !unquoted_timestamp_parameter_example(pair, fern, crozier)
    };
    if fern.trim_start() == FERN_DATETIME_WRAPPED {
        let indent = &fern[..fern.len() - fern.trim_start().len()];
        return properties.iter().any(|declared| {
            crozier == format!("{indent}{}", timestamp_spellings(&declared.value)[2])
                && kept(declared)
        });
    }
    let (Some((fern_indent, fern_name, fern_value)), Some((indent, name, value))) =
        (keyword_argument_line(fern), keyword_argument_line(crozier))
    else {
        return false;
    };
    fern_indent == indent
        && fern_name == name
        && fern_value == FERN_DATETIME
        && properties.iter().any(|declared| {
            argument_names(&declared.wire, name)
                && timestamp_spellings(&declared.value)[1] == value
                && kept(declared)
        })
}

// llmlint: ignore[changed_behavior_has_e2e] A rule-level boundary: its rejections need a reference tree Fern never writes, so its unit tests feed this rule the crafted input, parity.rs's a_difference_no_rule_explains_still_fails_beside_a_departure proves the comparison reports what a rule declines, and the registered corpus rows prove its acceptance through real SDK trees.
/// The example an annotated component takes from an inline member of its `allOf`
/// (shiftsnext's `UserId: allOf: [$ref StringId, {example: user1}]`).
/// Driven by `comparison_rules.rs`
/// `a_minimal_call_leaves_out_an_example_an_all_of_member_annotates`.
fn annotated_member_example<'a>(source: &'a OpenApi, schema: &'a Schema) -> Option<&'a Value> {
    let members = resolve(source, schema).all_of.as_deref()?;
    members
        .iter()
        .any(|member| member.reference.is_some())
        .then(|| {
            members
                .iter()
                .filter(|member| member.reference.is_none())
                .find_map(|member| member.example.as_ref())
        })?
}

/// The example a list's `$ref` item takes from the component it names: an alias's
/// from the end of its chain, as a scalar parameter's is ([`alias_chain_root`]),
/// else the one an `allOf` member annotates. Waves' `id` takes `AssetId` items,
/// `AssetId: allOf: [$ref Hash]`, and the pair passes `Hash`'s example alone in
/// the list. Driven by `comparison_rules.rs`
/// `a_minimal_call_leaves_out_a_list_of_an_aliased_component`.
fn item_example<'a>(source: &'a OpenApi, items: &'a Schema) -> Option<&'a Value> {
    match alias_chain_root(source, resolve(source, items)) {
        Some(root) => root.example.as_ref(),
        None => annotated_member_example(source, items),
    }
}

/// Whether `name` is the argument a worked call of `rel` passes `parameter` as:
/// Fern's Markdown spells a `[]` parameter `<name>_array`.
fn worked_call_keyword(rel: &str, parameter: &Parameter, name: &str) -> bool {
    parameter_keyword(parameter, name)
        || super::DOCS_FILES.contains(&rel)
            && parameter
                .name
                .strip_suffix("[]")
                .zip(name.strip_suffix("_array"))
                .is_some_and(|(wire, name)| argument_names(wire, name))
}

/// Every optional query parameter of the shapes ruling 4 leaves out where the
/// certified pair passes them, with the literal the pair writes: one annotating a
/// `$ref` through `allOf`, worked from the target's example (Kong's `sort`), an
/// array over `$ref` items with a parameter-level array example (ro-crate-api's
/// `entityType`), and a `$ref`, or an array of one, whose component is an alias
/// ([`alias_chain_root`]) or takes its example from an inline `allOf` member
/// ([`annotated_member_example`]).
fn minimal_call_omissions(source: &OpenApi) -> Vec<(&Parameter, String)> {
    let mut out = Vec::new();
    for (_, parameters) in source_operations(source) {
        for parameter in parameters {
            if parameter.required == Some(true)
                || parameter.location != Some(ParameterLocation::Query)
            {
                continue;
            }
            let Some(schema) = parameter.schema.as_ref() else {
                continue;
            };
            let references: Vec<&Schema> = schema
                .all_of
                .iter()
                .flatten()
                .filter(|member| member.reference.is_some())
                .collect();
            let declared = if let Some(root) = schema
                .reference
                .is_some()
                .then(|| alias_chain_root(source, resolve(source, schema)))
                .flatten()
                .filter(|_| parameter.example.is_none())
            {
                // The same annotation spelled once removed: hearthchain's
                // `asset` is `$ref AssetId`, `AssetId: allOf: [$ref Hash]`,
                // and the pair passes the chain's root example, `Hash`'s, over
                // any example beside an alias (`after: $ref TransactionId`).
                root.example.as_ref()
            } else if let Some(example) = schema
                .reference
                .is_some()
                .then(|| annotated_member_example(source, schema))
                .flatten()
                .filter(|_| parameter.example.is_none())
            {
                Some(example)
            } else if let ([member], true) = (
                references.as_slice(),
                schema.properties.is_empty() && parameter.example.is_none(),
            ) {
                resolve(source, member).example.as_ref()
            } else if let Some(member_example) = schema
                .any_of
                .iter()
                .flatten()
                .find_map(|member| member.example.as_ref().filter(|value| value.is_string()))
            {
                // hookdeck's `id` is `anyOf: [string (example), array]`: the
                // docstring passes the member's scalar, the Markdown a list.
                if let Some(literal) = crate::ir::example_literal(member_example) {
                    out.push((parameter, format!("[{literal}]")));
                }
                Some(member_example)
            } else if let Some(member_example) = schema
                .one_of
                .as_deref()
                .or(schema.any_of.as_deref())
                .and_then(<[Schema]>::first)
                .filter(|first| first.reference.is_some() && parameter.example.is_none())
                .and_then(|first| resolve(source, first).example.as_ref())
                .filter(|value| value.is_string() || value.is_number() || value.is_boolean())
            {
                // peertube's `categoryOneOf` is `oneOf: [$ref VideoCategorySet
                // (example 15), array of it]`: every call passes the referenced
                // member's scalar.
                Some(member_example)
            } else if schema.ty.as_ref().and_then(|ty| ty.primary()) == Some("array")
                && schema
                    .items
                    .as_deref()
                    .is_some_and(|items| items.reference.is_some())
            {
                if let (None, Some(literal)) = (
                    &parameter.example,
                    schema
                        .items
                        .as_deref()
                        .and_then(|items| item_example(source, items))
                        .and_then(crate::ir::example_literal),
                ) {
                    out.push((parameter, format!("[{literal}]")));
                }
                parameter.example.as_ref().filter(|value| value.is_array())
            } else {
                None
            };
            if let Some(literal) = declared.and_then(crate::ir::example_literal) {
                out.push((parameter, literal));
            }
        }
    }
    out
}

/// A list or scalar argument's text with its layout dropped, so a list spread over
/// lines and its one-line spelling read alike.
fn argument_value(text: &str) -> String {
    text.replace(", ", ",").replace(",]", "]")
}

/// `minimal-worked-call-optional-parameter` (ruling 4, `minimal-worked-call`):
/// Fern's argument lines passing one of [`minimal_call_omissions`] with exactly the
/// value the document declares, where crozier's call resumes without them. Every
/// other difference stays for its own rule.
pub(super) fn minimal_call_optional_parameter(
    pair: &Pair<'_>,
) -> Result<Option<super::Region>, String> {
    if !example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let omissions = minimal_call_omissions(source);
    if omissions.is_empty() {
        return Ok(None);
    }
    let (fern, crozier) = (pair.fern, pair.crozier);
    if let Some(region) = emptied_call_region(pair, &omissions) {
        return Ok(Some(region));
    }
    let mut equal = Vec::new();
    for &op in pair.alignment().iter() {
        match op {
            crate::parity::Op::Equal(left, right) => equal.push((left, right)),
            crate::parity::Op::Delete(line) => {
                let Some((indent, name, value)) = keyword_argument_line(fern[line]).or_else(|| {
                    let opener = fern[line].strip_suffix('[')?;
                    let (name, _) = opener.trim_start().split_once('=')?;
                    Some((
                        &opener[..opener.len() - opener.trim_start().len()],
                        name,
                        "[",
                    ))
                }) else {
                    continue;
                };
                let (end, written) = if value == "[" {
                    let close = format!("{indent}],");
                    let Some(end) = (line + 1..fern.len()).find(|&at| fern[at] == close) else {
                        continue;
                    };
                    let items: String =
                        fern[line + 1..end].iter().map(|item| item.trim()).collect();
                    (end + 1, format!("[{items}]"))
                } else {
                    (line + 1, value.to_string())
                };
                let declared = omissions.iter().any(|(parameter, literal)| {
                    worked_call_keyword(pair.rel, parameter, name)
                        && argument_value(literal) == argument_value(&written)
                });
                if !declared || !super::documented_example_line(pair.rel, fern, fern[line]) {
                    continue;
                }
                let Some(&(left, right)) = equal.iter().rev().find(|(left, _)| *left < line) else {
                    continue;
                };
                let at = right + (line - left);
                if line > 0 && at > 0 && crozier.get(at - 1) == fern.get(line - 1) {
                    return Ok(Some(super::Region {
                        fern: line..end,
                        crozier: at..at,
                    }));
                }
            }
            crate::parity::Op::Insert(_) => {}
        }
    }
    Ok(None)
}

// llmlint: ignore[changed_behavior_has_e2e] A rule-level boundary: its rejections need a reference tree Fern never writes, so its unit tests feed this rule the crafted input, parity.rs's a_difference_no_rule_explains_still_fails_beside_a_departure proves the comparison reports what a rule declines, and the registered corpus rows prove its acceptance through real SDK trees.
/// `optional-raw-body-example-argument`: Fern's one-line `<prefix>()` for an
/// operation whose optional raw `application/octet-stream` body the signature
/// nevertheless requires, beside crozier's call passing `request=b"string"`.
pub(super) fn optional_raw_body_example_argument(
    pair: &Pair<'_>,
) -> Result<Option<super::Region>, String> {
    if !example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let optional_raw = source_operations(source).any(|(operation, _)| {
        operation.has_code_samples()
            && operation.request_body.as_ref().is_some_and(|body| {
                body.required != Some(true)
                    && body
                        .content
                        .keys()
                        .any(|media| media == "application/octet-stream")
            })
    });
    if !optional_raw {
        return Ok(None);
    }
    let (fern, crozier) = (pair.fern, pair.crozier);
    Ok(fern.iter().enumerate().find_map(|(at, line)| {
        let head = line.strip_suffix("()")?;
        if !line.contains("client.") || crozier.contains(line) {
            return None;
        }
        let opener = format!("{head}(");
        let start = crozier.iter().position(|candidate| *candidate == opener)?;
        let indent = &line[..line.len() - line.trim_start().len()];
        let argument = format!("{indent}    request=b\"string\",");
        (crozier.get(start + 1).copied() == Some(argument.as_str())
            && crozier.get(start + 2).copied() == Some(format!("{indent})").as_str()))
        .then(|| super::Region {
            fern: at..at + 1,
            crozier: start..start + 3,
        })
    }))
}

/// The call Fern writes over lines, `<prefix>(` to `<indent>)`, every argument
/// of which is an optional parameter ruling 4 leaves out, where crozier writes
/// the same call empty: `<prefix>()`.
fn emptied_call_region(
    pair: &Pair<'_>,
    omissions: &[(&Parameter, String)],
) -> Option<super::Region> {
    let (fern, crozier) = (pair.fern, pair.crozier);
    crozier.iter().enumerate().find_map(|(at, line)| {
        let opener = line.strip_suffix("()").map(|head| format!("{head}("))?;
        if !line.contains("client.") || fern.contains(line) {
            return None;
        }
        let indent = &line[..line.len() - line.trim_start().len()];
        let start = fern.iter().position(|fern_line| *fern_line == opener)?;
        let close = (start + 1..fern.len()).find(|&index| fern[index] == format!("{indent})"))?;
        let mut index = start + 1;
        while index < close {
            let (name, value, next) = if let Some(opener) = fern[index].strip_suffix('[') {
                let (name, _) = opener.trim_start().split_once('=')?;
                let closing = format!("{}],", &opener[..opener.len() - opener.trim_start().len()]);
                let end = (index + 1..close).find(|&at| fern[at] == closing)?;
                let items: String = fern[index + 1..end]
                    .iter()
                    .map(|item| item.trim())
                    .collect();
                (name, format!("[{items}]"), end + 1)
            } else {
                let (_, name, value) = keyword_argument_line(fern[index])?;
                (name, value.to_string(), index + 1)
            };
            let declared = omissions.iter().any(|(parameter, literal)| {
                worked_call_keyword(pair.rel, parameter, name)
                    && argument_value(literal) == argument_value(&value)
            });
            if !declared {
                return None;
            }
            index = next;
        }
        Some(super::Region {
            fern: start..close + 1,
            crozier: at..at + 1,
        })
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn context(document: serde_json::Value) -> Context {
        with_source(serde_json::from_value(document).expect("a document"))
    }

    fn with_source(source: OpenApi) -> Context {
        Context::from_sources([], std::iter::empty()).with_source_document(source)
    }

    fn pair<'a>(rel: &'a str, crozier: &'a [&'a str], context: &'a Context) -> Pair<'a> {
        Pair {
            rel,
            fern: &[],
            crozier,
            context,
        }
    }

    fn free_form_object_document() -> Context {
        context(
            serde_json::json!({"openapi": "3.1.0", "paths": {}, "components": {"schemas": {
                "credential": {"type": "object", "properties": {
                    "data": {"type": "object", "examples": [{"token": "abc"}]},
                    "typed": {"type": "object", "properties": {"a": {"type": "string"}},
                        "examples": [{"a": "x"}]}
                }}
            }}}),
        )
    }

    fn free_form_pair<'a>(
        fern: &'a [&'a str],
        crozier: &'a [&'a str],
        context: &'a Context,
    ) -> Pair<'a> {
        Pair {
            rel: "src/fern/credential/client.py",
            fern,
            crozier,
            context,
        }
    }

    #[test]
    fn a_multipart_datetime_part_keeps_only_the_valid_instant_it_declares() {
        // ImmichFrame's upload: `fileCreatedAt` declares a valid instant,
        // `fileModifiedAt` one its own pattern rejects, `takenAt` none.
        let part = |extra: serde_json::Value| {
            let mut schema = serde_json::json!({"type": "string", "format": "date-time"});
            schema
                .as_object_mut()
                .unwrap()
                .extend(extra.as_object().unwrap().clone());
            schema
        };
        let context = context(
            serde_json::json!({"openapi": "3.0.3", "paths": {"/assets": {"post": {
                "operationId": "uploadAsset",
                "requestBody": {"content": {"multipart/form-data": {"schema": {
                    "type": "object",
                    "properties": {
                        "fileCreatedAt": part(serde_json::json!({"example": "2024-01-01T00:00:00.000Z"})),
                        "fileModifiedAt": part(serde_json::json!({
                            "example": "2024-01-01T00:00:00.000Z", "pattern": "^\\d{4}$"
                        })),
                        "takenAt": part(serde_json::json!({}))
                    }
                }}}},
                "responses": {"204": {"description": "Stored."}}
            }}}}),
        );
        let source = context.source_document.as_ref().expect("a source");
        let declared = "datetime.datetime.fromisoformat(\"2024-01-01T00:00:00+00:00\")";
        assert!(multipart_datetime_example(
            source,
            "file_created_at",
            FERN_DATETIME,
            declared
        ));
        // A wrapped docstring call's compacted string, on both sides.
        assert!(multipart_datetime_example(
            source,
            "file_created_at",
            "datetime.datetime.fromisoformat(\"2024-01-15 09:30:00+00:00\",)",
            "datetime.datetime.fromisoformat(\"2024-01-01 00:00:00+00:00\",)"
        ));
        // Any other instant, a rejected example, a part declaring none, and a
        // reference side that is not the pair's placeholder are all refused.
        assert!(!multipart_datetime_example(
            source,
            "file_created_at",
            FERN_DATETIME,
            "datetime.datetime.fromisoformat(\"2024-01-02T00:00:00+00:00\")"
        ));
        for name in ["file_modified_at", "taken_at"] {
            assert!(
                !multipart_datetime_example(source, name, FERN_DATETIME, declared),
                "{name}"
            );
        }
        assert!(!multipart_datetime_example(
            source,
            "file_created_at",
            "datetime.datetime.fromisoformat(\"2023-06-01T00:00:00+00:00\")",
            declared
        ));
    }

    #[test]
    fn a_typeless_restatement_keeps_the_scalar_its_all_of_parent_declares() {
        let context = context(
            serde_json::json!({"openapi": "3.0.3", "paths": {}, "components": {"schemas": {
                "Text": {"allOf": [{"properties": {
                    "text": {"type": "string", "example": "Your code is 12345."},
                    "note": {"type": "string"}
                }}]},
                "Sms": {"allOf": [
                    {"$ref": "#/components/schemas/Text"},
                    {"properties": {"text": {"description": "restated"}, "note": {"description": "restated"}}}
                ]}
            }}}),
        );
        let rel = "src/fern/client.py";
        let fern = "        text={\"key\": \"value\"},";
        let kept = "        text=\"Your code is 12345.\",";
        let lines = [kept];
        assert!(declared_example_over_placeholder(
            &pair(rel, &lines, &context),
            fern,
            kept
        ));
        // Another value, another placeholder, or a parent declaring no example.
        let other = "        text=\"other\",";
        assert!(!declared_example_over_placeholder(
            &pair(rel, &lines, &context),
            fern,
            other
        ));
        let name = "        text=\"text\",";
        assert!(!declared_example_over_placeholder(
            &pair(rel, &lines, &context),
            name,
            kept
        ));
        let note = "        note=\"Your code is 12345.\",";
        let placeholder = "        note={\"key\": \"value\"},";
        assert!(!declared_example_over_placeholder(
            &pair(rel, &lines, &context),
            placeholder,
            note
        ));
    }

    #[test]
    fn a_free_form_object_argument_keeps_its_declared_example_one_line_or_wrapped() {
        let context = free_form_object_document();
        let fern = ["    name=\"n\",", "    data={\"key\": \"value\"},", ")"];
        let crozier = ["    name=\"n\",", "    data={\"token\": \"abc\"},", ")"];
        let region = kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context))
            .expect("the declared example is kept");
        assert_eq!((region.fern, region.crozier), (1..2, 1..2));
        let fern = ["    data={", "        \"key\": \"value\"", "    },", ")"];
        let crozier = ["    data={", "        \"token\": \"abc\"", "    },", ")"];
        let region = kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context))
            .expect("the wrapped declared example is kept");
        assert_eq!((region.fern, region.crozier), (0..3, 0..3));
        let fern = ["    data={\"key\": \"value\"},", ")"];
        let crozier = ["    data={", "        \"token\": \"abc\"", "    },", ")"];
        let region = kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context))
            .expect("a value only crozier wraps is kept");
        assert_eq!((region.fern, region.crozier), (0..1, 0..3));
    }

    #[test]
    fn a_boolean_map_argument_keeps_its_declared_example_over_the_pair_s_placeholder() {
        let context = context(
            serde_json::json!({"openapi": "3.1.0", "paths": {}, "components": {"schemas": {
                "Settings": {"type": "object", "properties": {
                    "providers": {"type": "object", "additionalProperties": {"type": "boolean"},
                        "examples": [{"apple": true, "polar": false}]},
                    "labels": {"type": "object", "additionalProperties": {"type": "boolean"},
                        "examples": [{"apple": "yes"}]},
                    "limits": {"type": "object", "additionalProperties": {"type": "integer"},
                        "examples": [{"apple": 1}]}
                }}
            }}}),
        );
        let fern = ["    providers={", "        \"key\": True", "    },", ")"];
        let crozier = [
            "    providers={",
            "        \"apple\": True,",
            "        \"polar\": False",
            "    },",
            ")",
        ];
        let region = kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context))
            .expect("the declared map is kept");
        assert_eq!((region.fern, region.crozier), (0..3, 0..4));
        let fern = ["    providers={\"key\": True},"];
        let crozier = ["    providers={\"apple\": True, \"polar\": False},"];
        assert!(
            kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context)).is_some()
        );
        // Fern's free-form placeholder is not a boolean map's.
        let fern = ["    providers={\"key\": \"value\"},"];
        assert!(
            kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context)).is_none()
        );
        // An example whose values the map's type rejects, or a map of a type
        // the rule does not model, is not kept.
        let fern = ["    labels={\"key\": True},"];
        let crozier = ["    labels={\"apple\": \"yes\"},"];
        assert!(
            kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context)).is_none()
        );
        let fern = ["    limits={\"key\": 1},"];
        let crozier = ["    limits={\"apple\": 1},"];
        assert!(
            kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context)).is_none()
        );
    }

    #[test]
    fn a_free_form_object_argument_is_refused_any_other_value_or_shape() {
        let context = free_form_object_document();
        let fern = ["    data={\"key\": \"value\"},"];
        // A value the document does not declare.
        let crozier = ["    data={\"token\": \"other\"},"];
        assert!(
            kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context)).is_none()
        );
        // Fern's side is not its placeholder.
        let other = ["    data={\"token\": \"x\"},"];
        let crozier = ["    data={\"token\": \"abc\"},"];
        assert!(
            kept_free_form_object_example(&free_form_pair(&other, &crozier, &context)).is_none()
        );
        // A typed object's example is not this rule's.
        let fern = ["    typed={\"key\": \"value\"},"];
        let crozier = ["    typed={\"a\": \"x\"},"];
        assert!(
            kept_free_form_object_example(&free_form_pair(&fern, &crozier, &context)).is_none()
        );
        // Outside a worked-example file.
        let fern = ["    data={\"key\": \"value\"},"];
        let crozier = ["    data={\"token\": \"abc\"},"];
        let pair = Pair {
            rel: "src/fern/types/credential.py",
            fern: &fern,
            crozier: &crozier,
            context: &context,
        };
        assert!(kept_free_form_object_example(&pair).is_none());
    }

    fn raw_upload_document(samples: bool, required: bool) -> Context {
        let mut operation = serde_json::json!({
            "requestBody": {"required": required, "content": {"application/octet-stream": {
                "schema": {"type": "string", "format": "binary"}}}},
            "responses": {"200": {"description": "ok"}}
        });
        if samples {
            operation["x-codeSamples"] = serde_json::json!([{"lang": "python", "source": "pass"}]);
        }
        context(serde_json::json!({"openapi": "3.0.3", "paths": {"/upload": {"post": operation}}}))
    }

    #[test]
    fn an_empty_raw_upload_call_is_explained_only_for_a_sampled_optional_body() {
        let fern = ["client.files.upload()"];
        let crozier = ["client.files.upload(", "    request=b\"string\",", ")"];
        let holds = |context: &Context, crozier: &[&str]| {
            optional_raw_body_example_argument(&Pair {
                rel: "reference.md",
                fern: &fern,
                crozier,
                context,
            })
            .unwrap()
            .is_some()
        };
        assert!(holds(&raw_upload_document(true, false), &crozier));
        assert!(!holds(&raw_upload_document(false, false), &crozier));
        assert!(!holds(&raw_upload_document(true, true), &crozier));
        // An adjacent unexplained value still fails.
        let other = ["client.files.upload(", "    request=b\"other\",", ")"];
        assert!(!holds(&raw_upload_document(true, false), &other));
    }

    fn any_of_query_document() -> Context {
        context(
            serde_json::json!({"openapi": "3.0.3", "paths": {"/issues": {"get": {
                "parameters": [{"name": "id", "in": "query", "schema": {"anyOf": [
                    {"type": "string", "example": "iss_1"},
                    {"type": "array", "items": {"type": "string"}}
                ]}}],
                "responses": {"200": {"description": "ok"}}
            }}}}),
        )
    }

    #[test]
    fn an_any_of_query_example_is_left_out_of_a_minimal_call_in_either_spelling() {
        let context = any_of_query_document();
        let crozier = ["client.issues.list()"];
        let region = |fern: &[&str]| {
            minimal_call_optional_parameter(&Pair {
                rel: "reference.md",
                fern,
                crozier: &crozier,
                context: &context,
            })
            .unwrap()
        };
        let scalar = ["client.issues.list(", "    id=\"iss_1\",", ")"];
        assert_eq!(region(&scalar).unwrap().fern, 0..3);
        let list = [
            "client.issues.list(",
            "    id=[",
            "        \"iss_1\"",
            "    ],",
            ")",
        ];
        assert_eq!(region(&list).unwrap().fern, 0..5);
        // A value the document does not declare is not a ruled omission.
        assert!(region(&["client.issues.list(", "    id=\"other\",", ")"]).is_none());
    }

    #[test]
    fn a_declined_form_keeps_its_declared_values_only_beside_the_pairs_fallback() {
        let document = |answer: &str| {
            context(
                serde_json::json!({"openapi": "3.0.3", "paths": {"/pay": {"post": {
                    "requestBody": {"content": {"application/x-www-form-urlencoded": {"schema": {
                        "type": "object", "properties": {"reference": {
                            "type": "string", "minLength": 8, "maxLength": 16, "example": "Order4534"
                        }}
                    }}}},
                    "responses": {"200": {"description": "ok", "content": {answer: {"schema": {"type": "string"}}}}}
                }}}}),
            )
        };
        let sampled = "reference=\"mandarin\",";
        let declared = "reference=\"Order4534\",";
        let html = document("text/html");
        assert!(declared_example_over_placeholder(
            &pair("reference.md", &[], &html),
            sampled,
            declared
        ));
        let json = document("application/json");
        assert!(!declared_example_over_placeholder(
            &pair("reference.md", &[], &json),
            sampled,
            declared
        ));
        assert!(!declared_example_over_placeholder(
            &pair("reference.md", &[], &html),
            "reference=\"other\",",
            declared
        ));
    }

    #[test]
    fn a_multipart_part_and_header_example_is_kept_only_for_its_own_argument() {
        let context = context(
            serde_json::json!({"openapi": "3.0.3", "paths": {"/buoys/{item_id}": {"post": {
                "parameters": [{"name": "X-Survey-Ref", "in": "header", "required": true,
                    "schema": {"type": "string"}, "example": ""},
                    {"name": "item_id", "in": "path", "required": true,
                        "schema": {"type": "string"}, "example": ""}],
                "requestBody": {"content": {"multipart/form-data": {"schema": {"type": "object",
                    "properties": {"label": {"type": "string", "example": ""},
                        "depth_metres": {"type": "integer", "example": 0}}}}}},
                "responses": {}
            }}}}),
        );
        let rule = declared_example_over_placeholder;
        for rel in ["README.md", "reference.md", "src/fern/buoys/client.py"] {
            let pair = pair(rel, &[], &context);
            assert!(
                rule(&pair, "    item_id=\"item_id\",", "    item_id=\"\","),
                "{rel}"
            );
            assert!(
                rule(&pair, "    label=\"label\",", "    label=\"\","),
                "{rel}"
            );
            assert!(
                rule(&pair, "    depth_metres=1,", "    depth_metres=0,"),
                "{rel}"
            );
            assert!(
                rule(
                    &pair,
                    "    survey_ref=\"X-Survey-Ref\",",
                    "    survey_ref=\"\","
                ),
                "{rel}"
            );
        }
        let pair = pair("README.md", &[], &context);
        // Another value, another argument, Fern's line naming something else, a
        // raw client: no departure.
        assert!(!rule(&pair, "    label=\"label\",", "    label=\"x\","));
        assert!(!rule(&pair, "    title=\"title\",", "    title=\"\","));
        assert!(!rule(&pair, "    label=\"other\",", "    label=\"\","));
        assert!(!rule(
            &Pair {
                rel: "src/fern/buoys/raw_client.py",
                ..pair
            },
            "    label=\"label\",",
            "    label=\"\","
        ));
    }

    #[test]
    fn a_multipart_part_s_examples_array_is_kept_only_where_it_declares_no_example() {
        let context = context(
            serde_json::json!({"openapi": "3.1.0", "paths": {"/v1/audio/transcriptions": {"post": {
                "requestBody": {"content": {"multipart/form-data": {"schema": {"type": "object",
                    "properties": {
                        "model": {"type": "string",
                            "examples": ["voxtral-mini-latest", "voxtral-mini-2507"]},
                        "language": {"type": "string", "example": "en",
                            "examples": ["fr"]}
                    }}}}},
                "responses": {}
            }}}}),
        );
        let rule = declared_example_over_placeholder;
        for rel in ["README.md", "reference.md", "src/fern/audio/client.py"] {
            let pair = pair(rel, &[], &context);
            assert!(
                rule(
                    &pair,
                    "    model=\"model\",",
                    "    model=\"voxtral-mini-latest\","
                ),
                "{rel}"
            );
        }
        let pair = pair("reference.md", &[], &context);
        // A later entry, or an entry beside the part's own `example`: no departure.
        assert!(!rule(
            &pair,
            "    model=\"model\",",
            "    model=\"voxtral-mini-2507\","
        ));
        assert!(!rule(
            &pair,
            "    language=\"language\",",
            "    language=\"fr\","
        ));
    }

    fn dashboards_document() -> Context {
        context(
            serde_json::json!({"openapi": "3.0.3", "info": {"title": "t", "version": "1"},
                "paths": {"/dashboards/{id}": {"put": {
                    "parameters": [{"name": "id", "in": "path", "required": true,
                        "schema": {"type": "string"}, "example": "65f5e4a3"}],
                    "requestBody": {"content": {"application/json": {
                        "schema": {"$ref": "#/components/schemas/Dashboard"},
                        "examples": {"one": {"value": {"name": "Ops", "tiles": [
                            {"name": "Volume", "x": 0, "filter": {"type": "QUERY"}}]}}}}}},
                    "responses": {"204": {"description": "ok"}}}}},
                "components": {"schemas": {"Dashboard": {"type": "object", "properties": {
                    "name": {"type": "string"}, "tiles": {"type": "array",
                        "items": {"type": "object", "properties": {
                            "name": {"type": "string"}, "x": {"type": "integer", "maximum": 23}}}}}}}}
            }),
        )
    }

    fn call_region(fern: &[&str], crozier: &[&str]) -> Option<super::super::Region> {
        let context = dashboards_document();
        declared_example_regions(&Pair {
            rel: "reference.md",
            fern,
            crozier,
            context: &context,
        })
        .expect("the rule runs")
    }

    #[test]
    fn a_declined_operation_s_declared_call_is_kept_then_its_imports() {
        let fern = [
            "```python",
            "from fern import FernApi, Tile",
            "client.dashboards.update(",
            "    id=\"id\",",
            "    name=\"name\",",
            "    tiles=[",
            "        Tile(",
            "            name=\"name\",",
            "            x=23,",
            "        ),",
            "        Tile(",
            "            name=\"name\",",
            "            x=23,",
            "        )",
            "    ],",
            ")",
            "```",
        ];
        let crozier = [
            "```python",
            "from fern import FernApi, Tile, Filter",
            "client.dashboards.update(",
            "    id=\"65f5e4a3\",",
            "    name=\"Ops\",",
            "    tiles=[",
            "        Tile(",
            "            name=\"Volume\",",
            "            x=0,",
            "            filter=Filter(type=\"QUERY\"),",
            "        )",
            "    ],",
            ")",
            "```",
        ];
        assert_eq!(
            call_region(&fern, &crozier),
            Some(super::super::Region {
                fern: 2..16,
                crozier: 2..13
            })
        );
        // With the call replaced, the import naming only crozier's classes.
        let mut replaced: Vec<&str> = crozier[..2].to_vec();
        replaced.extend_from_slice(&fern[2..]);
        assert_eq!(
            call_region(&fern, &replaced),
            Some(super::super::Region {
                fern: 1..2,
                crozier: 1..2
            })
        );
    }

    #[test]
    fn an_undeclared_value_or_a_used_import_is_refused() {
        let fern = [
            "client.dashboards.update(",
            "    name=\"name\",",
            "    tiles=[],",
            ")",
        ];
        let undeclared = ["client.dashboards.update(", "    name=\"Elsewhere\",", ")"];
        assert_eq!(call_region(&fern, &undeclared), None);
        // Fern passing a value that is no placeholder is no fallback.
        let real = [
            "client.dashboards.update(",
            "    name=\"Prod\",",
            "    tiles=[],",
            ")",
        ];
        let crozier = ["client.dashboards.update(", "    name=\"Ops\",", ")"];
        assert_eq!(call_region(&real, &crozier), None);
        // An import whose extra name the snippet still uses.
        let fern = ["```python", "from fern import FernApi", "x = 1", "```"];
        let crozier = [
            "```python",
            "from fern import FernApi, Tile",
            "x = Tile()",
            "```",
        ];
        assert_eq!(call_region(&fern, &crozier), None);
    }

    fn files_group_document() -> Context {
        context(
            serde_json::json!({"openapi": "3.0.0", "info": {"title": "t", "version": "1"},
                "paths": {"/group/": {"post": {"operationId": "createFilesGroup",
                    "requestBody": {"$ref": "#/components/requestBodies/createFilesGroupRequestBody"},
                    "responses": {"200": {"description": "ok"}}}}},
                "components": {"requestBodies": {"createFilesGroupRequestBody": {"required": true,
                    "content": {"multipart/form-data": {
                        "schema": {"type": "object", "required": ["files[]"], "properties": {
                            "files[]": {"type": "array", "items": {"type": "string"}}}},
                        "example": {"files[]": ["d6d34fa9", "b1026315/-/resize/x800/"]}}}}}}
            }),
        )
    }

    #[test]
    fn a_bracket_body_array_s_declared_items_are_kept_under_the_method_s_keyword() {
        let context = files_group_document();
        let region = |rel: &str, fern: &[&str], crozier: &[&str], renamed: bool| {
            bracket_array_block(
                &Pair {
                    rel,
                    fern,
                    crozier,
                    context: &context,
                },
                renamed,
            )
        };
        let crozier = [
            "client.groups.create_files_group(",
            "    files=[",
            "        \"d6d34fa9\",",
            "        \"b1026315/-/resize/x800/\"",
            "    ],",
            ")",
        ];
        let reference = [
            "client.groups.create_files_group(",
            "    files_array=[",
            "        \"files[]\"",
            "    ],",
            ")",
        ];
        let expected = Some(super::super::Region {
            fern: 1..4,
            crozier: 1..5,
        });
        assert_eq!(region("reference.md", &reference, &crozier, true), expected);
        assert_eq!(region("reference.md", &reference, &crozier, false), None);
        let docstring = [
            "client.groups.create_files_group(",
            "    files=[\"files[]\"],",
            ")",
        ];
        assert_eq!(
            region("src/fern/groups/client.py", &docstring, &crozier, false),
            Some(super::super::Region {
                fern: 1..2,
                crozier: 1..5
            })
        );
        // Any other item on crozier's side is no declared array.
        let other = [
            "client.groups.create_files_group(",
            "    files=[\"d6d34fa9\"],",
            ")",
        ];
        assert_eq!(
            region("src/fern/groups/client.py", &docstring, &other, false),
            None
        );
    }

    #[test]
    fn literal_tokens_reads_signed_and_exponent_numbers_and_decodes_string_escapes() {
        let (strings, numbers) = literal_tokens(
            r#"Store(depth=-4, scale=1e3, tiny=-2.5E-2, ratio=0.75, name="a\"b\\c\n\u00e9\x41\q", tag='it\'s', item_2=7)"#,
        );
        assert_eq!(numbers, vec![-4.0, 1000.0, -0.025, 0.75, 7.0]);
        assert_eq!(
            strings,
            vec!["a\"b\\c\n\u{e9}A\\q".to_owned(), "it's".to_owned()]
        );
        // A minus after an operand (`x`, `]`) is subtraction, not a sign, and
        // digits inside a name (`v2`) are no literal of their own.
        let (_, numbers) = literal_tokens("call(x-4, items[0]-1, v2)");
        assert_eq!(numbers, vec![4.0, 0.0, 1.0]);
    }

    #[test]
    fn an_importer_declined_body_example_is_kept_only_over_fallback_placeholders() {
        let context = context(
            serde_json::json!({"openapi": "3.0.3", "paths": {"/stores": {"delete": {
                "requestBody": {"content": {"application/json": {"schema": {"type": "array",
                    "items": {"type": "object"}},
                    "examples": {"one": {"value": [{"itemId": "a-1", "crates": 4}]}}}}},
                "responses": {"204": {"description": "ok", "content": {"text/plain": {"schema": {"type": "string"}}}}}
            }}}}),
        );
        let region = |fern: &[&str], crozier: &[&str]| {
            declared_body_over_fallback(&Pair {
                rel: "reference.md",
                fern,
                crozier,
                context: &context,
            })
            .expect("no engine error")
        };
        let fern = [
            "call(",
            "    request=[",
            "        Store(),",
            "        Store()",
            "    ],",
            ")",
        ];
        let kept = [
            "call(",
            "    request=[",
            "        Store(",
            "            item_id=\"a-1\",",
            "            crates=4,",
            "        )",
            "    ],",
            ")",
        ];
        assert_eq!(
            region(&fern, &kept),
            Some(super::super::Region {
                fern: 1..5,
                crozier: 1..7
            })
        );
        // A value the document never declares, or Fern writing anything but
        // placeholders, is no departure.
        let other = [
            "call(",
            "    request=[",
            "        Store(",
            "            item_id=\"b-2\",",
            "        )",
            "    ],",
            ")",
        ];
        assert_eq!(region(&fern, &other), None);
        let fern_declared = [
            "call(",
            "    request=[",
            "        Store(item_id=\"a-1\"),",
            "    ],",
            ")",
        ];
        assert_eq!(region(&fern_declared, &kept), None);
        // A sign the document never declares is a different value: `-4` is not
        // the declared `4`.
        let negated = kept.map(|line| line.replace("crates=4", "crates=-4"));
        let negated: Vec<&str> = negated.iter().map(String::as_str).collect();
        assert_eq!(region(&fern, &negated), None);
    }

    #[test]
    fn a_falsy_optional_example_and_an_empty_call_are_kept() {
        let context = context(
            serde_json::json!({"openapi": "3.0.3", "paths": {"/search": {"get": {
                "parameters": [{"name": "q", "in": "query", "schema": {"type": "string"},
                    "examples": {"blank": {"value": ""}}}],
                "responses": {}
            }}}}),
        );
        let lines = ["client.keepers.search(", "    q=\"\",", ")"];
        let crozier = pair("reference.md", &lines, &context);
        assert!(kept_falsy_optional_line(&crozier, "    q=\"\","));
        assert!(!kept_falsy_optional_line(&crozier, "    q=\"x\","));
        let fern = ["client.keepers.search()"];
        let both = Pair {
            rel: "reference.md",
            fern: &fern,
            crozier: &lines,
            context: &context,
        };
        assert_eq!(
            declared_example_regions(&both).expect("no engine error"),
            Some(super::super::Region {
                fern: 0..1,
                crozier: 0..3
            })
        );
        let other = ["client.keepers.search(", "    q=\"x\",", ")"];
        let neither = Pair {
            rel: "reference.md",
            fern: &fern,
            crozier: &other,
            context: &context,
        };
        assert_eq!(
            declared_example_regions(&neither).expect("no engine error"),
            None
        );
    }

    #[test]
    fn a_nested_multipart_property_example_is_kept() {
        let context = context(
            serde_json::json!({"openapi": "3.0.3", "paths": {"/import": {"post": {
                "requestBody": {"content": {"multipart/form-data": {"schema": {"type": "object",
                    "properties": {"task": {"type": "object", "properties": {
                        "label": {"type": "string", "example": "spring refit"}}}}}}}},
                "responses": {}
            }}}}),
        );
        let pair = pair("reference.md", &[], &context);
        assert!(declared_example_over_placeholder(
            &pair,
            "        label=\"label\",",
            "        label=\"spring refit\","
        ));
        assert!(!declared_example_over_placeholder(
            &pair,
            "        label=\"label\",",
            "        label=\"autumn\","
        ));
    }

    #[test]
    fn a_union_property_example_is_kept_on_one_line_or_wrapped() {
        let context = context(serde_json::json!({"openapi": "3.0.3", "paths": {},
            "components": {"schemas": {"Layer": {"type": "object", "properties": {
                "match": {"oneOf": [{"type": "string"},
                    {"type": "array", "items": {"type": "string"}}], "example": ["depth"]}}}}}}));
        let rule = declared_example_over_placeholder;
        let one = pair("src/fern/charts/client.py", &[], &context);
        assert!(rule(
            &one,
            "            match=\"match\",",
            "            match=[\"depth\"],"
        ));
        assert!(!rule(
            &one,
            "            match=\"match\",",
            "            match=[\"other\"],"
        ));
        let wrapped = ["    match=[", "        \"depth\"", "    ],"];
        let wrapped_pair = pair("reference.md", &wrapped, &context);
        assert!(rule(&wrapped_pair, "    match=\"match\",", "    match=["));
        assert!(kept_wrapped_list_line(&wrapped_pair, 1));
        assert!(kept_wrapped_list_line(&wrapped_pair, 2));
        let other = ["    match=[", "        \"other\"", "    ],"];
        let other_pair = pair("reference.md", &other, &context);
        assert!(!rule(&other_pair, "    match=\"match\",", "    match=["));
        assert!(!kept_wrapped_list_line(&other_pair, 1));
    }

    #[test]
    fn a_union_property_s_whole_number_example_is_kept_in_its_docstring_float_spelling() {
        let context = context(serde_json::json!({"openapi": "3.1.0", "paths": {},
            "components": {"schemas": {"Token": {"type": "object", "properties": {
                "expiresInDays": {"anyOf": [{"type": "number", "enum": [30]},
                    {"type": "number", "enum": [90]}], "example": 90}}}}}}));
        let rule = declared_example_over_placeholder;
        let docstring = pair("src/fern/tokens/client.py", &[], &context);
        let fern = "            expires_in_days=1.1,";
        assert!(rule(&docstring, fern, "            expires_in_days=90.0,"));
        let reference = pair("reference.md", &[], &context);
        assert!(rule(
            &reference,
            "    expires_in_days=1.1,",
            "    expires_in_days=90,"
        ));
        // Another number, or a fraction of the declared one, is no such value.
        assert!(!rule(&docstring, fern, "            expires_in_days=30.0,"));
        assert!(!rule(&docstring, fern, "            expires_in_days=90.5,"));
    }

    #[test]
    fn a_required_nullable_property_s_examples_array_is_kept_over_none_and_omission() {
        let context = context(serde_json::json!({"openapi": "3.1.0", "paths": {},
        "components": {"schemas": {"ChatRequest": {"type": "object",
            "required": ["model", "suffix"],
            "properties": {
                "model": {"anyOf": [{"type": "string"}, {"type": "null"}],
                    "examples": ["mistral-small-latest"]},
                "suffix": {"anyOf": [{"type": "string"}, {"type": "null"}],
                    "example": "end", "examples": ["other"]},
                "stop": {"anyOf": [{"type": "string"}, {"type": "null"}],
                    "examples": ["halt"]}
            }}}}}));
        let rule = declared_example_over_placeholder;
        let reference = pair("reference.md", &[], &context);
        assert!(rule(
            &reference,
            "    model=None,",
            "    model=\"mistral-small-latest\","
        ));
        let docstring = pair("src/fern/chat/client.py", &[], &context);
        assert!(kept_added_line(
            &docstring,
            "            model=\"mistral-small-latest\","
        ));
        // Another value, a property declaring its own `example`, an optional
        // one, or a line outside a docstring: no departure.
        assert!(!rule(&reference, "    model=None,", "    model=\"other\","));
        assert!(!rule(
            &reference,
            "    suffix=None,",
            "    suffix=\"other\","
        ));
        assert!(!rule(&reference, "    stop=None,", "    stop=\"halt\","));
        assert!(!kept_added_line(
            &reference,
            "    model=\"mistral-small-latest\","
        ));
        assert!(!kept_added_line(&docstring, "            stop=\"halt\","));
    }

    #[test]
    fn an_enum_example_member_is_kept_in_both_enum_modes() {
        let context = context(serde_json::json!({"openapi": "3.0.3", "paths": {},
            "components": {"schemas": {"AlertKind": {"type": "string", "example": "beacon_lit",
                "enum": ["*", "beacon_lit", "beacon_out"]}}}}));
        let pair = pair("reference.md", &[], &context);
        let rule = declared_example_over_placeholder;
        assert!(rule(
            &pair,
            "        AlertKind.ALL",
            "        AlertKind.BEACON_LIT"
        ));
        assert!(rule(
            &pair,
            "            kinds=[AlertKind.ALL],",
            "            kinds=[AlertKind.BEACON_LIT],"
        ));
        assert!(rule(&pair, "        \"*\"", "        \"beacon_lit\""));
        assert!(!rule(
            &pair,
            "        AlertKind.ALL",
            "        AlertKind.BEACON_OUT"
        ));
    }

    #[test]
    fn an_unquoted_timestamp_is_kept_on_one_line_wrapped_and_where_fern_omits_it() {
        let mut source: OpenApi = serde_json::from_value(serde_json::json!({"openapi": "3.1.0",
            "paths": {"/tides": {"get": {"parameters": [
                {"name": "since", "in": "query", "required": true,
                    "schema": {"type": "string", "format": "date-time"}, "example": "2031-04-02T08:15:00Z"},
                {"name": "until", "in": "query",
                    "schema": {"type": "string", "format": "date-time"}, "example": "2031-04-03T08:15:00Z"}],
                "responses": {}}}}}))
        .expect("a document");
        source.yaml_unquoted_timestamps = Some(
            ["2031-04-02T08:15:00Z", "2031-04-03T08:15:00Z"]
                .into_iter()
                .map(String::from)
                .collect(),
        );
        let context = with_source(source);
        let rule = unquoted_timestamp_parameter_example;
        let pair_at = pair("reference.md", &[], &context);
        assert!(rule(
            &pair_at,
            "    since=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),",
            "    since=datetime.datetime.fromisoformat(\"2031-04-02T08:15:00+00:00\"),"
        ));
        assert!(rule(
            &pair_at,
            "                \"2024-01-15 09:30:00+00:00\",",
            "                \"2031-04-02 08:15:00+00:00\","
        ));
        assert!(!rule(
            &pair_at,
            "    since=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),",
            "    since=datetime.datetime.fromisoformat(\"2031-04-09T08:15:00+00:00\"),"
        ));
        let lines = [
            "import datetime",
            "",
            "client.tides.list_tides(",
            "    until=datetime.datetime.fromisoformat(",
            "        \"2031-04-03 08:15:00+00:00\",",
            "    ),",
            ")",
        ];
        let added = pair("src/fern/tides/client.py", &lines, &context);
        for at in [0, 1, 3, 4, 5] {
            assert!(unquoted_timestamp_parameter_line(&added, at), "{at}");
        }
        assert!(!unquoted_timestamp_parameter_line(&added, 2));
        // A blank line after anything but the admitted import is no departure.
        let blank = ["client.tides.list_tides(", "", ")"];
        assert!(!unquoted_timestamp_parameter_line(
            &pair("src/fern/tides/client.py", &blank, &context),
            1
        ));
        // The required parameter's line is never one Fern omits.
        let required =
            ["    since=datetime.datetime.fromisoformat(\"2031-04-02T08:15:00+00:00\"),"];
        assert!(!unquoted_timestamp_parameter_line(
            &pair("README.md", &required, &context),
            0
        ));
    }

    #[test]
    fn an_examples_array_or_map_value_is_kept_for_its_parameter_only() {
        let context = context(serde_json::json!({"openapi": "3.1.0", "paths": {
            "/lamps/{lampId}": {"get": {"parameters": [
                {"name": "lampId", "in": "path", "required": true,
                    "schema": {"type": "string", "examples": ["lmp_8f2kq"]}}], "responses": {}}},
            "/keepers/{keeperId}": {"get": {"parameters": [
                {"name": "keeperId", "in": "path", "required": true,
                    "schema": {"type": "string", "example": "KPR-from-schema"},
                    "examples": {"first": {"value": "KPR-from-map"}}}], "responses": {}}}}}));
        let pair = pair("README.md", &[], &context);
        let rule = declared_examples_array_parameter_value;
        assert!(rule(
            &pair,
            "    lamp_id=\"lampId\",",
            "    lamp_id=\"lmp_8f2kq\","
        ));
        assert!(rule(
            &pair,
            "    keeper_id=\"KPR-from-schema\",",
            "    keeper_id=\"KPR-from-map\","
        ));
        assert!(!rule(
            &pair,
            "    lamp_id=\"lampId\",",
            "    lamp_id=\"other\","
        ));
        assert!(!rule(
            &pair,
            "    keeper_id=\"x\",",
            "    keeper_id=\"KPR-from-map\","
        ));
    }

    #[test]
    fn a_property_referencing_a_timestamp_component_keeps_the_components_example() {
        let document = |unquoted: bool| {
            let mut source: OpenApi =
                serde_json::from_value(serde_json::json!({"openapi": "3.0.3",
                "paths": {}, "components": {"schemas": {
                    "Instant": {"type": "string", "format": "date-time",
                        "example": "2031-04-02T08:15:00Z"},
                    "Notice": {"type": "object", "properties": {
                        "sentOn": {"$ref": "#/components/schemas/Instant"}}}}}}))
                .expect("a document");
            source.yaml_unquoted_timestamps =
                unquoted.then(|| std::iter::once("2031-04-02T08:15:00Z".to_string()).collect());
            with_source(source)
        };
        let fern = "    sent_on=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),";
        let kept = "    sent_on=datetime.datetime.fromisoformat(\"2031-04-02T08:15:00+00:00\"),";
        let rule = declared_timestamp_property_example;
        let declared = document(true);
        assert!(rule(&pair("reference.md", &[], &declared), fern, kept));
        let quoted = document(false);
        assert!(!rule(&pair("reference.md", &[], &quoted), fern, kept));
        // Another instant than the component declares still fails.
        assert!(!rule(
            &pair("reference.md", &[], &declared),
            fern,
            "    sent_on=datetime.datetime.fromisoformat(\"2031-04-03T08:15:00+00:00\"),"
        ));
    }

    #[test]
    fn a_declared_timestamp_property_is_admitted_only_with_its_declaration() {
        let document = |quoted: bool| {
            let mut source: OpenApi = serde_json::from_value(serde_json::json!({"openapi": "3.0.3",
                "paths": {}, "components": {"schemas": {"TideReading": {"type": "object",
                    "example": {"highWaterAt": "2031-04-02T08:15:00Z", "level": "2031-04-02T08:15:00Z",
                        "calibratedAt": "2000-01-23T04:56:07.000+00:00"},
                    "properties": {
                        "highWaterAt": {"type": "string", "format": "date-time"},
                        "level": {"type": "string"},
                        "calibratedAt": {"type": "string", "format": "date-time"}}}}}}))
            .expect("a document");
            source.yaml_unquoted_timestamps = (!quoted).then(|| {
                ["2031-04-02T08:15:00Z", "2000-01-23T04:56:07.000+00:00"]
                    .into_iter()
                    .map(String::from)
                    .collect()
            });
            with_source(source)
        };
        let fern =
            "    high_water_at=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),";
        let kept =
            "    high_water_at=datetime.datetime.fromisoformat(\"2031-04-02T08:15:00+00:00\"),";
        let rule = declared_timestamp_property_example;
        let context = document(false);
        for rel in ["README.md", "reference.md", "src/fern/tides/client.py"] {
            assert!(rule(&pair(rel, &[], &context), fern, kept), "{rel}");
        }
        let at = pair("src/fern/tides/client.py", &[], &context);
        assert!(rule(
            &at,
            "                \"2024-01-15 09:30:00+00:00\",",
            "                \"2031-04-02 08:15:00+00:00\","
        ));
        // Another instant, another keyword, a property that is not date-time,
        // the sentinel, a file that is no example and a quoted value all fail.
        assert!(!rule(
            &at,
            fern,
            "    high_water_at=datetime.datetime.fromisoformat(\"2031-04-03T08:15:00+00:00\"),"
        ));
        assert!(!rule(
            &at,
            "    low_water_at=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),",
            "    low_water_at=datetime.datetime.fromisoformat(\"2031-04-02T08:15:00+00:00\"),"
        ));
        assert!(!rule(
            &at,
            "    level=\"level\",",
            "    level=\"2031-04-02T08:15:00Z\","
        ));
        assert!(!rule(
            &at,
            "    calibrated_at=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),",
            "    calibrated_at=datetime.datetime.fromisoformat(\"2000-01-23T04:56:07+00:00\"),"
        ));
        assert!(!rule(
            &pair("src/fern/core/http_client.py", &[], &context),
            fern,
            kept
        ));
        let quoted = document(true);
        assert!(!rule(&pair("reference.md", &[], &quoted), fern, kept));
    }

    #[test]
    fn a_request_media_example_s_unquoted_date_is_kept_for_its_date_property() {
        let document = |quoted: bool| {
            let mut source: OpenApi = serde_json::from_value(serde_json::json!({
                "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
                "paths": {"/reports": {"post": {
                    "requestBody": {"content": {"application/json": {
                        "schema": {"$ref": "#/components/schemas/ReportSettings"},
                        "example": {"start_date": "2017-01-01", "label": "2017-01-01"}}}},
                    "responses": {}}}},
                "components": {"schemas": {"ReportSettings": {"type": "object", "properties": {
                    "start_date": {"type": "string", "format": "date"},
                    "label": {"type": "string"}}}}}}))
            .expect("a document");
            source.yaml_unquoted_timestamps =
                (!quoted).then(|| std::iter::once("2017-01-01".to_string()).collect());
            with_source(source)
        };
        let rule = declared_timestamp_property_example;
        let context = document(false);
        let fern = "    start_date=datetime.date.fromisoformat(\"2023-01-15\"),";
        let kept = "    start_date=datetime.date.fromisoformat(\"2017-01-01\"),";
        for rel in ["README.md", "reference.md", "src/fern/statistics/client.py"] {
            assert!(rule(&pair(rel, &[], &context), fern, kept), "{rel}");
        }
        let at = pair("src/fern/statistics/client.py", &[], &context);
        assert!(rule(
            &at,
            "                \"2023-01-15\",",
            "                \"2017-01-01\","
        ));
        // Another date, a property that is not a date, or a quoted value: no
        // departure.
        assert!(!rule(
            &at,
            fern,
            "    start_date=datetime.date.fromisoformat(\"2017-01-02\"),"
        ));
        assert!(!rule(
            &at,
            "    label=\"label\",",
            "    label=\"2017-01-01\","
        ));
        assert!(!rule(
            &pair("reference.md", &[], &document(true)),
            fern,
            kept
        ));
    }

    fn minimal_call_source() -> Context {
        context(serde_json::json!({
            "openapi": "3.0.3",
            "info": {"title": "Api", "version": "1"},
            "paths": {"/things": {"get": {
                "operationId": "listThings",
                "parameters": [
                    {"name": "sort", "in": "query", "schema": {"allOf": [
                        {"$ref": "#/components/schemas/Sort"},
                        {"description": "How."}
                    ]}},
                    {"name": "kinds", "in": "query", "example": ["alpha"],
                     "schema": {"type": "array",
                                "items": {"$ref": "#/components/schemas/Kind"}}},
                    {"name": "plain", "in": "query", "example": ["beta"],
                     "schema": {"type": "array", "items": {"type": "string"}}},
                    {"name": "must", "in": "query", "required": true,
                     "example": ["gamma"],
                     "schema": {"type": "array",
                                "items": {"$ref": "#/components/schemas/Kind"}}},
                    {"name": "assets", "in": "query",
                     "schema": {"type": "array",
                                "items": {"$ref": "#/components/schemas/AssetId"}}},
                    {"name": "bare", "in": "query",
                     "schema": {"type": "array",
                                "items": {"$ref": "#/components/schemas/BareId"}}},
                    {"name": "owners", "in": "query", "required": true,
                     "schema": {"type": "array",
                                "items": {"$ref": "#/components/schemas/AssetId"}}}
                ],
                "responses": {"204": {"description": "ok"}}
            }}},
            "components": {"schemas": {
                "Sort": {"type": "string", "example": "name desc"},
                "Kind": {"type": "string"},
                "Hash": {"type": "string", "example": "aaaa1111"},
                "AssetId": {"title": "Asset", "example": "bbbb2222",
                            "allOf": [{"$ref": "#/components/schemas/Hash"}]},
                "BareId": {"example": "cccc3333",
                           "allOf": [{"$ref": "#/components/schemas/Kind"}]}
            }}
        }))
    }

    /// `reference.md` with `arguments` between a kept argument and the call's close.
    fn minimal_call_doc(arguments: &str) -> String {
        format!("```python\nclient.things.list_things(\n    page=1,\n{arguments})\n```\n")
    }

    #[test]
    fn a_minimal_call_excuses_only_the_declared_omitted_arguments() {
        let context = minimal_call_source();
        let crozier = minimal_call_doc("");
        let compare = |arguments: &str| {
            crate::parity::compare_file(
                &context,
                "reference.md",
                &crozier,
                &minimal_call_doc(arguments),
            )
            .unwrap()
        };
        for held in [
            "    sort=\"name desc\",\n",
            "    kinds=[\n        \"alpha\"\n    ],\n",
            "    kinds=[\"alpha\"],\n",
            "    sort=\"name desc\",\n    kinds=[\"alpha\"],\n",
            // An item that is an alias, worked from the component it names.
            "    assets=[\n        \"aaaa1111\"\n    ],\n",
            "    assets=[\"aaaa1111\"],\n",
        ] {
            let compared = compare(held);
            assert!(compared.residual.is_none(), "{held}");
            assert!(
                compared
                    .departures
                    .iter()
                    .all(|found| found.id == "minimal-worked-call-optional-parameter"),
                "{held}"
            );
        }
        for adjacent in [
            // Another value, an argument the rule does not name, one with inline
            // items, a required one, and a further unexplained argument beside it.
            "    sort=\"other\",\n",
            "    kinds=[\"other\"],\n",
            "    limit=1,\n",
            "    plain=[\"beta\"],\n",
            "    must=[\"gamma\"],\n",
            "    sort=\"name desc\",\n    limit=1,\n",
            // An alias's own example, an alias whose component declares none, and
            // a required list of aliases.
            "    assets=[\"bbbb2222\"],\n",
            "    bare=[\"cccc3333\"],\n",
            "    owners=[\"aaaa1111\"],\n",
        ] {
            assert!(compare(adjacent).residual.is_some(), "{adjacent}");
        }
    }

    #[test]
    fn a_minimal_call_omission_needs_a_source_and_an_example_file() {
        let (fern, crozier) = (
            minimal_call_doc("    sort=\"name desc\",\n"),
            minimal_call_doc(""),
        );
        let compared =
            crate::parity::compare_file(&Context::default(), "reference.md", &crozier, &fern)
                .unwrap();
        assert!(compared.residual.is_some());
        let compared = crate::parity::compare_file(
            &minimal_call_source(),
            "src/fern/things/raw_client.py",
            &crozier,
            &fern,
        )
        .unwrap();
        assert!(compared.residual.is_some());
    }
}
