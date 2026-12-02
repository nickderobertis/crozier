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

fn switches(source: &OpenApi) -> BTreeSet<Switch> {
    let examples = example_objects(source);
    let mut out = BTreeSet::new();
    super::visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            let property = resolve(source, property);
            if property.discriminator.is_some() {
                continue;
            }
            let members: Vec<(String, BTreeSet<String>)> = property
                .one_of
                .iter()
                .chain(&property.any_of)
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
                .collect();
            for value in examples
                .iter()
                .filter_map(|object| object.get(wire)?.as_object())
            {
                let fits = |names: &BTreeSet<String>| names.iter().all(|n| value.contains_key(n));
                for (contradicted, names) in &members {
                    if fits(names) {
                        continue;
                    }
                    for (fitted, other) in &members {
                        if fitted != contradicted && fits(other) {
                            out.insert(Switch {
                                wire: wire.clone(),
                                contradicted: contradicted.clone(),
                                fitted: fitted.clone(),
                            });
                        }
                    }
                }
            }
        }
    });
    out
}

/// The `kw=Class(` argument line opening a constructor, as its indent, keyword
/// and class.
fn opener(line: &str) -> Option<(&str, &str, &str)> {
    let trimmed = line.trim_start();
    let indent = &line[..line.len() - trimmed.len()];
    let (keyword, class) = trimmed.strip_suffix('(')?.split_once('=')?;
    (super::python_identifier(keyword) && super::python_identifier(class))
        .then_some((indent, keyword, class))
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
    let switches = switches(source);
    if switches.is_empty() {
        return Ok(None);
    }
    let matches = |keyword: &str, fern: &str, crozier: &str| {
        switches.iter().any(|switch| {
            super::argument_names(&switch.wire, keyword)
                && switch.contradicted == fern
                && switch.fitted == crozier
        })
    };
    let fern_openers: Vec<usize> = (0..pair.fern.len())
        .filter(|&i| opener(pair.fern[i]).is_some())
        .collect();
    let crozier_openers: Vec<usize> = (0..pair.crozier.len())
        .filter(|&j| opener(pair.crozier[j]).is_some())
        .collect();
    // Openers pair in order where both sides open the same keyword at the
    // same indent.
    let (mut a, mut b) = (0, 0);
    while a < fern_openers.len() && b < crozier_openers.len() {
        let (i, j) = (fern_openers[a], crozier_openers[b]);
        let (Some((fi, fk, fc)), Some((ci, ck, cc))) =
            (opener(pair.fern[i]), opener(pair.crozier[j]))
        else {
            break;
        };
        if fi != ci || fk != ck {
            if i <= j {
                a += 1;
            } else {
                b += 1;
            }
            continue;
        }
        if fc != cc && matches(fk, fc, cc) {
            let (Some(fe), Some(ce)) = (closer(pair.fern, i, fi), closer(pair.crozier, j, ci))
            else {
                return Ok(None);
            };
            return Ok(Some(Region {
                fern: i..fe + 1,
                crozier: j..ce + 1,
            }));
        }
        a += 1;
        b += 1;
    }
    // Every switched argument is accounted for: the imports it moved remain,
    // in a file whose Fern side constructs a contradicted alternative.
    let contradicted = pair.fern.iter().any(|line| {
        opener(line).is_some_and(|(_, keyword, class)| {
            switches.iter().any(|switch| {
                super::argument_names(&switch.wire, keyword) && switch.contradicted == class
            })
        })
    });
    if !contradicted {
        return Ok(None);
    }
    let ops = crate::parity::align_lines(pair.fern, pair.crozier);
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
        if removed.iter().all(|&i| import_line(pair.fern[i]))
            && added.iter().all(|&j| import_line(pair.crozier[j]))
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
}
