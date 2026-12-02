//! `cyclic-alias-forward-ref`: a model or union whose forward references name
//! a type alias of its own import cycle (apideck accounting's
//! `ProfitAndLossRecords = typing.Optional[typing.List[ProfitAndLossRecordsItem]]`,
//! nussknacker's `MapTypingResult = typing.Dict[str, TypingResult]`). The
//! certified pair imports the alias at the bottom of the model's module and
//! passes it to `update_forward_refs` by name; the alias's module imports the
//! model's at its top, so importing the alias first re-enters its own
//! half-initialised module and raises `ImportError`. crozier drops that one
//! deferred import and passes the alias's own definition instead
//! (`MapTypingResult=typing.Dict[str, TypingResult]`).
//!
//! The rule accounts for a file's trailer, from the first line the two sides
//! differ at to the end of the file, when it holds only `from .module import
//! Name` statements and `update_forward_refs(…)` calls, and crozier's trailer
//! is Fern's with each inlined alias's import removed and its keyword's value
//! replaced by the definition Fern's own alias module writes for it. Blank
//! lines are formatting and are not compared.

use super::{Pair, Region};

/// One statement of a module's trailer.
#[derive(Debug, Clone, PartialEq, Eq)]
pub(super) enum Item {
    /// `from .module import Name` (or several names), kept whole.
    Import(String),
    /// `update_forward_refs(target, keyword=value, …)`.
    Call(String, Vec<(String, String)>),
}

/// Split `text` at its commas outside brackets.
fn top_level_parts(text: &str) -> Vec<&str> {
    let mut parts = Vec::new();
    let (mut depth, mut from) = (0usize, 0);
    for (at, c) in text.char_indices() {
        match c {
            '[' | '(' | '{' => depth += 1,
            ']' | ')' | '}' => depth = depth.saturating_sub(1),
            ',' if depth == 0 => {
                parts.push(&text[from..at]);
                from = at + 1;
            }
            _ => {}
        }
    }
    parts.push(&text[from..]);
    parts
}

/// The bracket depth `line` leaves open.
pub(super) fn depth_change(line: &str) -> isize {
    line.chars()
        .map(|c| match c {
            '[' | '(' | '{' => 1,
            ']' | ')' | '}' => -1,
            _ => 0,
        })
        .sum()
}

/// A trailer's statements, or `None` where it holds anything else.
pub(super) fn trailer(lines: &[&str]) -> Option<Vec<Item>> {
    let mut items = Vec::new();
    let mut at = 0;
    while at < lines.len() {
        let line = lines[at];
        if line.trim().is_empty() {
            at += 1;
            continue;
        }
        if line.starts_with("from .") && line.contains(" import ") && depth_change(line) == 0 {
            items.push(Item::Import(line.to_string()));
            at += 1;
            continue;
        }
        if !line.starts_with("update_forward_refs(") {
            return None;
        }
        let mut call = String::new();
        let mut depth = 0isize;
        loop {
            let part = lines.get(at)?;
            call.push_str(part.trim());
            depth += depth_change(part);
            at += 1;
            if depth == 0 {
                break;
            }
        }
        let inner = call
            .strip_prefix("update_forward_refs(")?
            .strip_suffix(')')?;
        let mut parts = top_level_parts(inner)
            .into_iter()
            .map(str::trim)
            .filter(|part| !part.is_empty());
        let target = parts.next()?.to_string();
        let keywords = parts
            .map(|part| {
                let (name, value) = part.split_once('=')?;
                Some((name.to_string(), value.to_string()))
            })
            .collect::<Option<Vec<_>>>()?;
        items.push(Item::Call(target, keywords));
    }
    Some(items)
}

/// The single-line definition `name = …` of a module, if it writes one at its
/// top level.
fn alias_definition(module: &str, name: &str) -> Option<String> {
    let prefix = format!("{name} = ");
    module.lines().find_map(|line| {
        let value = line.strip_prefix(&prefix)?;
        (depth_change(value) == 0).then(|| value.to_string())
    })
}

/// The module `from .module import …` names, beside the file `rel`.
pub(super) fn sibling(rel: &str, module: &str) -> String {
    match rel.rsplit_once('/') {
        Some((dir, _)) => format!("{dir}/{module}.py"),
        None => format!("{module}.py"),
    }
}

/// The region from the first line the two sides differ at to the end of the
/// file, where crozier's trailer is Fern's with each cyclic alias passed by its
/// definition rather than imported.
pub(super) fn cyclic_alias_forward_ref(pair: &Pair<'_>) -> Result<Option<Region>, String> {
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
    // Fern's single-name imports crozier does not write: the inlined aliases,
    // each with the definition its module writes.
    let mut inlined = Vec::new();
    for item in &fern {
        let Item::Import(line) = item else { continue };
        if crozier.contains(item) {
            continue;
        }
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
        let Some(definition) = alias_definition(&text, name) else {
            return Ok(None);
        };
        inlined.push((line.clone(), name.to_string(), definition));
    }
    if inlined.is_empty() {
        return Ok(None);
    }
    let expected: Vec<Item> = fern
        .into_iter()
        .filter(|item| {
            !matches!(item, Item::Import(line) if inlined.iter().any(|(import, _, _)| import == line))
        })
        .map(|item| match item {
            Item::Call(target, keywords) => Item::Call(
                target,
                keywords
                    .into_iter()
                    .map(|(name, value)| {
                        match inlined.iter().find(|(_, alias, _)| *alias == name) {
                            Some((_, _, definition)) if value == name => (name, definition.clone()),
                            _ => (name, value),
                        }
                    })
                    .collect(),
            ),
            import => import,
        })
        .collect();
    if expected != crozier {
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

    const ALIAS: &str = "import typing\n\nfrom .typing_result import TypingResult\n\nMapTypingResult = typing.Dict[str, TypingResult]\n";

    const FERN: &str = r#"class Dict(UniversalBaseModel):
    value_type: "TypingResult"


from .map_typing_result import MapTypingResult
from .typed_class import TypedClass

update_forward_refs(
    Dict,
    MapTypingResult=MapTypingResult,
    TypedClass=TypedClass,
)
"#;

    const CROZIER: &str = r#"class Dict(UniversalBaseModel):
    value_type: "TypingResult"


from .typed_class import TypedClass

update_forward_refs(
    Dict,
    MapTypingResult=typing.Dict[str, TypingResult],
    TypedClass=TypedClass,
)
"#;

    fn region(fern: &str, crozier: &str, alias: &str) -> Option<Region> {
        let context = Context::from_sources(
            [("src/fern/types/map_typing_result.py", alias)],
            std::iter::empty(),
        );
        let fern: Vec<&str> = fern.split('\n').collect();
        let crozier: Vec<&str> = crozier.split('\n').collect();
        cyclic_alias_forward_ref(&Pair {
            rel: "src/fern/types/dict.py",
            fern: &fern,
            crozier: &crozier,
            context: &context,
        })
        .expect("no rule error")
    }

    #[test]
    fn an_alias_passed_by_its_definition_instead_of_imported_is_recognised() {
        let found = region(FERN, CROZIER, ALIAS).expect("the departure applies");
        assert_eq!((found.fern.start, found.crozier.start), (4, 4));
        // A one-line call, its deferred import and the blank after it gone.
        let fern = "x = 1\n\nfrom .remote_fields import RemoteFields\n\nupdate_forward_refs(FieldCall, RemoteFields=RemoteFields)\n";
        let crozier =
            "x = 1\n\nupdate_forward_refs(FieldCall, RemoteFields=typing.Dict[str, FieldCall])\n";
        let alias = "RemoteFields = typing.Dict[str, FieldCall]\n";
        let context = Context::from_sources(
            [("src/fern/types/remote_fields.py", alias)],
            std::iter::empty(),
        );
        let fern: Vec<&str> = fern.split('\n').collect();
        let crozier: Vec<&str> = crozier.split('\n').collect();
        let found = cyclic_alias_forward_ref(&Pair {
            rel: "src/fern/types/field_call.py",
            fern: &fern,
            crozier: &crozier,
            context: &context,
        })
        .expect("no rule error");
        assert!(found.is_some());
    }

    #[test]
    fn any_other_rewrite_of_the_trailer_is_refused() {
        // A value that is not the alias's definition.
        let wrong = CROZIER.replace("typing.Dict[str, TypingResult]", "typing.Any");
        assert!(region(FERN, &wrong, ALIAS).is_none());
        // Another import dropped beside the alias's.
        let dropped = CROZIER.replace("from .typed_class import TypedClass\n", "");
        assert!(region(FERN, &dropped, ALIAS).is_none());
        // The import dropped but the keyword still passing the name.
        let kept = CROZIER.replace("typing.Dict[str, TypingResult]", "MapTypingResult");
        assert!(region(FERN, &kept, ALIAS).is_none());
        // A module that does not define the alias on one line.
        assert!(region(
            FERN,
            CROZIER,
            "MapTypingResult = typing.Dict[\n    str, TypingResult\n]\n"
        )
        .is_none());
        // A change outside the trailer.
        let body = CROZIER.replace("value_type: \"TypingResult\"", "value_type: \"Other\"");
        assert!(region(FERN, &body, ALIAS).is_none());
        // Nothing inlined: nothing for this rule to account for.
        assert!(region(FERN, FERN, ALIAS).is_none());
    }
}
