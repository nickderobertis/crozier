//! `read-only-request-example-field`: a request body's worked example built
//! from a declared example that gives a `readOnly: true` property a value. The
//! certified pair passes that property where the body is an undiscriminated
//! union of models (ctrlX's `create_interface` passes
//! `request=Interface(name=…, link=True, …)`); crozier leaves out every
//! server-populated property of a request, as the pair itself does elsewhere.

use std::collections::BTreeSet;

use super::{Pair, Region};

/// A component named by a local `$ref`.
fn component<'a>(
    source: &'a crate::openapi::OpenApi,
    reference: &str,
) -> Option<&'a crate::openapi::Schema> {
    let name = reference.strip_prefix("#/components/schemas/")?;
    source.components.schemas.get(name)
}

/// The wire names a schema declares `readOnly: true`, itself or through the
/// component a property names, with those of every `$ref` and `allOf` member it
/// is built from.
fn own_read_only(
    source: &crate::openapi::OpenApi,
    schema: &crate::openapi::Schema,
    visited: &mut BTreeSet<String>,
    out: &mut BTreeSet<String>,
) {
    if let Some(reference) = &schema.reference {
        if visited.insert(reference.clone()) {
            if let Some(target) = component(source, reference) {
                own_read_only(source, target, visited, out);
            }
        }
    }
    for (wire, property) in &schema.properties {
        let referenced = property
            .reference
            .as_deref()
            .and_then(|reference| component(source, reference));
        if property.read_only == Some(true)
            || referenced.is_some_and(|schema| schema.read_only == Some(true))
        {
            out.insert(wire.clone());
        }
    }
    for member in schema.all_of.iter().flatten() {
        own_read_only(source, member, visited, out);
    }
}

/// The read-only wire names of every class a worked call can build, by class: a
/// component's own, and for a tagged union's variant wrapper (`Union_Tag`) those
/// of the union and of the variant its tag selects.
fn read_only_by_class(source: &crate::openapi::OpenApi) -> ReadOnlyByClass {
    let mut classes = ReadOnlyByClass::new();
    for (name, schema) in &source.components.schemas {
        let class = crate::naming::class_name(name);
        let mut base = BTreeSet::new();
        own_read_only(source, schema, &mut BTreeSet::new(), &mut base);
        if let Some(discriminator) = &schema.discriminator {
            let mapped = discriminator
                .mapping
                .iter()
                .map(|(tag, target)| (tag.clone(), target.clone()));
            let listed = [&schema.one_of, &schema.any_of]
                .into_iter()
                .flat_map(|members| members.iter().flatten())
                .filter_map(|member| member.reference.clone())
                .map(|target| {
                    let tag = target.rsplit('/').next().unwrap_or_default().to_string();
                    (tag, target)
                });
            for (tag, target) in mapped.chain(listed) {
                let mut variant = base.clone();
                if let Some(target) = component(source, &target) {
                    own_read_only(source, target, &mut BTreeSet::new(), &mut variant);
                }
                classes
                    .entry(format!("{class}_{}", crate::naming::class_name(&tag)))
                    .or_default()
                    .extend(variant);
            }
        }
        classes.entry(class).or_default().extend(base);
    }
    classes
}

type ReadOnlyByClass = std::collections::BTreeMap<String, BTreeSet<String>>;

/// The class whose call encloses the line at `start`: the nearest shallower line
/// above it, `Class(` or `<kw>=Class(`.
fn enclosing_class<'a>(lines: &[&'a str], start: usize) -> Option<&'a str> {
    let depth = indent(lines.get(start)?);
    let opener = lines[..start]
        .iter()
        .rev()
        .find(|line| !line.trim().is_empty() && indent(line) < depth)?
        .trim();
    let call = opener.strip_suffix('(')?;
    let class = call.rsplit_once('=').map_or(call, |(_, class)| class);
    super::python_identifier(class).then_some(class)
}

/// The indent of a line.
fn indent(line: &str) -> usize {
    line.len() - line.trim_start().len()
}

/// Whether a run of Fern-only lines is exactly one keyword argument naming a
/// read-only property: its first line `<kw>=…` and, for a value spanning
/// lines, every later line indented deeper but the last, which closes it.
fn read_only_argument(lines: &[&str], read_only: &BTreeSet<String>) -> bool {
    let Some((first, rest)) = lines.split_first() else {
        return false;
    };
    let Some((_, keyword, _)) = super::keyword_argument_line(first).or_else(|| {
        // A value opening on this line: `<kw>=Class(`, `<kw>=[` or `<kw>={`.
        let trimmed = first.trim_start();
        let (keyword, value) = trimmed.split_once('=')?;
        (super::python_identifier(keyword)
            && (value.ends_with('(') || value.ends_with('[') || value.ends_with('{')))
        .then_some(("", keyword, value))
    }) else {
        return false;
    };
    if !read_only
        .iter()
        .any(|wire| super::argument_names(wire, keyword))
    {
        return false;
    }
    let base = indent(first);
    match rest.split_last() {
        None => first.trim_end().ends_with(','),
        Some((last, middle)) => {
            middle.iter().all(|line| indent(line) > base)
                && indent(last) == base
                && last.trim_start().starts_with([')', ']', '}'])
                && last.trim_end().ends_with(',')
        }
    }
}

/// The region rule: the first run of lines only Fern's side holds that is one
/// argument passing a read-only property, in a worked example.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let read_only = pair
        .context
        .derived("read_only_by_class", || read_only_by_class(source));
    if read_only.values().all(BTreeSet::is_empty) {
        return Ok(None);
    }
    let ops = pair.alignment();
    let mut index = 0;
    let mut next_crozier = 0;
    while index < ops.len() {
        if let crate::parity::Op::Equal(_, j) = ops[index] {
            next_crozier = j + 1;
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
        let Some(&start) = removed.first() else {
            continue;
        };
        let lines: Vec<&str> = removed.iter().map(|&i| pair.fern[i]).collect();
        let contiguous = removed.windows(2).all(|pair| pair[1] == pair[0] + 1);
        let declared = enclosing_class(pair.fern, start).and_then(|class| read_only.get(class));
        if added.is_empty()
            && contiguous
            && declared.is_some_and(|declared| read_only_argument(&lines, declared))
        {
            return Ok(Some(Region {
                fern: start..removed[removed.len() - 1] + 1,
                crozier: next_crozier..next_crozier,
            }));
        }
    }
    Ok(None)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn region_of(fern: &[&str], crozier: &[&str]) -> Option<Region> {
        let context = Context::default().with_source_document(
            serde_json::from_value(serde_json::json!({
                "openapi": "3.0.0", "info": {"title": "t", "version": "1"}, "paths": {},
                "components": {"schemas": {
                    "Interface": {"type": "object", "required": ["name"], "properties": {
                        "name": {"type": "string"},
                        "link": {"type": "boolean", "readOnly": true},
                        "stats": {"$ref": "#/components/schemas/Stats"},
                        "kind": {"type": "string"}
                    }},
                    "Stats": {"type": "object", "readOnly": true,
                        "properties": {"rx": {"type": "integer"}}}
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

    #[test]
    fn a_read_only_argument_only_fern_passes_is_claimed() {
        let fern = [
            "    request=Interface(",
            "        name=\"bridge0\",",
            "        link=True,",
            "        kind=\"bridge\",",
            "    ),",
        ];
        let crozier = [
            "    request=Interface(",
            "        name=\"bridge0\",",
            "        kind=\"bridge\",",
            "    ),",
        ];
        assert_eq!(
            region_of(&fern, &crozier),
            Some(Region {
                fern: 2..3,
                crozier: 2..2
            })
        );
        // A read-only model's value spanning lines, through its `$ref`.
        let fern = [
            "    request=Interface(",
            "        name=\"bridge0\",",
            "        stats=Stats(",
            "            rx=1,",
            "        ),",
            "    ),",
        ];
        assert_eq!(
            region_of(
                &fern,
                &crozier[..2]
                    .iter()
                    .chain(&crozier[3..])
                    .copied()
                    .collect::<Vec<_>>()
            ),
            Some(Region {
                fern: 2..5,
                crozier: 2..2
            })
        );
    }

    #[test]
    fn any_other_argument_or_a_changed_value_is_refused() {
        let crozier = [
            "    request=Interface(",
            "        name=\"bridge0\",",
            "    ),",
        ];
        let kind = [
            "    request=Interface(",
            "        name=\"bridge0\",",
            "        kind=\"bridge\",",
            "    ),",
        ];
        assert_eq!(region_of(&kind, &crozier), None);
        // `rx` is read-only on no schema, and `link` is not one of `Stats`'s own.
        let stats = ["    request=Stats(", "        link=True,", "    ),"];
        assert_eq!(region_of(&stats, &["    request=Stats(", "    ),"]), None);
        // A read-only value crozier writes differently is no omission.
        let fern = ["    request=Interface(", "        link=True,", "    ),"];
        let other = ["    request=Interface(", "        link=False,", "    ),"];
        assert_eq!(region_of(&fern, &other), None);
    }
}
