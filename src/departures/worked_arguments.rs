//! Worked-call arguments crozier writes so that the request a documented call
//! sends is one its operation's schema accepts, where the certified pair's
//! call leaves the argument out or passes a value the schema rejects.
//!
//! [`region`] is the one recogniser the departures of this module share. It
//! finds, in a worked example (a `client.py` docstring or a Markdown code
//! block), a keyword argument of a call or constructor that the departure's
//! own predicate names; reduces crozier's example to what it would be without
//! that argument (closing the call on its opening line where nothing else is
//! left, and dropping from the example's imports each name only the argument
//! used); and admits the region only where that reduction is Fern's example at
//! the nearest place, every other line the same. Where Fern passes the
//! argument a one-line value the schema rejects instead, the reduction keeps
//! Fern's line at the argument's place, and the departure's own predicate
//! decides which of Fern's values it stands for.

use super::{opens_method_call, python_identifier, source_operations, Pair, Region};

/// One keyword argument of a worked call or constructor in crozier's file.
pub(super) struct Argument<'l> {
    /// The keyword.
    pub name: &'l str,
    /// The trimmed line opening the call or constructor that takes it
    /// (`client.summarize_colonies(`, `await client.get(`, `Packet(`).
    pub opener: &'l str,
    /// The argument's own lines: one, or a value laid out over several.
    pub lines: &'l [&'l str],
}

/// What Fern writes where crozier writes an argument.
pub(super) enum FernSide {
    /// Nothing: Fern's call leaves the argument out.
    Absent,
    /// One line passing the argument a value the predicate accepts.
    Value(fn(&Pair<'_>, &str, &str) -> bool),
}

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

/// One edit [`reduce`] makes: crozier's lines `crozier` (absolute indices)
/// become the reduction's lines `reduced` (indices into the reduction).
struct Edit {
    crozier: std::ops::Range<usize>,
    reduced: std::ops::Range<usize>,
}

/// `lines[start..=close]` reduced by the argument at `argument` (removed, or,
/// where `placeholder` is set, kept as a marker the match fills from Fern),
/// with each import name only the argument uses dropped. The marker's index in
/// the reduction, the opener's, and the edits in order, are returned beside it.
fn reduce(
    lines: &[&str],
    start: usize,
    opener: usize,
    arguments: &[std::ops::Range<usize>],
    close: usize,
    placeholder: bool,
) -> (Vec<String>, Option<usize>, usize, Vec<Edit>) {
    let in_argument = |index: &usize| arguments.iter().any(|argument| argument.contains(index));
    // The lines of each import: one line, or a parenthesized one's lines.
    let mut importing = vec![false; close + 1];
    let mut parenthesized = false;
    for (index, line) in lines.iter().enumerate().take(opener).skip(start) {
        let trimmed = line.trim_start();
        if trimmed.starts_with("from ") || trimmed.starts_with("import ") {
            importing[index] = true;
            parenthesized = trimmed.ends_with(" import (");
        } else if parenthesized {
            importing[index] = true;
            parenthesized = trimmed != ")";
        }
    }
    let kept_text: Vec<&str> = (start..=close)
        .filter(|index| !in_argument(index) && !importing[*index])
        .map(|index| lines[index])
        .collect();
    let used_only_by_argument = |name: &str| {
        arguments
            .iter()
            .any(|argument| lines[argument.clone()].iter().any(|line| names(line, name)))
            && !kept_text.iter().any(|line| names(line, name))
    };
    let mut reduced: Vec<String> = Vec::new();
    let mut edits: Vec<Edit> = Vec::new();
    let mut marker = None;
    let mut opener_at = 0;
    let mut dropped_import = false;
    let mut in_parenthesized_import = false;
    // Where the parenthesized import being read opens: its line, its place in
    // the reduction, and the edits made before it.
    let mut import_opened = (0, 0, 0);
    for (index, line) in lines.iter().enumerate().take(close + 1).skip(start) {
        let line = *line;
        if let Some(argument) = arguments.iter().find(|argument| argument.contains(&index)) {
            if index == argument.start {
                let at = reduced.len();
                if placeholder {
                    marker = Some(at);
                    reduced.push(String::new());
                }
                edits.push(Edit {
                    crozier: argument.clone(),
                    reduced: at..reduced.len(),
                });
            }
            continue;
        }
        let trimmed = line.trim_start();
        if index < opener {
            // A parenthesized import lists one name a line (`    Name,`): the
            // line of a name only the argument uses goes.
            if trimmed.starts_with("from ") && trimmed.ends_with(" import (") {
                in_parenthesized_import = true;
                import_opened = (index, reduced.len(), edits.len());
            } else if trimmed == ")" {
                let (open, at, before) = import_opened;
                // An import left with one name goes back on one line.
                let left = reduced
                    .get(at + 1)
                    .filter(|_| {
                        in_parenthesized_import && edits.len() > before && reduced.len() == at + 2
                    })
                    .map(|name| name.trim().trim_end_matches(',').to_string());
                in_parenthesized_import = false;
                if let Some(name) = left {
                    let opening = lines[open].trim_end_matches('(');
                    reduced.truncate(at);
                    reduced.push(format!("{opening}{name}"));
                    edits.truncate(before);
                    edits.push(Edit {
                        crozier: open..index + 1,
                        reduced: at..at + 1,
                    });
                    continue;
                }
            } else if in_parenthesized_import
                && trimmed
                    .strip_suffix(',')
                    .is_some_and(|name| python_identifier(name) && used_only_by_argument(name))
            {
                edits.push(Edit {
                    crozier: index..index + 1,
                    reduced: reduced.len()..reduced.len(),
                });
                continue;
            }
            if trimmed == "import datetime" && used_only_by_argument("datetime") {
                dropped_import = true;
                edits.push(Edit {
                    crozier: index..index + 1,
                    reduced: reduced.len()..reduced.len(),
                });
                continue;
            }
            if let Some((module, imported)) = trimmed
                .strip_prefix("from ")
                .and_then(|rest| rest.split_once(" import "))
            {
                let all: Vec<&str> = imported.split(", ").collect();
                if all.iter().all(|name| python_identifier(name)) {
                    let left: Vec<&str> = all
                        .iter()
                        .copied()
                        .filter(|name| !used_only_by_argument(name))
                        .collect();
                    if left.len() != all.len() {
                        let at = reduced.len();
                        if left.is_empty() {
                            dropped_import = true;
                        } else {
                            reduced.push(format!(
                                "{}from {module} import {}",
                                &line[..indent(line)],
                                left.join(", ")
                            ));
                        }
                        edits.push(Edit {
                            crozier: index..index + 1,
                            reduced: at..reduced.len(),
                        });
                        continue;
                    }
                }
            }
            // A dropped import takes the blank line separating it with it. The
            // first blank after it decides: where another import of its group
            // stands above (an async example's `import asyncio`), that blank
            // still separates the group, and no later blank is the import's.
            if trimmed.is_empty()
                && std::mem::take(&mut dropped_import)
                && reduced.last().is_none_or(|last| last.trim().is_empty())
            {
                if let Some(last) = edits.last_mut().filter(|last| last.crozier.end == index) {
                    last.crozier.end = index + 1;
                }
                continue;
            }
        }
        if index == opener {
            opener_at = reduced.len();
        }
        reduced.push(line.to_string());
    }
    // A call left with no argument closes on its opening line.
    if marker.is_none() && (opener + 1..close).all(|index| in_argument(&index)) {
        let at = opener_at;
        if reduced.get(at + 1).is_some_and(|next| {
            indent(next) == indent(lines[opener]) && next.trim_start().starts_with(')')
        }) {
            let closing = reduced.remove(at + 1);
            reduced[at] = format!("{}{}", reduced[at], closing.trim_start());
            edits.retain(|edit| edit.crozier.start < opener);
            edits.push(Edit {
                crozier: opener..close + 1,
                reduced: at..at + 1,
            });
        }
    }
    (reduced, marker, opener_at, edits)
}

/// Whether a call of Fern's opening on `opener` (the whole line) passes the
/// keyword `name` at `depth`.
fn fern_call_passes(fern: &[&str], opener: &str, name: &str, depth: usize) -> bool {
    let prefix = format!("{}{name}=", " ".repeat(depth));
    fern.iter()
        .enumerate()
        .filter(|(_, line)| **line == opener)
        .any(|(at, _)| {
            fern[at + 1..]
                .iter()
                .take_while(|line| indent(line) > indent(opener) || line.trim().is_empty())
                .any(|line| line.starts_with(&prefix))
        })
}

/// The region of `pair` where crozier's example holds an argument `wanted`
/// names, which Fern's example lacks or passes as the one line `wanted`
/// accepts, every other line of the two examples the same or explained by a
/// catalogued line rule. The region is one of the reduction's edits (a reduced
/// import, then the argument), so a line between them that differs for another
/// reason is never absorbed into this departure.
pub(super) fn region(
    pair: &Pair<'_>,
    wanted: impl Fn(&Pair<'_>, &Argument<'_>) -> Option<FernSide>,
) -> Result<Option<Region>, String> {
    let lines = pair.crozier;
    let line_rules: Vec<super::LineRule> = super::RULE_IDS
        .iter()
        .filter_map(|id| super::rule(id).and_then(|rule| rule.line))
        .collect();
    for (at, line) in lines.iter().enumerate() {
        let trimmed = line.trim_start();
        let depth = indent(line);
        if depth < 4 {
            continue;
        }
        let Some((name, value)) = trimmed.split_once('=') else {
            continue;
        };
        if !python_identifier(name) || value.is_empty() {
            continue;
        }
        // The argument's last line: its own, or the line closing its value.
        let end = if value.ends_with(',') {
            at
        } else if value.ends_with(['(', '[', '{']) {
            let Some(offset) = lines[at + 1..]
                .iter()
                .position(|line| indent(line) <= depth)
            else {
                continue;
            };
            let end = at + 1 + offset;
            if indent(lines[end]) != depth || !lines[end].trim_start().starts_with([')', ']', '}'])
            {
                continue;
            }
            end
        } else {
            continue;
        };
        // The call or constructor taking it: the nearest line above it at a
        // shallower indent, four spaces out, opening a parenthesis.
        let Some(opener) = (0..at).rev().find(|index| indent(lines[*index]) < depth) else {
            continue;
        };
        if indent(lines[opener]) + 4 != depth || !lines[opener].ends_with('(') {
            continue;
        }
        let Some(close) =
            (end + 1..lines.len()).find(|index| indent(lines[*index]) <= indent(lines[opener]))
        else {
            continue;
        };
        if indent(lines[close]) != indent(lines[opener])
            || !lines[close].trim_start().starts_with(')')
        {
            continue;
        }
        let argument = Argument {
            name,
            opener: lines[opener].trim_start(),
            lines: &lines[at..=end],
        };
        let Some(fern_side) = wanted(pair, &argument) else {
            continue;
        };
        // An argument Fern's own call passes is not one it leaves out.
        if matches!(fern_side, FernSide::Absent)
            && fern_call_passes(pair.fern, lines[opener], name, depth)
        {
            continue;
        }
        let Some(start) = example_opening(lines, opener) else {
            continue;
        };
        let start = start + 1;
        // Every argument of the call the departure leaves out goes at once:
        // Fern's call lacks them all (seed-vault's `bin_id` and `grower`).
        let mut arguments: Vec<std::ops::Range<usize>> = Vec::new();
        arguments.push(at..end + 1);
        if matches!(fern_side, FernSide::Absent) {
            let mut index = opener + 1;
            while index < close {
                let Some(other_end) = argument_end(lines, index) else {
                    index += 1;
                    continue;
                };
                if index != at && indent(lines[index]) == depth {
                    if let Some((other, _)) = lines[index].trim_start().split_once('=') {
                        let other = Argument {
                            name: other,
                            opener: lines[opener].trim_start(),
                            lines: &lines[index..=other_end],
                        };
                        if python_identifier(other.name)
                            && matches!(wanted(pair, &other), Some(FernSide::Absent))
                            && !fern_call_passes(pair.fern, lines[opener], other.name, depth)
                        {
                            arguments.push(index..other_end + 1);
                        }
                    }
                }
                index = other_end + 1;
            }
            arguments.sort_by_key(|range| range.start);
        }
        let (reduced, marker, opener_at, edits) = reduce(
            lines,
            start,
            opener,
            &arguments,
            close,
            matches!(fern_side, FernSide::Value(_)),
        );
        let matches_at = |from: usize| {
            pair.fern
                .get(from..from + reduced.len())
                .is_some_and(|window| {
                    window
                        .iter()
                        .zip(&reduced)
                        .enumerate()
                        .all(|(index, (fern, ours))| {
                            if Some(index) != marker {
                                // A line another rule's line recogniser explains is
                                // that departure's, and stays out of this one's region.
                                return fern == ours
                                    || line_rules.iter().any(|rule| rule(pair, fern, ours));
                            }
                            let FernSide::Value(accepts) = &fern_side else {
                                return false;
                            };
                            fern.strip_prefix(&line[..depth])
                                .and_then(|rest| rest.strip_prefix(name))
                                .and_then(|rest| rest.strip_prefix('='))
                                .and_then(|rest| rest.strip_suffix(','))
                                .is_some_and(|fern_value| accepts(pair, name, fern_value))
                        })
                })
        };
        // Fern's example opens the same call on the same line: only the
        // places where it does are tried, each window aligned on that line.
        let anchor = &reduced[opener_at];
        let Some(fern_start) = pair
            .fern
            .iter()
            .enumerate()
            .filter(|(_, fern)| **fern == anchor.as_str())
            .filter_map(|(at, _)| at.checked_sub(opener_at))
            .filter(|from| matches_at(*from))
            .min_by_key(|from| from.abs_diff(start))
        else {
            continue;
        };
        // The edits in order, imports first, as one region while the lines
        // between them are the same on both sides: a line between them that
        // differs (another departure's) ends the region, and the engine applies
        // the rule again for the rest, so no such line is absorbed.
        let Some(first) = edits.first() else {
            continue;
        };
        let mut last = first;
        for next in &edits[1..] {
            let ours = &lines[last.crozier.end..next.crozier.start];
            let theirs = pair
                .fern
                .get(fern_start + last.reduced.end..fern_start + next.reduced.start);
            if theirs != Some(ours) {
                break;
            }
            last = next;
        }
        return Ok(Some(Region {
            fern: fern_start + first.reduced.start..fern_start + last.reduced.end,
            crozier: first.crozier.start..last.crozier.end,
        }));
    }
    Ok(None)
}

/// `required-query-array-example`: an endpoint call passing a required query
/// array parameter, declaring no example, that Fern's call leaves out (an
/// operation answering `text/*`, or taking a required object or map query
/// parameter).
pub(super) fn required_query_array(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let arrays: Vec<&str> = source_operations(source)
        .flat_map(|(_, parameters)| parameters)
        .filter(|parameter| {
            super::is_query(parameter)
                && parameter.required == Some(true)
                && parameter
                    .schema
                    .as_ref()
                    .and_then(|schema| schema.ty.as_ref()?.primary())
                    == Some("array")
                && super::declared_parameter_examples(parameter)
                    .next()
                    .is_none()
        })
        .map(|parameter| parameter.name.as_str())
        .collect();
    if arrays.is_empty() {
        return Ok(None);
    }
    region(pair, |pair, argument| {
        let list = argument.lines[0].trim_end().ends_with('[')
            || argument.lines[0]
                .split_once('=')
                .is_some_and(|(_, value)| value.starts_with('['));
        // A list whose items are exactly an array example a same-named
        // parameter declares is `optional-lowered-required-query-array-example`'s
        // (marina's `/surge` `gauges=[3, 7]` beside `/tides`' unexampled one).
        let declared = pair
            .crozier
            .iter()
            .position(|line| std::ptr::eq(line, &argument.lines[0]))
            .is_some_and(|at| super::optional_lowered_required_query_array_example(pair, at));
        (list
            && !declared
            && opens_method_call(argument.opener)
            && arrays
                .iter()
                .any(|wire| super::argument_names(wire, argument.name)))
        .then_some(FernSide::Absent)
    })
}

/// `map-query-parameter-example-key`: in a worked call, the item of a map
/// query parameter's example (`"key": "labels"`) where Fern's keys it by the
/// parameter's own name (`"labels": "labels"`), which the request sends as
/// `labels=labels`; the line is otherwise the same.
pub(super) fn map_query_parameter_key(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    if !super::example_file(pair.rel) || fern == crozier {
        return false;
    }
    let Some(at) = crozier.find("\"key\": ") else {
        return false;
    };
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    source_operations(source).any(|(_, parameters)| {
        parameters.iter().any(|parameter| {
            super::is_query(parameter)
                && parameter.schema.as_ref().is_some_and(|schema| {
                    schema.ty.as_ref().and_then(|ty| ty.primary()) == Some("object")
                        && schema.properties.is_empty()
                })
                && format!(
                    "{}\"{}\": {}",
                    &crozier[..at],
                    parameter.name,
                    &crozier[at + "\"key\": ".len()..]
                ) == fern
        })
    })
}

/// `schema`, its `$ref` to a component followed (once per level, a bounded
/// number of times).
fn resolved<'s>(
    source: &'s crate::openapi::OpenApi,
    mut schema: &'s crate::openapi::Schema,
) -> &'s crate::openapi::Schema {
    for _ in 0..16 {
        let Some(target) = schema
            .reference
            .as_deref()
            .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
            .and_then(|key| source.components.schemas.get(key))
        else {
            break;
        };
        schema = target;
    }
    schema
}

/// Whether `schema` describes an object: by its `type`, by declaring
/// properties with no `type`, or through a member of its `allOf`.
fn describes_object(
    source: &crate::openapi::OpenApi,
    schema: &crate::openapi::Schema,
    depth: usize,
) -> bool {
    if depth > 16 {
        return false;
    }
    let target = resolved(source, schema);
    match target.ty.as_ref() {
        Some(ty) => ty.primary() == Some("object"),
        None => {
            !target.properties.is_empty()
                || target
                    .all_of
                    .iter()
                    .flatten()
                    .any(|member| describes_object(source, member, depth + 1))
        }
    }
}

/// `object-path-parameter-docstring-example`: a client docstring's call
/// passing a path parameter over an object schema the model it constructs
/// (`probe_param=ProbeParam(` … `),`), where Fern's passes the string
/// placeholder of the parameter's own name (`probe_param="probeParam",`).
pub(super) fn object_path_parameter_docstring(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::high_level_client(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let objects: Vec<&str> = source_operations(source)
        .flat_map(|(_, parameters)| parameters)
        .filter(|parameter| {
            super::is_path(parameter)
                && parameter
                    .schema
                    .as_ref()
                    .is_some_and(|schema| describes_object(source, schema, 0))
        })
        .map(|parameter| parameter.name.as_str())
        .collect();
    if objects.is_empty() {
        return Ok(None);
    }
    region(pair, |_, argument| {
        // `Class(` opening its fields, or `Class(),` where it has none to set.
        let constructs = argument.lines[0]
            .split_once('=')
            .and_then(|(_, value)| {
                value
                    .strip_suffix('(')
                    .or_else(|| value.strip_suffix("(),"))
            })
            .is_some_and(python_identifier);
        (constructs
            && opens_method_call(argument.opener)
            && objects
                .iter()
                .any(|wire| super::argument_names(wire, argument.name)))
        .then_some(FernSide::Value(|_, _, fern_value| {
            fern_value.len() > 2
                && fern_value.starts_with('"')
                && fern_value.ends_with('"')
                && !fern_value[1..fern_value.len() - 1].contains(['"', '\\'])
        }))
    })
}

/// `required-body-fallback-argument`: an endpoint call passing `request`, the
/// body of an operation whose Request Body Object declares `required: true`,
/// where Fern's call leaves it out (its fallback example omits a body its
/// signature makes optional, beside a success response it cannot resolve).
pub(super) fn required_body_fallback_argument(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    if !source_operations(source).any(|(operation, _)| {
        operation
            .request_body
            .as_ref()
            .is_some_and(|body| body.required == Some(true))
    }) {
        return Ok(None);
    }
    // A body its schema demands is `unsatisfied-body-example-arguments`'s
    // (braintrust's nullable proxy bodies), not this departure's.
    if pair.context.demanded_arguments().contains("request") {
        return Ok(None);
    }
    region(pair, |_, argument| {
        (argument.name == "request" && opens_method_call(argument.opener))
            .then_some(FernSide::Absent)
    })
}

/// `allof-required-body-argument`: an endpoint call passing a body property
/// the request body's complete schema requires only through a member of its
/// `allOf` (at any depth), which the generated method leaves optional and
/// Fern's call leaves out.
pub(super) fn allof_required_body_argument(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    let schemas = &source.components.schemas;
    let mut inherited: Vec<String> = Vec::new();
    // The same names of each member of a union body, by the class the call
    // constructs (shiftsnext's `RegularShiftExchangePost`, vonage's
    // `CreateCallRequestNcco`).
    let mut inherited_by_member: Vec<(String, String)> = Vec::new();
    let required_through_all_of = |schema: &crate::openapi::Schema| -> Vec<String> {
        let root = resolved(source, schema);
        if root.all_of.is_none() {
            return Vec::new();
        }
        let (demands, _) = crate::example_values::BodyDemands::of(schema, schemas, false, true);
        demands
            .required
            .map(|required| *required)
            .unwrap_or_default()
            .into_iter()
            .filter(|name| !root.required.contains(name))
            .collect()
    };
    for (operation, _) in source_operations(source) {
        let Some(body) = operation.request_body.as_ref() else {
            continue;
        };
        for media in body.content.values() {
            let Some(schema) = media.schema.as_ref() else {
                continue;
            };
            inherited.extend(required_through_all_of(schema));
            let root = resolved(source, schema);
            for member in root.one_of.iter().chain(&root.any_of).flatten() {
                let Some(component) = member
                    .reference
                    .as_deref()
                    .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
                else {
                    continue;
                };
                let class = crate::naming::class_name(component);
                inherited_by_member.extend(
                    required_through_all_of(member)
                        .into_iter()
                        .map(|name| (class.clone(), name)),
                );
            }
        }
    }
    if inherited.is_empty() && inherited_by_member.is_empty() {
        return Ok(None);
    }
    let found = region(pair, |_, argument| {
        let passes = |wire: &str| super::argument_names(wire, argument.name);
        let constructed = argument
            .opener
            .strip_prefix("request=")
            .and_then(|class| class.strip_suffix('('));
        // A member's required nullable argument passed `None` is
        // `docstring-required-nullable-none`'s.
        let none = argument.lines == [argument.lines[0]]
            && argument.lines[0].trim_end().ends_with("=None,");
        (opens_method_call(argument.opener) && inherited.iter().any(|wire| passes(wire))
            || !none
                && constructed.is_some_and(|constructed| {
                    inherited_by_member
                        .iter()
                        .any(|(class, wire)| class == constructed && passes(wire))
                }))
        .then_some(FernSide::Absent)
    })?;
    // An argument the catalog already explained before crozier#1092 (a
    // required one Fern's Markdown leaves out, an inline `allOf` override's, a
    // body's demanded one, a required nullable one) stays that departure's:
    // this one takes only what they leave, once none of them applies in the
    // file.
    if found.is_some()
        && (super::omitted_required_argument::region(pair)?.is_some()
            || super::required_override::region(pair)?.is_some()
            || super::unsatisfied_body_example_arguments(pair)?.is_some()
            || super::required_nullable::region(pair)?.is_some())
    {
        return Ok(None);
    }
    Ok(found)
}

/// `content-parameter-json-example`: in a worked call, a path or query
/// parameter its `content` declares as `application/json`, with no `schema` or
/// example of its own, passed the JSON text of a value (`probe_param="{}"`,
/// trpc-openapi-app-router's `input="{\"name\": …}"`) where Fern's line passes
/// the parameter's name (`probe_param="probeParam"`); the line is otherwise
/// the same.
pub(super) fn content_parameter_json_example(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    if !super::example_file(pair.rel) || fern == crozier {
        return false;
    }
    let (Some((indent, name, value)), Some((fern_indent, fern_name, fern_value))) = (
        super::keyword_argument_line(crozier),
        super::keyword_argument_line(fern),
    ) else {
        return false;
    };
    if indent != fern_indent || name != fern_name {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    // The docstring's line is ruff's, which single-quotes a string holding a
    // double quote (`input='{"name":"string"}'`).
    let json_text = value
        .strip_prefix('"')
        .and_then(|rest| rest.strip_suffix('"'))
        .map(|text| text.replace("\\\"", "\""))
        .or_else(|| {
            value
                .strip_prefix('\'')
                .and_then(|rest| rest.strip_suffix('\''))
                .map(str::to_owned)
        })
        .is_some_and(|text| serde_json::from_str::<serde_json::Value>(&text).is_ok());
    json_text
        && source_operations(source).any(|(_, parameters)| {
            parameters.iter().any(|parameter| {
                matches!(
                    parameter.location,
                    Some(
                        crate::openapi::ParameterLocation::Path
                            | crate::openapi::ParameterLocation::Query
                    )
                ) && parameter.schema.is_none()
                    && parameter.example.is_none()
                    && parameter.content.contains_key("application/json")
                    && super::argument_names(&parameter.name, name)
                    && fern_value == format!("\"{}\"", parameter.name)
            })
        })
}

/// Lowercase ASCII letters and digits of `text`, the rest dropped: the key a
/// generated class's name and a schema's name or tag compare by.
fn squashed(text: &str) -> String {
    text.chars()
        .filter(char::is_ascii_alphanumeric)
        .map(|character| character.to_ascii_lowercase())
        .collect()
}

/// One of the source document's discriminated unions: a component with a
/// `oneOf` and a `discriminator` mapping, keyed by its name squashed.
struct Union<'s> {
    name: String,
    schema: &'s crate::openapi::Schema,
    property: &'s str,
}

/// The source document's discriminated unions.
fn discriminated_unions<'s>(pair: &Pair<'s>) -> Vec<Union<'s>> {
    let Some(source) = pair.context.source_document.as_ref() else {
        return Vec::new();
    };
    source
        .components
        .schemas
        .iter()
        .filter(|(_, schema)| schema.one_of.is_some())
        .filter_map(|(name, schema)| {
            let discriminator = schema.discriminator.as_ref()?;
            (!discriminator.mapping.is_empty() && !discriminator.property_name.is_empty()).then(
                || Union {
                    name: squashed(name),
                    schema,
                    property: discriminator.property_name.as_str(),
                },
            )
        })
        .collect()
}

/// Whether `ours` and `fern` are wrappers of two members of one of `unions`
/// (`{Union}_{Member}`), where the `oneOf` rejects Fern's member's worked value
/// ([`crate::ir::member_gives_way`]) and exactly one alternative accepts
/// crozier's ([`crate::ir::member_alternatives`]), as the generator chooses.
fn exclusive_over(pair: &Pair<'_>, unions: &[Union<'_>], ours: &str, fern: &str) -> bool {
    let (Some((union, one)), Some((other_union, other))) =
        (ours.split_once('_'), fern.split_once('_'))
    else {
        return false;
    };
    if union != other_union || one == other {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let (union, one, other) = (squashed(union), squashed(one), squashed(other));
    unions
        .iter()
        .filter(|candidate| candidate.name == union)
        .any(|candidate| {
            let Some(discriminator) = candidate.schema.discriminator.as_ref() else {
                return false;
            };
            let tag = |member: &str| {
                discriminator
                    .mapping
                    .keys()
                    .find(|tag| squashed(tag) == member)
            };
            let (Some(one), Some(other)) = (tag(&one), tag(&other)) else {
                return false;
            };
            let schemas = &source.components.schemas;
            let (schema, property) = (candidate.schema, candidate.property);
            crate::ir::member_alternatives(schema, schemas, property, one) == Some(1)
                && crate::ir::member_gives_way(schema, schemas, property, other)
        })
}

/// The class a keyword argument's first line constructs (`target=Target_Star(`,
/// `target=Target_Galaxy(),` or the one-line `request=SurveyEntry_Level(value=1.1),`),
/// with its keyword.
fn constructed(line: &str) -> Option<(&str, &str)> {
    let (keyword, value) = line.trim_start().split_once('=')?;
    let (class, rest) = value.split_once('(')?;
    if !rest.is_empty() && !rest.ends_with("),") {
        return None;
    }
    (python_identifier(keyword) && python_identifier(class) && class.contains('_'))
        .then_some((keyword, class))
}

/// The last line of the argument opening at `at`: its own where it closes
/// there, else the line closing it at its indent.
fn argument_end(lines: &[&str], at: usize) -> Option<usize> {
    if lines[at].ends_with(',') {
        return Some(at);
    }
    let depth = indent(lines[at]);
    let end = at
        + 1
        + lines[at + 1..]
            .iter()
            .position(|line| indent(line) <= depth)?;
    (indent(lines[end]) == depth && lines[end].trim_start().starts_with(')')).then_some(end)
}

/// `exclusive-union-example-member`: in a worked example, the argument
/// constructing one member of a discriminated union where Fern's, between the
/// same lines, constructs its first member, whose value the `oneOf` rejects
/// for being accepted twice or not at all; and the import naming the one member where
/// Fern's names the other.
pub(super) fn exclusive_union_member(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    if !super::example_file(pair.rel) {
        return Ok(None);
    }
    let unions = discriminated_unions(pair);
    if unions.is_empty() {
        return Ok(None);
    }
    let (ours, theirs) = (pair.crozier, pair.fern);
    // The import first: the line naming crozier's member where Fern's names
    // its sibling, every other name the same.
    for (at, line) in ours.iter().enumerate() {
        let Some((module, imported)) = line
            .trim_start()
            .strip_prefix("from ")
            .and_then(|rest| rest.split_once(" import "))
        else {
            continue;
        };
        let names: Vec<&str> = imported.split(", ").collect();
        for (index, fern) in theirs.iter().enumerate() {
            // The line before is the pair's own on both sides.
            if at == 0 || index == 0 || ours[at - 1] != theirs[index - 1] {
                continue;
            }
            let Some((fern_module, fern_imported)) = fern
                .trim_start()
                .strip_prefix("from ")
                .and_then(|rest| rest.split_once(" import "))
            else {
                continue;
            };
            if module != fern_module || indent(fern) != indent(line) || fern == line {
                continue;
            }
            let fern_names: Vec<&str> = fern_imported.split(", ").collect();
            let only_ours: Vec<&&str> = names
                .iter()
                .filter(|name| !fern_names.contains(name))
                .collect();
            let only_theirs: Vec<&&str> = fern_names
                .iter()
                .filter(|name| !names.contains(name))
                .collect();
            if let ([mine], [fern_member]) = (only_ours.as_slice(), only_theirs.as_slice()) {
                let used = |lines: &[&str], from: usize, class: &str| {
                    lines[from + 1..]
                        .iter()
                        .take_while(|line| {
                            !line.trim_start().starts_with("```") && line.trim() != "\"\"\""
                        })
                        .any(|line| {
                            constructed(line).is_some_and(|(_, constructed)| constructed == class)
                        })
                };
                if exclusive_over(pair, &unions, mine, fern_member)
                    && used(ours, at, mine)
                    && used(theirs, index, fern_member)
                {
                    return Ok(Some(Region {
                        fern: index..index + 1,
                        crozier: at..at + 1,
                    }));
                }
            }
        }
    }
    for (at, line) in ours.iter().enumerate() {
        let Some((keyword, class)) = constructed(line) else {
            continue;
        };
        let Some(end) = argument_end(ours, at) else {
            continue;
        };
        let found = theirs
            .iter()
            .enumerate()
            .filter(|(index, fern)| {
                *index > 0
                    && indent(fern) == indent(line)
                    && at > 0
                    && theirs[index - 1] == ours[at - 1]
                    && constructed(fern).is_some_and(|(fern_keyword, fern_class)| {
                        fern_keyword == keyword
                            && fern_class != class
                            && exclusive_over(pair, &unions, class, fern_class)
                    })
            })
            .filter_map(|(index, _)| {
                let fern_end = argument_end(theirs, index)?;
                (ours.get(end + 1) == theirs.get(fern_end + 1)).then_some((index, fern_end))
            })
            .min_by_key(|(index, _)| index.abs_diff(at));
        if let Some((index, fern_end)) = found {
            return Ok(Some(Region {
                fern: index..fern_end + 1,
                crozier: at..end + 1,
            }));
        }
    }
    Ok(None)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn colonies() -> Context {
        Context::default().with_source_document(
            serde_json::from_value(serde_json::json!({
                "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
                "paths": {
                    "/colonies/summary": {"get": {"operationId": "summarizeColonies",
                        "parameters": [{"name": "castes", "in": "query", "required": true,
                            "schema": {"type": "array", "items": {"$ref": "#/components/schemas/Caste"}}}],
                        "responses": {"200": {"description": "ok"}}}},
                    "/colonies/search": {"get": {"operationId": "searchColonies",
                        "parameters": [
                            {"name": "labels", "in": "query", "required": true,
                                "schema": {"type": "object", "additionalProperties": {"type": "string"}}},
                            {"name": "castes", "in": "query", "required": true,
                                "schema": {"type": "array", "items": {"$ref": "#/components/schemas/Caste"}}},
                            {"name": "since", "in": "query", "required": true,
                                "schema": {"type": "array", "items": {"type": "string"}}, "example": ["a"]}],
                        "responses": {"200": {"description": "ok"}}}},
                    "/probe": {"get": {"operationId": "probe",
                        "parameters": [{"name": "probeParam", "in": "cookie", "required": true,
                            "schema": {"type": "string"}}],
                        "responses": {"200": {"description": "ok"}}}},
                    "/probe/{probeParam}": {"get": {"operationId": "probeObject",
                        "parameters": [{"name": "probeParam", "in": "path", "required": true,
                            "schema": {"$ref": "#/components/schemas/ProbeParam"}}],
                        "responses": {"200": {"description": "ok"}}}}
                },
                "components": {"schemas": {
                    "Caste": {"type": "string", "enum": ["worker", "drone"]},
                    "ProbeParam": {"type": "object", "required": ["role"],
                        "properties": {"role": {"type": "string"}}}
                }}
            }))
            .expect("a document"),
        )
    }

    fn apply(
        rule: fn(&Pair<'_>) -> Result<Option<Region>, String>,
        rel: &str,
        fern: &[&str],
        crozier: &[&str],
    ) -> Vec<String> {
        let context = colonies();
        let mut current: Vec<String> = crozier.iter().map(|line| (*line).to_string()).collect();
        for _ in 0..8 {
            let lines: Vec<&str> = current.iter().map(String::as_str).collect();
            let found = rule(&Pair {
                rel,
                fern,
                crozier: &lines,
                context: &context,
            })
            .expect("the rule runs");
            let Some(region) = found else { break };
            let replacement: Vec<String> = fern[region.fern]
                .iter()
                .map(|line| (*line).to_string())
                .collect();
            current.splice(region.crozier, replacement);
        }
        current
    }

    const SEARCH_FERN: [&str; 8] = [
        "        Examples",
        "        --------",
        "        from fern import FernApi",
        "",
        "        client = FernApi()",
        "        client.search_colonies(",
        "            labels={\"labels\": \"labels\"},",
        "        )",
    ];

    #[test]
    fn an_added_required_query_array_and_its_import_reduce_to_ferns_call() {
        let crozier = [
            "        Examples",
            "        --------",
            "        from fern import Caste, FernApi",
            "",
            "        client = FernApi()",
            "        client.search_colonies(",
            "            labels={\"key\": \"labels\"},",
            "            castes=[Caste.WORKER],",
            "        )",
        ];
        // The map key, another departure's line, is reduced after every region.
        let mut expected = SEARCH_FERN.map(str::to_string).to_vec();
        expected[6] = crozier[6].to_string();
        assert_eq!(
            apply(
                required_query_array,
                "src/fern/client.py",
                &SEARCH_FERN,
                &crozier
            ),
            expected
        );
        // Its only argument: Fern's call closes on its opening line.
        let fern = [
            "```python",
            "from fern import FernApi",
            "",
            "client.summarize_colonies()",
            "```",
        ];
        let crozier = [
            "```python",
            "from fern import FernApi, Caste",
            "",
            "client.summarize_colonies(",
            "    castes=[",
            "        Caste.WORKER",
            "    ],",
            ")",
            "```",
        ];
        assert_eq!(
            apply(required_query_array, "reference.md", &fern, &crozier),
            fern
        );
    }

    #[test]
    fn a_parenthesized_import_loses_only_the_line_the_argument_used() {
        // amazonaws.com-cloudformation's `TypeConfigurationIdentifier`: the
        // import ruff lays out one name a line.
        let fern = [
            "```python",
            "from fern import (",
            "    FernApi,",
            "    Region,",
            ")",
            "",
            "client.summarize_colonies(",
            "    region=Region.NORTH,",
            ")",
            "```",
        ];
        let crozier = [
            "```python",
            "from fern import (",
            "    Caste,",
            "    FernApi,",
            "    Region,",
            ")",
            "",
            "client.summarize_colonies(",
            "    castes=[Caste.WORKER],",
            "    region=Region.NORTH,",
            ")",
            "```",
        ];
        assert_eq!(
            apply(required_query_array, "README.md", &fern, &crozier),
            fern
        );
        // A name Fern's import lacks for another reason is no line of this
        // departure's: crozier's import keeps it, and the call stays crozier's.
        let unrelated = [
            "```python",
            "from fern import (",
            "    FernApi,",
            ")",
            "",
            "client.summarize_colonies(",
            "    region=Region.NORTH,",
            ")",
            "```",
        ];
        assert_ne!(
            apply(required_query_array, "README.md", &unrelated, &crozier),
            unrelated
        );
    }

    #[test]
    fn another_argument_import_or_difference_is_left_to_mismatch() {
        // A parameter declaring an example is another departure's.
        let crozier = [
            "        Examples",
            "        --------",
            "        from fern import FernApi",
            "",
            "        client = FernApi()",
            "        client.search_colonies(",
            "            labels={\"labels\": \"labels\"},",
            "            since=[\"a\"],",
            "        )",
        ];
        let left = apply(
            required_query_array,
            "src/fern/client.py",
            &SEARCH_FERN,
            &crozier,
        );
        assert!(left.iter().any(|line| line.contains("since=")), "{left:?}");
        // An import the argument does not use stays a difference, and the
        // argument, whose name it does not import, stays with it.
        let crozier = [
            "        Examples",
            "        --------",
            "        from fern import Drone, FernApi",
            "",
            "        client = FernApi()",
            "        client.search_colonies(",
            "            labels={\"labels\": \"labels\"},",
            "            castes=[Caste.WORKER],",
            "        )",
        ];
        let left = apply(
            required_query_array,
            "src/fern/client.py",
            &SEARCH_FERN,
            &crozier,
        );
        assert_eq!(left[2], "        from fern import Drone, FernApi");
        assert_ne!(left, SEARCH_FERN);
        // A difference in the call's other argument stays one.
        let crozier = [
            "        Examples",
            "        --------",
            "        from fern import Caste, FernApi",
            "",
            "        client = FernApi()",
            "        client.search_colonies(",
            "            labels={\"labels\": \"other\"},",
            "            castes=[Caste.WORKER],",
            "        )",
        ];
        let left = apply(
            required_query_array,
            "src/fern/client.py",
            &SEARCH_FERN,
            &crozier,
        );
        assert!(
            left.iter().any(|line| line.contains("\"other\"")),
            "{left:?}"
        );
    }

    #[test]
    fn an_object_path_parameters_model_replaces_ferns_string_in_a_docstring_only() {
        let fern = [
            "        --------",
            "        from fern import FernApi",
            "",
            "        client.probe_object(",
            "            probe_param=\"probeParam\",",
            "        )",
        ];
        let crozier = [
            "        --------",
            "        from fern import FernApi, ProbeParam",
            "",
            "        client.probe_object(",
            "            probe_param=ProbeParam(",
            "                role=\"string\",",
            "            ),",
            "        )",
        ];
        assert_eq!(
            apply(
                object_path_parameter_docstring,
                "src/fern/client.py",
                &fern,
                &crozier
            ),
            fern
        );
        // A model with no field to set is constructed on one line.
        let empty = [
            crozier[0],
            "        from fern import FernApi, ProbeParam",
            "",
            crozier[3],
            "            probe_param=ProbeParam(),",
            "        )",
        ];
        assert_eq!(
            apply(
                object_path_parameter_docstring,
                "src/fern/client.py",
                &fern,
                &empty
            ),
            fern
        );
        // Not in the Markdown, where Fern constructs the model itself.
        assert_eq!(
            apply(
                object_path_parameter_docstring,
                "reference.md",
                &fern,
                &crozier
            ),
            crozier
        );
        // Fern's value must be a string.
        let number = [
            fern[0],
            fern[1],
            fern[2],
            fern[3],
            "            probe_param=1,",
            fern[5],
        ];
        let left = apply(
            object_path_parameter_docstring,
            "src/fern/client.py",
            &number,
            &crozier,
        );
        assert!(
            left.iter().any(|line| line.contains("ProbeParam(")),
            "{left:?}"
        );
    }

    #[test]
    fn a_map_query_parameters_item_is_keyed_by_key() {
        let context = colonies();
        let pair = |rel| Pair {
            rel,
            fern: &[],
            crozier: &[],
            context: &context,
        };
        let fern = "            labels={\"labels\": \"labels\"},";
        let crozier = "            labels={\"key\": \"labels\"},";
        assert!(map_query_parameter_key(
            &pair("src/fern/client.py"),
            fern,
            crozier
        ));
        assert!(map_query_parameter_key(
            &pair("reference.md"),
            "        \"labels\": \"labels\"",
            "        \"key\": \"labels\""
        ));
        // Another value, or a key no map parameter has, is no departure.
        assert!(!map_query_parameter_key(
            &pair("src/fern/client.py"),
            fern,
            "            labels={\"key\": \"other\"},"
        ));
        assert!(!map_query_parameter_key(
            &pair("src/fern/client.py"),
            "            labels={\"castes\": \"labels\"},",
            crozier
        ));
    }

    fn document(value: serde_json::Value) -> Context {
        Context::default().with_source_document(serde_json::from_value(value).expect("a document"))
    }

    fn apply_in(
        context: &Context,
        rule: fn(&Pair<'_>) -> Result<Option<Region>, String>,
        rel: &str,
        fern: &[&str],
        crozier: &[&str],
    ) -> Vec<String> {
        let mut current: Vec<String> = crozier.iter().map(|line| (*line).to_string()).collect();
        for _ in 0..8 {
            let lines: Vec<&str> = current.iter().map(String::as_str).collect();
            let found = rule(&Pair {
                rel,
                fern,
                crozier: &lines,
                context,
            })
            .expect("the rule runs");
            let Some(region) = found else { break };
            let replacement: Vec<String> = fern[region.fern]
                .iter()
                .map(|line| (*line).to_string())
                .collect();
            current.splice(region.crozier, replacement);
        }
        current
    }

    fn telescope() -> Context {
        document(serde_json::json!({
            "openapi": "3.0.3", "info": {"title": "t", "version": "1"}, "paths": {},
            "components": {"schemas": {
                "Target": {"oneOf": [{"$ref": "#/components/schemas/StarTarget"},
                                     {"$ref": "#/components/schemas/GalaxyTarget"}],
                    "discriminator": {"propertyName": "$class", "mapping": {
                        "star": "#/components/schemas/StarTarget",
                        "galaxy": "#/components/schemas/GalaxyTarget"}}},
                "StarTarget": {"type": "object", "required": ["magnitude"],
                    "properties": {"magnitude": {"type": "number"}}},
                "GalaxyTarget": {"type": "object", "properties": {"redshift": {"type": "number"}}}
            }}
        }))
    }

    #[test]
    fn a_sibling_union_member_and_its_import_reduce_to_ferns_first_member() {
        let fern = [
            "```python",
            "from fern import FernApi, Target_Star",
            "",
            "client.queue_observation(",
            "    target=Target_Star(",
            "        magnitude=1.1,",
            "    ),",
            ")",
            "```",
        ];
        let crozier = [
            "```python",
            "from fern import FernApi, Target_Galaxy",
            "",
            "client.queue_observation(",
            "    target=Target_Galaxy(),",
            ")",
            "```",
        ];
        let context = telescope();
        assert_eq!(
            apply_in(
                &context,
                exclusive_union_member,
                "README.md",
                &fern,
                &crozier
            ),
            fern
        );
        // A class of no declared union, or another keyword, stays a difference.
        let other = [
            crozier[0],
            "from fern import FernApi, Probe_Galaxy",
            crozier[2],
            crozier[3],
            "    target=Probe_Galaxy(),",
            crozier[5],
            crozier[6],
        ];
        assert_eq!(
            apply_in(&context, exclusive_union_member, "README.md", &fern, &other),
            other
        );
        let keyword = [
            crozier[0],
            crozier[1],
            crozier[2],
            crozier[3],
            "    origin=Target_Galaxy(),",
            crozier[5],
            crozier[6],
        ];
        let left = apply_in(
            &context,
            exclusive_union_member,
            "README.md",
            &fern,
            &keyword,
        );
        assert!(left.iter().any(|line| line.contains("origin=")), "{left:?}");
    }

    #[test]
    fn a_member_holding_a_union_no_alternative_accepts_reduces_to_ferns_one_line_member() {
        let survey = |level: serde_json::Value| {
            document(serde_json::json!({
                "openapi": "3.0.3", "info": {"title": "t", "version": "1"}, "paths": {},
                "components": {"schemas": {
                    "SurveyEntry": {"oneOf": [{"$ref": "#/components/schemas/WaterLevel"},
                                              {"$ref": "#/components/schemas/Sighting"}],
                        "discriminator": {"propertyName": "entryType", "mapping": {
                            "level": "#/components/schemas/WaterLevel",
                            "sighting": "#/components/schemas/Sighting"}}},
                    "WaterLevel": level,
                    "Sighting": {"type": "object", "required": ["species"],
                        "properties": {"species": {"type": "string"}}}
                }}
            }))
        };
        let fern = [
            "        --------",
            "        from fern import FernApi, SurveyEntry_Level",
            "",
            "        client.log_entry(",
            "            request=SurveyEntry_Level(value=1.1),",
            "        )",
        ];
        let crozier = [
            fern[0],
            "        from fern import FernApi, SurveyEntry_Sighting",
            fern[2],
            fern[3],
            "            request=SurveyEntry_Sighting(",
            "                species=\"species\",",
            "            ),",
            fern[5],
        ];
        let reduce = |context: &Context| {
            apply_in(
                context,
                exclusive_union_member,
                "src/fern/client.py",
                &fern,
                &crozier,
            )
        };
        let wrapped = survey(serde_json::json!({"oneOf": [
            {"type": "number"},
            {"type": "object", "required": ["gauge"], "properties": {"gauge": {"type": "string"}}}
        ]}));
        assert_eq!(reduce(&wrapped), fern);
        // Where Fern's member is the one the union accepts, the swap stays a
        // difference.
        let accepted = survey(serde_json::json!({"type": "object", "required": ["value"],
            "properties": {"value": {"type": "number"}}}));
        assert_eq!(reduce(&accepted), crozier);
    }

    fn seed_vault(required_body: bool) -> Context {
        document(serde_json::json!({
            "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
            "paths": {"/packets": {"post": {
                "requestBody": {"required": required_body, "content": {"application/json": {
                    "schema": {"$ref": "#/components/schemas/PacketCreate"}}}},
                "responses": {}}}},
            "components": {"schemas": {
                "PacketBase": {"type": "object", "required": ["grower"],
                    "properties": {"name": {"type": "string"}, "grower": {"type": "string"},
                                   "binId": {"type": "string"}}},
                "PacketCreate": {"allOf": [{"$ref": "#/components/schemas/PacketBase"},
                                           {"required": ["binId", "name"]}]}
            }}
        }))
    }

    const PACKET_FERN: [&str; 6] = [
        "        --------",
        "        client = FernApi()",
        "        client.create_packet(",
        "            name=\"name\",",
        "        )",
        "        \"\"\"",
    ];

    #[test]
    fn properties_required_through_all_of_reduce_to_ferns_call() {
        let crozier = [
            PACKET_FERN[0],
            PACKET_FERN[1],
            PACKET_FERN[2],
            PACKET_FERN[3],
            "            bin_id=\"binId\",",
            "            grower=\"grower\",",
            PACKET_FERN[4],
            PACKET_FERN[5],
        ];
        let context = seed_vault(true);
        let client = "src/fern/client.py";
        assert_eq!(
            apply_in(
                &context,
                allof_required_body_argument,
                client,
                &PACKET_FERN,
                &crozier
            ),
            PACKET_FERN
        );
        // A property no member requires is no departure.
        let other = [
            crozier[0],
            crozier[1],
            crozier[2],
            crozier[3],
            "            label=\"label\",",
            crozier[6],
            crozier[7],
        ];
        assert_eq!(
            apply_in(
                &context,
                allof_required_body_argument,
                client,
                &PACKET_FERN,
                &other
            ),
            other
        );
        // An argument Fern's call passes differently stays a difference.
        let changed = [
            crozier[0],
            crozier[1],
            crozier[2],
            "            name=\"other\",",
            crozier[4],
            crozier[5],
            crozier[6],
            crozier[7],
        ];
        let left = apply_in(
            &context,
            allof_required_body_argument,
            client,
            &PACKET_FERN,
            &changed,
        );
        assert!(
            left.iter().any(|line| line.contains("\"other\"")),
            "{left:?}"
        );
    }

    #[test]
    fn a_required_body_reduces_to_ferns_bare_call_only_where_it_is_required() {
        let fern = ["```python", "client.create_packet()", "```"];
        let crozier = [
            "```python",
            "client.create_packet(",
            "    request={\"key\": \"value\"},",
            ")",
            "```",
        ];
        assert_eq!(
            apply_in(
                &seed_vault(true),
                required_body_fallback_argument,
                "README.md",
                &fern,
                &crozier
            ),
            fern
        );
        assert_eq!(
            apply_in(
                &seed_vault(false),
                required_body_fallback_argument,
                "README.md",
                &fern,
                &crozier
            ),
            crozier
        );
    }

    #[test]
    fn a_json_content_path_parameter_line_holds_json_text_where_fern_holds_its_name() {
        let context = document(serde_json::json!({
            "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
            "paths": {"/probe/{probeParam}": {"get": {"parameters": [{
                "name": "probeParam", "in": "path", "required": true,
                "content": {"application/json": {"schema": {"type": "object"}}}}],
                "responses": {}}}}
        }));
        let pair = |rel| Pair {
            rel,
            fern: &[],
            crozier: &[],
            context: &context,
        };
        let fern = "    probe_param=\"probeParam\",";
        assert!(content_parameter_json_example(
            &pair("README.md"),
            fern,
            "    probe_param=\"{}\","
        ));
        // Text that is no JSON, or another keyword, is no departure.
        assert!(!content_parameter_json_example(
            &pair("README.md"),
            fern,
            "    probe_param=\"other\","
        ));
        assert!(!content_parameter_json_example(
            &pair("README.md"),
            "    region=\"probeParam\",",
            "    region=\"{}\","
        ));
    }

    #[test]
    fn a_json_content_query_parameter_line_holds_json_text_where_fern_holds_its_name() {
        let context = document(serde_json::json!({
            "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
            "paths": {"/greeting": {"get": {"parameters": [
                {"name": "input", "in": "query", "required": true,
                 "content": {"application/json": {"schema": {"type": "object"}}}},
                {"name": "msg_ids", "in": "query", "required": true,
                 "content": {"application/json": {"schema": {"type": "array"}}}},
                {"name": "region", "in": "header", "required": true,
                 "content": {"application/json": {"schema": {"type": "object"}}}}],
                "responses": {}}}}
        }));
        let pair = |rel| Pair {
            rel,
            fern: &[],
            crozier: &[],
            context: &context,
        };
        // The Markdown's escaped double quotes and the docstring's single
        // quotes ruff writes for a string holding one.
        assert!(content_parameter_json_example(
            &pair("reference.md"),
            "    input=\"input\",",
            "    input=\"{\\\"name\\\":\\\"string\\\"}\","
        ));
        assert!(content_parameter_json_example(
            &pair("src/fern/client.py"),
            "                input=\"input\",",
            "                input='{\"name\":\"string\"}',"
        ));
        assert!(content_parameter_json_example(
            &pair("reference.md"),
            "    msg_ids=\"msg_ids\",",
            "    msg_ids=\"[31,32]\","
        ));
        // A single-quoted string that is no JSON, or a header parameter, is
        // no departure.
        assert!(!content_parameter_json_example(
            &pair("src/fern/client.py"),
            "                input=\"input\",",
            "                input='{name}',"
        ));
        assert!(!content_parameter_json_example(
            &pair("README.md"),
            "    region=\"region\",",
            "    region=\"{}\","
        ));
    }
}
