//! `inline-allof-required-override`: a JSON request body composing a `$ref`
//! parent with an inline `allOf` member that redeclares one of the parent's
//! properties and lists it in its own `required` (entity-manager's
//! `create-user`: `roleId` and `resourceGroupIds`, read-only in the parent).
//! The certified pair keeps the parent's lowered, optional argument, so its
//! method lets a caller leave out a property the body requires and its worked
//! call does. crozier requires the argument and passes it.
//!
//! The rule accounts for the argument alone, in each place a method spells
//! it: its signature line, its docstring row, the keyword forwarding it, the
//! worked call's argument and its `reference.md` parameter block. Every other
//! line of the method must be the pair's.

use std::collections::BTreeSet;

use super::{
    argument_names, python_method_name, reference_parameter_block, reference_parameters,
    source_operations, Pair, Region,
};
use crate::openapi::{OpenApi, Schema};

/// Whether `schema`, through its references and `allOf` members, declares the
/// property `name`.
fn declares(source: &OpenApi, schema: &Schema, name: &str, depth: usize) -> bool {
    if depth > 16 {
        return false;
    }
    let target = schema
        .reference
        .as_deref()
        .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
        .and_then(|key| source.components.schemas.get(key));
    if let Some(target) = target {
        return declares(source, target, name, depth + 1);
    }
    schema.properties.contains_key(name)
        || [&schema.all_of, &schema.discarded_all_of]
            .into_iter()
            .flatten()
            .flatten()
            .any(|member| declares(source, member, name, depth + 1))
}

/// The wire name of every property an inline `allOf` member of a JSON request
/// body redeclares over a `$ref` member and requires.
fn overridden(source: &OpenApi) -> BTreeSet<String> {
    let mut out = BTreeSet::new();
    for (operation, _) in source_operations(source) {
        let Some(body) = operation.request_body.as_ref() else {
            continue;
        };
        let schemas = body
            .content
            .iter()
            .filter(|(media, _)| media.contains("json"))
            .filter_map(|(_, content)| content.schema.as_ref());
        for schema in schemas {
            let members: Vec<&Schema> = [&schema.all_of, &schema.discarded_all_of]
                .into_iter()
                .flatten()
                .flatten()
                .collect();
            let (parents, inline): (Vec<&Schema>, Vec<&Schema>) = members
                .into_iter()
                .partition(|member| member.reference.is_some());
            for member in inline {
                for name in &member.required {
                    if member.properties.contains_key(name)
                        && parents
                            .iter()
                            .any(|parent| declares(source, parent, name, 0))
                    {
                        out.insert(name.clone());
                    }
                }
            }
        }
    }
    out
}

/// Whether `keyword` is the argument one of `fields` is passed as.
fn overrides(fields: &BTreeSet<String>, keyword: &str) -> bool {
    fields.iter().any(|wire| argument_names(wire, keyword))
}

/// The bounds of the differing lines of `fern` and `crozier`, each given with
/// its offset: what is left once their common leading and trailing lines are
/// set aside. `None` where nothing differs.
fn differing(
    fern: (usize, &[&str]),
    crozier: (usize, &[&str]),
) -> Option<(std::ops::Range<usize>, std::ops::Range<usize>)> {
    let (fern_at, fern) = fern;
    let (crozier_at, crozier) = crozier;
    let leading = fern
        .iter()
        .zip(crozier)
        .take_while(|(left, right)| left == right)
        .count();
    let trailing = fern[leading..]
        .iter()
        .rev()
        .zip(crozier[leading..].iter().rev())
        .take_while(|(left, right)| left == right)
        .count();
    let (fern_end, crozier_end) = (fern.len() - trailing, crozier.len() - trailing);
    (leading < fern_end || leading < crozier_end).then(|| {
        (
            fern_at + leading..fern_at + fern_end,
            crozier_at + leading..crozier_at + crozier_end,
        )
    })
}

/// The net brackets `line` opens, outside its string literals.
fn opened(line: &str) -> isize {
    let (mut quote, mut escaped, mut net) = (None, false, 0);
    for character in line.chars() {
        match quote {
            Some(open) => {
                if escaped {
                    escaped = false;
                } else if character == '\\' {
                    escaped = true;
                } else if character == open {
                    quote = None;
                }
            }
            None => match character {
                '"' | '\'' => quote = Some(character),
                '(' | '[' | '{' => net += 1,
                ')' | ']' | '}' => net -= 1,
                _ => {}
            },
        }
    }
    net
}

/// Whether a method's differing lines are the overridden arguments alone.
/// crozier's lines for one — `name: T,`, the docstring row `name : T`, the
/// forwarding `name=name,` and a worked call's `name=…,` — are set aside, each
/// of the first three against the pair's line for the same argument
/// (`name: typing.Optional[T] = OMIT,`, `name : typing.Optional[T]`, the same
/// forwarding line). What remains must be the pair's lines in the pair's
/// order, blank lines aside, with a required argument among those set aside.
fn method_lines_hold(fields: &BTreeSet<String>, fern: &[&str], crozier: &[&str]) -> bool {
    let mut owed: Vec<String> = Vec::new();
    let mut kept: Vec<&str> = Vec::new();
    let mut required = false;
    let mut at = 0;
    while let Some(line) = crozier.get(at) {
        at += 1;
        let text = line.trim_start();
        let indent = &line[..line.len() - text.len()];
        if let Some((name, annotation)) = text
            .strip_suffix(',')
            .and_then(|field| field.split_once(": "))
            .filter(|(name, annotation)| overrides(fields, name) && !annotation.contains(" = "))
        {
            owed.push(format!(
                "{indent}{name}: typing.Optional[{annotation}] = OMIT,"
            ));
            required = true;
        } else if let Some((name, annotation)) = text
            .split_once(" : ")
            .filter(|(name, _)| overrides(fields, name))
        {
            owed.push(format!("{indent}{name} : typing.Optional[{annotation}]"));
        } else if let Some((name, value)) = text
            .split_once('=')
            .filter(|(name, _)| overrides(fields, name))
        {
            if value.strip_suffix(',') == Some(name) {
                owed.push((*line).to_string());
                continue;
            }
            // A worked call's argument, to the line closing what it opens.
            let mut open = opened(line);
            while open > 0 {
                let Some(next) = crozier.get(at) else {
                    return false;
                };
                open += opened(next);
                at += 1;
            }
        } else if !text.is_empty() {
            kept.push(line);
        }
    }
    let mut theirs: Vec<&str> = Vec::new();
    for line in fern.iter().filter(|line| !line.trim().is_empty()) {
        match owed.iter().position(|expected| expected == line) {
            Some(found) => {
                owed.remove(found);
            }
            None => theirs.push(line),
        }
    }
    let blank = |lines: &[&str]| lines.iter().filter(|line| line.trim().is_empty()).count();
    required && owed.is_empty() && theirs == kept && blank(fern) == blank(crozier)
}

/// The end of the method opening on line `start` of `lines`: the next method
/// or class, or the end of the file.
fn method_end(lines: &[&str], start: usize) -> usize {
    (start + 1..lines.len())
        .find(|&index| {
            python_method_name(lines[index]).is_some() || lines[index].starts_with("class ")
        })
        .unwrap_or(lines.len())
}

/// A client module's method whose differing lines are the overridden
/// arguments alone.
fn method_region(pair: &Pair<'_>, fields: &BTreeSet<String>) -> Option<Region> {
    let (fern, crozier) = (pair.fern, pair.crozier);
    for (start, line) in crozier.iter().enumerate() {
        if python_method_name(line).is_none() {
            continue;
        }
        // The same `def` line, counted among its repeats: a module's sync and
        // async classes spell theirs apart, two classes sharing one do not.
        let nth = crozier[..start].iter().filter(|seen| *seen == line).count();
        let Some(theirs) = fern
            .iter()
            .enumerate()
            .filter(|(_, seen)| *seen == line)
            .map(|(index, _)| index)
            .nth(nth)
        else {
            continue;
        };
        let Some((fern_lines, crozier_lines)) = differing(
            (theirs, &fern[theirs..method_end(fern, theirs)]),
            (start, &crozier[start..method_end(crozier, start)]),
        ) else {
            continue;
        };
        if method_lines_hold(
            fields,
            &fern[fern_lines.clone()],
            &crozier[crozier_lines.clone()],
        ) {
            return Some(Region {
                fern: fern_lines,
                crozier: crozier_lines,
            });
        }
    }
    None
}

/// One `reference.md` parameter block: the argument it documents, its
/// annotation and its lines.
struct Block<'a> {
    name: &'a str,
    annotation: &'a str,
    lines: &'a [&'a str],
}

fn blocks<'a>(lines: &'a [&'a str], ranges: &[(usize, usize)]) -> Option<Vec<Block<'a>>> {
    ranges
        .iter()
        .map(|&(start, end)| {
            let (name, annotation, _, _) = reference_parameter_block(lines, start)?;
            Some(Block {
                name,
                annotation,
                lines: lines.get(start..end)?,
            })
        })
        .collect()
}

/// A method's `reference.md` parameter blocks where crozier documents an
/// overridden argument required and the pair documents it optional, later
/// in the list: every other block is the pair's, in the pair's order.
fn reference_region(pair: &Pair<'_>, fields: &BTreeSet<String>) -> Option<Region> {
    let corrected = reference_parameters(pair.crozier);
    for (key, theirs) in reference_parameters(pair.fern) {
        let Some(ours) = corrected.get(&key) else {
            continue;
        };
        let (Some(fern), Some(crozier)) = (blocks(pair.fern, &theirs), blocks(pair.crozier, ours))
        else {
            continue;
        };
        let moved: Vec<&Block<'_>> = crozier
            .iter()
            .filter(|block| overrides(fields, block.name))
            .collect();
        let holds = !moved.is_empty()
            && moved.iter().all(|block| {
                let optional = format!("typing.Optional[{}]", block.annotation);
                fern.iter().any(|other| {
                    other.name == block.name
                        && other.annotation == optional
                        && other.lines.len() == block.lines.len()
                        && other.lines.iter().zip(block.lines).all(|(left, right)| {
                            left == right
                                || left.replacen(&optional, block.annotation, 1) == **right
                        })
                })
            })
            && fern
                .iter()
                .filter(|block| !overrides(fields, block.name))
                .map(|block| block.lines)
                .eq(crozier
                    .iter()
                    .filter(|block| !overrides(fields, block.name))
                    .map(|block| block.lines));
        if !holds {
            continue;
        }
        let (Some(&(fern_start, _)), Some(&(_, fern_end))) = (theirs.first(), theirs.last()) else {
            continue;
        };
        let (Some(&(start, _)), Some(&(_, end))) = (ours.first(), ours.last()) else {
            continue;
        };
        if let Some((fern, crozier)) = differing(
            (fern_start, &pair.fern[fern_start..fern_end]),
            (start, &pair.crozier[start..end]),
        ) {
            return Some(Region { fern, crozier });
        }
    }
    None
}

/// The region rule: see the module docs.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let fields = pair.context.derived("overridden", || overridden(source));
    if fields.is_empty() {
        return Ok(None);
    }
    Ok(if pair.rel == "reference.md" {
        reference_region(pair, &fields)
    } else if pair.rel.ends_with("client.py") {
        method_region(pair, &fields)
    } else {
        None
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    /// `POST /users` composing `User` with an inline member that redeclares
    /// and requires `roleId`; `PUT /users` composing it with one that only
    /// adds `note`.
    fn context() -> Context {
        let body = |inline: serde_json::Value| {
            serde_json::json!({"content": {"application/json": {"schema": {"allOf": [
                {"$ref": "#/components/schemas/User"},
                inline
            ]}}}})
        };
        let document = serde_json::json!({
            "openapi": "3.0.3",
            "info": {"title": "Users", "version": "1"},
            "paths": {"/users": {
                "post": {
                    "operationId": "createUser",
                    "requestBody": body(serde_json::json!({
                        "type": "object",
                        "required": ["roleId"],
                        "properties": {"roleId": {"type": "string"}}
                    })),
                    "responses": {"204": {"description": "Created."}}
                },
                "put": {
                    "operationId": "replaceUser",
                    "requestBody": body(serde_json::json!({
                        "type": "object",
                        "required": ["note"],
                        "properties": {"note": {"type": "string"}}
                    })),
                    "responses": {"204": {"description": "Replaced."}}
                }
            }},
            "components": {"schemas": {"User": {
                "type": "object",
                "required": ["email"],
                "properties": {
                    "email": {"type": "string"},
                    "roleId": {"type": "string", "readOnly": true}
                }
            }}}
        });
        Context::default().with_source_document(serde_json::from_value(document).expect("a source"))
    }

    const FERN_METHOD: &[&str] = &[
        "    def create_user(",
        "        self,",
        "        *,",
        "        email: str,",
        "        role_id: typing.Optional[str] = OMIT,",
        "    ) -> None:",
        "        \"\"\"",
        "        email : str",
        "",
        "        role_id : typing.Optional[str]",
        "",
        "        client.create_user(",
        "            email=\"email\",",
        "        )",
        "        \"\"\"",
        "        self._raw_client.create_user(email=email, role_id=role_id)",
    ];

    const CROZIER_METHOD: &[&str] = &[
        "    def create_user(",
        "        self,",
        "        *,",
        "        role_id: str,",
        "        email: str,",
        "    ) -> None:",
        "        \"\"\"",
        "        role_id : str",
        "",
        "        email : str",
        "",
        "        client.create_user(",
        "            role_id=\"roleId\",",
        "            email=\"email\",",
        "        )",
        "        \"\"\"",
        "        self._raw_client.create_user(email=email, role_id=role_id)",
    ];

    #[test]
    fn only_a_property_an_inline_member_redeclares_and_requires_is_overridden() {
        let context = context();
        let source = context.source_document.as_ref().expect("a source");
        assert_eq!(overridden(source), BTreeSet::from(["roleId".to_string()]));
    }

    #[test]
    fn a_method_differing_by_the_overridden_argument_alone_is_the_departure() {
        let context = context();
        let region_of = |rel, fern: &[&str], crozier: &[&str]| {
            region(&Pair {
                rel,
                fern,
                crozier,
                context: &context,
            })
            .unwrap()
        };
        assert_eq!(
            region_of("src/fern/client.py", FERN_METHOD, CROZIER_METHOD),
            Some(Region {
                fern: 3..12,
                crozier: 3..13
            })
        );
        // Another argument made required, or another line changed, is none.
        let mut other_argument = CROZIER_METHOD.to_vec();
        other_argument[4] = "        email: bytes,";
        assert_eq!(
            region_of("src/fern/client.py", FERN_METHOD, &other_argument),
            None
        );
        let mut other_row = CROZIER_METHOD.to_vec();
        other_row[9] = "        email : bytes";
        assert_eq!(
            region_of("src/fern/client.py", FERN_METHOD, &other_row),
            None
        );
        // The pair's own optional argument on crozier's side is no departure.
        let mut still_optional = CROZIER_METHOD.to_vec();
        still_optional[3] = "        role_id: typing.Optional[str] = OMIT,";
        assert_eq!(
            region_of("src/fern/client.py", FERN_METHOD, &still_optional),
            None
        );
        // Outside a client module, and without a source document, nothing holds.
        assert_eq!(
            region_of("src/fern/types/user.py", FERN_METHOD, CROZIER_METHOD),
            None
        );
        let bare = Context::default();
        assert_eq!(
            region(&Pair {
                rel: "src/fern/client.py",
                fern: FERN_METHOD,
                crozier: CROZIER_METHOD,
                context: &bare,
            })
            .unwrap(),
            None
        );
    }

    #[test]
    fn a_property_the_inline_member_only_adds_is_no_departure() {
        let context = context();
        let rename = |lines: &[&str]| -> Vec<String> {
            lines
                .iter()
                .map(|line| line.replace("role_id", "note").replace("roleId", "note"))
                .collect()
        };
        let (fern, crozier) = (rename(FERN_METHOD), rename(CROZIER_METHOD));
        let fern: Vec<&str> = fern.iter().map(String::as_str).collect();
        let crozier: Vec<&str> = crozier.iter().map(String::as_str).collect();
        assert_eq!(
            region(&Pair {
                rel: "src/fern/client.py",
                fern: &fern,
                crozier: &crozier,
                context: &context,
            })
            .unwrap(),
            None
        );
    }
}
