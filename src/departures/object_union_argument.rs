//! A property typed `type: object` beside a `oneOf`/`anyOf` of alternatives,
//! for which the document declares an example value: the certified pair's
//! worked calls leave the argument out entirely, even where the property is
//! required (VIDchain's `SignatureInput.payload`), while crozier passes the
//! declared value built as its first alternative. Claimed under
//! `anyof-path-param-schema-example`.

use std::collections::BTreeSet;

use serde_json::Value;

use super::{Pair, Region};

/// The wire names of every such property, and every string and number the
/// document's declared examples hold (object keys included).
struct Declared {
    properties: BTreeSet<String>,
    strings: BTreeSet<String>,
    numbers: Vec<f64>,
}

fn declared(source: &crate::openapi::OpenApi) -> Declared {
    fn walk(value: &Value, out: &mut Declared, wires: &mut BTreeSet<String>) {
        match value {
            Value::String(text) => {
                out.strings.insert(text.clone());
            }
            Value::Number(number) => out.numbers.extend(number.as_f64()),
            Value::Array(items) => items.iter().for_each(|item| walk(item, out, wires)),
            Value::Object(fields) => {
                for (key, field) in fields {
                    out.strings.insert(key.clone());
                    wires.insert(key.clone());
                    walk(field, out, wires);
                }
            }
            _ => {}
        }
    }
    let mut out = Declared {
        properties: BTreeSet::new(),
        strings: BTreeSet::new(),
        numbers: Vec::new(),
    };
    // Every key some declared example gives a value.
    let mut exampled = BTreeSet::new();
    let mut values: Vec<&Value> = source
        .components
        .examples
        .values()
        .filter_map(|example| example.value.as_ref())
        .collect();
    for (operation, _) in super::source_operations(source) {
        for media in operation
            .request_body
            .iter()
            .flat_map(|body| body.content.values())
        {
            values.extend(media.example.iter());
            values.extend(
                media
                    .examples
                    .values()
                    .filter_map(|example| example.value.as_ref()),
            );
        }
    }
    for value in values {
        walk(value, &mut out, &mut exampled);
    }
    super::visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            let object = property
                .ty
                .as_ref()
                .and_then(crate::openapi::TypeField::primary)
                == Some("object");
            let union = property.one_of.is_some() || property.any_of.is_some();
            if object && union && exampled.contains(wire) {
                out.properties.insert(wire.clone());
            }
        }
    });
    out
}

/// The indent of a line.
fn indent(line: &str) -> usize {
    line.len() - line.trim_start().len()
}

/// Whether a run of crozier-only lines is exactly one keyword argument
/// passing such a property: `<kw>=…,`, or a value opened on its first line
/// whose later lines sit deeper but the last, which closes it.
fn argument(lines: &[&str], declared: &Declared) -> bool {
    let Some((first, rest)) = lines.split_first() else {
        return false;
    };
    let Some((keyword, _)) = first.trim_start().split_once('=') else {
        return false;
    };
    if !(super::python_identifier(keyword)
        && declared
            .properties
            .iter()
            .any(|wire| super::argument_names(wire, keyword)))
    {
        return false;
    }
    let base = indent(first);
    let shaped = match rest.split_last() {
        None => first.trim_end().ends_with(','),
        Some((last, middle)) => {
            first.trim_end().ends_with(['(', '[', '{'])
                && middle.iter().all(|line| indent(line) > base)
                && indent(last) == base
                && last.trim_start().starts_with([')', ']', '}'])
                && last.trim_end().ends_with(',')
        }
    };
    if !shaped {
        return false;
    }
    // Every value is declared; a date-time the declared example writes
    // unparseably (`23:59:60`) takes crozier's parseable sample.
    let text: String = lines
        .iter()
        .filter(|line| !line.contains("datetime.datetime.fromisoformat(\""))
        .copied()
        .collect::<Vec<_>>()
        .join("\n");
    let (strings, numbers) = super::declared_values::literal_tokens(&text);
    !strings.is_empty()
        && strings.iter().all(|text| declared.strings.contains(text))
        && numbers.iter().all(|number| {
            declared
                .numbers
                .iter()
                .any(|known| (known - number).abs() < 1e-9)
        })
}

/// An import line only crozier writes beside such an argument: `import
/// datetime`, or the names a `from <package> import …` line adds.
fn import_names(line: &str) -> Option<Vec<&str>> {
    let trimmed = line.trim();
    if trimmed == "import datetime" {
        return Some(vec!["datetime"]);
    }
    let (_, names) = trimmed.strip_prefix("from ")?.split_once(" import ")?;
    let names: Vec<&str> = names.split(',').map(str::trim).collect();
    names
        .iter()
        .all(|name| super::python_identifier(name))
        .then_some(names)
}

/// Whether `name` appears as a whole identifier in any of `lines`.
fn used(lines: &[&str], name: &str) -> bool {
    lines.iter().any(|line| {
        line.match_indices(name).any(|(at, _)| {
            let before = line[..at].chars().next_back();
            let after = line[at + name.len()..].chars().next();
            !before.is_some_and(|c| c.is_alphanumeric() || c == '_')
                && !after.is_some_and(|c| c.is_alphanumeric() || c == '_')
        })
    })
}

/// Whether no other rule accounts for the argument: no added rule explains
/// every one of its lines, and no other entry's region applies in the file.
fn last_resort(pair: &Pair<'_>, lines: &[&str]) -> bool {
    let added: Vec<super::AddedRule> = super::RULE_IDS
        .iter()
        .filter_map(|id| super::rule(id).and_then(|rule| rule.added))
        .collect();
    if lines
        .iter()
        .all(|line| added.iter().any(|rule| rule(pair, line)))
    {
        return false;
    }
    !super::RULE_IDS
        .iter()
        .filter(|id| **id != "anyof-path-param-schema-example")
        .filter_map(|id| super::rule(id).and_then(|rule| rule.region))
        .any(|rule| matches!(rule(pair), Ok(Some(_))))
}

/// The region rule: the first run only crozier's side holds that is one such
/// argument; then, once every one is accounted for, an import run whose
/// crozier-only names (component classes, or `datetime`) no other line of
/// the file uses.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let declared = pair
        .context
        .derived("object_union_declared", || declared(source));
    if declared.properties.is_empty() {
        return Ok(None);
    }
    let ops = pair.alignment();
    let mut runs = Vec::new();
    let mut index = 0;
    let (mut next_fern, mut next_crozier) = (0, 0);
    while index < ops.len() {
        if let crate::parity::Op::Equal(i, j) = ops[index] {
            (next_fern, next_crozier) = (i + 1, j + 1);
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
        runs.push((removed, added, next_fern, next_crozier));
    }
    for (removed, added, next_fern, _) in &runs {
        let Some(&start) = added.first() else {
            continue;
        };
        let lines: Vec<&str> = added.iter().map(|&j| pair.crozier[j]).collect();
        if removed.is_empty() && argument(&lines, &declared) && last_resort(pair, &lines) {
            return Ok(Some(Region {
                fern: *next_fern..*next_fern,
                crozier: start..added[added.len() - 1] + 1,
            }));
        }
    }
    // The imports those arguments needed.
    let classes: BTreeSet<String> = source
        .components
        .schemas
        .keys()
        .map(|key| crate::naming::class_name(key))
        .collect();
    // The snippet holding crozier's line `at`: from the fence (or a
    // docstring's `--------`) before it to the fence (or `"""`) after it.
    let snippet = |at: usize| -> Vec<&str> {
        let fence = |line: &str| {
            let trimmed = line.trim();
            trimmed.starts_with("```") || trimmed == "--------" || trimmed == "\"\"\""
        };
        let start = (0..at)
            .rev()
            .find(|&i| fence(pair.crozier[i]))
            .map_or(0, |i| i + 1);
        let end = (at..pair.crozier.len())
            .find(|&i| fence(pair.crozier[i]))
            .unwrap_or(pair.crozier.len());
        pair.crozier[start..end]
            .iter()
            .filter(|line| import_names(line).is_none())
            .copied()
            .collect()
    };
    for (removed, added, next_fern, next_crozier) in runs {
        let Some(&first) = added.first() else {
            continue;
        };
        let body = snippet(first);
        let fern_names: Option<Vec<Vec<&str>>> = removed
            .iter()
            .map(|&i| import_names(pair.fern[i]))
            .collect();
        let crozier_names: Option<Vec<Vec<&str>>> = added
            .iter()
            .map(|&j| import_names(pair.crozier[j]))
            .collect();
        let (Some(fern_names), Some(crozier_names)) = (fern_names, crozier_names) else {
            continue;
        };
        let fern_names: BTreeSet<&str> = fern_names.into_iter().flatten().collect();
        let extra: Vec<&str> = crozier_names
            .into_iter()
            .flatten()
            .filter(|name| !fern_names.contains(name))
            .collect();
        let only_extra = !extra.is_empty()
            && extra
                .iter()
                .all(|name| (*name == "datetime" || classes.contains(*name)) && !used(&body, name));
        // An import run another rule's recognisers explain is its own.
        let line_rules: Vec<super::LineRule> = super::RULE_IDS
            .iter()
            .filter_map(|id| super::rule(id).and_then(|rule| rule.line))
            .collect();
        let added_rules: Vec<super::AddedRule> = super::RULE_IDS
            .iter()
            .filter_map(|id| super::rule(id).and_then(|rule| rule.added))
            .collect();
        let explained = removed.iter().zip(&added).all(|(&i, &j)| {
            line_rules
                .iter()
                .any(|rule| rule(pair, pair.fern[i], pair.crozier[j]))
        }) && added[removed.len().min(added.len())..]
            .iter()
            .all(|&j| added_rules.iter().any(|rule| rule(pair, pair.crozier[j])));
        if only_extra && removed.len() <= added.len() && !explained {
            return Ok(Some(Region {
                fern: removed
                    .first()
                    .map_or(next_fern..next_fern, |&s| s..removed[removed.len() - 1] + 1),
                crozier: added.first().map_or(next_crozier..next_crozier, |&s| {
                    s..added[added.len() - 1] + 1
                }),
            }));
        }
    }
    Ok(None)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    // `payload` stays optional: a required one Fern omits is
    // `unsatisfied-body-example-arguments`' to claim, and this rule defers.
    fn region_of(fern: &[&str], crozier: &[&str]) -> Option<Region> {
        let context = Context::default().with_source_document(
            serde_json::from_value(serde_json::json!({
                "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
                "paths": {"/signatures": {"post": {"requestBody": {"content": {
                    "application/json": {
                        "schema": {"$ref": "#/components/schemas/SignatureInput"},
                        "example": {"issuer": "did:key:a", "payload": {
                            "id": "urn:1", "issuanceDate": "2019-12-31T23:59:60Z"}}}}},
                    "responses": {}}}},
                "components": {"schemas": {
                    "SignatureInput": {"type": "object", "required": ["issuer"],
                        "properties": {"issuer": {"type": "string"}, "payload": {
                            "type": "object", "oneOf": [
                                {"$ref": "#/components/schemas/credential"}]}}},
                    "credential": {"type": "object", "properties": {
                        "id": {"type": "string"},
                        "issuanceDate": {"type": "string", "format": "date-time"}}}
                }}
            }))
            .expect("a document"),
        );
        region(&Pair {
            rel: "reference.md",
            fern,
            crozier,
            context: &context,
        })
        .expect("the rule runs")
    }

    const FERN: [&str; 4] = [
        "from fern import FernApi",
        "client.sign(",
        "    issuer=\"did:key:a\",",
        ")",
    ];

    #[test]
    fn the_declared_union_argument_then_its_imports_are_claimed() {
        let crozier = [
            "from fern import FernApi, Credential",
            "import datetime",
            "client.sign(",
            "    issuer=\"did:key:a\",",
            "    payload=Credential(",
            "        id=\"urn:1\",",
            "        issuance_date=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),",
            "    ),",
            ")",
        ];
        assert_eq!(
            region_of(&FERN, &crozier),
            Some(Region {
                fern: 3..3,
                crozier: 4..8
            })
        );
        let mut replaced: Vec<&str> = crozier[..4].to_vec();
        replaced.push(")");
        assert_eq!(
            region_of(&FERN, &replaced),
            Some(Region {
                fern: 0..1,
                crozier: 0..2
            })
        );
    }

    #[test]
    fn an_undeclared_value_or_another_argument_is_refused() {
        let undeclared = [
            "from fern import FernApi",
            "client.sign(",
            "    issuer=\"did:key:a\",",
            "    payload=Credential(",
            "        id=\"urn:2\",",
            "    ),",
            ")",
        ];
        assert_eq!(region_of(&FERN, &undeclared), None);
        let other = [
            "from fern import FernApi",
            "client.sign(",
            "    issuer=\"did:key:a\",",
            "    note=\"urn:1\",",
            ")",
        ];
        assert_eq!(region_of(&FERN, &other), None);
    }
}
