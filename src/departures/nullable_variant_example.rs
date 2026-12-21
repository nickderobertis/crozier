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

    /// The sibling-comparison case `nullable-object-variant-example`'s
    /// document: `Geometry`'s member `Point` is a nullable object.
    const DOCUMENT: &str = r##"{"openapi": "3.0.3", "info": {"title": "t", "version": "1"},
      "paths": {"/features/{featureId}": {"put": {"operationId": "putFeature",
        "parameters": [{"name": "featureId", "in": "path", "required": true, "schema": {"type": "string"}}],
        "requestBody": {"required": true, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Feature"}}}},
        "responses": {"204": {"description": "Stored."}}}}},
      "components": {"schemas": {
        "Point": {"type": "object", "nullable": true, "required": ["type", "coordinates"],
                  "properties": {"type": {"type": "string", "enum": ["Point"]},
                                 "coordinates": {"type": "array", "minItems": 2, "items": {"type": "number"}}}},
        "Line": {"type": "object", "required": ["type", "coordinates"],
                 "properties": {"type": {"type": "string", "enum": ["LineString"]},
                                "coordinates": {"type": "array", "items": {"type": "array", "items": {"type": "number"}}}}},
        "Geometry": {"oneOf": [{"$ref": "#/components/schemas/Point"}, {"$ref": "#/components/schemas/Line"}]},
        "Feature": {"type": "object", "required": ["type", "geometry"],
                    "properties": {"type": {"type": "string", "enum": ["Feature"]},
                                   "geometry": {"nullable": true, "$ref": "#/components/schemas/Geometry"}}}}}}"##;

    /// `README.md`'s first worked example, as each side writes it.
    fn readme(fern: bool) -> Vec<&'static str> {
        let mut lines = vec![
            "## Usage",
            "",
            "```python",
            if fern {
                "from fern import FernApi, FeatureType, Geometry_Point"
            } else {
                "from fern import FernApi, FeatureType, Geometry_Point, Point, PointType"
            },
            "",
            "client = FernApi()",
            "",
            "client.put_feature(",
            "    feature_id=\"featureId\",",
            "    type=FeatureType.FEATURE,",
            "    geometry=Geometry_Point(",
        ];
        if fern {
            lines.push("        point=,");
        } else {
            lines.extend([
                "        value=Point(",
                "            type=PointType.POINT,",
                "            coordinates=[",
                "                1.1",
                "            ],",
                "        )",
            ]);
        }
        lines.extend(["    ),", ")", "```", ""]);
        lines
    }

    /// `client.py`'s docstring example, as each side writes it.
    fn docstring(fern: bool) -> Vec<&'static str> {
        let mut lines = vec![
            "        Examples",
            "        --------",
            if fern {
                "        from fern import FeatureType, FernApi, Geometry_Point"
            } else {
                "        from fern import FeatureType, FernApi, Geometry_Point, Point, PointType"
            },
            "",
            "        client = FernApi()",
            "        client.put_feature(",
            "            feature_id=\"featureId\",",
            "            type=FeatureType.FEATURE,",
        ];
        if fern {
            lines.push("            geometry=Geometry_Point(),");
        } else {
            lines.extend([
                "            geometry=Geometry_Point(",
                "                value=Point(",
                "                    type=PointType.POINT,",
                "                    coordinates=[1.1],",
                "                )",
                "            ),",
            ]);
        }
        lines.extend(["        )", "        \"\"\""]);
        lines
    }

    fn outcome(
        rel: &str,
        fern: &[&str],
        crozier: &[&str],
        document: Option<&str>,
    ) -> Option<Region> {
        let context = match document {
            Some(document) => super::super::Context::default()
                .with_source_document(serde_json::from_str(document).expect("document")),
            None => super::super::Context::default(),
        };
        region(&Pair {
            rel,
            fern,
            crozier,
            context: &context,
        })
        .expect("rule")
    }

    #[test]
    fn the_rule_covers_the_markdown_constructor_from_its_import() {
        let (fern, crozier) = (readme(true), readme(false));
        // From the import whose extra names only `value=` uses, to the
        // wrapper's close: Fern's three lines, crozier's whole constructor.
        assert_eq!(
            outcome("README.md", &fern, &crozier, Some(DOCUMENT)),
            Some(Region {
                fern: 3..13,
                crozier: 3..18,
            })
        );
        // The same lines in reference.md are the same departure.
        assert!(outcome("reference.md", &fern, &crozier, Some(DOCUMENT)).is_some());
    }

    #[test]
    fn the_rule_covers_the_docstring_constructor_from_its_import() {
        let (fern, crozier) = (docstring(true), docstring(false));
        assert_eq!(
            outcome("src/fern/client.py", &fern, &crozier, Some(DOCUMENT)),
            Some(Region {
                fern: 2..9,
                crozier: 2..14,
            })
        );
        // Fern's Markdown form is not its docstring form.
        let mut markdown = fern.clone();
        markdown[8] = "            geometry=Geometry_Point(";
        markdown.splice(9..9, ["                point=,", "            ),"]);
        assert_eq!(
            outcome("src/fern/client.py", &markdown, &crozier, Some(DOCUMENT)),
            None
        );
    }

    #[test]
    fn the_rule_abstains_on_any_other_difference_or_source() {
        let (fern, crozier) = (readme(true), readme(false));
        // An identical import before the constructor opens the region there.
        let mut imported = crozier.clone();
        imported[3] = "from fern import FernApi, FeatureType, Geometry_Point";
        assert_eq!(
            outcome("README.md", &fern, &imported, Some(DOCUMENT)),
            Some(Region {
                fern: 10..13,
                crozier: 10..18,
            })
        );
        // Another statement that differs before the constructor is no part of it.
        let mut other = crozier.clone();
        other[5] = "client = FernApi(timeout=1.0)";
        assert_eq!(outcome("README.md", &fern, &other, Some(DOCUMENT)), None);
        // Nor an import dropping a name another line of the example still uses.
        let mut used = crozier.clone();
        used[8] = "    feature_id=str(PointType.POINT),";
        let mut fern_used = fern.clone();
        fern_used[8] = used[8];
        assert_eq!(
            outcome("README.md", &fern_used, &used, Some(DOCUMENT)),
            None
        );
        // Nor an example with a statement Fern's lacks.
        let mut extra = crozier.clone();
        extra.insert(5, "import os");
        assert_eq!(outcome("README.md", &fern, &extra, Some(DOCUMENT)), None);
        // Nor a Fern example whose wrapper takes a real argument.
        let mut filled = fern.clone();
        filled[11] = "        point=1,";
        assert_eq!(
            outcome("README.md", &filled, &crozier, Some(DOCUMENT)),
            None
        );
        // Nor a file holding no worked example, a comparison with no source
        // document, or a document whose member is not nullable.
        assert_eq!(
            outcome(
                "src/fern/types/geometry.py",
                &fern,
                &crozier,
                Some(DOCUMENT)
            ),
            None
        );
        assert_eq!(outcome("README.md", &fern, &crozier, None), None);
        let required = DOCUMENT.replace(
            r#""type": "object", "nullable": true,"#,
            r#""type": "object","#,
        );
        assert_eq!(outcome("README.md", &fern, &crozier, Some(&required)), None);
        // Nor a constructor outside any example.
        let unfenced: Vec<&str> = crozier
            .iter()
            .copied()
            .filter(|line| *line != "```python")
            .collect();
        assert_eq!(outcome("README.md", &fern, &unfenced, Some(DOCUMENT)), None);
    }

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
