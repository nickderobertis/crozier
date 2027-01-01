//! `range-success-binary-response`: an operation whose only success response is
//! the range `2XX`, answering a binary body. The certified pair types its
//! method `None` and throws the body away, though it types a JSON body under
//! the same range; crozier streams the bytes, as both do under `200`. The rule
//! rewrites crozier's streaming method into the one Fern writes and admits a
//! region only where the two are the same.

use std::collections::BTreeSet;

use super::declared_values::compact_literal;
use super::{python_method_name, LineRange, Pair, ReferenceHeading, Region, Tree};

/// The end of the `request_options` description a streaming method takes and
/// one returning nothing does not.
const CHUNK_SIZE: &str = " You can pass in configuration such as `chunk_size`, and more to customize the request and response.";

/// The names of the client methods whose operation answers a binary body under
/// `2XX` and declares no other success response.
fn methods(pair: &Pair<'_>) -> std::sync::Arc<BTreeSet<String>> {
    pair.context.derived("range_binary_methods", || {
        let ir = pair.context.source_ir();
        let (Some(source), Some(ir)) = (pair.context.source_document.as_ref(), ir.as_ref()) else {
            return BTreeSet::new();
        };
        ir.endpoints
            .iter()
            .filter(|endpoint| {
                endpoint.binary_response
                    && source
                        .paths
                        .get(&endpoint.path)
                        .into_iter()
                        .flat_map(|item| item.operations())
                        .filter(|(method, _)| *method == endpoint.http_method)
                        .any(|(_, operation)| {
                            let mut successes = operation
                                .responses
                                .keys()
                                .filter(|status| status.starts_with('2'));
                            successes
                                .next()
                                .is_some_and(|status| status.eq_ignore_ascii_case("2XX"))
                                && successes.next().is_none()
                        })
            })
            .map(|endpoint| endpoint.method_name.clone())
            .collect()
    })
}

/// One client method's lines: its decorator or `def`, its `def`, the line past
/// its signature, the line naming its return type, the line closing its
/// docstring, and the line past its body, trailing blank lines left out.
struct Method<'l> {
    name: &'l str,
    asynchronous: bool,
    start: usize,
    signature: std::ops::Range<usize>,
    returns: usize,
    docstring_end: usize,
    end: usize,
}

fn read_methods<'l>(lines: &[&'l str]) -> Vec<Method<'l>> {
    let mut out = Vec::new();
    for (at, line) in lines.iter().enumerate() {
        let Some(name) = python_method_name(line) else {
            continue;
        };
        let find = |from: usize, wanted: &dyn Fn(&str) -> bool| {
            (from..lines.len()).find(|index| wanted(lines[*index]))
        };
        let next = (at + 1..lines.len())
            .find(|index| {
                let line = lines[*index];
                python_method_name(line).is_some()
                    || line.starts_with("    @")
                    || line.starts_with(|first: char| !first.is_whitespace())
            })
            .unwrap_or(lines.len());
        let read = || {
            let signature_end = find(at, &|line| line.ends_with(':'))? + 1;
            let opened = find(signature_end, &|line| line.trim() == "\"\"\"")?;
            let docstring_end = find(opened + 1, &|line| line.trim() == "\"\"\"")?;
            let returns = find(opened, &|line| line == "        Returns")? + 2;
            let end = (docstring_end..next)
                .rev()
                .find(|index| !lines[*index].trim().is_empty())?
                + 1;
            (returns < docstring_end && docstring_end < next).then_some(Method {
                name,
                asynchronous: line.starts_with("    async def "),
                start: at - usize::from(at > 0 && lines[at - 1].starts_with("    @")),
                signature: at..signature_end,
                returns,
                docstring_end,
                end,
            })
        };
        out.extend(read());
    }
    out
}

/// `text` with its one `from` replaced; `None` where it does not hold exactly
/// one.
fn replace_one(text: &str, from: &str, to: &str) -> Option<String> {
    (text.matches(from).count() == 1).then(|| text.replacen(from, to, 1))
}

/// The return types crozier's streaming method and Fern's discarding one write.
fn return_types(raw: bool, asynchronous: bool) -> (&'static str, &'static str) {
    match (raw, asynchronous) {
        (false, false) => ("typing.Iterator[bytes]", "None"),
        (false, true) => ("typing.AsyncIterator[bytes]", "None"),
        (true, false) => (
            "typing.Iterator[HttpResponse[typing.Iterator[bytes]]]",
            "HttpResponse[None]",
        ),
        (true, true) => (
            "typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]",
            "AsyncHttpResponse[None]",
        ),
    }
}

/// Crozier's streaming body, compact, as the body that discards the response.
fn discarding_body(body: &str, raw: bool, asynchronous: bool, name: &str) -> Option<String> {
    let (with, awaited) = if asynchronous {
        ("async with ", "await ")
    } else {
        ("with ", "")
    };
    let edits: Vec<(String, String)> = if raw {
        let (def, response, stream, read, yielded) = if asynchronous {
            (
                "async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:",
                "AsyncHttpResponse",
                "(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size))",
                "await _response.aread()",
                "yield await _stream()",
            )
        } else {
            (
                "def _stream() -> HttpResponse[typing.Iterator[bytes]]:",
                "HttpResponse",
                "(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))",
                "_response.read()",
                "yield _stream()",
            )
        };
        vec![
            (
                format!("{with}self._client_wrapper.httpx_client.stream("),
                format!("_response = {awaited}self._client_wrapper.httpx_client.request("),
            ),
            (format!(") as _response:{def}"), ")".to_string()),
            (
                format!(
                    "_chunk_size = request_options.get(\"chunk_size\", None) if request_options \
                     is not None else None return {response}(response=_response, data={stream}){read}"
                ),
                format!("return {response}(response=_response, data=None)"),
            ),
            (yielded.to_string(), String::new()),
        ]
    } else {
        let streamed = if asynchronous {
            ") as r: async for _chunk in r.data: yield _chunk"
        } else {
            ") as r: yield from r.data"
        };
        vec![
            (
                format!("{with}self._raw_client.{name}("),
                format!("_response = {awaited}self._raw_client.{name}("),
            ),
            (streamed.to_string(), ") return _response.data".to_string()),
        ]
    };
    edits.iter().try_fold(body.to_string(), |body, (from, to)| {
        replace_one(&body, &compact_literal(from), &compact_literal(to))
    })
}

/// The region rule: in a client module, the head of one such method (its
/// decorator, signature and docstring down to its return type), then its body.
/// Driven by `comparison_rules.rs`
/// `a_file_answered_under_a_status_range_is_streamed`.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    let raw = match pair.rel.rsplit('/').next() {
        Some("client.py") => false,
        Some("raw_client.py") => true,
        _ => return Ok(None),
    };
    let names = methods(pair);
    if names.is_empty() {
        return Ok(None);
    }
    let compact = |lines: &[&str]| compact_literal(&lines.join("\n"));
    let blank_from = |lines: &[&str], at: usize| {
        (at..lines.len())
            .find(|index| !lines[*index].trim().is_empty())
            .unwrap_or(lines.len())
    };
    let theirs = read_methods(pair.fern);
    for ours in read_methods(pair.crozier) {
        if !names.contains(ours.name) {
            continue;
        }
        let mut same = theirs
            .iter()
            .filter(|fern| fern.name == ours.name && fern.asynchronous == ours.asynchronous);
        let (Some(fern), None) = (same.next(), same.next()) else {
            continue;
        };
        let (streamed, discarded) = return_types(raw, ours.asynchronous);
        // The head, where crozier's is still the streaming one.
        let decorator = if ours.asynchronous {
            "    @contextlib.asynccontextmanager"
        } else {
            "    @contextlib.contextmanager"
        };
        let decorated = ours.start < ours.signature.start;
        let signature = replace_one(
            &compact(&pair.crozier[ours.signature.clone()]),
            &compact_literal(&format!(") -> {streamed}:")),
            &compact_literal(&format!(") -> {discarded}:")),
        );
        let documented = |line: &str| line.strip_suffix(CHUNK_SIZE).unwrap_or(line).to_string();
        let head = fern.start == fern.signature.start
            && decorated == raw
            && (!raw || pair.crozier[ours.start] == decorator)
            && signature == Some(compact(&pair.fern[fern.signature.clone()]))
            && pair.crozier[ours.signature.end..ours.returns]
                .iter()
                .map(|line| documented(line))
                .eq(pair.fern[fern.signature.end..fern.returns]
                    .iter()
                    .map(|line| (*line).to_string()))
            && pair.crozier[ours.returns] == format!("        {streamed}")
            && pair.fern[fern.returns] == format!("        {discarded}");
        if head {
            let (after, fern_after) = (
                blank_from(pair.crozier, ours.returns + 1),
                blank_from(pair.fern, fern.returns + 1),
            );
            // Crozier parts the return type from what follows by one blank
            // line more, as both sides do where they stream.
            if after - ours.returns == fern_after - fern.returns + 1 {
                return Ok(Some(Region {
                    fern: fern.start..fern_after,
                    crozier: ours.start..after,
                }));
            }
        }
        let body = discarding_body(
            &compact(&pair.crozier[ours.docstring_end + 1..ours.end]),
            raw,
            ours.asynchronous,
            ours.name,
        );
        if body.is_some_and(|body| body == compact(&pair.fern[fern.docstring_end + 1..fern.end])) {
            return Ok(Some(Region {
                fern: fern.docstring_end + 1..fern.end,
                crozier: ours.docstring_end + 1..ours.end,
            }));
        }
    }
    Ok(None)
}

/// The `reference.md` heading of one such method: crozier's names the bytes it
/// returns, and each side's link names the method's lines in its own client.
pub(super) fn heading(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    if pair.rel != "reference.md" || !crozier.contains(" -> typing.Iterator[bytes]") {
        return false;
    }
    let (Some(theirs), Some(ours)) = (
        ReferenceHeading::parse(fern),
        ReferenceHeading::parse(crozier),
    ) else {
        return false;
    };
    let own_range = |heading: &ReferenceHeading, tree: Tree| -> bool {
        let range: Option<LineRange> = heading.range;
        range.is_none() || heading.range_is_its_method(pair.context, tree)
    };
    methods(pair).contains(&ours.method)
        && ReferenceHeading {
            tail: ours.tail.replacen(" -> typing.Iterator[bytes]", "", 1),
            ..ours.without_range()
        } == theirs.without_range()
        && theirs.range.is_some() == ours.range.is_some()
        && own_range(&theirs, Tree::Reference)
        && own_range(&ours, Tree::Crozier)
}

/// The `import contextlib` crozier's raw client adds for the methods above,
/// where nothing else in the module uses it.
pub(super) fn import(pair: &Pair<'_>, at: usize) -> bool {
    if pair.rel.rsplit('/').next() != Some("raw_client.py")
        || pair.crozier.get(at) != Some(&"import contextlib")
    {
        return false;
    }
    let names = methods(pair);
    let mut uses = pair
        .crozier
        .iter()
        .enumerate()
        .filter(|(_, line)| line.contains("contextlib."))
        .peekable();
    uses.peek().is_some()
        && uses.all(|(index, _)| {
            pair.crozier
                .get(index + 1)
                .and_then(|line| python_method_name(line))
                .is_some_and(|name| names.contains(name))
        })
}
