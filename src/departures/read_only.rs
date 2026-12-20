//! `read-only-request-example-field`: a request body's worked example built
//! from a declared example that gives a `readOnly: true` property a value. The
//! certified pair passes that property where the body is an undiscriminated
//! union of models (ctrlX's `create_interface` passes
//! `request=Interface(name=…, link=True, …)`); crozier leaves out every
//! server-populated property of a request, as the pair itself does elsewhere.

use std::collections::BTreeSet;

use super::{Pair, Region};

/// The wire name of every property whose own schema, or the schema its `$ref`
/// names, is `readOnly: true`.
fn read_only_properties(source: &crate::openapi::OpenApi) -> BTreeSet<String> {
    let mut out = BTreeSet::new();
    super::visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            let referenced = property
                .reference
                .as_deref()
                .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
                .and_then(|name| source.components.schemas.get(name));
            if property.read_only == Some(true)
                || referenced.is_some_and(|schema| schema.read_only == Some(true))
            {
                out.insert(wire.clone());
            }
        }
    });
    out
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
        .derived("read_only_properties", || read_only_properties(source));
    if read_only.is_empty() {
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
        if added.is_empty() && contiguous && read_only_argument(&lines, &read_only) {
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
        // A read-only value crozier writes differently is no omission.
        let fern = ["    request=Interface(", "        link=True,", "    ),"];
        let other = ["    request=Interface(", "        link=False,", "    ),"];
        assert_eq!(region_of(&fern, &other), None);
    }
}
