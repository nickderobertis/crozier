//! Two departures over an `allOf` parent's own properties.
//!
//! `discriminated-base-enum-kept`: a union variant's `allOf` base declaring the
//! union's discriminant as a multi-value enum another member of the variant
//! restates (The Blue Alliance's `InsightV2_Base.category`). The certified pair
//! drops the field from the base model; crozier keeps the declared, required
//! enum field.
//!
//! `required-selector-body-arguments`: a flattened request body composing a
//! `$ref` parent whose own `oneOf` only requires one of its properties (the
//! multisig `MultisigAccountSelector`). The certified pair drops the parent's
//! properties from the method, so no call can satisfy the `oneOf`; crozier
//! keeps them as optional keyword arguments.

use super::{Context, Pair, Side};
use crate::openapi::{OpenApi, Schema};

fn resolve<'s>(source: &'s OpenApi, schema: &'s Schema) -> &'s Schema {
    schema
        .reference
        .as_deref()
        .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
        .and_then(|key| source.components.schemas.get(key))
        .unwrap_or(schema)
}

/// The Python names crozier may give a property's argument or field.
fn python_names(wire: &str) -> [String; 3] {
    [
        crate::naming::field_name(wire),
        crate::naming::model_field_name(wire),
        crate::naming::request_field_name(wire),
    ]
}

/// A kept base discriminant: its base's module, the field's Python names and
/// the enum class crozier declares for it.
struct KeptBase {
    module: String,
    fields: [String; 3],
    enum_class: String,
}

/// Every base whose discriminant crozier keeps and the pair drops: a component
/// `allOf` naming a `$ref` base that declares the property as an enum of two or
/// more values, beside another member restating it as a `const` or `enum`.
fn kept_bases(source: &OpenApi) -> Vec<KeptBase> {
    let mut kept: Vec<KeptBase> = Vec::new();
    for schema in source.components.schemas.values() {
        let Some(members) = schema.all_of.as_deref() else {
            continue;
        };
        for base_member in members {
            let Some(base_key) = base_member
                .reference
                .as_deref()
                .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
            else {
                continue;
            };
            let Some(base) = source.components.schemas.get(base_key) else {
                continue;
            };
            for (property, declared) in base.properties.iter() {
                if declared
                    .enum_values
                    .as_ref()
                    .is_none_or(|values| values.len() < 2)
                {
                    continue;
                }
                let restated = members.iter().any(|member| {
                    !std::ptr::eq(member, base_member)
                        && resolve(source, member)
                            .properties
                            .get(property)
                            .is_some_and(|tag| {
                                tag.const_value.is_some() || tag.enum_values.is_some()
                            })
                });
                if !restated {
                    continue;
                }
                let class = crate::naming::class_name(base_key);
                let module = crate::naming::module_name(&class);
                let enum_class = crate::naming::child_class_name(&class, property);
                if !kept
                    .iter()
                    .any(|seen| seen.module == module && seen.enum_class == enum_class)
                {
                    kept.push(KeptBase {
                        module,
                        fields: python_names(property),
                        enum_class,
                    });
                }
            }
        }
    }
    kept
}

/// The lines of the field block crozier writes for `fields` in `lines`: the
/// declaration (one line, or an `Annotated[...]` run), its docstring and the
/// blank line after it.
fn field_block(
    lines: &[&str],
    fields: &[String; 3],
    enum_class: &str,
) -> Option<std::ops::Range<usize>> {
    let start = lines.iter().position(|line| {
        fields.iter().any(|field| {
            line.strip_prefix("    ")
                .and_then(|rest| rest.strip_prefix(field.as_str()))
                .and_then(|rest| rest.strip_prefix(": "))
                .is_some_and(|rest| {
                    rest.starts_with(enum_class) || rest == "typing_extensions.Annotated["
                })
        })
    })?;
    let mut at = start + 1;
    // An annotated declaration runs to its closing bracket.
    if lines[start].ends_with('[') {
        while at < lines.len() && !lines[at].starts_with("    ]") {
            at += 1;
        }
        at += 1;
    }
    if lines.get(at) == Some(&"    \"\"\"") {
        at += 1;
        while at < lines.len() && lines[at] != "    \"\"\"" {
            at += 1;
        }
        at += 1;
    }
    if lines.get(at).is_some_and(|line| line.is_empty()) {
        at += 1;
    }
    Some(start..at.min(lines.len()))
}

/// `discriminated-base-enum-kept`: a line only crozier writes in the base's
/// module — the enum's import, or a line of the field's block (the diff may
/// align the block a docstring's closing quotes and blank line early, so the
/// two lines above it count when they are those).
pub(super) fn discriminated_base_enum_kept_line(pair: &Pair<'_>, at: usize) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let line = pair.crozier[at];
    kept_bases(source).iter().any(|kept| {
        if !pair.rel.ends_with(&format!("/types/{}.py", kept.module)) {
            return false;
        }
        let enum_module = crate::naming::module_name(&kept.enum_class);
        if line == format!("from .{enum_module} import {}", kept.enum_class) {
            return true;
        }
        let Some(block) = field_block(pair.crozier, &kept.fields, &kept.enum_class) else {
            return false;
        };
        block.contains(&at)
            || (at + 2 >= block.start
                && at < block.start
                && (line.is_empty() || line == "    \"\"\""))
    })
}

/// `discriminated-base-enum-kept`: a line only crozier writes naming a kept
/// discriminant's enum class or module (a package's import, lazy-import entry
/// and `__all__` entry).
pub(super) fn discriminated_base_enum_kept_added(pair: &Pair<'_>, crozier: &str) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    pair.rel.ends_with("__init__.py")
        && kept_bases(source).iter().any(|kept| {
            super::names_identifier(crozier, &kept.enum_class)
                || super::names_identifier(crozier, &crate::naming::module_name(&kept.enum_class))
        })
}

/// `discriminated-base-enum-kept`: the kept discriminant's enum module, which
/// only crozier writes.
pub(super) fn discriminated_base_enum_kept_file(context: &Context, rel: &str, side: Side) -> bool {
    side == Side::Crozier
        && context.source_document.as_ref().is_some_and(|source| {
            kept_bases(source).iter().any(|kept| {
                rel.ends_with(&format!(
                    "/types/{}.py",
                    crate::naming::module_name(&kept.enum_class)
                ))
            })
        })
}

/// The selector properties of every flattened body's `$ref` parent: a
/// component whose `oneOf` (or `anyOf`) members each only list `required`
/// names among its own properties, with each such property's description.
/// The loader folds such a `oneOf` into its object
/// (`normalize_sibling_one_of_constraints`), keeping the lists it read.
fn selector_properties(source: &OpenApi) -> Vec<(String, Option<String>)> {
    let mut found: Vec<(String, Option<String>)> = Vec::new();
    for schema in source.components.schemas.values() {
        let Some(members) = schema.all_of.as_deref() else {
            continue;
        };
        for member in members {
            if member.reference.is_none() {
                continue;
            }
            let parent = resolve(source, member);
            let Some(lists) = selector_lists(parent) else {
                continue;
            };
            for name in lists.iter().flatten() {
                if !found.iter().any(|(seen, _)| seen == name) {
                    let description = parent
                        .properties
                        .get(name)
                        .and_then(|property| property.description.clone());
                    found.push((name.clone(), description));
                }
            }
        }
    }
    found
}

/// The `required` lists of `parent`'s selector alternatives, when every
/// alternative names one or more of its own properties and nothing else.
fn selector_lists(parent: &Schema) -> Option<Vec<Vec<String>>> {
    let lists = match parent.sibling_required_alternatives.as_slice() {
        [_, ..] => parent.sibling_required_alternatives.clone(),
        [] => {
            let alternatives = parent.one_of.as_deref().or(parent.any_of.as_deref())?;
            let mut lists = Vec::new();
            for alternative in alternatives {
                if alternative.reference.is_some()
                    || alternative.ty.is_some()
                    || alternative.properties.declared()
                {
                    return None;
                }
                lists.push(alternative.required.iter().cloned().collect::<Vec<_>>());
            }
            lists
        }
    };
    (!lists.is_empty()
        && lists.iter().all(|names| {
            !names.is_empty()
                && names
                    .iter()
                    .all(|name| parent.properties.contains_key(name))
        }))
    .then_some(lists)
}

/// Whether `line` is a line of the `reference.md` parameter block markup.
fn block_markup(line: &str) -> bool {
    matches!(line.trim_end(), "" | "<dl>" | "<dd>" | "</dd>" | "</dl>")
}

/// `required-selector-body-arguments`: a line only crozier writes for a
/// selector property — the method's optional keyword argument, its docstring
/// entry, description and blank line, the keyword it passes on, the body key
/// it sends, and its `reference.md` parameter row with the block markup around
/// it.
pub(super) fn required_selector_body_arguments_line(pair: &Pair<'_>, at: usize) -> bool {
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    let selectors = pair
        .context
        .derived("selector_properties", || selector_properties(source));
    if selectors.is_empty() {
        return false;
    }
    let lines = pair.crozier;
    let is_selector_line = |index: usize| {
        let trimmed = lines[index].trim_start();
        selectors.iter().any(|(wire, description)| {
            python_names(wire).iter().any(|name| {
                trimmed.starts_with(&format!("{name}: typing.Optional["))
                    && trimmed.ends_with("] = OMIT,")
                    || trimmed.starts_with(&format!("{name} : typing.Optional["))
                    || trimmed == format!("{name}={name},")
                    || trimmed == format!("\"{wire}\": {name},")
                    || trimmed.starts_with(&format!("**{name}:** `typing.Optional["))
                        && description
                            .as_deref()
                            .is_none_or(|text| trimmed.ends_with(&format!("— {}", text.trim())))
            }) || description.as_deref().is_some_and(|text| {
                trimmed == text.trim()
                    && index > 0
                    && lines[index - 1]
                        .trim_start()
                        .starts_with(&format!("{} : ", crate::naming::field_name(wire)))
            })
        })
    };
    if is_selector_line(at) {
        return true;
    }
    let line = lines[at];
    if pair.rel.ends_with("reference.md") {
        // The markup of a selector's parameter block, within one block of its
        // row (the diff may align the added run a block early).
        return block_markup(line)
            && (at.saturating_sub(9)..(at + 10).min(lines.len())).any(|near| {
                near != at && lines[near].trim_start().starts_with("**") && is_selector_line(near)
            });
    }
    // The blank line closing a selector's docstring entry, after its entry or
    // its description.
    let entry = |index: usize| {
        lines[index].trim_start().contains(" : typing.Optional[") && is_selector_line(index)
    };
    if line.is_empty() {
        return at > 0 && (entry(at - 1) || at > 1 && entry(at - 2) && is_selector_line(at - 1));
    }
    // Another keyword of a call the selectors' trailing comma keeps one per
    // line, where Fern's fits on one ([`required_selector_joined_call`] pairs
    // the call's first keyword with Fern's line).
    if keyword(line).is_none() {
        return false;
    }
    let block = |step: fn(usize) -> Option<usize>| {
        std::iter::successors(Some(at), move |&index| step(index))
            .take_while(|&index| index < lines.len() && keyword(lines[index]).is_some())
            .collect::<Vec<_>>()
    };
    let (above, below) = (block(|i| i.checked_sub(1)), block(|i| Some(i + 1)));
    above.len() > 1
        && above
            .iter()
            .chain(&below)
            .any(|&index| is_selector_line(index))
}

/// The name `line` passes on as `name=name,`.
fn keyword(line: &str) -> Option<&str> {
    let (name, value) = line.trim_start().strip_suffix(',')?.split_once('=')?;
    (name == value
        && !name.is_empty()
        && name.chars().all(|c| c == '_' || c.is_ascii_alphanumeric()))
    .then_some(name)
}

/// `required-selector-body-arguments`: Fern's one-line call
/// (`instructions_hash=instructions_hash, proposal_id=proposal_id, …`) beside
/// the first keyword of crozier's, which the selectors' keywords and trailing
/// comma keep one per line.
pub(super) fn required_selector_joined_call(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    let Some(first) = keyword(crozier) else {
        return false;
    };
    let indent = |line: &str| line.len() - line.trim_start().len();
    let names: Vec<&str> = fern.trim_start().split(", ").collect();
    names.len() > 1
        && indent(fern) == indent(crozier)
        && names
            .iter()
            .all(|pass| keyword(&format!("{pass},")).is_some())
        && names[0] == format!("{first}={first}")
        && pair
            .context
            .source_document
            .as_ref()
            .is_some_and(|source| !selector_properties(source).is_empty())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn context(document: serde_json::Value) -> Context {
        Context::default().with_source_document(serde_json::from_value(document).expect("source"))
    }

    fn holds(
        rule: super::super::AddedAtRule,
        rel: &str,
        context: &Context,
        text: &str,
    ) -> Vec<bool> {
        let lines: Vec<&str> = text.split('\n').collect();
        (0..lines.len())
            .map(|at| {
                rule(
                    &Pair {
                        rel,
                        fern: &[],
                        crozier: &lines,
                        context,
                    },
                    at,
                )
            })
            .collect()
    }

    fn insight_document(base_values: serde_json::Value) -> serde_json::Value {
        serde_json::json!({"openapi": "3.1.0", "paths": {}, "components": {"schemas": {
            "InsightV2_Base": {"type": "object", "required": ["name", "category"], "properties": {
                "name": {"type": "string"},
                "category": {"type": "string", "enum": base_values,
                    "description": "Insight category."}
            }},
            "InsightV2_Clubs_Extras": {"type": "object", "properties": {
                "category": {"const": "clubs"}, "data": {"type": "string"}
            }},
            "InsightV2_Clubs": {"allOf": [
                {"$ref": "#/components/schemas/InsightV2_Base"},
                {"$ref": "#/components/schemas/InsightV2_Clubs_Extras"}
            ]}
        }}})
    }

    const BASE_MODULE: &str = "import typing\n\nimport pydantic\nfrom ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel\nfrom .insight_v2base_category import InsightV2BaseCategory\n\n\nclass InsightV2Base(UniversalBaseModel):\n    name: str\n    category: InsightV2BaseCategory = pydantic.Field()\n    \"\"\"\n    Insight category.\n    \"\"\"\n\n    if IS_PYDANTIC_V2:";

    #[test]
    fn a_kept_base_discriminant_admits_its_field_import_enum_and_exports_only() {
        let kept = context(insight_document(serde_json::json!([
            "leaderboard",
            "clubs"
        ])));
        let rel = "src/fern/types/insight_v2base.py";
        assert_eq!(
            holds(discriminated_base_enum_kept_line, rel, &kept, BASE_MODULE),
            [
                false, false, false, false, true, false, false, false, false, true, true, true,
                true, true, false
            ]
        );
        // Another module, and a one-value base enum, admit nothing.
        for (rel, context) in [
            ("src/fern/types/other.py", &kept),
            (
                rel,
                &context(insight_document(serde_json::json!(["clubs"]))),
            ),
        ] {
            assert!(
                !holds(discriminated_base_enum_kept_line, rel, context, BASE_MODULE)
                    .iter()
                    .any(|holds| *holds)
            );
        }
        assert!(discriminated_base_enum_kept_file(
            &kept,
            "src/fern/types/insight_v2base_category.py",
            Side::Crozier
        ));
        assert!(!discriminated_base_enum_kept_file(
            &kept,
            "src/fern/types/insight_v2base_category.py",
            Side::Reference
        ));
        let init = Pair {
            rel: "src/fern/types/__init__.py",
            fern: &[],
            crozier: &[],
            context: &kept,
        };
        assert!(discriminated_base_enum_kept_added(
            &init,
            "    from .insight_v2base_category import InsightV2BaseCategory"
        ));
        assert!(!discriminated_base_enum_kept_added(
            &init,
            "    \"InsightV2Base\","
        ));
    }

    fn selector_document(alternatives: serde_json::Value) -> serde_json::Value {
        serde_json::json!({"openapi": "3.1.0", "paths": {}, "components": {"schemas": {
            "MultisigAccountSelector": {"type": "object", "properties": {
                "multisig_account_alias": {"type": "string", "description": "Stable alias."},
                "multisig_account_id": {"type": "string", "description": "Account id."}
            }, "oneOf": alternatives},
            "MultisigApproveRequest": {"allOf": [
                {"$ref": "#/components/schemas/MultisigAccountSelector"},
                {"type": "object", "properties": {"signature_b64": {"type": "string"}}}
            ]}
        }}})
    }

    #[test]
    fn a_required_selector_admits_its_arguments_docs_and_reference_rows_only() {
        let selector = context(selector_document(serde_json::json!([
            {"required": ["multisig_account_id"]},
            {"required": ["multisig_account_alias"]}
        ])));
        let selected = [
            false, true, true, true, true, true, true, true, true, false, false, true, true,
        ];
        let client = "        signature_b64: typing.Optional[str] = OMIT,\n        multisig_account_alias: typing.Optional[str] = OMIT,\n        multisig_account_id: typing.Optional[str] = OMIT,\n        multisig_account_alias : typing.Optional[str]\n            Stable alias.\n\n        multisig_account_id : typing.Optional[str]\n            Account id.\n\n        signature_b64 : typing.Optional[str]\n\n            multisig_account_id=multisig_account_id,\n                \"multisig_account_id\": multisig_account_id,";
        assert_eq!(
            holds(
                required_selector_body_arguments_line,
                "src/fern/multisig/client.py",
                &selector,
                client
            ),
            selected
        );
        let reference = "<dl>\n<dd>\n\n**multisig_account_id:** `typing.Optional[str]` — Account id.\n    \n</dd>\n</dl>\n\n## Elsewhere";
        assert_eq!(
            holds(
                required_selector_body_arguments_line,
                "reference.md",
                &selector,
                reference
            ),
            [true, true, true, true, true, true, true, true, false]
        );
        // A `oneOf` whose members declare shapes of their own is no selector.
        let shaped = context(selector_document(serde_json::json!([
            {"type": "object", "required": ["multisig_account_id"]},
            {"required": ["multisig_account_alias"]}
        ])));
        assert!(!holds(
            required_selector_body_arguments_line,
            "src/fern/multisig/client.py",
            &shaped,
            client
        )
        .iter()
        .any(|holds| *holds));
        // A call whose selector keywords keep it one keyword per line, where
        // Fern's fits on one: the first keyword stands beside Fern's line, the
        // rest are crozier's alone.
        let call = "            instructions_hash=instructions_hash,\n            multisig_account_alias=multisig_account_alias,\n            multisig_account_id=multisig_account_id,\n            proposal_id=proposal_id,\n            request_options=request_options,\n        )";
        assert_eq!(
            holds(
                required_selector_body_arguments_line,
                "src/fern/multisig/client.py",
                &selector,
                call
            ),
            [false, true, true, true, true, false]
        );
        let joined = "            instructions_hash=instructions_hash, proposal_id=proposal_id, request_options=request_options";
        let paired = |context: &Context, fern: &str, crozier: &str| {
            required_selector_joined_call(
                &Pair {
                    rel: "src/fern/multisig/client.py",
                    fern: &[],
                    crozier: &[],
                    context,
                },
                fern,
                crozier,
            )
        };
        assert!(paired(
            &selector,
            joined,
            "            instructions_hash=instructions_hash,"
        ));
        assert!(!paired(
            &selector,
            joined,
            "            proposal_id=proposal_id,"
        ));
        assert!(!paired(
            &selector,
            joined,
            "        instructions_hash=instructions_hash,"
        ));
        assert!(!paired(
            &selector,
            "            instructions_hash=instructions_hash",
            "            instructions_hash=instructions_hash,"
        ));
        assert!(!paired(
            &shaped,
            joined,
            "            instructions_hash=instructions_hash,"
        ));
        // Without a selector beside it, a call's keyword is no departure.
        let plain = "            instructions_hash=instructions_hash,\n            proposal_id=proposal_id,\n        )";
        assert!(!holds(
            required_selector_body_arguments_line,
            "src/fern/multisig/client.py",
            &selector,
            plain
        )
        .contains(&true));
        // The loader folds the selector's `oneOf` into its object and keeps
        // the lists it read: the rule reads those.
        let mut folded: OpenApi =
            serde_json::from_value(selector_document(serde_json::json!([]))).expect("source");
        let parent = folded
            .components
            .schemas
            .get_mut("MultisigAccountSelector")
            .expect("selector");
        parent.one_of = None;
        parent.sibling_required_alternatives = vec![
            vec!["multisig_account_id".to_string()],
            vec!["multisig_account_alias".to_string()],
        ];
        let folded = Context::default().with_source_document(folded);
        assert_eq!(
            holds(
                required_selector_body_arguments_line,
                "src/fern/multisig/client.py",
                &folded,
                client
            ),
            selected
        );
    }
}
