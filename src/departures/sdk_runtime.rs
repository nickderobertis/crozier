//! The SDK runtime departures where the certified pair's generated client
//! fails the caller before the caller's own code is at fault:
//!
//! - `escaped-type-shadowing-field` (#1080): a model field whose class
//!   attribute would shadow a type its class's annotations read is escaped
//!   (`str_`) and keeps its wire name as its alias.
//! - `multipart-datetime-part-text` (#1082): a multipart date-time part is its
//!   date-time text, not that text as a quoted JSON string.
//! - `object-path-parameter-simple-style`'s raw-client half (#1083): an
//!   exploded object path parameter asks the runtime for `name=value` pairs.
//! - `wildcard-binary-body-raw-content` (#1086): bytes for a `*/*` binary
//!   alternative beside a JSON one go out as those bytes under `*/*`.

use super::{Pair, Region};

/// The names a model field's annotation, or its class body's configuration,
/// reads from the class body's scope, and which a field of the same name
/// assigned in that body would shadow (`crate::ir::annotation_names`).
const SHADOWED: [&str; 9] = [
    "str",
    "bytes",
    "int",
    "float",
    "bool",
    "dt",
    "typing",
    "pydantic",
    "typing_extensions",
];

/// The index one past the last line of the statement opening at `start`: the
/// first line at which every bracket opened since `start` is closed, string
/// literals and comments aside.
fn statement_end(lines: &[&str], start: usize) -> Option<usize> {
    let mut depth = 0_i64;
    for (offset, line) in lines.get(start..)?.iter().enumerate() {
        let mut quote = None;
        let mut escaped = false;
        for c in line.chars() {
            if let Some(open) = quote {
                if escaped {
                    escaped = false;
                } else if c == '\\' {
                    escaped = true;
                } else if c == open {
                    quote = None;
                }
                continue;
            }
            match c {
                '"' | '\'' => quote = Some(c),
                '[' | '(' | '{' => depth += 1,
                ']' | ')' | '}' => depth -= 1,
                '#' => break,
                _ => {}
            }
        }
        if depth <= 0 {
            return Some(start + offset + 1);
        }
    }
    None
}

/// A statement's lines as one line, however ruff wrapped it: each line's text
/// joined by a space, none inside an opening or before a closing bracket, a
/// wrapped trailing comma dropped, and ruff's parenthesised `= (None)` default
/// read as `= None`.
fn canonical(lines: &[&str]) -> String {
    let mut out = String::new();
    for piece in lines.iter().map(|line| line.trim()) {
        if piece.is_empty() {
            continue;
        }
        if !out.is_empty() && !out.ends_with(['[', '(']) && !piece.starts_with([']', ')']) {
            out.push(' ');
        }
        out.push_str(piece);
    }
    out.replace(",)", ")")
        .replace(",]", "]")
        .replace(" = (None)", " = None")
}

/// Whether `name` stands in `text` as a whole name: not part of a longer
/// identifier, and not an attribute after a `.`.
fn names(text: &str, name: &str) -> bool {
    text.match_indices(name).any(|(at, _)| {
        let before = text[..at].chars().next_back();
        let after = text[at + name.len()..].chars().next();
        before.is_none_or(|c| !(c.is_ascii_alphanumeric() || c == '_' || c == '.'))
            && after.is_none_or(|c| !(c.is_ascii_alphanumeric() || c == '_'))
    })
}

/// One escaped field crozier writes: the region of its statement in crozier's
/// lines and of the statement Fern writes in its place.
fn escaped_field_regions(pair: &Pair<'_>) -> Vec<Region> {
    if !pair.rel.ends_with(".py") {
        return Vec::new();
    }
    let mut found = Vec::new();
    for start in 0..pair.crozier.len() {
        let line = pair.crozier[start];
        let trimmed = line.trim_start();
        let indent = &line[..line.len() - trimmed.len()];
        let Some((attribute, _)) = trimmed.split_once(": typing_extensions.Annotated[") else {
            continue;
        };
        let Some(name) = SHADOWED.iter().find(|name| {
            attribute
                .strip_prefix(**name)
                .is_some_and(|tail| !tail.is_empty() && tail.chars().all(|c| c == '_'))
        }) else {
            continue;
        };
        let Some(end) = statement_end(pair.crozier, start) else {
            continue;
        };
        let Some(expected) = fern_statement(&canonical(&pair.crozier[start..end]), name) else {
            continue;
        };
        let opening = format!("{indent}{name}: ");
        let nearest = (0..pair.fern.len())
            .filter(|&at| pair.fern[at].starts_with(&opening))
            .filter_map(|at| {
                let fern_end = statement_end(pair.fern, at)?;
                (canonical(&pair.fern[at..fern_end]) == expected).then_some(at..fern_end)
            })
            .min_by_key(|fern| fern.start.abs_diff(start));
        let Some(fern) = nearest else {
            continue;
        };
        if shadows(pair, name, fern.clone()) {
            found.push(Region {
                fern,
                crozier: start..end,
            });
        }
    }
    found
}

/// The statement Fern writes for crozier's canonical escaped statement
/// `canonical` of the field named `name`: `<name>: <annotation> = <default>`,
/// with `pydantic.Field(...)` where crozier's alias marker carries the
/// description. `None` where `canonical` is no such statement.
fn fern_statement(canonical: &str, name: &str) -> Option<String> {
    let (_, rest) = canonical.split_once(": typing_extensions.Annotated[")?;
    let marker = format!(", FieldMetadata(alias=\"{name}\"), pydantic.Field(alias=\"{name}\"");
    let (annotation, tail) = rest.rsplit_once(&marker)?;
    let (tail, defaulted) = match tail.strip_suffix(" = None") {
        Some(tail) => (tail, true),
        None => (tail, false),
    };
    let described = if tail == ")]" {
        false
    } else if tail.starts_with(", description=\"") && tail.ends_with("\")]") {
        true
    } else {
        return None;
    };
    let default = match (described, defaulted) {
        (true, true) => " = pydantic.Field(default=None)",
        (true, false) => " = pydantic.Field()",
        (false, true) => " = None",
        (false, false) => return None,
    };
    Some(format!("{name}: {annotation}{default}"))
}

/// Whether Fern's field `name`, at `statement`, shadows a name its class's
/// annotations read: `typing` and `pydantic`, which every model body's
/// configuration reads, or `name` named by an annotation of a field Fern writes
/// in the file, its own included.
fn shadows(pair: &Pair<'_>, name: &str, statement: std::ops::Range<usize>) -> bool {
    if matches!(name, "typing" | "pydantic") {
        return true;
    }
    let own = canonical(&pair.fern[statement]);
    let annotation = |line: &str| {
        let (attribute, rest) = line.trim_start().split_once(": ")?;
        attribute
            .chars()
            .all(|c| c.is_ascii_alphanumeric() || c == '_')
            .then_some(rest.split(" = ").next().unwrap_or(rest).to_string())
    };
    annotation(&own).is_some_and(|rest| names(&rest, name))
        || pair
            .fern
            .iter()
            .filter_map(|line| annotation(line))
            .any(|rest| names(&rest, name))
}

/// `escaped-type-shadowing-field`'s region: one escaped field's statement
/// paired with the one Fern writes for it.
pub(super) fn escaped_type_shadowing_field(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    Ok(escaped_field_regions(pair).into_iter().next())
}

/// The names a `from <dots>core.serialization import <names>` line imports.
fn serialization_import(line: &str) -> Option<Vec<&str>> {
    let (dots, names) = line
        .strip_prefix("from ")?
        .split_once("core.serialization import ")?;
    (!dots.is_empty() && dots.chars().all(|c| c == '.')).then(|| names.split(", ").collect())
}

/// `escaped-type-shadowing-field`'s import lines only crozier writes, which
/// the escaped field's annotation needs: `import typing_extensions` and the
/// `FieldMetadata` import, in a module holding such a field.
pub(super) fn escaped_type_shadowing_import(pair: &Pair<'_>, crozier: &str) -> bool {
    let needed = crozier == "import typing_extensions"
        || serialization_import(crozier).is_some_and(|names| names == ["FieldMetadata"]);
    needed && !pair.fern.contains(&crozier) && !escaped_field_regions(pair).is_empty()
}

/// `escaped-type-shadowing-field`'s import of `FieldMetadata` beside a name
/// Fern already imports from the module: crozier's line is Fern's with it
/// added.
pub(super) fn escaped_type_shadowing_import_line(
    pair: &Pair<'_>,
    fern: &str,
    crozier: &str,
) -> bool {
    let (Some(fern_names), Some(crozier_names)) =
        (serialization_import(fern), serialization_import(crozier))
    else {
        return false;
    };
    let mut expected = fern_names.clone();
    expected.push("FieldMetadata");
    expected.sort_unstable();
    !fern_names.contains(&"FieldMetadata")
        && crozier_names == expected
        && fern.split_once(" import ").map(|(module, _)| module)
            == crozier.split_once(" import ").map(|(module, _)| module)
        && !escaped_field_regions(pair).is_empty()
}

/// Whether `rel` is a generated client module making requests.
fn is_raw_client(rel: &str) -> bool {
    rel == "raw_client.py" || rel.ends_with("/raw_client.py")
}

/// The argument names crozier's raw client annotates as a date-time,
/// required or optional, in its method signatures, wrapped one to a line or
/// not.
fn datetime_arguments<'a>(lines: &[&'a str]) -> Vec<&'a str> {
    let mut found = Vec::new();
    for line in lines {
        for annotation in [": dt.datetime", ": typing.Optional[dt.datetime]"] {
            for (at, _) in line.match_indices(annotation) {
                let after = &line[at + annotation.len()..];
                if !(after.is_empty() || after.starts_with([',', ')', ' '])) {
                    continue;
                }
                let before = &line[..at];
                let start = before
                    .rfind(|c: char| !(c.is_ascii_alphanumeric() || c == '_'))
                    .map_or(0, |index| index + 1);
                if start < at {
                    found.push(&line[start..at]);
                }
            }
        }
    }
    found
}

/// The JSON encoding Fern writes for a form part named `argument`, under the
/// `json` module or its `_json` alias.
fn json_encodings(argument: &str) -> [String; 2] {
    ["json", "_json"].map(|module| format!("{module}.dumps(jsonable_encoder({argument}))"))
}

/// `multipart-datetime-part-text`: a multipart part's line in a raw client,
/// where crozier passes a date-time argument's encoded text
/// (`jsonable_encoder(taken_at)`) and Fern that text as JSON
/// (`json.dumps(jsonable_encoder(taken_at))`), every other byte the same.
pub(super) fn multipart_datetime_part_text(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    if !is_raw_client(pair.rel) || !fern.trim_start().starts_with('"') {
        return false;
    }
    datetime_arguments(pair.crozier)
        .into_iter()
        .any(|argument| {
            json_encodings(argument).iter().any(|encoded| {
                fern.contains(encoded.as_str())
                    && fern.replacen(
                        encoded.as_str(),
                        &format!("jsonable_encoder({argument})"),
                        1,
                    ) == crozier
            })
        })
}

/// Whether `line` calls the `json` module (`json.dumps(…)`, `json.loads(…)`). A
/// `json=` keyword, an `application/json` content type or a description naming
/// JSON needs no import.
/// Driven by `comparison_rules.rs`
/// `an_unused_json_import_is_explained_beside_a_mention_of_json`.
fn calls_json_module(line: &str) -> bool {
    ["json.dumps(", "json.loads("].iter().any(|call| {
        line.match_indices(call).any(|(at, _)| {
            !line[..at]
                .chars()
                .next_back()
                .is_some_and(|c| c.is_ascii_alphanumeric() || c == '_' || c == '.')
        })
    })
}

/// `multipart-datetime-part-text`'s `import json`, which Fern writes and
/// crozier, every use of it now date-time text, no longer needs: Fern's line,
/// paired with no line of crozier's at the place its neighbours meet.
pub(super) fn multipart_datetime_unused_json(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !is_raw_client(pair.rel)
        || pair.crozier.contains(&"import json")
        || pair.crozier.iter().any(|line| calls_json_module(line))
    {
        return Ok(None);
    }
    let arguments = datetime_arguments(pair.crozier);
    let uses: Vec<&&str> = pair
        .fern
        .iter()
        .filter(|line| calls_json_module(line))
        .collect();
    let every_use_a_datetime_part = !uses.is_empty()
        && uses.iter().all(|line| {
            arguments.iter().any(|argument| {
                line.contains(&format!("json.dumps(jsonable_encoder({argument}))"))
                    && !line
                        .replacen(&format!("json.dumps(jsonable_encoder({argument}))"), "", 1)
                        .contains("json.")
            })
        });
    if !every_use_a_datetime_part {
        return Ok(None);
    }
    let Some(index) = pair.fern.iter().position(|line| *line == "import json") else {
        return Ok(None);
    };
    let (Some(before), Some(after)) = (
        index.checked_sub(1).and_then(|at| pair.fern.get(at)),
        pair.fern.get(index + 1),
    ) else {
        return Ok(None);
    };
    Ok((1..pair.crozier.len())
        .find(|&at| pair.crozier[at] == *after && pair.crozier[at - 1] == *before)
        .map(|at| Region {
            fern: index..index + 1,
            crozier: at..at,
        }))
}

/// `object-path-parameter-simple-style`'s raw-client line: crozier's URL asks
/// `encode_path_param` for an exploded object (`, explode=True`) where Fern's
/// does not, every other byte the same.
pub(super) fn object_path_parameter_explode(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    const EXPLODED: &str = ", explode=True)}";
    is_raw_client(pair.rel)
        && crozier.contains("{encode_path_param(")
        && crozier.contains(EXPLODED)
        && crozier.replace(EXPLODED, ")}") == fern
}

/// Whether the source document declares a request body whose `*/*` binary
/// alternative crozier sends as raw content (#1086).
fn declares_wildcard_binary_body(pair: &Pair<'_>) -> bool {
    pair.context.source_document.as_ref().is_some_and(|source| {
        source.paths.values().any(|item| {
            item.operations().into_iter().any(|(_, operation)| {
                operation
                    .request_body
                    .as_ref()
                    .is_some_and(|body| crate::ir::wildcard_binary_beside_json(source, body))
            })
        })
    })
}

const RAW_CONTENT: &str = "            content=request,";
const WILDCARD_HEADER: &str = "                \"content-type\": \"*/*\",";

/// `wildcard-binary-body-raw-content`'s transport line: crozier sends the body
/// as `content=request` where Fern sends `json=request`, in a raw client whose
/// source declares a `*/*` binary alternative beside a JSON one, and whose
/// next lines carry that media type.
pub(super) fn wildcard_binary_transport(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    is_raw_client(pair.rel)
        && fern == "            json=request,"
        && crozier == RAW_CONTENT
        && pair.crozier.contains(&WILDCARD_HEADER)
        && declares_wildcard_binary_body(pair)
}

/// `wildcard-binary-body-raw-content`'s header lines only crozier writes, by
/// their place after the raw transport: the `headers={` opening it, the `*/*`
/// content type, and the `},` closing a block holding nothing else.
pub(super) fn wildcard_binary_header(pair: &Pair<'_>, at: usize) -> bool {
    let line = |offset: isize| {
        at.checked_add_signed(offset)
            .and_then(|index| pair.crozier.get(index))
            .copied()
    };
    let opening = || line(0) == Some("            headers={") && line(-1) == Some(RAW_CONTENT);
    let header = || {
        line(0) == Some(WILDCARD_HEADER)
            && (line(-1) == Some("            headers={") && line(-2) == Some(RAW_CONTENT))
    };
    let closing = || {
        line(0) == Some("            },")
            && line(-1) == Some(WILDCARD_HEADER)
            && line(-2) == Some("            headers={")
            && line(-3) == Some(RAW_CONTENT)
    };
    is_raw_client(pair.rel)
        && (opening() || header() || closing())
        && declares_wildcard_binary_body(pair)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn pair<'a>(
        rel: &'a str,
        fern: &'a [&'a str],
        crozier: &'a [&'a str],
        context: &'a super::super::Context,
    ) -> Pair<'a> {
        Pair {
            rel,
            fern,
            crozier,
            context,
        }
    }

    #[test]
    fn an_escaped_field_pairs_with_the_statement_fern_writes_for_it() {
        let context = super::super::Context::default();
        let fern = [
            "class Complex(UniversalBaseModel):",
            "    form: Form",
            "    str: typing.Optional[str] = pydantic.Field(default=None)",
            "    \"\"\"",
        ];
        let crozier = [
            "class Complex(UniversalBaseModel):",
            "    form: Form",
            "    str_: typing_extensions.Annotated[",
            "        typing.Optional[str],",
            "        FieldMetadata(alias=\"str\"),",
            "        pydantic.Field(alias=\"str\", description=\"The reading.\"),",
            "    ] = None",
            "    \"\"\"",
        ];
        let at = pair("types/complex_.py", &fern, &crozier, &context);
        assert_eq!(
            escaped_type_shadowing_field(&at),
            Ok(Some(Region {
                fern: 2..3,
                crozier: 2..7
            }))
        );
        assert!(escaped_type_shadowing_import(
            &at,
            "import typing_extensions"
        ));
        assert!(escaped_type_shadowing_import(
            &at,
            "from ..core.serialization import FieldMetadata"
        ));
        assert!(!escaped_type_shadowing_import(&at, "import other"));
        // A field whose name no annotation of its class reads is no departure.
        let fern = ["    bytes: typing.Optional[typing.List[int]] = None"];
        let crozier = [
            "    bytes_: typing_extensions.Annotated[typing.Optional[typing.List[int]], FieldMetadata(alias=\"bytes\"), pydantic.Field(alias=\"bytes\")] = None",
        ];
        let unshadowed = pair("types/logprob.py", &fern, &crozier, &context);
        assert_eq!(escaped_type_shadowing_field(&unshadowed), Ok(None));
        // Another annotation than Fern's is no departure either.
        let fern = ["    str: typing.Optional[int] = None"];
        let crozier = [
            "    str_: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias=\"str\"), pydantic.Field(alias=\"str\")] = None",
        ];
        let retyped = pair("types/reading.py", &fern, &crozier, &context);
        assert_eq!(escaped_type_shadowing_field(&retyped), Ok(None));
    }

    #[test]
    fn a_datetime_part_pairs_only_its_own_encoding() {
        let context = super::super::Context::default();
        let crozier = ["        taken_at: dt.datetime,", "        name: str,"];
        let at = pair("assets/raw_client.py", &[], &crozier, &context);
        assert!(multipart_datetime_part_text(
            &at,
            "                \"takenAt\": json.dumps(jsonable_encoder(taken_at)),",
            "                \"takenAt\": jsonable_encoder(taken_at),",
        ));
        assert!(!multipart_datetime_part_text(
            &at,
            "                \"name\": json.dumps(jsonable_encoder(name)),",
            "                \"name\": jsonable_encoder(name),",
        ));
        assert!(!multipart_datetime_part_text(
            &at,
            "                \"takenAt\": json.dumps(jsonable_encoder(taken_at)),",
            "                \"takenAt\": str(taken_at),",
        ));
        let one_line = [
            "        self, *, image: core.File, captured_at: dt.datetime, request_options: None",
        ];
        assert_eq!(datetime_arguments(&one_line), ["captured_at"]);
    }

    #[test]
    fn an_exploded_object_path_line_differs_only_by_its_flag() {
        let context = super::super::Context::default();
        let at = pair("probes/raw_client.py", &[], &[], &context);
        let fern = "            f\"exploded/{encode_path_param(probe_param)}\",";
        assert!(object_path_parameter_explode(
            &at,
            fern,
            "            f\"exploded/{encode_path_param(probe_param, explode=True)}\","
        ));
        assert!(!object_path_parameter_explode(
            &at,
            fern,
            "            f\"other/{encode_path_param(probe_param, explode=True)}\","
        ));
    }

    #[test]
    fn a_shadowing_field_statement_reads_through_strings_comments_and_wrapping() {
        let lines = [
            "    str_: typing_extensions.Annotated[",
            "        typing.Optional[str],  # a ] in a comment",
            "        pydantic.Field(alias=\"str\", description=\"a ( and \\\" inside\"),",
            "    ] = (None)",
            "    other: int",
        ];
        assert_eq!(statement_end(&lines, 0), Some(4));
        assert_eq!(statement_end(&lines[..2], 0), None);
        assert_eq!(statement_end(&lines, 9), None);
        assert_eq!(
            canonical(&["    x: typing.List[", "        int,", "    ] = (None)", ""]),
            "x: typing.List[int] = None"
        );
        assert!(names("typing.Optional[str]", "str"));
        assert!(!names("typing.Optional[strings]", "str"));
        assert!(!names("self.str", "str"));
    }

    #[test]
    fn fern_writes_each_defaulted_or_described_shadowing_field_its_own_way() {
        let marker = ", FieldMetadata(alias=\"int\"), pydantic.Field(alias=\"int\"";
        let plain =
            format!("int_: typing_extensions.Annotated[typing.Optional[int]{marker})] = None");
        assert_eq!(
            fern_statement(&plain, "int").as_deref(),
            Some("int: typing.Optional[int] = None")
        );
        let described =
            format!("int_: typing_extensions.Annotated[int{marker}, description=\"Count.\")]");
        assert_eq!(
            fern_statement(&described, "int").as_deref(),
            Some("int: int = pydantic.Field()")
        );
        // A required field without a description needs no escape.
        let required = format!("int_: typing_extensions.Annotated[int{marker})]");
        assert_eq!(fern_statement(&required, "int"), None);
        // Another keyword than a description is no statement crozier writes.
        let other = format!("int_: typing_extensions.Annotated[int{marker}, ge=1)] = None");
        assert_eq!(fern_statement(&other, "int"), None);
        assert_eq!(fern_statement("int: int", "int"), None);
    }

    #[test]
    fn a_typing_or_pydantic_field_always_shadows_its_class_configuration() {
        let context = super::super::Context::default();
        let fern = [
            "class Settings(UniversalBaseModel):",
            "    typing: typing.Optional[Mode] = None",
        ];
        let crozier = [
            "class Settings(UniversalBaseModel):",
            "    typing_: typing_extensions.Annotated[typing.Optional[Mode], FieldMetadata(alias=\"typing\"), pydantic.Field(alias=\"typing\")] = None",
        ];
        let at = pair("types/settings.py", &fern, &crozier, &context);
        assert_eq!(
            escaped_type_shadowing_field(&at),
            Ok(Some(Region {
                fern: 1..2,
                crozier: 1..2
            }))
        );
        // Another field's annotation reading the name makes it shadow too.
        let fern = [
            "    float: typing.Optional[Unit] = None",
            "    scale: float",
        ];
        let crozier = [
            "    float_: typing_extensions.Annotated[typing.Optional[Unit], FieldMetadata(alias=\"float\"), pydantic.Field(alias=\"float\")] = None",
            "    scale: float",
        ];
        let sibling = pair("types/scale.py", &fern, &crozier, &context);
        assert!(escaped_type_shadowing_field(&sibling).is_ok_and(|region| region.is_some()));
        // Only a Python module holds a model field.
        let elsewhere = pair("README.md", &fern, &crozier, &context);
        assert_eq!(escaped_type_shadowing_field(&elsewhere), Ok(None));
        assert!(!escaped_type_shadowing_import(
            &elsewhere,
            "import typing_extensions"
        ));
    }

    #[test]
    fn the_field_metadata_import_joins_a_line_fern_already_writes() {
        let context = super::super::Context::default();
        let fern = [
            "from ..core.serialization import convert_and_respect_annotation_metadata",
            "class Gauge(UniversalBaseModel):",
            "    str: typing.Optional[str] = None",
        ];
        let crozier = [
            "from ..core.serialization import FieldMetadata, convert_and_respect_annotation_metadata",
            "class Gauge(UniversalBaseModel):",
            "    str_: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias=\"str\"), pydantic.Field(alias=\"str\")] = None",
        ];
        let at = pair("types/gauge.py", &fern, &crozier, &context);
        assert!(escaped_type_shadowing_import_line(&at, fern[0], crozier[0]));
        // Fern's line already importing it, another module, or another name
        // added is no departure.
        assert!(!escaped_type_shadowing_import_line(
            &at,
            "from ..core.serialization import FieldMetadata",
            "from ..core.serialization import FieldMetadata, FieldMetadata",
        ));
        assert!(!escaped_type_shadowing_import_line(
            &at,
            fern[0],
            "from ...core.serialization import FieldMetadata, convert_and_respect_annotation_metadata",
        ));
        assert!(!escaped_type_shadowing_import_line(
            &at,
            fern[0],
            "from ..core.serialization import Other, convert_and_respect_annotation_metadata",
        ));
        assert!(!escaped_type_shadowing_import_line(
            &at,
            "import typing",
            crozier[0]
        ));
        assert_eq!(
            serialization_import("from core.serialization import X"),
            None
        );
        // Without an escaped field in the module, no import is the departure's.
        let plain = pair("types/plain.py", &fern[..1], &crozier[..1], &context);
        assert!(!escaped_type_shadowing_import_line(
            &plain, fern[0], crozier[0]
        ));
    }

    #[test]
    fn fern_s_json_import_is_crozier_s_only_where_every_use_is_a_datetime_part() {
        let context = super::super::Context::default();
        let fern = [
            "import datetime as dt",
            "import json",
            "import typing",
            "    def create(self, *, captured_at: dt.datetime) -> None:",
            "                \"capturedAt\": json.dumps(jsonable_encoder(captured_at)),",
        ];
        let crozier = [
            "import datetime as dt",
            "import typing",
            "    def create(self, *, captured_at: dt.datetime) -> None:",
            "                \"capturedAt\": jsonable_encoder(captured_at),",
        ];
        let at = pair("thumbnails/raw_client.py", &fern, &crozier, &context);
        assert_eq!(
            multipart_datetime_unused_json(&at),
            Ok(Some(Region {
                fern: 1..2,
                crozier: 1..1
            }))
        );
        // Another module than a raw client keeps its import.
        let elsewhere = pair("thumbnails/client.py", &fern, &crozier, &context);
        assert_eq!(multipart_datetime_unused_json(&elsewhere), Ok(None));
        // A use of `json` beside the date-time part keeps it Fern's.
        let mut shared = fern.to_vec();
        shared.push("                \"meta\": json.dumps(jsonable_encoder(meta)),");
        let other_use = pair("thumbnails/raw_client.py", &shared, &crozier, &context);
        assert_eq!(multipart_datetime_unused_json(&other_use), Ok(None));
        // crozier still importing or using `json` keeps the line paired.
        let mut kept = crozier.to_vec();
        kept.insert(1, "import json");
        let imported = pair("thumbnails/raw_client.py", &fern, &kept, &context);
        assert_eq!(multipart_datetime_unused_json(&imported), Ok(None));
        // An import at the file's edge has no neighbours to place it by.
        let first = &fern[1..];
        let edge = pair("thumbnails/raw_client.py", first, &crozier, &context);
        assert_eq!(multipart_datetime_unused_json(&edge), Ok(None));
        // A Fern line that is no JSON string is no date-time part.
        assert!(!multipart_datetime_part_text(
            &at,
            "                json.dumps(jsonable_encoder(captured_at)),",
            "                jsonable_encoder(captured_at),",
        ));
        assert!(!multipart_datetime_part_text(
            &elsewhere,
            "                \"capturedAt\": json.dumps(jsonable_encoder(captured_at)),",
            "                \"capturedAt\": jsonable_encoder(captured_at),",
        ));
    }

    fn wildcard_context(beside_json: bool) -> super::super::Context {
        let mut content = serde_json::json!({
            "*/*": {"schema": {"$ref": "#/components/schemas/FileContent"}}
        });
        if beside_json {
            content["application/vnd.create+json"] =
                serde_json::json!({"schema": {"type": "object"}});
        }
        let source: crate::openapi::OpenApi = serde_json::from_value(serde_json::json!({
            "openapi": "3.0.3",
            "info": {"title": "Widgets", "version": "1"},
            "paths": {"/create": {"post": {
                "operationId": "create_widget",
                "requestBody": {"required": true, "content": content},
                "responses": {"204": {"description": "Created"}}
            }}},
            "components": {"schemas": {"FileContent": {"type": "string", "format": "binary"}}}
        }))
        .expect("a document");
        super::super::Context::from_sources([], std::iter::empty()).with_source_document(source)
    }

    #[test]
    fn a_wildcard_binary_body_s_transport_and_header_lines_are_crozier_s() {
        let context = wildcard_context(true);
        let crozier = [
            "            method=\"POST\",",
            RAW_CONTENT,
            "            headers={",
            WILDCARD_HEADER,
            "            },",
            "            request_options=request_options,",
        ];
        let at = pair("widgets/raw_client.py", &[], &crozier, &context);
        assert!(wildcard_binary_transport(
            &at,
            "            json=request,",
            RAW_CONTENT
        ));
        assert!(!wildcard_binary_transport(
            &at,
            "            data=request,",
            RAW_CONTENT
        ));
        assert_eq!(
            (0..crozier.len())
                .filter(|&line| wildcard_binary_header(&at, line))
                .collect::<Vec<_>>(),
            [2, 3, 4]
        );
        // A `*/*` binary body offered alone, or no source at all, is no
        // departure: Fern sends it as bytes too.
        let alone = wildcard_context(false);
        let lone = pair("widgets/raw_client.py", &[], &crozier, &alone);
        assert!(!wildcard_binary_transport(
            &lone,
            "            json=request,",
            RAW_CONTENT
        ));
        assert!(!wildcard_binary_header(&lone, 3));
        let sourceless = super::super::Context::default();
        let unknown = pair("widgets/raw_client.py", &[], &crozier, &sourceless);
        assert!(!wildcard_binary_header(&unknown, 2));
        // Another module than a raw client is no transport.
        let elsewhere = pair("widgets/client.py", &[], &crozier, &context);
        assert!(!wildcard_binary_transport(
            &elsewhere,
            "            json=request,",
            RAW_CONTENT
        ));
        assert!(!wildcard_binary_header(&elsewhere, 2));
    }
}
