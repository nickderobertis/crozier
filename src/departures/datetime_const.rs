//! `const-member-over-unparseable-datetime`: a property typed by a union of a
//! `date-time` string and a constant string (`anyOf: [{type: string, format:
//! date-time}, {const: now}]`), whose worked value is the constant. The
//! certified pair passes the constant through the date-time alternative's
//! constructor, `datetime.datetime.fromisoformat("now")`, which raises
//! `ValueError`; crozier passes the constant's own member
//! (`InvalidInvalidAfterOne.NOW`) or string (`"now"`).

use std::collections::BTreeMap;

use super::{Pair, Region};

/// Every property's constant alternatives, by wire name, where the property's
/// `anyOf`/`oneOf` also admits a `date-time` string.
fn datetime_constants(source: &crate::openapi::OpenApi) -> BTreeMap<String, Vec<String>> {
    let mut out: BTreeMap<String, Vec<String>> = BTreeMap::new();
    super::visit_source_schemas(Some(source), &mut |schema| {
        for (wire, property) in &schema.properties {
            let members: Vec<&crate::openapi::Schema> = property
                .any_of
                .iter()
                .chain(&property.one_of)
                .flatten()
                .collect();
            let datetime = members
                .iter()
                .any(|member| member.format.as_deref() == Some("date-time"));
            if !datetime {
                continue;
            }
            for member in members {
                let constant = member.const_value.as_ref().or_else(|| {
                    member
                        .enum_values
                        .as_ref()
                        .filter(|values| values.len() == 1)
                        .and_then(|values| values.first())
                });
                if let Some(text) = constant.and_then(serde_json::Value::as_str) {
                    out.entry(wire.clone()).or_default().push(text.to_string());
                }
            }
        }
    });
    out
}

/// The member name crozier's enum gives a constant: `now` is `NOW`.
fn member_name(constant: &str) -> String {
    constant
        .chars()
        .map(|c| {
            if c.is_ascii_alphanumeric() {
                c.to_ascii_uppercase()
            } else {
                '_'
            }
        })
        .collect()
}

/// What one line of a differing run is to this departure.
#[derive(Debug, Clone, PartialEq, Eq)]
enum Line {
    /// Fern's `import datetime`, or crozier's `from <package> import …`.
    Import,
    /// A keyword argument passing a constant, as `(keyword, constant)`.
    Call(String, String),
}

fn fern_line(line: &str, constants: &BTreeMap<String, Vec<String>>) -> Option<Line> {
    if line.trim() == "import datetime" {
        return Some(Line::Import);
    }
    let (_, keyword, value) = super::keyword_argument_line(line)?;
    let constant = value
        .strip_prefix("datetime.datetime.fromisoformat(\"")?
        .strip_suffix("\")")?;
    // A value the constructor parses is no defect.
    if constant.starts_with(|c: char| c.is_ascii_digit()) {
        return None;
    }
    constants
        .iter()
        .any(|(wire, values)| {
            super::argument_names(wire, keyword) && values.iter().any(|value| value == constant)
        })
        .then(|| Line::Call(keyword.to_string(), constant.to_string()))
}

fn crozier_line(line: &str, constants: &BTreeMap<String, Vec<String>>) -> Option<Line> {
    let trimmed = line.trim();
    if trimmed.starts_with("from ") && trimmed.contains(" import ") {
        return Some(Line::Import);
    }
    let (_, keyword, value) = super::keyword_argument_line(line)?;
    constants.iter().find_map(|(wire, values)| {
        if !super::argument_names(wire, keyword) {
            return None;
        }
        values
            .iter()
            .find(|constant| {
                value == format!("\"{constant}\"")
                    || value.split_once('.').is_some_and(|(class, member)| {
                        super::python_identifier(class) && member == member_name(constant)
                    })
            })
            .map(|constant| Line::Call(keyword.to_string(), constant.clone()))
    })
}

/// The region rule: the first run of lines the alignment leaves unpaired that
/// holds only such argument lines (each Fern's paired with crozier's, keyword
/// and constant alike) and the imports they move, in a file where at least
/// one such argument differs.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let constants = pair
        .context
        .derived("datetime_constants", || datetime_constants(source));
    if constants.is_empty() {
        return Ok(None);
    }
    let ops = pair.alignment();
    let mut runs = Vec::new();
    let mut index = 0;
    let (mut next_fern, mut next_crozier) = (0, 0);
    while index < ops.len() {
        if let crate::parity::Op::Equal(i, j) = ops[index] {
            (next_fern, next_crozier) = (i + 1, j + 1);
            index += 1;
            continue;
        }
        let (mut removed, mut added) = (Vec::new(), Vec::new());
        while let Some(op) = ops.get(index) {
            match *op {
                crate::parity::Op::Delete(i) => removed.push(i),
                crate::parity::Op::Insert(j) => added.push(j),
                crate::parity::Op::Equal(..) => break,
            }
            index += 1;
        }
        let fern: Option<Vec<Line>> = removed
            .iter()
            .map(|&i| fern_line(pair.fern[i], &constants))
            .collect();
        let crozier: Option<Vec<Line>> = added
            .iter()
            .map(|&j| crozier_line(pair.crozier[j], &constants))
            .collect();
        let (Some(fern), Some(crozier)) = (fern, crozier) else {
            continue;
        };
        let calls = |lines: &[Line]| -> Vec<Line> {
            lines
                .iter()
                .filter(|line| matches!(line, Line::Call(..)))
                .cloned()
                .collect()
        };
        if calls(&fern) != calls(&crozier) {
            continue;
        }
        let region = Region {
            fern: removed.first().map_or(next_fern..next_fern, |&start| {
                start..removed[removed.len() - 1] + 1
            }),
            crozier: added.first().map_or(next_crozier..next_crozier, |&start| {
                start..added[added.len() - 1] + 1
            }),
        };
        runs.push((region, !calls(&fern).is_empty()));
    }
    // Imports move only beside an argument this departure accounts for.
    if !runs.iter().any(|(_, call)| *call) {
        return Ok(None);
    }
    Ok(runs.into_iter().next().map(|(region, _)| region))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn context() -> Context {
        Context::default().with_source_document(
            serde_json::from_value(serde_json::json!({
                "openapi": "3.1.0", "info": {"title": "t", "version": "1"}, "paths": {},
                "components": {"schemas": {"Invalid": {"type": "object",
                    "required": ["invalidAfter"],
                    "properties": {"invalidAfter": {"anyOf": [
                        {"type": "string", "format": "date-time"}, {"const": "now"}]}}}}}
            }))
            .expect("a document"),
        )
    }

    fn region_of(fern: &[&str], crozier: &[&str]) -> Option<Region> {
        let context = context();
        region(&Pair {
            rel: "reference.md",
            fern,
            crozier,
            context: &context,
        })
        .expect("the rule runs")
    }

    const FERN: [&str; 6] = [
        "from fern import FernApi",
        "import datetime",
        "client = FernApi()",
        "client.payloads.invalidate(",
        "    invalid_after=datetime.datetime.fromisoformat(\"now\"),",
        ")",
    ];

    #[test]
    fn the_constant_s_member_or_string_and_its_import_are_claimed() {
        let enums = [
            "from fern import FernApi",
            "from fern.payloads import InvalidInvalidAfterOne",
            "client = FernApi()",
            "client.payloads.invalidate(",
            "    invalid_after=InvalidInvalidAfterOne.NOW,",
            ")",
        ];
        assert_eq!(
            region_of(&FERN, &enums),
            Some(Region {
                fern: 1..2,
                crozier: 1..2
            })
        );
        let literals = [
            "from fern import FernApi",
            "client = FernApi()",
            "client.payloads.invalidate(",
            "    invalid_after=\"now\",",
            ")",
        ];
        assert_eq!(
            region_of(&FERN, &literals),
            Some(Region {
                fern: 1..2,
                crozier: 1..1
            })
        );
        // Once the import is accounted for, the argument is.
        let fern_after: Vec<&str> = FERN
            .iter()
            .copied()
            .filter(|l| *l != "import datetime")
            .collect();
        let literals_after: Vec<&str> = literals.to_vec();
        assert_eq!(
            region_of(&fern_after, &literals_after),
            Some(Region {
                fern: 3..4,
                crozier: 3..4
            })
        );
    }

    #[test]
    fn any_other_value_or_a_lone_import_is_refused() {
        let other = [
            "from fern import FernApi",
            "client = FernApi()",
            "client.payloads.invalidate(",
            "    invalid_after=\"later\",",
            ")",
        ];
        assert_eq!(region_of(&FERN, &other), None);
        // A parseable date-time is no defect.
        let fern = [
            "client.payloads.invalidate(",
            "    invalid_after=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),",
            ")",
        ];
        let crozier = [
            "client.payloads.invalidate(",
            "    invalid_after=\"now\",",
            ")",
        ];
        assert_eq!(region_of(&fern, &crozier), None);
        // An import moved with no such argument beside it.
        let fern = ["from fern import FernApi", "import datetime", "x = 1"];
        let crozier = ["from fern import FernApi", "x = 1"];
        assert_eq!(region_of(&fern, &crozier), None);
    }
}
