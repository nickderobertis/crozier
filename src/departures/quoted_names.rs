//! `alias-quoted-forward-names`: a model reaching, through other aliases, an
//! alias that writes a name of its cycle as a string (cradl's `GroundTruthList
//! = typing.Union[typing.List["GroundTruthListZeroItem"], …]`, helixdb's
//! self-recursive `QueryParameterValue`). Pydantic resolves those strings in
//! the namespace of the model whose field names the alias, so the certified
//! pair's `update_forward_refs(DocumentGroundTruthItem)` leaves the model not
//! fully defined: its first validation raises `PydanticUserError`. crozier
//! imports each such name at the bottom of the model's module and passes it
//! to the call.
//!
//! The rule accounts for a file's trailer, from the first line the two sides
//! differ at to the end of the file, when it holds only `from .module import
//! Name` statements and `update_forward_refs(…)` calls, and crozier's trailer
//! is Fern's plus, for each added name, its `from .module import Name` and a
//! `Name=Name` keyword in calls that are otherwise Fern's. Each added name must
//! be defined by the module its import names, and written as a string by an
//! alias module Fern's own file reaches through alias modules alone. Blank
//! lines are formatting and are not compared.

use std::collections::BTreeSet;

use super::cyclic_aliases::{sibling, trailer, Item};
use super::{Pair, Region};

/// Whether `module` defines `name` at its top level, as a class or an alias.
fn defines(module: &str, name: &str) -> bool {
    module.lines().any(|line| {
        line.starts_with(&format!("class {name}(")) || line.starts_with(&format!("{name} = "))
    })
}

/// The `(module, names)` of each `from .module import …` line of `text`, its
/// sibling modules.
fn sibling_imports(text: &str) -> Vec<(String, Vec<String>)> {
    text.lines()
        .filter_map(|line| {
            let (module, names) = line.trim().strip_prefix("from .")?.split_once(" import ")?;
            (!module.contains('.') && !module.is_empty()).then(|| {
                (
                    module.to_string(),
                    names
                        .split(',')
                        .map(|name| name.trim().to_string())
                        .collect(),
                )
            })
        })
        .collect()
}

/// The names written as strings (`"Name"`) by the alias modules `rel`
/// reaches through alias modules alone: a module with no top-level class.
fn quoted_by_reached_aliases(pair: &Pair<'_>, text: &str) -> BTreeSet<String> {
    let mut found = BTreeSet::new();
    let mut stack: Vec<String> = sibling_imports(text)
        .into_iter()
        .map(|(module, _)| sibling(pair.rel, &module))
        .collect();
    let mut seen = BTreeSet::new();
    while let Some(rel) = stack.pop() {
        if !seen.insert(rel.clone()) {
            continue;
        }
        let Some(module) = pair.context.reference_module(&rel) else {
            continue;
        };
        if module.lines().any(|line| line.starts_with("class ")) {
            continue;
        }
        let mut rest = module.as_str();
        while let Some((_, after)) = rest.split_once('"') {
            let Some((word, tail)) = after.split_once('"') else {
                break;
            };
            if word.starts_with(|c: char| c.is_ascii_uppercase())
                && word.chars().all(|c| c.is_ascii_alphanumeric() || c == '_')
            {
                found.insert(word.to_string());
            }
            rest = tail;
        }
        stack.extend(
            sibling_imports(&module)
                .into_iter()
                .map(|(next, _)| sibling(&rel, &next)),
        );
    }
    found
}

/// The region from the first line the two sides differ at to the end of the
/// file, where crozier's trailer is Fern's with each name an alias it reaches
/// quotes imported and passed to its `update_forward_refs` calls.
pub(super) fn alias_quoted_forward_names(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !pair.rel.ends_with(".py") {
        return Ok(None);
    }
    let start = pair
        .fern
        .iter()
        .zip(pair.crozier)
        .take_while(|(fern, crozier)| fern == crozier)
        .count();
    let (Some(fern), Some(crozier)) = (
        trailer(&pair.fern[start..]),
        trailer(&pair.crozier[start..]),
    ) else {
        return Ok(None);
    };
    let imports = |items: &[Item]| -> BTreeSet<String> {
        items
            .iter()
            .filter_map(|item| match item {
                Item::Import(line) => Some(line.clone()),
                Item::Call(..) => None,
            })
            .collect()
    };
    let calls = |items: &[Item]| -> Vec<(String, BTreeSet<(String, String)>)> {
        items
            .iter()
            .filter_map(|item| match item {
                Item::Call(target, keywords) => {
                    Some((target.clone(), keywords.iter().cloned().collect()))
                }
                Item::Import(_) => None,
            })
            .collect()
    };
    let (fern_imports, crozier_imports) = (imports(&fern), imports(&crozier));
    if !fern_imports.is_subset(&crozier_imports) {
        return Ok(None);
    }
    // Each added import is one name its module defines.
    let mut added = BTreeSet::new();
    for line in crozier_imports.difference(&fern_imports) {
        let Some((module, name)) = line
            .strip_prefix("from .")
            .and_then(|rest| rest.split_once(" import "))
        else {
            return Ok(None);
        };
        if module.contains('.') || name.contains(',') || name.contains(' ') {
            return Ok(None);
        }
        let Some(text) = pair.context.reference_module(&sibling(pair.rel, module)) else {
            return Ok(None);
        };
        if !defines(&text, name) {
            return Ok(None);
        }
        added.insert(name.to_string());
    }
    if added.is_empty() {
        return Ok(None);
    }
    // Each is written as a string by an alias Fern's file reaches, and not
    // already a name the file holds.
    let whole = pair.fern.join("\n");
    let quoted = quoted_by_reached_aliases(pair, &whole);
    let held: BTreeSet<String> = sibling_imports(&whole)
        .into_iter()
        .flat_map(|(_, names)| names)
        .collect();
    if added
        .iter()
        .any(|name| !quoted.contains(name) || held.contains(name))
    {
        return Ok(None);
    }
    // The calls are Fern's, each with `Name=Name` keywords of added names only,
    // and every added name passed somewhere.
    let (fern_calls, crozier_calls) = (calls(&fern), calls(&crozier));
    if fern_calls.len() != crozier_calls.len() {
        return Ok(None);
    }
    let mut passed = BTreeSet::new();
    for ((fern_target, fern_keywords), (target, keywords)) in fern_calls.iter().zip(&crozier_calls)
    {
        if fern_target != target || !fern_keywords.is_subset(keywords) {
            return Ok(None);
        }
        for (name, value) in keywords.difference(fern_keywords) {
            if name != value || !added.contains(name) {
                return Ok(None);
            }
            passed.insert(name.clone());
        }
    }
    if passed != added {
        return Ok(None);
    }
    Ok(Some(Region {
        fern: start..pair.fern.len(),
        crozier: start..pair.crozier.len(),
    }))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    const FERN: &str = "class DocumentGroundTruthItem(UniversalBaseModel):\n    value: DocumentGroundTruthItemValue\n\n\nupdate_forward_refs(DocumentGroundTruthItem)\n";

    const CROZIER: &str = "class DocumentGroundTruthItem(UniversalBaseModel):\n    value: DocumentGroundTruthItemValue\n\n\nfrom .ground_truth_list_zero_item import GroundTruthListZeroItem\n\nupdate_forward_refs(DocumentGroundTruthItem, GroundTruthListZeroItem=GroundTruthListZeroItem)\n";

    fn fern_with_import() -> String {
        format!(
            "from .document_ground_truth_item_value import DocumentGroundTruthItemValue\n\n\n{FERN}"
        )
    }

    fn crozier_with_import(crozier: &str) -> String {
        format!(
            "from .document_ground_truth_item_value import DocumentGroundTruthItemValue\n\n\n{crozier}"
        )
    }

    fn region_with(fern: &str, crozier: &str, list: &str) -> Option<Region> {
        let context = Context::from_sources(
            [
                (
                    "src/fern/types/document_ground_truth_item_value.py",
                    "import typing\n\nfrom .ground_truth_list import GroundTruthList\n\nDocumentGroundTruthItemValue = typing.Union[str, GroundTruthList]\n",
                ),
                ("src/fern/types/ground_truth_list.py", list),
                (
                    "src/fern/types/ground_truth_list_zero_item.py",
                    "class GroundTruthListZeroItem(UniversalBaseModel):\n    label: str\n",
                ),
            ],
            std::iter::empty(),
        );
        let fern: Vec<&str> = fern.split('\n').collect();
        let crozier: Vec<&str> = crozier.split('\n').collect();
        alias_quoted_forward_names(&Pair {
            rel: "src/fern/types/document_ground_truth_item.py",
            fern: &fern,
            crozier: &crozier,
            context: &context,
        })
        .expect("no rule error")
    }

    const LIST: &str = "import typing\n\nif typing.TYPE_CHECKING:\n    from .ground_truth_list_zero_item import GroundTruthListZeroItem\nGroundTruthList = typing.List[\"GroundTruthListZeroItem\"]\n";

    #[test]
    fn a_name_a_reached_alias_quotes_imported_and_passed_is_recognised() {
        let found = region_with(&fern_with_import(), &crozier_with_import(CROZIER), LIST)
            .expect("the departure applies");
        assert_eq!((found.fern.start, found.crozier.start), (7, 7));
    }

    #[test]
    fn any_other_change_to_the_trailer_is_refused() {
        let fern = fern_with_import();
        // No reached alias quotes the name.
        let unquoted = LIST.replace("\"GroundTruthListZeroItem\"", "GroundTruthListZeroItem");
        assert!(region_with(&fern, &crozier_with_import(CROZIER), &unquoted).is_none());
        // A keyword whose value is not the name.
        let renamed = CROZIER.replace(
            "GroundTruthListZeroItem=GroundTruthListZeroItem",
            "GroundTruthListZeroItem=typing.Any",
        );
        assert!(region_with(&fern, &crozier_with_import(&renamed), LIST).is_none());
        // The import added but never passed.
        let unpassed = CROZIER.replace(", GroundTruthListZeroItem=GroundTruthListZeroItem", "");
        assert!(region_with(&fern, &crozier_with_import(&unpassed), LIST).is_none());
        // An import of a name its module does not define.
        let undefined = CROZIER.replace(
            "from .ground_truth_list_zero_item import GroundTruthListZeroItem",
            "from .ground_truth_list_zero_item import Other",
        );
        assert!(region_with(&fern, &crozier_with_import(&undefined), LIST).is_none());
        // Fern's file reaching no alias at all.
        assert!(region_with(FERN, CROZIER, LIST).is_none());
        // Nothing added.
        assert!(region_with(&fern, &fern, LIST).is_none());
    }
}
