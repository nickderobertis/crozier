//! The rules of the departures where crozier sends a value as its schema and
//! declared serialization require, where the certified pair's request carries
//! it wrongly (the spike's `wire-serialization` rows of the golden request
//! validation), and where crozier parses a valid response the certified pair's
//! client rejects:
//!
//! - in the vendored runtime, each a region of one `core/` file: the certified
//!   file's hunks and the ones crozier ships in their place
//!   (`list-path-parameter-simple-style`, `root-field-model-wire-object`,
//!   `object-query-parameter-form-style`, `form-object-field-exploded`,
//!   `multipart-related-content-type`, `discriminated-union-v1-wire-keys`,
//!   `xml-model-response-field-names`);
//! - at a generated request's call site, each a line pair or a line only
//!   crozier writes (`boolean-header-wire-text`,
//!   `object-query-parameter-form-style`, `form-json-encoded-field`,
//!   `multipart-related-content-type`, `required-null-json-body`,
//!   `length-bounded-datetime-query-offset`, `date-array-query-serialization`).

use super::{Pair, Region};

/// One change of a runtime departure: the certified runtime's lines, and the
/// lines crozier ships in their place. Each block opens on the line before the
/// change, so an insertion is located by what it follows.
type Hunk = (&'static [&'static str], &'static [&'static str]);

/// `root-field-model-wire-object`, in `core/jsonable_encoder.py`.
const ROOT_FIELD_MODEL: &[Hunk] = &[(
    &[
        "            obj_dict = obj_dict[\"__root__\"]",
        "        if \"root\" in obj_dict:",
        "            obj_dict = obj_dict[\"root\"]",
        "        return jsonable_encoder(obj_dict, custom_encoder=encoder)",
    ],
    &[
        "            obj_dict = obj_dict[\"__root__\"]",
        "        return jsonable_encoder(obj_dict, custom_encoder=encoder)",
    ],
)];

/// `list-path-parameter-simple-style`, in `core/jsonable_encoder.py`.
const LIST_PATH_PARAMETER: &[Hunk] = &[
    (
        &[
            "        return \"true\" if obj else \"false\"",
            "    value = str(jsonable_encoder(obj))",
            "",
            "    for segment in unquote(value).split(\"/\"):",
        ],
        &[
            "        return \"true\" if obj else \"false\"",
            "    items = _simple_style_items(obj)",
            "    value = \",\".join(items) if items is not None else str(jsonable_encoder(obj))",
            "",
            "    for segment in unquote(value).split(\"/\"):",
        ],
    ),
    (
        &[
            "        return \"true\" if obj else \"false\"",
            "    value = str(jsonable_encoder(obj))",
            "    _reject_dot_segment(value)",
            "    return quote(value, safe=\"\")",
        ],
        &[
            "        return \"true\" if obj else \"false\"",
            "    items = _simple_style_items(obj)",
            "    if items is not None:",
            "        for item in items:",
            "            _reject_dot_segment(item)",
            "        return \",\".join(quote(item, safe=\"\") for item in items)",
            "    value = str(jsonable_encoder(obj))",
            "    _reject_dot_segment(value)",
            "    return quote(value, safe=\"\")",
            "",
            "",
            "def _simple_style_items(obj: Any) -> Optional[List[str]]:",
            "    \"\"\"A list path parameter's items as OpenAPI's default `simple` style writes",
            "    them, to be joined by commas (a boolean as `true`/`false`), or None where",
            "    `obj` is not a list.\"\"\"",
            "    if not isinstance(obj, (list, tuple, set, frozenset)):",
            "        return None",
            "    return [",
            "        (\"true\" if item else \"false\") if isinstance(item, bool) else str(item)",
            "        for item in jsonable_encoder(list(obj))",
            "    ]",
        ],
    ),
];

/// `object-path-parameter-simple-style`, in `core/jsonable_encoder.py`.
const OBJECT_PATH_PARAMETER: &[Hunk] = &[
    (
        &[
            "    return to_jsonable_with_fallback(obj, fallback_serializer)",
            "",
            "",
            "def encode_path_param(obj: Any) -> str:",
        ],
        &[
            "    return to_jsonable_with_fallback(obj, fallback_serializer)",
            "",
            "",
            "def _simple_style_pairs(obj: Any, explode: bool) -> Optional[str]:",
            "    \"\"\"An object path parameter as OpenAPI's `simple` style writes it: each",
            "    property's name and value joined by commas (`role,admin,level,5`), or, with",
            "    `explode`, each as `name=value` (`role=admin,level=5`), a property holding",
            "    None left out and a boolean as `true`/`false`; None where `obj` is no object",
            "    or holds no property, whose empty segment would leave the path's route.\"\"\"",
            "    if not isinstance(obj, (dict, pydantic.BaseModel)):",
            "        return None",
            "    encoded = jsonable_encoder(obj)",
            "    if not isinstance(encoded, dict):",
            "        return None",
            "    pairs = [",
            "        (str(name), (\"true\" if value else \"false\") if isinstance(value, bool) else str(value))",
            "        for name, value in encoded.items()",
            "        if value is not None",
            "    ]",
            "    if not pairs:",
            "        return None",
            "    return \",\".join(f\"{name}={value}\" if explode else f\"{name},{value}\" for name, value in pairs)",
            "",
            "",
            "def encode_path_param(obj: Any, explode: bool = False) -> str:",
        ],
    ),
    (
        &["    \"\"\"", "    if isinstance(obj, bool):"],
        &[
            "    \"\"\"",
            "    pairs = _simple_style_pairs(obj, explode)",
            "    if pairs is not None:",
            "        return pairs",
            "    if isinstance(obj, bool):",
        ],
    ),
];

/// `object-query-parameter-form-style`, in `core/query_encoder.py`.
const FORM_OBJECT_QUERY: &[Hunk] = &[
    (
        &["import pydantic"],
        &[
            "import pydantic",
            "",
            "from .jsonable_encoder import jsonable_encoder",
        ],
    ),
    (
        &["    return encoded_query"],
        &[
            "    return encoded_query",
            "",
            "",
            "def form_object_query(key: str, value: Any, explode: bool = True) -> Dict[str, Any]:",
            "    \"\"\"The query entries of an object parameter in the `form` style, which a",
            "    query parameter takes unless it declares another: with `explode`, each",
            "    property is its own parameter (`latitude=1.1&longitude=2.2`); without, one",
            "    parameter holds each property's name and value, joined by commas",
            "    (`filter=name,ada,age,36`). The parameter's own `key` is cleared, so these",
            "    entries replace it; a value that is not an object leaves it as it is.\"\"\"",
            "    encoded = jsonable_encoder(value)",
            "    if not isinstance(encoded, dict):",
            "        return {}",
            "    properties = {name: item for name, item in encoded.items() if item is not None}",
            "    if explode:",
            "        return {key: None, **properties}",
            "    return {key: \",\".join(f\"{name},{_form_text(item)}\" for name, item in properties.items())}",
            "",
            "",
            "def _form_text(value: Any) -> str:",
            "    \"\"\"A property value's text in a joined `form` parameter.\"\"\"",
            "    if isinstance(value, bool):",
            "        return \"true\" if value else \"false\"",
            "    return str(value)",
        ],
    ),
];

/// `form-object-field-exploded`, in `core/http_client.py`.
const FORM_OBJECT_FIELD: &[Hunk] = &[
    (
        &["import email.utils"],
        &["import email.utils", "import json"],
    ),
    (
        &[
            "        return remove_none_from_dict(data)",
            "    return data",
        ],
        &[
            "        return remove_none_from_dict(data)",
            "    if data is not None and isinstance(data, typing.Mapping):",
            "        return _explode_form_objects(data)",
            "    return data",
            "",
            "",
            "def _explode_form_objects(data: typing.Mapping[str, typing.Any]) -> typing.Dict[str, typing.Any]:",
            "    \"\"\"An `application/x-www-form-urlencoded` body's fields in OpenAPI's default",
            "    `form` style: an object field's properties are fields of their own, and a",
            "    property holding an object or a list, which that style leaves undefined, is",
            "    its JSON text.\"\"\"",
            "    fields: typing.Dict[str, typing.Any] = {}",
            "    for key, value in data.items():",
            "        if isinstance(value, typing.Mapping):",
            "            for name, item in value.items():",
            "                if item is not None:",
            "                    fields[name] = json.dumps(item) if isinstance(item, (typing.Mapping, list)) else item",
            "        else:",
            "            fields[key] = value",
            "    return fields",
        ],
    ),
];

/// The statement each of the HTTP client's four request paths ends its headers
/// with, which `multipart-related-content-type` follows.
const CONTENT_TYPE_DROP: [&str; 2] = [
    "            _request_headers, json_body=json_body, data_body=data_body, optional_body=optional_body",
    "        )",
];

/// That statement and the line `multipart-related-content-type` adds after it.
const MULTIPART_RELATED_CALL: [&str; 3] = [
    CONTENT_TYPE_DROP[0],
    CONTENT_TYPE_DROP[1],
    "        content, data_body, request_files = _multipart_related(_request_headers, content, data_body, request_files)",
];

/// `multipart-related-content-type`, in `core/http_client.py`: the helper, then
/// its call in the sync and async `request` and `stream`.
const MULTIPART_RELATED: &[Hunk] = &[
    (
        &["    return json_body, data_body"],
        &[
            "    return json_body, data_body",
            "",
            "",
            "def _multipart_related(",
            "    headers: typing.Dict[str, typing.Any],",
            "    content: typing.Any,",
            "    data: typing.Optional[typing.Any],",
            "    files: typing.Optional[RequestFiles],",
            ") -> typing.Tuple[typing.Any, typing.Optional[typing.Any], typing.Optional[RequestFiles]]:",
            "    \"\"\"Encode a multipart body whose `Content-Type` header names `multipart/related`",
            "    as that type: its parts as httpx writes them, under the declared media type",
            "    with the boundary they are separated by, set on `headers`.\"\"\"",
            "    content_type_key = next((key for key in headers if key.lower() == \"content-type\"), None)",
            "    if content_type_key is None or not str(headers[content_type_key]).startswith(\"multipart/related\") or not files:",
            "        return content, data, files",
            "    encoded = httpx.Request(\"POST\", \"http://multipart.invalid\", data=data or None, files=files)",
            "    boundary = encoded.headers[\"content-type\"].split(\"boundary=\", 1)[1]",
            "    headers[content_type_key] = f\"multipart/related; boundary={boundary}\"",
            "    return encoded.read(), None, None",
        ],
    ),
    (&CONTENT_TYPE_DROP, &MULTIPART_RELATED_CALL),
    (&CONTENT_TYPE_DROP, &MULTIPART_RELATED_CALL),
    (&CONTENT_TYPE_DROP, &MULTIPART_RELATED_CALL),
    (&CONTENT_TYPE_DROP, &MULTIPART_RELATED_CALL),
];

/// `discriminated-union-v1-wire-keys`, in `core/pydantic_utilities.py`: the
/// helper before `parse_obj_as`, then its guard on the model and the non-model
/// dealiasing.
const V1_DISCRIMINATED_UNION: &[Hunk] = &[
    (
        &["    return {key: value for key, value in data.items() if key not in colliding}"],
        &[
            "    return {key: value for key, value in data.items() if key not in colliding}",
            "",
            "",
            "def _has_discriminated_union(type_: Any, _seen: Optional[Set[Any]] = None) -> bool:",
            "    \"\"\"Whether `type_` holds a discriminated union, directly or through a field of",
            "    a model it holds: Pydantic v1 finds a union's discriminator under its wire",
            "    alias only, so such input is validated as received rather than dealiased.\"\"\"",
            "    seen: Set[Any] = set() if _seen is None else _seen",
            "    if inspect.isclass(type_) and issubclass(type_, pydantic.BaseModel):",
            "        if type_ in seen:",
            "            return False",
            "        seen.add(type_)",
            "        return any(",
            "            _has_discriminated_union(field.outer_type_, seen) for field in getattr(type_, \"__fields__\", {}).values()",
            "        )",
            "    args = typing_extensions.get_args(type_)",
            "    if typing_extensions.get_origin(type_) is typing_extensions.Annotated:",
            "        if any(isinstance(meta, _FieldInfo) and getattr(meta, \"discriminator\", None) for meta in args[1:]):",
            "            return True",
            "        return _has_discriminated_union(args[0], seen)",
            "    return any(_has_discriminated_union(arg, seen) for arg in args)",
        ],
    ),
    (
        &[
            "            object_",
            "            if has_pydantic_aliases",
            "            else convert_and_respect_annotation_metadata(object_=object_, annotation=type_, direction=\"read\")",
        ],
        &[
            "            object_",
            "            if has_pydantic_aliases or (not IS_PYDANTIC_V2 and _has_discriminated_union(type_))",
            "            else convert_and_respect_annotation_metadata(object_=object_, annotation=type_, direction=\"read\")",
        ],
    ),
    (
        &[
            "    else:",
            "        dealiased_object = convert_and_respect_annotation_metadata(object_=object_, annotation=type_, direction=\"read\")",
        ],
        &[
            "    else:",
            "        dealiased_object = (",
            "            object_",
            "            if not IS_PYDANTIC_V2 and _has_discriminated_union(type_)",
            "            else convert_and_respect_annotation_metadata(object_=object_, annotation=type_, direction=\"read\")",
            "        )",
        ],
    ),
];

/// `xml-model-response-field-names`, in `core/pydantic_utilities.py`: the
/// dealiasing of a model whose own `__init__` takes Python field names, located
/// by the dispatch it precedes (the line before it is the non-model dealiasing,
/// which `discriminated-union-v1-wire-keys` changes).
const XML_MODEL_FIELD_NAMES: &[Hunk] = &[(
    &["    if IS_PYDANTIC_V2:"],
    &[
        "    if (",
        "        inspect.isclass(type_)",
        "        and issubclass(type_, pydantic.BaseModel)",
        "        and type_.__init__ is not pydantic.BaseModel.__init__",
        "    ):",
        "        dealiased_object = convert_and_respect_annotation_metadata(object_=object_, annotation=type_, direction=\"read\")",
        "    if IS_PYDANTIC_V2:",
    ],
)];

/// Whether `rel` is the runtime's `core/<file>`.
fn is_core_file(rel: &str, file: &str) -> bool {
    rel.strip_suffix(file)
        .is_some_and(|dir| dir == "core/" || dir.ends_with("/core/"))
}

/// The first index at or after `from` where `block` stands in `lines`.
fn find_block(lines: &[&str], block: &[&str], from: usize) -> Option<usize> {
    (from..=lines.len().checked_sub(block.len())?).find(|&start| lines[start..].starts_with(block))
}

/// The region of `core/<file>` a runtime departure accounts for: from its first
/// hunk to its last, each found in order in crozier's lines, where everything
/// before the first is Fern's and Fern's lines over the region are crozier's
/// with exactly those hunks reverted to the certified runtime's. A file holding
/// other departures' changes after this one's region is left to them.
fn runtime_region(pair: &Pair<'_>, file: &str, hunks: &[Hunk]) -> Option<Region> {
    if !is_core_file(pair.rel, file) {
        return None;
    }
    let mut cursor = 0;
    let mut found = Vec::with_capacity(hunks.len());
    for (_, shipped) in hunks {
        let start = find_block(pair.crozier, shipped, cursor)?;
        found.push(start);
        cursor = start + shipped.len();
    }
    let first = *found.first()?;
    if pair.fern.get(..first) != Some(&pair.crozier[..first]) {
        return None;
    }
    let mut reverted: Vec<&str> = Vec::new();
    let mut at = first;
    for ((certified, shipped), start) in hunks.iter().zip(found) {
        reverted.extend_from_slice(&pair.crozier[at..start]);
        reverted.extend_from_slice(certified);
        at = start + shipped.len();
    }
    let fern = first..first + reverted.len();
    (pair.fern.get(fern.clone()) == Some(reverted.as_slice())).then_some(Region {
        fern,
        crozier: first..at,
    })
}

/// `root-field-model-wire-object`'s runtime region.
pub(super) fn root_field_model_wire_object(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    Ok(runtime_region(
        pair,
        "jsonable_encoder.py",
        ROOT_FIELD_MODEL,
    ))
}

/// `list-path-parameter-simple-style`'s runtime region.
pub(super) fn list_path_parameter_simple_style(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    Ok(runtime_region(
        pair,
        "jsonable_encoder.py",
        LIST_PATH_PARAMETER,
    ))
}

/// `object-path-parameter-simple-style`'s runtime region.
pub(super) fn object_path_parameter_simple_style(
    pair: &Pair<'_>,
) -> Result<Option<Region>, String> {
    Ok(runtime_region(
        pair,
        "jsonable_encoder.py",
        OBJECT_PATH_PARAMETER,
    ))
}

/// `object-query-parameter-form-style`'s runtime region.
pub(super) fn object_query_parameter_form_style(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    Ok(runtime_region(pair, "query_encoder.py", FORM_OBJECT_QUERY))
}

/// `form-object-field-exploded`'s runtime region.
pub(super) fn form_object_field_exploded(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    Ok(runtime_region(pair, "http_client.py", FORM_OBJECT_FIELD))
}

/// `multipart-related-content-type`'s runtime region.
pub(super) fn multipart_related_runtime(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    Ok(runtime_region(pair, "http_client.py", MULTIPART_RELATED))
}

/// `discriminated-union-v1-wire-keys`'s runtime region.
pub(super) fn discriminated_union_v1_wire_keys(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    Ok(runtime_region(
        pair,
        "pydantic_utilities.py",
        V1_DISCRIMINATED_UNION,
    ))
}

/// `xml-model-response-field-names`'s runtime region.
pub(super) fn xml_model_response_field_names(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    Ok(runtime_region(
        pair,
        "pydantic_utilities.py",
        XML_MODEL_FIELD_NAMES,
    ))
}

/// Whether `rel` is a generated client module making requests.
fn is_raw_client(rel: &str) -> bool {
    rel == "raw_client.py" || rel.ends_with("/raw_client.py")
}

/// Whether `text` is a Python identifier, `self._`-prefixed or not.
fn is_python_name(text: &str) -> bool {
    let name = text.strip_prefix("self._").unwrap_or(text);
    name.chars()
        .next()
        .is_some_and(|c| c.is_ascii_alphabetic() || c == '_')
        && name.chars().all(|c| c.is_ascii_alphanumeric() || c == '_')
}

/// `boolean-header-wire-text`: crozier's header line is Fern's with each
/// `str(<name>)` lowered, `str(<name>).lower()`, in a client wrapper or a raw
/// client.
pub(super) fn boolean_header_wire_text(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    if !(super::is_client_wrapper(pair.rel) || is_raw_client(pair.rel))
        || !crozier.contains(").lower()")
        || crozier.replace(").lower()", ")") != fern
    {
        return false;
    }
    // Every segment but the last ends where a `).lower()` begins.
    let segments: Vec<&str> = crozier.split(").lower()").collect();
    segments[..segments.len() - 1].iter().all(|before| {
        before
            .rsplit_once("str(")
            .is_some_and(|(_, name)| is_python_name(name))
    })
}

/// `boolean-header-wire-text` where ruff wraps crozier's longer header entry
/// over three lines (`"<header>": str(<name>).lower()`, `if <name> is not
/// None`, `else None,`): the region pairs them with Fern's one line, the n-th
/// such line of Fern's file for the n-th of crozier's, counting the lines
/// already reverted to Fern's.
pub(super) fn boolean_header_wrapped(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !is_raw_client(pair.rel) {
        return Ok(None);
    }
    for start in 0..pair.crozier.len().saturating_sub(2) {
        let [head, guard, otherwise] = [0, 1, 2].map(|offset| pair.crozier[start + offset]);
        let Some(entry) = head.strip_suffix(").lower()") else {
            continue;
        };
        let indent = &head[..head.len() - head.trim_start().len()];
        let Some((_, name)) = entry.rsplit_once("str(") else {
            continue;
        };
        if !is_python_name(name)
            || guard != format!("{indent}if {name} is not None")
            || otherwise != format!("{indent}else None,")
        {
            continue;
        }
        let fern_line = format!("{entry}) if {name} is not None else None,");
        let reverted = pair.crozier[..start]
            .iter()
            .filter(|line| **line == fern_line)
            .count();
        let Some(index) = pair
            .fern
            .iter()
            .enumerate()
            .filter(|(_, line)| **line == fern_line)
            .map(|(index, _)| index)
            .nth(reverted)
        else {
            continue;
        };
        return Ok(Some(Region {
            fern: index..index + 1,
            crozier: start..start + 3,
        }));
    }
    Ok(None)
}

/// Whether `source` declares a query parameter named `wire` whose date-time
/// schema sets a `minLength` only a UTC instant's offset spelling meets.
fn length_bounded_datetime_query(source: &crate::openapi::OpenApi, wire: &str) -> bool {
    super::source_operations(source).any(|(_, parameters)| {
        parameters.iter().any(|parameter| {
            parameter.name == wire
                && super::is_query(parameter)
                && parameter.schema.as_ref().is_some_and(|schema| {
                    let schema = schema
                        .reference
                        .as_deref()
                        .and_then(|reference| reference.rsplit('/').next())
                        .and_then(|name| source.components.schemas.get(name))
                        .unwrap_or(schema);
                    schema.format.as_deref() == Some("date-time")
                        && schema
                            .min_length
                            .is_some_and(crate::emit::utc_offset_spelling_required)
                })
        })
    })
}

/// The wire name and argument of a `params` entry's head that crozier writes
/// with the offset spelling: `"<wire>": serialize_datetime(<name>)` once
/// [`crate::emit::UTC_OFFSET_SPELLING`] is taken off its end.
fn offset_spelled_entry(head: &str) -> Option<(&str, &str)> {
    let (wire, name) = head
        .trim_start()
        .strip_prefix('"')?
        .split_once("\": serialize_datetime(")?;
    let name = name
        .strip_suffix(crate::emit::UTC_OFFSET_SPELLING)?
        .strip_suffix(')')?;
    (!wire.contains('"') && is_python_name(name)).then_some((wire, name))
}

/// `length-bounded-datetime-query-offset`: crozier's `params` entry is Fern's
/// with the offset spelling after its `serialize_datetime(<name>)`, in a raw
/// client, for a query parameter the document bounds so.
pub(super) fn length_bounded_datetime_query_offset(
    pair: &Pair<'_>,
    fern: &str,
    crozier: &str,
) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    if !is_raw_client(pair.rel) {
        return false;
    }
    // The entry alone, or with its `if <name> is not None else None` on the line.
    let (head, tail) = match crozier.split_once(" if ") {
        Some((head, tail)) => (head, format!(" if {tail}")),
        None => match crozier.strip_suffix(',') {
            Some(head) => (head, ",".to_owned()),
            None => (crozier, String::new()),
        },
    };
    offset_spelled_entry(head).is_some_and(|(wire, name)| {
        let indent = &crozier[..crozier.len() - crozier.trim_start().len()];
        fern == format!("{indent}\"{wire}\": serialize_datetime({name}){tail}")
            && length_bounded_datetime_query(source, wire)
    })
}

/// The lines of the `params` entry opening at `start`, through the first one
/// a comma ends, and their text with all whitespace dropped.
fn params_entry(lines: &[&str], start: usize) -> Option<(usize, String)> {
    let length = lines[start..].iter().position(|line| line.ends_with(','))? + 1;
    let text = lines[start..start + length]
        .iter()
        .flat_map(|line| line.chars())
        .filter(|c| !c.is_whitespace())
        .collect();
    Some((length, text))
}

/// `length-bounded-datetime-query-offset` where ruff wraps crozier's longer
/// entry over more lines than Fern's: the region pairs the n-th entry of a
/// bounded parameter in crozier's file with the n-th in Fern's, where the two
/// differ only by the offset spelling and how they are wrapped.
pub(super) fn length_bounded_datetime_query_wrapped(
    pair: &Pair<'_>,
) -> Result<Option<Region>, String> {
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    if !is_raw_client(pair.rel) {
        return Ok(None);
    }
    let offset: String = crate::emit::UTC_OFFSET_SPELLING
        .chars()
        .filter(|c| !c.is_whitespace())
        .collect();
    for start in 0..pair.crozier.len() {
        let opening = pair.crozier[start];
        let Some((wire, _)) = opening
            .trim_start()
            .strip_prefix('"')
            .and_then(|rest| rest.split_once("\": serialize_datetime("))
        else {
            continue;
        };
        let opens = |line: &str| {
            line.split_once("serialize_datetime(")
                .zip(opening.split_once("serialize_datetime("))
                .is_some_and(|((head, _), (expected, _))| head == expected)
        };
        if wire.contains('"') || !length_bounded_datetime_query(source, wire) {
            continue;
        }
        let nth = pair.crozier[..start]
            .iter()
            .filter(|line| opens(line))
            .count();
        let Some(index) = pair
            .fern
            .iter()
            .enumerate()
            .filter(|(_, line)| opens(line))
            .map(|(index, _)| index)
            .nth(nth)
        else {
            continue;
        };
        let (Some((length, text)), Some((fern_length, fern_text))) = (
            params_entry(pair.crozier, start),
            params_entry(pair.fern, index),
        ) else {
            continue;
        };
        if length != fern_length && text.replacen(&offset, "", 1) == fern_text && text != fern_text
        {
            return Ok(Some(Region {
                fern: index..index + fern_length,
                crozier: start..start + length,
            }));
        }
    }
    Ok(None)
}

/// The scalar serializer the certified pair applies to the whole of the query
/// array `wire`, whose items `source` declares dates or date-times: `str` or
/// `serialize_datetime`. An array joined into one value (`explode: false`) is not
/// one of them.
fn date_array_query_serializer(
    source: &crate::openapi::OpenApi,
    wire: &str,
) -> Option<&'static str> {
    let resolved = |schema: &'_ crate::openapi::Schema| {
        let target = schema
            .reference
            .as_deref()
            .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
            .and_then(|name| source.components.schemas.get(name));
        target.unwrap_or(schema).clone()
    };
    super::source_operations(source).find_map(|(_, parameters)| {
        parameters.iter().find_map(|parameter| {
            if parameter.name != wire
                || !super::is_query(parameter)
                || parameter.explode == Some(false)
            {
                return None;
            }
            let items = resolved(parameter.schema.as_ref()?).items?;
            match resolved(&items).format.as_deref()? {
                "date" => Some("str"),
                "date-time" => Some("serialize_datetime"),
                _ => None,
            }
        })
    })
}

/// The indent, wire name and argument of a `params` entry passing its argument
/// as it is: `"<wire>": <name>,`.
fn plain_entry(line: &str) -> Option<(&str, &str, &str)> {
    let entry = line.trim_start();
    let indent = &line[..line.len() - entry.len()];
    let (wire, name) = entry
        .strip_prefix('"')?
        .strip_suffix(',')?
        .split_once("\": ")?;
    (!wire.contains('"') && is_python_name(name)).then_some((indent, wire, name))
}

/// `date-array-query-serialization`: crozier's `params` entry passes a date or
/// date-time array as it is, where Fern's applies the item's serializer to the
/// whole argument, guarded as an optional one whether or not it is.
pub(super) fn date_array_query_serialization(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    is_raw_client(pair.rel)
        && plain_entry(crozier).is_some_and(|(indent, wire, name)| {
            date_array_query_serializer(source, wire).is_some_and(|call| {
                fern == format!(
                    "{indent}\"{wire}\": {call}({name}) if {name} is not None else None,"
                )
            })
        })
}

/// `date-array-query-serialization` where one line cannot pair with one: Fern's
/// entry wrapped over three lines, the n-th such entry for the n-th of crozier's,
/// and the import of `serialize_datetime` only those entries use.
pub(super) fn date_array_query_serialization_region(
    pair: &Pair<'_>,
) -> Result<Option<Region>, String> {
    const IMPORT: &str = "import serialize_datetime";
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    if !is_raw_client(pair.rel) {
        return Ok(None);
    }
    let wrapped = |lines: &[&str], start: usize, entry: &[String; 3]| {
        lines
            .get(start..start + 3)
            .is_some_and(|found| found.iter().zip(entry).all(|(line, own)| line == own))
    };
    let mut departs = false;
    for (start, line) in pair.crozier.iter().enumerate() {
        let Some((indent, wire, name)) = plain_entry(line) else {
            continue;
        };
        let Some(call) = date_array_query_serializer(source, wire) else {
            continue;
        };
        departs |= call == "serialize_datetime";
        let entry = [
            format!("{indent}\"{wire}\": {call}({name})"),
            format!("{indent}if {name} is not None"),
            format!("{indent}else None,"),
        ];
        let reverted = (0..start)
            .filter(|index| wrapped(pair.crozier, *index, &entry))
            .count();
        let found = (0..pair.fern.len())
            .filter(|index| wrapped(pair.fern, *index, &entry))
            .nth(reverted);
        if let Some(index) = found {
            return Ok(Some(Region {
                fern: index..index + 3,
                crozier: start..start + 1,
            }));
        }
    }
    // The import Fern writes for these entries alone, after the same line.
    if !departs
        || pair
            .crozier
            .iter()
            .any(|line| line.contains("serialize_datetime"))
    {
        return Ok(None);
    }
    let import = pair
        .fern
        .iter()
        .position(|line| line.starts_with("from ") && line.ends_with(IMPORT));
    Ok(import.filter(|index| *index > 0).and_then(|index| {
        let before = pair.fern[index - 1];
        let after = pair.crozier.iter().position(|line| *line == before)? + 1;
        Some(Region {
            fern: index..index + 1,
            crozier: after..after,
        })
    }))
}

/// A `params` entry crozier adds for an object query parameter in the `form`
/// style: `**form_object_query("<wire>", <name>)`, with `explode=False` where
/// the parameter declares it.
fn form_object_query_entry(line: &str) -> bool {
    let Some(arguments) = line
        .trim_start()
        .strip_prefix("**form_object_query(\"")
        .and_then(|rest| rest.strip_suffix("),"))
    else {
        return false;
    };
    let arguments = arguments
        .strip_suffix(", explode=False")
        .unwrap_or(arguments);
    arguments
        .rsplit_once("\", ")
        .is_some_and(|(wire, name)| !wire.contains('"') && is_python_name(name))
}

/// `object-query-parameter-form-style`'s lines only crozier writes in a raw
/// client: each `**form_object_query(...)` entry, and the import of the helper
/// where the file holds one.
pub(super) fn object_query_parameter_form_style_line(pair: &Pair<'_>, crozier: &str) -> bool {
    is_raw_client(pair.rel)
        && (form_object_query_entry(crozier)
            || crozier
                .strip_prefix("from ")
                .and_then(|rest| rest.strip_suffix("core.query_encoder import form_object_query"))
                .is_some_and(|dots| !dots.is_empty() && dots.chars().all(|c| c == '.'))
                && pair
                    .crozier
                    .iter()
                    .any(|line| form_object_query_entry(line)))
}

/// The JSON text crozier writes for a urlencoded field, `<module>.dumps(
/// jsonable_encoder(<name>))`, guarded by `if <name> is not OMIT else OMIT`
/// for an optional one, as the name it encodes.
fn form_json_value(value: &str) -> Option<&str> {
    let (encoded, guard) = match value.split_once(" if ") {
        Some((encoded, guard)) => (encoded, Some(guard)),
        None => (value, None),
    };
    let name = [
        "json.dumps(jsonable_encoder(",
        "_json.dumps(jsonable_encoder(",
    ]
    .iter()
    .find_map(|opener| encoded.strip_prefix(opener))?
    .strip_suffix("))")?;
    (is_python_name(name)
        && guard.is_none_or(|guard| guard == format!("{name} is not OMIT else OMIT")))
    .then_some(name)
}

/// The `data={...}` blocks of a request call, each from its opening line to
/// its closing `},`.
fn data_blocks(lines: &[&str]) -> Vec<std::ops::Range<usize>> {
    let mut blocks = Vec::new();
    let mut open = None;
    for (index, line) in lines.iter().enumerate() {
        match (*line, open) {
            ("            data={", None) => open = Some(index),
            ("            },", Some(start)) => {
                blocks.push(start..index + 1);
                open = None;
            }
            _ => {}
        }
    }
    blocks
}

/// The entries of a `data={...}` block's body, each as its key and its value
/// text, a value wrapped over lines joined back into one.
fn data_entries(body: &[&str]) -> Option<Vec<(String, String)>> {
    let mut entries: Vec<(String, String)> = Vec::new();
    for line in body {
        if let Some(entry) = line.strip_prefix("                \"") {
            let (key, value) = entry.split_once("\": ")?;
            entries.push((key.to_string(), value.to_string()));
        } else {
            let continuation = line.strip_prefix("                ")?;
            let value = &mut entries.last_mut()?.1;
            value.push(' ');
            value.push_str(continuation.trim_start());
        }
    }
    // A value ruff wrapped reads as written on one line: no space inside its
    // brackets, nor a trailing comma before a closing one.
    entries
        .into_iter()
        .map(|(key, value)| {
            let value = value
                .replace("( ", "(")
                .replace(", )", ")")
                .replace(" )", ")");
            Some((key, value.strip_suffix(',')?.to_string()))
        })
        .collect()
}

/// Whether Fern's form value `fern` passes the argument `name` as it is, or
/// through the annotation converter (an object field whose type carries
/// aliases).
fn passes_argument(fern: &str, name: &str) -> bool {
    fern == name
        || fern
            .strip_prefix("convert_and_respect_annotation_metadata(")
            .and_then(|rest| rest.strip_prefix(&format!("object_={name}, annotation=")))
            .and_then(|rest| rest.strip_suffix(", direction=\"write\")"))
            .is_some_and(|annotation| !annotation.contains("object_="))
}

/// The `application/x-www-form-urlencoded` body properties of the source
/// document whose `encoding` declares a JSON content type, by wire name; `None`
/// where the comparison has no source document.
fn urlencoded_json_fields(pair: &Pair<'_>) -> Option<std::collections::BTreeSet<String>> {
    let source = pair.context.source_document.as_ref()?;
    Some(
        source
            .paths
            .values()
            .flat_map(|item| item.operations())
            .filter_map(|(_, operation)| operation.request_body.as_ref())
            .filter_map(|body| body.content.get("application/x-www-form-urlencoded"))
            .flat_map(|media| media.encoding.iter())
            .filter(|(_, encoding)| {
                encoding
                    .content_type
                    .as_deref()
                    .is_some_and(crate::ir::is_json_like_media_type)
            })
            .map(|(name, _)| name.clone())
            .collect(),
    )
}

/// Whether the request call's `headers` following the block ending before
/// `end` declare the urlencoded content type: the block is a urlencoded body's,
/// not a multipart one's.
fn urlencoded_after(lines: &[&str], end: usize) -> bool {
    lines.get(end..end + 2)
        == Some(
            &[
                "            headers={",
                "                \"content-type\": \"application/x-www-form-urlencoded\",",
            ][..],
        )
}

/// `form-json-encoded-field`: a request call's `data={...}` block, paired with
/// Fern's by its place among the file's blocks, whose entries are Fern's except
/// that one or more passes its argument as JSON text
/// (`"messages": json.dumps(jsonable_encoder(messages))`) where Fern passes it
/// as it is or through the annotation converter.
pub(super) fn form_json_encoded_field(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !is_raw_client(pair.rel) {
        return Ok(None);
    }
    let Some(declared) = urlencoded_json_fields(pair) else {
        return Ok(None);
    };
    if let Some(region) = unused_annotation_import(pair) {
        return Ok(Some(region));
    }
    let (fern_blocks, crozier_blocks) = (data_blocks(pair.fern), data_blocks(pair.crozier));
    if fern_blocks.len() != crozier_blocks.len() {
        return Ok(None);
    }
    for (fern, crozier) in fern_blocks.into_iter().zip(crozier_blocks) {
        let (fern_lines, crozier_lines) =
            (&pair.fern[fern.clone()], &pair.crozier[crozier.clone()]);
        if fern_lines == crozier_lines {
            continue;
        }
        if !urlencoded_after(pair.crozier, crozier.end) {
            continue;
        }
        let inner = |lines: &[&str]| data_entries(&lines[1..lines.len() - 1]);
        let (Some(fern_entries), Some(crozier_entries)) = (inner(fern_lines), inner(crozier_lines))
        else {
            continue;
        };
        let holds = fern_entries.len() == crozier_entries.len()
            && fern_entries.iter().zip(&crozier_entries).all(
                |((fern_key, fern_value), (key, value))| {
                    fern_key == key
                        && (fern_value == value
                            || declared.contains(key.as_str())
                                && form_json_value(value)
                                    .is_some_and(|name| passes_argument(fern_value, name)))
                },
            );
        if holds {
            return Ok(Some(Region { fern, crozier }));
        }
    }
    Ok(None)
}

/// `form-json-encoded-field`'s import of the annotation converter that Fern
/// writes and crozier, its one use now JSON text, no longer needs: Fern's
/// `from <dots>core.serialization import convert_and_respect_annotation_metadata`
/// line, paired with no line of crozier's at the place its neighbours meet.
/// Tried before the `data` blocks revert, while crozier's file still encodes a
/// form field as JSON text and names the converter nowhere.
fn unused_annotation_import(pair: &Pair<'_>) -> Option<Region> {
    const CONVERTER: &str = "convert_and_respect_annotation_metadata";
    if !encodes_form_json(pair) || pair.crozier.iter().any(|line| line.contains(CONVERTER)) {
        return None;
    }
    let index = pair.fern.iter().position(|line| {
        line.strip_prefix("from ")
            .and_then(|rest| rest.strip_suffix(&format!("core.serialization import {CONVERTER}")))
            .is_some_and(|dots| !dots.is_empty() && dots.chars().all(|c| c == '.'))
    })?;
    let (before, after) = (
        pair.fern.get(index.checked_sub(1)?)?,
        pair.fern.get(index + 1)?,
    );
    let at = (1..pair.crozier.len())
        .find(|&at| pair.crozier[at] == *after && pair.crozier[at - 1] == *before)?;
    Some(Region {
        fern: index..index + 1,
        crozier: at..at,
    })
}

/// The names a `from <dots>core.jsonable_encoder import <names>` line imports.
fn jsonable_encoder_import(line: &str) -> Option<Vec<&str>> {
    let (dots, names) = line
        .strip_prefix("from ")?
        .split_once("core.jsonable_encoder import ")?;
    (!dots.is_empty() && dots.chars().all(|c| c == '.')).then(|| names.split(", ").collect())
}

/// Whether one of crozier's lines in the file encodes a form field as JSON text.
fn encodes_form_json(pair: &Pair<'_>) -> bool {
    pair.crozier.iter().any(|line| {
        line.trim_start()
            .strip_prefix('"')
            .and_then(|rest| rest.split_once("\": "))
            .is_some_and(|(_, value)| {
                value.starts_with("json.dumps(jsonable_encoder(")
                    || value.starts_with("_json.dumps(jsonable_encoder(")
            })
    })
}

/// `form-json-encoded-field`'s import of `jsonable_encoder` beside a name Fern
/// already imports from the module: crozier's line is Fern's with it added.
pub(super) fn form_json_encoded_field_import_line(
    pair: &Pair<'_>,
    fern: &str,
    crozier: &str,
) -> bool {
    let (Some(fern_names), Some(crozier_names)) = (
        jsonable_encoder_import(fern),
        jsonable_encoder_import(crozier),
    ) else {
        return false;
    };
    let mut expected = fern_names.clone();
    expected.push("jsonable_encoder");
    expected.sort_unstable();
    is_raw_client(pair.rel)
        && !fern_names.contains(&"jsonable_encoder")
        && crozier_names == expected
        && fern.split_once(" import ").map(|(module, _)| module)
            == crozier.split_once(" import ").map(|(module, _)| module)
        && encodes_form_json(pair)
}

/// `form-json-encoded-field`'s import lines only crozier writes: `json` (or
/// its `_json` alias) and `jsonable_encoder`, in a raw client one of whose
/// lines encodes a form field as JSON text.
pub(super) fn form_json_encoded_field_import(pair: &Pair<'_>, crozier: &str) -> bool {
    let import = crozier == "import json"
        || crozier == "import json as _json"
        || crozier
            .strip_prefix("from ")
            .and_then(|rest| rest.strip_suffix("core.jsonable_encoder import jsonable_encoder"))
            .is_some_and(|dots| !dots.is_empty() && dots.chars().all(|c| c == '.'));
    import && is_raw_client(pair.rel) && encodes_form_json(pair)
}

/// The `headers` lines a request call adds for one content type, `content`, at
/// crozier's line `index`: the entry itself, and the `headers={` and `},` that
/// open and close it where it is the dict's only entry; `follows` is the line
/// the dict must come after when crozier opens it.
fn added_content_type_header(
    pair: &Pair<'_>,
    index: usize,
    content: &str,
    follows: fn(&str) -> bool,
) -> bool {
    let entry = format!("                \"content-type\": \"{content}\",");
    let line = |at: usize| pair.crozier.get(at).copied();
    let opens = |at: usize| {
        line(at) == Some("            headers={")
            && line(at + 1) == Some(entry.as_str())
            && line(at + 2) == Some("            },")
            && at.checked_sub(1).and_then(line).is_some_and(follows)
    };
    if !is_raw_client(pair.rel) {
        return false;
    }
    match line(index) {
        Some(text) if text == entry => {
            index.checked_sub(1).is_some_and(opens)
                || index
                    .checked_sub(1)
                    .and_then(line)
                    .is_some_and(|before| before == "            headers={")
        }
        Some("            headers={") => opens(index),
        // The aligner may take either of the two `},` lines, the body's or the
        // added dict's, as the one Fern lacks.
        Some("            },") => index.checked_sub(2).is_some_and(opens) || opens(index + 1),
        _ => false,
    }
}

/// `multipart-related-content-type`'s header lines only crozier writes: the
/// `content-type` a `multipart/related` body declares, after the body's
/// `files={...}` map.
pub(super) fn multipart_related_header(pair: &Pair<'_>, index: usize) -> bool {
    added_content_type_header(pair, index, "multipart/related", |line| {
        line == "            },"
    })
}

/// The request argument crozier sends a required `type: null` body with.
const NULL_BODY: &str = "            content=b\"null\",";

/// `required-null-json-body`: Fern's `json=request,` and crozier's
/// `content=b"null",`.
pub(super) fn required_null_json_body(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    is_raw_client(pair.rel) && fern == "            json=request," && crozier == NULL_BODY
}

/// `required-null-json-body`'s header lines only crozier writes: the JSON
/// content type of the `null` it sends, after its `content=b"null",`.
pub(super) fn required_null_json_body_header(pair: &Pair<'_>, index: usize) -> bool {
    added_content_type_header(pair, index, "application/json", |line| line == NULL_BODY)
        && pair.crozier[..index]
            .iter()
            .rev()
            .take(3)
            .any(|line| *line == NULL_BODY)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn pair<'a>(rel: &'a str, fern: &'a [&'a str], crozier: &'a [&'a str]) -> Pair<'a> {
        static CONTEXT: std::sync::OnceLock<Context> = std::sync::OnceLock::new();
        Pair {
            rel,
            fern,
            crozier,
            context: CONTEXT.get_or_init(Context::default),
        }
    }

    fn lines(text: &str) -> Vec<&str> {
        text.split('\n').collect()
    }

    /// The certified runtime file: crozier's shipped one with every hunk of
    /// `hunks` reverted.
    fn certified(shipped: &str, hunks: &[Hunk]) -> String {
        let mut text = shipped.to_string();
        for (certified, shipped) in hunks {
            text = text.replacen(&shipped.join("\n"), &certified.join("\n"), 1);
        }
        text
    }

    /// Each runtime rule takes exactly its own hunks of the shipped file, with
    /// another departure's change in the same file before or after it, and
    /// nothing else.
    #[test]
    fn each_runtime_rule_takes_exactly_its_hunks_of_the_shipped_runtime() {
        type Rule = fn(&Pair<'_>) -> Result<Option<Region>, String>;
        /// A runtime file's name and shipped text, the rule under test, its own
        /// hunks, and another departure's hunks in the same file.
        type Case<'a> = (&'a str, &'a str, Rule, &'a [Hunk], &'a [Hunk]);
        let jsonable = include_str!("../../assets/core/jsonable_encoder.py");
        let query = include_str!("../../assets/core/query_encoder.py");
        let http = include_str!("../../assets/core/http_client.py");
        let pydantic = include_str!("../../assets/core/pydantic_utilities.py");
        let cases: [Case<'_>; 7] = [
            (
                "jsonable_encoder.py",
                jsonable,
                root_field_model_wire_object,
                ROOT_FIELD_MODEL,
                LIST_PATH_PARAMETER,
            ),
            (
                "jsonable_encoder.py",
                jsonable,
                list_path_parameter_simple_style,
                LIST_PATH_PARAMETER,
                ROOT_FIELD_MODEL,
            ),
            (
                "query_encoder.py",
                query,
                object_query_parameter_form_style,
                FORM_OBJECT_QUERY,
                &[],
            ),
            (
                "http_client.py",
                http,
                form_object_field_exploded,
                FORM_OBJECT_FIELD,
                MULTIPART_RELATED,
            ),
            (
                "http_client.py",
                http,
                multipart_related_runtime,
                MULTIPART_RELATED,
                FORM_OBJECT_FIELD,
            ),
            (
                "pydantic_utilities.py",
                pydantic,
                discriminated_union_v1_wire_keys,
                V1_DISCRIMINATED_UNION,
                XML_MODEL_FIELD_NAMES,
            ),
            (
                "pydantic_utilities.py",
                pydantic,
                xml_model_response_field_names,
                XML_MODEL_FIELD_NAMES,
                V1_DISCRIMINATED_UNION,
            ),
        ];
        for (file, shipped, rule, own, other) in cases {
            let rel = format!("src/fern/core/{file}");
            let fern_text = certified(&certified(shipped, own), other);
            let alone = certified(shipped, other);
            let (fern, crozier) = (lines(&fern_text), lines(&alone));
            let region = rule(&pair(&rel, &fern, &crozier)).unwrap().expect(file);
            assert!(region.crozier.start < region.crozier.end, "{file}");
            // Reverting the region gives Fern's file.
            let mut reverted = crozier.clone();
            reverted.splice(
                region.crozier.clone(),
                fern[region.fern.clone()].iter().copied(),
            );
            assert_eq!(reverted, fern, "{file}");
            // Beside the other departure's change, before or after it, the
            // rule takes its region once the earlier change is Fern's.
            let both = lines(shipped);
            if let Some(region) = rule(&pair(&rel, &fern, &both)).unwrap() {
                assert_eq!(
                    fern.get(..region.fern.start),
                    both.get(..region.crozier.start)
                );
            }
            // The certified file, another path, or any other difference is not
            // this departure.
            assert!(rule(&pair(&rel, &fern, &fern)).unwrap().is_none(), "{file}");
            assert!(rule(&pair("src/fern/core/other.py", &fern, &crozier))
                .unwrap()
                .is_none());
            // A line inside the region differing from the certified one, or
            // anything before it differing, is not this departure; a difference
            // after it is the verdict's.
            let mut tampered = fern.clone();
            tampered[region.fern.start] = "# tampered";
            assert!(
                rule(&pair(&rel, &tampered, &crozier)).unwrap().is_none(),
                "{file}"
            );
            let mut before = fern.clone();
            before.insert(0, "# tampered");
            let mut crozier_before = crozier.clone();
            crozier_before.insert(0, "# other");
            assert!(
                rule(&pair(&rel, &before, &crozier_before))
                    .unwrap()
                    .is_none(),
                "{file}"
            );
        }
    }

    #[test]
    fn the_boolean_header_rule_takes_only_a_lowered_str_of_a_name() {
        let none: [&str; 0] = [];
        let wrapper = pair("src/fern/core/client_wrapper.py", &none, &none);
        let raw = pair("src/fern/raw_client.py", &none, &none);
        assert!(boolean_header_wire_text(
            &wrapper,
            "        headers[\"OCS-APIRequest\"] = str(self._ocs_api_request)",
            "        headers[\"OCS-APIRequest\"] = str(self._ocs_api_request).lower()",
        ));
        assert!(boolean_header_wire_text(
            &raw,
            "                \"X-Dry-Run\": str(dry_run) if dry_run is not None else None,",
            "                \"X-Dry-Run\": str(dry_run).lower() if dry_run is not None else None,",
        ));
        assert!(!boolean_header_wire_text(
            &raw,
            "                \"X\": str(a + b),",
            "                \"X\": str(a + b).lower(),",
        ));
        assert!(!boolean_header_wire_text(
            &pair("src/fern/types/x.py", &none, &none),
            "x = str(a)",
            "x = str(a).lower()",
        ));
        assert!(!boolean_header_wire_text(
            &raw,
            "x = str(a)",
            "x = str(b).lower()"
        ));
    }

    #[test]
    fn the_query_rule_takes_only_form_object_entries_and_their_import() {
        let crozier = [
            "from ..core.query_encoder import form_object_query",
            "                **form_object_query(\"near\", near),",
            "                **form_object_query(\"range\", range, explode=False),",
        ];
        let raw = pair("src/fern/things/raw_client.py", &[], &crozier);
        for line in crozier {
            assert!(object_query_parameter_form_style_line(&raw, line), "{line}");
        }
        for line in [
            "                **form_object_query(near),",
            "                **form_object_query(\"near\", near, explode=True),",
            "                **other(\"near\", near),",
            "from ..core.query_encoder import encode_query",
        ] {
            assert!(
                !object_query_parameter_form_style_line(&raw, line),
                "{line}"
            );
        }
        let alone = ["from ..core.query_encoder import form_object_query"];
        assert!(!object_query_parameter_form_style_line(
            &pair("src/fern/raw_client.py", &[], &alone),
            alone[0]
        ));
        assert!(!object_query_parameter_form_style_line(
            &pair("src/fern/client.py", &[], &crozier),
            crozier[1]
        ));
    }

    /// A source document whose urlencoded `setFlags` body declares `messages`
    /// and `settings` JSON, beside an undeclared `op`.
    fn form_json_context() -> &'static Context {
        static CONTEXT: std::sync::OnceLock<Context> = std::sync::OnceLock::new();
        CONTEXT.get_or_init(|| {
            let source: crate::openapi::OpenApi = serde_json::from_value(serde_json::json!({
                "openapi": "3.0.3",
                "info": {"title": "Flags", "version": "1"},
                "paths": {"/flags": {"post": {
                    "operationId": "setFlags",
                    "requestBody": {"content": {"application/x-www-form-urlencoded": {
                        "schema": {"type": "object", "properties": {
                            "messages": {"type": "array", "items": {"type": "integer"}},
                            "settings": {"type": "object"},
                            "op": {"type": "string"}
                        }},
                        "encoding": {
                            "messages": {"contentType": "application/json"},
                            "settings": {"contentType": "application/json"}
                        }
                    }}},
                    "responses": {"204": {"description": "Set."}}
                }}}
            }))
            .expect("a source document");
            Context::default().with_source_document(source)
        })
    }

    fn form_pair<'a>(fern: &'a [&'a str], crozier: &'a [&'a str]) -> Pair<'a> {
        Pair {
            rel: "src/fern/raw_client.py",
            fern,
            crozier,
            context: form_json_context(),
        }
    }

    #[test]
    fn the_form_json_rule_takes_only_declared_json_text_of_a_urlencoded_entry() {
        const HEADERS: [&str; 2] = [
            "            headers={",
            "                \"content-type\": \"application/x-www-form-urlencoded\",",
        ];
        let fern = [
            "            data={",
            "                \"messages\": messages,",
            "                \"settings\": convert_and_respect_annotation_metadata(",
            "                    object_=settings, annotation=Settings, direction=\"write\"",
            "                ),",
            "                \"op\": op,",
            "            },",
            HEADERS[0],
            HEADERS[1],
        ];
        let ours = [
            "            data={",
            "                \"messages\": json.dumps(jsonable_encoder(messages)),",
            "                \"settings\": json.dumps(jsonable_encoder(settings))",
            "                if settings is not OMIT",
            "                else OMIT,",
            "                \"op\": op,",
            "            },",
            HEADERS[0],
            HEADERS[1],
        ];
        let region = |fern: &[&str], crozier: &[&str]| {
            form_json_encoded_field(&form_pair(fern, crozier)).unwrap()
        };
        assert_eq!(
            region(&fern, &ours),
            Some(Region {
                fern: 0..7,
                crozier: 0..7
            })
        );
        // Another key, another argument, an undeclared field or another value is
        // not this departure.
        for (index, line) in [
            (
                1,
                "                \"other\": json.dumps(jsonable_encoder(messages)),",
            ),
            (
                1,
                "                \"messages\": json.dumps(jsonable_encoder(other)),",
            ),
            (
                5,
                "                \"op\": json.dumps(jsonable_encoder(op)),",
            ),
            (3, "                if other is not OMIT"),
        ] {
            let mut tampered = ours;
            tampered[index] = line;
            assert!(region(&fern, &tampered).is_none(), "{line}");
        }
        assert!(region(&fern, &fern).is_none());
        // A multipart body's `data` block, which `files` follows, is not either.
        let mut multipart = ours;
        multipart[7] = "            files={},";
        assert!(region(&fern, &multipart).is_none());
        // Without the source document nothing is declared.
        let bare = pair("src/fern/raw_client.py", &fern, &ours);
        assert!(form_json_encoded_field(&bare).unwrap().is_none());
        // The imports the JSON text needs.
        let raw = form_pair(&fern, &ours);
        assert!(form_json_encoded_field_import(&raw, "import json"));
        assert!(form_json_encoded_field_import(
            &raw,
            "from ..core.jsonable_encoder import jsonable_encoder"
        ));
        assert!(form_json_encoded_field_import_line(
            &raw,
            "from ..core.jsonable_encoder import encode_path_param",
            "from ..core.jsonable_encoder import encode_path_param, jsonable_encoder",
        ));
        assert!(!form_json_encoded_field_import_line(
            &raw,
            "from ..core.jsonable_encoder import encode_path_param",
            "from ..core.jsonable_encoder import encode_path_param, other",
        ));
        let plain = form_pair(&fern, &fern);
        assert!(!form_json_encoded_field_import(&plain, "import json"));
        // Fern's converter import, which the JSON text leaves unused, pairs with
        // no line of crozier's between its neighbours; while crozier still
        // names the converter, or encodes nothing as JSON, it does not.
        let fern_imports = [
            "from ..core.request_options import RequestOptions",
            "from ..core.serialization import convert_and_respect_annotation_metadata",
            "from ..errors.bad_request_error import BadRequestError",
        ];
        let mut with_imports = vec![fern_imports[0], fern_imports[2]];
        with_imports.extend(ours);
        let mut fern_with_imports = fern_imports.to_vec();
        fern_with_imports.extend(fern);
        assert_eq!(
            form_json_encoded_field(&form_pair(&fern_with_imports, &with_imports)).unwrap(),
            Some(Region {
                fern: 1..2,
                crozier: 1..1
            })
        );
        let mut still_named = with_imports.clone();
        still_named[3] =
            "                \"messages\": convert_and_respect_annotation_metadata(messages),";
        assert_ne!(
            form_json_encoded_field(&form_pair(&fern_with_imports, &still_named)).unwrap(),
            Some(Region {
                fern: 1..2,
                crozier: 1..1
            })
        );
    }

    #[test]
    fn the_wrapped_boolean_header_rule_pairs_the_nth_fern_line() {
        let fern_line =
            "                \"X-Second\": str(second) if second is not None else None,";
        let fern = [
            "            headers={",
            fern_line,
            "            },",
            fern_line,
        ];
        let wrapped = [
            "                \"X-Second\": str(second).lower()",
            "                if second is not None",
            "                else None,",
        ];
        let crozier = [
            "            headers={",
            fern_line,
            "            },",
            wrapped[0],
            wrapped[1],
            wrapped[2],
        ];
        let region =
            boolean_header_wrapped(&pair("src/fern/raw_client.py", &fern, &crozier)).unwrap();
        assert_eq!(
            region,
            Some(Region {
                fern: 3..4,
                crozier: 3..6
            })
        );
        let mut tampered = crozier;
        tampered[4] = "                if other is not None";
        assert!(
            boolean_header_wrapped(&pair("src/fern/raw_client.py", &fern, &tampered))
                .unwrap()
                .is_none()
        );
        let only_one = ["            headers={", fern_line, "            },"];
        assert!(
            boolean_header_wrapped(&pair("src/fern/raw_client.py", &only_one, &crozier))
                .unwrap()
                .is_none()
        );
    }

    #[test]
    fn the_added_header_rules_take_only_their_content_type_after_their_body() {
        let related = [
            "            },",
            "            headers={",
            "                \"content-type\": \"multipart/related\",",
            "            },",
            "            request_options=request_options,",
        ];
        let raw = pair("src/fern/raw_client.py", &[], &related);
        for index in 1..4 {
            assert!(multipart_related_header(&raw, index), "{index}");
            assert!(!required_null_json_body_header(&raw, index), "{index}");
        }
        assert!(
            multipart_related_header(&raw, 0),
            "the body's closing line, which the aligner may take"
        );
        assert!(!multipart_related_header(&raw, 4));
        let null = [
            "            content=b\"null\",",
            "            headers={",
            "                \"content-type\": \"application/json\",",
            "            },",
        ];
        let raw = pair("src/fern/raw_client.py", &[], &null);
        for index in 1..4 {
            assert!(required_null_json_body_header(&raw, index), "{index}");
        }
        // Inside headers Fern already sends, only the entry is added.
        let beside = [
            "            content=b\"null\",",
            "            headers={",
            "                \"content-type\": \"application/json\",",
            "                \"X-Dry-Run\": str(dry_run).lower() if dry_run is not None else None,",
            "            },",
        ];
        let raw = pair("src/fern/raw_client.py", &[], &beside);
        assert!(required_null_json_body_header(&raw, 2));
        assert!(!required_null_json_body_header(&raw, 1));
        assert!(!required_null_json_body_header(&raw, 4));
        // A JSON content type after any other body is Fern's own.
        let json = [
            "            json=request,",
            "            headers={",
            "                \"content-type\": \"application/json\",",
            "            },",
        ];
        let raw = pair("src/fern/raw_client.py", &[], &json);
        assert!((1..4).all(|index| !required_null_json_body_header(&raw, index)));
        assert!(required_null_json_body(
            &raw,
            "            json=request,",
            NULL_BODY
        ));
        assert!(!required_null_json_body(
            &raw,
            "            json=body,",
            NULL_BODY
        ));
    }

    /// A document whose `GET /visits` takes `since` and `until`, date-times
    /// bounded to 25 characters, and `seen`, an unbounded one.
    fn bounded_datetime_context() -> Context {
        let bounded = serde_json::json!({"type": "string", "format": "date-time", "minLength": 25, "maxLength": 25});
        let query = |name: &str, schema: serde_json::Value| serde_json::json!({"name": name, "in": "query", "schema": schema});
        let document = serde_json::json!({
            "openapi": "3.0.3",
            "info": {"title": "Visits", "version": "1"},
            "paths": {"/visits": {"get": {
                "operationId": "listVisits",
                "parameters": [
                    query("since", bounded.clone()),
                    query("until", serde_json::json!({"$ref": "#/components/schemas/Instant"})),
                    query("seen", serde_json::json!({"type": "string", "format": "date-time"})),
                    query("ticket", serde_json::json!({"type": "string", "minLength": 25}))
                ],
                "responses": {"204": {"description": "None."}}
            }}},
            "components": {"schemas": {"Instant": bounded}}
        });
        Context::default().with_source_document(serde_json::from_value(document).expect("a source"))
    }

    #[test]
    fn a_length_bounded_datetime_query_keeps_its_offset_and_no_other_entry_does() {
        let context = bounded_datetime_context();
        let pair = |rel| Pair {
            rel,
            fern: &[],
            crozier: &[],
            context: &context,
        };
        let raw = pair("src/fern/raw_client.py");
        let entry = |name: &str, offset: &str, tail: &str| {
            format!("                \"{name}\": serialize_datetime({name}){offset}{tail}")
        };
        let offset = crate::emit::UTC_OFFSET_SPELLING;
        for name in ["since", "until"] {
            for tail in [",", " if since is not None else None,", ""] {
                assert!(
                    length_bounded_datetime_query_offset(
                        &raw,
                        &entry(name, "", tail),
                        &entry(name, offset, tail)
                    ),
                    "{name}{tail}"
                );
            }
        }
        // An unbounded date-time, a bounded string that is no date-time, and a
        // name the document does not declare keep Fern's entry.
        for name in ["seen", "ticket", "elsewhere"] {
            assert!(!length_bounded_datetime_query_offset(
                &raw,
                &entry(name, "", ","),
                &entry(name, offset, ",")
            ));
        }
        // Only the offset spelling, only in a raw client, and nothing else on the line.
        assert!(!length_bounded_datetime_query_offset(
            &raw,
            &entry("since", "", ","),
            &entry("since", ".replace(\"Z\", \"\")", ",")
        ));
        assert!(!length_bounded_datetime_query_offset(
            &pair("src/fern/client.py"),
            &entry("since", "", ","),
            &entry("since", offset, ",")
        ));
        assert!(!length_bounded_datetime_query_offset(
            &raw,
            &entry("since", "", ","),
            &entry("since", offset, " if since else None,")
        ));
    }

    /// `days` is an array of dates, `moments` a `$ref` to one of date-times;
    /// `joined`, `names` and `day` are not such arrays.
    fn date_array_context() -> Context {
        let list = |format: &str| serde_json::json!({"type": "array", "items": {"type": "string", "format": format}});
        let query = |name: &str, schema: serde_json::Value| serde_json::json!({"name": name, "in": "query", "schema": schema});
        let mut joined = query("joined", list("date"));
        joined["explode"] = serde_json::json!(false);
        let document = serde_json::json!({
            "openapi": "3.0.3",
            "info": {"title": "Almanac", "version": "1"},
            "paths": {"/tides": {"get": {
                "operationId": "listTides",
                "parameters": [
                    query("days", list("date")),
                    query("moments", serde_json::json!({"$ref": "#/components/schemas/Moments"})),
                    joined,
                    query("names", list("uuid")),
                    query("day", serde_json::json!({"type": "string", "format": "date"}))
                ],
                "responses": {"204": {"description": "None."}}
            }}},
            "components": {"schemas": {"Moments": list("date-time")}}
        });
        Context::default().with_source_document(serde_json::from_value(document).expect("a source"))
    }

    #[test]
    fn a_date_array_query_is_passed_whole_and_no_other_entry_is_explained() {
        let context = date_array_context();
        let holds = |rel, fern: &str, crozier: &str| {
            let pair = Pair {
                rel,
                fern: &[],
                crozier: &[],
                context: &context,
            };
            date_array_query_serialization(&pair, fern, crozier)
        };
        let raw = "src/fern/raw_client.py";
        let fern = |name: &str, call: &str| {
            format!("    \"{name}\": {call}({name}) if {name} is not None else None,")
        };
        let plain = |name: &str| format!("    \"{name}\": {name},");
        assert!(holds(raw, &fern("days", "str"), &plain("days")));
        assert!(holds(
            raw,
            &fern("moments", "serialize_datetime"),
            &plain("moments")
        ));
        // The other format's serializer, and a file that sends no request.
        assert!(!holds(
            raw,
            &fern("days", "serialize_datetime"),
            &plain("days")
        ));
        assert!(!holds(
            "src/fern/client.py",
            &fern("days", "str"),
            &plain("days")
        ));
        // A value sent joined, items of no date, a scalar, an undeclared name.
        for name in ["joined", "names", "day", "elsewhere"] {
            assert!(!holds(raw, &fern(name, "str"), &plain(name)), "{name}");
        }
        // Fern's unguarded entry is not the measured one, nor is another argument.
        assert!(!holds(raw, "    \"days\": str(days),", &plain("days")));
        assert!(!holds(raw, &fern("days", "str"), "    \"days\": other,"));
        let sourceless = Context::default();
        let pair = Pair {
            rel: raw,
            fern: &[],
            crozier: &[],
            context: &sourceless,
        };
        assert!(!date_array_query_serialization(
            &pair,
            &fern("days", "str"),
            &plain("days")
        ));
        assert_eq!(date_array_query_serialization_region(&pair), Ok(None));
    }

    #[test]
    fn a_wrapped_date_array_query_and_its_import_pair_with_crozier_s() {
        let context = date_array_context();
        let region = |rel, fern: &[&str], crozier: &[&str]| {
            date_array_query_serialization_region(&Pair {
                rel,
                fern,
                crozier,
                context: &context,
            })
            .unwrap()
        };
        let raw = "src/fern/raw_client.py";
        let wrapped = [
            "    \"moments\": serialize_datetime(moments)",
            "    if moments is not None",
            "    else None,",
        ];
        let fern = [&wrapped[..], &["    sync,"], &wrapped[..]].concat();
        assert_eq!(
            region(raw, &fern, &["    \"moments\": moments,", "    sync,"]),
            Some(Region {
                fern: 0..3,
                crozier: 0..1
            })
        );
        // The first entry reverted already, the second is the next.
        let half = [&wrapped[..], &["    sync,", "    \"moments\": moments,"]].concat();
        assert_eq!(
            region(raw, &fern, &half),
            Some(Region {
                fern: 4..7,
                crozier: 4..5
            })
        );
        let before = "from ..core.api_error import ApiError";
        let import = "from ..core.datetime_utils import serialize_datetime";
        let entry = "    \"moments\": moments,";
        let one_line =
            "    \"moments\": serialize_datetime(moments) if moments is not None else None,";
        assert_eq!(
            region(raw, &[before, import, one_line], &[before, entry]),
            Some(Region {
                fern: 1..2,
                crozier: 1..1
            })
        );
        // A file crozier imports it in too, one with no such entry, and a file
        // that sends no request keep Fern's import unexplained.
        for (rel, crozier) in [
            (raw, vec![before, import, entry]),
            (raw, vec![before, "    \"days\": days,"]),
            ("src/fern/client.py", vec![before, entry]),
        ] {
            assert_eq!(region(rel, &[before, import, one_line], &crozier), None);
        }
    }

    #[test]
    fn a_wrapped_length_bounded_datetime_query_pairs_with_ferns_one_line() {
        let context = bounded_datetime_context();
        let fern = [
            "            params={",
            "                \"since\": serialize_datetime(since) if since is not None else None,",
            "            },",
        ];
        let crozier = [
            "            params={",
            "                \"since\": serialize_datetime(since).replace(\"Z\", \"+00:00\")",
            "                if since is not None",
            "                else None,",
            "            },",
        ];
        let region = |fern: &[&str], crozier: &[&str]| {
            length_bounded_datetime_query_wrapped(&Pair {
                rel: "src/fern/raw_client.py",
                fern,
                crozier,
                context: &context,
            })
            .unwrap()
        };
        assert_eq!(
            region(&fern, &crozier),
            Some(Region {
                fern: 1..2,
                crozier: 1..4
            })
        );
        // ruff's wrap inside the call, against Fern's own three lines.
        let long_fern = [
            "                \"until\": serialize_datetime(until_the_last_registered_visit)",
            "                if until_the_last_registered_visit is not None",
            "                else None,",
        ];
        let long_crozier = [
            "                \"until\": serialize_datetime(until_the_last_registered_visit).replace(",
            "                    \"Z\", \"+00:00\"",
            "                )",
            "                if until_the_last_registered_visit is not None",
            "                else None,",
        ];
        assert_eq!(
            region(&long_fern, &long_crozier),
            Some(Region {
                fern: 0..3,
                crozier: 0..5
            })
        );
        let mut guarded_otherwise = crozier;
        guarded_otherwise[2] = "                if since";
        assert_eq!(region(&fern, &guarded_otherwise), None);
        let mut unbounded = crozier;
        unbounded[1] =
            "                \"seen\": serialize_datetime(seen).replace(\"Z\", \"+00:00\")";
        unbounded[2] = "                if seen is not None";
        let fern_unbounded = [
            "            params={",
            "                \"seen\": serialize_datetime(seen) if seen is not None else None,",
            "            },",
        ];
        assert_eq!(region(&fern_unbounded, &unbounded), None);
    }
}
