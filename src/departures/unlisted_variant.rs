//! `unlisted-union-variant-example`: a worked example constructing a
//! discriminated union whose `oneOf` lists its first mapped variant's schema
//! other than exactly once. ingef-conquery's `FilterValue` maps `INTEGER_RANGE`
//! to `FilterValueIntegerRange` but lists `FilterValueNumberRange` four times
//! and never `FilterValueIntegerRange`, so a `*_RANGE` value matches four arms
//! or none and fails the `oneOf`. The certified pair constructs that first
//! variant (`FilterValue_IntegerRange()`); crozier constructs the first one
//! the `oneOf` lists exactly once (`FilterValue_Integer()`).

use crate::openapi::OpenApi;

use super::Pair;

/// Each union variant class an example may not construct, with one it may:
/// for every component union with a `oneOf` and an explicit mapping, a
/// mapped variant the `oneOf` lists other than once, beside each it lists
/// exactly once.
fn swaps(source: &OpenApi) -> Vec<(String, String)> {
    let mut out = Vec::new();
    for (name, schema) in &source.components.schemas {
        let (Some(members), Some(discriminator)) = (&schema.one_of, &schema.discriminator) else {
            continue;
        };
        let union = crate::naming::class_name(name);
        let class = |discriminant: &str| {
            format!(
                "{union}_{}",
                crate::ir::discriminant_class_name(discriminant)
            )
        };
        let (mut once, mut otherwise) = (Vec::new(), Vec::new());
        for (discriminant, target) in &discriminator.mapping {
            let listed = members
                .iter()
                .filter(|member| member.reference.as_deref() == Some(target.as_str()))
                .count();
            if listed == 1 {
                once.push(class(discriminant));
            } else {
                otherwise.push(class(discriminant));
            }
        }
        for unlisted in &otherwise {
            for listed in &once {
                out.push((unlisted.clone(), listed.clone()));
            }
        }
    }
    out
}

/// Whether `line` names `class` as a whole identifier, and replacing each
/// such naming with `by` gives `other`.
fn renames(line: &str, class: &str, by: &str, other: &str) -> bool {
    let identifier = |c: char| c.is_ascii_alphanumeric() || c == '_';
    let mut out = String::with_capacity(line.len());
    let mut rest = line;
    let mut found = false;
    while let Some(at) = rest.find(class) {
        let before = rest[..at].chars().next_back();
        let after = rest[at + class.len()..].chars().next();
        let whole = !before.is_some_and(identifier) && !after.is_some_and(identifier);
        out.push_str(&rest[..at]);
        out.push_str(if whole { by } else { class });
        found |= whole;
        rest = &rest[at + class.len()..];
    }
    out.push_str(rest);
    found && out == other
}

/// The line rule: an aligned pair of worked-example lines (a constructor or
/// an import) that differ only in naming such an unlisted variant on Fern's
/// side where crozier names a once-listed variant of the same union.
pub(super) fn line(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    if !super::example_file(pair.rel) || fern == crozier {
        return false;
    }
    let Some(source) = pair.context.source_document.as_ref() else {
        return false;
    };
    swaps(source)
        .iter()
        .any(|(unlisted, listed)| renames(fern, unlisted, listed, crozier))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    fn context() -> Context {
        Context::default().with_source_document(
            serde_json::from_value(serde_json::json!({
                "openapi": "3.0.3", "info": {"title": "t", "version": "1"},
                "paths": {},
                "components": {"schemas": {
                    "FilterValue": {
                        "type": "object",
                        "discriminator": {"propertyName": "type", "mapping": {
                            "INTEGER_RANGE": "#/components/schemas/Range",
                            "REAL_RANGE": "#/components/schemas/NumberRange",
                            "MONEY_RANGE": "#/components/schemas/NumberRange",
                            "INTEGER": "#/components/schemas/Integer"}},
                        "oneOf": [
                            {"$ref": "#/components/schemas/NumberRange"},
                            {"$ref": "#/components/schemas/NumberRange"},
                            {"$ref": "#/components/schemas/Integer"}]},
                    "Range": {"type": "object"},
                    "NumberRange": {"type": "object"},
                    "Integer": {"type": "object"}
                }}
            }))
            .expect("a document"),
        )
    }

    fn judge(rel: &str, fern: &str, crozier: &str) -> bool {
        let context = context();
        line(
            &Pair {
                rel,
                fern: &[],
                crozier: &[],
                context: &context,
            },
            fern,
            crozier,
        )
    }

    #[test]
    fn an_unlisted_or_repeated_variant_named_for_a_once_listed_one_is_claimed() {
        assert!(judge(
            "reference.md",
            "        FilterValue_IntegerRange()",
            "        FilterValue_Integer()"
        ));
        assert!(judge(
            "README.md",
            "from fern import FernApi, FilterValue_RealRange",
            "from fern import FernApi, FilterValue_Integer"
        ));
    }

    #[test]
    fn the_reverse_another_union_or_a_model_file_is_refused() {
        assert!(!judge(
            "reference.md",
            "        FilterValue_Integer()",
            "        FilterValue_IntegerRange()"
        ));
        assert!(!judge(
            "reference.md",
            "        FilterValue_IntegerRange(x=1)",
            "        FilterValue_Integer()"
        ));
        assert!(!judge(
            "src/fern/types/filter_value.py",
            "FilterValue_IntegerRange",
            "FilterValue_Integer"
        ));
        assert!(!judge(
            "reference.md",
            "        Other_IntegerRange()",
            "        Other_Integer()"
        ));
    }

    #[test]
    fn a_class_is_renamed_only_as_a_whole_identifier() {
        assert!(!renames("A_BC()", "A_B", "A_D", "A_DC()"));
        assert!(renames("x(A_B)", "A_B", "A_D", "x(A_D)"));
    }
}
