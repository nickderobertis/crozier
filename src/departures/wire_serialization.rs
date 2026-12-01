//! The rules of the departures where crozier sends a value as its schema and
//! declared serialization require, where the certified pair's request carries
//! it wrongly (the spike's `wire-serialization` rows of the golden request
//! validation):
//!
//! - in the vendored runtime, each a region of one `core/` file: the certified
//!   file's hunks and the ones crozier ships in their place
//!   (`list-path-parameter-simple-style`, `root-field-model-wire-object`,
//!   `object-query-parameter-form-style`, `form-object-field-exploded`,
//!   `multipart-related-content-type`);
//! - at a generated request's call site, each a line pair or a line only
//!   crozier writes (`boolean-header-wire-text`,
//!   `object-query-parameter-form-style`, `form-json-encoded-field`,
//!   `multipart-related-content-type`, `required-null-json-body`).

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
            entries.last_mut()?.1.push_str(continuation.trim_start());
        }
    }
    entries
        .into_iter()
        .map(|(key, value)| Some((key, value.strip_suffix(',')?.to_string())))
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

/// `form-json-encoded-field`: a request call's `data={...}` block, paired with
/// Fern's by its place among the file's blocks, whose entries are Fern's except
/// that one or more passes its argument as JSON text
/// (`"messages": json.dumps(jsonable_encoder(messages))`) where Fern passes it
/// as it is or through the annotation converter.
pub(super) fn form_json_encoded_field(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !is_raw_client(pair.rel) {
        return Ok(None);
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
                            || form_json_value(value)
                                .is_some_and(|name| passes_argument(fern_value, name)))
                },
            );
        if holds {
            return Ok(Some(Region { fern, crozier }));
        }
    }
    Ok(None)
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
    import
        && is_raw_client(pair.rel)
        && pair.crozier.iter().any(|line| {
            line.trim_start()
                .strip_prefix('"')
                .and_then(|rest| rest.split_once("\": "))
                .and_then(|(_, value)| value.strip_suffix(','))
                .is_some_and(|value| form_json_value(value).is_some())
        })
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
        Some("            },") => index.checked_sub(2).is_some_and(opens),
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
        let jsonable = include_str!("../../assets/core/jsonable_encoder.py");
        let query = include_str!("../../assets/core/query_encoder.py");
        let http = include_str!("../../assets/core/http_client.py");
        let cases: [(&str, &str, Rule, &[Hunk], &[Hunk]); 5] = [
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

    #[test]
    fn the_form_json_rule_takes_only_json_text_of_the_same_entry() {
        let crozier = [
            "import json",
            "from ..core.jsonable_encoder import jsonable_encoder",
            "                \"messages\": json.dumps(jsonable_encoder(messages)),",
        ];
        let raw = pair("src/fern/raw_client.py", &[], &crozier);
        let fern = [
            "            data={",
            "                \"messages\": messages,",
            "                \"settings\": convert_and_respect_annotation_metadata(",
            "                    object_=settings, annotation=Settings, direction=\"write\"",
            "                ),",
            "                \"op\": op,",
            "            },",
        ];
        let ours = [
            "            data={",
            "                \"messages\": json.dumps(jsonable_encoder(messages)),",
            "                \"settings\": json.dumps(jsonable_encoder(settings)) if settings is not OMIT else OMIT,",
            "                \"op\": op,",
            "            },",
        ];
        let region = |fern: &[&str], crozier: &[&str]| {
            form_json_encoded_field(&pair("src/fern/raw_client.py", fern, crozier)).unwrap()
        };
        assert_eq!(
            region(&fern, &ours),
            Some(Region {
                fern: 0..7,
                crozier: 0..5
            })
        );
        // Another key, another argument, or another value is not this departure.
        for (index, line) in [
            (1, "                \"other\": json.dumps(jsonable_encoder(messages)),"),
            (1, "                \"messages\": json.dumps(jsonable_encoder(other)),"),
            (3, "                \"op\": other,"),
            (2, "                \"settings\": json.dumps(jsonable_encoder(settings)) if other is not OMIT else OMIT,"),
        ] {
            let mut tampered = ours;
            tampered[index] = line;
            assert!(region(&fern, &tampered).is_none(), "{line}");
        }
        assert!(region(&fern, &fern).is_none());
        assert!(
            form_json_encoded_field(&pair("src/fern/client.py", &fern, &ours))
                .unwrap()
                .is_none()
        );
        assert!(form_json_encoded_field_import(&raw, crozier[0]));
        assert!(form_json_encoded_field_import(&raw, crozier[1]));
        let plain = ["import json", "                \"messages\": messages,"];
        assert!(!form_json_encoded_field_import(
            &pair("src/fern/raw_client.py", &[], &plain),
            plain[0]
        ));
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
        assert!(!multipart_related_header(&raw, 0));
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
}
