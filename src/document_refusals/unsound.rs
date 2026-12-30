//! Shapes only Fern cannot handle, in a document that is not sound OpenAPI.
//!
//! crozier refuses what Fern refuses unless the document is valid OpenAPI and
//! only a limit of Fern's makes it fail (`docs/fern-refusals/README.md`). Each
//! shape here is such a limit: a sound document with it generates, and its SDK
//! passes the registry's evaluation. A document that breaks a rule of OpenAPI as
//! well has no such claim, so it is refused with the class of Fern's own
//! diagnostic, and the refusal names both the shape and the broken rule.

use std::collections::HashMap;

use serde_json::Value;

use super::examples::Doc;
use super::{ignored_reference_node, schema_type, yaml_pointer, Class};

const SCHEMAS: &str = "#/components/schemas/";
/// The keywords holding one subschema, a list of them, and a map of them.
const ONE: [&str; 3] = ["items", "additionalProperties", "not"];
const LIST: [&str; 3] = ["allOf", "oneOf", "anyOf"];

/// The Fern-only shape `doc` holds, with its class, where `doc` also breaks a
/// rule of OpenAPI. `None` for a sound document, whatever its shapes.
pub(super) fn violation(doc: &Doc<'_>) -> Option<(Class, String)> {
    let fault = openapi_fault(doc)?;
    let (class, element) = restated_parent(doc)
        .map(|element| (Class::TypeNameCollision, element))
        .or_else(|| generic_enum_value(doc).map(|found| (Class::EnumValueReadAsGeneric, found)))
        .or_else(|| {
            doc.undeclared_error_example()
                .or_else(|| doc.colliding_component())
                .or_else(|| extension_schema_property(doc))
                .map(|element| (Class::ExampleUnexpectedProperty, element))
        })?;
    Some((class, format!("{element}; and {fault}")))
}

/// The first rule of OpenAPI the document breaks, of those the refused
/// documents break. Fern generates past each one alone, so none refuses here
/// without a shape beside it.
fn openapi_fault(doc: &Doc<'_>) -> Option<String> {
    pathless_key(doc.root)
        .or_else(|| repeated_operation_id(doc))
        .or_else(|| foreign_path_parameter(doc))
        .or_else(|| component_key(doc.root))
        .or_else(|| schema_fault(doc.root))
}

/// A `paths` key that is neither a path (which starts with `/`) nor an extension.
fn pathless_key(root: &Value) -> Option<String> {
    let paths = root.get("paths")?.as_object()?;
    paths
        .iter()
        .map(|(route, _)| route.as_str())
        .find(|route| !route.starts_with('/') && !route.starts_with("x-"))
        .map(|route| format!("paths/{route} is no path"))
}

/// An `operationId` two operations share, which OpenAPI requires to be unique.
fn repeated_operation_id(doc: &Doc<'_>) -> Option<String> {
    let mut first: HashMap<&str, String> = HashMap::new();
    doc.operations().into_iter().find_map(|operation| {
        let id = operation.op.get("operationId")?.as_str()?;
        let place = operation.element();
        let earlier = first.insert(id, place.clone())?;
        Some(format!("{earlier} and {place} share operationId {id:?}"))
    })
}

/// A path parameter its path does not name, reached through a Path Item `$ref`
/// (Innopoints' `/account`, which names `/accounts/{email}`). One written on the
/// path itself is `path-parameter-unreferenced`.
fn foreign_path_parameter(doc: &Doc<'_>) -> Option<String> {
    for (route, item) in doc.root.get("paths")?.as_object()? {
        let route = route.as_str();
        let Some(pointer) = item
            .get("$ref")
            .and_then(Value::as_str)
            .and_then(|reference| reference.strip_prefix('#'))
        else {
            continue;
        };
        let pointer = pointer.replace("%7B", "{").replace("%7D", "}");
        let Some(target) = yaml_pointer(doc.root, &pointer).and_then(Value::as_object) else {
            continue;
        };
        let name = target
            .values()
            .chain(std::iter::once(item))
            .filter_map(|node| {
                node.as_array()
                    .or_else(|| node.get("parameters").and_then(Value::as_array))
            })
            .flatten()
            .filter_map(|parameter| doc.resolve(parameter))
            .filter(|parameter| parameter.get("in").and_then(Value::as_str) == Some("path"))
            .filter_map(|parameter| parameter.get("name")?.as_str())
            .find(|name| !route.contains(&format!("{{{name}}}")));
        if let Some(name) = name {
            return Some(format!("path {route} names no path parameter {name:?}"));
        }
    }
    None
}

/// A component key outside `^[a-zA-Z0-9._-]+$`, the names OpenAPI allows.
fn component_key(root: &Value) -> Option<String> {
    let allowed = |key: &str| {
        !key.is_empty()
            && key
                .chars()
                .all(|part| part.is_ascii_alphanumeric() || matches!(part, '.' | '_' | '-'))
    };
    let sections = root.get("components")?.as_object()?;
    sections
        .iter()
        .filter(|(section, _)| !section.starts_with("x-"))
        .find_map(|(section, entries)| {
            entries
                .as_object()?
                .iter()
                .map(|(key, _)| key.as_str())
                .find(|key| !allowed(key))
                .map(|key| format!("components/{} key {key:?} is no name", section.as_str()))
        })
}

/// A component schema with a `type` JSON Schema has no such name for, or an
/// empty `required` under OpenAPI 3.0, whose JSON Schema draft wants one name.
fn schema_fault(root: &Value) -> Option<String> {
    const TYPES: [&str; 7] = [
        "string", "number", "integer", "boolean", "object", "array", "null",
    ];
    let draft_wants_a_name = root
        .get("openapi")
        .and_then(Value::as_str)
        .is_some_and(|version| version.starts_with("3.0"));
    each_component_schema(root, &mut |schema, element| {
        let unknown = schema
            .get("type")
            .and_then(Value::as_str)
            .filter(|name| !TYPES.contains(name));
        if let Some(name) = unknown {
            return Some(format!("{element} has the unknown type {name:?}"));
        }
        let empty = schema
            .get("required")
            .and_then(Value::as_array)
            .is_some_and(Vec::is_empty);
        (draft_wants_a_name && empty).then(|| format!("{element} has an empty required list"))
    })
}

/// `visit`'s first answer over every schema written under `components.schemas`,
/// each given with its pointer.
fn each_component_schema<'a>(
    root: &'a Value,
    visit: &mut dyn FnMut(&'a Value, &str) -> Option<String>,
) -> Option<String> {
    let schemas = root.get("components")?.get("schemas")?.as_object()?;
    schemas.iter().find_map(|(name, schema)| {
        each_schema(
            schema,
            &format!("components/schemas/{}", name.as_str()),
            visit,
        )
    })
}

fn each_schema<'a>(
    schema: &'a Value,
    element: &str,
    visit: &mut dyn FnMut(&'a Value, &str) -> Option<String>,
) -> Option<String> {
    if !schema.is_object() || ignored_reference_node(schema) {
        return None;
    }
    if let Some(found) = visit(schema, element) {
        return Some(found);
    }
    for (name, property) in schema
        .get("properties")
        .and_then(Value::as_object)
        .into_iter()
        .flatten()
    {
        let element = format!("{element}/properties/{}", name.as_str());
        if let Some(found) = each_schema(property, &element, visit) {
            return Some(found);
        }
    }
    let one = ONE.iter().filter_map(|key| Some((*key, schema.get(*key)?)));
    for (key, child) in one {
        if let Some(found) = each_schema(child, &format!("{element}/{key}"), visit) {
            return Some(found);
        }
    }
    for key in LIST {
        let members = schema.get(key).and_then(Value::as_array);
        for (index, member) in members.into_iter().flatten().enumerate() {
            if let Some(found) = each_schema(member, &format!("{element}/{key}/{index}"), visit) {
                return Some(found);
            }
        }
    }
    None
}

/// A tagged operation's JSON body, or first success response, that is (or lists)
/// an `allOf` of a component and an inline object restating one of the component's
/// properties. Fern then lays the component's properties out in
/// the tag's file and declares their inline enums and objects there, where the
/// root file already declares them (`PaginatedEnvelopeLinks is already declared
/// in system.yml`). crozier points both uses at the one root type. An inline
/// object that only adds or requires properties extends the component, and
/// generates.
fn restated_parent(doc: &Doc<'_>) -> Option<String> {
    for operation in doc.operations() {
        let tagged = operation
            .op
            .get("tags")
            .and_then(Value::as_array)
            .is_some_and(|tags| !tags.is_empty());
        if !tagged {
            continue;
        }
        let media = [
            ("response", doc.response_media(&operation)),
            ("request body", doc.request_media(&operation)),
        ];
        for (side, media) in media {
            let members = media
                .and_then(|media| {
                    let schema = media.get("schema")?;
                    let schema = schema.get("items").unwrap_or(schema);
                    schema.get("allOf")?.as_array()
                })
                .into_iter()
                .flatten();
            let named: Vec<&str> = members
                .clone()
                .filter(|member| member.get("$ref").is_none())
                .flat_map(member_names)
                .collect();
            for member in members {
                let Some(key) = member
                    .get("$ref")
                    .and_then(Value::as_str)
                    .and_then(|reference| reference.strip_prefix(SCHEMAS))
                else {
                    continue;
                };
                let Some(properties) = doc
                    .resolve(member)
                    .and_then(|parent| parent.get("properties")?.as_object())
                else {
                    continue;
                };
                if !named.iter().any(|name| properties.contains_key(*name)) {
                    continue;
                }
                let twice = properties
                    .iter()
                    .find(|(_, property)| declares_type(property))
                    .map(|(name, _)| crate::naming::child_class_name(key, name.as_str()));
                if let Some(name) = twice {
                    return Some(format!(
                        "{} {side} restates components/schemas/{key}, so Fern declares {name} twice",
                        operation.element()
                    ));
                }
            }
        }
    }
    None
}

/// The property names an inline `allOf` member declares. One it only requires is
/// not restated: Fern extends the component and generates.
fn member_names(member: &Value) -> impl Iterator<Item = &str> {
    member
        .get("properties")
        .and_then(Value::as_object)
        .into_iter()
        .flatten()
        .map(|(name, _)| name.as_str())
}

/// Whether Fern gives an inline property schema a type of its own: a string
/// enum, an object with properties, or a list of either.
fn declares_type(schema: &Value) -> bool {
    if schema.get("$ref").is_some() {
        return false;
    }
    let kind = schema_type(schema);
    match kind.as_ref().and_then(crate::openapi::TypeField::primary) {
        Some("string") => schema.get("enum").is_some(),
        Some("array") => schema.get("items").is_some_and(declares_type),
        Some("object") | None => schema
            .get("properties")
            .and_then(Value::as_object)
            .is_some_and(|properties| !properties.is_empty()),
        Some(_) => false,
    }
}

/// A string enum value written `NAME<…>`, which Fern reads as its own generic
/// type syntax (`Cannot reference generic VEC<STRING> from enum`). A value that
/// never closes the bracket (`MAP<STRING`) is a plain name to it.
fn generic_enum_value(doc: &Doc<'_>) -> Option<String> {
    let generic = |value: &str| {
        value
            .strip_suffix('>')
            .and_then(|value| value.split_once('<'))
            .is_some_and(|(name, argument)| {
                !argument.is_empty()
                    && !name.is_empty()
                    && name
                        .chars()
                        .all(|part| part.is_ascii_alphanumeric() || part == '_')
            })
    };
    each_component_schema(doc.root, &mut |schema, element| {
        schema
            .get("enum")?
            .as_array()?
            .iter()
            .filter_map(Value::as_str)
            .find(|value| generic(value))
            .map(|value| format!("{element} enum value {value:?} reads as a generic type to Fern"))
    })
}

/// A first success response whose schema, and an object property of it, are both
/// `$ref`s to places other than `components.schemas`. Fern types neither place,
/// so its own example of the property has only unexpected keys (stackql's
/// `components/x-cloud-control-schemas`).
fn extension_schema_property(doc: &Doc<'_>) -> Option<String> {
    let outside = |schema: &Value| {
        schema
            .get("$ref")
            .and_then(Value::as_str)
            .is_some_and(|reference| reference.starts_with('#') && !reference.starts_with(SCHEMAS))
    };
    doc.operations().into_iter().find_map(|operation| {
        let schema = doc.response_media(&operation)?.get("schema")?;
        if !outside(schema) {
            return None;
        }
        let properties = doc.resolve(schema)?.get("properties")?.as_object()?;
        properties
            .values()
            .filter(|schema| outside(schema))
            .find_map(|property| {
                let fields = doc.resolve(property)?.get("properties")?.as_object()?;
                let (key, _) = fields.iter().next()?;
                Some(format!(
                    "{} response example of {} has {:?}, which Fern reads into no type",
                    operation.element(),
                    property.get("$ref")?.as_str()?,
                    key.as_str()
                ))
            })
    })
}

#[cfg(test)]
mod tests {
    use super::super::examples::first_violation_in;
    use super::*;

    fn shape(name: &str) -> String {
        let registry = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("docs/fern-refusals");
        std::fs::read_to_string(registry.join(name)).unwrap()
    }

    fn verdict(text: &str) -> Option<(&'static str, String)> {
        let root: Value = crate::yaml::from_str(text).unwrap();
        first_violation_in(&root, text).map(|(class, element)| (class.id(), element))
    }

    /// `text` with `from` replaced once, which it must hold.
    fn with(text: &str, from: &str, to: &str) -> String {
        assert!(text.contains(from), "{from:?} is not in {text}");
        text.replacen(from, to, 1)
    }

    const PATHLESS: &str = "type-name-collision/restated-parent-pathless-key-probe.yml";

    /// A path parameter reached through a Path Item `$ref` must be one the
    /// path that refers to it names.
    #[test]
    fn a_path_item_reference_must_bring_only_parameters_its_path_names() {
        let text = shape("type-name-collision/restated-parent-foreign-path-parameter-probe.yml");
        let (class, element) = verdict(&text).unwrap();
        assert_eq!(class, "type-name-collision");
        assert!(
            element.ends_with("; and path /kiln names no path parameter \"kiln\""),
            "{element}"
        );
        assert_eq!(verdict(&with(&text, "  /kiln:", "  /kiln/{kiln}:")), None);
        // A reference that resolves to no Path Item brings none.
        let base = shape(PATHLESS);
        for reference in ["other.yml#/paths/a", "#/paths/~1absent"] {
            let text = with(
                &base,
                "TODO: describe the shelves",
                &format!("/other: {{$ref: '{reference}'}}"),
            );
            assert_eq!(verdict(&text), None, "{reference}");
        }
    }

    /// A schema's fault is found wherever the schema nests, and 3.1, whose JSON
    /// Schema allows it, takes the empty `required` list 3.0 does not.
    #[test]
    fn a_component_schema_fault_is_found_at_every_depth() {
        let base = with(&shape(PATHLESS), "TODO:", "x-todo:");
        let fault = |schema: &str| {
            verdict(&format!("{base}    Extra: {schema}\n"))
                .map(|(_, element)| element.rsplit("; and ").next().unwrap().to_owned())
        };
        for (schema, at) in [
            ("{type: Shelf}", ""),
            ("{type: array, items: {type: Shelf}}", "/items"),
            (
                "{type: object, additionalProperties: {type: Shelf}}",
                "/additionalProperties",
            ),
            ("{oneOf: [{type: string}, {type: Shelf}]}", "/oneOf/1"),
            (
                "{type: object, properties: {deep: {allOf: [{type: Shelf}]}}}",
                "/properties/deep/allOf/0",
            ),
        ] {
            assert_eq!(
                fault(schema),
                Some(format!(
                    "components/schemas/Extra{at} has the unknown type \"Shelf\""
                )),
                "{schema}"
            );
        }
        assert_eq!(
            fault("{type: object, properties: {deep: {type: string}}}"),
            None
        );
        let empty = format!("{base}    Extra: {{type: object, required: []}}\n");
        assert!(verdict(&empty).is_some());
        assert_eq!(
            verdict(&with(&empty, "openapi: 3.0.3", "openapi: 3.1.0")),
            None
        );
    }

    /// Fern declares a restated component's inline enums and objects again, and
    /// lists of either; a property it gives no type of its own collides with
    /// nothing. A request body restates as a response does, and an operation
    /// without a tag has no file of its own to declare the type in.
    #[test]
    fn a_restated_component_collides_only_through_a_property_with_a_type_of_its_own() {
        let base = shape(PATHLESS);
        let links =
            "links:\n          type: object\n          properties: {next: {type: string}}\n";
        let twice = |property: &str| {
            verdict(&with(&base, links, &format!("links: {property}\n"))).is_some()
        };
        for typed in [
            "{type: string, enum: [a, b]}",
            "{type: array, items: {type: string, enum: [a, b]}}",
            "{properties: {next: {type: string}}}",
        ] {
            assert!(twice(typed), "{typed}");
        }
        for plain in [
            "{type: string}",
            "{type: integer}",
            "{type: array, items: {type: string}}",
            "{type: object}",
            "{$ref: '#/components/schemas/Page'}",
        ] {
            assert!(!twice(plain), "{plain}");
        }
        assert_eq!(verdict(&with(&base, "      tags: [kilns]\n", "")), None);
        let body = with(
            &with(
                &base,
                "      responses:\n        '200':\n          description: ok\n",
                "      requestBody:\n",
            ),
            "  TODO:",
            "      responses: {'204': {description: ok}}\n  TODO:",
        );
        let body = body.replace(
            "          content:\n            application/json:\n              schema:\n",
            "        content:\n          application/json:\n              schema:\n",
        );
        let (_, element) = verdict(&with(&body, "    get:", "    post:")).unwrap();
        assert!(
            element.starts_with("POST /kilns request body restates components/schemas/Page"),
            "{element}"
        );
    }
}
