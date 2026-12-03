//! `docstring-required-nullable-none`: a client docstring's worked call
//! passing `None` for a body property its schema both requires and makes
//! nullable. The generated signature types such a property optional, and the
//! certified pair's docstring leaves it out, so the body the call sends lacks
//! a property the schema requires and a request validator rejects it;
//! `reference.md` already passes it as `None`. crozier's docstring passes it
//! `None` too.

use crate::openapi::{OpenApi, Schema};

use super::{argument_names, high_level_client, keyword_argument_line, visit_source_schemas, Pair};

/// Whether `property` admits `null`: its own `nullable`, a 3.1 `type` list
/// naming `null`, a `null` alternative, or the same of the component it
/// references.
fn nullable(property: &Schema, source: &OpenApi) -> bool {
    property.nullable_at_references()
        || property
            .reference
            .as_deref()
            .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
            .and_then(|name| source.components.schemas.get(name))
            .is_some_and(Schema::nullable_at_references)
}

/// The wire name of every property some schema of `source` requires and makes
/// nullable.
fn required_nullable(source: &OpenApi) -> Vec<String> {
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
    required_nullable(source)
        .iter()
        .any(|wire| argument_names(wire, name))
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
    fn a_required_nullable_property_is_passed_none_in_the_docstring() {
        let context = context();
        let client = "src/fern/commits/client.py";
        assert!(claims(&context, client, "            expected=None,"));
        // Nullable through the component it references.
        assert!(claims(&context, client, "            seal=None,"));
        // Required but not nullable, nullable but not required, a value that
        // is not None, or a file that is no client docstring.
        assert!(!claims(&context, client, "            binding=None,"));
        assert!(!claims(&context, client, "            note=None,"));
        assert!(!claims(&context, client, "            expected=1,"));
        assert!(!claims(&context, "reference.md", "    expected=None,"));
    }
}
