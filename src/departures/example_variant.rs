//! `example-contradicted-union-variant`: a worked example's argument typed by
//! an undiscriminated `oneOf`/`anyOf` of components, whose declared example
//! value omits a property one alternative requires and holds every property
//! another requires. The certified pair constructs the alternative the value
//! contradicts (F5 NGINX's `ComponentTcpUdpDesiredState`, which requires
//! `componentType`); crozier constructs the one it fits
//! (`ComponentWebDesiredState`).

use std::collections::BTreeSet;

use crate::openapi::{OpenApi, Schema};

use super::{Pair, Region};

/// A union alternative the declared example contradicts, the one it fits, and
/// the property the union types.
#[derive(Debug, Clone, PartialEq, Eq, PartialOrd, Ord)]
struct Switch {
    wire: String,
    /// Whether the union types the property's array items, not the property.
    item: bool,
    contradicted: String,
    fitted: String,
}

fn resolve<'a>(source: &'a OpenApi, schema: &'a Schema) -> &'a Schema {
    schema
        .reference
        .as_deref()
        .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
        .and_then(|name| source.components.schemas.get(name))
        .unwrap_or(schema)
}

/// A schema's required properties, through its `allOf` members.
fn required(source: &OpenApi, schema: &Schema, depth: usize, out: &mut BTreeSet<String>) {
    if depth > 8 {
        return;
    }
    let schema = resolve(source, schema);
    out.extend(schema.required.iter().cloned());
    for member in schema.all_of.iter().flatten() {
        required(source, member, depth + 1, out);
    }
}

/// Every object value the document declares as an example: its
/// `components.examples` and each request media type's `example` and
/// `examples`, at any depth.
fn example_objects(source: &OpenApi) -> Vec<&serde_json::Map<String, serde_json::Value>> {
    fn walk<'a>(
        value: &'a serde_json::Value,
        out: &mut Vec<&'a serde_json::Map<String, serde_json::Value>>,
    ) {
        match value {
            serde_json::Value::Object(map) => {
                out.push(map);
                map.values().for_each(|value| walk(value, out));
            }
            serde_json::Value::Array(items) => items.iter().for_each(|item| walk(item, out)),
            _ => {}
        }
    }
    let mut out = Vec::new();
    for example in source.components.examples.values() {
        if let Some(value) = &example.value {
            walk(value, &mut out);
        }
    }
    for item in source.paths.values() {
        for (_, operation) in item.operations() {
            for media in operation
                .request_body
                .iter()
                .flat_map(|body| body.content.values())
            {
                if let Some(value) = &media.example {
                    walk(value, &mut out);
                }
                for example in media.examples.values() {
                    if let Some(value) = &example.value {
                        walk(value, &mut out);
                    }
                }
            }
        }
    }
    out
}

/// A union's component alternatives, each with its merged required names. A
/// `oneOf` with a discriminator is typed by its tag; an `anyOf` with one is not
/// (pandadoc's `recipients` items).
fn alternatives(source: &OpenApi, union: &Schema) -> Vec<(String, BTreeSet<String>)> {
    if union.discriminator.is_some() && union.any_of.is_none() {
        return Vec::new();
    }
    union
        .one_of
        .iter()
        .chain(&union.any_of)
        .flatten()
        .filter_map(|member| {
            let name = member
                .reference
                .as_deref()?
                .strip_prefix("#/components/schemas/")?;
            let mut names = BTreeSet::new();
            required(source, member, 0, &mut names);
            Some((crate::naming::class_name(name), names))
        })
        .collect()
}

fn switches(source: &OpenApi) -> BTreeSet<Switch> {
    let examples = example_objects(source);
    let mut out = BTreeSet::new();
    super::visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            let property = resolve(source, property);
            let items = property
                .items
                .as_deref()
                .map(|items| resolve(source, items));
            for (item, members) in [
                (false, alternatives(source, property)),
                (
                    true,
                    items.map_or_else(Vec::new, |items| alternatives(source, items)),
                ),
            ] {
                if members.is_empty() {
                    continue;
                }
                let values = examples.iter().filter_map(|object| object.get(wire));
                let values: Vec<&serde_json::Map<String, serde_json::Value>> = if item {
                    values
                        .filter_map(serde_json::Value::as_array)
                        .flatten()
                        .filter_map(serde_json::Value::as_object)
                        .collect()
                } else {
                    values.filter_map(serde_json::Value::as_object).collect()
                };
                for value in values {
                    let fits =
                        |names: &BTreeSet<String>| names.iter().all(|n| value.contains_key(n));
                    for (contradicted, names) in &members {
                        if fits(names) {
                            continue;
                        }
                        for (fitted, other) in &members {
                            if fitted != contradicted && fits(other) {
                                out.insert(Switch {
                                    wire: wire.clone(),
                                    item,
                                    contradicted: contradicted.clone(),
                                    fitted: fitted.clone(),
                                });
                            }
                        }
                    }
                }
            }
        }
    });
    out
}

/// A line opening a constructor, as its indent, the keyword it binds and
/// whether it is a list item, and its class. A list item (`Class(`) binds the
/// keyword of the `kw=[` line that encloses it.
fn opener<'l>(lines: &[&'l str], index: usize) -> Option<(&'l str, &'l str, bool, &'l str)> {
    let line = lines[index];
    let trimmed = line.trim_start();
    let indent = &line[..line.len() - trimmed.len()];
    let call = trimmed.strip_suffix('(')?;
    if let Some((keyword, class)) = call.split_once('=') {
        return (super::python_identifier(keyword) && super::python_identifier(class))
            .then_some((indent, keyword, false, class));
    }
    if !(super::python_identifier(call) && call.starts_with(char::is_uppercase)) {
        return None;
    }
    let keyword = lines[..index].iter().rev().find_map(|above| {
        let rest = above.trim_start();
        (above.len() - rest.len() < indent.len()).then(|| rest.strip_suffix("=[").unwrap_or(""))
    })?;
    super::python_identifier(keyword).then_some((indent, keyword, true, call))
}

/// The line closing a constructor opened at `indent`, from `start`.
fn closer(lines: &[&str], start: usize, indent: &str) -> Option<usize> {
    (start + 1..lines.len()).find(|&index| {
        let line = lines[index];
        line.strip_prefix(indent)
            .is_some_and(|rest| rest.starts_with(')'))
    })
}

/// An import line: `from … import …`, or one imported name of a parenthesised
/// list (`    ComponentWebIngress,`).
fn import_line(line: &str) -> bool {
    let trimmed = line.trim();
    trimmed.starts_with("from ") && trimmed.contains(" import ")
        || trimmed.strip_suffix(',').is_some_and(|name| {
            super::python_identifier(name) && name.starts_with(char::is_uppercase)
        })
}

/// A run of differing lines made only of import lines, where a lone `)` closes
/// a parenthesised `from … import (` list the same run opens.
fn import_run(lines: &[&str], run: &[usize]) -> bool {
    let opens = run
        .iter()
        .any(|&i| import_line(lines[i]) && lines[i].trim_end().ends_with(" import ("));
    run.iter()
        .all(|&i| import_line(lines[i]) || (opens && lines[i].trim() == ")"))
}

/// The region rule: each argument constructing a contradicted alternative on
/// Fern's side and the fitted one on crozier's, with its whole value; then the
/// imports the switch moves, in a file holding such an argument.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let switches = pair.context.derived("switches", || switches(source));
    if switches.is_empty() {
        return Ok(None);
    }
    let names = |keyword: &str, item: bool, class: &str, fitted: Option<&str>| {
        switches.iter().any(|switch| {
            switch.item == item
                && super::argument_names(&switch.wire, keyword)
                && switch.contradicted == class
                && fitted.is_none_or(|fitted| switch.fitted == fitted)
        })
    };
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
    // A run constructing the contradicted alternative on Fern's side and the
    // fitted one on crozier's, at the same indent for the same keyword: the
    // two constructors, each with its whole value.
    for (removed, added, _, _) in &runs {
        for &i in removed {
            let Some((indent, keyword, item, class)) = opener(pair.fern, i) else {
                continue;
            };
            if !names(keyword, item, class, None) {
                continue;
            }
            let fitted = added.iter().copied().find(|&j| {
                opener(pair.crozier, j).is_some_and(|(ci, ck, citem, cc)| {
                    ci == indent
                        && ck == keyword
                        && citem == item
                        && names(keyword, item, class, Some(cc))
                })
            });
            let Some(j) = fitted else {
                continue;
            };
            let (Some(fe), Some(ce)) = (
                closer(pair.fern, i, indent),
                closer(pair.crozier, j, indent),
            ) else {
                return Ok(None);
            };
            return Ok(Some(Region {
                fern: i..fe + 1,
                crozier: j..ce + 1,
            }));
        }
    }
    // Every switched constructor is accounted for: the imports it moved
    // remain, in a file whose Fern side constructs a contradicted alternative.
    // Another example of the file may import a type for another departure.
    let contradicted = |at: usize| {
        let end = (at..pair.fern.len())
            .find(|index| {
                let line = pair.fern[*index].trim();
                line == "```" || line == "\"\"\""
            })
            .unwrap_or(pair.fern.len());
        (at..end).any(|i| {
            opener(pair.fern, i)
                .is_some_and(|(_, keyword, item, class)| names(keyword, item, class, None))
        })
    };
    for (removed, added, next_fern, next_crozier) in runs {
        if contradicted(removed.first().copied().unwrap_or(next_fern))
            && import_run(pair.fern, &removed)
            && import_run(pair.crozier, &added)
        {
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

    fn context() -> Context {
        Context::default().with_source_document(
            serde_json::from_value(serde_json::json!({
                "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
                "paths": {"/components": {"post": {"requestBody": {"content": {
                    "application/json": {
                        "schema": {"$ref": "#/components/schemas/Component"},
                        "examples": {"one": {"$ref": "#/components/examples/Request"}}}}},
                    "responses": {}}}},
                "components": {
                    "examples": {"Request": {"value": {"desiredState": {
                        "ingress": {"uris": {}}, "backend": {}, "security": {}}}}},
                    "schemas": {
                        "Component": {"type": "object", "properties": {"desiredState": {
                            "oneOf": [{"$ref": "#/components/schemas/WebState"},
                                      {"$ref": "#/components/schemas/TcpState"}]}}},
                        "WebState": {"allOf": [{"type": "object",
                            "required": ["ingress", "backend"]}]},
                        "TcpState": {"allOf": [{"type": "object",
                            "required": ["componentType", "ingress", "backend"]}]}
                    }
                }
            }))
            .expect("a document"),
        )
    }

    fn region_of(fern: &[&str], crozier: &[&str]) -> Option<Region> {
        let context = context();
        region(&Pair {
            rel: "reference.md",
            fern,
            crozier,
            context: &context,
        })
        .expect("the rule runs")
    }

    #[test]
    fn the_fitted_alternative_s_argument_then_its_imports_are_claimed() {
        let fern = [
            "from fern import FernApi, TcpState, TcpStateComponentType",
            "client.create(",
            "    desired_state=TcpState(",
            "        component_type=TcpStateComponentType.TCPUDP,",
            "        backend={},",
            "    ),",
            ")",
        ];
        let crozier = [
            "from fern import FernApi, WebState",
            "client.create(",
            "    desired_state=WebState(",
            "        backend={},",
            "    ),",
            ")",
        ];
        assert_eq!(
            region_of(&fern, &crozier),
            Some(Region {
                fern: 2..6,
                crozier: 2..5
            })
        );
        // With the argument accounted for, the import line is.
        let mut replaced: Vec<&str> = crozier[..2].to_vec();
        replaced.extend_from_slice(&fern[2..]);
        assert_eq!(
            region_of(&fern, &replaced),
            Some(Region {
                fern: 0..1,
                crozier: 0..1
            })
        );
    }

    #[test]
    fn a_parenthesised_import_list_s_closer_is_claimed_with_its_opener_only() {
        let fern = [
            "from fern import (",
            "    Backend,",
            "    FernApi,",
            "    TcpState,",
            "    TcpStateComponentType,",
            ")",
            "client.create(",
            "    desired_state=TcpState(",
            "    ),",
            ")",
        ];
        let crozier = [
            "from fern import Backend, FernApi, WebState",
            "client.create(",
            "    desired_state=TcpState(",
            "    ),",
            ")",
        ];
        assert_eq!(
            region_of(&fern, &crozier),
            Some(Region {
                fern: 0..6,
                crozier: 0..1
            })
        );
        // A lone `)` with no parenthesised opener in its run is no import.
        let unopened = [
            "from fern import Backend, FernApi, TcpState",
            ")",
            "client.create(",
            "    desired_state=TcpState(",
            "    ),",
            ")",
        ];
        assert_eq!(region_of(&unopened, &crozier), None);
    }

    #[test]
    fn the_reverse_switch_or_an_unrelated_class_is_refused() {
        let web = [
            "client.create(",
            "    desired_state=WebState(",
            "    ),",
            ")",
        ];
        let tcp = [
            "client.create(",
            "    desired_state=TcpState(",
            "    ),",
            ")",
        ];
        let other = [
            "client.create(",
            "    desired_state=OtherState(",
            "    ),",
            ")",
        ];
        assert_eq!(region_of(&web, &tcp), None);
        assert_eq!(region_of(&tcp, &other), None);
        // An import difference alone, in a file with no contradicted variant.
        assert_eq!(
            region_of(&["from fern import A", "x"], &["from fern import B", "x"]),
            None
        );
    }

    #[test]
    fn a_list_item_s_fitted_alternative_is_claimed_only_under_its_own_keyword() {
        let context = Context::default().with_source_document(
            serde_json::from_value(serde_json::json!({
                "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
                "paths": {"/definitions": {"post": {"requestBody": {"content": {
                    "application/json": {
                        "schema": {"$ref": "#/components/schemas/Definition"},
                        "example": {"flow": [
                            {"name": "a", "steps": []},
                            {"name": "b", "assignedTo": ["1"]}]}}}},
                    "responses": {}}}},
                "components": {"schemas": {
                    "Definition": {"type": "object", "properties": {"flow": {
                        "type": "array", "items": {"anyOf": [
                            {"$ref": "#/components/schemas/Section"},
                            {"$ref": "#/components/schemas/Step"}]}}}},
                    "Section": {"type": "object", "required": ["name", "steps"]},
                    "Step": {"type": "object", "required": ["name"]}
                }}
            }))
            .expect("a document"),
        );
        let fern = [
            "client.create(",
            "    flow=[",
            "        Section(",
            "            name=\"b\",",
            "            steps=[",
            "                Step(",
            "                    name=\"name\",",
            "                )",
            "            ],",
            "        )",
            "    ],",
            ")",
        ];
        let crozier = [
            "client.create(",
            "    flow=[",
            "        Step(",
            "            name=\"b\",",
            "            assigned_to=[\"1\"],",
            "        )",
            "    ],",
            ")",
        ];
        let run = |fern: &[&str], crozier: &[&str]| {
            region(&Pair {
                rel: "README.md",
                fern,
                crozier,
                context: &context,
            })
            .expect("the rule runs")
        };
        assert_eq!(
            run(&fern, &crozier),
            Some(Region {
                fern: 2..10,
                crozier: 2..6
            })
        );
        // The same switch under another list's keyword is no such defect.
        let rename = |lines: &[&'static str]| -> Vec<&'static str> {
            lines
                .iter()
                .map(|line| {
                    if *line == "    flow=[" {
                        "    stages=["
                    } else {
                        line
                    }
                })
                .collect()
        };
        assert_eq!(run(&rename(&fern), &rename(&crozier)), None);
    }
}
