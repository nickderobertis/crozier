//! The example-value refusals: `fern check` validating an example value against
//! the type it is an example of.
//!
//! Fern validates the examples it attaches to every endpoint: the ones a
//! document writes (`x-fern-examples`, media-type `example`/`examples`, schema and
//! parameter `example`s) and the ones its importer assembles from them. Which
//! value reaches which check is measured, not inferred; each rule below covers
//! only the shapes pinned Fern controls refuse, and stops (reporting nothing)
//! wherever a near miss was not measured. `x-crozier-examples` is never read:
//! Fern does not see it, so it can never make Fern refuse a document.

use std::collections::HashSet;

use serde_json::Value;

use super::{ignored_reference_node, yaml_pointer, Class};
use crate::openapi::document_boolean;

const METHODS: [&str; 8] = [
    "get", "put", "post", "delete", "options", "head", "patch", "trace",
];

/// The class name of each component, read once for the checks that look a
/// property's own type name up among every component declared after it.
fn class_names(components: &[(&str, &Value)]) -> Vec<String> {
    components
        .iter()
        .map(|(key, _)| crate::naming::class_name(key))
        .collect()
}

/// The first example value Fern's check rejects, as the class it reports and
/// the offending element.
#[cfg(test)]
pub(super) fn first_violation(root: &Value) -> Option<(Class, String)> {
    first_violation_in(root, "")
}

/// [`first_violation`] over a document whose source text is `text`.
pub(super) fn first_violation_in(root: &Value, text: &str) -> Option<(Class, String)> {
    let doc = Doc {
        root,
        plain: plain_timestamps(root, text),
        error_bodies: std::cell::RefCell::default(),
    };
    for operation in doc.operations() {
        let element = operation.element();
        let found = doc
            .version_header_redeclared(&operation)
            .or_else(|| doc.header_default_override(&operation))
            .or_else(|| doc.header_name_fallback(&operation))
            .or_else(|| doc.nullable_parent_example(&operation))
            .or_else(|| doc.read_only_shadows_required_parent(&operation))
            .or_else(|| doc.discriminant_required_by_grandparent(&operation))
            .or_else(|| doc.schema_scalar_example(&operation))
            .or_else(|| doc.event_stream_integer_example(&operation))
            .or_else(|| doc.media_scalar_example(&operation))
            .or_else(|| doc.shadowed_union_property(&operation))
            .or_else(|| doc.fern_examples(&operation))
            .or_else(|| doc.error_examples(&operation))
            .or_else(|| doc.non_object_error_examples(&operation))
            .or_else(|| doc.union_error_examples(&operation))
            .or_else(|| doc.object_error_example(&operation, Undeclared::Allowed));
        if let Some((class, detail)) = found {
            return Some((class, format!("{element} {detail}")));
        }
    }
    // Two components Fern names alike (`Thing_Item`, `ThingItem`) are no
    // refusal, though Fern's check validates the earlier one's response example
    // against the later declaration and refuses: crozier gives each its own
    // class (`colliding-component-own-class`), so the document is valid and the
    // refusal is only Fern's limitation (#991). An inline schema taking a
    // component's name still refuses below: crozier types it with that
    // component, as Fern does.
    doc.colliding_property()
        .or_else(|| doc.union_taken_by_component())
        .or_else(|| doc.variant_property_taken_by_variant())
        .or_else(|| doc.scalar_taken_by_inline_object())
        .or_else(|| doc.merged_member_enum())
        .or_else(|| doc.shadowed_member_enum())
        .or_else(|| super::unsound::violation(&doc))
}

pub(super) struct Operation<'a> {
    route: &'a str,
    method: &'a str,
    item: &'a Value,
    pub(super) op: &'a Value,
}

impl Operation<'_> {
    /// The operation as a refusal names it: `GET /kilns`.
    pub(super) fn element(&self) -> String {
        format!("{} {}", self.method.to_ascii_uppercase(), self.route)
    }
}

pub(super) struct Doc<'a> {
    pub(super) root: &'a Value,
    /// The nodes of `root` the source writes as plain YAML timestamps (see
    /// [`plain_timestamps`]), by address: one occurrence each, never a value.
    plain: HashSet<*const Value>,
    /// [`Self::error_body_schemas`] per status code, read once: each error response's
    /// check compares its body with every operation's for the code.
    error_bodies: std::cell::RefCell<std::collections::HashMap<String, Vec<Option<&'a Value>>>>,
}

/// Every node of `root` that its YAML source `text` writes as a plain
/// (unquoted) timestamp scalar, decided per occurrence from that scalar's own
/// style: a quoted copy of the same text elsewhere is not one, and neither is
/// timestamp-like text inside a comment, a block scalar or a quoted string. A
/// node an alias or a `<<` merge places is one where its anchored scalar is.
///
/// Fern's YAML parser reads such a scalar as a timestamp, not a string, so a
/// `date` example written that way is no string it rejects: measured at Fern
/// CLI 5.163.1, the class probe's quoted `"2006-01-02T15:04:05+00:00"` is
/// refused and the same value unquoted generates (`unquoted-date-example`
/// control; Asana's `due_at`, `2019-09-15T02:06:58.147Z`). crozier's parser
/// reads both as one string, so the plain ones are found in the source.
fn plain_timestamps(root: &Value, text: &str) -> HashSet<*const Value> {
    // A document the parser refuses was read through `crate::yaml::from_str`'s
    // repair, so its events are read from the repaired text too.
    let (mut paths, complete) = plain_timestamp_paths(text);
    if !complete {
        if let Some(repaired) = crate::yaml::reindented(text) {
            paths = plain_timestamp_paths(&repaired).0;
        }
    }
    paths
        .iter()
        .filter_map(|path| {
            path.iter().try_fold(root, |node, step| match node {
                Value::Object(fields) => fields.get(step),
                Value::Array(items) => items.get(step.parse::<usize>().ok()?),
                _ => None,
            })
        })
        .map(std::ptr::from_ref)
        .collect()
}

/// Where [`plain_timestamp_paths`] stands in a collection: a mapping (see
/// [`Entry`] and [`Merges`]) or a sequence at its next index.
enum Frame {
    Map(Entry, Merges),
    Seq(usize),
}

/// A mapping awaiting its next key, or the value of the key just read (`None`
/// for a key with no path of its own: an alias or a collection).
enum Entry {
    Key,
    Value(Option<String>),
}

/// What a mapping's `<<` sources would supply, held until the mapping closes:
/// YAML merge precedence gives its own keys, wherever written, priority over
/// every source, and an earlier source priority over a later one.
#[derive(Default)]
struct Merges {
    /// The keys the mapping writes itself.
    own: HashSet<String>,
    /// The keys some `<<` source has supplied, the first source's winning.
    supplied: HashSet<String>,
    /// The plain timestamps those sources place, relative to the mapping.
    plain: Vec<Vec<String>>,
}

/// What an anchor names: the plain timestamps under it, relative to it, and,
/// for a mapping, its keys, which a `<<` of it supplies.
#[derive(Clone, Default)]
struct Anchored {
    plain: Vec<Vec<String>>,
    keys: Vec<String>,
}

/// An anchored collection being read: what its anchor will hold once it closes.
struct Recording {
    anchor: usize,
    /// How many frames enclosed it when it opened.
    depth: usize,
    /// The length of its own path, which the paths it holds are relative to.
    base: usize,
    held: Vec<Vec<String>>,
}

/// The paths (mapping keys and sequence indices) of every plain timestamp
/// scalar in `text`'s first document, and whether the parser read it to the
/// end rather than stopping at an error; see [`plain_timestamps`].
fn plain_timestamp_paths(text: &str) -> (Vec<Vec<String>>, bool) {
    use serde_saphyr::granit_parser::{Event, Parser, ScalarStyle};
    static TIMESTAMP: std::sync::OnceLock<fancy_regex::Regex> = std::sync::OnceLock::new();
    let timestamp = TIMESTAMP.get_or_init(|| {
        fancy_regex::Regex::new(
            r"^\d{4}-\d{1,2}-\d{1,2}(?:[Tt]|[ \t]+)\d{1,2}:\d{2}:\d{2}(?:\.\d*)?(?:[ \t]*(?:Z|[-+]\d{1,2}(?::\d{2})?))?$",
        )
        .expect("the YAML timestamp pattern compiles")
    });
    let mut frames: Vec<Frame> = Vec::new();
    let mut found: Vec<Vec<String>> = Vec::new();
    let mut anchors: std::collections::HashMap<usize, Anchored> = std::collections::HashMap::new();
    let mut recording: Vec<Recording> = Vec::new();
    // Depth inside a collection used as a mapping key, whose content has no path.
    let mut in_key = 0usize;
    // The path of the node about to be read; `None` under a key with no path.
    let path_of = |frames: &[Frame]| -> Option<Vec<String>> {
        frames
            .iter()
            .map(|frame| match frame {
                Frame::Map(Entry::Value(key), _) => key.clone(),
                Frame::Seq(index) => Some(index.to_string()),
                Frame::Map(Entry::Key, _) => None,
            })
            .collect()
    };
    let mut record = |path: Vec<String>, recording: &mut Vec<Recording>| {
        for open in recording.iter_mut() {
            if path.len() >= open.base {
                open.held.push(path[open.base..].to_vec());
            }
        }
        found.push(path);
    };
    // The key just read (`None`: one with no path); its value comes next.
    let keyed = |frames: &mut Vec<Frame>, key: Option<String>| {
        if let Some(Frame::Map(entry, merges)) = frames.last_mut() {
            if let Some(own) = key.as_deref().filter(|key| *key != "<<") {
                merges.own.insert(own.to_owned());
            }
            *entry = Entry::Value(key);
        }
    };
    // A value is complete: the next node is its mapping's next key, or its
    // sequence's next item.
    let advance = |frames: &mut Vec<Frame>| match frames.last_mut() {
        Some(Frame::Map(entry, _)) => *entry = Entry::Key,
        Some(Frame::Seq(index)) => *index += 1,
        None => {}
    };
    let merging = |frame: Option<&Frame>| matches!(frame, Some(Frame::Map(Entry::Value(Some(key)), _)) if key == "<<");
    let mut parser = Parser::new_from_str(text);
    let mut complete = true;
    while let Some(next) = parser.next_event() {
        let Ok((event, _span)) = next else {
            complete = false;
            break;
        };
        if in_key > 0 {
            match event {
                Event::MappingStart(..) | Event::SequenceStart(..) => in_key += 1,
                Event::MappingEnd | Event::SequenceEnd => {
                    in_key -= 1;
                    if in_key == 0 {
                        keyed(&mut frames, None);
                    }
                }
                _ => {}
            }
            continue;
        }
        let at_key = matches!(frames.last(), Some(Frame::Map(Entry::Key, _)));
        match event {
            Event::DocumentEnd => break,
            Event::Scalar(value, _, _, _) if at_key => keyed(&mut frames, Some(value.into_owned())),
            Event::Alias(_) if at_key => keyed(&mut frames, None),
            Event::MappingStart(..) | Event::SequenceStart(..) if at_key => in_key = 1,
            Event::Scalar(value, style, anchor, _tag) => {
                let plain =
                    style == ScalarStyle::Plain && timestamp.is_match(&value).unwrap_or(false);
                if anchor != 0 {
                    let plain = if plain { vec![Vec::new()] } else { Vec::new() };
                    anchors.insert(
                        anchor,
                        Anchored {
                            plain,
                            keys: Vec::new(),
                        },
                    );
                }
                if plain {
                    if let Some(path) = path_of(&frames) {
                        record(path, &mut recording);
                    }
                }
                advance(&mut frames);
            }
            Event::Alias(anchor) => {
                let held = anchors.get(&anchor).cloned().unwrap_or_default();
                let depth = frames.len();
                // A `<<` source (one alias, or a sequence of them): its keys
                // wait on the merging mapping, which decides them once it closes.
                let target = if merging(frames.last()) {
                    Some(depth - 1)
                } else if matches!(frames.last(), Some(Frame::Seq(_)))
                    && depth >= 2
                    && merging(frames.get(depth - 2))
                {
                    Some(depth - 2)
                } else {
                    None
                };
                match target.map(|index| &mut frames[index]) {
                    Some(Frame::Map(_, merges)) => {
                        for key in held.keys {
                            if merges.supplied.insert(key.clone()) {
                                merges.plain.extend(
                                    held.plain
                                        .iter()
                                        .filter(|relative| relative.first() == Some(&key))
                                        .cloned(),
                                );
                            }
                        }
                    }
                    _ => {
                        if let Some(base) = path_of(&frames) {
                            for relative in held.plain {
                                record([base.clone(), relative].concat(), &mut recording);
                            }
                        }
                    }
                }
                advance(&mut frames);
            }
            Event::MappingStart(_, anchor, _) | Event::SequenceStart(_, anchor, _) => {
                if anchor != 0 {
                    if let Some(path) = path_of(&frames) {
                        recording.push(Recording {
                            anchor,
                            depth: frames.len(),
                            base: path.len(),
                            held: Vec::new(),
                        });
                    }
                }
                frames.push(if matches!(event, Event::MappingStart(..)) {
                    Frame::Map(Entry::Key, Merges::default())
                } else {
                    Frame::Seq(0)
                });
            }
            Event::MappingEnd | Event::SequenceEnd => {
                let depth = frames.len();
                let mapping = path_of(&frames[..depth - 1]);
                let mut keys = Vec::new();
                if let Some(Frame::Map(_, merges)) = frames.pop() {
                    // A merged key the mapping writes itself is its own value.
                    if let Some(mapping) = mapping {
                        for relative in merges.plain {
                            if relative
                                .first()
                                .is_some_and(|key| !merges.own.contains(key))
                            {
                                record([mapping.clone(), relative].concat(), &mut recording);
                            }
                        }
                    }
                    keys = merges.own.union(&merges.supplied).cloned().collect();
                }
                while let Some(open) = recording.pop_if(|open| open.depth == frames.len()) {
                    let keys = keys.clone();
                    anchors.insert(
                        open.anchor,
                        Anchored {
                            plain: open.held,
                            keys,
                        },
                    );
                }
                advance(&mut frames);
            }
            _ => {}
        }
    }
    (found, complete)
}

fn str_of<'a>(value: &'a Value, key: &str) -> Option<&'a str> {
    value.get(key).and_then(Value::as_str)
}

fn is_type(schema: &Value, ty: &str) -> bool {
    str_of(schema, "type") == Some(ty)
}

/// `type: object`, or no `type` at all.
fn object_or_untyped(schema: &Value) -> bool {
    schema.get("type").is_none() || is_type(schema, "object")
}

#[cfg(test)]
mod parameter_refusal_tests {
    use super::*;

    #[test]
    fn required_header_overrides_and_version_conflicts_name_the_element() {
        for (source, class, header) in [
            (
                include_str!(
                    "../../docs/fern-refusals/header-default-differs-across-operations/probe.yml"
                ),
                "header-default-differs-across-operations",
                "X-Projection",
            ),
            (
                include_str!(
                    "../../docs/fern-refusals/version-header-redeclared-as-parameter/probe.yml"
                ),
                "version-header-redeclared-as-parameter",
                "X-Calibration-Revision",
            ),
        ] {
            let root: Value = crate::yaml::from_str(source).unwrap();
            let (found, element) = first_violation(&root).expect("the measured refusal");
            assert_eq!(found.id(), class);
            assert!(element.contains(header), "{element}");
        }
    }

    #[test]
    fn matching_defaults_and_distinct_version_headers_are_valid_controls() {
        let mut defaults: Value = crate::yaml::from_str(include_str!(
            "../../docs/fern-refusals/header-default-differs-across-operations/probe.yml"
        ))
        .unwrap();
        defaults["paths"]["/measurements"]["put"]["parameters"][0]["schema"]["default"] =
            Value::String("radial".into());
        assert!(first_violation(&defaults).is_none());
        let mut version: Value = crate::yaml::from_str(include_str!(
            "../../docs/fern-refusals/version-header-redeclared-as-parameter/probe.yml"
        ))
        .unwrap();
        version["x-crozier-version"] = crate::yaml::from_str("header: X-Other-Revision").unwrap();
        assert!(first_violation(&version).is_none());
        version["x-crozier-version"] = version["x-fern-version"].clone();
        assert_eq!(
            first_violation(&version).unwrap().0.id(),
            "version-header-redeclared-as-parameter"
        );
        version["paths"]["/measurements"]["get"]["parameters"][0]["required"] = Value::Bool(false);
        assert!(first_violation(&version).is_none());
    }
}

fn has_composition(schema: &Value) -> bool {
    ["allOf", "oneOf", "anyOf"]
        .iter()
        .any(|key| schema.get(*key).is_some())
}

fn non_empty_mapping(value: Option<&Value>) -> bool {
    value
        .and_then(Value::as_object)
        .is_some_and(|mapping| !mapping.is_empty())
}

/// Fern's `date`: exactly `YYYY-MM-DD` digits. A value outside that shape
/// (`2006-01-02T15:04:05+00:00`, `20200101`, `2020-1-1`, a trailing space) is
/// measured refused; calendar validity is not judged here.
fn is_date(value: &str) -> bool {
    let bytes = value.as_bytes();
    bytes.len() == 10
        && bytes.iter().enumerate().all(|(index, byte)| {
            if index == 4 || index == 7 {
                *byte == b'-'
            } else {
                byte.is_ascii_digit()
            }
        })
}

fn is_integral(value: &Value) -> bool {
    match value {
        Value::Number(number) => {
            number.is_i64()
                || number.is_u64()
                || number.as_f64().is_some_and(|float| float.fract() == 0.0)
        }
        _ => false,
    }
}

/// A scalar example Fern keeps at import and then rejects: a fractional number
/// for an `integer`, or a non-`YYYY-MM-DD` string for a `date`. Examples of the
/// wrong JSON kind (`"7"` for an integer, `7` for a string) are dropped at import
/// and never checked.
fn bad_scalar(schema: &Value, value: &Value) -> bool {
    if is_type(schema, "integer") {
        return matches!(value, Value::Number(_)) && !is_integral(value);
    }
    is_type(schema, "string")
        && str_of(schema, "format") == Some("date")
        && value.as_str().is_some_and(|text| !is_date(text))
}

fn scalar(value: &Value) -> bool {
    !matches!(value, Value::Object(_) | Value::Array(_) | Value::Null)
}

fn literal(value: &Value) -> String {
    serde_json::to_string(value).unwrap_or_else(|_| format!("{value:?}"))
}

/// The first `*json*` media type of a `content` map.
fn json_media(content: Option<&Value>) -> Option<&Value> {
    content?
        .as_object()?
        .iter()
        .find_map(|(media, value)| (media.contains("json") && value.is_object()).then_some(value))
}

impl<'a> Doc<'a> {
    /// [`bad_scalar`], less a `date` example the source writes as a plain
    /// timestamp.
    fn bad_scalar(&self, schema: &Value, value: &Value) -> bool {
        bad_scalar(schema, value) && !self.plain.contains(&std::ptr::from_ref(value))
    }

    pub(super) fn resolve(&self, mut node: &'a Value) -> Option<&'a Value> {
        for _ in 0..20 {
            let Some(reference) = str_of(node, "$ref") else {
                return Some(node);
            };
            node = yaml_pointer(self.root, reference.strip_prefix('#')?)?;
        }
        None
    }

    pub(super) fn operations(&self) -> Vec<Operation<'a>> {
        let mut operations = Vec::new();
        let Some(paths) = self.root.get("paths").and_then(Value::as_object) else {
            return operations;
        };
        for (route, item) in paths {
            let route = route.as_str();
            for method in METHODS {
                if let Some(op) = item.get(method) {
                    if op.is_object() && !ignored_reference_node(op) {
                        operations.push(Operation {
                            route,
                            method,
                            item,
                            op,
                        });
                    }
                }
            }
        }
        operations
    }

    /// The operation's `2XX` responses, resolved, in status-code order.
    fn successes(&self, operation: &Operation<'a>) -> Vec<(String, &'a Value)> {
        let mut successes: Vec<(String, &'a Value)> = operation
            .op
            .get("responses")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
            .filter_map(|(code, response)| {
                let code = code.clone();
                (code.len() == 3 && code.starts_with('2'))
                    .then(|| Some((code, self.resolve(response)?)))?
            })
            .collect();
        successes.sort_by(|left, right| left.0.cmp(&right.0));
        successes
    }

    /// The JSON media of the first success response: the one Fern pairs with the
    /// endpoint's examples (a second `2XX` is never measured to be read).
    pub(super) fn response_media(&self, operation: &Operation<'a>) -> Option<&'a Value> {
        let (_, response) = self.successes(operation).into_iter().next()?;
        json_media(response.get("content"))
    }

    pub(super) fn request_media(&self, operation: &Operation<'a>) -> Option<&'a Value> {
        let body = self.resolve(operation.op.get("requestBody")?)?;
        json_media(body.get("content"))
    }

    /// A version header and an ordinary parameter cannot own the same header.
    fn version_header_redeclared(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        let header = crate::openapi::refusal_version_header(self.root)?;
        self.parameters(operation)
            .into_iter()
            .find_map(|parameter| {
                (str_of(parameter, "in") == Some("header")
                    && str_of(parameter, "name") == Some(header)
                    && parameter.get("required").and_then(document_boolean) == Some(true))
                .then(|| {
                    (
                        Class::VersionHeaderRedeclaredAsParameter,
                        format!("header {header} conflicts with version header"),
                    )
                })
            })
    }

    /// Fern checks the path header's example against the operation override's
    /// default. Restrict this refusal to distinct declared string defaults.
    fn header_default_override(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        let inherited = operation.item.get("parameters")?.as_array()?;
        let local = operation.op.get("parameters")?.as_array()?;
        for parameter in inherited {
            let Some(parameter) = self.resolve(parameter) else {
                continue;
            };
            if str_of(parameter, "in") != Some("header")
                || parameter.get("required").and_then(document_boolean) != Some(true)
            {
                continue;
            }
            let Some(name) = str_of(parameter, "name") else {
                continue;
            };
            let Some(default) = parameter
                .get("schema")
                .and_then(|schema| str_of(schema, "default"))
            else {
                continue;
            };
            for replacement in local {
                let Some(replacement) = self.resolve(replacement) else {
                    continue;
                };
                if str_of(replacement, "in") == Some("header")
                    && str_of(replacement, "name") == Some(name)
                    && replacement
                        .get("schema")
                        .and_then(|schema| str_of(schema, "default"))
                        .is_some_and(|value| value != default)
                {
                    return Some((
                        Class::HeaderDefaultDiffersAcrossOperations,
                        format!("header {name} operation default overrides path default"),
                    ));
                }
            }
        }
        None
    }

    fn parameters(&self, operation: &Operation<'a>) -> Vec<&'a Value> {
        [operation.item, operation.op]
            .into_iter()
            .filter_map(|node| node.get("parameters").and_then(Value::as_array))
            .flatten()
            .filter_map(|parameter| self.resolve(parameter))
            .collect()
    }

    /// Every schema reachable from `schema` through `$ref`s, compositions,
    /// properties (only required ones when `required_only`), items and map
    /// values, each visited once; the first `visit` answer wins.
    fn reach(
        &self,
        schema: &'a Value,
        required_only: bool,
        visit: &mut dyn FnMut(&'a Value) -> Option<String>,
    ) -> Option<String> {
        let mut seen = HashSet::new();
        self.reach_from(
            schema,
            required_only,
            Descent::Everywhere,
            visit,
            &mut seen,
            0,
        )
    }

    /// [`Self::reach`], but never past the members of an object that declares
    /// `additionalProperties: true`: that object is still visited, while its
    /// properties, items and map values are not.
    fn reach_closed(
        &self,
        schema: &'a Value,
        visit: &mut dyn FnMut(&'a Value) -> Option<String>,
    ) -> Option<String> {
        let mut seen = HashSet::new();
        self.reach_from(
            schema,
            false,
            Descent::ClosedObjectsOnly,
            visit,
            &mut seen,
            0,
        )
    }

    fn reach_from(
        &self,
        schema: &'a Value,
        required_only: bool,
        descent: Descent,
        visit: &mut dyn FnMut(&'a Value) -> Option<String>,
        seen: &mut HashSet<*const Value>,
        depth: usize,
    ) -> Option<String> {
        if depth > 40 {
            return None;
        }
        let schema = self.resolve(schema)?;
        if !schema.is_object() || !seen.insert(std::ptr::from_ref(schema)) {
            return None;
        }
        if let Some(found) = visit(schema) {
            return Some(found);
        }
        for key in ["allOf", "oneOf", "anyOf"] {
            for member in schema
                .get(key)
                .and_then(Value::as_array)
                .into_iter()
                .flatten()
            {
                if let Some(found) =
                    self.reach_from(member, required_only, descent, visit, seen, depth + 1)
                {
                    return Some(found);
                }
            }
        }
        if descent == Descent::ClosedObjectsOnly
            && schema.get("additionalProperties") == Some(&Value::Bool(true))
        {
            return None;
        }
        let required = required_names(schema);
        for (name, property) in schema
            .get("properties")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
        {
            if required_only && !required.contains(&name.as_str()) {
                continue;
            }
            if let Some(found) =
                self.reach_from(property, required_only, descent, visit, seen, depth + 1)
            {
                return Some(found);
            }
        }
        for key in ["items", "additionalProperties"] {
            if let Some(child) = schema.get(key).filter(|child| child.is_object()) {
                if let Some(found) =
                    self.reach_from(child, required_only, descent, visit, seen, depth + 1)
                {
                    return Some(found);
                }
            }
        }
        None
    }

    /// A tagged operation answering a `$ref`'d JSON object, with an optional
    /// header whose schema `$ref`s a component Fern cannot fill from the header's
    /// name: Fern's example passes the header its own name, then validates it
    /// against the component (Intercom's `Intercom-Version`, General
    /// Translation's `gt-api-version`). An untagged operation, a tag equal to the
    /// `operationId`, an `x-fern-sdk-*` grouping, a required header, an inline
    /// schema, a query or path parameter, a response with no JSON body or a
    /// string body, and a plain string component are each measured accepted; a
    /// declared example or default does not help.
    fn header_name_fallback(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        let op = operation.op;
        let tag = op
            .get("tags")
            .and_then(Value::as_array)
            .and_then(|tags| tags.first())?;
        if tag.as_str() == str_of(op, "operationId")
            || op
                .as_object()
                .is_some_and(|mapping| mapping.keys().any(|key| key.starts_with("x-fern-sdk")))
        {
            return None;
        }
        let body = self.response_media(operation)?.get("schema")?;
        if str_of(body, "$ref").is_none() || !self.resolve(body).is_some_and(object_or_untyped) {
            return None;
        }
        for parameter in self.parameters(operation) {
            if str_of(parameter, "in") != Some("header")
                || parameter.get("required").and_then(document_boolean) == Some(true)
            {
                continue;
            }
            let Some(schema) = parameter.get("schema") else {
                continue;
            };
            if str_of(schema, "$ref").is_none() {
                continue;
            }
            let (Some(target), Some(name)) = (self.resolve(schema), str_of(parameter, "name"))
            else {
                continue;
            };
            let detail = format!("header {name}");
            if is_type(target, "string") {
                if let Some(values) = target.get("enum").and_then(Value::as_array) {
                    if !values.iter().any(|value| value.as_str() == Some(name)) {
                        return Some((Class::ExampleNotEnumValue, detail));
                    }
                    continue;
                }
            }
            if is_type(target, "integer")
                || (is_type(target, "string") && str_of(target, "format") == Some("date"))
            {
                return Some((Class::ExampleTypeMismatch, detail));
            }
        }
        None
    }

    /// An object extending (`allOf`) a `nullable` object with required
    /// properties, while adding properties (its own, or another member's),
    /// anywhere under the first success response: Fern's example of it omits the
    /// parent's required properties, so the check reports them missing whatever
    /// example the document writes, nullable child or not. A non-nullable
    /// parent, a parent without `required` and an `allOf` that adds no
    /// properties are each measured accepted. So is one reached only through
    /// an object declaring `additionalProperties: true`, whose members Fern's
    /// example does not fill in (plaid's `Warning.cause`; the variants are
    /// `docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-nullable-error-extension/`).
    fn nullable_parent_example(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        let schema = self.response_media(operation)?.get("schema")?;
        self.reach_closed(schema, &mut |node| {
            let members = node.get("allOf").and_then(Value::as_array)?;
            let adds = non_empty_mapping(node.get("properties"))
                || members.iter().any(|member| {
                    !self.nullable_parent(member)
                        && self
                            .resolve(member)
                            .is_some_and(|member| non_empty_mapping(member.get("properties")))
                });
            if !adds {
                return None;
            }
            members.iter().find_map(|member| {
                let reference = str_of(member, "$ref")?;
                self.nullable_parent(member)
                    .then(|| format!("response extends nullable {reference}"))
            })
        })
        .map(|detail| (Class::ExampleMissingRequiredProperty, detail))
    }

    /// An inline JSON request body with its own `properties` and an `allOf`
    /// `$ref` parent, where an own `readOnly` property shadows a property the
    /// parent requires: Fern's request example omits the readOnly property yet
    /// validates against the parent's `required`
    /// (bodies-responses/inline-body-readonly-own-overlap). Measured refused
    /// with the request body required or not; the same shadow over an
    /// optional parent property generates.
    fn read_only_shadows_required_parent(
        &self,
        operation: &Operation<'a>,
    ) -> Option<(Class, String)> {
        let schema = self.request_media(operation)?.get("schema")?;
        let properties = schema.get("properties")?.as_object()?;
        let members = schema.get("allOf")?.as_array()?;
        properties.iter().find_map(|(name, property)| {
            let name = name.as_str();
            if property.get("readOnly").and_then(document_boolean) != Some(true) {
                return None;
            }
            members.iter().find_map(|member| {
                let reference = str_of(member, "$ref")?;
                let parent = self.resolve(member)?;
                (parent
                    .get("properties")
                    .is_some_and(|properties| properties.get(name).is_some())
                    && required_names(parent).contains(&name))
                .then(|| {
                    (
                        Class::ExampleMissingRequiredProperty,
                        format!(
                            "request property {name:?} is readOnly but required by {reference}"
                        ),
                    )
                })
            })
        })
    }

    /// A discriminated `oneOf`/`anyOf` under the first success response whose
    /// `$ref`'d member restates the discriminant inline while a grandparent
    /// reached through two `allOf` `$ref`s requires it: Fern's example of the
    /// member drops the discriminant yet validates against the required
    /// grandparent (Palo Alto's `ApplicationItem` → `CustomApplication` →
    /// `BaseApplicationWithUrls` → `BaseApplication`). A parent one level up,
    /// no discriminator and a member that does not restate the discriminant are
    /// each measured accepted.
    fn discriminant_required_by_grandparent(
        &self,
        operation: &Operation<'a>,
    ) -> Option<(Class, String)> {
        let schema = self.response_media(operation)?.get("schema")?;
        self.reach(schema, false, &mut |node| {
            let discriminant = node
                .get("discriminator")
                .and_then(|d| str_of(d, "propertyName"))?;
            let members = node
                .get("oneOf")
                .or_else(|| node.get("anyOf"))
                .and_then(Value::as_array)?;
            members.iter().find_map(|member| {
                let reference = str_of(member, "$ref")?;
                let parents = self.resolve(member)?.get("allOf")?.as_array()?;
                let restated = parents.iter().any(|parent| {
                    str_of(parent, "$ref").is_none()
                        && parent
                            .get("properties")
                            .is_some_and(|properties| properties.get(discriminant).is_some())
                });
                let grandparent_requires = parents.iter().any(|parent| {
                    str_of(parent, "$ref").is_some()
                        && self
                            .resolve(parent)
                            .and_then(|parent| parent.get("allOf"))
                            .and_then(Value::as_array)
                            .is_some_and(|grandparents| {
                                grandparents.iter().any(|grandparent| {
                                    str_of(grandparent, "$ref").is_some()
                                        && self.resolve(grandparent).is_some_and(|grandparent| {
                                            required_names(grandparent).contains(&discriminant)
                                        })
                                })
                            })
                });
                (restated && grandparent_requires)
                    .then(|| format!("response member {reference} discriminant {discriminant}"))
            })
        })
        .map(|detail| (Class::ExampleMissingRequiredProperty, detail))
    }

    /// A `$ref` to a `nullable` object that requires properties.
    fn nullable_parent(&self, member: &'a Value) -> bool {
        str_of(member, "$ref").is_some()
            && self.resolve(member).is_some_and(|parent| {
                parent.get("nullable").and_then(document_boolean) == Some(true)
                    && object_or_untyped(parent)
                    && !required_names(parent).is_empty()
            })
    }

    /// A schema-level scalar example Fern assembles into the endpoint's example
    /// and then rejects (see [`bad_scalar`]): anywhere under a first success
    /// response that writes no media example, under the required properties of a
    /// request body that writes none (an optional one is left out), and on a
    /// query, path or header parameter.
    fn schema_scalar_example(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        let mut visit = |node: &'a Value| {
            let example = node.get("example")?;
            (scalar(example) && self.bad_scalar(node, example))
                .then(|| format!("example {}", literal(example)))
        };
        let unexampled =
            |media: &&'a Value| media.get("example").is_none() && media.get("examples").is_none();
        if let Some(schema) = self
            .response_media(operation)
            .filter(unexampled)
            .and_then(|media| media.get("schema"))
        {
            if let Some(detail) = self.reach(schema, false, &mut visit) {
                return Some((Class::ExampleTypeMismatch, format!("response {detail}")));
            }
        }
        if let Some(schema) = self
            .request_media(operation)
            .filter(unexampled)
            .and_then(|media| media.get("schema"))
        {
            if let Some(detail) = self.reach(schema, true, &mut visit) {
                return Some((Class::ExampleTypeMismatch, format!("request {detail}")));
            }
        }
        self.parameters(operation)
            .into_iter()
            .find_map(|parameter| {
                if !matches!(str_of(parameter, "in"), Some("query" | "path" | "header")) {
                    return None;
                }
                let schema = self.resolve(parameter.get("schema")?)?;
                let example = parameter.get("example").or_else(|| schema.get("example"))?;
                (scalar(example) && self.bad_scalar(schema, example)).then(|| {
                    (
                        Class::ExampleTypeMismatch,
                        format!(
                            "parameter {} example {}",
                            str_of(parameter, "name").unwrap_or_default(),
                            literal(example)
                        ),
                    )
                })
            })
    }

    /// The measured event-stream response boundary: fractional schema examples
    /// on integers, including optional response properties. Request properties
    /// keep their separate required-only traversal above.
    fn event_stream_integer_example(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        let (_, response) = self.successes(operation).into_iter().next()?;
        let media = response.get("content")?.get("text/event-stream")?;
        if media.get("example").is_some() || media.get("examples").is_some() {
            return None;
        }
        self.reach(media.get("schema")?, false, &mut |node| {
            let example = node.get("example")?;
            (is_type(node, "integer") && example.is_number() && !is_integral(example))
                .then(|| format!("response example {}", literal(example)))
        })
        .map(|detail| (Class::ExampleTypeMismatch, detail))
    }

    /// The first written media example of the first success response and of the
    /// request body, walked through object properties and array items to a
    /// rejected scalar (see [`bad_scalar`]). Fern lets a written example's
    /// unexpected, missing, non-enum or wrong-kind values through, so only these
    /// are judged.
    fn media_scalar_example(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        [
            ("response", self.response_media(operation)),
            ("request", self.request_media(operation)),
        ]
        .into_iter()
        .find_map(|(side, media)| {
            let media = media?;
            let schema = media.get("schema")?;
            let example = match media.get("example") {
                Some(example) => example,
                None => {
                    let first = media.get("examples")?.as_object()?.values().next()?;
                    self.resolve(first)?.get("value")?
                }
            };
            self.written_scalar(schema, example, 0)
                .map(|detail| (Class::ExampleTypeMismatch, format!("{side} {detail}")))
        })
    }

    fn written_scalar(&self, schema: &'a Value, value: &Value, depth: usize) -> Option<String> {
        if depth > 40 {
            return None;
        }
        let schema = self.resolve(schema)?;
        match value {
            // An `allOf` lends its members' properties (Zoom's `dashboardMeetings`).
            Value::Object(fields) => fields.iter().find_map(|(name, field)| {
                let name = name.as_str();
                let property = std::iter::once(schema)
                    .chain(
                        schema
                            .get("allOf")
                            .and_then(Value::as_array)
                            .into_iter()
                            .flatten()
                            .filter_map(|member| self.resolve(member)),
                    )
                    .find_map(|owner| owner.get("properties")?.get(name))?;
                self.written_scalar(property, field, depth + 1)
            }),
            Value::Array(items) => {
                let item_schema = schema.get("items").filter(|items| items.is_object())?;
                items
                    .iter()
                    .find_map(|item| self.written_scalar(item_schema, item, depth + 1))
            }
            _ => (scalar(value) && self.bad_scalar(schema, value))
                .then(|| format!("example {}", literal(value))),
        }
    }

    /// A request body declaring `properties` beside a `oneOf`/`anyOf` whose two
    /// or more object members Fern reads as discriminated (they share a
    /// single-value enum property): Fern takes an object property both declare
    /// from the members, so a written request example nesting a key no member
    /// declares there is unexpected, whatever the top level declares (Moffin's
    /// `serviceQueries.renapoCURP` against its members' `renapoCurp`). Measured
    /// accepted: a single member, members without the shared enum, no
    /// top-level `properties`, and a key some member declares.
    fn shadowed_union_property(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        let media = self.request_media(operation)?;
        let schema = self.resolve(media.get("schema")?)?;
        let top = schema.get("properties").and_then(Value::as_object)?;
        let members = schema
            .get("oneOf")
            .or_else(|| schema.get("anyOf"))
            .and_then(Value::as_array)?;
        if !super::type_not_defined::inferred_discriminant(self.root, members) {
            return None;
        }
        let mut written: Vec<(String, &Value)> = Vec::new();
        if let Some(value) = media.get("example") {
            written.push(("example".to_owned(), value));
        }
        for (name, example) in media
            .get("examples")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
        {
            if let (name, Some(value)) = (name.as_str(), self.resolve(example)?.get("value")) {
                written.push((format!("examples/{name}"), value));
            }
        }
        for (property, _) in top {
            let property = property.as_str();
            let Some(declared) = self.member_object_keys(members, property) else {
                continue;
            };
            if declared.is_empty() {
                continue;
            }
            for (name, value) in &written {
                let Some(keys) = value.get(property).and_then(Value::as_object) else {
                    continue;
                };
                if let Some(key) = keys.keys().find(|key| !declared.contains(key)) {
                    return Some((
                        Class::ExampleUnexpectedProperty,
                        format!(
                            "request {name} {property}.{}",
                            literal(&Value::String(key.clone()))
                        ),
                    ));
                }
            }
        }
        None
    }

    /// The property names the union members' object declarations of
    /// `property` give, or `None` when a member declares it as anything but a
    /// closed object of named properties.
    fn member_object_keys(&self, members: &'a [Value], property: &str) -> Option<Vec<&'a String>> {
        let mut declared = Vec::new();
        for member in members {
            let Some(nested) = self
                .resolve(member)?
                .get("properties")
                .and_then(|properties| properties.get(property))
            else {
                continue;
            };
            let nested = self.resolve(nested)?;
            if has_composition(nested)
                || nested
                    .get("additionalProperties")
                    .is_some_and(|value| document_boolean(value) != Some(false))
            {
                return None;
            }
            declared.extend(nested.get("properties").and_then(Value::as_object)?.keys());
        }
        Some(declared)
    }

    /// `x-fern-examples`, which Fern validates in full: each entry's response
    /// body against the first success response, its request against the JSON
    /// request body and its query parameters against theirs.
    fn fern_examples(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        let entries = operation.op.get("x-fern-examples")?.as_array()?;
        let response = self
            .response_media(operation)
            .and_then(|media| media.get("schema"));
        let request = self
            .request_media(operation)
            .and_then(|media| media.get("schema"));
        let queries: Vec<(&str, &'a Value)> = self
            .parameters(operation)
            .into_iter()
            .filter(|parameter| str_of(parameter, "in") == Some("query"))
            .filter_map(|parameter| Some((str_of(parameter, "name")?, parameter.get("schema")?)))
            .collect();
        for entry in entries {
            if let (Some(schema), Some(body)) = (
                response,
                entry
                    .get("response")
                    .and_then(|response| response.get("body")),
            ) {
                if let Some((class, detail)) = self.validate(schema, body, 0) {
                    return Some((class, format!("x-fern-examples response {detail}")));
                }
            }
            if let (Some(schema), Some(body)) = (request, entry.get("request")) {
                if let Some((class, detail)) = self.validate(schema, body, 0) {
                    return Some((class, format!("x-fern-examples request {detail}")));
                }
            }
            for (name, value) in entry
                .get("query-parameters")
                .and_then(Value::as_object)
                .into_iter()
                .flatten()
            {
                let Some(schema) = queries
                    .iter()
                    .find(|(query, _)| *query == name.as_str())
                    .map(|(_, schema)| *schema)
                else {
                    continue;
                };
                if let Some((class, detail)) = self.validate(schema, value, 0) {
                    return Some((class, format!("x-fern-examples query {detail}")));
                }
            }
        }
        None
    }

    /// A map or list written as the media-level `example` of a `4XX`/`5XX`
    /// JSON response whose schema is a plain string: Fern validates it against
    /// the error's string type (agatha-budget writes a map of named examples
    /// there). Fern's error type is one per status code across the document, so
    /// this is judged only where every JSON body declared for the code is a
    /// plain string; Webflow's object error examples, whose enum values the same
    /// validation would reject, are accepted. A schema-level example there, and
    /// the same map under a success response, are measured accepted.
    fn error_examples(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        operation
            .op
            .get("responses")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
            .find_map(|(code, response)| {
                let code = code.clone();
                if code.len() != 3 || !(code.starts_with('4') || code.starts_with('5')) {
                    return None;
                }
                let media = json_media(self.resolve(response)?.get("content"))?;
                let example = media.get("example")?;
                let schema = self.resolve(media.get("schema")?)?;
                (matches!(example, Value::Object(_) | Value::Array(_))
                    && plain_string(schema)
                    && self.error_bodies(&code).all(plain_string))
                .then(|| {
                    (
                        Class::ExampleTypeMismatch,
                        format!("response {code} example {}", literal(example)),
                    )
                })
            })
    }

    /// A written example that is no object, media-level or named, of a `4xx`/`5xx`
    /// JSON response (a range like `4XX` included) whose schema is an object:
    /// measured at Fern CLI 5.163.1 / fern-python-sdk 5.41.3, `fern check` and
    /// `fern generate` refuse it with `Expected example to be an object`
    /// (`error-*-string-example` probes; Gumlet's JSON-in-a-string `401`
    /// examples). An object example there generates, and so does any example
    /// once another operation declares the code with no body or another schema
    /// (`error-response-*-sibling` controls; Jira's `403`s): Fern's one error
    /// type for the code then validates none.
    fn non_object_error_examples(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        operation
            .op
            .get("responses")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
            .find_map(|(code, response)| {
                if code.len() != 3 || !(code.starts_with('4') || code.starts_with('5')) {
                    return None;
                }
                let media = json_media(self.resolve(response)?.get("content"))?;
                let schema = self.resolve(media.get("schema")?)?;
                if !(is_type(schema, "object")
                    || (schema.get("type").is_none() && schema.get("properties").is_some()))
                    || has_composition(schema)
                    || !self
                        .error_body_schemas(code)
                        .all(|body| body.is_some_and(|body| std::ptr::eq(body, schema)))
                {
                    return None;
                }
                let named = media
                    .get("examples")
                    .and_then(Value::as_object)
                    .into_iter()
                    .flatten()
                    .filter_map(|(name, example)| {
                        Some((
                            format!("examples/{name}"),
                            self.resolve(example)?.get("value")?,
                        ))
                    });
                std::iter::once(("example".to_owned(), media.get("example")))
                    .filter_map(|(name, value)| Some((name, value?)))
                    .chain(named)
                    .find(|(_, value)| !value.is_object() && !value.is_null())
                    .map(|(name, value)| {
                        (
                            Class::ExampleTypeMismatch,
                            format!("response {code} {name} {}", literal(value)),
                        )
                    })
            })
    }

    /// A written example, media-level or named, of a `4xx`/`5xx` JSON response
    /// whose schema is a `oneOf`/`anyOf` of two or more `$ref`'d objects with no
    /// discriminator, written or inferred: Fern validates it against that
    /// undiscriminated union, accepting it when any member does and otherwise
    /// reporting the first member's errors. Kibana's detections API writes the
    /// `400` example `{message: ["Duplicate tags …"], status_code: 400}` against
    /// `oneOf [PlatformErrorResponse, SiemErrorResponse]`, and the certified pair
    /// (Fern CLI 5.216.0) refuses it with the first member's missing `error` and
    /// `statusCode`. Judged, as [`Self::non_object_error_examples`] is, only
    /// where every operation declaring the code declares this same body, and
    /// only for the outcomes [`Self::validate`] judges: a member it cannot judge
    /// accepts the example.
    fn union_error_examples(&self, operation: &Operation<'a>) -> Option<(Class, String)> {
        operation
            .op
            .get("responses")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
            .find_map(|(code, response)| {
                if code.len() != 3 || !(code.starts_with('4') || code.starts_with('5')) {
                    return None;
                }
                let media = json_media(self.resolve(response)?.get("content"))?;
                let schema = self.resolve(media.get("schema")?)?;
                if ["discriminator", "allOf", "properties"]
                    .iter()
                    .any(|key| schema.get(*key).is_some())
                {
                    return None;
                }
                let members = schema
                    .get("oneOf")
                    .or_else(|| schema.get("anyOf"))
                    .and_then(Value::as_array)?;
                let objects = members.len() >= 2
                    && members.iter().all(|member| {
                        str_of(member, "$ref").is_some()
                            && self.resolve(member).is_some_and(|member| {
                                is_type(member, "object") && !has_composition(member)
                            })
                    });
                if !objects
                    || super::type_not_defined::inferred_discriminant(self.root, members)
                    || !self
                        .error_body_schemas(code)
                        .all(|body| body.is_some_and(|body| body == schema))
                {
                    return None;
                }
                let named = media
                    .get("examples")
                    .and_then(Value::as_object)
                    .into_iter()
                    .flatten()
                    .filter_map(|(name, example)| {
                        Some((
                            format!("examples/{name}"),
                            self.resolve(example)?.get("value")?,
                        ))
                    });
                std::iter::once(("example".to_owned(), media.get("example")))
                    .filter_map(|(name, value)| Some((name, value?)))
                    .chain(named)
                    .filter(|(_, value)| !value.is_null())
                    .find_map(|(name, value)| {
                        let mut verdicts =
                            members.iter().map(|member| self.validate(member, value, 0));
                        let (class, detail) = verdicts.next()??;
                        verdicts.all(|verdict| verdict.is_some()).then(|| {
                            (
                                class,
                                format!("response {code} {name} first member {detail}"),
                            )
                        })
                    })
            })
    }

    /// A written object example, media-level or named, of a `4xx`/`5xx` JSON
    /// response whose schema is a plain object, validated against that schema:
    /// Fern checks each against the code's one error type. The Iceberg REST
    /// catalog's `406` wraps its example in an `error` its schema does not
    /// declare, so the required `message`, `type` and `code` are missing, and
    /// Merenda's `401` example gives a message its enum does not list. Judged, as
    /// [`Self::non_object_error_examples`] is, only where every operation
    /// declaring the code declares this same body.
    ///
    /// A property the schema does not declare is no fault of the document: JSON
    /// Schema admits it unless `additionalProperties` is `false`. `undeclared`
    /// says whether it counts, as it does to Fern.
    fn object_error_example(
        &self,
        operation: &Operation<'a>,
        undeclared: Undeclared,
    ) -> Option<(Class, String)> {
        operation
            .op
            .get("responses")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
            .find_map(|(code, response)| {
                if code.len() != 3 || !(code.starts_with('4') || code.starts_with('5')) {
                    return None;
                }
                let media = json_media(self.resolve(response)?.get("content"))?;
                let schema = self.resolve(media.get("schema")?)?;
                if !object_or_untyped(schema)
                    || schema.get("properties").is_none()
                    || has_composition(schema)
                    || !self
                        .error_body_schemas(code)
                        .all(|body| body.is_some_and(|body| std::ptr::eq(body, schema)))
                {
                    return None;
                }
                self.written_examples(media)
                    .into_iter()
                    .filter(|(_, value)| value.is_object())
                    .find_map(|(name, value)| {
                        let (class, detail) = self.validate_as(schema, value, 0, undeclared)?;
                        Some((class, format!("response {code} {name} {detail}")))
                    })
            })
    }

    /// The first error example with a property its schema does not declare.
    pub(super) fn undeclared_error_example(&self) -> Option<String> {
        self.operations().into_iter().find_map(|operation| {
            let (_, detail) = self.object_error_example(&operation, Undeclared::Refused)?;
            Some(format!(
                "{} {detail} is a property its schema does not declare",
                operation.element()
            ))
        })
    }

    /// The examples a media type writes: its `example`, then each of its
    /// `examples`, by the name a refusal gives it.
    fn written_examples(&self, media: &'a Value) -> Vec<(String, &'a Value)> {
        let named = media
            .get("examples")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
            .filter_map(|(name, example)| {
                Some((
                    format!("examples/{name}"),
                    self.resolve(example)?.get("value")?,
                ))
            });
        media
            .get("example")
            .map(|value| ("example".to_owned(), value))
            .into_iter()
            .chain(named)
            .collect()
    }

    /// The JSON body schema of every operation's response for one error status
    /// code, `None` where that response declares none.
    fn error_body_schemas(&self, code: &str) -> impl Iterator<Item = Option<&'a Value>> + '_ {
        if let Some(bodies) = self.error_bodies.borrow().get(code) {
            return bodies.clone().into_iter();
        }
        let bodies: Vec<Option<&'a Value>> = self
            .operations()
            .into_iter()
            .filter_map(|operation| {
                let responses = operation.op.get("responses")?.as_object()?;
                let response = responses.iter().find(|(key, _)| key.as_str() == code)?.1;
                Some(
                    json_media(self.resolve(response)?.get("content"))
                        .and_then(|media| media.get("schema"))
                        .and_then(|schema| self.resolve(schema)),
                )
            })
            .collect();
        self.error_bodies
            .borrow_mut()
            .insert(code.to_owned(), bodies.clone());
        bodies.into_iter()
    }

    /// Every JSON body schema the document declares for one error status code:
    /// the resolved bodies of [`Self::error_body_schemas`].
    fn error_bodies(&self, code: &str) -> impl Iterator<Item = &'a Value> + '_ {
        self.error_body_schemas(code).flatten()
    }

    /// Fern's validation of a written `x-fern-examples` value, judged only for
    /// the measured outcomes: a missing required property (checked first), an
    /// undeclared property of a closed object, a non-object for an object, a
    /// string outside a string enum, a non-string for a string, a non-integer for
    /// an integer and a non-date for a `date`. A composition, a `null` and every other type pass unjudged.
    fn validate(&self, schema: &'a Value, value: &Value, depth: usize) -> Option<(Class, String)> {
        self.validate_as(schema, value, depth, Undeclared::Refused)
    }

    /// [`Self::validate`], an undeclared property judged as `undeclared` says.
    fn validate_as(
        &self,
        schema: &'a Value,
        value: &Value,
        depth: usize,
        undeclared: Undeclared,
    ) -> Option<(Class, String)> {
        if depth > 40 || value.is_null() {
            return None;
        }
        let schema = self.resolve(schema)?;
        if has_composition(schema) || schema.get("not").is_some() {
            return None;
        }
        if is_type(schema, "string") {
            if let Some(values) = schema.get("enum").and_then(Value::as_array) {
                let text = value.as_str()?;
                return (!values.iter().any(|member| member.as_str() == Some(text)))
                    .then(|| (Class::ExampleNotEnumValue, literal(value)));
            }
            let Some(text) = value.as_str() else {
                return Some((Class::ExampleTypeMismatch, literal(value)));
            };
            return (str_of(schema, "format") == Some("date")
                && !is_date(text)
                && !self.plain.contains(&std::ptr::from_ref(value)))
            .then(|| (Class::ExampleTypeMismatch, literal(value)));
        }
        if is_type(schema, "integer") {
            return (!is_integral(value)).then(|| (Class::ExampleTypeMismatch, literal(value)));
        }
        if is_type(schema, "array") {
            let item_schema = schema.get("items").filter(|items| items.is_object())?;
            return value
                .as_array()?
                .iter()
                .find_map(|item| self.validate_as(item_schema, item, depth + 1, undeclared));
        }
        let properties = schema.get("properties").and_then(Value::as_object);
        if !(is_type(schema, "object") || (schema.get("type").is_none() && properties.is_some())) {
            return None;
        }
        let Some(fields) = value.as_object() else {
            // Fern reads an empty list as no example of the object, and refuses
            // any other value (`error-example-empty-list` control).
            let read_as_none = value.as_array().is_some_and(Vec::is_empty);
            return (!read_as_none).then(|| (Class::ExampleTypeMismatch, literal(value)));
        };
        if let Some(missing) = required_names(schema)
            .into_iter()
            .find(|name| !fields.contains_key(*name))
        {
            return Some((Class::ExampleMissingRequiredProperty, missing.to_owned()));
        }
        let closed = match undeclared {
            Undeclared::Refused => schema
                .get("additionalProperties")
                .is_none_or(|value| document_boolean(value) == Some(false)),
            Undeclared::Allowed => false,
        };
        for (name, field) in fields {
            match properties.and_then(|properties| properties.get(name)) {
                Some(property) => {
                    if let Some(found) = self.validate_as(property, field, depth + 1, undeclared) {
                        return Some(found);
                    }
                }
                None if closed => {
                    return Some((Class::ExampleUnexpectedProperty, name.as_str().to_owned()));
                }
                None => {}
            }
        }
        None
    }

    fn component_schemas(&self) -> Vec<(&'a str, &'a Value)> {
        self.root
            .get("components")
            .and_then(|components| components.get("schemas"))
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
            .map(|(key, schema)| (key.as_str(), schema))
            .collect()
    }

    /// The first operation whose first success response reaches `target`.
    fn response_reaching(&self, target: &Value) -> Option<String> {
        self.operations().into_iter().find_map(|operation| {
            let schema = self.response_media(&operation)?.get("schema")?;
            self.reach(schema, false, &mut |node| {
                std::ptr::eq(node, target).then(String::new)
            })
            .map(|_| {
                format!(
                    "{} {}",
                    operation.method.to_ascii_uppercase(),
                    operation.route
                )
            })
        })
    }

    /// A component object an operation answers, with a property that a later
    /// component of the same class name lacks: Fern keeps the later declaration
    /// and validates its example of the earlier one against it (Flagsmith's
    /// `Identity` beside `_Identity`, which has no `environment`). crozier gives
    /// each component its own class, so this is only Fern's limit (#991).
    pub(super) fn colliding_component(&self) -> Option<String> {
        let components = self.component_schemas();
        let classes = class_names(&components);
        for (index, (key, schema)) in components.iter().enumerate() {
            let later = components[index + 1..]
                .iter()
                .zip(&classes[index + 1..])
                .rfind(|(_, class)| **class == classes[index]);
            let Some(((winner_key, winner), _)) = later else {
                continue;
            };
            let closed = object_or_untyped(winner)
                && !has_composition(winner)
                && winner
                    .get("additionalProperties")
                    .is_none_or(|value| document_boolean(value) == Some(false));
            if !closed || has_composition(schema) {
                continue;
            }
            let Some(kept) = winner.get("properties").and_then(Value::as_object) else {
                continue;
            };
            let lost = schema
                .get("properties")
                .and_then(Value::as_object)
                .into_iter()
                .flatten()
                .find(|(name, _)| !kept.contains_key(name.as_str()));
            if let (Some((name, _)), Some(element)) = (lost, self.response_reaching(schema)) {
                return Some(format!(
                    "{element} answers components/schemas/{key}, whose property {name:?} \
                     {winner_key} of the same class name lacks"
                ));
            }
        }
        None
    }

    /// A component object's inline property schema named (owner + property)
    /// like a component object declared after it: that component is the one
    /// type, and Fern's example of the inline schema, reached from a response, is
    /// validated against it. An inline `anyOf`/`oneOf` led by a plain string
    /// gives the property's name as a string (Stripe's `subscription.schedule`
    /// against `subscription_schedule`: a type mismatch), as an inline string
    /// enum gives a value (devopness's `CredentialProvider.type` against
    /// `CredentialProviderType`); an inline object is
    /// judged as [`collision_class`] judges a component (Storecove's
    /// `PurchaseInvoice.payment_means` against `PurchaseInvoicePaymentMeans`). A
    /// colliding component declared first, a string component, a union led by
    /// its object member and an unreached owner are measured not to refuse
    /// this way.
    fn colliding_property(&self) -> Option<(Class, String)> {
        let components = self.component_schemas();
        let classes = class_names(&components);
        for (index, (key, owner)) in components.iter().enumerate() {
            for (property, schema) in owner
                .get("properties")
                .and_then(Value::as_object)
                .into_iter()
                .flatten()
            {
                let property = property.as_str();
                if str_of(schema, "$ref").is_some() {
                    continue;
                }
                let name = format!("{}{}", classes[index], crate::naming::class_name(property));
                let Some(((winner_key, winner), _)) = components[index + 1..]
                    .iter()
                    .zip(&classes[index + 1..])
                    .find(|(_, other)| **other == name)
                else {
                    continue;
                };
                if !object_or_untyped(winner)
                    || has_composition(winner)
                    || winner.get("enum").is_some()
                {
                    continue;
                }
                let inline_enum = is_type(schema, "string") && schema.get("enum").is_some();
                let class = if string_led_union(schema) || inline_enum {
                    (winner.get("properties").is_some()
                        || winner.get("additionalProperties").is_some())
                    .then_some(Class::ExampleTypeMismatch)
                } else if object_or_untyped(schema)
                    && !has_composition(schema)
                    && non_empty_mapping(schema.get("properties"))
                {
                    collision_class(schema, winner)
                } else {
                    None
                };
                let Some(class) = class else {
                    continue;
                };
                if let Some(element) = self.response_reaching(owner) {
                    return Some((
                        class,
                        format!(
                            "{element} components/schemas/{key}/properties/{property} collides with {winner_key}"
                        ),
                    ));
                }
            }
        }
        None
    }

    /// A component object's inline `oneOf`/`anyOf` property over two or more
    /// `$ref`s, with no discriminator written or inferred, named (owner +
    /// property) like a closed component object declared after it: that
    /// component takes the name, as crozier's own type of the property does, and
    /// Fern's response example of the union is the example of its first member
    /// that carries one, validated against the component. Judged only where the
    /// first member itself writes a scalar `example` (so it is the member Fern
    /// picks): a required property of the component it lacks is missing, else
    /// an `example`d plain string it declares and the component does not is
    /// unexpected — Box's `Event.source`, `oneOf [User, EventSource]`, beside
    /// the later `EventSource`, which the certified pair (Fern CLI 5.216.0)
    /// refuses with `Unexpected property "id"`, `"name"`, `"login"`, ….
    fn union_taken_by_component(&self) -> Option<(Class, String)> {
        let components = self.component_schemas();
        let classes = class_names(&components);
        for (index, (key, owner)) in components.iter().enumerate() {
            for (property, schema) in owner
                .get("properties")
                .and_then(Value::as_object)
                .into_iter()
                .flatten()
            {
                let property = property.as_str();
                let Some(members) = schema
                    .get("oneOf")
                    .or_else(|| schema.get("anyOf"))
                    .and_then(Value::as_array)
                else {
                    continue;
                };
                let referenced: Vec<&Value> = members
                    .iter()
                    .filter(|member| !is_type(member, "null"))
                    .collect();
                if str_of(schema, "$ref").is_some()
                    || schema.get("discriminator").is_some()
                    || referenced.len() < 2
                    || referenced
                        .iter()
                        .any(|member| str_of(member, "$ref").is_none())
                    || super::type_not_defined::inferred_discriminant(self.root, members)
                {
                    continue;
                }
                let name = format!("{}{}", classes[index], crate::naming::class_name(property));
                let Some(((winner_key, winner), _)) = components[index + 1..]
                    .iter()
                    .zip(&classes[index + 1..])
                    .find(|(_, other)| **other == name)
                else {
                    continue;
                };
                let Some(theirs) = winner.get("properties").and_then(Value::as_object) else {
                    continue;
                };
                if !object_or_untyped(winner)
                    || has_composition(winner)
                    || winner.get("enum").is_some()
                    || winner
                        .get("additionalProperties")
                        .is_some_and(|value| document_boolean(value) != Some(false))
                {
                    continue;
                }
                let Some(first) = self.resolve(referenced[0]) else {
                    continue;
                };
                if !object_or_untyped(first) || first.get("enum").is_some() {
                    continue;
                }
                let own = self.flattened_properties(first);
                let exampled = |property: &Value| property.get("example").is_some_and(scalar);
                if !own.iter().any(|(_, property)| exampled(property)) {
                    continue;
                }
                let class = if required_names(winner)
                    .into_iter()
                    .any(|name| !own.iter().any(|(own, _)| *own == name))
                {
                    Class::ExampleMissingRequiredProperty
                } else if own.iter().any(|(name, property)| {
                    !theirs.contains_key(*name) && plain_string(property) && exampled(property)
                }) {
                    Class::ExampleUnexpectedProperty
                } else {
                    continue;
                };
                if let Some(element) = self.response_reaching(owner) {
                    return Some((
                        class,
                        format!(
                            "{element} components/schemas/{key}/properties/{property} collides with {winner_key}"
                        ),
                    ));
                }
            }
        }
        None
    }

    /// The properties Fern's example of `schema` carries: its own, then each
    /// `allOf` member's in order, an earlier declaration of a name winning.
    fn flattened_properties(&self, schema: &'a Value) -> Vec<(&'a str, &'a Value)> {
        fn collect<'a>(
            doc: &Doc<'a>,
            schema: &'a Value,
            found: &mut Vec<(&'a str, &'a Value)>,
            depth: usize,
        ) {
            if depth > 20 {
                return;
            }
            for (name, property) in schema
                .get("properties")
                .and_then(Value::as_object)
                .into_iter()
                .flatten()
            {
                if !found.iter().any(|(seen, _)| *seen == name.as_str()) {
                    found.push((name.as_str(), property));
                }
            }
            for member in schema
                .get("allOf")
                .and_then(Value::as_array)
                .into_iter()
                .flatten()
            {
                if let Some(member) = doc.resolve(member) {
                    collect(doc, member, found, depth + 1);
                }
            }
        }
        let mut found = Vec::new();
        collect(self, schema, &mut found, 0);
        found
    }

    /// A component `oneOf`/`anyOf` of two or more inline objects that Fern reads
    /// as discriminated (each carries one property whose only value is a string,
    /// a distinct one per member), whose first member's required inline object
    /// property is named (variant + property) like a later variant. Fern names
    /// each variant `{union}{value}`, so the later variant takes the property's
    /// name, as crozier's own type of the property does, and Fern's response
    /// example, built from the first variant, validates the property's example
    /// against that variant, judged as [`collision_class`] judges a component.
    /// Vercel's v0 `MessageStreamEvent`: its `message` variant's `usage` is
    /// `MessageStreamEventMessageUsage`, the name of its `message.usage`
    /// variant, and the certified pair (Fern CLI 5.216.0) refuses the stream's
    /// example with `Example is missing required property
    /// "response.body.usage.id"`. Reached from a first success response's JSON
    /// or event-stream body.
    fn variant_property_taken_by_variant(&self) -> Option<(Class, String)> {
        for (key, owner) in self.component_schemas() {
            let Some(members) = owner
                .get("oneOf")
                .or_else(|| owner.get("anyOf"))
                .and_then(Value::as_array)
            else {
                continue;
            };
            if owner.get("discriminator").is_some()
                || owner.get("properties").is_some()
                || members.len() < 2
                || members.iter().any(|member| {
                    str_of(member, "$ref").is_some()
                        || !is_type(member, "object")
                        || has_composition(member)
                })
            {
                continue;
            }
            let Some(values) = inline_tag_values(members) else {
                continue;
            };
            let union = crate::naming::class_name(key);
            let names: Vec<String> = values
                .iter()
                .map(|value| format!("{union}{}", crate::ir::discriminant_class_name(value)))
                .collect();
            let first = &members[0];
            let required = required_names(first);
            for (property, schema) in first
                .get("properties")
                .and_then(Value::as_object)
                .into_iter()
                .flatten()
            {
                let property = property.as_str();
                if str_of(schema, "$ref").is_some()
                    || !required.contains(&property)
                    || !object_or_untyped(schema)
                    || has_composition(schema)
                    || !non_empty_mapping(schema.get("properties"))
                {
                    continue;
                }
                let name = format!("{}{}", names[0], crate::naming::class_name(property));
                let Some(winner) = names[1..]
                    .iter()
                    .position(|variant| *variant == name)
                    .map(|index| &members[index + 1])
                else {
                    continue;
                };
                let Some(class) = collision_class(schema, winner) else {
                    continue;
                };
                if let Some(element) = self.response_or_stream_reaching(owner) {
                    return Some((
                        class,
                        format!(
                            "{element} components/schemas/{key} variant property {property} collides with variant {name}"
                        ),
                    ));
                }
            }
        }
        None
    }

    /// [`Self::response_reaching`] over the first success response's JSON body
    /// or, failing that, its `text/event-stream` body.
    fn response_or_stream_reaching(&self, target: &Value) -> Option<String> {
        self.operations().into_iter().find_map(|operation| {
            let (_, response) = self.successes(&operation).into_iter().next()?;
            let content = response.get("content");
            let media = json_media(content).or_else(|| content?.get("text/event-stream"))?;
            self.reach(media.get("schema")?, false, &mut |node| {
                std::ptr::eq(node, target).then(String::new)
            })
            .map(|_| {
                format!(
                    "{} {}",
                    operation.method.to_ascii_uppercase(),
                    operation.route
                )
            })
        })
    }

    /// A component object whose `allOf` of `$ref`s declares one property twice:
    /// as a plain string in an earlier member that both requires it and names
    /// it its `discriminator.propertyName`, and as a string enum in a later
    /// member. Fern's example of the object takes each property from the
    /// earliest member declaring it, so the property's example is the string's
    /// (its `example`, else the property's name), and Fern validates it against
    /// the enum. Bosch Rexroth's networkmanager v1.12.2 `TaskPing`, `allOf
    /// [Task, TaskPing_allOf]` with `Task` discriminating on and requiring
    /// `action` and `TaskPing_allOf.action` `enum: [ping]`, is refused by the
    /// certified pair (Fern CLI 5.216.0) with `"action" is not a valid example
    /// for this enum`. Each condition is held by a document the pair generates:
    /// the same document's v1.10.3 and v1.9.1, whose `Task` discriminates on
    /// `action` but requires nothing; the `union-inheritance` measurement's
    /// `KilnPlate`, whose `PlateBase` requires `plateType` with no
    /// discriminator; and the `type-lowering` measurement's `GroomingTask`, the
    /// same without a discriminator, reached through a mapped union. Reached
    /// from a first success response's JSON body.
    fn shadowed_member_enum(&self) -> Option<(Class, String)> {
        for (key, owner) in self.component_schemas() {
            let Some(members) = owner.get("allOf").and_then(Value::as_array) else {
                continue;
            };
            if !object_or_untyped(owner)
                || members.len() < 2
                || members
                    .iter()
                    .any(|member| str_of(member, "$ref").is_none())
            {
                continue;
            }
            let Some(resolved) = members
                .iter()
                .map(|member| self.resolve(member))
                .collect::<Option<Vec<&Value>>>()
            else {
                continue;
            };
            let own = owner.get("properties").and_then(Value::as_object);
            for (index, earlier) in resolved.iter().enumerate() {
                for (property, declared) in earlier
                    .get("properties")
                    .and_then(Value::as_object)
                    .into_iter()
                    .flatten()
                {
                    let property = property.as_str();
                    if own.is_some_and(|own| own.contains_key(property))
                        || str_of(declared, "$ref").is_some()
                        || !plain_string(declared)
                        || !required_names(earlier).contains(&property)
                        || earlier
                            .get("discriminator")
                            .and_then(|discriminator| str_of(discriminator, "propertyName"))
                            != Some(property)
                    {
                        continue;
                    }
                    let example = str_of(declared, "example").unwrap_or(property);
                    let shadowed = resolved[index + 1..].iter().find_map(|later| {
                        let enum_declared = later.get("properties")?.get(property)?;
                        let values = enum_declared.get("enum")?.as_array()?;
                        (str_of(enum_declared, "$ref").is_none()
                            && is_type(enum_declared, "string")
                            && values.iter().all(Value::is_string)
                            && !values.iter().any(|value| value.as_str() == Some(example)))
                        .then_some(())
                    });
                    if shadowed.is_none() {
                        continue;
                    }
                    if let Some(element) = self.response_reaching(owner) {
                        return Some((
                            Class::ExampleNotEnumValue,
                            format!(
                                "{element} components/schemas/{key} property {property} example {} shadows a later member's enum",
                                literal(&Value::String(example.to_owned()))
                            ),
                        ));
                    }
                }
            }
        }
        None
    }

    /// A scalar component named like an inline object property of a component
    /// declared after it: the inline object takes the name, so every reference
    /// to the scalar is that object, and Fern's example of the scalar (its
    /// `example`, else a sample) is not an object — PeerTube's `UserRole`
    /// integer enum against `User.role`. An unreferenced scalar is measured
    /// accepted.
    fn scalar_taken_by_inline_object(&self) -> Option<(Class, String)> {
        let components = self.component_schemas();
        for (index, (key, scalar)) in components.iter().enumerate() {
            if !["integer", "number", "string", "boolean"]
                .iter()
                .any(|ty| is_type(scalar, ty))
                || has_composition(scalar)
            {
                continue;
            }
            let name = crate::naming::class_name(key);
            let Some((owner_key, property)) =
                components[index + 1..]
                    .iter()
                    .find_map(|(owner_key, owner)| {
                        owner
                            .get("properties")
                            .and_then(Value::as_object)?
                            .iter()
                            .find_map(|(property, schema)| {
                                let property = property.as_str();
                                (str_of(schema, "$ref").is_none()
                                    && object_or_untyped(schema)
                                    && !has_composition(schema)
                                    && non_empty_mapping(schema.get("properties"))
                                    && format!(
                                        "{}{}",
                                        crate::naming::class_name(owner_key),
                                        crate::naming::class_name(property)
                                    ) == name)
                                    .then_some((*owner_key, property))
                            })
                    })
            else {
                continue;
            };
            if let Some(element) = self.response_reaching(scalar) {
                return Some((
                    Class::ExampleTypeMismatch,
                    format!(
                        "{element} components/schemas/{key} collides with components/schemas/{owner_key}/properties/{property}"
                    ),
                ));
            }
        }
        None
    }

    /// An object whose `allOf` holds a `oneOf` of `$ref`'d members, one of which
    /// declares an inline string enum property: Fern names that enum after the
    /// `allOf` owner (owner + property), so a string enum component of that name
    /// declared after the owner takes it, and Fern's example — the inline enum's
    /// first value, whatever `example` is written — is validated against the
    /// component's values (Alpaca's `Activity` with `TradeActivity.type` against
    /// `ActivityType`).
    fn merged_member_enum(&self) -> Option<(Class, String)> {
        let components = self.component_schemas();
        let classes = class_names(&components);
        for (index, (key, owner)) in components.iter().enumerate() {
            let members = owner
                .get("allOf")
                .and_then(Value::as_array)
                .into_iter()
                .flatten()
                .filter_map(|member| member.get("oneOf").and_then(Value::as_array))
                .flatten()
                .filter(|member| str_of(member, "$ref").is_some())
                .filter_map(|member| self.resolve(member));
            for member in members {
                for (property, schema) in member
                    .get("properties")
                    .and_then(Value::as_object)
                    .into_iter()
                    .flatten()
                {
                    let (property, Some(first)) = (
                        property.as_str(),
                        schema
                            .get("enum")
                            .and_then(Value::as_array)
                            .and_then(|values| values.first())
                            .and_then(Value::as_str),
                    ) else {
                        continue;
                    };
                    if str_of(schema, "$ref").is_some() || !is_type(schema, "string") {
                        continue;
                    }
                    let name = format!("{}{}", classes[index], crate::naming::class_name(property));
                    let Some(((winner_key, _), _)) = components[index + 1..]
                        .iter()
                        .zip(&classes[index + 1..])
                        .find(|((_, winner), other)| {
                            **other == name
                                && is_type(winner, "string")
                                && winner.get("enum").and_then(Value::as_array).is_some_and(
                                    |values| {
                                        !values.iter().any(|value| value.as_str() == Some(first))
                                    },
                                )
                        })
                    else {
                        continue;
                    };
                    if let Some(element) = self.response_reaching(owner) {
                        return Some((
                            Class::ExampleNotEnumValue,
                            format!(
                                "{element} components/schemas/{key} member property {property} collides with {winner_key}"
                            ),
                        ));
                    }
                }
            }
        }
        None
    }
}

/// The tag each inline object member of a union carries: the first property of
/// the first member whose only value is a string (`enum` of one, or `const`)
/// in every member, with a distinct value per member (members tagged alike
/// leave Fern's union plain). `None` without such a property.
fn inline_tag_values(members: &[Value]) -> Option<Vec<&str>> {
    fn single(property: &Value) -> Option<&str> {
        match property.get("enum") {
            Some(values) => {
                let values = values.as_array()?;
                (values.len() == 1).then(|| values[0].as_str())?
            }
            None => property.get("const")?.as_str(),
        }
    }
    let first = members.first()?.get("properties")?.as_object()?;
    first.iter().find_map(|(name, property)| {
        single(property)?;
        let values: Vec<&str> = members
            .iter()
            .map(|member| single(member.get("properties")?.get(name)?))
            .collect::<Option<_>>()?;
        let distinct: HashSet<&str> = values.iter().copied().collect();
        (distinct.len() == values.len()).then_some(values)
    })
}

/// `type: string` with no enum, format or composition.
fn plain_string(schema: &Value) -> bool {
    is_type(schema, "string")
        && schema.get("enum").is_none()
        && schema.get("format").is_none()
        && !has_composition(schema)
}

/// An inline `anyOf`/`oneOf` led by a plain string, with at least two members
/// besides `{type: 'null'}`. Fern reads a union whose only other member is the
/// null type as the optional string it is, a type of no name of its own, so it
/// takes no colliding name (`nullable-string-union-collision` control; RS-Server's
/// `Item.collection` beside `ItemCollection`); a null member beside two others
/// leaves the union named (`nullable-string-union-collision` probe).
fn string_led_union(schema: &Value) -> bool {
    schema
        .get("anyOf")
        .or_else(|| schema.get("oneOf"))
        .and_then(Value::as_array)
        .filter(|members| {
            members
                .iter()
                .filter(|member| !is_type(member, "null"))
                .count()
                >= 2
        })
        .is_some_and(|members| {
            let first = &members[0];
            is_type(first, "string")
                && str_of(first, "$ref").is_none()
                && first.get("enum").is_none()
                && first.get("format").is_none()
        })
}

/// Whether an example's property its closed schema does not declare is a
/// violation: always one to Fern, never one to JSON Schema.
#[derive(Clone, Copy, PartialEq, Eq)]
enum Undeclared {
    Refused,
    Allowed,
}

/// Which members a reach walk enters after visiting an object.
#[derive(Clone, Copy, PartialEq, Eq)]
enum Descent {
    /// Every property, item and map value.
    Everywhere,
    /// None of an object declaring `additionalProperties: true`.
    ClosedObjectsOnly,
}

/// Fern's example of `loser` (an object, or an enum, below), validated against the
/// closed object `winner` that took its name: a required property of the winner the loser
/// lacks is missing (reported first, as Fern reports it); otherwise a plain
/// string property the winner lacks is unexpected (Fern's response example
/// fills a string with its name; other property kinds are not measured).
fn collision_class(loser: &Value, winner: &Value) -> Option<Class> {
    // Two enums: Fern's example of the earlier one is its first value, which
    // the later declaration must list (`Mode: [WALK, CYCLE]` beside
    // `mode: [CYCLE]` is refused, measured for the document-acceptance area's
    // crozier-refuses-type-name-collision; one keeping every earlier value is
    // never-compared-type-name-collision's measured generation).
    if let (Some(own), Some(theirs)) = (
        loser.get("enum").and_then(Value::as_array),
        winner.get("enum").and_then(Value::as_array),
    ) {
        return own
            .first()
            .is_some_and(|first| !theirs.contains(first))
            .then_some(Class::ExampleNotEnumValue);
    }
    let own = loser.get("properties").and_then(Value::as_object)?;
    let theirs = winner.get("properties").and_then(Value::as_object)?;
    if winner
        .get("additionalProperties")
        .is_some_and(|value| document_boolean(value) != Some(false))
        || has_composition(winner)
    {
        return None;
    }
    if required_names(winner)
        .into_iter()
        .any(|name| !own.contains_key(name))
    {
        return Some(Class::ExampleMissingRequiredProperty);
    }
    own.iter()
        .any(|(name, property)| {
            !theirs.contains_key(name)
                && str_of(property, "$ref").is_none()
                && is_type(property, "string")
                && property.get("enum").is_none()
                && !has_composition(property)
        })
        .then_some(Class::ExampleUnexpectedProperty)
}

fn required_names(schema: &Value) -> Vec<&str> {
    schema
        .get("required")
        .and_then(Value::as_array)
        .into_iter()
        .flatten()
        .filter_map(Value::as_str)
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;

    fn yaml(text: &str) -> Value {
        crate::yaml::from_str(text).unwrap()
    }

    #[test]
    fn an_error_example_is_judged_only_where_its_code_has_one_body_throughout() {
        let class = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/example-type-mismatch");
        let verdict = |shape: &str| {
            let text = std::fs::read_to_string(class.join(shape)).unwrap();
            first_violation_in(&yaml(&text), &text).map(|(class, _)| class.id())
        };
        for probe in [
            "error-response-string-example-probe.yml",
            "error-response-two-string-examples-probe.yml",
            "error-response-one-of-two-string-examples-probe.yml",
        ] {
            assert_eq!(verdict(probe), Some("example-type-mismatch"), "{probe}");
        }
        for control in [
            "error-response-bodiless-sibling-control.yml",
            "error-response-other-schema-sibling-control.yml",
        ] {
            assert_eq!(verdict(control), None, "{control}");
        }
    }

    #[test]
    fn an_earlier_enum_whose_first_value_the_later_drops_collides() {
        let verdict = |earlier: &str, later: &str| {
            collision_class(&yaml(earlier), &yaml(later)).map(Class::id)
        };
        assert_eq!(
            verdict(
                "{type: string, enum: [WALK, CYCLE]}",
                "{type: string, enum: [CYCLE]}"
            ),
            Some("example-not-enum-value")
        );
        assert_eq!(
            verdict(
                "{type: string, enum: [HAND, DROP]}",
                "{type: string, enum: [HAND, DROP, LOCKER]}"
            ),
            None
        );
    }

    #[test]
    fn a_string_union_whose_only_other_member_is_null_takes_no_colliding_name() {
        let class = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/example-type-mismatch");
        let shape = |name: &str| yaml(&std::fs::read_to_string(class.join(name)).unwrap());
        let collision = |name: &str| {
            let root = shape(name);
            Doc {
                root: &root,
                plain: HashSet::new(),
                error_bodies: std::cell::RefCell::default(),
            }
            .colliding_property()
            .map(|(class, detail)| (class.id(), detail))
        };
        let refused = Some((
            "example-type-mismatch",
            "GET /probe components/schemas/subscription/properties/schedule collides with \
             subscription_schedule"
                .to_owned(),
        ));
        assert_eq!(collision("string-union-collision-probe.yml"), refused);
        assert_eq!(
            collision("nullable-string-union-collision-probe.yml"),
            refused
        );
        assert_eq!(
            collision("nullable-string-union-collision-control.yml"),
            None
        );
        assert_eq!(
            collision("union-collision-declared-first-control.yml"),
            None
        );

        let schedule = |root: &Value| {
            root["components"]["schemas"]["subscription"]["properties"]["schedule"].clone()
        };
        assert!(string_led_union(&schedule(&shape(
            "nullable-string-union-collision-probe.yml"
        ))));
        assert!(!string_led_union(&schedule(&shape(
            "nullable-string-union-collision-control.yml"
        ))));
        // The null member leads: the union is not string-led, as before.
        assert!(!string_led_union(&yaml(
            "anyOf: [{type: 'null'}, {type: string}, {type: integer}]"
        )));
    }

    /// The text of each node [`plain_timestamps`] finds in `text`, sorted.
    fn plain_texts(text: &str) -> Vec<String> {
        fn visit(node: &Value, plain: &HashSet<*const Value>, found: &mut Vec<String>) {
            if plain.contains(&std::ptr::from_ref(node)) {
                found.push(node.as_str().unwrap_or_default().to_owned());
            }
            match node {
                Value::Object(fields) => fields.values().for_each(|v| visit(v, plain, found)),
                Value::Array(items) => items.iter().for_each(|v| visit(v, plain, found)),
                _ => {}
            }
        }
        let root = yaml(text);
        let mut found = Vec::new();
        visit(&root, &plain_timestamps(&root, text), &mut found);
        found.sort_unstable();
        found
    }

    #[test]
    fn a_date_example_written_as_a_plain_timestamp_is_no_string_fern_rejects() {
        assert_eq!(
            plain_texts(
                "a:\n  example: 2019-09-15T02:06:58.147Z\n  b: [1706-01-17 00:00:00, x]\n  \
                 l:\n    - 2006-01-02T15:04:05+00:00 # comment\n  c: \"2001-02-03T04:05:06Z\"\n  \
                 d: '2001-02-03T04:05:07Z'\n  e: 2001-02-03T04:05:08Zsuffix\n  \
                 # example: 2001-02-03T04:05:09Z\n  f: x # g: 2001-02-03T04:05:10Z\n  \
                 h: |\n    example: 2001-02-03T04:05:11Z\n  i: 'a # b' # j: 2001-02-03T04:05:12Z\n  \
                 k: \"text: 2001-02-03T04:05:13Z\"\n  m: [\"x\", '2001-02-03T04:05:14Z']\n"
            ),
            [
                "1706-01-17 00:00:00",
                "2006-01-02T15:04:05+00:00",
                "2019-09-15T02:06:58.147Z"
            ]
        );
        // The class probe quotes its datetime; the control writes it plain.
        let class = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/example-type-mismatch");
        let verdict = |shape: &str| {
            let text = std::fs::read_to_string(class.join(shape)).unwrap();
            first_violation_in(&yaml(&text), &text).map(|(class, _)| class.id())
        };
        assert_eq!(verdict("probe.yml"), Some("example-type-mismatch"));
        assert_eq!(verdict("unquoted-date-example-control.yml"), None);
    }

    #[test]
    fn a_quoted_date_example_is_refused_beside_a_plain_copy_of_its_text() {
        // The probe's quoted example, with the same text written plain in a
        // vendor extension elsewhere: each occurrence is judged by its own style.
        let class = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/example-type-mismatch");
        let probe = std::fs::read_to_string(class.join("probe.yml")).unwrap();
        let mixed = probe.replace(
            "info:\n  title: probe\n",
            "info:\n  x-released: 2006-01-02T15:04:05+00:00\n  title: probe\n",
        );
        assert_ne!(mixed, probe);
        let root = yaml(&mixed);
        assert_eq!(
            first_violation_in(&root, &mixed).map(|(class, detail)| (class.id(), detail)),
            first_violation_in(&yaml(&probe), &probe).map(|(class, detail)| (class.id(), detail)),
        );
        assert_eq!(
            first_violation_in(&root, &mixed).map(|(class, _)| class.id()),
            Some("example-type-mismatch")
        );
        // The plain copy is the one occurrence found, and the quoted example is not.
        let plain = plain_timestamps(&root, &mixed);
        assert!(plain.contains(&std::ptr::from_ref(&root["info"]["x-released"])));
        let example = &root["components"]["schemas"]["Thing"]["properties"]["born"]["example"];
        assert!(!plain.contains(&std::ptr::from_ref(example)));
        // Written plain, the example itself is accepted, beside the other copy too.
        let unquoted = mixed.replace(
            "example: \"2006-01-02T15:04:05+00:00\"",
            "example: 2006-01-02T15:04:05+00:00",
        );
        assert_ne!(unquoted, mixed);
        assert_eq!(
            first_violation_in(&yaml(&unquoted), &unquoted).map(|(_, detail)| detail),
            None
        );
    }

    #[test]
    fn a_quoted_example_overriding_a_merged_plain_one_is_still_refused() {
        // YAML merge precedence: a mapping's own key wins over every `<<`
        // source, wherever it is written, so the occurrence that lands is the
        // explicit quoted example and Fern rejects it.
        let class = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/example-type-mismatch");
        let probe = std::fs::read_to_string(class.join("probe.yml")).unwrap();
        let quoted = "          example: \"2006-01-02T15:04:05+00:00\"\n";
        assert!(probe.contains(quoted));
        let with_defaults = probe.replace(
            "info:\n  title: probe\n",
            "info:\n  x-defaults: &defaults {example: 2006-01-02T15:04:05+00:00}\n  title: probe\n",
        );
        let merge = "          <<: *defaults\n";
        for (placement, text) in [
            (
                "after <<",
                with_defaults.replace(quoted, &format!("{merge}{quoted}")),
            ),
            (
                "before <<",
                with_defaults.replace(quoted, &format!("{quoted}{merge}")),
            ),
        ] {
            assert_ne!(text, with_defaults, "{placement}");
            let root = yaml(&text);
            let example = &root["components"]["schemas"]["Thing"]["properties"]["born"]["example"];
            assert_eq!(example, "2006-01-02T15:04:05+00:00", "{placement}");
            assert!(
                !plain_timestamps(&root, &text).contains(&std::ptr::from_ref(example)),
                "{placement}: the explicit quoted example was exempted"
            );
            assert_eq!(
                first_violation_in(&root, &text).map(|(class, detail)| (class.id(), detail)),
                Some((
                    "example-type-mismatch",
                    "GET /probe response example \"2006-01-02T15:04:05+00:00\"".to_owned()
                )),
                "{placement}"
            );
        }
    }

    #[test]
    fn a_plain_timestamp_after_a_repaired_scalar_is_still_found() {
        // The parser refuses `note`'s continuation at its key's column; the
        // document is read repaired, and so are its plain timestamps.
        let text = "thing:\n  note: \"one\n  two\"\n  at: 2001-02-03T04:05:06Z\n  quoted: '2001-02-03T04:05:06Z'\n";
        let root = yaml(text);
        assert_eq!(root["thing"]["note"], "one two");
        let plain = plain_timestamps(&root, text);
        assert!(plain.contains(&std::ptr::from_ref(&root["thing"]["at"])));
        assert!(!plain.contains(&std::ptr::from_ref(&root["thing"]["quoted"])));
        // A document neither read can repair keeps what was read before its error.
        let broken = "at: 2001-02-03T04:05:06Z\nlater: [\n";
        assert_eq!(
            plain_timestamp_paths(broken),
            (vec![vec!["at".to_owned()]], false)
        );
    }

    #[test]
    fn of_two_merge_sources_the_first_supplies_a_key_both_hold() {
        let text = "quoted: &quoted {at: '2001-02-03T04:05:06Z'}\n\
                    plain: &plain {at: 2001-02-03T04:05:06Z, other: 2001-02-03T04:05:07Z}\n\
                    quoted_first:\n  <<: [*quoted, *plain]\n\
                    plain_first:\n  <<: [*plain, *quoted]\n";
        let root = yaml(text);
        let plain = plain_timestamps(&root, text);
        let at = |path: &str| plain.contains(&std::ptr::from_ref(root.pointer(path).unwrap()));
        assert!(!at("/quoted_first/at"));
        assert!(at("/quoted_first/other"));
        assert!(at("/plain_first/at"));
        assert!(at("/plain_first/other"));
    }

    #[test]
    fn an_aliased_or_merged_plain_timestamp_is_plain_where_it_lands() {
        let text = "base: &base {at: 2001-02-03T04:05:06Z, note: x}\n\
                    one: &one 2001-02-03T04:05:07Z\n\
                    copy: *one\n\
                    merged:\n  <<: *base\n  own: '2001-02-03T04:05:08Z'\n\
                    listed:\n  <<: [*base]\n\
                    items: [x, 2001-02-03T04:05:09Z]\n";
        let root = yaml(text);
        let plain = plain_timestamps(&root, text);
        for path in [
            "/base/at",
            "/one",
            "/copy",
            "/merged/at",
            "/listed/at",
            "/items/1",
        ] {
            let node = root
                .pointer(path)
                .unwrap_or_else(|| panic!("{path} parses"));
            assert!(plain.contains(&std::ptr::from_ref(node)), "{path}");
        }
        let own = root.pointer("/merged/own").unwrap();
        assert!(!plain.contains(&std::ptr::from_ref(own)));
        assert_eq!(plain.len(), 6);
    }

    #[test]
    fn a_required_property_beside_a_definitions_member_is_no_unexpected_property() {
        // Measured at Fern CLI 5.163.1 / fern-python-sdk 5.41.3: Fern follows an
        // `allOf` member referenced into a component's own `definitions`, so
        // these shapes (and CommunityToolkit Datasync's `KitchenSink`) generate.
        let class = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/example-unexpected-property");
        for shape in [
            "definitions-member-control.yml",
            "definitions-member-direct-control.yml",
            "definitions-open-member-control.yml",
        ] {
            let root = yaml(&std::fs::read_to_string(class.join(shape)).unwrap());
            assert_eq!(
                first_violation(&root).map(|(_, detail)| detail),
                None,
                "{shape}"
            );
        }
        // The class's probe is still refused.
        let probe = yaml(&std::fs::read_to_string(class.join("probe.yml")).unwrap());
        assert!(
            matches!(
                first_violation(&probe),
                Some((Class::ExampleUnexpectedProperty, _))
            ),
            "{:?}",
            first_violation(&probe).map(|(_, detail)| detail)
        );
    }

    #[test]
    fn a_non_object_example_of_an_object_error_body_is_a_type_mismatch() {
        let class = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("docs/fern-refusals/example-type-mismatch");
        let verdict = |shape: &str| {
            first_violation(&yaml(&std::fs::read_to_string(class.join(shape)).unwrap()))
        };
        for (shape, detail) in [
            (
                "error-named-string-example-probe.json",
                "response 401 examples/Result",
            ),
            (
                "error-media-string-example-probe.json",
                "response 401 example",
            ),
            (
                "error-range-string-example-probe.json",
                "response 4XX examples/Result",
            ),
        ] {
            let found = verdict(shape);
            assert!(
                matches!(&found, Some((Class::ExampleTypeMismatch, text)) if text.contains(detail)),
                "{shape}: {:?}",
                found.map(|(_, text)| text)
            );
        }
        assert_eq!(
            verdict("error-object-example-control.json").map(|(_, text)| text),
            None
        );
    }

    #[test]
    fn fractional_integer_response_examples_include_event_streams() {
        let root = yaml(
            r#"paths:
  /readings:
    get:
      responses:
        '200':
          description: Reading events
          content:
            text/event-stream:
              schema:
                type: object
                properties:
                  ticks: {type: integer, example: 2.5}
"#,
        );
        assert_eq!(
            first_violation(&root).map(|(class, detail)| (class.id(), detail)),
            Some((
                "example-type-mismatch",
                "GET /readings response example 2.5".to_owned()
            ))
        );
        let mut control = root.clone();
        control["paths"]["/readings"]["get"]["responses"]["200"]["content"]["text/event-stream"]
            ["schema"]["properties"]["ticks"]["example"] = serde_json::json!(2);
        assert!(first_violation(&control).is_none());
        let request = yaml(
            r#"paths:
  /readings:
    post:
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                ticks: {type: integer, example: 2.5}
      responses:
        '204': {description: Accepted}
"#,
        );
        assert!(first_violation(&request).is_none());
    }

    #[test]
    fn dates_are_judged_by_shape_and_integers_by_their_fraction() {
        assert!(is_date("2006-01-02"));
        for text in [
            "2006-01-02T15:04:05+00:00",
            "20060102",
            "2006-1-2",
            "2006-01-02 ",
        ] {
            assert!(!is_date(text), "{text}");
        }
        assert!(is_integral(&yaml("7")));
        assert!(is_integral(&yaml("7.0")));
        assert!(!is_integral(&yaml("7.5")));
        assert!(!is_integral(&yaml("'7'")));
        let integer = yaml("{type: integer}");
        assert!(bad_scalar(&integer, &yaml("7.5")));
        // A wrong-kind example is dropped at import, never checked.
        assert!(!bad_scalar(&integer, &yaml("'7.5'")));
        let date = yaml("{type: string, format: date}");
        assert!(bad_scalar(&date, &yaml("'2006-01-02T15:04:05Z'")));
        assert!(!bad_scalar(&date, &yaml("20060102")));
        assert!(!bad_scalar(
            &yaml("{type: string, format: date-time}"),
            &yaml("yesterday")
        ));
    }

    #[test]
    fn written_fern_examples_are_validated_in_full() {
        let root = yaml(
            "components:\n  schemas:\n    Thing:\n      type: object\n      required: [id]\n      \
             properties:\n        id: {type: string}\n        kind: {type: string, enum: [A]}\n",
        );
        let doc = Doc {
            root: &root,
            plain: HashSet::new(),
            error_bodies: std::cell::RefCell::default(),
        };
        let schema = yaml("{$ref: '#/components/schemas/Thing'}");
        let class = |value: &str| {
            doc.validate(&schema, &yaml(value), 0)
                .map(|(class, detail)| format!("{}: {detail}", class.id()))
        };
        assert_eq!(class("{id: a, kind: A}"), None);
        assert_eq!(
            class("{kind: A}").as_deref(),
            Some("example-missing-required-property: id")
        );
        assert_eq!(
            class("{id: a, zzz: 1}").as_deref(),
            Some("example-unexpected-property: zzz")
        );
        assert_eq!(
            class("{id: a, kind: B}").as_deref(),
            Some("example-not-enum-value: \"B\"")
        );
        assert_eq!(
            class("{id: 5}").as_deref(),
            Some("example-type-mismatch: 5")
        );
        assert_eq!(class("x").as_deref(), Some("example-type-mismatch: \"x\""));
        assert_eq!(class("null"), None);
    }

    /// An error example is read into its lists, item by item.
    #[test]
    fn an_error_example_is_judged_inside_a_list() {
        let verdict = |reasons: &str| {
            let text = format!(
                "openapi: 3.0.3\ninfo: {{title: Kilns, version: '1'}}\npaths:\n  /kilns:\n    get:\n      responses:\n        '204': {{description: ok}}\n        '400':\n          description: refused\n          content:\n            application/json:\n              schema:\n                type: object\n                properties:\n                  reasons: {{type: array, items: {{type: object, required: [code], properties: {{code: {{type: string}}}}}}}}\n              example: {{reasons: {reasons}}}\n"
            );
            first_violation_in(&yaml(&text), &text)
        };
        let (class, element) = verdict("[{code: hot}, {text: cold}]").unwrap();
        assert_eq!(class.id(), "example-missing-required-property");
        assert!(
            element.starts_with("GET /kilns response 400 example"),
            "{element}"
        );
        assert!(verdict("[{code: hot}, {code: cold}]").is_none());
    }

    /// A component loses a property to a later one of its class name only where
    /// that one is a closed object listing its properties.
    #[test]
    fn a_component_loses_properties_only_to_a_closed_object() {
        let registry = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join(
            "docs/fern-refusals/example-unexpected-property/colliding-component-key-probe.yml",
        );
        let probe = std::fs::read_to_string(registry).unwrap();
        let collides = |schema: &str| {
            let mut root = yaml(&probe);
            root["components"]["schemas"]["_Identity"] = yaml(schema);
            first_violation_in(&root, "").is_some()
        };
        assert!(collides(
            "{type: object, properties: {name: {type: string}}}"
        ));
        assert!(!collides(
            "{type: object, additionalProperties: true, properties: {name: {type: string}}}"
        ));
        assert!(!collides("{type: object}"));
        assert!(!collides("{type: string}"));
    }
}
