//! `client-package-module-shadow`: a client package named `client` (a
//! document's `client` tag) beside its parent's `client.py` module. The
//! certified pair writes both `src/fern/client/` and `src/fern/client.py`; the
//! package shadows the module, so `from fern import FernApi` raises
//! `ImportError` and no documented call can run. crozier writes the package's
//! directory as `client_/`, the way a reserved name is escaped, and spells
//! every import of it, and every `reference.md` link into it, with that
//! directory. The client attribute (`client.client`), the class names and
//! every other byte stay Fern's.
//!
//! The rule recognises the move in three places, and nowhere else:
//!
//! - **the moved files**: a file only crozier has under `<parent>/client_/`
//!   and Fern's file at the same place under `<parent>/client/`, compared with
//!   each other by the engine's own rules and found to match;
//! - **a line naming the package** in the parent's `__init__.py` or
//!   `client.py` (`client_,`, `"client_": ".client_"`, `from .client_.client
//!   import …`), or a `reference.md` link into it (`src/fern/client_/client.py`),
//!   which is Fern's line with the escaped segment unescaped;
//! - **the split import** of the parent's `__init__.py`: Fern's one
//!   `from .client import AsyncFernApi, FernApi, GetClientsRequestLogic, …`,
//!   which imports the root client and the package's re-exported types from the
//!   one name, is crozier's `from .client import AsyncFernApi, FernApi` followed
//!   by `from .client_ import GetClientsRequestLogic, …`, the same names.
//!
//! A moved file's own departures (the colliding enum members of
//! rapidata-identity's `client_/types/get_clients_request_sort_item.py`) are
//! applied in that comparison but recorded only as the file's move.

use std::collections::BTreeSet;

use super::{Context, Pair, Region, Side};

/// The package name Fern writes beside a module of the same name.
const SHADOWING: &str = "client";
/// crozier's escaped directory for it.
const ESCAPED: &str = "client_";

/// One package crozier writes under its escaped directory: `fern` is the
/// directory Fern writes (`src/fern/client`), `crozier` crozier's
/// (`src/fern/client_`), `parent` the directory both sit in (`src/fern`, or
/// empty in the flat layout).
#[derive(Debug, Clone, PartialEq, Eq)]
pub(super) struct MovedPackage {
    parent: String,
    fern: String,
    crozier: String,
}

impl MovedPackage {
    fn at(&self, name: &str) -> String {
        if self.parent.is_empty() {
            name.to_string()
        } else {
            format!("{}/{name}", self.parent)
        }
    }
}

/// The packages the two trees' file lists show moved: crozier writes files
/// under `<parent>/client_/` and none under `<parent>/client/`, Fern the
/// reverse, and both trees hold `<parent>/client.py`, the module Fern's
/// package shadows.
pub(super) fn moved_packages(
    reference: &BTreeSet<String>,
    crozier: &BTreeSet<String>,
) -> Vec<MovedPackage> {
    let under = |files: &BTreeSet<String>, dir: &str| {
        files.iter().any(|rel| rel.starts_with(&format!("{dir}/")))
    };
    let parents: BTreeSet<String> = crozier
        .iter()
        .filter_map(|rel| {
            let (before, _) = rel.split_once(&format!("{ESCAPED}/"))?;
            (before.is_empty() || before.ends_with('/'))
                .then(|| before.trim_end_matches('/').to_string())
        })
        .collect();
    parents
        .into_iter()
        .map(|parent| {
            let join = |name: &str| {
                if parent.is_empty() {
                    name.to_string()
                } else {
                    format!("{parent}/{name}")
                }
            };
            MovedPackage {
                fern: join(SHADOWING),
                crozier: join(ESCAPED),
                parent: parent.clone(),
            }
        })
        .filter(|moved| {
            let module = moved.at("client.py");
            under(crozier, &moved.crozier)
                && !under(crozier, &moved.fern)
                && under(reference, &moved.fern)
                && !under(reference, &moved.crozier)
                && reference.contains(&module)
                && crozier.contains(&module)
        })
        .collect()
}

/// Whether `c` may continue a Python identifier.
fn identifier_char(c: char) -> bool {
    c.is_alphanumeric() || c == '_'
}

/// `line` with every escaped segment that `opens` admits the character
/// before and `closes` the character after written as Fern's `client`.
fn unescape(
    line: &str,
    opens: impl Fn(Option<char>) -> bool,
    closes: impl Fn(Option<char>) -> bool,
) -> String {
    let mut out = String::with_capacity(line.len());
    let mut rest = line;
    let mut before: Option<char> = None;
    while let Some(at) = rest.find(ESCAPED) {
        let after = rest[at + ESCAPED.len()..].chars().next();
        let prior = rest[..at].chars().next_back().or(before);
        out.push_str(&rest[..at]);
        if opens(prior) && closes(after) {
            out.push_str(SHADOWING);
        } else {
            out.push_str(ESCAPED);
        }
        before = Some('_');
        rest = &rest[at + ESCAPED.len()..];
    }
    out.push_str(rest);
    out
}

/// A Python line with every reference to the package as a module unescaped:
/// a relative import path (`.client_`, `from .client_.client import`), a
/// lazy-import key or `__all__` entry (`"client_"`), or a name of a
/// `from . import` list. A method, attribute or parameter `client_` is not
/// the package and keeps its spelling.
fn unescape_python(line: &str) -> String {
    let body = line.trim_start();
    let listed = body == format!("{ESCAPED},") || body.starts_with("from . import ");
    unescape(
        line,
        |c| matches!(c, Some('.' | '"')) || (listed && matches!(c, Some(' ') | None)),
        |c| !c.is_some_and(identifier_char),
    )
}

/// A `reference.md` line with every `/client_/` path segment unescaped.
fn unescape_link(line: &str) -> String {
    let slash = |c: Option<char>| c == Some('/');
    unescape(line, slash, slash)
}

/// One `from MODULE import …` statement starting at `lines[start]`, one line
/// or parenthesized over several: its end (exclusive), indent, module and
/// imported names.
fn import_statement<'l>(
    lines: &[&'l str],
    start: usize,
) -> Option<(usize, &'l str, &'l str, Vec<&'l str>)> {
    let line = lines.get(start)?;
    let body = line.trim_start();
    let indent = &line[..line.len() - body.len()];
    let (module, names) = body.strip_prefix("from ")?.split_once(" import ")?;
    if names == "(" {
        let close = (start + 1..lines.len()).find(|&at| lines[at] == format!("{indent})"))?;
        let names = lines[start + 1..close]
            .iter()
            .map(|name| name.trim().strip_suffix(','))
            .collect::<Option<Vec<_>>>()?;
        return Some((close + 1, indent, module, names));
    }
    Some((start + 1, indent, module, names.split(", ").collect()))
}

/// The moved packages whose parent holds `rel`'s `__init__.py` or `client.py`,
/// or all of them for `reference.md`.
fn moves_for<'m>(moves: &'m [MovedPackage], rel: &str) -> Vec<&'m MovedPackage> {
    moves
        .iter()
        .filter(|moved| {
            rel == "reference.md" || rel == moved.at("__init__.py") || rel == moved.at("client.py")
        })
        .collect()
}

/// The parent `__init__.py`'s split import: crozier's `from .client import …`
/// directly followed by `from .client_ import …`, where Fern writes one
/// `from .client import …` of the same names, sorted.
fn split_import(pair: &Pair<'_>) -> Option<Region> {
    let escaped = format!(".{ESCAPED}");
    let module = format!(".{SHADOWING}");
    let mut at = 0;
    while at < pair.crozier.len() {
        let Some((end, indent, first, names)) = import_statement(pair.crozier, at) else {
            at += 1;
            continue;
        };
        let next = import_statement(pair.crozier, end)
            .filter(|(_, next_indent, second, _)| *second == escaped && *next_indent == indent);
        if let (true, Some((last, _, _, moved))) = (first == module, next) {
            let mut wanted: Vec<&str> = names.iter().chain(&moved).copied().collect();
            wanted.sort_unstable();
            let found: Vec<_> = (0..pair.fern.len())
                .filter_map(|start| {
                    let (fern_end, fern_indent, fern_module, fern_names) =
                        import_statement(pair.fern, start)?;
                    (fern_module == module && fern_indent == indent && fern_names == wanted)
                        .then_some(start..fern_end)
                })
                .collect();
            if let [fern] = found.as_slice() {
                return Some(Region {
                    fern: fern.clone(),
                    crozier: at..last,
                });
            }
        }
        at = end;
    }
    None
}

/// The first crozier line naming the moved package that is Fern's line with
/// the segment unescaped: the `k`-th line of crozier's that reads `u` once
/// unescaped (or already reads it) pairs with the `k`-th Fern line reading
/// `u`, when the two sides hold as many.
fn renamed_line(pair: &Pair<'_>, unescape: fn(&str) -> String) -> Option<Region> {
    let unescaped: Vec<String> = pair.crozier.iter().map(|line| unescape(line)).collect();
    for (at, line) in pair.crozier.iter().enumerate() {
        let fern_spelling = &unescaped[at];
        if fern_spelling == line {
            continue;
        }
        let ordinal = unescaped[..at]
            .iter()
            .filter(|u| *u == fern_spelling)
            .count();
        let total = unescaped.iter().filter(|u| *u == fern_spelling).count();
        let fern: Vec<usize> = pair
            .fern
            .iter()
            .enumerate()
            .filter(|(_, fern)| **fern == fern_spelling.as_str())
            .map(|(index, _)| index)
            .collect();
        if fern.len() == total {
            let index = fern[ordinal];
            return Some(Region {
                fern: index..index + 1,
                crozier: at..at + 1,
            });
        }
    }
    None
}

/// The region rule: the split import or one renamed line of a file that
/// names a moved package.
pub(super) fn client_package_module_shadow(pair: &Pair<'_>) -> Result<Option<Region>, String> {
    let moves = pair.context.client_packages();
    if moves_for(moves, pair.rel).is_empty() {
        return Ok(None);
    }
    if pair.rel == "reference.md" {
        return Ok(renamed_line(pair, unescape_link));
    }
    let split = if pair.rel.ends_with("__init__.py") {
        split_import(pair)
    } else {
        None
    };
    Ok(split.or_else(|| renamed_line(pair, unescape_python)))
}

/// The file rule: a file of a moved package, only crozier's under `client_/`
/// or only Fern's under `client/`, whose counterpart on the other side exists
/// and matches it under the engine's rules.
pub(super) fn client_package_module_shadow_file(context: &Context, rel: &str, side: Side) -> bool {
    let Some((reference, crozier)) = context.roots.as_ref() else {
        return false;
    };
    context.client_packages().iter().any(|moved| {
        let (fern_rel, crozier_rel) = match side {
            Side::Crozier => match rel.strip_prefix(&format!("{}/", moved.crozier)) {
                Some(inner) => (format!("{}/{inner}", moved.fern), rel.to_string()),
                None => return false,
            },
            Side::Reference => match rel.strip_prefix(&format!("{}/", moved.fern)) {
                Some(inner) => (rel.to_string(), format!("{}/{inner}", moved.crozier)),
                None => return false,
            },
        };
        let (Ok(fern), Ok(ours)) = (
            std::fs::read_to_string(reference.join(&fern_rel)),
            std::fs::read_to_string(crozier.join(&crozier_rel)),
        ) else {
            return false;
        };
        fern == ours
            || crate::parity::compare_file(context, &fern_rel, &ours, &fern)
                .is_ok_and(|compared| compared.matches())
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    const FERN_INIT: &str = r#"if typing.TYPE_CHECKING:
    from . import (
        bidder,
        client,
        customer,
    )
    from .client import AsyncFernApi, FernApi, GetClientsRequestLogic, GetClientsRequestSortItem
    from .customer import GetCustomersRequestLogic
_dynamic_imports: typing.Dict[str, str] = {
    "GetClientsRequestLogic": ".client",
    "client": ".client",
}
__all__ = [
    "client",
]"#;

    const CROZIER_INIT: &str = r#"if typing.TYPE_CHECKING:
    from . import (
        bidder,
        client_,
        customer,
    )
    from .client import AsyncFernApi, FernApi
    from .client_ import GetClientsRequestLogic, GetClientsRequestSortItem
    from .customer import GetCustomersRequestLogic
_dynamic_imports: typing.Dict[str, str] = {
    "GetClientsRequestLogic": ".client_",
    "client_": ".client_",
}
__all__ = [
    "client_",
]"#;

    fn moved() -> Vec<MovedPackage> {
        let reference: BTreeSet<String> = ["src/fern/client.py", "src/fern/client/client.py"]
            .map(str::to_string)
            .into();
        let crozier: BTreeSet<String> = ["src/fern/client.py", "src/fern/client_/client.py"]
            .map(str::to_string)
            .into();
        moved_packages(&reference, &crozier)
    }

    /// Apply the rule until it finds nothing, as the engine does; whether the
    /// two sides then match.
    fn explained(rel: &str, fern: &str, crozier: &str) -> bool {
        let context = Context::default();
        context.client_packages.set(moved()).expect("unset");
        let fern: Vec<&str> = fern.split('\n').collect();
        let mut current: Vec<&str> = crozier.split('\n').collect();
        for _ in 0..32 {
            let region = client_package_module_shadow(&Pair {
                rel,
                fern: &fern,
                crozier: &current,
                context: &context,
            })
            .expect("no rule error");
            let Some(region) = region else { break };
            current.splice(region.crozier, fern[region.fern].iter().copied());
        }
        current == fern
    }

    #[test]
    fn a_moved_package_is_found_only_where_fern_shadows_the_module() {
        assert_eq!(
            moved(),
            vec![MovedPackage {
                parent: "src/fern".into(),
                fern: "src/fern/client".into(),
                crozier: "src/fern/client_".into(),
            }]
        );
        // No `client.py` beside Fern's package: nothing is shadowed.
        let reference: BTreeSet<String> = ["src/fern/client/client.py".to_string()].into();
        let crozier: BTreeSet<String> = ["src/fern/client_/client.py".to_string()].into();
        assert!(moved_packages(&reference, &crozier).is_empty());
        // Fern also writes `client_/`: not a move.
        let reference: BTreeSet<String> = [
            "src/fern/client.py",
            "src/fern/client/client.py",
            "src/fern/client_/client.py",
        ]
        .map(str::to_string)
        .into();
        let crozier: BTreeSet<String> = ["src/fern/client.py", "src/fern/client_/client.py"]
            .map(str::to_string)
            .into();
        assert!(moved_packages(&reference, &crozier).is_empty());
    }

    #[test]
    fn the_parent_init_s_renames_and_split_import_are_explained() {
        assert!(explained("src/fern/__init__.py", FERN_INIT, CROZIER_INIT));
    }

    #[test]
    fn any_other_change_to_the_parent_init_is_refused() {
        // A name moved to the other statement's list is not Fern's union.
        let dropped = CROZIER_INIT.replace(
            "from .client_ import GetClientsRequestLogic, GetClientsRequestSortItem",
            "from .client_ import GetClientsRequestLogic",
        );
        assert!(!explained("src/fern/__init__.py", FERN_INIT, &dropped));
        // Another module renamed the same way is not the moved package.
        let other = CROZIER_INIT.replace("        customer,", "        customer_,");
        assert!(!explained("src/fern/__init__.py", FERN_INIT, &other));
        // An identifier merely containing the segment is left alone.
        let fern = FERN_INIT.replace("        bidder,", "        httpx_client,");
        let ours = CROZIER_INIT.replace("        bidder,", "        httpx_client_x,");
        assert!(!explained("src/fern/__init__.py", &fern, &ours));
        // A file of no moved package's parent.
        assert!(!explained(
            "src/fern/types/__init__.py",
            FERN_INIT,
            CROZIER_INIT
        ));
    }

    #[test]
    fn the_root_client_s_imports_and_reference_links_are_explained() {
        let fern = "if typing.TYPE_CHECKING:\n    from .client.client import AsyncClientClient, ClientClient\n    def client(self):\n            from .client.client import ClientClient";
        let ours = "if typing.TYPE_CHECKING:\n    from .client_.client import AsyncClientClient, ClientClient\n    def client(self):\n            from .client_.client import ClientClient";
        assert!(explained("src/fern/client.py", fern, ours));
        // The attribute renamed too is not the move.
        let renamed = ours.replace("def client(self)", "def client_(self)");
        assert!(!explained("src/fern/client.py", fern, &renamed));
        let link = r#"<details><summary><code>client.client.<a href="src/fern/client/client.py#L37-L73">create</a>(...)</code></summary>"#;
        let ours = link.replace("/client/client.py", "/client_/client.py");
        assert!(explained("reference.md", link, &ours));
        // The call chain renamed is not a link into the package.
        let chain = ours.replace("client.client.<a", "client.client_.<a");
        assert!(!explained("reference.md", link, &chain));
    }

    #[test]
    fn a_moved_file_must_match_its_counterpart() {
        let trees = tempfile::tempdir().expect("tempdir");
        let (reference, crozier) = (trees.path().join("fern"), trees.path().join("crozier"));
        let write = |root: &std::path::Path, rel: &str, text: &str| {
            let path = root.join(rel);
            std::fs::create_dir_all(path.parent().expect("parent")).expect("mkdir");
            std::fs::write(path, text).expect("write");
        };
        write(&reference, "src/fern/client.py", "x = 1\n");
        write(&crozier, "src/fern/client.py", "x = 1\n");
        write(&reference, "src/fern/client/raw_client.py", "y = 1\n");
        write(&crozier, "src/fern/client_/raw_client.py", "y = 1\n");
        write(&reference, "src/fern/client/types/a.py", "z = 1\n");
        write(&crozier, "src/fern/client_/types/a.py", "z = 2\n");
        let context = Context::from_trees(&reference, &crozier);
        let holds = |rel: &str, side| client_package_module_shadow_file(&context, rel, side);
        assert!(holds("src/fern/client_/raw_client.py", Side::Crozier));
        assert!(holds("src/fern/client/raw_client.py", Side::Reference));
        // A moved file that differs from Fern's is no move.
        assert!(!holds("src/fern/client_/types/a.py", Side::Crozier));
        assert!(!holds("src/fern/client/types/a.py", Side::Reference));
        // A file outside the moved package.
        assert!(!holds("src/fern/other/raw_client.py", Side::Crozier));
    }
}
