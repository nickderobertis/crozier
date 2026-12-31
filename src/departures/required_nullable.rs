//! `docstring-required-nullable-none`: a client docstring's worked call
//! passing `None` for a body property its schema both requires and makes
//! nullable. The generated signature types such a property optional, and the
//! certified pair's docstring leaves it out, so the body the call sends lacks
//! a property the schema requires and a request validator rejects it;
//! `reference.md` already passes it as `None`. crozier's docstring passes it
//! `None` too.

use crate::openapi::{OpenApi, Schema, TypeField};

use super::{
    argument_names, high_level_client, keyword_argument_line, visit_source_schemas, Pair, Region,
};

/// Whether `property` admits `null`: its own `nullable`, a 3.1 `type` that is
/// `null` (OpenSlack's `priorCheckpoint`) or a list naming it, a `null`
/// alternative, or the same of the component it references.
fn nullable(property: &Schema, source: &OpenApi) -> bool {
    property.nullable_at_references()
        || matches!(&property.ty, Some(TypeField::Single(ty)) if ty == "null")
        || property
            .reference
            .as_deref()
            .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
            .and_then(|name| source.components.schemas.get(name))
            .is_some_and(Schema::nullable_at_references)
}

/// The wire name of every property some schema of `source` requires and makes
/// nullable.
pub(super) fn names(source: &OpenApi) -> Vec<String> {
    let mut out = Vec::new();
    visit_source_schemas(Some(source), &mut |schema| {
        for name in &schema.required {
            if schema
                .properties
                .get(name)
                .is_some_and(|property| nullable(property, source))
            {
                out.push(name.clone());
            }
        }
    });
    out
}

/// Whether `keyword` passes the body property `wire`: by its own argument
/// name, or by the one a property sharing a parameter's name takes, prefixed
/// with its operation's request (`submit_error_page_request_name`).
fn passes(wire: &str, keyword: &str) -> bool {
    argument_names(wire, keyword)
        || keyword
            .match_indices("_request_")
            .any(|(at, joint)| at > 0 && argument_names(wire, &keyword[at + joint.len()..]))
}

/// `docstring-required-nullable-none`: a line only crozier writes in a client
/// docstring, `<name>=None,`, for a required nullable body property.
pub(super) fn added(pair: &Pair<'_>, crozier: &str) -> bool {
    if !high_level_client(pair.rel) {
        return false;
    }
    let Some((_, name, "None")) = keyword_argument_line(crozier) else {
        return false;
    };
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    pair.context
        .derived("required_nullable_names", || names(source))
        .iter()
        .any(|wire| passes(wire, name))
}

/// Whether `line` passes a required nullable property of `names` as `None`.
pub(super) fn none_argument(line: &str, names: &[String]) -> bool {
    keyword_argument_line(line).is_some_and(|(_, name, value)| {
        value == "None" && names.iter().any(|wire| passes(wire, name))
    })
}

/// `text` with its whitespace removed and each trailing comma before a
/// closing bracket dropped: one call spelled on one line or exploded over
/// several reads the same.
fn flattened(text: &str) -> String {
    let mut out: String = text.chars().filter(|c| !c.is_whitespace()).collect();
    for close in [")", "]", "}"] {
        out = out.replace(&format!(",{close}"), close);
    }
    out
}

/// The net brackets `line` opens, outside its string literals.
fn depth(line: &str) -> isize {
    let mut quote = None;
    let mut escaped = false;
    let mut net = 0;
    for c in line.chars() {
        match quote {
            Some(open) => {
                if escaped {
                    escaped = false;
                } else if c == '\\' {
                    escaped = true;
                } else if c == open {
                    quote = None;
                }
            }
            None => match c {
                '"' | '\'' => quote = Some(c),
                '(' | '[' | '{' => net += 1,
                ')' | ']' | '}' => net -= 1,
                _ => {}
            },
        }
    }
    net
}

/// The index of the line closing the bracket `lines[start]` leaves open.
fn closing(lines: &[&str], start: usize) -> Option<usize> {
    let mut open = 0;
    for (index, line) in lines.iter().enumerate().skip(start) {
        open += depth(line);
        if open <= 0 {
            return (index > start).then_some(index);
        }
    }
    None
}

/// How many lines above a `None` argument the call ruff exploded for it may
/// open: past this, the enclosing call is no single line Fern writes.
const REACH: usize = 60;

/// `docstring-required-nullable-none` where the added argument explodes its
/// call: Fern's one line `messages=[UserMessage()],` is crozier's
/// `messages=[` … `UserMessage(` `content=None,` `)` `],`, ruff keeping the
/// call exploded for its trailing comma. The region is the exploded lines,
/// from a line opening a bracket to the line closing it, which without their
/// `None` arguments flatten to Fern's line.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !high_level_client(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let lines = pair.crozier;
    let mut names = None;
    for (at, line) in lines.iter().enumerate() {
        if !line.trim_end().ends_with("=None,") {
            continue;
        }
        let names = names.get_or_insert_with(|| {
            pair.context
                .derived("required_nullable_names", || self::names(source))
        });
        if !none_argument(line, names) {
            continue;
        }
        for start in (at.saturating_sub(REACH)..at).rev() {
            if depth(lines[start]) <= 0 {
                continue;
            }
            let Some(last) = closing(lines, start) else {
                continue;
            };
            if last < at {
                continue;
            }
            let window = &lines[start..=last];
            if window.iter().any(|line| line.trim().is_empty()) {
                break;
            }
            let end = last + 1;
            let kept: Vec<&str> = window
                .iter()
                .filter(|line| !none_argument(line, names))
                .copied()
                .collect();
            // One kept line is no reflow: the None argument was only
            // added beside it, which `added` explains on its own.
            if kept.len() < 2 {
                continue;
            }
            let wanted = flattened(&kept.concat());
            let indent = &window[0][..window[0].len() - window[0].trim_start().len()];
            let Some(fern) = pair
                .fern
                .iter()
                .enumerate()
                .filter(|(_, fern)| {
                    fern.starts_with(indent)
                        && !fern[indent.len()..].starts_with(' ')
                        && flattened(fern) == wanted
                })
                .map(|(index, _)| index)
                .min_by_key(|index| index.abs_diff(start))
            else {
                continue;
            };
            return Ok(Some(Region {
                fern: fern..fern + 1,
                crozier: start..end,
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
        let source: OpenApi = serde_json::from_value(serde_json::json!({
            "openapi": "3.0.3", "paths": {}, "components": {"schemas": {
                "Commit": {
                    "type": "object",
                    "required": ["expected", "binding", "seal"],
                    "properties": {
                        "expected": {"nullable": true},
                        "binding": {"type": "string"},
                        "seal": {"$ref": "#/components/schemas/Seal"},
                        "note": {"type": "string", "nullable": true}
                    }
                },
                "Seal": {"type": "object", "nullable": true}
            }}
        }))
        .expect("a document");
        Context::from_sources([], std::iter::empty()).with_source_document(source)
    }

    fn claims(context: &Context, rel: &str, crozier: &str) -> bool {
        let lines = [crozier];
        added(
            &Pair {
                rel,
                fern: &[],
                crozier: &lines,
                context,
            },
            crozier,
        )
    }

    #[test]
    fn a_none_argument_exploding_its_constructor_is_the_departure_too() {
        let context = context();
        let fern = [
            "        client.commits.create(",
            "            items=[Item()],",
            "        )",
        ];
        let crozier = [
            "        client.commits.create(",
            "            items=[",
            "                Item(",
            "                    expected=None,",
            "                )",
            "            ],",
            "        )",
        ];
        let region = |crozier: &[&str]| {
            super::region(&Pair {
                rel: "src/fern/commits/client.py",
                fern: &fern,
                crozier,
                context: &context,
            })
            .expect("the rule reads the pair")
        };
        assert_eq!(
            region(&crozier),
            Some(Region {
                fern: 1..2,
                crozier: 1..6
            })
        );
        // A None for a property that is not required and nullable, or an
        // exploded call holding anything more, is not the departure.
        let mut other = crozier;
        other[3] = "                    binding=None,";
        assert_eq!(region(&other), None);
        let mut more = crozier;
        more[4] = "                    note=\"x\",";
        assert_eq!(region(&more), None);
        // A constructor inside a map, exploded over more None arguments
        // than a few lines hold, is the same departure.
        let fern = [
            "        client.commits.create(",
            "            stats={\"key\": Stats()},",
            "        )",
        ];
        let mut mapped = vec![
            "        client.commits.create(",
            "            stats={",
            "                \"key\": Stats(",
        ];
        mapped.extend(["                    expected=None,"; 12]);
        mapped.extend(["                )", "            },", "        )"]);
        assert_eq!(
            super::region(&Pair {
                rel: "src/fern/commits/client.py",
                fern: &fern,
                crozier: &mapped,
                context: &context,
            })
            .expect("the rule reads the pair"),
            Some(Region {
                fern: 1..2,
                crozier: 1..17
            })
        );
        // Nor is a run of None arguments closing a call Fern writes
        // exploded too, beside a `)` Fern writes elsewhere at that depth.
        let fern = [
            "        client.commits.create(",
            "            id=\"id\",",
            "        )",
            "",
            "            x(",
            "            )",
        ];
        let trailing = [
            "        client.commits.create(",
            "            id=\"id\",",
            "            expected=None,",
            "        )",
            "",
            "            x(",
            "            )",
        ];
        assert_eq!(
            super::region(&Pair {
                rel: "src/fern/commits/client.py",
                fern: &fern,
                crozier: &trailing,
                context: &context,
            })
            .expect("the rule reads the pair"),
            None
        );
        // A None argument added after a line Fern also writes is no
        // exploded constructor: no region, the line is `added`'s alone.
        let fern = [
            "        client.commits.create(",
            "            items=[],",
            "        )",
        ];
        let added = [
            "        client.commits.create(",
            "            items=[],",
            "            expected=None,",
            "        )",
        ];
        assert_eq!(
            super::region(&Pair {
                rel: "src/fern/commits/client.py",
                fern: &fern,
                crozier: &added,
                context: &context,
            })
            .expect("the rule reads the pair"),
            None
        );
    }

    #[test]
    fn a_required_nullable_property_is_passed_none_in_the_docstring() {
        let context = context();
        let client = "src/fern/commits/client.py";
        assert!(claims(&context, client, "            expected=None,"));
        // Nullable through the component it references.
        assert!(claims(&context, client, "            seal=None,"));
        // Named after its operation's request, beside a parameter of its name.
        assert!(claims(
            &context,
            client,
            "            create_commit_request_expected=None,"
        ));
        assert!(!claims(
            &context,
            client,
            "            create_commit_request_binding=None,"
        ));
        // Required but not nullable, nullable but not required, a value that
        // is not None, or a file that is no client docstring.
        assert!(!claims(&context, client, "            binding=None,"));
        assert!(!claims(&context, client, "            note=None,"));
        assert!(!claims(&context, client, "            expected=1,"));
        assert!(!claims(&context, "reference.md", "    expected=None,"));
    }
}
