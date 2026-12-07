//! `markdown-omitted-required-argument`: a Markdown worked call from which the
//! certified pair leaves out an argument the generated method requires, where
//! the method's own `client.py` docstring passes it. Webflow's
//! `collections.items.create_item` requires `request:
//! CreateItemItemsRequestBody` (a `oneOf` body); the pair's docstring works
//! `request=SingleItem(…)`, but its `reference.md` call passes only
//! `collection_id`, which binding to the signature refuses. crozier's Markdown
//! call passes the docstring's argument, with the import it needs.

use super::{argument_blocks, required_method_parameters, Pair, Region, DOCS_FILES};

/// The names one `from … import …` line imports, `None` for any other line.
fn imported_names(line: &str) -> Option<Vec<&str>> {
    let (_, names) = line.strip_prefix("from ")?.split_once(" import ")?;
    let names: Vec<&str> = names.split(", ").collect();
    names
        .iter()
        .all(|name| super::python_identifier(name))
        .then_some(names)
}

/// Whether `text` names `name` as a whole identifier.
fn names(text: &str, name: &str) -> bool {
    text.split(|character: char| !character.is_ascii_alphanumeric() && character != '_')
        .any(|word| word == name)
}

/// The region rule: a Markdown code block whose call passes, beside every
/// argument block Fern's passes, blocks its method requires, and whose prelude
/// adds only imports of names those blocks alone use. The region runs from the
/// block's first line to the call's closing line on each side.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !DOCS_FILES.contains(&pair.rel) {
        return Ok(None);
    }
    let lines = pair.crozier;
    let mut required = None;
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
        let Some(fence) = (0..at).rev().find(|index| lines[*index].starts_with("```")) else {
            continue;
        };
        // Fern's same call, nearest this one, in its own code block.
        let Some(fern_at) = pair
            .fern
            .iter()
            .enumerate()
            .filter(|(_, fern)| *fern == line)
            .map(|(index, _)| index)
            .min_by_key(|index| index.abs_diff(at))
        else {
            continue;
        };
        let Some(fern_close) =
            (fern_at + 1..pair.fern.len()).find(|index| pair.fern[*index] == closing)
        else {
            continue;
        };
        let Some(fern_fence) = (0..fern_at)
            .rev()
            .find(|index| pair.fern[*index].starts_with("```"))
        else {
            continue;
        };
        let (Some(ours), Some(theirs)) = (
            argument_blocks(&lines[at + 1..close], indent),
            argument_blocks(&pair.fern[fern_at + 1..fern_close], indent),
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
        let required = required.get_or_insert_with(|| required_method_parameters(pair.context));
        if !required.get(method).is_some_and(|sets| {
            sets.iter()
                .any(|set| omitted.iter().all(|(name, _)| set.contains_key(*name)))
        }) {
            continue;
        }
        // The preludes match once crozier's imports of names only the omitted
        // blocks use are left out.
        let omitted_text: String = omitted
            .iter()
            .flat_map(|(_, block)| block.iter().copied())
            .collect::<Vec<_>>()
            .join("\n");
        let kept_text: String = lines[fence..=at]
            .iter()
            .copied()
            .filter(|line| imported_names(line).is_none())
            .chain(theirs.iter().flat_map(|(_, block)| block.iter().copied()))
            .collect::<Vec<_>>()
            .join("\n");
        let prelude: Vec<&str> = lines[fence..at]
            .iter()
            .copied()
            .filter(|line| {
                !imported_names(line).is_some_and(|imported| {
                    imported
                        .iter()
                        .all(|name| names(&omitted_text, name) && !names(&kept_text, name))
                })
            })
            .collect();
        if prelude != pair.fern[fern_fence..fern_at] {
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
