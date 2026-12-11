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

/// `multipart-datetime-part-text`'s `import json`, which Fern writes and
/// crozier, every use of it now date-time text, no longer needs: Fern's line,
/// paired with no line of crozier's at the place its neighbours meet.
pub(super) fn multipart_datetime_unused_json(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !is_raw_client(pair.rel)
        || pair.crozier.contains(&"import json")
        || pair
            .crozier
            .iter()
            .any(|line| names(line, "json") && !line.starts_with("from "))
    {
        return Ok(None);
    }
    let arguments = datetime_arguments(pair.crozier);
    let uses: Vec<&&str> = pair
        .fern
        .iter()
        .filter(|line| {
            !line.starts_with("from ") && !line.starts_with("import ") && names(line, "json")
        })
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
}
