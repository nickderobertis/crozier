//! `colliding-enum-member-names`: an enum whose wire values derive one Python
//! member name (NPQ's `created_at` and `-created_at`, both `CREATED_AT`). The
//! certified pair declares the name twice, and Python's `Enum` refuses the
//! class at import (`TypeError: 'CREATED_AT' already defined`), so the
//! package cannot be imported. crozier suffixes each later member
//! (`CREATED_AT_1`) and gives it a `visit` callback of its own.

use super::Pair;

/// One `NAME = "value"` member line of an enum class.
fn member(line: &str) -> Option<(&str, &str)> {
    let (name, value) = line.strip_prefix("    ")?.split_once(" = ")?;
    let identifier = !name.is_empty()
        && name
            .chars()
            .all(|c| c.is_ascii_uppercase() || c.is_ascii_digit() || c == '_');
    (identifier && value.starts_with('"') && value.ends_with('"')).then_some((name, value))
}

/// Each member line's index, Python name and quoted value.
type MemberLines<'l> = Vec<(usize, &'l str, &'l str)>;

/// The enum class of a file: its name, and the index of its every member line,
/// read up to its `visit` method.
fn enum_members<'l>(lines: &[&'l str]) -> Option<(&'l str, MemberLines<'l>)> {
    let opener = lines
        .iter()
        .position(|line| line.starts_with("class ") && line.ends_with("(enum.StrEnum):"))?;
    let class = lines[opener]
        .strip_prefix("class ")?
        .strip_suffix("(enum.StrEnum):")?;
    let members = lines
        .iter()
        .enumerate()
        .skip(opener + 1)
        .take_while(|(_, line)| !line.starts_with("    def visit("))
        .filter_map(|(at, line)| member(line).map(|(name, value)| (at, name, value)))
        .collect();
    Some((class, members))
}

/// Fern's member names with each repeat suffixed as crozier writes it: the
/// first of `NAME_1`, `NAME_2`, … no earlier member holds.
fn suffixed(names: &[&str]) -> Vec<String> {
    let mut taken = std::collections::BTreeSet::new();
    names
        .iter()
        .map(|name| {
            let unique = if taken.contains(*name) {
                (1..)
                    .map(|n| format!("{name}_{n}"))
                    .find(|candidate| !taken.contains(candidate))
                    .expect("an unbounded range yields a free name")
            } else {
                (*name).to_string()
            };
            taken.insert(unique.clone());
            unique
        })
        .collect()
}

/// A `visit` method's callback parameters, and each branch's member and callback.
type VisitBranches = (Vec<String>, Vec<(String, String)>);

/// crozier's `visit` method from `start`: the callback parameters its
/// signature declares, and each `if self is Class.MEMBER:` branch with the
/// callback it returns.
fn visit_branches(lines: &[&str], start: usize, class: &str) -> Option<VisitBranches> {
    let opener = (start..lines.len()).find(|&at| lines[at].starts_with("    def visit("))?;
    let close = (opener..lines.len()).find(|&at| lines[at].ends_with(") -> T_Result:"))?;
    let signature: String = lines[opener..=close].concat();
    let inner = signature
        .split_once("def visit(")?
        .1
        .rsplit_once(") -> T_Result:")?
        .0;
    // Each parameter after `self` is `<name>: typing.Callable[[], T_Result]`,
    // whose annotation holds a comma of its own.
    const CALLBACK: &str = ": typing.Callable[[], T_Result]";
    let params = inner
        .trim()
        .strip_prefix("self,")?
        .split(CALLBACK)
        .map(|part| part.trim().trim_start_matches(',').trim())
        .filter(|part| !part.is_empty())
        .map(|part| {
            part.chars()
                .all(|c| c.is_ascii_alphanumeric() || c == '_')
                .then(|| part.to_string())
        })
        .collect::<Option<Vec<_>>>()?;
    if params.len() != inner.matches(CALLBACK).count() {
        return None;
    }
    let prefix = format!("        if self is {class}.");
    let mut branches = Vec::new();
    let mut at = close + 1;
    while at < lines.len() {
        let line = lines[at];
        if line.trim().is_empty() {
            at += 1;
            continue;
        }
        let name = line.strip_prefix(&prefix)?.strip_suffix(':')?;
        let callback = lines
            .get(at + 1)?
            .strip_prefix("            return ")?
            .strip_suffix("()")?;
        branches.push((name.to_string(), callback.to_string()));
        at += 2;
    }
    Some((params, branches))
}

/// The region from an enum's first member to the end of its file, where
/// Fern's members repeat a name and crozier's are the same values with each
/// repeat suffixed, visited by callbacks of their own.
pub(super) fn colliding_enum_member_names(
    pair: &Pair<'_>,
) -> Result<Option<super::Region>, String> {
    if !pair.rel.ends_with(".py") {
        return Ok(None);
    }
    let (Some((class, fern)), Some((crozier_class, crozier))) =
        (enum_members(pair.fern), enum_members(pair.crozier))
    else {
        return Ok(None);
    };
    let fern_names: Vec<&str> = fern.iter().map(|(_, name, _)| *name).collect();
    let repeated = fern_names
        .iter()
        .enumerate()
        .any(|(at, name)| fern_names[..at].contains(name));
    if class != crozier_class || !repeated || fern.len() != crozier.len() {
        return Ok(None);
    }
    let expected = suffixed(&fern_names);
    let same_members =
        fern.iter().zip(&crozier).zip(&expected).all(
            |(((_, _, fern_value), (_, name, value)), want)| fern_value == value && name == want,
        );
    if !same_members {
        return Ok(None);
    }
    let (Some(&(fern_start, _, _)), Some(&(start, _, _))) = (fern.first(), crozier.first()) else {
        return Ok(None);
    };
    // Every line between the members is the same on both sides.
    let between = |lines: &[&str], members: &[(usize, &str, &str)]| -> Vec<String> {
        let end = members.last().map_or(0, |(at, _, _)| *at);
        lines[members[0].0..=end]
            .iter()
            .enumerate()
            .filter(|(offset, _)| {
                !members
                    .iter()
                    .any(|(at, _, _)| *at == members[0].0 + offset)
            })
            .map(|(_, line)| (*line).to_string())
            .collect()
    };
    if between(pair.fern, &fern) != between(pair.crozier, &crozier) {
        return Ok(None);
    }
    // crozier visits each member, in order, by a callback its signature
    // declares, one callback per member.
    let Some((params, branches)) = visit_branches(pair.crozier, start, class) else {
        return Ok(None);
    };
    let names_in_order = branches.iter().map(|(name, _)| name).eq(expected.iter());
    // One distinct callback per member, in the signature's order.
    let callbacks: Vec<&String> = branches.iter().map(|(_, callback)| callback).collect();
    let one_each = callbacks.len() == params.len() && callbacks.iter().copied().eq(params.iter());
    if !names_in_order || !one_each || visit_branches(pair.fern, fern_start, class).is_none() {
        return Ok(None);
    }
    Ok(Some(super::Region {
        fern: fern_start..pair.fern.len(),
        crozier: start..pair.crozier.len(),
    }))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::departures::Context;

    const FERN: &str = r#"class SortingOptions(enum.StrEnum):
    """
    Sort records being returned.
    """

    CREATED_AT = "created_at"
    CREATED_AT = "-created_at"
    UPDATED_AT = "updated_at"

    def visit(self, created_at: typing.Callable[[], T_Result], updated_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is SortingOptions.CREATED_AT:
            return created_at()
        if self is SortingOptions.CREATED_AT:
            return created_at()
        if self is SortingOptions.UPDATED_AT:
            return updated_at()
"#;

    const CROZIER: &str = r#"class SortingOptions(enum.StrEnum):
    """
    Sort records being returned.
    """

    CREATED_AT = "created_at"
    CREATED_AT_1 = "-created_at"
    UPDATED_AT = "updated_at"

    def visit(
        self,
        created_at: typing.Callable[[], T_Result],
        created_at_1: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SortingOptions.CREATED_AT:
            return created_at()
        if self is SortingOptions.CREATED_AT_1:
            return created_at_1()
        if self is SortingOptions.UPDATED_AT:
            return updated_at()
"#;

    fn region(fern: &str, crozier: &str) -> Option<super::super::Region> {
        let context = Context::from_sources([], std::iter::empty());
        let fern: Vec<&str> = fern.split('\n').collect();
        let crozier: Vec<&str> = crozier.split('\n').collect();
        colliding_enum_member_names(&Pair {
            rel: "src/fern/types/sorting_options.py",
            fern: &fern,
            crozier: &crozier,
            context: &context,
        })
        .expect("no rule error")
    }

    #[test]
    fn a_repeated_member_name_is_suffixed_with_a_callback_of_its_own() {
        let found = region(FERN, CROZIER).expect("the departure applies");
        assert_eq!((found.fern.start, found.crozier.start), (5, 5));
    }

    #[test]
    fn any_other_rewrite_of_the_enum_is_refused() {
        // A value changed beside the suffix.
        assert!(region(FERN, &CROZIER.replace("\"-created_at\"", "\"-created\"")).is_none());
        // A suffix that is not the first free one.
        assert!(region(FERN, &CROZIER.replace("CREATED_AT_1", "CREATED_AT_2")).is_none());
        // The repeat sharing Fern's callback instead of its own.
        let shared = CROZIER
            .replace(
                "            return created_at_1()",
                "            return created_at()",
            )
            .replace("        created_at_1: typing.Callable[[], T_Result],\n", "");
        assert!(region(FERN, &shared).is_none());
        // A docstring change between the members.
        let fern = FERN.replace(
            "    CREATED_AT = \"-created_at\"",
            "    CREATED_AT = \"-created_at\"\n    # x",
        );
        assert!(region(&fern, CROZIER).is_none());
        // No repeated name: nothing for this rule to correct.
        let distinct = FERN.replace("    CREATED_AT = \"-created_at\"\n", "");
        assert!(region(&distinct, CROZIER).is_none());
    }
}
