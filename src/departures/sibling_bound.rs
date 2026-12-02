//! `sibling-bound-variant-value`: a worked example constructing an inline
//! `oneOf`/`anyOf` alternative that restates, without a type, a property the
//! union's sibling `properties` declare as a scalar. qredence-fleet-rlm's
//! `SettingsPolicyPatchRequest` restates `scope: {not: {type: null}}` in its
//! first arm beside `scope: anyOf [string pattern, null]`. The certified pair
//! types the field unknown and passes `scope={"key": "value"}`, which the
//! declaration rejects; crozier keeps the unknown type and passes the wire
//! name (`scope="scope"`), or `1`, `1.1` or `True` for an integer, number or
//! boolean declaration.

use crate::openapi::{OpenApi, Schema};

use super::{argument_names, example_file, keyword_argument_line, visit_source_schemas, Pair};

/// The pair's free-form placeholder.
const PLACEHOLDER: &str = "{\"key\": \"value\"}";

/// The non-null type `schema` declares itself.
fn own_kind(schema: &Schema) -> Option<&str> {
    schema
        .ty
        .as_ref()
        .and_then(crate::openapi::TypeField::primary)
        .filter(|kind| *kind != "null")
}

/// The scalar type `schema` declares, directly or as its first non-null
/// inline alternative.
fn scalar_kind(schema: &Schema) -> Option<&str> {
    own_kind(schema).or_else(|| {
        schema
            .any_of
            .iter()
            .chain(&schema.one_of)
            .flatten()
            .filter(|member| member.reference.is_none())
            .find_map(own_kind)
    })
}

/// The scalar kind of each property an inline union alternative restates
/// without a type, reference or example where the union's sibling
/// `properties` declare it a scalar, keyed by wire name.
fn bound_properties(source: &OpenApi) -> Vec<(String, String)> {
    let mut out = Vec::new();
    visit_source_schemas(Some(source), &mut |schema| {
        for alternative in schema.one_of.iter().chain(&schema.any_of).flatten() {
            if alternative.reference.is_some() {
                continue;
            }
            for (wire, restated) in &alternative.properties {
                let Some(kind) = schema.properties.get(wire).and_then(scalar_kind) else {
                    continue;
                };
                if restated.ty.is_none()
                    && restated.reference.is_none()
                    && restated.example.is_none()
                    && restated.examples.is_empty()
                {
                    out.push((wire.clone(), kind.to_string()));
                }
            }
        }
    });
    out
}

/// The value crozier passes for a property bound to a `kind` declaration.
fn bound_value(wire: &str, kind: &str) -> Option<String> {
    match kind {
        "string" => Some(format!("{wire:?}")),
        "integer" => Some("1".to_string()),
        "number" => Some("1.1".to_string()),
        "boolean" => Some("True".to_string()),
        _ => None,
    }
}

/// `sibling-bound-variant-value`: an argument line where Fern passes its
/// free-form placeholder and crozier the value a bound property takes.
pub(super) fn line(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    if !example_file(pair.rel) {
        return false;
    }
    let (Some((fern_indent, fern_name, fern_value)), Some((indent, name, value))) =
        (keyword_argument_line(fern), keyword_argument_line(crozier))
    else {
        return false;
    };
    if fern_indent != indent || fern_name != name || fern_value != PLACEHOLDER {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    bound_properties(source).iter().any(|(wire, kind)| {
        argument_names(wire, name) && bound_value(wire, kind).as_deref() == Some(value)
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn context() -> Context {
        let source: OpenApi = serde_json::from_value(serde_json::json!({
            "openapi": "3.1.0", "paths": {}, "components": {"schemas": {"Patch": {
                "type": "object",
                "oneOf": [
                    {"properties": {"scope": {"not": {"type": "null"}}, "count": {"not": {"type": "null"}},
                        "note": {"not": {"type": "null"}}}, "required": ["scope", "count", "note"]},
                    {"properties": {"profile": {"not": {"type": "null"}}}, "required": ["profile"]}
                ],
                "properties": {
                    "scope": {"anyOf": [{"type": "string", "pattern": "^[a-z]+$"}, {"type": "null"}]},
                    "count": {"type": "integer"},
                    "note": {"type": "object"}
                }
            }}}
        }))
        .expect("a document");
        Context::from_sources([], std::iter::empty()).with_source_document(source)
    }

    fn claims(context: &Context, rel: &str, fern: &str, crozier: &str) -> bool {
        let lines = [crozier];
        line(
            &Pair {
                rel,
                fern: &[],
                crozier: &lines,
                context,
            },
            fern,
            crozier,
        )
    }

    #[test]
    fn a_restated_property_passes_the_value_its_sibling_declaration_takes() {
        let context = context();
        let rel = "src/fern/client.py";
        let fern = "        scope={\"key\": \"value\"},";
        assert!(claims(&context, rel, fern, "        scope=\"scope\","));
        assert!(claims(
            &context,
            "reference.md",
            "    count={\"key\": \"value\"},",
            "    count=1,"
        ));
        // Another value, another placeholder, an object declaration, or a
        // file that is no worked example.
        assert!(!claims(&context, rel, fern, "        scope=\"other\","));
        assert!(!claims(
            &context,
            rel,
            "        scope=\"scope\",",
            "        scope=\"x\","
        ));
        assert!(!claims(
            &context,
            rel,
            "        note={\"key\": \"value\"},",
            "        note=\"note\","
        ));
        assert!(!claims(
            &context,
            "src/fern/types/patch.py",
            fern,
            "        scope=\"scope\","
        ));
    }
}
