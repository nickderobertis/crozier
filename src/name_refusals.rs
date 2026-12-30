//! Refuse name shapes whose baseline SDK fails the refusal registry's bar.

use crate::openapi::{document_boolean, AdditionalProperties, OpenApi, Schema};
use crate::{Error, Result};
use std::path::Path;

/// The name-family refusal classes this module detects, as registered in
/// `docs/fern-refusals/classes.tsv`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Class {
    DiscriminantValueUnsuitable,
    DuplicatePathParameter,
    EnumNameUnsuitable,
    EnumValueUnnameable,
    GeneratedFileNameTooLong,
    ObjectPropertyNameCollision,
    RequestPropertyCamelcaseCollision,
    RequestPropertyNameCollision,
    SdkMethodCollision,
    TypeNameCollision,
    TypeNameNotLetterLed,
}

impl Class {
    /// The class id every refusal line names.
    const fn id(self) -> &'static str {
        match self {
            Self::DiscriminantValueUnsuitable => "discriminant-value-unsuitable",
            Self::DuplicatePathParameter => "duplicate-path-parameter",
            Self::EnumNameUnsuitable => "enum-name-unsuitable",
            Self::EnumValueUnnameable => "enum-value-unnameable",
            Self::GeneratedFileNameTooLong => "generated-file-name-too-long",
            Self::ObjectPropertyNameCollision => "object-property-name-collision",
            Self::RequestPropertyCamelcaseCollision => "request-property-camelcase-collision",
            Self::RequestPropertyNameCollision => "request-property-name-collision",
            Self::SdkMethodCollision => "sdk-method-collision",
            Self::TypeNameCollision => "type-name-collision",
            Self::TypeNameNotLetterLed => "type-name-not-letter-led",
        }
    }
}

/// A refusal of `class` at the offending element `detail`.
fn refusal(path: &Path, class: Class, detail: String) -> Error {
    Error::InvalidSpec {
        path: path.to_owned(),
        message: format!("{}: {detail}", class.id()),
    }
}

/// Validate before rendering or touching the output tree.
pub(crate) fn validate(doc: &OpenApi, path: &Path, strict: bool, ir: &crate::ir::Ir) -> Result<()> {
    validate_names(doc, path, ir).map_err(|error| refusal_error(error, strict))
}

fn refusal_error(error: Error, strict: bool) -> Error {
    match error {
        Error::InvalidSpec { path, message } => {
            let message = message.replace('\n', "\\n").replace('\r', "\\r");
            Error::InvalidSpec {
                path,
                message: if strict {
                    format!("{message} (fern-strict: Fern refuses this document)")
                } else {
                    message
                },
            }
        }
        other => other,
    }
}

/// Retain a measured name refusal when another malformed field prevents lowering.
/// This classifies the source without making its malformed field valid.
pub(crate) fn load(args: &crate::GenerateArgs) -> Result<OpenApi> {
    match crate::openapi::load(&args.spec) {
        Ok(doc) => Ok(doc),
        Err(error) => {
            if let Ok(source) = source_document(&args.spec) {
                source_refusals(&source, args)
                    .map_err(|error| refusal_error(error, args.fern_strict))?;
            }
            Err(loader_refusal(error, args.fern_strict))
        }
    }
}

/// The loader's own refusals (a document no reader parses, a sibling file that is
/// not there) with the strict mark every class carries.
fn loader_refusal(mut error: Error, strict: bool) -> Error {
    if let Error::ParseSpec { message, .. } | Error::RemoteRef { message, .. } = &mut error {
        let classed = message.starts_with("unparseable-document: ")
            || message.starts_with("unresolved-reference: ");
        if strict && classed {
            message.push_str(" (fern-strict refusal)");
        }
    }
    error
}

fn source_refusals(source: &serde_json::Value, args: &crate::GenerateArgs) -> Result<()> {
    let mut filtered = OpenApi {
        yaml_unquoted_timestamps: None,
        openapi: String::new(),
        info: Default::default(),
        components: Default::default(),
        paths: Default::default(),
        webhooks: Default::default(),
        security: None,
        servers: Vec::new(),
        tags: Vec::new(),
        base_path_crozier: None,
        base_path_fern: None,
        idempotency_headers_crozier: None,
        idempotency_headers_fern: None,
        pagination_crozier: None,
        pagination_fern: None,
        global_headers_crozier: None,
        global_headers_fern: None,
        sdk_variables_crozier: None,
        sdk_variables_fern: None,
    };
    for (route, item) in source["paths"].as_object().into_iter().flatten() {
        let route = route.as_str();
        let mut metadata = serde_json::Map::new();
        for (method, op) in item.as_object().into_iter().flatten() {
            let Some(fields) = op.as_object() else {
                continue;
            };
            let extensions = fields
                .iter()
                .filter(|(key, _)| key.starts_with("x-"))
                .map(|(key, value)| (key.clone(), value.clone()))
                .collect();
            metadata.insert(method.clone(), serde_json::Value::Object(extensions));
        }
        if let Ok(item) =
            serde_json::from_value::<crate::openapi::PathItem>(serde_json::Value::Object(metadata))
        {
            filtered.paths.insert(route.to_owned(), item);
        }
    }
    crate::openapi::filter_ignored(&mut filtered);
    crate::openapi::filter_by_audience(&mut filtered, &args.audiences, args.audience_strict);
    source_type_names(source, &filtered, &args.spec)?;
    for (route, item) in &filtered.paths {
        for (method, _) in item.operations() {
            let op = &source["paths"][route][method.to_ascii_lowercase()];
            let body = source_target(source, &op["requestBody"]);
            for media in body["content"]
                .as_object()
                .into_iter()
                .flat_map(|mapping| mapping.values())
            {
                // A property an `allOf` member or a second parent redeclares is
                // one request property at Fern CLI 5.163.1, as `validate_names`
                // holds; only an own property beside a parent's collides.
                // The flattened inline shape also refuses a readOnly parent field
                // an own property redeclares, as `validate_names` does.
                let target = source_target(source, &media["schema"]);
                let mut own = Vec::new();
                for (key, property) in target["properties"].as_object().into_iter().flatten() {
                    if document_boolean(&source_target(source, property)["readOnly"]) != Some(true)
                    {
                        let wire = key.as_str();
                        own.push(request_property_name(property).unwrap_or(wire).to_owned());
                    }
                }
                let mut parents = Vec::new();
                for member in target["allOf"]
                    .as_array()
                    .into_iter()
                    .flatten()
                    .filter(|member| member["$ref"].is_string())
                {
                    source_request_properties(
                        source,
                        member,
                        &mut std::collections::HashSet::new(),
                        &mut parents,
                        false,
                    );
                }
                if let Some(name) = own
                    .iter()
                    .find(|name| parents.iter().any(|(_, parent)| parent == *name))
                {
                    return Err(refusal(&args.spec, Class::RequestPropertyNameCollision, format!("{} {route} body property {name:?} collides with another request property; give the properties distinct declared names", method.to_ascii_uppercase())));
                }
            }
        }
    }
    Ok(())
}

fn source_request_properties(
    source: &serde_json::Value,
    node: &serde_json::Value,
    visited: &mut std::collections::HashSet<String>,
    fields: &mut Vec<(String, String)>,
    request_only: bool,
) {
    if let Some(reference) = node["$ref"].as_str() {
        if !visited.insert(reference.to_owned()) {
            return;
        }
    }
    let node = source_target(source, node);
    if crate::openapi::refusal_node_ignored(node) {
        return;
    }
    for (key, property) in node["properties"].as_object().into_iter().flatten() {
        if request_only
            && document_boolean(&source_target(source, property)["readOnly"]) == Some(true)
        {
            continue;
        }
        let wire = key.as_str();
        fields.push((
            wire.to_owned(),
            request_property_name(property).unwrap_or(wire).to_owned(),
        ));
    }
    for member in node["allOf"].as_array().into_iter().flatten() {
        source_request_properties(source, member, visited, fields, request_only);
    }
}

fn validate_names(doc: &OpenApi, path: &Path, ir: &crate::ir::Ir) -> Result<()> {
    let source = source_document(path)?;
    source_type_names(&source, doc, path)?;
    for (route, _) in &doc.paths {
        let mut placeholders = std::collections::HashSet::new();
        for segment in route.split('{').skip(1) {
            if let Some((name, _)) = segment.split_once('}') {
                if !placeholders.insert(name) {
                    return Err(refusal(path, Class::DuplicatePathParameter, format!("route {route} repeats path parameter {name:?}; give each path position a distinct name")));
                }
            }
        }
    }
    for (name, schema) in &doc.components.schemas {
        check_schema(
            schema,
            &format!("#/components/schemas/{name}"),
            path,
            &doc.components.schemas,
        )?;
    }
    check_shared_parent_properties(doc, path)?;
    let mut methods = std::collections::HashSet::new();
    for (route, item) in &doc.paths {
        for (method, op) in item.operations() {
            if let (Some(group), Some(name)) = (op.sdk_group_name(), op.sdk_method_name()) {
                let qualified = format!("{}.{}", group.join("."), name);
                if !methods.insert(qualified.clone()) {
                    return Err(refusal(path, Class::SdkMethodCollision, format!("{method} {route} declares duplicate SDK method {qualified}; give the methods distinct declared names")));
                }
            }
            let location = format!("{method} {route}");
            let raw_operation = &source["paths"][route][method.to_ascii_lowercase()];
            let (mut names, declared): (Vec<String>, Vec<bool>) = op
                .parameters
                .iter()
                .map(|parameter| {
                    let raw = raw_operation["parameters"]
                        .as_array()
                        .into_iter()
                        .flatten()
                        .chain(
                            source["paths"][route]["parameters"]
                                .as_array()
                                .into_iter()
                                .flatten(),
                        )
                        .map(|node| source_target(&source, node))
                        .find(|node| {
                            node["name"].as_str() == Some(parameter.name.as_str())
                                && serde_json::from_value::<crate::openapi::ParameterLocation>(
                                    node["in"].clone(),
                                )
                                .ok()
                                    == parameter.location
                        });
                    let declared = raw.and_then(crate::openapi::refusal_parameter_name);
                    let name = declared.map(str::to_owned).unwrap_or_else(|| {
                        if parameter.location == Some(crate::openapi::ParameterLocation::Header) {
                            fern_header_declaration_name(&parameter.name)
                        } else {
                            parameter.name.clone()
                        }
                    });
                    (name, declared.is_some())
                })
                .unzip();
            // Fern's OpenAPI importer renames a path parameter that declares no
            // name of its own to `{name}PathParam` when a body property claims
            // its name (`ir::rename_claimed_path_params`), so only a path
            // parameter with a declared name still collides with a body
            // property. Measured at Fern CLI 5.163.1 / fern-python-sdk 5.41.3
            // (authored probe 549-request-property-name-collision); Fern CLI
            // 5.67.1 refused every such pair. The cross-location pairs below
            // are measured at the new pair too: those Fern generates past are
            // `generated_location_pair`'s, and the rest still refuse.
            // The rename reaches only the names Fern reserves (the body's own and
            // its `allOf` parents' own), so a path parameter the endpoint keeps
            // under its own name still collides with a grandparent's property:
            // measured at Fern CLI 5.163.1 / fern-python-sdk 5.41.3 (this
            // class's probe).
            let kept = |wire: &str| {
                ir.endpoints
                    .iter()
                    .find(|endpoint| endpoint.path == *route && endpoint.http_method == method)
                    .and_then(|endpoint| {
                        endpoint
                            .path_params
                            .iter()
                            .find(|param| param.wire_name == wire)
                    })
                    .is_some_and(|param| {
                        // The trailing `_` crozier's own collision pass adds is no
                        // rename of Fern's: the parameter keeps its name there.
                        let name = crate::naming::field_name(wire);
                        param.py_name == name || param.py_name == format!("{name}_")
                    })
            };
            let path_names: std::collections::HashSet<String> = (0..op.parameters.len())
                .filter(|&index| {
                    op.parameters[index].location == Some(crate::openapi::ParameterLocation::Path)
                        && (declared[index] || kept(&op.parameters[index].name))
                })
                .map(|index| names[index].clone())
                .collect();
            // A header the client wrapper carries is no request property, so it
            // claims no name: measured at Fern CLI 5.163.1 / fern-python-sdk
            // 5.41.3, `X-Namespace` beside a `namespace` query parameter
            // collides only on a document where the header rides too few
            // operations to be promoted (this class's `header-query-*` shapes).
            let promoted = |parameter: &crate::openapi::Parameter| {
                parameter.location == Some(crate::openapi::ParameterLocation::Header)
                    && ir
                        .global_headers
                        .iter()
                        .any(|header| header.wire_name == parameter.name)
            };
            for (index, parameter) in op.parameters.iter().enumerate() {
                for (other_index, other) in op.parameters.iter().enumerate().take(index) {
                    // Two headers of one operation share a name where only an
                    // `X-` tells them apart: ghga's `authorization` beside
                    // `x-authorization`, both `authorization` (the
                    // `header-x-prefix` shape).
                    let headers = parameter.location
                        == Some(crate::openapi::ParameterLocation::Header)
                        && !parameter.name.eq_ignore_ascii_case(&other.name);
                    if (parameter.location != other.location || headers)
                        && names[index] == names[other_index]
                        && !promoted(parameter)
                        && !promoted(other)
                        && !generated_location_pair(
                            (parameter, declared[index]),
                            (other, declared[other_index]),
                        )
                    {
                        let class = if parameter.name == other.name {
                            Class::RequestPropertyCamelcaseCollision
                        } else {
                            Class::RequestPropertyNameCollision
                        };
                        return Err(refusal(path, class, format!("{location} parameters {:?} and {:?} in {} declare the same request name {:?}; give them distinct names", parameter.name, other.name, if parameter.location == other.location { "the headers" } else { "different locations" }, names[index])));
                    }
                }
            }
            // A multipart body's properties are request properties beside the
            // operation's query and header parameters, and Fern renames neither
            // side: measured at Fern CLI 5.163.1 / fern-python-sdk 5.41.3, a
            // `deck` header or query parameter beside a multipart `deck` property
            // is refused (`Multiple request properties have the name deck`, this
            // class's `multipart-*` shapes), where a JSON body's field takes a
            // prefix instead.
            if let Some(body) = op.request_body.as_ref().filter(|body| {
                // An unsplit octet-stream body wins before form lowering, so
                // its unused multipart alternative claims no method arguments.
                let unsplit_bytes = body.content.contains_key("application/octet-stream")
                    && body
                        .content
                        .values()
                        .any(|media| media.sdk_method_name().is_none());
                let json = body.content.keys().any(|media| {
                    let media = media.split(';').next().unwrap_or_default().trim();
                    media == "application/json" || media.ends_with("+json")
                });
                !(unsplit_bytes || json)
            }) {
                for (media_type, media) in &body.content {
                    let Some(schema) = media
                        .schema
                        .as_ref()
                        .filter(|_| media_type.starts_with("multipart/form-data"))
                    else {
                        continue;
                    };
                    let mut properties = Vec::new();
                    collect_property_names(
                        schema,
                        &doc.components.schemas,
                        &mut std::collections::HashSet::new(),
                        &mut properties,
                        true,
                    );
                    if let Some((index, parameter)) =
                        op.parameters.iter().enumerate().find(|(index, parameter)| {
                            matches!(
                                parameter.location,
                                Some(
                                    crate::openapi::ParameterLocation::Query
                                        | crate::openapi::ParameterLocation::Header
                                )
                            ) && !promoted(parameter)
                                && properties.contains(&names[*index].as_str())
                        })
                    {
                        return Err(refusal(path, Class::RequestPropertyNameCollision, format!("{location} multipart body property {:?} collides with the {} parameter {:?}; give them distinct declared names", names[index], if parameter.location == Some(crate::openapi::ParameterLocation::Query) { "query" } else { "header" }, parameter.name)));
                    }
                }
            }
            // A placeholder no parameter declares has no declared name either.
            for segment in route.split('{').skip(1) {
                if let Some((name, _)) = segment.split_once('}') {
                    if !op.parameters.iter().any(|parameter| parameter.name == name) {
                        names.push(name.to_owned());
                    }
                }
            }
            let mut body_hints = std::collections::HashMap::new();
            let raw_body = source_target(&source, &raw_operation["requestBody"]);
            for media in raw_body["content"]
                .as_object()
                .into_iter()
                .flat_map(|mapping| mapping.values())
            {
                source_property_names(
                    &source,
                    &media["schema"],
                    &mut std::collections::HashSet::new(),
                    &mut body_hints,
                );
            }
            if let Some(body) = &op.request_body {
                for media in body.content.values() {
                    if let Some(schema) = &media.schema {
                        if schema.reference.is_some()
                            && !ir.endpoints.iter().any(|endpoint| {
                                endpoint.path == *route
                                    && endpoint.http_method == method
                                    && endpoint.body_schema_dropped
                            })
                        {
                            continue;
                        }
                        let mut properties = Vec::new();
                        collect_property_names(
                            schema,
                            &doc.components.schemas,
                            &mut std::collections::HashSet::new(),
                            &mut properties,
                            true,
                        );
                        let resolved = schema
                            .reference
                            .as_deref()
                            .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
                            .and_then(|name| doc.components.schemas.get(name))
                            .unwrap_or(schema);
                        // A property an `allOf` member or a second parent
                        // redeclares is one request property: measured at Fern
                        // CLI 5.163.1 / fern-python-sdk 5.41.3 (this class's
                        // `body-*` controls; Mistral's `stream`), where 5.67.1
                        // refused it. An own property beside a parent's is
                        // refused below.
                        let mut body_names = std::collections::HashSet::new();
                        for name in properties {
                            let name = body_hints
                                .get(name)
                                .cloned()
                                .unwrap_or_else(|| name.to_owned());
                            if path_names.contains(&name) {
                                return Err(refusal(path, Class::RequestPropertyNameCollision, format!("{location} body property {name:?} collides with another request property; give the properties distinct declared names")));
                            }
                            if body_names.insert(name.clone()) {
                                names.push(name);
                            }
                        }
                        // An inline body with its own properties flattens its
                        // `$ref` parents' fields beside them. Fern refuses an own
                        // property a parent redeclares even when the parent's is
                        // readOnly (bodies-responses inline-body-overlap-refusals).
                        if !resolved.properties.is_empty() {
                            let mut parent_names = Vec::new();
                            for member in resolved
                                .all_of
                                .iter()
                                .flatten()
                                .filter(|member| member.reference.is_some())
                            {
                                collect_property_names(
                                    member,
                                    &doc.components.schemas,
                                    &mut std::collections::HashSet::new(),
                                    &mut parent_names,
                                    false,
                                );
                            }
                            let declared = |name: &str| {
                                body_hints
                                    .get(name)
                                    .cloned()
                                    .unwrap_or_else(|| name.to_owned())
                            };
                            let parent_names: std::collections::HashSet<String> =
                                parent_names.into_iter().map(declared).collect();
                            if let Some((name, _)) =
                                resolved.properties.iter().find(|(name, property)| {
                                    property.read_only != Some(true)
                                        && property
                                            .reference
                                            .as_deref()
                                            .and_then(|reference| {
                                                reference.strip_prefix("#/components/schemas/")
                                            })
                                            .and_then(|name| doc.components.schemas.get(name))
                                            .is_none_or(|target| target.read_only != Some(true))
                                        && parent_names.contains(&declared(name))
                                })
                            {
                                return Err(refusal(path, Class::RequestPropertyNameCollision, format!("{location} body property {:?} collides with another request property; give the properties distinct declared names", declared(name))));
                            }
                        }
                    }
                }
            }
            let mut parameter_names = std::collections::HashMap::new();
            // A header the client carries is no request property here either:
            // measured at Fern CLI 5.163.1 / fern-python-sdk 5.41.3, a lifted
            // `Page-Size` beside a `page_size` query parameter generates
            // (docs/fern-measurements/output-defects/612-parameter-location-collision),
            // where a `page-size` header on one operation is refused.
            // `names` holds the parameters' names, then the body properties'.
            for (index, name) in names.iter().enumerate() {
                if op.parameters.get(index).is_some_and(promoted) {
                    continue;
                }
                // Fern's camelCase normalization drops non-alphanumeric ends, so
                // a `shelf[]` query parameter beside `shelf` is one name it
                // refuses (docs/fern-measurements/handed-off/document-acceptance/
                // never-compared-request-property-camelcase-collision/), where
                // crozier would otherwise pass `shelf` twice.
                let identifier = crate::naming::to_snake_case(name)
                    .trim_matches(|ch: char| !ch.is_alphanumeric())
                    .to_owned();
                if let Some(previous) = parameter_names.insert(identifier, name) {
                    if previous != name {
                        return Err(refusal(path, Class::RequestPropertyCamelcaseCollision, format!("{location} parameters {previous:?} and {name:?} normalize to the same identifier; give them distinct names")));
                    }
                }
            }
            for parameter in &op.parameters {
                if let Some(schema) = &parameter.schema {
                    // A header whose inline schema defaults to a string is sent
                    // as that constant (or, lifted to the client, typed `str`),
                    // so Fern names no member of its enum: Airflow's optional
                    // `accept` header over `application/json`, `text/plain` and
                    // `*/*`, defaulting to `*/*`, is the constant
                    // `"accept": "*/*"` at the certified pair (issue #956). Its
                    // descendants still need names.
                    let constant_header = parameter.location
                        == Some(crate::openapi::ParameterLocation::Header)
                        && schema.reference.is_none()
                        && schema
                            .default
                            .as_ref()
                            .and_then(serde_json::Value::as_str)
                            .is_some_and(|value| !value.is_empty());
                    check_schema_names(
                        schema,
                        &format!("{location} parameter {}", parameter.name),
                        path,
                        &doc.components.schemas,
                        !constant_header,
                    )?;
                }
                for media in parameter.content.values() {
                    if let Some(schema) = &media.schema {
                        check_schema(
                            schema,
                            &format!("{location} parameter {}", parameter.name),
                            path,
                            &doc.components.schemas,
                        )?;
                    }
                }
            }
            if let Some(body) = &op.request_body {
                for media in body.content.values() {
                    if let Some(schema) = &media.schema {
                        // Fern emits a direct singleton scalar body as a literal,
                        // without forming an enum member. Descendants still need names.
                        let literal_body = schema.reference.is_none()
                            && schema
                                .enum_values
                                .as_ref()
                                .is_some_and(|values| values.len() == 1);
                        check_schema_names(
                            schema,
                            &format!("{location} request body"),
                            path,
                            &doc.components.schemas,
                            !literal_body,
                        )?;
                    }
                }
            }
            for (status, response) in &op.responses {
                for media in response.content.values() {
                    if let Some(schema) = &media.schema {
                        check_schema(
                            schema,
                            &format!("{location} response {status}"),
                            path,
                            &doc.components.schemas,
                        )?;
                    }
                }
            }
        }
    }
    Ok(())
}

// llmlint: ignore[contracts_have_one_source_or_a_drift_gate] Fern checks camelCase declaration names here, while IR emits snake_case Python parameters. Only X-prefix removal is shared through ir::header_param_stem; Python casing changes must not change the measured Fern declaration contract.
fn fern_header_declaration_name(wire: &str) -> String {
    let mut name = crate::naming::to_pascal_case(crate::ir::header_param_stem(wire));
    if let Some(first) = name.get_mut(..1) {
        first.make_ascii_lowercase();
    }
    name
}

fn source_document(path: &Path) -> Result<serde_json::Value> {
    let text = std::fs::read_to_string(path).map_err(|source| Error::ReadSpec {
        path: path.to_owned(),
        source,
    })?;
    let mut source =
        crate::document_refusals::value_from_str(&text).map_err(|error| Error::ParseSpec {
            path: path.to_owned(),
            message: format!("unparseable-document: {error}"),
        })?;
    crate::refs::declare_joined_schemas(&mut source, path);
    Ok(source)
}

fn source_target<'a>(
    source: &'a serde_json::Value,
    mut node: &'a serde_json::Value,
) -> &'a serde_json::Value {
    let mut visited = std::collections::HashSet::new();
    while let Some(reference) = node["$ref"]
        .as_str()
        .filter(|reference| reference.starts_with("#/"))
    {
        if !visited.insert(reference) {
            break;
        }
        let Some(target) = source_pointer_target(source, reference) else {
            break;
        };
        node = target;
    }
    node
}

fn source_pointer_target<'a>(
    source: &'a serde_json::Value,
    reference: &str,
) -> Option<&'a serde_json::Value> {
    let mut target = source;
    for part in reference.strip_prefix("#/")?.split('/') {
        let key = part.replace("~1", "/").replace("~0", "~");
        target = match target {
            serde_json::Value::Array(items) => {
                key.parse::<usize>().ok().and_then(|index| items.get(index))
            }
            _ => target.get(key.as_str()),
        }?;
    }
    (!target.is_null()).then_some(target)
}

fn source_property_names(
    source: &serde_json::Value,
    node: &serde_json::Value,
    visited: &mut std::collections::HashSet<String>,
    names: &mut std::collections::HashMap<String, String>,
) {
    if let Some(reference) = node["$ref"].as_str() {
        if !visited.insert(reference.to_owned()) {
            return;
        }
    }
    let node = source_target(source, node);
    for (key, property) in node["properties"].as_object().into_iter().flatten() {
        let wire = key.as_str();
        if let Some(name) = request_property_name(property) {
            names.insert(wire.to_owned(), name.to_owned());
        }
    }
    for member in node["allOf"].as_array().into_iter().flatten() {
        source_property_names(source, member, visited, names);
    }
}

/// Whether Fern generates past two parameters in different locations that share
/// a request name, so neither is refused. Measured at Fern CLI 5.163.1 /
/// fern-python-sdk 5.41.3
/// (`docs/fern-measurements/output-defects/612-parameter-location-collision/`):
/// `fern check` reports the pair, but `fern generate` writes an SDK past it.
/// A cookie parameter never reaches the signature, so it collides with
/// nothing; and the importer renames a path parameter declaring no name of its
/// own to `{name}PathParam` when a query parameter or header has its very wire
/// name (`ir::rename_claimed_path_params`). Two names that only normalize alike
/// (`shelf_id` beside `shelfId`) still refuse: Fern refuses them too.
fn generated_location_pair(
    (parameter, declared): (&crate::openapi::Parameter, bool),
    (other, other_declared): (&crate::openapi::Parameter, bool),
) -> bool {
    use crate::openapi::ParameterLocation::{Cookie, Header, Path, Query};
    let renamed_path = |path: &crate::openapi::Parameter,
                        path_declared: bool,
                        claimant: &crate::openapi::Parameter| {
        path.location == Some(Path)
            && !path_declared
            && matches!(claimant.location, Some(Query | Header))
            && claimant.name == path.name
    };
    parameter.location == Some(Cookie)
        || other.location == Some(Cookie)
        || renamed_path(parameter, declared, other)
        || renamed_path(other, other_declared, parameter)
}

/// The request name a body property declares: its `x-crozier-property-name` /
/// `x-fern-property-name` — the Fern definition `name` the collision check
/// compares — else the parameter-name spelling this validator also reads.
fn request_property_name(property: &serde_json::Value) -> Option<&str> {
    crate::openapi::refusal_property_name(property)
        .or_else(|| crate::openapi::refusal_parameter_name(property))
}

/// Refuse an `allOf` whose `$ref` parents Fern flattens into one object that
/// redeclares a property one of them inherits. Measured at Fern CLI 5.163.1 /
/// fern-python-sdk 5.41.3 (this class's probe and shapes): a response
/// `allOf: [CollectionResponse, CommonFailure]`, where both parents declare
/// `result` and `CollectionResponse` also inherits it from its own `$ref`
/// parent, fails `fern check` and `fern generate` with `Object has multiple
/// properties named "result"`. Two parents declaring it with no inheritance, a
/// second parent not declaring it, a single parent, and an object redeclaring
/// its one parent's property all generate.
///
/// The inheriting parent must compose more than its one `$ref`: properties of
/// its own (`CollectionResponse`'s inline `result`) or a second `$ref` (SURFnet's
/// `Offering`, `allOf: [OfferingId, OfferingProperties]`). Measured at Fern CLI 5.216.0 /
/// fern-python-sdk 5.42.0 (#985,
/// `docs/fern-measurements/naming-acceptance/repeated-inherited-properties/`),
/// Benchling's `OligoCreate` is `allOf: [OligoBaseRequestForCreate,
/// CreateEntityIntoRegistry]`, where `OligoBaseRequestForCreate` is only
/// `allOf: [$ref OligoBaseRequest, {required: [name]}]`, and the pair
/// generates one `folder_id` field from the two declarations, whatever their
/// types or descriptions, while the same parent adding one property of its own
/// is refused.
fn check_shared_parent_properties(doc: &OpenApi, path: &Path) -> Result<()> {
    let schemas = &doc.components.schemas;
    let refuse = |schema: &Schema, location: &str| {
        match shared_parent_property(schema, schemas) {
        Some(name) => Err(refusal(path, Class::ObjectPropertyNameCollision, format!("{location} property {name:?} is declared by two `allOf` parents and inherited by one; give the parents distinct property names"))),
        None => Ok(()),
    }
    };
    for (name, schema) in schemas {
        refuse(schema, &format!("#/components/schemas/{name}"))?;
    }
    for (route, item) in &doc.paths {
        for (method, op) in item.operations() {
            for (code, response) in &op.responses {
                for media in response.content.values() {
                    if let Some(schema) = &media.schema {
                        refuse(schema, &format!("{method} {route} response {code}"))?;
                    }
                }
            }
            for media in op
                .request_body
                .iter()
                .flat_map(|body| body.content.values())
            {
                if let Some(schema) = &media.schema {
                    refuse(schema, &format!("{method} {route} request body"))?;
                }
            }
        }
    }
    Ok(())
}

/// The property two or more of `schema`'s `$ref` parents declare (at any depth)
/// where one of them reaches it through a `$ref` parent of its own and composes
/// more beside it: properties of its own, or a second `$ref`.
fn shared_parent_property(
    schema: &Schema,
    schemas: &indexmap::IndexMap<String, Schema>,
) -> Option<String> {
    let parents: Vec<&Schema> = schema
        .all_of
        .iter()
        .flatten()
        .filter_map(|member| {
            schemas.get(
                member
                    .reference
                    .as_deref()?
                    .strip_prefix("#/components/schemas/")?,
            )
        })
        .collect();
    if parents.len() < 2 {
        return None;
    }
    let declared: Vec<Vec<&str>> = parents
        .iter()
        .map(|parent| {
            let mut names = Vec::new();
            collect_property_names(
                parent,
                schemas,
                &mut std::collections::HashSet::new(),
                &mut names,
                false,
            );
            names
        })
        .collect();
    for (index, parent) in parents.iter().enumerate() {
        let members = parent.all_of.iter().flatten();
        let composed = !parent.properties.is_empty()
            || members
                .clone()
                .filter(|member| member.reference.is_some())
                .count()
                > 1
            || members
                .clone()
                .any(|member| member.reference.is_none() && !member.properties.is_empty());
        if !composed {
            continue;
        }
        let mut inherited = Vec::new();
        for member in parent
            .all_of
            .iter()
            .flatten()
            .filter(|member| member.reference.is_some())
        {
            collect_property_names(
                member,
                schemas,
                &mut std::collections::HashSet::new(),
                &mut inherited,
                false,
            );
        }
        if let Some(name) = inherited.into_iter().find(|name| {
            declared
                .iter()
                .enumerate()
                .any(|(other, names)| other != index && names.contains(name))
        }) {
            return Some(name.to_owned());
        }
    }
    None
}

fn collect_property_names<'a>(
    schema: &'a Schema,
    schemas: &'a indexmap::IndexMap<String, Schema>,
    visited: &mut std::collections::HashSet<&'a str>,
    names: &mut Vec<&'a str>,
    request_only: bool,
) {
    if let Some(reference) = &schema.reference {
        if let Some(name) = reference.strip_prefix("#/components/schemas/") {
            if visited.insert(name) {
                if let Some(target) = schemas.get(name) {
                    collect_property_names(target, schemas, visited, names, request_only);
                }
            }
        }
    }
    names.extend(
        schema
            .properties
            .iter()
            .filter(|(_, property)| {
                !request_only
                    || (property.read_only != Some(true)
                        && property
                            .reference
                            .as_deref()
                            .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
                            .and_then(|name| schemas.get(name))
                            .is_none_or(|target| target.read_only != Some(true)))
            })
            .map(|(name, _)| name.as_str()),
    );
    for member in schema.all_of.iter().flatten() {
        collect_property_names(member, schemas, visited, names, request_only);
    }
}

fn check_schema(
    schema: &Schema,
    location: &str,
    path: &Path,
    schemas: &indexmap::IndexMap<String, Schema>,
) -> Result<()> {
    check_schema_names(schema, location, path, schemas, true)
}

fn check_schema_names(
    schema: &Schema,
    location: &str,
    path: &Path,
    schemas: &indexmap::IndexMap<String, Schema>,
    check_enum: bool,
) -> Result<()> {
    // An object redeclaring a property its nullable `allOf` base declares is
    // generated, one field per name, since Fern CLI 5.163.1 (authored probe
    // 549-object-property-name-collision); Fern CLI 5.67.1 refused it.
    // A union mapping a value to a bare schema name is `typing.Any` to Fern,
    // whose discriminant it never reads: Fern CLI 5.163.1 generates the
    // openapi-generator AllOf sample, whose `Person` maps `c` to `Child` under
    // `$_type`, and the class probe once `TextAsset` is mapped by name.
    if crate::ir::unresolvable_mapped_union(schema) {
        return check_children(schema, location, path, schemas);
    }
    let explicit = schema.discriminator.as_ref().filter(|_| {
        schema.ty.as_ref().map_or(
            schema.enum_values.is_none() && (schema.any_of.is_none() || schema.one_of.is_some()),
            |ty| ty.primary() == Some("object"),
        )
    });
    // A discriminator that declares the tag's Python name is named by that:
    // the hand-written `telescope-renamed-discriminant` fixture renames `$class`
    // with `x-fern-property-name`, and Fern generates the union.
    let discriminant = explicit
        .map(|tag| {
            tag.declared_property_name()
                .unwrap_or(&tag.property_name)
                .to_string()
        })
        .or_else(|| crate::ir::inferred_discriminant_property(schema, schemas));
    if let Some(discriminant) = discriminant.filter(|name| !usable_name(name)) {
        return Err(refusal(path, Class::DiscriminantValueUnsuitable, format!(
                "{location} discriminant {discriminant:?}; use a letter-led identifier containing letters, numbers and underscores"
            )));
    }
    // Measured at Fern CLI 5.67.1 (not re-measured at the certified pair):
    // invalid overrides warn and fall back to the original value, so they
    // cannot rescue a value Fern cannot name.
    let names: std::collections::BTreeMap<_, _> = schema
        .enum_member_names()
        .filter(|(_, name)| usable_name(name))
        .collect();
    if let Some(values) = schema.enum_values.as_ref().filter(|_| check_enum) {
        // Integer enums and mixed-kind enums do not declare string enum members
        // in Fern. Bungie's integer bit flags even spell their values as strings.
        let string_enum = schema.ty.as_ref().map_or_else(
            || values.iter().all(serde_json::Value::is_string),
            |ty| {
                ty.primary() == Some("string")
                    && values
                        .iter()
                        .all(|value| value.is_string() || value.is_null())
            },
        );
        if !string_enum {
            return check_children(schema, location, path, schemas);
        }
        for value in values.iter().filter_map(serde_json::Value::as_str) {
            if names.contains_key(value) {
                continue;
            }
            let member = crate::naming::enum_member_name(value);
            let bare_number = !value.is_empty() && value.bytes().all(|byte| byte.is_ascii_digit());
            if (member == "_" && !value.is_ascii()) || (bare_number && member.starts_with('_')) {
                return Err(refusal(
                    path,
                    Class::EnumValueUnnameable,
                    format!(
                        "{location} enum value {value:?}; declare a usable name with x-crozier-enum"
                    ),
                ));
            }
            let starts_with_unspelled_digit = !value.starts_with(|ch: char| ch.is_ascii_digit())
                && value
                    .trim_start_matches(|ch: char| !ch.is_alphanumeric())
                    .starts_with(|ch: char| ch.is_ascii_digit());
            if member.starts_with('_') || starts_with_unspelled_digit {
                return Err(refusal(
                    path,
                    Class::EnumNameUnsuitable,
                    format!(
                        "{location} enum value {value:?}; declare a usable name with x-crozier-enum"
                    ),
                ));
            }
        }
    }
    check_children(schema, location, path, schemas)
}

fn usable_name(name: &str) -> bool {
    name.starts_with(|ch: char| ch.is_ascii_alphabetic())
        && name
            .bytes()
            .all(|byte| byte.is_ascii_alphanumeric() || byte == b'_')
}

fn check_children(
    schema: &Schema,
    location: &str,
    path: &Path,
    schemas: &indexmap::IndexMap<String, Schema>,
) -> Result<()> {
    for (name, child) in &schema.properties {
        check_schema(
            child,
            &format!("{location}/properties/{name}"),
            path,
            schemas,
        )?;
    }
    if let Some(child) = &schema.items {
        check_schema(child, &format!("{location}/items"), path, schemas)?;
    }
    if let Some(AdditionalProperties::Schema(child)) = &schema.additional_properties {
        check_schema(
            child,
            &format!("{location}/additionalProperties"),
            path,
            schemas,
        )?;
    }
    for (kind, children) in [
        ("allOf", &schema.all_of),
        ("oneOf", &schema.one_of),
        ("anyOf", &schema.any_of),
    ] {
        if let Some(children) = children {
            for (index, child) in children.iter().enumerate() {
                check_schema(child, &format!("{location}/{kind}/{index}"), path, schemas)?;
            }
        }
    }
    Ok(())
}

/// Two operations of one tag whose different `operationId`s name one request type
/// (`deletePetBy"Id` and `delete\PetById`), where each takes one: a
/// query or header parameter, or an inline body.
///
/// Read from the document: the IR has already dropped the earlier operation,
/// whose method the later one's would override.
fn operation_ids_of_one_request_type(doc: &OpenApi) -> Option<String> {
    use crate::openapi::ParameterLocation::{Header, Query};
    let lifted = crate::ir::global_headers(doc);
    let sent = |parameter: &crate::openapi::Parameter| match parameter.location {
        Some(Query) => true,
        Some(Header) => {
            !crate::ir::is_transport_managed_parameter(&parameter.name)
                && !lifted
                    .iter()
                    .any(|header| header.wire_name == parameter.name)
        }
        _ => false,
    };
    let mut first = std::collections::HashMap::new();
    for (route, item) in &doc.paths {
        for (method, op) in item.operations() {
            let Some(id) = op.operation_id.as_deref().filter(|id| !id.is_empty()) else {
                continue;
            };
            let inline_body = op.request_body.as_ref().is_some_and(|body| {
                body.content.values().any(|media| {
                    media.schema.as_ref().is_some_and(|schema| {
                        schema.reference.is_none() && !schema.properties.is_empty()
                    })
                })
            });
            if op.sdk_method_name().is_some() || !(inline_body || op.parameters.iter().any(sent)) {
                continue;
            }
            // The whole `operationId` names the type, where the method may drop
            // its route (LangChain's `get_assistant_subgraphs`, one method of
            // two types).
            let name = format!("{}Request", crate::naming::class_name(id));
            let module = crate::ir::endpoint_module(op, route);
            if let Some(earlier) = first
                .insert((module, name.clone()), id)
                .filter(|earlier| *earlier != id)
            {
                return Some(format!(
                    "{method} {route} operationId {id:?} and {earlier:?} both name the request type {name}; give the operations distinct names"
                ));
            }
        }
    }
    None
}

/// Compare names after lowering, before any output directory is created.
pub(crate) fn validate_ir(
    ir: &crate::ir::Ir,
    doc: &OpenApi,
    path: &Path,
    strict: bool,
) -> Result<()> {
    for decl in ir
        .types
        .iter()
        .chain(ir.tag_types.iter().map(|tag| &tag.decl))
    {
        if decl.module().len() + ".py".len() > 255 {
            return Err(refusal_error(refusal(path, Class::GeneratedFileNameTooLong, format!("type {} would write {}.py, exceeding the filename limit; shorten its declared name or nested property names", decl.name(), decl.module())), strict));
        }
    }
    // Two component schemas whose names differ only in their first letter's case
    // (`PaymentType`, `paymentType`; `Shelf`, `shelf`) are one type to the
    // certified pair, which keeps the later declaration and generates, as
    // `deduplicate_type_names` does: no type-name refusal. Where an operation
    // answers the earlier one, its example fails against the merged type and
    // the certified pair refuses that as `example-unexpected-property` or
    // `example-not-enum-value`, which crozier's example checks refuse first
    // (docs/fern-measurements/handed-off/document-acceptance/
    // crozier-refuses-type-name-collision/ and never-compared-type-name-collision/).
    let roots: std::collections::HashSet<_> = doc
        .components
        .schemas
        .keys()
        .map(|name| crate::naming::class_name(name))
        .collect();
    // The certified pair declares each error beside the root types and steps aside
    // for a component keyed exactly like it, but not for one only its cased name
    // makes the same (`bad_request_error` beside a 400, chatwoot's document).
    for error in &ir.errors {
        let component = doc.components.schemas.keys().find(|key| {
            **key != error.class_name && crate::naming::class_name(key) == error.class_name
        });
        if let Some(component) =
            component.filter(|_| ir.types.iter().any(|decl| decl.name() == error.class_name))
        {
            return Err(refusal_error(refusal(path, Class::TypeNameCollision, format!("component schema {component:?} and the error an operation answers are both {}; give the schema another name", error.class_name)), strict));
        }
    }
    if let Some(element) = operation_ids_of_one_request_type(doc) {
        return Err(refusal_error(
            refusal(path, Class::TypeNameCollision, element),
            strict,
        ));
    }
    let mut request_names = std::collections::HashMap::new();
    for (route, item) in &doc.paths {
        for (method, op) in item.operations() {
            if ir.endpoints.iter().any(|endpoint| {
                endpoint.path == *route
                    && endpoint.http_method == method
                    && endpoint.body_schema_dropped
            }) {
                for body in op.request_body.iter() {
                    for media in body.content.values() {
                        if let Some(reference) = media
                            .schema
                            .as_ref()
                            .and_then(|schema| schema.reference.as_deref())
                        {
                            if let Some((parent, schema)) = reference
                                .strip_prefix("#/components/schemas/")
                                .and_then(|name| {
                                    doc.components
                                        .schemas
                                        .get(name)
                                        .map(|schema| (name, schema))
                                })
                            {
                                for (property, field) in &schema.properties {
                                    let name = crate::naming::child_class_name(parent, property);
                                    if field.enum_values.as_ref().is_some_and(|values| {
                                        values.len() > 1
                                            && values.iter().all(serde_json::Value::is_string)
                                    }) && roots.contains(&name)
                                    {
                                        return Err(refusal_error(refusal(path, Class::TypeNameCollision, format!("{method} {route} body property {property:?} declares enum {name}, already declared by a component schema; give the declarations distinct names")), strict));
                                    }
                                }
                            }
                        }
                    }
                }
            }
            // A `stream-condition` operation's two halves each take a request
            // type Fern synthesizes: `{Ctx}Request` and `{Ctx}StreamRequest`. A
            // component schema of either name, the body's own or any other, is
            // "already declared in this file" to pinned Fern, which
            // refuses rather than renames:
            // docs/fern-refusals/type-name-collision/evidence/stream-split-*.
            if op.request_body.is_some()
                && op
                    .streaming()
                    .and_then(crate::openapi::Streaming::condition_property)
                    .is_some()
            {
                let context = crate::ir::endpoint_pascal_context(op, method, route);
                for name in [
                    format!("{context}Request"),
                    format!("{context}StreamRequest"),
                ] {
                    if let Some(component) = doc
                        .components
                        .schemas
                        .keys()
                        .find(|component| crate::naming::class_name(component) == name)
                    {
                        return Err(refusal_error(refusal(path, Class::TypeNameCollision, format!("{method} {route} stream-condition request type {name} collides with component schema {component:?}; give the schema another name, or the method another x-fern-sdk-method-name")), strict));
                    }
                }
            }
            let inline_body = op.request_body.as_ref().is_some_and(|body| {
                body.content.values().any(|media| {
                    media.schema.as_ref().is_some_and(|schema| {
                        schema.reference.is_none() && !schema.properties.is_empty()
                    })
                })
            });
            // Two operations sharing an `operationId` across tags also share the
            // request type Fern names for an inline list body (3GPP's
            // `AmfContext3gpp`, two JSON Patch lists).
            let list_body = op.request_body.as_ref().is_some_and(|body| {
                body.content.values().any(|media| {
                    media
                        .schema
                        .as_ref()
                        .is_some_and(|schema| schema.reference.is_none() && schema.items.is_some())
                })
            });
            if list_body && op.sdk_method_name().is_none() {
                if let Some(id) = op.operation_id.as_deref() {
                    let namespace = crate::ir::endpoint_module(op, route);
                    if request_names
                        .insert(id.to_owned(), namespace.clone())
                        .is_some_and(|previous| previous != namespace)
                    {
                        return Err(refusal_error(refusal(path, Class::TypeNameCollision, format!("{method} {route} request type {}Request collides with that of another operation {id:?}; give each operation its own operationId", crate::ir::endpoint_pascal_context(op, method, route))), strict));
                    }
                }
            }
            let has_request =
                (!op.parameters.is_empty() && op.request_body.is_none()) || inline_body;
            if has_request {
                let name = format!(
                    "{}Request",
                    crate::ir::endpoint_pascal_context(op, method, route)
                );
                let namespace = crate::ir::endpoint_module(op, route);
                let duplicate = op.sdk_method_name().is_none()
                    && op.operation_id.as_deref().is_some_and(|id| {
                        request_names
                            .insert(id.to_owned(), namespace.clone())
                            .is_some_and(|previous| previous != namespace)
                    });
                // A multipart field uses this existing component; no second
                // whole-request type is declared for its flattened form.
                let request_collision = inline_body
                    && roots.contains(&name)
                    && ir.types.iter().any(|decl| decl.name() == name);
                let multipart_existing_request = request_collision
                    && ir.types.iter().any(|decl| {
                        matches!(decl, crate::ir::TypeDecl::Object(object) if object.name == name)
                    })
                    && op.request_body.as_ref().is_some_and(|body| {
                        body.content.len() == 1
                            && body
                                .content
                                .get("multipart/form-data")
                                .is_some_and(|media| {
                                    media.schema.as_ref().is_some_and(|schema| {
                                        schema.reference.is_none()
                                            && schema.properties.values().any(|field| {
                                                field.reference.as_deref().is_some_and(
                                                    |reference| {
                                                        reference
                                                            .strip_prefix("#/components/schemas/")
                                                            == Some(name.as_str())
                                                    },
                                                )
                                            })
                                    })
                                })
                    });
                if (request_collision && !multipart_existing_request) || duplicate {
                    return Err(refusal_error(refusal(path, Class::TypeNameCollision, format!("{method} {route} request type {name} collides with another declaration; give the types distinct declared names")), strict));
                }
            }
        }
    }
    // Pinned Fern accepts a header parameter's enum named like a root
    // schema (it checks and generates), while a query parameter's is "already
    // declared": docs/fern-refusals/type-name-collision/evidence/
    // namespaced-header-enum-*.pinned-fern.log.
    let header_enums: std::collections::HashSet<String> = doc
        .paths
        .iter()
        .flat_map(|(route, item)| {
            item.operations().into_iter().flat_map(move |(method, op)| {
                let context = crate::ir::request_context(op, method, route);
                op.parameters
                    .iter()
                    .filter(|parameter| {
                        parameter.location == Some(crate::openapi::ParameterLocation::Header)
                    })
                    .map(move |parameter| {
                        crate::ir::request_parameter_type_name(&context, &parameter.name)
                    })
            })
        })
        .collect();
    // A component declaring an SDK group (or `x-tags`) is written into that
    // group's package rather than the root's: there it is its own declaration,
    // not a second one beside it, and the certified pair generates it
    // (docs/fern-measurements/handed-off/document-acceptance/
    // crozier-refuses-type-name-collision/, AssemblyAI's `RedactedAudioStatus`).
    let placed: std::collections::HashSet<String> = doc
        .components
        .schemas
        .iter()
        .filter(|(_, schema)| schema.sdk_group_name().is_some() || schema.placement_tag().is_some())
        .map(|(name, _)| crate::naming::class_name(name))
        .collect();
    for tag in &ir.tag_types {
        if matches!(tag.decl, crate::ir::TypeDecl::Enum(_))
            && !tag.module.is_empty()
            && !tag.module.contains('/')
            && roots.contains(tag.decl.name())
            && !header_enums.contains(tag.decl.name())
            && !placed.contains(tag.decl.name())
        {
            return Err(refusal_error(refusal(path, Class::TypeNameCollision, format!("enum {} in namespace {} collides with a schema declaration; give the types distinct declared names", tag.decl.name(), tag.module)), strict));
        }
    }
    let mut names = std::collections::HashMap::new();
    for (namespace, decl) in ir.types.iter().map(|decl| ("", decl)).chain(
        ir.tag_types
            .iter()
            .map(|tag| (tag.module.as_str(), &tag.decl)),
    ) {
        if let Some(previous) = names.insert(decl.name(), namespace) {
            if previous != namespace
                && !(header_enums.contains(decl.name())
                    && (previous.is_empty() || namespace.is_empty()))
                && previous
                    .rsplit_once('/')
                    .map(|(parent, _)| parent)
                    .unwrap_or("")
                    == namespace
                        .rsplit_once('/')
                        .map(|(parent, _)| parent)
                        .unwrap_or("")
            {
                return Err(refusal_error(refusal(path, Class::TypeNameCollision, format!("type {} is declared in namespaces {previous:?} and {namespace:?}; give the types distinct declared names", decl.name())), strict));
            }
        }
    }
    Ok(())
}

/// A component schema's source node without its declared type name, so two
/// declarations of one name compare on the schema they declare.
fn without_type_names(node: &serde_json::Value) -> serde_json::Value {
    let mut node = node.clone();
    if let Some(fields) = node.as_object_mut() {
        fields.remove("x-crozier-type-name");
        fields.remove("x-fern-type-name");
    }
    node
}

fn source_type_names(source: &serde_json::Value, doc: &OpenApi, path: &Path) -> Result<()> {
    let mut types: std::collections::HashMap<String, (&str, bool, serde_json::Value)> =
        std::collections::HashMap::new();
    for (name, node) in source["components"]["schemas"]
        .as_object()
        .into_iter()
        .flatten()
    {
        let name = name.as_str();
        if crate::openapi::refusal_node_ignored(node) {
            continue;
        }
        let declared = crate::openapi::refusal_type_name(node).unwrap_or(name);
        // A type name declared by one component and resolved to by another
        // (its own key or declaration) is one type to Fern, which merges them;
        // it generates the merge of two identical schemas and refuses two that
        // differ (the authored probe `376-350-declared-type-name-shared`; the
        // refusals are this class's `evidence/376-350-declared-type-name-*`).
        let hinted = crate::openapi::refusal_type_name(node).is_some();
        let body = without_type_names(node);
        let resolved = crate::openapi::declared_type_key(declared);
        if let Some((previous, previous_hinted, previous_body)) = types.get(&resolved) {
            if (hinted || *previous_hinted) && *previous_body != body {
                return Err(refusal(path, Class::TypeNameCollision, format!("component schemas {previous:?} and {name:?} both declare type {resolved} with different schemas; give them distinct names")));
            }
        } else {
            types.insert(resolved, (name, hinted, body));
        }
        let numeric = declared.chars().all(|ch| ch.is_ascii_digit())
            && declared.parse::<u64>().is_ok_and(|number| number > 9999);
        let relative_alias = node["$ref"].as_str().is_some_and(|reference| {
            !reference.starts_with('#')
                && !reference.contains("://")
                && !path
                    .parent()
                    .unwrap_or_else(|| Path::new("."))
                    .join(reference.split('#').next().unwrap_or(reference))
                    .is_file()
        });
        if numeric || relative_alias {
            return Err(refusal(path, Class::TypeNameNotLetterLed, format!("#/components/schemas/{name} cannot form a letter-led type name; give it a valid declared type name")));
        }
        if property_reference_cycle(source, node, &mut std::collections::HashSet::new()) {
            return Err(refusal(path, Class::GeneratedFileNameTooLong, format!("#/components/schemas/{name} has a recursive inline property reference whose generated filename grows without bound; use a named component reference")));
        }
        source_reference_names(source, node, &format!("#/components/schemas/{name}"), path)?;
    }
    // An inline schema declaring a type name is lifted into that type (see
    // `openapi::normalize_inline_declared_type_names`), so a name already held
    // by a component or an earlier inline declaration is one type to Fern: it
    // generates the merge of an identical schema and refuses one that differs
    // (this class's `evidence/inline-declared-type-name-*`).
    let mut held: std::collections::HashMap<String, (String, serde_json::Value)> = types
        .iter()
        .map(|(key, (name, _, body))| {
            (
                key.clone(),
                (format!("component schema {name:?}"), body.clone()),
            )
        })
        .collect();
    for (name, node) in source["components"]["schemas"]
        .as_object()
        .into_iter()
        .flatten()
    {
        let name = name.as_str();
        inline_type_names(
            node,
            &format!("#/components/schemas/{name}"),
            &mut held,
            path,
        )?;
    }
    for (route, item) in &doc.paths {
        for (method, op) in item.operations() {
            if !crate::ir::endpoint_module(op, route).is_empty() {
                continue;
            }
            let operation = &source["paths"][route][method.to_ascii_lowercase()];
            let mut bodies = vec![source_target(source, &operation["requestBody"])];
            bodies.extend(
                operation["responses"]
                    .as_object()
                    .into_iter()
                    .flat_map(|mapping| mapping.values())
                    .map(|response| source_target(source, response)),
            );
            for media in bodies.into_iter().flat_map(|body| {
                body["content"]
                    .as_object()
                    .into_iter()
                    .flat_map(|mapping| mapping.values())
            }) {
                inline_type_names(
                    &media["schema"],
                    &format!("{method} {route}"),
                    &mut held,
                    path,
                )?;
            }
        }
    }
    for (route, item) in &doc.paths {
        for (method, _) in item.operations() {
            let operation = &source["paths"][route][method.to_ascii_lowercase()];
            let mut schemas = Vec::new();
            for parameter in operation["parameters"].as_array().into_iter().flatten() {
                schemas.push(&source_target(source, parameter)["schema"]);
            }
            let body = source_target(source, &operation["requestBody"]);
            for media in body["content"]
                .as_object()
                .into_iter()
                .flat_map(|mapping| mapping.values())
            {
                schemas.push(&media["schema"]);
            }
            for response in operation["responses"]
                .as_object()
                .into_iter()
                .flat_map(|mapping| mapping.values())
            {
                for media in source_target(source, response)["content"]
                    .as_object()
                    .into_iter()
                    .flat_map(|mapping| mapping.values())
                {
                    schemas.push(&media["schema"]);
                }
            }
            for schema in schemas {
                source_reference_names(source, schema, &format!("{method} {route}"), path)?;
            }
        }
    }
    for (event, item) in &doc.webhooks {
        for (method, _) in item.operations() {
            let operation = &source["webhooks"][event][method.to_ascii_lowercase()];
            let body = source_target(source, &operation["requestBody"]);
            for media in body["content"]
                .as_object()
                .into_iter()
                .flat_map(|mapping| mapping.values())
            {
                source_reference_names(
                    source,
                    &media["schema"],
                    &format!("webhook {event}"),
                    path,
                )?;
            }
        }
    }
    Ok(())
}

/// Refuse an inline schema under `node` whose declared type name is already
/// held by a different schema, recording each new declaration in `held` in the
/// order the lifting reads them: properties, items, map values, then members.
fn inline_type_names(
    node: &serde_json::Value,
    location: &str,
    held: &mut std::collections::HashMap<String, (String, serde_json::Value)>,
    path: &Path,
) -> Result<()> {
    if node.get("$ref").is_some() || crate::openapi::refusal_node_ignored(node) {
        return Ok(());
    }
    let mut children: Vec<&serde_json::Value> = node["properties"]
        .as_object()
        .into_iter()
        .flat_map(|mapping| mapping.values())
        .collect();
    children.push(&node["items"]);
    children.push(&node["additionalProperties"]);
    for members in ["oneOf", "anyOf", "allOf"] {
        children.extend(node[members].as_array().into_iter().flatten());
    }
    for child in children {
        if !child.is_object() || child.get("$ref").is_some() {
            continue;
        }
        if let Some(declared) = crate::openapi::refusal_type_name(child) {
            let key = crate::openapi::declared_type_key(declared);
            let body = without_type_names(child);
            match held.get(&key) {
                Some((holder, held_body)) if *held_body != body => {
                    return Err(refusal(path, Class::TypeNameCollision, format!("{location} declares type {key} inline with a different schema than {holder}; give them distinct declared type names")));
                }
                Some(_) => {}
                None => {
                    held.insert(key, (format!("the inline declaration in {location}"), body));
                }
            }
        }
        inline_type_names(child, location, held, path)?;
    }
    Ok(())
}

fn source_reference_names(
    source: &serde_json::Value,
    node: &serde_json::Value,
    location: &str,
    path: &Path,
) -> Result<()> {
    if crate::openapi::refusal_node_ignored(node) {
        return Ok(());
    }
    if let Some(reference) = node["$ref"].as_str() {
        // Only a reference that resolves: measured at Fern CLI 5.163.1, one into a
        // document with no such `definitions` member generates
        // (`missing-definitions-ref` control; Gestor's `#/definitions/Contacto`).
        if (reference.starts_with("#/definitions/") || reference.starts_with("#/webhooks/"))
            && source_pointer_target(source, reference).is_some()
        {
            let target = source_target(source, node);
            if target["type"].as_str() == Some("object") || target["properties"].is_object() {
                return Err(refusal(path, Class::TypeNameNotLetterLed, format!("{location} reference {reference:?} forms an empty object type name; use a component schema reference")));
            }
        }
        return Ok(());
    }
    for property in node["properties"]
        .as_object()
        .into_iter()
        .flat_map(|mapping| mapping.values())
    {
        source_reference_names(source, property, location, path)?;
    }
    for key in ["items", "additionalProperties"] {
        if node[key].is_object() {
            source_reference_names(source, &node[key], location, path)?;
        }
    }
    for key in ["allOf", "oneOf", "anyOf"] {
        for member in node[key].as_array().into_iter().flatten() {
            source_reference_names(source, member, location, path)?;
        }
    }
    Ok(())
}

fn property_reference_cycle(
    source: &serde_json::Value,
    node: &serde_json::Value,
    stack: &mut std::collections::HashSet<String>,
) -> bool {
    if let Some(reference) = node["$ref"].as_str() {
        if !reference.starts_with("#/components/schemas/") || !reference.contains("/properties/") {
            return false;
        }
        if !stack.insert(reference.to_owned()) {
            return true;
        }
        let cycle = source_pointer_target(source, reference)
            .is_some_and(|target| property_reference_cycle(source, target, stack));
        stack.remove(reference);
        return cycle;
    }
    node["properties"]
        .as_object()
        .into_iter()
        .flat_map(|mapping| mapping.values())
        .any(|property| property_reference_cycle(source, property, stack))
        || (node["items"].is_object() && property_reference_cycle(source, &node["items"], stack))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_legacy_definitions_reference_is_refused_only_where_it_resolves() {
        let class = Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/type-name-not-letter-led");
        let verdict = |shape: &str| {
            let path = class.join(shape);
            let source: serde_json::Value =
                crate::yaml::from_str(&std::fs::read_to_string(&path).unwrap()).unwrap();
            let manager = &source["components"]["schemas"]["Manager"];
            source_reference_names(&source, manager, "#/components/schemas/Manager", &path)
                .err()
                .map(|error| error.to_string())
        };
        let error = verdict("legacy-definitions-ref-probe.yml").unwrap_or_default();
        assert!(
            error.contains("type-name-not-letter-led: #/components/schemas/Manager reference \"#/definitions/Contact\""),
            "{error}"
        );
        assert_eq!(verdict("missing-definitions-ref-control.yml"), None);
    }

    #[test]
    fn multipart_existing_request_component_is_not_a_second_declaration() {
        let fixture = Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-measurements/superseded-fixtures/multipart-request-name/openapi.yml");
        let mut doc = crate::openapi::load(&fixture).unwrap();
        let config = crate::config::GenerateConfig::new(
            fixture.clone(),
            "out".into(),
            Some("fern".into()),
            None,
            None,
            crate::settings::ExtraFields::default(),
            "Cabinet",
        )
        .unwrap();
        let check =
            |doc: &OpenApi| validate_ir(&crate::ir::build(doc, &config), doc, &fixture, false);
        check(&doc).unwrap();
        let object = doc
            .components
            .schemas
            .get_mut("UploadEmblemRequest")
            .unwrap();
        let original = object.clone();
        *object = crate::yaml::from_str("type: string\nenum: [blue, green]\n").unwrap();
        let error = check(&doc).unwrap_err().to_string();
        assert!(error.contains("type-name-collision"), "{error}");
        doc.components
            .schemas
            .insert("UploadEmblemRequest".into(), original);
        let operation = doc
            .paths
            .get_mut("/emblems")
            .unwrap()
            .post
            .as_mut()
            .unwrap();
        let content = &mut operation.request_body.as_mut().unwrap().content;
        let media = content.shift_remove("multipart/form-data").unwrap();
        content.insert("application/json".into(), media);
        let error = check(&doc).unwrap_err().to_string();
        assert!(
            error.contains("type-name-collision") && error.contains("UploadEmblemRequest"),
            "{error}"
        );
    }

    /// `validate`'s refusal line over a committed registry shape, or `None` when it generates.
    fn shape_refusal(shape: &str) -> Option<String> {
        let path = Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals")
            .join(shape);
        let doc = crate::openapi::load(&path).unwrap();
        let config = crate::config::GenerateConfig::new(
            path.clone(),
            "out".into(),
            Some("fern".into()),
            None,
            None,
            crate::settings::ExtraFields::default(),
            "Api",
        )
        .unwrap();
        validate(&doc, &path, false, &crate::ir::build(&doc, &config))
            .err()
            .map(|error| error.to_string())
    }

    /// `validate`'s refusal line over `source`, or `None` when it generates.
    fn document_refusal(source: &str) -> Option<String> {
        let dir = tempfile::tempdir().unwrap();
        let path = dir.path().join("openapi.yml");
        std::fs::write(&path, source).unwrap();
        let doc = crate::openapi::load(&path).unwrap();
        let config = crate::config::GenerateConfig::new(
            path.clone(),
            "out".into(),
            Some("fern".into()),
            None,
            None,
            crate::settings::ExtraFields::default(),
            "Api",
        )
        .unwrap();
        validate(&doc, &path, false, &crate::ir::build(&doc, &config))
            .err()
            .map(|error| error.to_string())
    }

    /// Measured at Fern CLI 5.163.1 / fern-python-sdk 5.41.3: a union mapping
    /// a value to a bare schema name is `typing.Any` to Fern, which generates
    /// past an unusable discriminant there, under a `oneOf` or an inheritance
    /// base alike, while it still refuses one mapped by references only. The
    /// suspended check still reaches the union's own properties.
    #[test]
    fn a_bare_name_mapping_suspends_only_its_own_discriminant_check() {
        let document = |schemas: &str| {
            format!(
                "openapi: 3.0.3\ninfo: {{title: t, version: '1'}}\npaths: {{}}\n\
                 components:\n  schemas:\n{schemas}\
                 \x20   Stamp: {{type: object, properties: {{'$label': {{type: string}}}}}}\n\
                 \x20   Sticker: {{type: object, properties: {{'$label': {{type: string}}}}}}\n"
            )
        };
        let one_of = |mapping: &str, property: &str| {
            document(&format!(
                "    Label:\n      oneOf: [{{$ref: '#/components/schemas/Stamp'}}, {{$ref: '#/components/schemas/Sticker'}}]\n\
                 \x20     discriminator: {{propertyName: '$label', mapping: {{{mapping}}}}}\n{property}"
            ))
        };
        let inheritance = |mapping: &str| {
            document(&format!(
                "    Label:\n      type: object\n      properties: {{'@kind': {{type: string}}}}\n\
                 \x20     discriminator: {{propertyName: '@kind', mapping: {{{mapping}}}}}\n"
            ))
        };
        let pointers =
            "stamp: '#/components/schemas/Stamp', sticker: '#/components/schemas/Sticker'";
        let mixed = "stamp: '#/components/schemas/Stamp', sticker: Sticker";
        for (source, refused) in [
            (one_of(mixed, ""), false),
            (inheritance(mixed), false),
            (inheritance("sticker: Sticker"), false),
            (one_of(pointers, ""), true),
            (inheritance(pointers), true),
        ] {
            let refusal = document_refusal(&source);
            assert_eq!(refusal.is_some(), refused, "{source}\n{refusal:?}");
            if let Some(refusal) = refusal {
                assert!(
                    refusal.contains("discriminant-value-unsuitable"),
                    "{refusal}"
                );
                assert!(refusal.contains("#/components/schemas/Label"), "{refusal}");
            }
        }
        let nested = one_of(
            mixed,
            "      properties:\n        tag:\n          type: object\n\
             \x20         oneOf: [{$ref: '#/components/schemas/Stamp'}]\n\
             \x20         discriminator: {propertyName: '_t', mapping: {stamp: '#/components/schemas/Stamp'}}\n",
        );
        let refusal = document_refusal(&nested).expect("the nested discriminant is still checked");
        assert!(
            refusal.contains("Label/properties/tag discriminant \"_t\""),
            "{refusal}"
        );
    }

    /// Measured at Fern CLI 5.163.1 / fern-python-sdk 5.41.3
    /// (docs/fern-measurements/output-defects/612-parameter-location-collision):
    /// Fern generates past a path parameter sharing its wire name with a query
    /// parameter or a header, renaming the path parameter, and past any
    /// parameter sharing a name with a cookie, which it drops. A pair the
    /// importer does not rename is refused as before.
    #[test]
    fn parameters_fern_generates_past_in_different_locations_are_not_refused() {
        let source = std::fs::read_to_string(Path::new(env!("CARGO_MANIFEST_DIR")).join(
            "docs/fern-measurements/output-defects/612-parameter-location-collision/openapi.yml",
        ))
        .unwrap();
        assert_eq!(document_refusal(&source), None);
        // A path parameter declaring its own name is not renamed, so it collides.
        let declared = source.replacen(
            "        - name: shelf\n          in: path\n",
            "        - name: shelf\n          in: path\n          x-fern-parameter-name: shelf\n",
            1,
        );
        assert_ne!(declared, source, "the measurement's path parameter moved");
        let error = document_refusal(&declared).unwrap_or_default();
        assert!(
            error.contains(
                "request-property-camelcase-collision: GET /branches/{branch}/shelves/{shelf} parameters \"shelf\" and \"shelf\" in different locations"
            ),
            "{error}"
        );
        // A query parameter beside a header on one operation is not renamed.
        let query_header = source.replace("          in: cookie\n", "          in: header\n");
        let error = document_refusal(&query_header).unwrap_or_default();
        assert!(
            error
                .contains("GET /loans parameters \"patron\" and \"patron\" in different locations"),
            "{error}"
        );
        // A `Page-Size` header the client carries claims no request name, but
        // on one operation it is a request property `page_size` normalizes to.
        let page_size = "        - $ref: '#/components/parameters/PageSizeHeader'\n";
        let one_operation = source.replacen(page_size, "", 2);
        assert_eq!(one_operation.matches(page_size).count(), 1);
        let error = document_refusal(&one_operation).unwrap_or_default();
        assert!(
            error.contains("GET /loans parameters \"pageSize\" and \"page_size\" normalize to the same identifier"),
            "{error}"
        );
        // Names that only normalize alike are not renamed either.
        let normalized = source.replace(
            "        - name: shelf\n          in: query\n",
            "        - name: Shelf\n          in: query\n",
        );
        assert_ne!(
            normalized, source,
            "the measurement's query parameter moved"
        );
        assert!(document_refusal(&normalized).is_some());

        let parameter = |name: &str, location: &str| -> crate::openapi::Parameter {
            serde_json::from_value(serde_json::json!({"name": name, "in": location})).unwrap()
        };
        let pair = |a: (&str, &str, bool), b: (&str, &str, bool)| {
            generated_location_pair((&parameter(a.0, a.1), a.2), (&parameter(b.0, b.1), b.2))
        };
        assert!(pair(("shelf", "path", false), ("shelf", "query", false)));
        assert!(pair(("shelf", "header", false), ("shelf", "path", false)));
        assert!(pair(
            ("patron", "query", false),
            ("patron", "cookie", false)
        ));
        assert!(!pair(("shelf", "path", true), ("shelf", "query", false)));
        assert!(!pair(
            ("patron", "query", false),
            ("patron", "header", false)
        ));
        assert!(!pair(
            ("shelf_id", "path", false),
            ("shelfId", "query", false)
        ));
    }

    #[test]
    fn a_property_two_allof_parents_share_and_one_inherits_is_refused() {
        for (shape, location) in [
            ("probe.yml", "GET /hostnames response 200"),
            (
                "error-response-two-parents-probe.yml",
                "GET /hostnames response 4XX",
            ),
        ] {
            let error = shape_refusal(&format!("object-property-name-collision/{shape}"))
                .unwrap_or_default();
            assert!(
                error.contains(&format!(
                    "object-property-name-collision: {location} property \"errors\""
                )),
                "{shape}: {error}"
            );
        }
        // The inheriting parent adds a property of its own, or a second `$ref`,
        // beside its `$ref`.
        for (shape, element) in [
            (
                "wrapper-adds-property-probe.yml",
                "OligoCreate property \"folderId\"",
            ),
            (
                "two-reference-parent-probe.yml",
                "CourseOffering property \"offeringType\"",
            ),
        ] {
            let error = shape_refusal(&format!("object-property-name-collision/{shape}"))
                .unwrap_or_default();
            assert!(
                error.contains(&format!(
                    "object-property-name-collision: #/components/schemas/{element}"
                )),
                "{shape}: {error}"
            );
        }
        for control in [
            "two-direct-parents-control.yml",
            "second-parent-unrelated-control.yml",
            "single-parent-control.yml",
            "redeclared-non-nullable-base-control.yml",
            "inherited-required-control.yml",
            // Benchling's `OligoCreate` (#985): the inheriting parent only
            // requires a name beside its `$ref`.
            "required-only-wrapper-control.yml",
        ] {
            assert_eq!(
                shape_refusal(&format!("object-property-name-collision/{control}")),
                None,
                "{control}"
            );
        }
    }

    #[test]
    fn a_path_parameter_keeps_its_name_against_a_grandparents_body_property() {
        for shape in ["probe.yml", "path-reference-inline-body-probe.yml"] {
            let error = shape_refusal(&format!("request-property-name-collision/{shape}"))
                .unwrap_or_default();
            assert!(
                error.contains(
                    "request-property-name-collision: PATCH /requests/{id} body property \"id\""
                ),
                "{shape}: {error}"
            );
        }
        // A referenced body is sent whole, so its `id` claims no request name.
        assert_eq!(
            shape_refusal("request-property-name-collision/path-referenced-body-control.yml"),
            None
        );
    }

    #[test]
    fn a_multipart_property_sharing_a_query_or_header_name_is_refused() {
        for (shape, location) in [
            ("multipart-header-probe.yml", "header"),
            ("multipart-query-probe.yml", "query"),
        ] {
            let error = shape_refusal(&format!("request-property-name-collision/{shape}"))
                .unwrap_or_default();
            assert!(
                error.contains(&format!(
                    "request-property-name-collision: POST /sailings/{{sailingId}}/bookings \
                     multipart body property \"deck\" collides with the {location} parameter \"deck\""
                )),
                "{shape}: {error}"
            );
        }
        // A JSON body's colliding field takes a prefix instead.
        assert_eq!(
            shape_refusal("request-property-name-collision/json-body-header-control.yml"),
            None
        );
    }

    #[test]
    fn a_body_property_a_member_or_second_parent_redeclares_is_one_request_property() {
        for control in [
            "body-allof-member-redeclared-control.yml",
            "body-two-parents-shared-control.yml",
        ] {
            assert_eq!(
                shape_refusal(&format!("request-property-name-collision/{control}")),
                None,
                "{control}"
            );
        }
    }

    #[test]
    fn a_header_the_client_carries_claims_no_request_name() {
        let error = shape_refusal("request-property-name-collision/header-query-subset-probe.yml")
            .unwrap_or_default();
        assert!(
            error.contains("parameters \"X-Namespace\" and \"namespace\" in different locations"),
            "{error}"
        );
        assert_eq!(
            shape_refusal(
                "request-property-name-collision/header-query-every-operation-control.yml"
            ),
            None
        );
    }

    #[test]
    fn every_class_id_is_a_registered_names_class() {
        let registry = std::fs::read_to_string(
            Path::new(env!("CARGO_MANIFEST_DIR")).join("docs/fern-refusals/classes.tsv"),
        )
        .expect("read the refusal registry");
        let names: std::collections::HashSet<&str> = registry
            .lines()
            .skip(1)
            .filter_map(|row| {
                let mut fields = row.split('\t');
                let id = fields.next()?;
                (fields.next()? == "names").then_some(id)
            })
            .collect();
        for class in [
            Class::DiscriminantValueUnsuitable,
            Class::DuplicatePathParameter,
            Class::EnumNameUnsuitable,
            Class::EnumValueUnnameable,
            Class::GeneratedFileNameTooLong,
            Class::ObjectPropertyNameCollision,
            Class::RequestPropertyCamelcaseCollision,
            Class::RequestPropertyNameCollision,
            Class::SdkMethodCollision,
            Class::TypeNameCollision,
            Class::TypeNameNotLetterLed,
        ] {
            assert!(
                names.contains(class.id()),
                "{class:?} names {:?}, which is not a `names` row of classes.tsv",
                class.id()
            );
        }
    }

    #[test]
    fn a_declared_type_name_two_differing_schemas_resolve_to_is_refused() {
        let check = |components: &str| {
            let source: serde_json::Value = crate::yaml::from_str(&format!(
                "openapi: 3.0.3\ninfo: {{title: t, version: '1'}}\npaths: {{}}\n\
                 components:\n  schemas:\n{components}"
            ))
            .unwrap();
            let doc: OpenApi = serde_json::from_value(source.clone()).unwrap();
            source_type_names(&source, &doc, Path::new("api.yml"))
        };
        let widget = "    Widget: {x-fern-type-name: Gadget, type: object}\n";
        // Identical schemas under one name are one type, declared or keyed.
        check(&format!(
            "{widget}    Other: {{x-crozier-type-name: Gadget, type: object}}\n"
        ))
        .unwrap();
        check(&format!("{widget}    Gadget: {{type: object}}\n")).unwrap();
        // Two keys alone are the key-collision check's, not this one's.
        check("    A: {type: object}\n    B: {type: string}\n").unwrap();
        for second in [
            "    Other: {x-fern-type-name: Gadget, type: string}\n",
            "    Gadget: {type: string}\n",
            "    Gad~get: {x-fern-type-name: Gad/get, type: string}\n",
        ] {
            let first = if second.contains("Gad~get") {
                "    Widget: {x-fern-type-name: Gad get, type: object}\n"
            } else {
                widget
            };
            let error = check(&format!("{first}{second}")).unwrap_err().to_string();
            assert!(error.contains("type-name-collision"), "{error}");
            assert!(error.contains("\"Widget\""), "{error}");
        }
    }

    #[test]
    fn enum_name_refusals_respect_value_shapes_types_and_declared_names() {
        let schemas = indexmap::IndexMap::new();
        for (value, refused) in [
            ("10080", true),
            ("10001+", false),
            ("20000+", false),
            ("9999", false),
            ("007", false),
            ("1st", false),
            ("UNDEFINED", false),
            ("緊急", true),
            ("!!!", true),
            ("#0094FF", true),
            ("+1", true),
            ("_1", true),
            ("종합-00", true),
        ] {
            let schema: Schema = serde_json::from_value(serde_json::json!({
                "type": "string", "enum": [value]
            }))
            .unwrap();
            assert_eq!(
                check_schema(&schema, "Minutes", Path::new("api.yml"), &schemas).is_err(),
                refused,
                "{value}"
            );
        }
        let schema: Schema = serde_json::from_value(serde_json::json!({
            "type": "string", "enum": ["10080"],
            "x-crozier-enum": {"10080": {"name": "WEEK"}}
        }))
        .unwrap();
        check_schema(&schema, "Minutes", Path::new("api.yml"), &schemas).unwrap();
        let schema: Schema = serde_json::from_value(serde_json::json!({
            "type": "string", "enum": ["10080"],
            "x-crozier-enum": {"10080": {"name": "2fa"}}
        }))
        .unwrap();
        assert!(check_schema(&schema, "Minutes", Path::new("api.yml"), &schemas).is_err());
        for ty in ["integer", "number", "boolean"] {
            let schema: Schema = serde_json::from_value(serde_json::json!({
                "type": ty, "enum": ["10080"]
            }))
            .unwrap();
            check_schema(&schema, "NonStringEnum", Path::new("api.yml"), &schemas).unwrap();
        }
    }

    /// A `shelf[]` query parameter beside `shelf` normalizes to one name, as
    /// the certified pair's camelCase does, and is refused rather than written
    /// as a call passing `shelf` twice; two distinct names are not.
    #[test]
    fn a_bracketed_query_name_collides_with_its_bare_name() {
        let document = |second: &str| {
            format!(
                "openapi: 3.0.0\ninfo: {{title: t, version: '1'}}\npaths:\n  /loans:\n    get:\n      operationId: listLoans\n      parameters:\n        - {{name: shelf, in: query, schema: {{type: string}}}}\n        - {{name: '{second}', in: query, schema: {{type: array, items: {{type: string}}}}}}\n      responses: {{'204': {{description: OK}}}}\n"
            )
        };
        let error = document_refusal(&document("shelf[]")).unwrap_or_default();
        assert!(
            error.contains(
                "request-property-camelcase-collision: GET /loans parameters \"shelf\" and \"shelf[]\" normalize to the same identifier"
            ),
            "{error}"
        );
        assert_eq!(document_refusal(&document("shelves[]")), None);
    }

    /// Component schemas whose names differ only in their first letter's case
    /// are one type to the certified pair, which generates them.
    #[test]
    fn components_differing_in_first_letter_case_are_no_refusal() {
        let path = Path::new(env!("CARGO_MANIFEST_DIR")).join(
            "docs/fern-measurements/handed-off/document-acceptance/never-compared-type-name-collision/openapi.yml",
        );
        let doc = crate::openapi::load(&path).unwrap();
        let config = crate::config::GenerateConfig::new(
            path.clone(),
            "out".into(),
            Some("fern".into()),
            None,
            None,
            crate::settings::ExtraFields::default(),
            "Api",
        )
        .unwrap();
        let ir = crate::ir::build(&doc, &config);
        for strict in [false, true] {
            validate(&doc, &path, strict, &ir).unwrap();
            validate_ir(&ir, &doc, &path, strict).unwrap();
        }
        let modes: Vec<_> = ir
            .types
            .iter()
            .filter(|decl| decl.name() == "TransferMode")
            .collect();
        assert_eq!(modes.len(), 1);
        // Two objects, or an enum whose later declaration drops a value, are
        // no type-name refusal either: only an operation's example of the
        // earlier one fails, which the example checks refuse
        // (`document_refusals::examples` and the e2e controls).
        for components in [
            "{Thing: {type: object, properties: {id: {type: string}}}, thing: {type: object, properties: {name: {type: string}}}}",
            "{Mode: {type: string, enum: [A, B]}, mode: {type: string, enum: [A]}}",
        ] {
            let dir = tempfile::tempdir().unwrap();
            let path = dir.path().join("openapi.yml");
            std::fs::write(
                &path,
                format!("openapi: 3.0.3\ninfo: {{title: t, version: '1'}}\npaths: {{}}\ncomponents:\n  schemas: {components}\n"),
            )
            .unwrap();
            let doc = crate::openapi::load(&path).unwrap();
            let config = crate::config::GenerateConfig::new(
                path.clone(),
                "out".into(),
                Some("fern".into()),
                None,
                None,
                crate::settings::ExtraFields::default(),
                "Api",
            )
            .unwrap();
            for strict in [false, true] {
                validate_ir(&crate::ir::build(&doc, &config), &doc, &path, strict)
                    .unwrap_or_else(|error| panic!("{components}: {error}"));
            }
        }
    }

    /// A component its SDK group places in a tag's package is its own
    /// declaration there, not an enum colliding with a root schema; the same
    /// enum declared by a query parameter beside a root schema of its name
    /// still refuses (the class's `namespaced-query-enum-diff` evidence).
    #[test]
    fn a_group_placed_component_enum_is_no_collision() {
        let path = Path::new(env!("CARGO_MANIFEST_DIR")).join(
            "docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-type-name-collision/openapi.yml",
        );
        let doc = crate::openapi::load(&path).unwrap();
        let config = crate::config::GenerateConfig::new(
            path.clone(),
            "out".into(),
            Some("fern".into()),
            None,
            None,
            crate::settings::ExtraFields::default(),
            "Api",
        )
        .unwrap();
        let ir = crate::ir::build(&doc, &config);
        assert!(ir
            .tag_types
            .iter()
            .any(|tag| tag.module == "photos" && tag.decl.name() == "ProofStatus"));
        for strict in [false, true] {
            validate_ir(&ir, &doc, &path, strict).unwrap();
        }
        let control = Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/type-name-collision/evidence/namespaced-query-enum-diff.yml");
        let doc = crate::openapi::load(&control).unwrap();
        let config = crate::config::GenerateConfig::new(
            control.clone(),
            "out".into(),
            Some("fern".into()),
            None,
            None,
            crate::settings::ExtraFields::default(),
            "Api",
        )
        .unwrap();
        let error = validate_ir(&crate::ir::build(&doc, &config), &doc, &control, false)
            .unwrap_err()
            .to_string();
        assert!(error.contains("type-name-collision"), "{error}");
    }
}
