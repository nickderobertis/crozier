//! The types crozier keeps where the certified pair (Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0) types an argument or field differently from what
//! the specification declares. Each rule is one `kind: usefulness` entry the
//! certified-pair gap ledger's planner ruling grants ("crozier-more-useful rows
//! become catalogued departures"):
//!
//! - `nullable-path-parameter-required`: a required path parameter whose
//!   schema says `nullable`, which crozier keeps a plain required argument.
//! - `nullable-map-value-declared`: a map made nullable through `anyOf [map,
//!   null]`, whose values crozier types as the map declares them.
//! - `typeless-nested-map-value`: a typeless map of typeless maps, which
//!   crozier types to the innermost value the schema names.
//! - `unrequired-typeless-object-body-optional`: a `required: false` body of a
//!   bare `{type: object}`, which crozier keeps optional.
//!
//! Every rule checks the source document, so a line is admitted only where the
//! document declares the shape the departure names.

use super::{argument_names, source_operations, visit_source_schemas, Pair};
use crate::openapi::{AdditionalProperties, OpenApi, ParameterLocation, Schema};

/// A `client.py` or `raw_client.py` module, where a method signature and its
/// docstring live.
fn is_client_module(rel: &str) -> bool {
    rel.ends_with("/client.py") || rel.ends_with("/raw_client.py")
}

/// The three spellings of one argument's annotation in an SDK: the signature's
/// `<name>: <type>…`, the docstring's `<name> : <type>` and `reference.md`'s
/// `**<name>:** `<type>`…`. For `line` (indentation kept apart), the argument's
/// name, the annotation and the text before and after it.
fn annotation(rel: &str, line: &str) -> Option<Annotated> {
    let indent = line.len() - line.trim_start().len();
    let body = line.trim_start();
    if rel == "reference.md" {
        let rest = body.strip_prefix("**")?;
        let (name, rest) = rest.split_once(":** `")?;
        let (ty, tail) = rest.split_once('`')?;
        return Some(Annotated {
            head: format!("**{name}:** `"),
            name: name.to_string(),
            ty: ty.to_string(),
            tail: format!("`{tail}"),
        });
    }
    if !is_client_module(rel) || indent == 0 {
        return None;
    }
    let indent = &line[..indent];
    if let Some((name, ty)) = body.split_once(" : ") {
        return Some(Annotated {
            head: format!("{indent}{name} : "),
            name: name.to_string(),
            ty: ty.to_string(),
            tail: String::new(),
        });
    }
    let (name, rest) = body.split_once(": ")?;
    let (ty, tail) = match rest.strip_suffix(" = None,") {
        Some(ty) => (ty, " = None,"),
        None => (rest.strip_suffix(',')?, ","),
    };
    Some(Annotated {
        head: format!("{indent}{name}: "),
        name: name.to_string(),
        ty: ty.to_string(),
        tail: tail.to_string(),
    })
}

/// One argument's annotation, split out of its line by [`annotation`].
struct Annotated {
    head: String,
    name: String,
    ty: String,
    tail: String,
}

impl Annotated {
    fn identifier(&self) -> bool {
        !self.name.is_empty()
            && self
                .name
                .chars()
                .all(|c| c.is_ascii_alphanumeric() || c == '_')
    }
}

/// Whether a schema admits `null` by its own declaration: OpenAPI 3.0's
/// `nullable: true` or a 3.1 type list naming `null`.
fn declares_null(schema: &Schema) -> bool {
    schema.nullable == Some(true)
        || matches!(
            &schema.ty,
            Some(crate::openapi::TypeField::Multiple(types)) if types.iter().any(|ty| ty == "null")
        )
}

/// `nullable-path-parameter-required`: in a client module's signature or
/// docstring, or a `reference.md` parameter row, Fern's
/// `typing.Optional[<type>]` against crozier's `<type>` for a required path
/// parameter whose own inline schema declares `nullable` (or a `null` type).
/// Every other byte of the line, including the signature's trailing comma
/// with no default, is the same.
pub(super) fn nullable_path_parameter_required(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let Some(ours) = annotation(pair.rel, crozier) else {
        return false;
    };
    if !ours.identifier() || ours.ty.starts_with("typing.Optional[") || ours.tail == " = None," {
        return false;
    }
    let expected = format!("{}typing.Optional[{}]{}", ours.head, ours.ty, ours.tail);
    expected == fern
        && nullable_path_parameters(source).any(|wire| argument_names(&wire, &ours.name))
}

/// The wire names of required path parameters whose inline schema admits null.
fn nullable_path_parameters(source: &OpenApi) -> impl Iterator<Item = String> + '_ {
    source_operations(source).flat_map(|(_, parameters)| {
        parameters
            .into_iter()
            .filter(|parameter| {
                parameter.location == Some(ParameterLocation::Path)
                    && parameter.required == Some(true)
                    && parameter.schema.as_ref().is_some_and(|schema| {
                        schema.reference.is_none()
                            && schema.any_of.is_none()
                            && schema.one_of.is_none()
                            && declares_null(schema)
                    })
            })
            .map(|parameter| parameter.name.clone())
            .collect::<Vec<_>>()
    })
}

/// `unrequired-typeless-object-body-optional`: in a client module's signature
/// or docstring, or a `reference.md` parameter row, Fern's required `request:
/// typing.Dict[str, typing.Any],` (`request : …`, `` `…` ``) against crozier's
/// `typing.Optional[…]`, the signature's with its `= None` default, for a
/// document holding an operation whose `required: false` JSON body is a bare
/// `{type: object}`.
pub(super) fn unrequired_typeless_object_body_optional(
    pair: &Pair<'_>,
    fern: &str,
    crozier: &str,
) -> bool {
    const BODY: &str = "typing.Dict[str, typing.Any]";
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let (Some(theirs), Some(ours)) = (annotation(pair.rel, fern), annotation(pair.rel, crozier))
    else {
        return false;
    };
    let signature = ours.tail == " = None,";
    theirs.name == "request"
        && ours.name == "request"
        && theirs.head == ours.head
        && theirs.ty == BODY
        && ours.ty == format!("typing.Optional[{BODY}]")
        && (if signature {
            theirs.tail == ","
        } else {
            theirs.tail == ours.tail
        })
        && source_operations(source).any(|(operation, _)| {
            operation.request_body.as_ref().is_some_and(|body| {
                body.required == Some(false)
                    && body
                        .content
                        .get("application/json")
                        .and_then(|media| media.schema.as_ref())
                        .is_some_and(bare_object)
            })
        })
}

/// `{type: object}` and nothing else that shapes it.
fn bare_object(schema: &Schema) -> bool {
    schema.reference.is_none()
        && schema.ty.as_ref().and_then(|ty| ty.primary()) == Some("object")
        && schema.properties.is_empty()
        && schema.additional_properties.is_none()
        && schema.all_of.is_none()
        && schema.any_of.is_none()
        && schema.one_of.is_none()
}

/// The field a model's field line declares: `    <name>: …`, one level in.
fn model_field(line: &str) -> Option<&str> {
    let body = line.strip_prefix("    ")?;
    if body.starts_with(' ') {
        return None;
    }
    let (name, _) = body.split_once(": ")?;
    name.chars()
        .all(|c| c.is_ascii_alphanumeric() || c == '_')
        .then_some(name)
}

/// The index just past the `]` closing the bracket opened at `open - 1`.
fn closing(text: &str, open: usize) -> Option<usize> {
    let mut depth = 1usize;
    for (offset, character) in text[open..].char_indices() {
        match character {
            '[' => depth += 1,
            ']' => {
                depth -= 1;
                if depth == 0 {
                    return Some(open + offset + 1);
                }
            }
            _ => {}
        }
    }
    None
}

/// `text` with each `typing.Dict[str, <value>]` rewritten by `rewrite(value)`
/// (`None` leaves it), outermost first; `None` when nothing was rewritten.
fn rewrite_maps(text: &str, rewrite: &dyn Fn(&str) -> Option<String>) -> Option<String> {
    const MAP: &str = "typing.Dict[str, ";
    let mut out = String::new();
    let mut rest = text;
    let mut changed = false;
    while let Some(at) = rest.find(MAP) {
        let open = at + MAP.len();
        let Some(end) = closing(rest, open) else {
            break;
        };
        let value = &rest[open..end - 1];
        out.push_str(&rest[..at]);
        if let Some(replaced) = rewrite(value) {
            out.push_str(&replaced);
            changed = true;
            rest = &rest[end..];
        } else {
            out.push_str(MAP);
            rest = &rest[open..];
        }
    }
    out.push_str(rest);
    changed.then_some(out)
}

/// The property names whose schema, through its `items` and union members,
/// holds a schema satisfying `shape`.
fn properties_holding(source: &OpenApi, shape: fn(&Schema) -> bool) -> Vec<String> {
    fn holds(schema: &Schema, shape: fn(&Schema) -> bool) -> bool {
        shape(schema)
            || schema
                .items
                .as_deref()
                .is_some_and(|items| holds(items, shape))
            || [&schema.any_of, &schema.one_of]
                .into_iter()
                .flatten()
                .flatten()
                .any(|member| holds(member, shape))
    }
    let mut found = Vec::new();
    visit_source_schemas(Some(source), &mut |schema: &Schema| {
        for (name, property) in &schema.properties {
            if holds(property, shape) {
                found.push(name.clone());
            }
        }
    });
    found
}

/// `anyOf`/`oneOf` of one map (`type: object`, `additionalProperties` a
/// schema, no properties) and a `type: null` member.
fn nullable_map_union(schema: &Schema) -> bool {
    let Some(members) = schema.any_of.as_ref().or(schema.one_of.as_ref()) else {
        return false;
    };
    let null = |member: &Schema| {
        member.reference.is_none() && member.ty.as_ref().and_then(|ty| ty.primary()) == Some("null")
    };
    let maps: Vec<_> = members.iter().filter(|member| !null(member)).collect();
    members.iter().any(null)
        && maps.len() == 1
        && maps[0].reference.is_none()
        && maps[0].ty.as_ref().and_then(|ty| ty.primary()) == Some("object")
        && maps[0].properties.is_empty()
        && matches!(
            &maps[0].additional_properties,
            Some(AdditionalProperties::Schema(value)) if !declares_null(value)
        )
}

/// `nullable-map-value-declared`: a model field line where Fern's
/// `typing.Dict[str, typing.Optional[<value>]]` is crozier's `typing.Dict[str,
/// <value>]`, every other byte the same, for a property whose schema (through
/// its items and union members) is an `anyOf` of one map and `null`.
pub(super) fn nullable_map_value_declared(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    if !pair.rel.ends_with(".py") {
        return false;
    }
    let Some(name) = model_field(crozier) else {
        return false;
    };
    let optional = |value: &str| {
        (!value.starts_with("typing.Optional[") && value != "typing.Any")
            .then(|| format!("typing.Dict[str, typing.Optional[{value}]]"))
    };
    rewrite_maps(crozier, &optional).as_deref() == Some(fern)
        && properties_holding(source, nullable_map_union)
            .iter()
            .any(|wire| argument_names(wire, name))
}

/// A map with no `type`, whose `additionalProperties` is itself a map with no
/// `type` and a value schema.
fn typeless_nested_map(schema: &Schema) -> bool {
    let typeless_map = |schema: &Schema| {
        schema.ty.is_none()
            && schema.reference.is_none()
            && schema.properties.is_empty()
            && schema.all_of.is_none()
            && schema.any_of.is_none()
            && schema.one_of.is_none()
    };
    typeless_map(schema)
        && matches!(
            &schema.additional_properties,
            Some(AdditionalProperties::Schema(inner)) if typeless_map(inner)
                && matches!(inner.additional_properties, Some(AdditionalProperties::Schema(_)))
        )
}

/// The rewrite of crozier's nested map `typing.Dict[str, typing.Dict[str,
/// <value>]]` to Fern's `typing.Dict[str, typing.Any]`.
fn collapse_nested(value: &str) -> Option<String> {
    let inner = value.strip_prefix("typing.Dict[str, ")?;
    (closing(value, "typing.Dict[str, ".len()) == Some(value.len()) && !inner.is_empty())
        .then(|| "typing.Dict[str, typing.Any]".to_string())
}

/// `typeless-nested-map-value`, aligned half: a model field line where Fern's
/// `typing.Dict[str, typing.Any]` is crozier's `typing.Dict[str,
/// typing.Dict[str, <value>]]`, every other byte the same, for a property
/// declaring a typeless map of typeless maps.
pub(super) fn typeless_nested_map_value(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    if !pair.rel.ends_with(".py") {
        return false;
    }
    let Some(name) = model_field(crozier) else {
        return false;
    };
    rewrite_maps(crozier, &collapse_nested).as_deref() == Some(fern)
        && properties_holding(source, typeless_nested_map)
            .iter()
            .any(|wire| argument_names(wire, name))
}

/// `typeless-nested-map-value`, crozier's line: the `from .<module> import
/// <Class>` of the innermost value's class, which Fern's file does not import,
/// where every other line of crozier's file naming the class is a field the
/// aligned half admits, which names it no longer once collapsed.
pub(super) fn typeless_nested_map_import(pair: &Pair<'_>, line: &str) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let Some((_, class)) = line
        .strip_prefix("from .")
        .and_then(|rest| rest.split_once(" import "))
    else {
        return false;
    };
    if !pair.rel.ends_with(".py")
        || class.is_empty()
        || !class.chars().all(|c| c.is_ascii_alphanumeric() || c == '_')
        || pair.fern.contains(&line)
    {
        return false;
    }
    let names = properties_holding(source, typeless_nested_map);
    let mentions = |text: &str| {
        text.split(|c: char| !(c.is_ascii_alphanumeric() || c == '_'))
            .any(|word| word == class)
    };
    let uses: Vec<&&str> = pair
        .crozier
        .iter()
        .filter(|other| **other != line && mentions(other))
        .collect();
    !uses.is_empty()
        && uses.iter().all(|used| {
            model_field(used)
                .is_some_and(|name| names.iter().any(|wire| argument_names(wire, name)))
                && rewrite_maps(used, &collapse_nested)
                    .is_some_and(|collapsed| !mentions(&collapsed))
        })
}

#[cfg(test)]
mod tests {
    use super::super::{AddedRule, Context, LineRule};
    use super::*;

    fn context(document: serde_json::Value) -> Context {
        Context::from_sources([], [])
            .with_source_document(serde_json::from_value(document).expect("a source document"))
    }

    fn holds(rule: LineRule, rel: &str, context: &Context, fern: &str, crozier: &str) -> bool {
        let (fern_lines, crozier_lines) = ([fern], [crozier]);
        rule(
            &Pair {
                rel,
                fern: &fern_lines,
                crozier: &crozier_lines,
                context,
            },
            fern,
            crozier,
        )
    }

    fn path_document(schema: serde_json::Value) -> serde_json::Value {
        serde_json::json!({"openapi": "3.0.3", "paths": {"/runs/{run_id}": {"get": {
            "parameters": [{"name": "run_id", "in": "path", "required": true, "schema": schema}],
            "responses": {}
        }}}})
    }

    #[test]
    fn nullable_path_parameter_required_admits_only_the_optional_wrapper() {
        let rule: LineRule = nullable_path_parameter_required;
        let nullable = context(path_document(
            serde_json::json!({"type": "string", "nullable": true}),
        ));
        let client = "src/fern/runs/client.py";
        for (fern, crozier, rel) in [
            (
                "        run_id: typing.Optional[str],",
                "        run_id: str,",
                client,
            ),
            (
                "        run_id : typing.Optional[str]",
                "        run_id : str",
                client,
            ),
            (
                "**run_id:** `typing.Optional[str]` ",
                "**run_id:** `str` ",
                "reference.md",
            ),
        ] {
            assert!(holds(rule, rel, &nullable, fern, crozier), "{crozier}");
            // Another type, another argument, or another file: no departure.
            assert!(!holds(
                rule,
                rel,
                &nullable,
                &fern.replace("str]", "int]"),
                crozier
            ));
            assert!(!holds(
                rule,
                rel,
                &nullable,
                &fern.replace("run_id", "other"),
                &crozier.replace("run_id", "other")
            ));
        }
        assert!(!holds(
            rule,
            "src/fern/types/run.py",
            &nullable,
            "    run_id: typing.Optional[str],",
            "    run_id: str,"
        ));
        // A defaulted argument is not the required one the rule keeps.
        assert!(!holds(
            rule,
            client,
            &nullable,
            "        run_id: typing.Optional[str] = None,",
            "        run_id: str = None,"
        ));
        // 3.1's type list is the same declaration; a parameter that admits no
        // null, or no document, is no departure.
        let listed = context(path_document(
            serde_json::json!({"type": ["string", "null"]}),
        ));
        assert!(holds(
            rule,
            client,
            &listed,
            "        run_id: typing.Optional[str],",
            "        run_id: str,"
        ));
        let plain = context(path_document(serde_json::json!({"type": "string"})));
        assert!(!holds(
            rule,
            client,
            &plain,
            "        run_id: typing.Optional[str],",
            "        run_id: str,"
        ));
        assert!(!holds(
            rule,
            client,
            &Context::default(),
            "        run_id: typing.Optional[str],",
            "        run_id: str,"
        ));
    }

    fn body_document(required: bool, schema: serde_json::Value) -> serde_json::Value {
        serde_json::json!({"openapi": "3.0.3", "paths": {"/monitors/{id}/pause": {"post": {
            "requestBody": {"required": required, "content": {"application/json": {"schema": schema}}},
            "responses": {}
        }}}})
    }

    #[test]
    fn unrequired_typeless_object_body_optional_admits_only_the_optional_request() {
        let rule: LineRule = unrequired_typeless_object_body_optional;
        let bare = context(body_document(false, serde_json::json!({"type": "object"})));
        let client = "src/fern/monitors/client.py";
        let cases = [
            (
                "        request: typing.Dict[str, typing.Any],",
                "        request: typing.Optional[typing.Dict[str, typing.Any]] = None,",
                client,
            ),
            (
                "        request : typing.Dict[str, typing.Any]",
                "        request : typing.Optional[typing.Dict[str, typing.Any]]",
                client,
            ),
            (
                "**request:** `typing.Dict[str, typing.Any]` ",
                "**request:** `typing.Optional[typing.Dict[str, typing.Any]]` ",
                "reference.md",
            ),
        ];
        for (fern, crozier, rel) in cases {
            assert!(holds(rule, rel, &bare, fern, crozier), "{crozier}");
            assert!(!holds(
                rule,
                rel,
                &bare,
                &fern.replace("request", "payload"),
                &crozier.replace("request", "payload")
            ));
        }
        // A required body, a body with properties, or no document: no departure.
        for document in [
            body_document(true, serde_json::json!({"type": "object"})),
            body_document(
                false,
                serde_json::json!({"type": "object", "properties": {"a": {"type": "string"}}}),
            ),
        ] {
            let (fern, crozier, rel) = cases[0];
            assert!(!holds(rule, rel, &context(document), fern, crozier));
        }
        let (fern, crozier, rel) = cases[0];
        assert!(!holds(rule, rel, &Context::default(), fern, crozier));
        // Another type is not the bare object's.
        assert!(!holds(
            rule,
            client,
            &bare,
            "        request: typing.Dict[str, str],",
            "        request: typing.Optional[typing.Dict[str, str]] = None,"
        ));
    }

    fn property_document(property: serde_json::Value) -> serde_json::Value {
        serde_json::json!({"openapi": "3.1.0", "paths": {}, "components": {"schemas": {
            "Choice": {"type": "object", "properties": {"top_logprobs": property}}
        }}})
    }

    #[test]
    fn nullable_map_value_declared_admits_only_the_optional_value() {
        let rule: LineRule = nullable_map_value_declared;
        let nullable_map = serde_json::json!({"anyOf": [
            {"type": "object", "additionalProperties": {"type": "number"}},
            {"type": "null"}
        ]});
        let rel = "src/fern/types/choice.py";
        let fern = "    top_logprobs: typing.Optional[typing.List[typing.Optional[typing.Dict[str, typing.Optional[float]]]]] = None";
        let crozier = "    top_logprobs: typing.Optional[typing.List[typing.Optional[typing.Dict[str, float]]]] = None";
        let items = context(property_document(
            serde_json::json!({"type": "array", "items": nullable_map.clone()}),
        ));
        assert!(holds(rule, rel, &items, fern, crozier));
        let direct = context(property_document(nullable_map));
        assert!(holds(
            rule,
            rel,
            &direct,
            "    top_logprobs: typing.Optional[typing.Dict[str, typing.Optional[float]]] = None",
            "    top_logprobs: typing.Optional[typing.Dict[str, float]] = None"
        ));
        // Another field, another value, a map with no null alternative, or a
        // value that already admits null: no departure.
        assert!(!holds(
            rule,
            rel,
            &items,
            &fern.replace("top_logprobs", "other"),
            &crozier.replace("top_logprobs", "other")
        ));
        assert!(!holds(
            rule,
            rel,
            &items,
            &fern.replace("[float]", "[int]"),
            crozier
        ));
        let plain = context(property_document(serde_json::json!({
            "type": "object", "additionalProperties": {"type": "number"}
        })));
        assert!(!holds(rule, rel, &plain, fern, crozier));
        let nullable_value = context(property_document(serde_json::json!({"anyOf": [
            {"type": "object", "additionalProperties": {"type": "number", "nullable": true}},
            {"type": "null"}
        ]})));
        assert!(!holds(rule, rel, &nullable_value, fern, crozier));
        assert!(!holds(rule, "reference.md", &items, fern, crozier));
    }

    fn nested_document(inner_type: Option<&str>) -> serde_json::Value {
        let mut inner =
            serde_json::json!({"additionalProperties": {"$ref": "#/components/schemas/Link"}});
        if let Some(ty) = inner_type {
            inner["type"] = serde_json::json!(ty);
        }
        serde_json::json!({"openapi": "3.1.0", "paths": {}, "components": {"schemas": {
            "Link": {"type": "object", "properties": {"weight": {"type": "integer"}}},
            "TagResponse": {"type": "object", "required": ["tags"], "properties": {
                "tags": {"additionalProperties": inner}
            }}
        }}})
    }

    #[test]
    fn typeless_nested_map_value_admits_only_the_collapsed_map_and_its_import() {
        let rule: LineRule = typeless_nested_map_value;
        let added: AddedRule = typeless_nested_map_import;
        let typeless = context(nested_document(None));
        let rel = "src/fern/types/tag_response.py";
        let fern = "    tags: typing.Dict[str, typing.Any]";
        let crozier = "    tags: typing.Dict[str, typing.Dict[str, Link]]";
        assert!(holds(rule, rel, &typeless, fern, crozier));
        assert!(holds(
            rule,
            rel,
            &typeless,
            "    tags: typing.Optional[typing.Dict[str, typing.Any]] = None",
            "    tags: typing.Optional[typing.Dict[str, typing.Dict[str, Link]]] = None"
        ));
        assert!(!holds(
            rule,
            rel,
            &typeless,
            &fern.replace("tags", "other"),
            &crozier.replace("tags", "other")
        ));
        assert!(!holds(
            rule,
            rel,
            &typeless,
            "    tags: typing.Dict[str, str]",
            crozier
        ));
        // A declared `type: object` on either level is not the typeless shape.
        let typed = context(nested_document(Some("object")));
        assert!(!holds(rule, rel, &typed, fern, crozier));
        assert!(!holds(rule, rel, &Context::default(), fern, crozier));

        let import = "from .link import Link";
        let file = |crozier: &[&str], fern: &[&str], context: &Context| {
            added(
                &Pair {
                    rel,
                    fern,
                    crozier,
                    context,
                },
                import,
            )
        };
        let ours = [import, "class TagResponse(UniversalBaseModel):", crozier];
        let theirs = ["class TagResponse(UniversalBaseModel):", fern];
        assert!(file(&ours, &theirs, &typeless));
        // The class used anywhere else in the file, an import Fern also writes,
        // or the typed shape: no departure.
        let elsewhere = [import, crozier, "    link: Link"];
        assert!(!file(&elsewhere, &theirs, &typeless));
        assert!(!file(&ours, &[import, fern], &typeless));
        assert!(!file(&ours, &theirs, &typed));
    }
}
