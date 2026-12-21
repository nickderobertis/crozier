//! `nullable-object-variant-example`: a worked example constructing the
//! wrapper of a discriminated union member that is a nullable object, whose
//! wrapper holds the member whole in an optional `value` (ogcapi-gpkg's
//! `GeometryGeoJson_Point` over the nullable `pointGeoJSON`, `7aa3e80e307f`).
//! The certified pair writes the wrapper with no value: an empty `point=,`
//! argument in `README.md` and `reference.md`, which is not Python, and a bare
//! `GeometryGeoJson_Point()` in each `client.py` docstring, which sends a
//! geometry without the coordinates its schema requires. crozier constructs the
//! member from its example (`value=PointGeoJson(...)`).
//!
//! [`region`] recognises one such constructor in crozier's example, and Fern's
//! example at the nearest place: the same lines, apart from the wrapper's
//! argument (Fern's empty one, or none at all) and the example's imports, which
//! are Fern's once each name only that argument uses is dropped from them.

use super::{python_identifier, Pair, Region};

/// The leading whitespace of `line`, in bytes.
fn indent(line: &str) -> usize {
    line.len() - line.trim_start().len()
}

/// Whether `text` names `name` as a whole identifier.
fn names(text: &str, name: &str) -> bool {
    text.split(|character: char| !character.is_ascii_alphanumeric() && character != '_')
        .any(|word| word == name)
}

/// The index of the line opening the example holding line `at`: a Markdown
/// fence or a docstring's `--------` underline.
fn example_opening(lines: &[&str], at: usize) -> Option<usize> {
    (0..at).rev().find(|index| {
        let line = lines[*index].trim();
        line.starts_with("```") || line == "--------"
    })
}

/// One wrapper constructor of crozier's example: the line opening it
/// (`geometry=GeometryGeoJson_Point(`), its `value=` argument's lines, and the
/// line closing it (`),`).
struct Construct {
    opener: usize,
    argument: std::ops::Range<usize>,
    close: usize,
}

/// The wrapper constructor opening on line `at` of `lines`, when it is one of
/// `wrappers` and holds nothing but a `value=` argument laid over several lines.
fn construct(lines: &[&str], at: usize, wrappers: &[String]) -> Option<Construct> {
    let line = lines[at];
    let depth = indent(line);
    let call = line.trim_start().strip_suffix('(')?;
    let class = call.split_once('=').map_or(call, |(_, class)| class);
    if !wrappers.iter().any(|wrapper| wrapper == class) {
        return None;
    }
    let value = lines.get(at + 1)?;
    if indent(value) != depth + 4
        || !value.trim_start().starts_with("value=")
        || !value.ends_with('(')
    {
        return None;
    }
    let argument_close = (at + 2..lines.len()).find(|index| indent(lines[*index]) <= depth + 4)?;
    let closing = lines[argument_close].trim_start();
    if indent(lines[argument_close]) != depth + 4 || !matches!(closing, ")" | "),") {
        return None;
    }
    let close = argument_close + 1;
    let wrapper_close = lines.get(close)?;
    (indent(wrapper_close) == depth && wrapper_close.trim_start().starts_with(')')).then_some(
        Construct {
            opener: at,
            argument: at + 1..argument_close + 1,
            close,
        },
    )
}

/// Where a worked example is written, which decides Fern's form of the
/// constructor.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Example {
    /// A fenced block of `README.md` or `reference.md`.
    Markdown,
    /// A `client.py` docstring.
    Docstring,
}

impl Example {
    /// The lines Fern's constructor takes.
    fn fern_lines(self) -> usize {
        match self {
            Example::Markdown => 3,
            Example::Docstring => 1,
        }
    }
}

/// Fern's lines for the constructor: in Markdown the wrapper opened, an empty
/// argument and the wrapper closed; in a docstring the wrapper closed on its
/// opening line. Whether `fern` holds them at `at`.
fn fern_construct(example: Example, fern: &[&str], at: usize, opener: &str, close: &str) -> bool {
    match example {
        Example::Markdown => {
            let depth = indent(opener);
            fern.get(at) == Some(&opener)
                && fern.get(at + 1).is_some_and(|line| {
                    indent(line) == depth + 4
                        && line
                            .trim_start()
                            .strip_suffix("=,")
                            .is_some_and(python_identifier)
                })
                && fern.get(at + 2) == Some(&close)
        }
        Example::Docstring => fern
            .get(at)
            .is_some_and(|line| *line == format!("{opener}{}", close.trim_start())),
    }
}

/// An example's statements before its call: an import (`from … import …`, on
/// one line or parenthesized over several) as its module and names, any other
/// line as itself.
#[derive(Debug, PartialEq, Eq)]
enum Statement<'l> {
    Import(&'l str, Vec<&'l str>),
    Line(&'l str),
}

/// `lines` read as [`Statement`]s, each with the number of lines it takes.
fn statements<'l>(lines: &[&'l str]) -> Option<Vec<(Statement<'l>, usize)>> {
    let mut out = Vec::new();
    let mut index = 0;
    while index < lines.len() {
        let trimmed = lines[index].trim_start();
        let Some((module, imported)) = trimmed
            .strip_prefix("from ")
            .and_then(|rest| rest.split_once(" import "))
        else {
            out.push((Statement::Line(lines[index]), 1));
            index += 1;
            continue;
        };
        if imported == "(" {
            let end = (index + 1..lines.len()).find(|at| lines[*at].trim() == ")")?;
            let listed: Option<Vec<&str>> = lines[index + 1..end]
                .iter()
                .map(|line| {
                    line.trim()
                        .strip_suffix(',')
                        .filter(|name| python_identifier(name))
                })
                .collect();
            out.push((Statement::Import(module, listed?), end + 1 - index));
            index = end + 1;
        } else {
            let listed: Vec<&str> = imported.split(", ").collect();
            if !listed.iter().all(|name| python_identifier(name)) {
                return None;
            }
            out.push((Statement::Import(module, listed), 1));
            index += 1;
        }
    }
    Some(out)
}

/// The region where crozier's example constructs a nullable member's wrapper
/// that Fern's leaves without a value, each other line of the example up to
/// the constructor the same, apart from imports Fern's once the names only the
/// `value=` argument uses are dropped.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let wrappers: Vec<String> = pair
        .context
        .source_nullable_wrappers
        .get_or_init(|| crate::ir::nullable_object_wrappers(source))
        .iter()
        .map(|wrapper| wrapper.class_name.clone())
        .collect();
    if wrappers.is_empty() {
        return Ok(None);
    }
    let example = if super::DOCS_FILES.contains(&pair.rel) {
        Example::Markdown
    } else {
        Example::Docstring
    };
    let lines = pair.crozier;
    for at in 0..lines.len() {
        let Some(found) = construct(lines, at, &wrappers) else {
            continue;
        };
        let Some(start) = example_opening(lines, found.opener) else {
            continue;
        };
        let (opener, close) = (lines[found.opener], lines[found.close]);
        // Fern's example opens on the same line as crozier's (the fence or the
        // underline) and constructs the wrapper the same number of statements
        // later; the nearest such place is Fern's.
        let theirs = pair
            .fern
            .iter()
            .enumerate()
            .filter(|(index, _)| fern_construct(example, pair.fern, *index, opener, close))
            .filter_map(|(index, _)| {
                let fern_start = example_opening(pair.fern, index)?;
                (pair.fern[fern_start] == lines[start]).then_some((fern_start, index))
            })
            .min_by_key(|(fern_start, _)| fern_start.abs_diff(start));
        let Some((fern_start, fern_opener)) = theirs else {
            continue;
        };
        let (Some(ours), Some(fern)) = (
            statements(&lines[start + 1..found.opener]),
            statements(&pair.fern[fern_start + 1..fern_opener]),
        ) else {
            continue;
        };
        // Every name crozier imports for the argument alone: one no other line
        // of the example uses, an import's own lines (one name a line, where it
        // is parenthesized) apart.
        let kept: Vec<&str> = ours
            .iter()
            .filter_map(|(statement, _)| match statement {
                Statement::Line(line) => Some(*line),
                Statement::Import(..) => None,
            })
            .chain(lines[found.close..].iter().copied().take_while(|line| {
                !(line.trim_start().starts_with("```") || line.trim() == "\"\"\"")
            }))
            .collect();
        let argument = &lines[found.argument.clone()];
        let dropped = |name: &str| {
            argument.iter().any(|line| names(line, name))
                && !kept.iter().any(|line| names(line, name))
        };
        if ours.len() != fern.len() {
            continue;
        }
        // The first statement that differs opens the region; any other
        // difference before the constructor is no part of this departure.
        let mut first: Option<(usize, usize)> = None;
        let (mut crozier_at, mut fern_at) = (start + 1, fern_start + 1);
        let mut same = true;
        for ((statement, crozier_lines), (fern_statement, fern_lines)) in ours.iter().zip(&fern) {
            if statement != fern_statement {
                let explained = match (statement, fern_statement) {
                    (
                        Statement::Import(module, listed),
                        Statement::Import(fern_module, fern_listed),
                    ) => {
                        module == fern_module
                            && listed
                                .iter()
                                .copied()
                                .filter(|name| !dropped(name))
                                .eq(fern_listed.iter().copied())
                    }
                    _ => false,
                };
                if !explained {
                    same = false;
                    break;
                }
                first.get_or_insert((crozier_at, fern_at));
            }
            crozier_at += crozier_lines;
            fern_at += fern_lines;
        }
        if !same {
            continue;
        }
        let fern_end = fern_opener + example.fern_lines();
        let (crozier_from, fern_from) = first.unwrap_or((found.opener, fern_opener));
        return Ok(Some(Region {
            fern: fern_from..fern_end,
            crozier: crozier_from..found.close + 1,
        }));
    }
    Ok(None)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn statements_read_one_line_and_parenthesized_imports() {
        let lines = [
            "from fern import (",
            "    AsyncFernApi,",
            "    PointGeoJson,",
            ")",
            "from fern import FernApi, PointGeoJson",
            "client = FernApi()",
        ];
        assert_eq!(
            statements(&lines),
            Some(vec![
                (
                    Statement::Import("fern", vec!["AsyncFernApi", "PointGeoJson"]),
                    4
                ),
                (
                    Statement::Import("fern", vec!["FernApi", "PointGeoJson"]),
                    1
                ),
                (Statement::Line("client = FernApi()"), 1),
            ])
        );
        assert_eq!(
            statements(&["from fern import (", "    Not An Identifier,", ")"]),
            None
        );
    }

    #[test]
    fn a_wrapper_construct_holds_only_a_multi_line_value() {
        let wrappers = ["GeometryGeoJson_Point".to_string()];
        let lines = [
            "    geometry=GeometryGeoJson_Point(",
            "        value=PointGeoJson(",
            "            coordinates=[1.1],",
            "        )",
            "    ),",
        ];
        let found = construct(&lines, 0, &wrappers).expect("the wrapper construct");
        assert_eq!((found.opener, found.argument, found.close), (0, 1..4, 4));
        // A wrapper the source names no nullable member of is not one.
        assert!(construct(&lines, 0, &["Other_Point".to_string()]).is_none());
        // A one-line value is not this construct.
        let one_line = [
            "    geometry=GeometryGeoJson_Point(",
            "        value=None,",
            "    ),",
        ];
        assert!(construct(&one_line, 0, &wrappers).is_none());
    }

    #[test]
    fn fern_constructs_the_wrapper_empty() {
        let opener = "    geometry=GeometryGeoJson_Point(";
        let markdown = [opener, "        point=,", "    ),"];
        assert!(fern_construct(
            Example::Markdown,
            &markdown,
            0,
            opener,
            "    ),"
        ));
        assert!(!fern_construct(
            Example::Markdown,
            &[
                "    geometry=GeometryGeoJson_Point(",
                "        point=1,",
                "    ),"
            ],
            0,
            opener,
            "    ),"
        ));
        let docstring = ["    geometry=GeometryGeoJson_Point(),"];
        assert!(fern_construct(
            Example::Docstring,
            &docstring,
            0,
            opener,
            "    ),"
        ));
        assert!(!fern_construct(
            Example::Docstring,
            &markdown,
            0,
            opener,
            "    ),"
        ));
    }
}
