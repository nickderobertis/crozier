//! Which worked arguments `closed-empty-object-example` may correct: those the
//! source document gives a schema admitting only `{}`, read off the same IR
//! generation reads, each by the method or model that takes it. An open object
//! whose worked value is `{}` for another reason (14d0c552's `request`, whose
//! schema's example is `{}`) is none of them.

use std::collections::BTreeSet;

use super::Pair;

/// Every `(method or class name, keyword)` whose schema admits only `{}`.
fn arguments(pair: &Pair<'_>) -> BTreeSet<(String, String)> {
    let mut out = BTreeSet::new();
    let ir = pair.context.source_ir();
    let Some(ir) = ir.as_ref() else {
        return out;
    };
    for endpoint in &ir.endpoints {
        let method = &endpoint.method_name;
        let fields = match &endpoint.request_body {
            Some(crate::ir::RequestBody::Single(body)) => {
                if body.admits_only_empty_object {
                    out.insert((method.clone(), "request".to_string()));
                }
                continue;
            }
            Some(crate::ir::RequestBody::Inline(fields)) => fields,
            Some(crate::ir::RequestBody::Form(form)) => &form.fields,
            Some(crate::ir::RequestBody::Bytes { .. }) | None => continue,
        };
        out.extend(
            fields
                .iter()
                .filter(|field| field.admits_only_empty_object)
                .map(|field| (method.clone(), field.py_name.clone())),
        );
    }
    let mut model = |class: &str, fields: &[crate::ir::Field]| {
        out.extend(
            fields
                .iter()
                .filter(|field| field.admits_only_empty_object)
                .map(|field| (class.to_string(), field.py_name.clone())),
        );
    };
    for declaration in &ir.types {
        match declaration {
            crate::ir::TypeDecl::Object(object) => model(&object.name, &object.fields),
            crate::ir::TypeDecl::DiscriminatedUnion(union) => {
                for member in &union.members {
                    model(&member.class_name, &member.fields);
                    model(&member.class_name, &union.base_fields);
                }
            }
            crate::ir::TypeDecl::Alias(_) | crate::ir::TypeDecl::Enum(_) => {}
        }
    }
    out
}

/// Whether `lines[at]`, a `<keyword>=…` argument line, belongs to a call or
/// constructor whose `keyword` admits only `{}`.
pub(super) fn admits(pair: &Pair<'_>, lines: &[&str], at: usize) -> bool {
    let depth = |line: &str| line.len() - line.trim_start().len();
    let Some((keyword, _)) = lines[at].trim_start().split_once('=') else {
        return false;
    };
    let Some(opener) = lines[..at]
        .iter()
        .rev()
        .find(|line| !line.trim().is_empty() && depth(line) < depth(lines[at]))
        .and_then(|line| line.trim_start().strip_suffix('('))
    else {
        return false;
    };
    let owner = opener.strip_prefix("await ").unwrap_or(opener);
    let owner = if owner.starts_with("client.") {
        owner.rsplit('.').next().unwrap_or(owner)
    } else {
        owner.split_once('=').map_or(owner, |(_, class)| class)
    };
    pair.context
        .derived("closed_empty_arguments", || arguments(pair))
        .contains(&(owner.to_string(), keyword.to_string()))
}
