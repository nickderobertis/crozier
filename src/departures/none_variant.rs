//! `none-variant-snippet-name`: a discriminated union variant whose class name
//! ends in the keyword `None` (tag `none`). The certified pair's Markdown
//! snippets import and construct `<Union>_None_`, a class its own SDK does not
//! define: its modules and docstrings name it `<Union>_None`, as crozier does
//! everywhere.

use super::{Pair, DOCS_FILES};

/// The line rule: a Markdown line equal to crozier's once each such variant's
/// `<Union>_None_` is spelled as the class the SDK defines.
/// Driven by `comparison_rules.rs`
/// `a_none_tagged_variant_is_named_as_the_package_defines_it`.
pub(super) fn line(pair: &Pair<'_>, fern: &str, crozier: &str) -> bool {
    if !DOCS_FILES.contains(&pair.rel) || !fern.contains("_None_") {
        return false;
    }
    let variants = pair.context.derived("none_variants", || {
        pair.context
            .source_ir()
            .iter()
            .flat_map(|ir| &ir.types)
            .filter_map(|declaration| match declaration {
                crate::ir::TypeDecl::DiscriminatedUnion(union) => Some(union),
                _ => None,
            })
            .flat_map(|union| &union.members)
            .map(|member| member.class_name.clone())
            .filter(|name| name.ends_with("_None"))
            .collect::<std::collections::BTreeSet<String>>()
    });
    let word = |character: char| character.is_ascii_alphanumeric() || character == '_';
    let mut written = String::new();
    let mut rest = fern;
    while let Some(start) = rest.find(word) {
        let end = rest[start..]
            .find(|character| !word(character))
            .map_or(rest.len(), |length| start + length);
        written.push_str(&rest[..start]);
        let name = &rest[start..end];
        written.push_str(
            name.strip_suffix('_')
                .filter(|name| variants.contains(*name))
                .unwrap_or(name),
        );
        rest = &rest[end..];
    }
    written.push_str(rest);
    written != fern && written == crozier
}
