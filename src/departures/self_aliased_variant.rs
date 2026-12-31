//! `self-aliased-variant-value`: a discriminated union whose mapping names,
//! for a value, a component that is nothing but `allOf: [$ref <the union>]`.
//! Komga's `SearchOperatorBoolean` (a `oneOf`) maps `isTrue` to
//! `SearchOperatorIsTrue`, which is exactly that, so the alias is the union
//! itself; OmniTrust's `MappedField`, a base whose `discriminator` alone makes
//! it the union of its subtypes, maps `keyUsage` to `KeyUsageMappedField` the
//! same way. The certified pair wraps the value around a required `value:
//! "SearchOperatorIsTrue"`, the recursive alias, which every finite payload
//! lacks: `{"operator": "isTrue"}` fails to parse. crozier writes the tag-only
//! wrapper that parses it.

use crate::openapi::OpenApi;

use super::{Pair, Region};

/// Every component union with a wrapper whose mapped target only aliases the
/// union: the union's class name, and each such wrapper's class with its
/// alias's class, in mapping order.
fn self_aliased_wrappers(source: &OpenApi) -> Vec<(String, Vec<(String, String)>)> {
    let schemas = &source.components.schemas;
    let mut out = Vec::new();
    for (name, schema) in schemas {
        // A `oneOf` under a `discriminator`, or a base the `discriminator`
        // alone makes the union of the subtypes its mapping names.
        let Some(discriminator) = &schema.discriminator else {
            continue;
        };
        if schema.one_of.is_none() && (schema.any_of.is_some() || discriminator.mapping.is_empty())
        {
            continue;
        }
        let own = format!("#/components/schemas/{name}");
        let union = crate::naming::class_name(name);
        let wrappers: Vec<(String, String)> = discriminator
            .mapping
            .iter()
            .filter_map(|(value, target)| {
                let key = target.strip_prefix("#/components/schemas/")?;
                let member = schemas.get(key)?;
                let aliases_union = matches!(member.all_of.as_deref(),
                    Some([only]) if only.reference.as_deref() == Some(own.as_str()))
                    && member.properties.is_empty()
                    && member.one_of.is_none()
                    && member.any_of.is_none();
                aliases_union.then(|| {
                    (
                        format!("{union}_{}", crate::ir::discriminant_class_name(value)),
                        crate::naming::class_name(key),
                    )
                })
            })
            .collect();
        if !wrappers.is_empty() {
            out.push((union, wrappers));
        }
    }
    out
}

/// Rewrite crozier's tag-only `wrapper` class as Fern's: a `value` field of the
/// quoted `alias` ahead of the tag, no docstring, and a configuration without
/// `extra`. `false`, changing nothing, unless the class (extending
/// `UniversalBaseModel` or the union's `Base`) holds, past an optional
/// docstring, its tag's `Literal` field alone before its configuration.
fn value_wrapper(lines: &mut Vec<String>, wrapper: &str, alias: &str) -> bool {
    let headers = [
        format!("class {wrapper}(UniversalBaseModel):"),
        format!("class {wrapper}(Base):"),
    ];
    let Some(class) = lines.iter().position(|line| headers.contains(line)) else {
        return false;
    };
    let header = lines[class].clone();
    // Past the docstring, which Fern's value wrapper does not carry.
    let mut field = class + 1;
    if lines.get(field).is_some_and(|line| line == "    \"\"\"") {
        let Some(close) = lines[field + 1..]
            .iter()
            .position(|line| line == "    \"\"\"")
        else {
            return false;
        };
        field += close + 2;
        if !lines.get(field).is_some_and(String::is_empty) {
            return false;
        }
        field += 1;
    }
    // The tag: one field, on one line or wrapped over several.
    let tag = lines.get(field).is_some_and(|line| {
        line.strip_prefix("    ")
            .is_some_and(|rest| !rest.starts_with(' ') && rest.contains(": "))
    });
    if !tag {
        return false;
    }
    let mut tag_end = field + 1;
    while lines
        .get(tag_end)
        .is_some_and(|line| line.starts_with("        ") || line.starts_with("    ]"))
    {
        tag_end += 1;
    }
    let tag_lines = &lines[field..tag_end];
    let literal = tag_lines
        .iter()
        .any(|line| line.contains("typing.Literal["));
    let configured = lines.get(tag_end).is_some_and(String::is_empty)
        && lines
            .get(tag_end + 1)
            .is_some_and(|line| line == "    if IS_PYDANTIC_V2:");
    if !literal || !configured {
        return false;
    }
    let end = lines[class + 1..]
        .iter()
        .position(|line| !line.is_empty() && !line.starts_with(' '))
        .map_or(lines.len(), |index| class + 1 + index);
    let config: Vec<String> = lines[tag_end + 1..end]
        .iter()
        .filter(|line| *line != "            extra = pydantic.Extra.allow")
        .map(|line| {
            line.replace(
                "pydantic.ConfigDict(extra=\"allow\", frozen=True)",
                "pydantic.ConfigDict(frozen=True)",
            )
        })
        .collect();
    let mut rewritten = vec![header, format!("    value: \"{alias}\"")];
    rewritten.extend(tag_lines.iter().cloned());
    rewritten.push(String::new());
    rewritten.extend(config);
    lines.splice(class..end, rewritten);
    true
}

/// The width the generated package's formatter wraps at.
const LINE_WIDTH: usize = 120;

/// The module's closing `update_forward_refs` call for `wrapper`, laid out as the
/// formatter lays a call out: on one line where it fits (Madaster's
/// `BaseChildReference_Material`), its arguments on one line of their own where
/// they do, and one to a line otherwise (Komga's). Only the one layout the width
/// decides is Fern's.
/// Driven by `comparison_rules.rs`
/// `a_self_aliased_variants_forward_references_are_explained_on_one_line`.
fn forward_refs_call(wrapper: &str, names: &[&str]) -> Vec<String> {
    let arguments: Vec<String> = std::iter::once(wrapper.to_owned())
        .chain(names.iter().map(|name| format!("{name}={name}")))
        .collect();
    let joined = arguments.join(", ");
    let whole = format!("update_forward_refs({joined})");
    if whole.len() <= LINE_WIDTH {
        return vec![whole];
    }
    let mut lines = vec!["update_forward_refs(".to_owned()];
    if joined.len() + 4 <= LINE_WIDTH {
        lines.push(format!("    {joined}"));
    } else {
        lines.extend(arguments.iter().map(|argument| format!("    {argument},")));
    }
    lines.push(")".to_owned());
    lines
}

/// The region rule: in a types module, Fern's file is crozier's once each
/// such wrapper holds its `value`, and the module closes with the aliases'
/// imports and one `update_forward_refs` call per wrapper naming the union and
/// every alias. The region is the whole file; every other line must already
/// match.
pub(super) fn region(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    let Some(source) = pair.context.source_document.as_ref() else {
        return Ok(None);
    };
    if !pair.rel.ends_with(".py") {
        return Ok(None);
    }
    for (union, wrappers) in self_aliased_wrappers(source) {
        let assignment = format!("{union} = typing_extensions.Annotated[");
        if !pair
            .crozier
            .iter()
            .any(|line| line.starts_with(&assignment))
        {
            continue;
        }
        let mut lines: Vec<String> = pair.crozier.iter().map(|line| (*line).to_owned()).collect();
        if !wrappers
            .iter()
            .all(|(wrapper, alias)| value_wrapper(&mut lines, wrapper, alias))
        {
            continue;
        }
        // The trailer goes after the module's last statement, ahead of the
        // file's closing newline.
        let mut closing = 0;
        while lines.last().is_some_and(String::is_empty) {
            lines.pop();
            closing += 1;
        }
        let mut mapped: Vec<&str> = Vec::new();
        for (_, alias) in &wrappers {
            if !mapped.contains(&alias.as_str()) {
                mapped.push(alias);
            }
        }
        let mut sorted = mapped.clone();
        sorted.sort_by_key(|alias| crate::naming::module_name(alias));
        let mut sorted_classes: Vec<&str> = wrappers
            .iter()
            .map(|(wrapper, _)| wrapper.as_str())
            .collect();
        let mapped_classes = sorted_classes.clone();
        sorted_classes.sort_unstable();
        // The aliases' imports and the wrappers' calls each in name order
        // (Komga's), or in mapping order: OmniTrust's `MappedField` calls
        // `MappedField_KeyUsage` ahead of `MappedField_ExtendedKeyUsage`, its
        // imports in mapping order in one enum mode and in name order in the
        // other. Any order is Fern's only where the whole file then is.
        let orders = [
            (&sorted, &sorted_classes),
            (&sorted, &mapped_classes),
            (&mapped, &sorted_classes),
            (&mapped, &mapped_classes),
        ];
        for (imports, classes) in orders {
            let mut lines = lines.clone();
            for alias in imports {
                lines.push(format!(
                    "from .{} import {alias}",
                    crate::naming::module_name(alias)
                ));
            }
            lines.push(String::new());
            let mut names: Vec<&str> = imports.clone();
            names.push(&union);
            names.sort_unstable();
            for wrapper in classes {
                lines.extend(forward_refs_call(wrapper, &names));
            }
            lines.extend(std::iter::repeat_n(String::new(), closing));
            if lines
                .iter()
                .map(String::as_str)
                .eq(pair.fern.iter().copied())
            {
                return Ok(Some(Region {
                    fern: 0..pair.fern.len(),
                    crozier: 0..pair.crozier.len(),
                }));
            }
        }
    }
    Ok(None)
}

#[cfg(test)]
mod tests {
    use super::*;

    const DOCUMENT: &str = r##"{"openapi": "3.0.3", "info": {"title": "t", "version": "1"}, "paths": {},
      "components": {"schemas": {
        "Flag": {"oneOf": [{"$ref": "#/components/schemas/FlagOn"}, {"$ref": "#/components/schemas/FlagOff"}],
                 "discriminator": {"propertyName": "operator", "mapping": {
                   "on": "#/components/schemas/FlagOn", "off": "#/components/schemas/FlagOff"}},
                 "properties": {"operator": {"type": "string"}}, "required": ["operator"]},
        "FlagOn": {"allOf": [{"$ref": "#/components/schemas/Flag"}]},
        "FlagOff": {"allOf": [{"$ref": "#/components/schemas/Flag"}]}}}}"##;

    fn wrapper(name: &str, tag: &str, value: Option<&str>) -> Vec<String> {
        let extra = value.is_none();
        let mut lines = vec![format!("class Flag_{name}(UniversalBaseModel):")];
        if let Some(alias) = value {
            lines.push(format!("    value: \"{alias}\""));
        }
        lines.push(format!(
            "    operator: typing.Literal[\"{tag}\"] = \"{tag}\""
        ));
        lines.push(String::new());
        lines.push("    if IS_PYDANTIC_V2:".to_owned());
        lines.push(if extra {
            "        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra=\"allow\", frozen=True)".to_owned()
        } else {
            "        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)".to_owned()
        });
        lines.push("    else:".to_owned());
        lines.push(String::new());
        lines.push("        class Config:".to_owned());
        lines.push("            frozen = True".to_owned());
        lines.push("            smart_union = True".to_owned());
        if extra {
            lines.push("            extra = pydantic.Extra.allow".to_owned());
        }
        lines.push(String::new());
        lines.push(String::new());
        lines
    }

    fn module(fern: bool) -> Vec<String> {
        let mut lines = vec!["import typing".to_owned(), String::new()];
        lines.extend(wrapper("Off", "off", fern.then_some("FlagOff")));
        lines.extend(wrapper("On", "on", fern.then_some("FlagOn")));
        lines.push("Flag = typing_extensions.Annotated[".to_owned());
        lines.push(
            "    typing.Union[Flag_Off, Flag_On], pydantic.Field(discriminator=\"operator\")"
                .to_owned(),
        );
        lines.push("]".to_owned());
        if fern {
            lines.push("from .flag_off import FlagOff".to_owned());
            lines.push("from .flag_on import FlagOn".to_owned());
            lines.push(String::new());
            for class in ["Flag_Off", "Flag_On"] {
                lines.push(format!(
                    "update_forward_refs({class}, Flag=Flag, FlagOff=FlagOff, FlagOn=FlagOn)"
                ));
            }
        }
        // The file's closing newline.
        lines.push(String::new());
        lines
    }

    fn outcome(fern: &[String], crozier: &[String], document: &str) -> Option<Region> {
        let source: OpenApi = serde_json::from_str(document).expect("document");
        let context = super::super::Context::default().with_source_document(source);
        let fern: Vec<&str> = fern.iter().map(String::as_str).collect();
        let crozier: Vec<&str> = crozier.iter().map(String::as_str).collect();
        region(&Pair {
            rel: "src/fern/types/flag.py",
            fern: &fern,
            crozier: &crozier,
            context: &context,
        })
        .expect("rule")
    }

    #[test]
    fn self_aliased_variant_value_holds_on_the_wrappers_and_nowhere_else() {
        let (fern, crozier) = (module(true), module(false));
        assert_eq!(
            outcome(&fern, &crozier, DOCUMENT),
            Some(Region {
                fern: 0..fern.len(),
                crozier: 0..crozier.len(),
            })
        );
        // Any other difference in the file is not this departure's.
        let mut other = crozier.clone();
        other[0] = "import typing_extensions".to_owned();
        assert_eq!(outcome(&fern, &other, DOCUMENT), None);
        // Nor is a member with fields of its own beside the alias.
        let owned = DOCUMENT.replace(
            r##""FlagOn": {"allOf""##,
            r##""FlagOn": {"properties": {"x": {"type": "string"}}, "allOf""##,
        );
        assert_eq!(outcome(&fern, &crozier, &owned), None);
        // Nor a closing call the formatter would not have laid out that way.
        let mut exploded = fern.clone();
        let call = exploded
            .iter()
            .position(|line| line.starts_with("update_forward_refs(Flag_On,"))
            .expect("a closing call");
        exploded.splice(
            call..=call,
            [
                "update_forward_refs(",
                "    Flag_On,",
                "    Flag=Flag,",
                "    FlagOff=FlagOff,",
                "    FlagOn=FlagOn,",
                ")",
            ]
            .map(str::to_owned),
        );
        assert_eq!(outcome(&exploded, &crozier, DOCUMENT), None);
        // Nor identical files.
        assert_eq!(outcome(&crozier, &crozier, DOCUMENT), None);
    }

    #[test]
    fn a_closing_call_takes_the_layout_its_width_gives() {
        assert_eq!(
            forward_refs_call("Flag_On", &["Flag", "FlagOn"]),
            ["update_forward_refs(Flag_On, Flag=Flag, FlagOn=FlagOn)"]
        );
        // 101 columns of arguments: past the width with the call's name, within it alone.
        let name = "N".repeat(45);
        assert_eq!(
            forward_refs_call("Flag_On", &[&name]),
            [
                "update_forward_refs(".to_owned(),
                format!("    Flag_On, {name}={name}"),
                ")".to_owned()
            ]
        );
        let long = "L".repeat(60);
        assert_eq!(
            forward_refs_call("Flag_On", &[&long]),
            [
                "update_forward_refs(".to_owned(),
                "    Flag_On,".to_owned(),
                format!("    {long}={long},"),
                ")".to_owned()
            ]
        );
    }

    /// A base the `discriminator` alone makes the union of its subtypes:
    /// OmniTrust's `MappedField`.
    const INHERITANCE: &str = r##"{"openapi": "3.0.3", "info": {"title": "t", "version": "1"}, "paths": {},
      "components": {"schemas": {
        "Field": {"type": "object", "description": "A field",
                  "discriminator": {"propertyName": "fieldKind", "mapping": {
                    "usage": "#/components/schemas/UsageField", "name": "#/components/schemas/NameField"}},
                  "properties": {"fieldKind": {"type": "string"}, "order": {"type": "integer"}},
                  "required": ["fieldKind"]},
        "UsageField": {"allOf": [{"$ref": "#/components/schemas/Field"}], "required": ["fieldKind"]},
        "NameField": {"allOf": [{"$ref": "#/components/schemas/Field"}], "required": ["fieldKind"]}}}}"##;

    fn inheritance_wrapper(name: &str, tag: &str, value: Option<&str>) -> Vec<String> {
        let extra = value.is_none();
        let mut lines = vec![format!("class Field_{name}(Base):")];
        match value {
            Some(alias) => lines.push(format!("    value: \"{alias}\"")),
            None => lines.extend([
                "    \"\"\"".to_owned(),
                "    A field".to_owned(),
                "    \"\"\"".to_owned(),
                String::new(),
            ]),
        }
        lines.push("    field_kind: typing_extensions.Annotated[".to_owned());
        lines.push(format!(
            "        typing.Literal[\"{tag}\"], FieldMetadata(alias=\"fieldKind\"), pydantic.Field(alias=\"fieldKind\")"
        ));
        lines.push(format!("    ] = \"{tag}\""));
        lines.push(String::new());
        lines.push("    if IS_PYDANTIC_V2:".to_owned());
        lines.push(if extra {
            "        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra=\"allow\", frozen=True)".to_owned()
        } else {
            "        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)".to_owned()
        });
        lines.push("    else:".to_owned());
        lines.push(String::new());
        lines.push("        class Config:".to_owned());
        lines.push("            frozen = True".to_owned());
        lines.push("            smart_union = True".to_owned());
        if extra {
            lines.push("            extra = pydantic.Extra.allow".to_owned());
        }
        lines.push(String::new());
        lines.push(String::new());
        lines
    }

    fn inheritance_module(fern: bool) -> Vec<String> {
        let mut lines = vec!["import typing".to_owned(), String::new()];
        lines.extend(inheritance_wrapper(
            "Usage",
            "usage",
            fern.then_some("UsageField"),
        ));
        lines.extend(inheritance_wrapper(
            "Name",
            "name",
            fern.then_some("NameField"),
        ));
        lines.push("Field = typing_extensions.Annotated[".to_owned());
        lines.push(
            "    typing.Union[Field_Usage, Field_Name], pydantic.Field(discriminator=\"field_kind\")"
                .to_owned(),
        );
        lines.push("]".to_owned());
        if fern {
            // In mapping order, not name order.
            lines.push("from .usage_field import UsageField".to_owned());
            lines.push("from .name_field import NameField".to_owned());
            lines.push(String::new());
            for class in ["Field_Usage", "Field_Name"] {
                lines.push(format!(
                    "update_forward_refs({class}, Field=Field, NameField=NameField, UsageField=UsageField)"
                ));
            }
        }
        lines.push(String::new());
        lines
    }

    #[test]
    fn self_aliased_variant_value_holds_on_an_inheritance_union() {
        let (fern, crozier) = (inheritance_module(true), inheritance_module(false));
        let region = outcome(&fern, &crozier, INHERITANCE);
        assert_eq!(
            region,
            Some(Region {
                fern: 0..fern.len(),
                crozier: 0..crozier.len(),
            })
        );
        // A subtype adding a property is no alias of the union.
        let owned = INHERITANCE.replace(
            r##""UsageField": {"allOf""##,
            r##""UsageField": {"properties": {"x": {"type": "string"}}, "allOf""##,
        );
        assert_eq!(outcome(&fern, &crozier, &owned), None);
        // A wrapper holding a field beside its tag is not this departure's.
        let mut other = crozier.clone();
        let tag = other
            .iter()
            .position(|line| line == "    field_kind: typing_extensions.Annotated[")
            .expect("a tag");
        other.insert(tag, "    order: typing.Optional[int] = None".to_owned());
        assert_eq!(outcome(&fern, &other, INHERITANCE), None);
    }
}
