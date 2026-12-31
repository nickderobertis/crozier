//! `markdown-omitted-required-argument`: a Markdown worked call from which the
//! certified pair leaves out an argument the generated method requires, where
//! the method's own `client.py` docstring passes it, or a docstring call that
//! leaves one out as its Markdown twin does (a download answered as `*/*`). Webflow's
//! `collections.items.create_item` requires `request:
//! CreateItemItemsRequestBody` (a `oneOf` body); the pair's docstring works
//! `request=SingleItem(…)`, but its `reference.md` call passes only
//! `collection_id`, which binding to the signature refuses. crozier's Markdown
//! call passes the docstring's argument, with the import it needs.

use super::{argument_blocks, import_statement, passes_a_typeless_value, Pair, Region, DOCS_FILES};

/// Whether `text` names `name` as a whole identifier.
fn names(text: &str, name: &str) -> bool {
    text.split(|character: char| !character.is_ascii_alphanumeric() && character != '_')
        .any(|word| word == name)
}

/// The line opening the example that holds `lines[at]`: a Markdown fence, or
/// the underline of a docstring's `Examples` heading.
/// Driven by `comparison_rules.rs`
/// `a_download_passes_its_required_query_enum_in_docstrings`.
fn example_opening(rel: &str, lines: &[&str], at: usize) -> Option<usize> {
    let markdown = DOCS_FILES.contains(&rel);
    (0..at).rev().find(|index| {
        if markdown {
            lines[*index].starts_with("```")
        } else {
            lines[*index].trim() == "--------"
        }
    })
}

/// Whether the docstring whose example opens at `opening` documents one of
/// `omitted` as a file part (`core.File`). Fern's docstring call leaves those
/// out too, which `multipart-object-required-file-example` explains.
fn omits_a_file_part(lines: &[&str], opening: usize, omitted: &[&str]) -> bool {
    lines[..opening]
        .iter()
        .rev()
        .map(|line| line.trim_start())
        .take_while(|line| !line.starts_with("def ") && !line.starts_with("async def "))
        .filter_map(|line| line.split_once(" : "))
        .any(|(name, annotation)| omitted.contains(&name) && annotation.contains("core.File"))
}

/// One statement of an example's prelude: an import some of whose names were
/// dropped, by its module and the names left, or a line as written.
#[derive(Debug, PartialEq, Eq)]
enum Prelude<'l> {
    Reduced(&'l str, Vec<&'l str>),
    Line(&'l str),
}

/// Whether `ours` is `theirs` once the import names `only_omitted` picks are
/// dropped. An import left with no name goes; where `with_blank` holds, so does
/// the blank line parting it from the next group.
/// Driven by `comparison_rules.rs`
/// `an_import_the_omitted_arguments_alone_use_is_explained`.
fn preludes_match(
    ours: &[&str],
    theirs: &[&str],
    only_omitted: impl Fn(&str) -> bool,
    with_blank: bool,
) -> bool {
    let mut reduced = Vec::new();
    let mut at = 0;
    while at < ours.len() {
        let statement = import_statement(ours, at);
        let Some((module, imported, end)) =
            statement.filter(|(_, imported, _)| imported.iter().any(|name| only_omitted(name)))
        else {
            reduced.push(Prelude::Line(ours[at]));
            at += 1;
            continue;
        };
        at = end;
        let left: Vec<&str> = imported
            .into_iter()
            .filter(|name| !only_omitted(name))
            .collect();
        if !left.is_empty() {
            reduced.push(Prelude::Reduced(module, left));
        } else if with_blank && ours.get(at).is_some_and(|line| line.trim().is_empty()) {
            at += 1;
        }
    }
    let mut from = 0;
    for statement in &reduced {
        from = match statement {
            Prelude::Line(line) if theirs.get(from) == Some(line) => from + 1,
            Prelude::Reduced(module, left) => match import_statement(theirs, from) {
                Some((other, names, end)) if other == *module && names == *left => end,
                _ => return false,
            },
            Prelude::Line(_) => return false,
        };
    }
    from == theirs.len()
}

/// The region rule: a worked example, in a Markdown code block or a client
/// docstring, whose call passes, beside every argument block Fern's passes,
/// blocks its method requires, and whose prelude adds only imports of names
/// those blocks alone use. Fern's call closes on its opening line where it
/// passes nothing. The region runs from the example's first line to the call's
/// closing line on each side.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    let markdown = DOCS_FILES.contains(&pair.rel);
    let documented_method = pair.rel.ends_with("client.py") && !pair.rel.ends_with("raw_client.py");
    if !markdown && !documented_method {
        return Ok(None);
    }
    let lines = pair.crozier;
    for (at, line) in lines.iter().enumerate() {
        let call = line.trim_start();
        let indent = &line[..line.len() - call.len()];
        let Some(head) = call
            .strip_prefix("await ")
            .unwrap_or(call)
            .strip_suffix('(')
        else {
            continue;
        };
        let Some(method) = head
            .strip_prefix("client.")
            .map(|path| path.rsplit('.').next().unwrap_or(path))
        else {
            continue;
        };
        let closing = format!("{indent})");
        let Some(close) = (at + 1..lines.len()).find(|index| lines[*index] == closing) else {
            continue;
        };
        let Some(fence) = example_opening(pair.rel, lines, at) else {
            continue;
        };
        // Fern's same call, nearest this one, in its own example: opened the
        // same way, or passed nothing.
        let bare = format!("{line})");
        let Some(fern_at) = pair
            .fern
            .iter()
            .enumerate()
            .filter(|(_, fern)| *fern == line || **fern == bare)
            .map(|(index, _)| index)
            .min_by_key(|index| index.abs_diff(at))
        else {
            continue;
        };
        let fern_close = if pair.fern[fern_at] == bare {
            fern_at
        } else {
            let Some(close) =
                (fern_at + 1..pair.fern.len()).find(|index| pair.fern[*index] == closing)
            else {
                continue;
            };
            close
        };
        let Some(fern_fence) = example_opening(pair.rel, pair.fern, fern_at) else {
            continue;
        };
        let (Some(ours), Some(theirs)) = (
            argument_blocks(&lines[at + 1..close], indent),
            argument_blocks(
                pair.fern.get(fern_at + 1..fern_close).unwrap_or_default(),
                indent,
            ),
        ) else {
            continue;
        };
        // Fern's blocks are crozier's, in order, with some left out.
        let mut kept = theirs.iter().peekable();
        let mut omitted = Vec::new();
        for block in &ours {
            if kept.peek() == Some(&block) {
                kept.next();
            } else {
                omitted.push(block);
            }
        }
        if kept.peek().is_some() || omitted.is_empty() {
            continue;
        }
        let required = pair.context.required_parameters();
        if !required.get(method).is_some_and(|sets| {
            sets.iter()
                .any(|set| omitted.iter().all(|(name, _)| set.contains_key(*name)))
        }) {
            continue;
        }
        let omitted_names: Vec<&str> = omitted.iter().map(|(name, _)| *name).collect();
        // A bare call missing one-line arguments, one of them typeless, is
        // `typeless-body-required-arguments`'s.
        if fern_close == fern_at
            && omitted.iter().all(|(_, block)| block.len() == 1)
            && passes_a_typeless_value(pair.context, method, &omitted_names)
        {
            continue;
        }
        if !markdown && omits_a_file_part(lines, fence, &omitted_names) {
            continue;
        }
        // The preludes match once crozier's imports of names only the omitted
        // blocks use are left out.
        let omitted_text: String = omitted
            .iter()
            .flat_map(|(_, block)| block.iter().copied())
            .collect::<Vec<_>>()
            .join("\n");
        let mut kept_text = Vec::new();
        let mut index = fence;
        while index <= at {
            if let Some((_, _, end)) = import_statement(lines, index) {
                index = end;
                continue;
            }
            kept_text.push(lines[index]);
            index += 1;
        }
        kept_text.extend(theirs.iter().flat_map(|(_, block)| block.iter().copied()));
        let kept_text = kept_text.join("\n");
        let only_omitted = |name: &str| names(&omitted_text, name) && !names(&kept_text, name);
        let (ours, theirs) = (&lines[fence..at], &pair.fern[fern_fence..fern_at]);
        // A docstring call, one passed nothing or an import only shortened may
        // be another departure's: `unsatisfied-body-example-arguments` explains
        // every call whose omitted arguments its schemas demand, and the
        // whole-body rules (`required-body-fallback-argument`,
        // `optional-raw-body-example-argument`) every one omitting `request`.
        let shortened = (0..ours.len())
            .filter_map(|at| import_statement(ours, at))
            .any(|(_, imported, _)| {
                let dropped = imported.iter().filter(|name| only_omitted(name)).count();
                dropped > 0 && dropped < imported.len()
            });
        if (!markdown || fern_close == fern_at || shortened)
            && (omitted_names.contains(&"request")
                || omitted_names
                    .iter()
                    .all(|name| pair.context.demanded_arguments().contains(*name)))
        {
            continue;
        }
        if !preludes_match(ours, theirs, only_omitted, false)
            && !preludes_match(ours, theirs, only_omitted, true)
        {
            continue;
        }
        return Ok(Some(Region {
            fern: fern_fence..fern_close + 1,
            crozier: fence..close + 1,
        }));
    }
    Ok(None)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn context(signature: &str) -> Context {
        let client = format!(
            "class ItemsClient:\n    def create_item(\n        self,\n        collection_id: str,\n        *,\n{signature}        request_options: typing.Optional[RequestOptions] = None,\n    ) -> Item:\n        pass\n"
        );
        Context::from_sources([], [("src/fern/items/client.py", client.as_str())])
    }

    const FERN: &str = "```python\nfrom fern import FernApi\n\nclient = FernApi()\n\nclient.items.create_item(\n    collection_id=\"c1\",\n)\n\n```";
    const CROZIER: &str = "```python\nfrom fern import FernApi\nfrom fern.items import Single\n\nclient = FernApi()\n\nclient.items.create_item(\n    collection_id=\"c1\",\n    request=Single(\n        name=\"n\",\n    ),\n)\n\n```";

    fn outcome(fern: &str, crozier: &str, context: &Context) -> Option<Region> {
        let fern: Vec<&str> = fern.split('\n').collect();
        let crozier: Vec<&str> = crozier.split('\n').collect();
        region(&Pair {
            rel: "reference.md",
            fern: &fern,
            crozier: &crozier,
            context,
        })
        .expect("rule")
    }

    #[test]
    fn markdown_omitted_required_argument_holds_only_for_a_required_argument() {
        let required = context("        request: Body,\n");
        assert_eq!(
            outcome(FERN, CROZIER, &required),
            Some(Region {
                fern: 0..8,
                crozier: 0..12,
            })
        );
        // An optional argument Fern leaves out is no defect of its call.
        let optional = context("        request: typing.Optional[Body] = None,\n");
        assert_eq!(outcome(FERN, CROZIER, &optional), None);
        // Nor is any other difference in the block.
        let renamed = CROZIER.replace("collection_id=\"c1\"", "collection_id=\"c2\"");
        assert_eq!(outcome(FERN, &renamed, &required), None);
        let imported = CROZIER.replace(
            "from fern import FernApi\n",
            "from fern import FernApi, Other\n",
        );
        assert_eq!(outcome(FERN, &imported, &required), None);
    }
}
