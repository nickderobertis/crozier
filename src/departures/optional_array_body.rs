//! `optional-array-request-body` (manager ruling g2): a JSON request body
//! whose schema is an array and which the operation does not require (F5's
//! `deleteFASTApplications`, "all if no body is provided"). The certified pair
//! types it required, `request: typing.Sequence[str]`, so a caller cannot
//! omit the body the specification lets them omit; crozier keeps it optional,
//! `request: typing.Optional[typing.Sequence[str]] = None`.

use super::Pair;
use crate::openapi::OpenApi;

/// Whether the source document declares a JSON request body that is an array
/// and is not required.
fn declares_optional_array_body(source: &OpenApi) -> bool {
    super::source_operations(source).any(|(operation, _)| {
        operation.request_body.as_ref().is_some_and(|body| {
            body.required != Some(true)
                && body.content.iter().any(|(media, content)| {
                    crate::ir::is_json_like_media_type(media)
                        && content.schema.as_ref().is_some_and(|schema| {
                            let schema = schema
                                .reference
                                .as_deref()
                                .and_then(|reference| {
                                    reference.strip_prefix("#/components/schemas/")
                                })
                                .and_then(|name| source.components.schemas.get(name))
                                .unwrap_or(schema);
                            schema
                                .ty
                                .as_ref()
                                .and_then(crate::openapi::TypeField::primary)
                                == Some("array")
                        })
                })
        })
    })
}

/// `inner` (`typing.Sequence[str]`) when `text` is `typing.Optional[<inner>]`.
fn optional_of(text: &str) -> Option<&str> {
    text.strip_prefix("typing.Optional[")?.strip_suffix(']')
}

/// Whether `sequence` is a list type the pair writes for an array body.
fn list_type(sequence: &str) -> bool {
    sequence.starts_with("typing.Sequence[") || sequence.starts_with("typing.List[")
}

/// The documented parameter lines: a docstring's `request : <type>` and
/// reference.md's `**request:** `<type>` `, where crozier's type is Fern's
/// wrapped in `typing.Optional[…]`.
pub(super) fn optional_array_body_doc_line(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let split = |line: &str| -> Option<(String, String)> {
        if let Some(rest) = line.trim_start().strip_prefix("request : ") {
            let indent = &line[..line.len() - line.trim_start().len()];
            return Some((format!("{indent}request : "), rest.to_string()));
        }
        let rest = line.strip_prefix("**request:** `")?;
        let (ty, tail) = rest.split_once('`')?;
        Some((format!("**request:** `{tail}"), ty.to_string()))
    };
    let (Some((fern_head, fern_type)), Some((head, ty))) = (split(fern), split(crozier)) else {
        return false;
    };
    fern_head == head
        && list_type(&fern_type)
        && optional_of(&ty) == Some(fern_type.as_str())
        && declares_optional_array_body(source)
}

/// The keyword arguments a `def` block's lines declare, between its opener
/// and the `) -> …:` line, split at top-level commas.
fn arguments(lines: &[&str]) -> Vec<String> {
    let joined: String = lines
        .iter()
        .map(|line| line.trim())
        .collect::<Vec<_>>()
        .join(" ");
    let mut out = Vec::new();
    let mut depth = 0i32;
    let mut current = String::new();
    for character in joined.chars() {
        match character {
            '[' | '(' => depth += 1,
            ']' | ')' => depth -= 1,
            ',' if depth == 0 => {
                out.push(current.trim().to_string());
                current.clear();
                continue;
            }
            _ => {}
        }
        current.push(character);
    }
    if !current.trim().is_empty() {
        out.push(current.trim().to_string());
    }
    out
}

/// Each `def name(` opener's argument lines, up to its `) -> …:` closer.
fn def_blocks(lines: &[&str]) -> Vec<(String, std::ops::Range<usize>)> {
    let mut out = Vec::new();
    for (at, line) in lines.iter().enumerate() {
        let trimmed = line.trim_start();
        let Some(name) = trimmed
            .strip_prefix("def ")
            .or_else(|| trimmed.strip_prefix("async def "))
            .and_then(|rest| rest.strip_suffix('('))
        else {
            continue;
        };
        if let Some(close) =
            (at + 1..lines.len()).find(|&end| lines[end].trim_start().starts_with(") ->"))
        {
            out.push((name.to_string(), at + 1..close));
        }
    }
    out
}

/// A method signature whose only change is the request body: Fern's
/// `request: <list>` and crozier's `request: typing.Optional[<list>] = None`,
/// every other argument the same and in the same order.
pub(super) fn optional_array_body_signature(
    pair: &Pair<'_>,
) -> Result<Option<super::Region>, String> {
    if !pair.rel.ends_with(".py") {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    Ok(optional_body_signature(pair, list_type).filter(|_| declares_optional_array_body(source)))
}

/// `unrequired-typeless-object-body-optional` where the signature Fern writes
/// on one line is too long for one with crozier's optional annotation, so the
/// formatter gives each argument its own (redkik's `oauth_login`). A signature
/// Fern itself writes one argument a line is the line rule's.
/// Driven by `comparison_rules.rs`
/// `an_optional_bare_object_body_is_explained_where_its_type_wraps`.
pub(super) fn typeless_object_body_signature(
    pair: &Pair<'_>,
) -> Result<Option<super::Region>, String> {
    if !super::is_client_module(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    if !super::kept_types::declares_optional_bare_object_body(source) {
        return Ok(None);
    }
    Ok(
        optional_body_signature(pair, |ty| ty == super::kept_types::BARE_OBJECT)
            .filter(|region| region.fern.len() == 1),
    )
}

/// The first method signature whose only change is that Fern's `request: <type>`,
/// of a type `admits` takes, is crozier's `typing.Optional[<type>] = None`.
fn optional_body_signature(
    pair: &Pair<'_>,
    admits: impl Fn(&str) -> bool,
) -> Option<super::Region> {
    let fern = def_blocks(pair.fern);
    let crozier = def_blocks(pair.crozier);
    for (name, fern_range) in &fern {
        let Some((_, range)) = crozier.iter().find(|(other, range)| {
            other == name && pair.crozier[range.start - 1] == pair.fern[fern_range.start - 1]
        }) else {
            continue;
        };
        if pair.fern[fern_range.clone()] == pair.crozier[range.clone()] {
            continue;
        }
        let fern_arguments = arguments(&pair.fern[fern_range.clone()]);
        let crozier_arguments = arguments(&pair.crozier[range.clone()]);
        if fern_arguments.len() != crozier_arguments.len() {
            continue;
        }
        let mut changed = 0;
        let same =
            fern_arguments
                .iter()
                .zip(&crozier_arguments)
                .all(|(fern_argument, argument)| {
                    if fern_argument == argument {
                        return true;
                    }
                    let kept = fern_argument
                        .strip_prefix("request: ")
                        .filter(|ty| admits(ty))
                        .is_some_and(|ty| {
                            argument
                                .strip_prefix("request: ")
                                .and_then(|rest| rest.strip_suffix(" = None"))
                                .and_then(optional_of)
                                == Some(ty)
                        });
                    changed += usize::from(kept);
                    kept
                });
        if same && changed == 1 {
            return Some(super::Region {
                fern: fern_range.clone(),
                crozier: range.clone(),
            });
        }
    }
    None
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn context(required: bool) -> Context {
        let document = serde_json::json!({
            "openapi": "3.0.3", "info": {"title": "T", "version": "1"},
            "paths": {"/apps": {"delete": {
                "operationId": "deleteApps",
                "requestBody": {"required": required, "content": {"application/json": {
                    "schema": {"type": "array", "items": {"type": "string"}}}}},
                "responses": {"200": {"description": "ok"}}
            }}}
        });
        Context::from_sources([], std::iter::empty())
            .with_source_document(serde_json::from_value(document).expect("a document"))
    }

    const FERN: [&str; 4] = [
        "    def delete_apps(",
        "        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None",
        "    ) -> None:",
        "        pass",
    ];
    const CROZIER: [&str; 7] = [
        "    def delete_apps(",
        "        self,",
        "        *,",
        "        request: typing.Optional[typing.Sequence[str]] = None,",
        "        request_options: typing.Optional[RequestOptions] = None,",
        "    ) -> None:",
        "        pass",
    ];

    fn signature(
        fern: &[&str],
        crozier: &[&str],
        context: &Context,
    ) -> Option<super::super::Region> {
        optional_array_body_signature(&Pair {
            rel: "src/fern/apps/client.py",
            fern,
            crozier,
            context,
        })
        .expect("no rule error")
    }

    #[test]
    fn an_optional_array_body_keeps_its_optional_signature_and_docs() {
        let context = context(false);
        let region = signature(&FERN, &CROZIER, &context).expect("the departure applies");
        assert_eq!((region.fern, region.crozier), (1..2, 1..5));
        let pair = Pair {
            rel: "reference.md",
            fern: &[],
            crozier: &[],
            context: &context,
        };
        assert!(optional_array_body_doc_line(
            &pair,
            "**request:** `typing.List[str]` ",
            "**request:** `typing.Optional[typing.List[str]]` ",
        ));
        assert!(optional_array_body_doc_line(
            &pair,
            "        request : typing.Sequence[str]",
            "        request : typing.Optional[typing.Sequence[str]]",
        ));
    }

    #[test]
    fn a_required_body_or_any_other_change_is_refused() {
        // The document requires the body: nothing to keep optional.
        assert!(signature(&FERN, &CROZIER, &context(true)).is_none());
        let context = context(false);
        // Another argument changed beside the body.
        let mut other = CROZIER;
        other[4] = "        request_options: RequestOptions,";
        assert!(signature(&FERN, &other, &context).is_none());
        // The body optional but without its default.
        let mut no_default = CROZIER;
        no_default[3] = "        request: typing.Optional[typing.Sequence[str]],";
        assert!(signature(&FERN, &no_default, &context).is_none());
        let pair = Pair {
            rel: "reference.md",
            fern: &[],
            crozier: &[],
            context: &context,
        };
        // A non-list body type.
        assert!(!optional_array_body_doc_line(
            &pair,
            "**request:** `Thing` ",
            "**request:** `typing.Optional[Thing]` ",
        ));
    }
}
