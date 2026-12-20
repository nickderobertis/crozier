"""Boundary tests for the golden-reach store (`tools/surface-census/reach_store.py`).

The store keeps each golden test's executed counter regions relative to its
enclosing function, and `plan` decides what a change re-runs. These cases drive
the real parser over real Rust source, the real store files on disk, `plan` over
a real scratch git repository (every rule of the carry rule, one commit each),
and the real host lock from a second process.
"""

from __future__ import annotations

import datetime
import gzip
import importlib.util
import json
import os
import re
import subprocess
import sys
import textwrap
import time
from collections.abc import Mapping
from pathlib import Path
from typing import IO, TYPE_CHECKING, Any

if TYPE_CHECKING:
    from reach_store import Plan, Tree

import pytest

REPO = Path(__file__).resolve().parents[3]
HERE = REPO / "tools" / "surface-census"


def _load(name: str, file: str) -> Any:
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


RS = _load("reach_store", "reach_store.py")

# Each scratch repository carries the real tree's line-ending rule, and every file is
# written into it with LF: on Windows both `write_text` and a clone would give it CRLF,
# which the real checkout never holds and the planner rightly refuses to attribute.
GITATTRIBUTES = (REPO / ".gitattributes").read_text(encoding="utf-8")

LIB = textwrap.dedent(
    """\
    use std::fmt;

    pub const LIMIT: usize = 3;

    pub struct Model {
        name: String,
    }

    pub trait Shape {
        fn area(&self) -> u8 {
            0
        }
    }

    impl Shape for Model {}

    impl Model {
        pub fn new(name: &str) -> Self {
            Model { name: name.to_string() }
        }
    }

    impl fmt::Display for Model {
        fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
            write!(f, "{}", self.name)
        }
    }

    pub fn render(names: &[&str]) -> String {
        let shown: Vec<String> = names.iter().take(LIMIT).map(|n| Model::new(n).to_string()).collect();
        shown.join(",")
    }

    pub fn untouched(x: u8) -> u8 {
        if x > 1 { x * 2 } else { x }
    }

    pub const fn width() -> usize {
        4
    }

    pub fn outer() -> u8 {
        fn inner() -> u8 {
            7
        }
        inner()
    }

    #[cfg(windows)]
    fn separator() -> char {
        '\\\\'
    }

    #[cfg(not(windows))]
    fn separator() -> char {
        '/'
    }

    #[cfg(test)]
    mod tests {
        use super::*;
        const SAMPLE: &str = "a";

        #[test]
        fn renders() {
            assert_eq!(render(&[SAMPLE]), "a");
        }
    }
    """
)


def tree_of(source: str, path: str = "src/lib.rs") -> Tree:
    return RS.read_tree(Path("."), {path: source.encode()})


def test_tokens_keep_strings_chars_and_lifetimes_whole_and_drop_comments() -> None:
    source = "let a = \"{ } \\\" //\"; /* x /* y */ z */ let b = r#\"q\"{\"#; f('\\'', '{', &'a str, b'}'); // tail"
    texts = [t.text for t in RS.tokenize(source.encode())]
    assert '"{ } \\" //"' in texts
    assert 'r#"q"{"#' in texts
    assert "'\\''" in texts and "'{'" in texts and "'a" in texts and "b'}'" in texts
    assert not any(t.startswith(("/*", "//")) for t in texts)
    assert texts.count("{") == 0, "a brace inside a literal is never a token of its own"


def test_function_keys_name_methods_trait_impls_nested_fns_and_twins_and_drop_test_code() -> None:
    tree = tree_of(LIB)
    keys = set(tree.functions)
    assert {
        "src/lib.rs::Shape::area",
        "src/lib.rs::Model::new",
        "src/lib.rs::<Model as Display>::fmt",
        "src/lib.rs::render",
        "src/lib.rs::untouched",
        "src/lib.rs::width",
        "src/lib.rs::outer",
        "src/lib.rs::outer::inner",
        "src/lib.rs::separator",
        "src/lib.rs::separator#2",
        "src/lib.rs::{items}",
    } == keys
    assert tree.functions["src/lib.rs::width"].const_fn
    assert tree.functions["src/lib.rs::<Model as Display>::fmt"].trait_ctx


def test_a_file_only_a_cfg_test_module_declares_is_not_measured() -> None:
    tree = RS.read_tree(
        Path("."),
        {"src/lib.rs": b"#[cfg(test)]\nmod checks;\npub fn a() {}\n", "src/checks.rs": b"fn helper() {}\n"},
    )
    assert set(tree.files) == {"src/lib.rs"}
    assert "src/checks.rs::helper" not in tree.functions


def _span_of(source: str, snippet: str) -> tuple[int, int, int, int]:
    """The llvm-cov `[line, col, line, col]` of the first occurrence of `snippet` (end exclusive)."""
    start = source.index(snippet)
    end = start + len(snippet)

    def at(offset: int) -> tuple[int, int]:
        line = source.count("\n", 0, offset) + 1
        return line, offset - (source.rfind("\n", 0, offset) + 1) + 1

    return (*at(start), *at(end))


def _text(source: str, region: tuple[int, int, int, int]) -> str:
    lines = source.split("\n")
    starts = [0]
    for line in lines:
        starts.append(starts[-1] + len(line) + 1)
    return source[starts[region[0] - 1] + region[1] - 1 : starts[region[2] - 1] + region[3] - 1]


def test_a_region_maps_exactly_onto_its_code_through_comments_whitespace_and_reflow() -> None:
    regions = [_span_of(LIB, "{ x * 2 }"), _span_of(LIB, "x > 1"), _span_of(LIB, 'shown.join(",")')]
    before = tree_of(LIB)
    placed = [before.encode("src/lib.rs", region) for region in regions]
    assert all(position is not None for position in placed), "every region lies in a function"
    encoded = [position for position in placed if position is not None]
    moved = LIB.replace(
        "pub fn untouched(x: u8) -> u8 {\n    if x > 1 { x * 2 } else { x }\n}",
        "// A comment above the function.\n\n/// And a doc comment.\npub fn untouched(\n    x: u8,\n) -> u8 {\n"
        "    // one inside\n    if x > 1 {\n        x * 2\n    } else {\n        x\n    }\n}",
    ).replace("pub fn render(", "// shifted\n\npub fn render(")
    after = tree_of(moved)
    for key in ("src/lib.rs::untouched", "src/lib.rs::render"):
        assert before.functions[key].digest == after.functions[key].digest, f"{key}'s tokens did not change"
    for region, (key, position) in zip(regions, encoded, strict=True):
        file, decoded = after.decode(key, position)
        assert file == "src/lib.rs"
        assert " ".join(_text(moved, decoded).split()) == " ".join(_text(LIB, region).split())
    # The reflowed arm now spans three lines; its start is exactly the `{` that opens it.
    _file, arm = after.decode(*encoded[0])
    assert _text(moved, arm).startswith("{") and _text(moved, arm).endswith("}") and arm[2] - arm[0] == 2


def test_a_token_change_changes_the_digest_and_a_comment_does_not() -> None:
    base = tree_of(LIB).functions["src/lib.rs::untouched"].digest
    assert tree_of(LIB.replace("x * 2", "x * /* doubled */ 2")).functions["src/lib.rs::untouched"].digest == base
    assert tree_of(LIB.replace("x * 2", "x * 3")).functions["src/lib.rs::untouched"].digest != base


def _store(tree: Tree, commit: str, tests: dict[str, list[str]], fixtures: dict[str, list[str]], **top: object) -> dict:
    functions = tree.table()
    for key, value in functions.items():
        # A file whose every token is a `fn`'s or a test's has an empty `{items}`, with no region.
        value["regions"] = [[0, 0, 0, 1]] if tree.functions[key].indices else []
    store = {
        "schema": 1,
        "commit": commit,
        "rustc": "1.96.0 abc",
        "llvm": "22.1.2",
        "full_at": commit,
        "steps_since_full": 0,
        "measured_at": RS.now_iso(),
        "tests": {name: {"commit": commit, "regions": {k: [0] for k in keys}} for name, keys in tests.items()},
        "fixtures": {name: {"commit": commit, "regions": {k: [0] for k in keys}} for name, keys in fixtures.items()},
        "functions": functions,
    }
    store.update(top)
    return store


def _one_function(store: dict, **change: object) -> dict:
    """`store` with its `render` function record changed, and no entry naming it."""
    functions = {key: dict(value) for key, value in store["functions"].items()}
    functions["src/lib.rs::render"].update(change)
    return {**store, "tests": {}, "functions": functions}


def test_the_store_round_trips_byte_stably_and_refuses_any_other_schema(tmp_path: Path) -> None:
    store = _store(tree_of(LIB), "a" * 40, {"t": ["src/lib.rs::render"]}, {})
    path = tmp_path / "base.json.gz"
    RS.save(store, path)
    first = path.read_bytes()
    RS.save(RS.load(path), path)
    assert path.read_bytes() == first, "one content is one byte stream (mtime-free gzip, sorted keys)"
    assert RS.load(path) == store
    path.write_bytes(gzip.compress(b"{}")[:10] + b"not deflate data" + gzip.compress(b"{}")[-8:])
    with pytest.raises(RS.StoreError, match="not a gzip-compressed JSON store"):
        RS.load(path)
    for broken, message in (
        ({**store, "schema": 2}, "schema 2"),
        ({k: v for k, v in store.items() if k != "llvm"}, "not exactly"),
        ({**store, "commit": "main"}, "40-hex"),
        ({**store, "tests": {"t": {"commit": "a" * 40, "regions": {"src/lib.rs::render": [5]}}}}, "entry"),
        (_one_function(store, digest="not-a-digest"), "hex digest"),
        (_one_function(store, start=9, end=3), "start <= end"),
        (_one_function(store, file="src/other.rs"), "`<file>::<path>`"),
        (_one_function(store, regions=[[0, -1, 0, 1]]), "token-relative regions"),
        (_one_function(store, regions=[[2, 0, 1, 3]]), "token-relative regions"),
        ({**store, "schema": True}, "schema True"),
    ):
        with gzip.open(path, "wt", encoding="utf-8") as handle:
            json.dump(broken, handle)
        with pytest.raises(RS.StoreError, match=message):
            RS.load(path)


E2E = textwrap.dedent(
    """\
    use std::path::Path;

    struct Corpus {
        api: &'static str,
    }

    const ALPHA: Corpus = Corpus {
        api: "alpha",
    };

    const BETA: Corpus = Corpus {
        api: "beta",
    };

    const CORPORA: &[&Corpus] = &[&ALPHA, &BETA];

    fn fixture_dir(api: &str) -> std::path::PathBuf {
        Path::new("tests/fixtures").join(api)
    }

    fn assert_corpus_matches(c: &Corpus) {
        let compared = fixture_dir(c.api);
        let _settings = include_str!("data/golden-settings.json");
        assert!(compared.exists());
    }

    #[test]
    fn alpha_matches_fern_output() {
        assert_corpus_matches(&ALPHA);
    }

    #[test]
    fn beta_matches_fern_output() {
        assert_corpus_matches(&BETA);
    }

    #[test]
    fn every_corpus_is_listed() {
        assert_eq!(CORPORA.len(), 2);
    }

    fn compared() -> usize {
        CORPORA.len()
    }
    """
)

CARGO = '[package]\nname = "crozier"\nversion = "0.0.1"\n\n[dependencies]\nserde = "1"\n'
LOCK = (
    'version = 4\n\n[[package]]\nname = "crozier"\nversion = "0.0.1"\ndependencies = ["serde"]\n\n'
    '[[package]]\nname = "serde"\nversion = "1.0.1"\n'
)


def git(root: Path, *args: str) -> str:
    run = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True)
    return run.stdout.strip()


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    files = {
        "src/lib.rs": LIB,
        "templates/client.py.j2": "class Client: ...\n",
        "Cargo.toml": CARGO,
        "Cargo.lock": LOCK,
        ".gitattributes": GITATTRIBUTES,
        "CHANGELOG.md": "# Changelog\n",
        "crates/crozier-e2e/tests/e2e.rs": E2E,
        "tests/fixtures/alpha/expected/client.py": "class Client: ...\n",
        "tests/fixtures/beta/expected/client.py": "class Client: ...\n",
        "tests/fixtures/corpus-sources/alpha/openapi.yaml": "openapi: 3.0.0\n",
        "docs/openapi-surface/handwritten/fx/openapi.yml": "openapi: 3.0.0\n",
        "docs/openapi-surface/handwritten/fx/fern-expected/x.py": "x = 1\n",
        "crates/crozier-e2e/tests/data/golden-settings.json": "{}\n",
        "crates/crozier-e2e/tests/data/unrelated.json": "{}\n",
        "tests/fixtures/corpus-sources.tsv": (
            "# corpus_name\tpath\tsource_url\tsha256\n"
            "alpha\ttests/fixtures/corpus-sources/alpha/openapi.yaml\thttps://example.test/a\taaaa\n"
            "beta\ttests/fixtures/corpus-sources/beta/openapi.yaml\thttps://example.test/b\tbbbb\n"
        ),
    }
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8", newline="\n")
    git(root.parent, "init", "-q", "-b", "main", str(root))
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "empty")
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base")
    return root


TESTS = {
    "alpha_matches_fern_output": RS.Inputs("alpha_matches_fern_output", "alpha", frozenset({"alpha"})),
    "beta_matches_fern_output": RS.Inputs("beta_matches_fern_output", "beta", frozenset({"beta"})),
}
CONSTANTS = {"ALPHA": "alpha_matches_fern_output", "BETA": "beta_matches_fern_output"}
VERSIONS = ("1.96.0 abc", "22.1.2")


def base_of(root: Path, **top: object) -> dict:
    return _store(
        RS.read_tree(root),
        git(root, "rev-parse", "HEAD"),
        {
            "alpha_matches_fern_output": ["src/lib.rs::render", "src/lib.rs::Model::new"],
            "beta_matches_fern_output": ["src/lib.rs::untouched"],
        },
        {"fx": ["src/lib.rs::<Model as Display>::fmt"]},
        **top,
    )


def step(
    root: Path, edits: Mapping[str, str | None], base: dict | None = None, versions: tuple[str, str] = VERSIONS
) -> Plan:
    base = base or base_of(root)
    for path, text in edits.items():
        if text is None:
            (root / path).unlink()
        else:
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(text, encoding="utf-8", newline="\n")
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "step")
    return RS.plan(root, base, RS.read_tree(root), TESTS, {"fx"}, CONSTANTS, versions)


def edit(root: Path, path: str, old: str, new: str) -> dict[str, str]:
    text = (root / path).read_text(encoding="utf-8")
    assert old in text, old
    return {path: text.replace(old, new, 1)}


RERUN_CASES = [
    ("a body edit re-runs the tests that executed it", "src/lib.rs", "x * 2", "x * 3", {"beta"}, set()),
    (
        "a comment and a reflow re-run nothing",
        "src/lib.rs",
        "{ x * 2 }",
        "{\n        // doubled\n        x * 2\n    }",
        set(),
        set(),
    ),
    (
        "a body edit a fixture executed re-runs the fixture",
        "src/lib.rs",
        '"{}", self.name',
        '"{} ", self.name',
        set(),
        {"fx"},
    ),
    ("its golden's fixture tree", "tests/fixtures/alpha/expected/client.py", "...", "pass", {"alpha"}, set()),
    ("its source document", "tests/fixtures/corpus-sources/alpha/openapi.yaml", "3.0.0", "3.0.3", {"alpha"}, set()),
    (
        "a hand-written fixture's document",
        "docs/openapi-surface/handwritten/fx/openapi.yml",
        "3.0.0",
        "3.1.0",
        set(),
        {"fx"},
    ),
    (
        "a hand-written fixture's Fern tree is no input of its run",
        "docs/openapi-surface/handwritten/fx/fern-expected/x.py",
        "1",
        "2",
        set(),
        set(),
    ),
    (
        "a golden test's own function",
        "crates/crozier-e2e/tests/e2e.rs",
        "assert_corpus_matches(&ALPHA);",
        "assert_corpus_matches(&ALPHA);\n    let _ = 1;",
        {"alpha"},
        set(),
    ),
    (
        "a golden test's Corpus literal",
        "crates/crozier-e2e/tests/e2e.rs",
        'api: "beta",',
        'api: "beta", ',
        set(),
        set(),
    ),
    (
        "a corpus list no golden test reaches",
        "crates/crozier-e2e/tests/e2e.rs",
        "&[&ALPHA, &BETA]",
        "&[&BETA, &ALPHA]",
        set(),
        set(),
    ),
    (
        "an unrelated test",
        "crates/crozier-e2e/tests/e2e.rs",
        "CORPORA.len(), 2",
        'CORPORA.len(), 2, "two"',
        set(),
        set(),
    ),
    ("CHANGELOG.md alone", "CHANGELOG.md", "# Changelog", "# Changelog\n\n## 0.0.2", set(), set()),
    ("its corpus-sources.tsv row", "tests/fixtures/corpus-sources.tsv", "\taaaa", "\taaab", {"alpha"}, set()),
    (
        "a substantive Corpus literal change",
        "crates/crozier-e2e/tests/e2e.rs",
        'api: "beta",',
        'api: "beta",\n    name: "b",',
        {"beta"},
        set(),
    ),
    (
        "a suite data file nothing reachable names",
        "crates/crozier-e2e/tests/data/unrelated.json",
        "{}",
        '{"a": 1}',
        set(),
        set(),
    ),
]


@pytest.mark.parametrize(
    ("case", "path", "old", "new", "tests", "fixtures"), RERUN_CASES, ids=[c[0] for c in RERUN_CASES]
)
def test_a_change_re_runs_exactly_the_tests_and_fixtures_it_reaches(
    repo: Path, case: str, path: str, old: str, new: str, tests: set[str], fixtures: set[str]
) -> None:
    plan = step(repo, edit(repo, path, old, new))
    assert plan.full is None, case
    assert {name.split("_", 1)[0] for name in plan.tests} == tests, case
    assert set(plan.fixtures) == fixtures, case


FULL_CASES = [
    (
        "a const outside any function",
        {"src/lib.rs": ("LIMIT: usize = 3", "LIMIT: usize = 4")},
        "outside function bodies",
    ),
    ("a template the crate embeds", {"templates/client.py.j2": ("...", "pass")}, "templates/client.py.j2"),
    (
        "a dependency in Cargo.lock",
        {"Cargo.lock": ('version = "1.0.1"', 'version = "1.0.2"')},
        "Cargo.lock changed beyond",
    ),
    ("a const fn", {"src/lib.rs": ("    4\n", "    5\n")}, "const fn"),
    ("a removed const fn", {"src/lib.rs": ("pub const fn width() -> usize {\n    4\n}", "")}, "const fn"),
    ("a const fn made ordinary", {"src/lib.rs": ("pub const fn width()", "pub fn width()")}, "const fn"),
    ("a removed trait default", {"src/lib.rs": ("    fn area(&self) -> u8 {\n        0\n    }", "")}, "trait"),
    (
        "an override added to a trait impl",
        {
            "src/lib.rs": (
                "impl Shape for Model {}",
                "impl Shape for Model {\n    fn area(&self) -> u8 {\n        1\n    }\n}",
            )
        },
        "trait",
    ),
    (
        "a helper the golden tests reach",
        {"crates/crozier-e2e/tests/e2e.rs": ("join(api)", 'join(api).join(".")')},
        "the golden tests reach it",
    ),
    ("the toolchain file", {"rust-toolchain.toml": (None, '[toolchain]\nchannel = "1.97.0"\n')}, "rust-toolchain.toml"),
    (
        "a suite data file a reachable helper names",
        {"crates/crozier-e2e/tests/data/golden-settings.json": ("{}", '{"a": 1}')},
        "code the golden tests reach names it",
    ),
    (
        "a row-keyed table new since the base",
        {"tests/fixtures/corpus-remote-ref-pins.tsv": (None, "alpha\tpin\n")},
        "is new since the base",
    ),
]


@pytest.mark.parametrize(("case", "changes", "reason"), FULL_CASES, ids=[c[0] for c in FULL_CASES])
def test_a_change_no_function_can_own_re_runs_every_test(
    repo: Path, case: str, changes: dict[str, tuple[str | None, str]], reason: str
) -> None:
    edits: dict[str, str | None] = {}
    for path, (old, new) in changes.items():
        edits |= {path: new} if old is None else edit(repo, path, old, new)
    plan = step(repo, edits)
    assert plan.full is not None and reason in plan.full, (case, plan.full)
    assert set(plan.tests) == set(TESTS) and set(plan.fixtures) == {"fx"}


def test_a_release_commit_bumping_only_crozier_s_version_re_runs_nothing(repo: Path) -> None:
    edits = edit(repo, "Cargo.toml", 'version = "0.0.1"', 'version = "0.0.2"')
    edits |= edit(repo, "Cargo.lock", 'name = "crozier"\nversion = "0.0.1"', 'name = "crozier"\nversion = "0.0.2"')
    edits |= edit(repo, "CHANGELOG.md", "# Changelog", "# Changelog\n\n## 0.0.2")
    plan = step(repo, edits)
    assert (plan.full, set(plan.tests), set(plan.fixtures)) == (None, set(), set())


@pytest.mark.parametrize(
    ("top", "versions", "reason"),
    [
        ({"rustc": "1.95.0 old"}, VERSIONS, "measured with rustc 1.95.0"),
        (
            {"rustc": "1.96.0 abc aarch64-apple-darwin"},
            ("1.96.0 abc x86_64-unknown-linux-gnu", "22.1.2"),
            "measured with rustc 1.96.0 abc aarch64-apple-darwin",
        ),
        (
            {"rustc": "1.96.0 abc"},
            ("1.96.0 abc x86_64-unknown-linux-gnu", "22.1.2"),
            "this tree builds with rustc 1.96.0 abc x86_64-unknown-linux-gnu",
        ),
        ({"measured_at": "2026-01-01T00:00:00Z"}, VERSIONS, "more than 7"),
        ({"steps_since_full": 20}, VERSIONS, "21 since a full measurement, over 20"),
    ],
    ids=["another compiler", "another host", "legacy host missing", "older than seven days", "past twenty steps"],
)
def test_the_drift_bound_measures_fully_and_says_why(repo: Path, top: dict, versions: tuple, reason: str) -> None:
    plan = step(repo, {}, base_of(repo, **top), versions=versions)
    assert plan.full is not None and reason in plan.full
    assert set(plan.tests) == set(TESTS) and set(plan.fixtures) == {"fx"}


def test_twenty_steps_is_still_inside_the_bound(repo: Path) -> None:
    assert step(repo, {}, base_of(repo, steps_since_full=19)).full is None


def _hold(handle: IO[str]) -> None:
    """Take the host lock as another measurement would: fcntl on POSIX, a byte lock on Windows."""
    if sys.platform == "win32":
        import msvcrt

        msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        return
    import fcntl

    fcntl.flock(handle.fileno(), fcntl.LOCK_EX)


def _release(handle: IO[str]) -> None:
    if sys.platform == "win32":
        import msvcrt

        msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        return
    import fcntl

    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def test_the_instrumented_lock_says_it_waits_and_enters_only_once_released(tmp_path: Path) -> None:
    env = dict(os.environ, XDG_CACHE_HOME=str(tmp_path))
    lock = tmp_path / "crozier" / "instrumented-measurement.lock"
    lock.parent.mkdir(parents=True)
    with lock.open("a+") as held:
        _hold(held)
        child = subprocess.Popen(
            [
                sys.executable,
                "-c",
                f"import sys; sys.path.insert(0, {str(HERE)!r}); import reach_store as RS\n"
                "with RS.instrumented_lock('probe'):\n"
                "    with RS.instrumented_lock('nested'):\n"
                "        print('inside', flush=True)\n",
            ],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        assert child.stderr is not None and child.stdout is not None
        waiting = child.stderr.readline()
        assert "probe: waiting for the instrumented-measurement lock" in waiting
        time.sleep(0.5)
        assert child.poll() is None, "it entered while another process held the lock"
        _release(held)
    out, err = child.communicate(timeout=30)
    assert child.returncode == 0, err
    assert out == "inside\n", "re-entering in the same process takes the lock it holds, never a second wait"
    assert "probe: took the instrumented-measurement lock" in err


def test_measured_at_parses_the_stamp_the_store_writes() -> None:
    stamp = RS.measured_at({"measured_at": RS.now_iso()})
    assert abs((datetime.datetime.now(datetime.UTC) - stamp).total_seconds()) < 5


def test_the_coverage_index_states_the_contract_this_reader_enforces() -> None:
    """The base contract is stated once, in the coverage index; the reader's constants are held to it."""
    doc = (REPO / "docs" / "openapi-surface-coverage.md").read_text(encoding="utf-8")
    section = doc.split("#### Repinning: the store, the base and `just census-repin`", 1)[1].split("\n#", 1)[0]
    flat = " ".join(section.split())
    keys = flat.split("**keys**", 1)[1].split("**drift bound**", 1)[0]

    assert tuple(re.findall(r"`(\w+)`", keys)) == RS.TOP_LEVEL
    assert f"more than **{RS.MAX_AGE_DAYS}** days old" in flat
    assert f"more than **{RS.MAX_STEPS}** steps past a full measurement" in flat
    base = _load("reach_base", "reach_base.py")
    assert f"`{base.ARTIFACT_PREFIX}<40-hex commit>`, one file `{base.ARTIFACT_FILE}`, kept 90 days" in flat
    assert f"`schema` ({RS.SCHEMA}; any other is refused)" in keys


def test_a_region_ending_at_a_token_boundary_encodes_the_same_whatever_follows_it() -> None:
    """An end right after `tag` is one position, whether `)` follows at once or after a trailing comma."""
    before = "fn caller(tag: &str) -> usize {\n    count(tag)\n}\n"
    after = "fn caller(tag: &str) -> usize {\n    count(\n        tag,\n    )\n}\n"
    old, new = tree_of(before), tree_of(after)
    assert old.functions["src/lib.rs::caller"].digest == new.functions["src/lib.rs::caller"].digest
    start = before.index("tag)")
    region = (*_line_col(before, start), *_line_col(before, start + 3))
    start = after.index("tag,")
    moved = (*_line_col(after, start), *_line_col(after, start + 3))
    assert old.encode("src/lib.rs", region) == new.encode("src/lib.rs", moved)


def _line_col(source: str, offset: int) -> tuple[int, int]:
    return source.count("\n", 0, offset) + 1, offset - (source.rfind("\n", 0, offset) + 1) + 1


def test_a_function_only_a_fixtures_control_run_executed_re_runs_that_fixture(repo: Path) -> None:
    """A fixture declaring a setting is measured twice; a change its control run alone reached re-runs it."""
    base = base_of(repo)
    base["fixtures"]["fx"]["control"] = {"src/lib.rs::untouched": [0]}
    base["tests"] = {name: entry for name, entry in base["tests"].items() if name != "beta_matches_fern_output"}
    plan = step(repo, edit(repo, "src/lib.rs", "x * 2", "x * 3"), base)
    assert (plan.full, set(plan.fixtures)) == (None, {"fx"})
    assert plan.reasons["fixture fx"] == "it executed changed src/lib.rs::untouched"


@pytest.mark.parametrize(
    ("before", "after", "key"),
    [
        ("pub fn a() -> impl std::fmt::Debug { (1,) }", "pub fn a() -> impl std::fmt::Debug { (1) }", "a"),
        ("pub fn a() { (|x, y| x + y,); }", "pub fn a() { (|x, y| x + y); }", "a"),
        ("pub fn a(x: (u8,)) {}", "pub fn a(x: (u8)) {}", "a"),
        ("pub fn a() -> (u8,) { todo!() }", "pub fn a() -> (u8) { todo!() }", "a"),
        ("pub fn a(x: (u8,)) { let (y,) = x; }", "pub fn a(x: (u8,)) { let (y) = x; }", "a"),
        ("pub fn a() { pick!(1,); }", "pub fn a() { pick!(1); }", "a"),
        ("pub fn a() { pick![1,]; }", "pub fn a() { pick![1]; }", "a"),
        ("pub fn a() { pick!{1,}; }", "pub fn a() { pick!{1}; }", "a"),
        ("#[custom(a,)] pub fn a() {}", "#[custom(a)] pub fn a() {}", "{items}"),
        ("#![custom(a,)] pub fn a() {}", "#![custom(a)] pub fn a() {}", "{items}"),
        ("macro_rules! pick { (a,) => { 1 }; }", "macro_rules! pick { (a) => { 1 }; }", "{items}"),
        ("pub fn a() { (factory::<A, B>(),); }", "pub fn a() { (factory::<A, B>()); }", "a"),
        (
            "pub fn a() { (factory::<fn() -> Result<A, B>, C>(),); }",
            "pub fn a() { (factory::<fn() -> Result<A, B>, C>()); }",
            "a",
        ),
    ],
)
def test_semantic_commas_change_the_real_parsers_digest(before: str, after: str, key: str) -> None:
    assert (
        tree_of(before).functions[f"src/lib.rs::{key}"].digest != tree_of(after).functions[f"src/lib.rs::{key}"].digest
    )


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("pub fn a() { consume(1); }", "pub fn a() { consume(\n1,\n); }"),
        ("pub fn a(x: u8) {}", "pub fn a(\nx: u8,\n) {}"),
        ("pub fn a() { let _ = (1, 2); }", "pub fn a() { let _ = (\n1, 2,\n); }"),
        ("pub fn a() { let _ = (1 < 2, 3); }", "pub fn a() { let _ = (1 < 2, 3,); }"),
        ("pub fn a() { let _ = !(consume(1)); }", "pub fn a() { let _ = !(consume(\n1,\n)); }"),
        ("pub fn a<T>() { consume::<T>(); }", "pub fn a<T,>() { consume::<T,>(); }"),
    ],
)
def test_ordinary_list_commas_stay_stable_through_reflow(before: str, after: str) -> None:
    assert tree_of(before).functions["src/lib.rs::a"].digest == tree_of(after).functions["src/lib.rs::a"].digest


def test_decoding_refuses_offsets_that_reverse_a_region_in_the_real_source() -> None:
    tree = tree_of("pub fn a() -> u8 { 1 }\n")
    with pytest.raises(RS.StoreError, match="starts after its end"):
        tree.decode("src/lib.rs::a", [0, 10, 1, 0])


def test_a_base_with_physically_reversed_regions_measures_fully(repo: Path) -> None:
    base = base_of(repo)
    base["functions"]["src/lib.rs::render"]["regions"] = [[0, 10, 1, 0]]
    planned = step(repo, {"CHANGELOG.md": "notes\n"}, base)
    assert planned.full is not None and "starts after its end" in planned.full
    assert set(planned.tests) == set(TESTS) and set(planned.fixtures) == {"fx"}


def test_a_base_with_regions_escaping_their_function_measures_fully(repo: Path) -> None:
    base = base_of(repo)
    tree = RS.read_tree(repo)
    owner = tree.functions["src/lib.rs::Model::new"]
    other = tree.functions["src/lib.rs::render"]
    escaped = other.file.tokens[other.indices[0]].start - owner.file.tokens[owner.indices[0]].start
    base["functions"][owner.key]["regions"] = [[0, escaped, 0, escaped + 1]]
    planned = step(repo, {"CHANGELOG.md": "notes\n"}, base)
    assert planned.full is not None and "outside its function" in planned.full
    assert set(planned.tests) == set(TESTS) and set(planned.fixtures) == {"fx"}


RENAMED = "src/lib.rs::Model::build"


def _renamed(root: Path, *also: tuple[str, str]) -> dict[str, str]:
    """`Model::new` renamed `Model::build` at its definition and its one caller, plus `also`'s edits."""
    text = (root / "src/lib.rs").read_text(encoding="utf-8")
    for old, new in (("pub fn new(", "pub fn build("), ("Model::new(n)", "Model::build(n)"), *also):
        assert old in text, old
        text = text.replace(old, new, 1)
    return {"src/lib.rs": text}


def test_a_rename_with_its_callers_carries_its_evidence_and_re_runs_nothing(repo: Path) -> None:
    """#1026: a body-unchanged rename moved the definition AND every caller's digest, re-running everything."""
    base = base_of(repo)
    plan = step(repo, _renamed(repo), base)
    assert (plan.full, set(plan.tests), set(plan.fixtures)) == (None, set(), set()), plan.reasons
    assert plan.changed == (), "the caller `render`, whose only token change is the renamed name, is unchanged"
    assert dict(plan.renamed) == {RENAMED: "src/lib.rs::Model::new"}

    carried = RS.rekey(base, RS.read_tree(repo), plan.renamed)
    stored = base["functions"]["src/lib.rs::Model::new"]
    assert "src/lib.rs::Model::new" not in carried["functions"]
    record = carried["functions"][RENAMED]
    assert (record["digest"], record["regions"]) == (stored["digest"], stored["regions"])
    assert carried["tests"]["alpha_matches_fern_output"]["regions"] == {"src/lib.rs::render": [0], RENAMED: [0]}


def test_a_function_moved_to_another_file_carries_its_evidence(repo: Path) -> None:
    lib = (repo / "src/lib.rs").read_text(encoding="utf-8")
    step(
        repo,
        {
            "src/lib.rs": lib.replace("use std::fmt;", "use std::fmt;\n\nmod extra;"),
            "src/extra.rs": "pub const ONE: u8 = 1;\n",
        },
    )
    base = base_of(repo)
    moved = "pub fn untouched(x: u8) -> u8 {\n    if x > 1 { x * 2 } else { x }\n}\n"
    edits = {
        "src/lib.rs": (repo / "src/lib.rs").read_text(encoding="utf-8").replace(moved, ""),
        "src/extra.rs": "pub const ONE: u8 = 1;\n" + moved,
    }
    plan = step(repo, edits, base)
    assert (plan.full, set(plan.tests), plan.changed) == (None, set(), ()), plan.reasons
    assert dict(plan.renamed) == {"src/extra.rs::untouched": "src/lib.rs::untouched"}
    record = RS.rekey(base, RS.read_tree(repo), plan.renamed)["functions"]["src/extra.rs::untouched"]
    assert record["file"] == "src/extra.rs" and record["digest"] == base["functions"]["src/lib.rs::untouched"]["digest"]


@pytest.mark.parametrize(
    ("edit_", "changed"),
    [
        (("name.to_string()", "name.to_owned()"), {"src/lib.rs::Model::new", RENAMED, "src/lib.rs::render"}),
        (('shown.join(",")', 'shown.join(";")'), {"src/lib.rs::render"}),
    ],
    ids=["the renamed function's body", "a caller beyond the renamed name"],
)
def test_a_rename_that_also_changes_content_is_still_stale(repo: Path, edit_: tuple[str, str], changed: set) -> None:
    plan = step(repo, _renamed(repo, edit_))
    assert plan.full is None
    assert set(plan.changed) == changed
    assert {name.split("_", 1)[0] for name in plan.tests} == {"alpha"}


def test_a_carried_callers_region_ending_at_the_renamed_name_still_ends_just_past_it(repo: Path) -> None:
    lib = (repo / "src/lib.rs").read_text(encoding="utf-8")
    base = base_of(repo)
    placed = RS.read_tree(repo).encode("src/lib.rs", _span_of(lib, "Model::new"))
    assert placed is not None and placed[0] == "src/lib.rs::render"
    base["functions"]["src/lib.rs::render"]["regions"] = [placed[1]]
    plan = step(repo, _renamed(repo), base)
    assert (plan.full, plan.changed) == (None, ())
    tree = RS.read_tree(repo)
    region = RS.rekey(base, tree, plan.renamed)["functions"]["src/lib.rs::render"]["regions"][0]
    _file, decoded = tree.decode("src/lib.rs::render", region)
    assert _text((repo / "src/lib.rs").read_text(encoding="utf-8"), decoded) == "Model::build"


def test_an_ambiguous_rename_carries_nothing(repo: Path) -> None:
    """Two bodies equal but for their names: each renamed one matches both, so neither is carried."""
    twin = "pub fn untouched_too(x: u8) -> u8 {\n    if x > 1 { x * 2 } else { x }\n}\n"
    step(repo, {"src/lib.rs": (repo / "src/lib.rs").read_text(encoding="utf-8") + twin})
    base = base_of(repo)
    text = (repo / "src/lib.rs").read_text(encoding="utf-8")
    renamed = text.replace("pub fn untouched(", "pub fn kept(").replace("pub fn untouched_too(", "pub fn kept_too(")
    plan = step(repo, {"src/lib.rs": renamed}, base)
    assert dict(plan.renamed) == {}
    assert "src/lib.rs::untouched" in plan.changed
    assert {name.split("_", 1)[0] for name in plan.tests} == {"beta"}


# The saved base the registration-change cases refresh: the population the
# November 2026 refresh carried, 319 golden tests (300 corpora and 19 feature
# targets, registered as the e2e suite registers them) and 54 hand-written
# fixtures. Each case records what the store's real selection chose into
# `.telemetry/reach-carry.json`, which `reach-carry-budget.py` reports as the
# `unchanged-comparison-reruns` budget (tools/surface-census/budgets.yaml).
SAVED_CORPORA, SAVED_FEATURES, SAVED_FIXTURES = 300, 19, 54
TELEMETRY = HERE / ".telemetry" / "reach-carry.json"
GR = _load("golden_reach", "golden-reach.py")


def _corpus_const(index: int) -> str:
    return f'const C{index:03d}: Corpus = Corpus {{\n    api: "corpus-{index:03d}",\n    unmatched: &[],\n}};\n'


def _corpus_test(index: int) -> str:
    return f"#[test]\nfn corpus_{index:03d}_matches_fern_output() {{\n    assert_corpus_matches(&C{index:03d});\n}}\n"


FULL_SCHEMA = "crates/crozier-e2e/tests/e2e/full_schema.rs"


def _twin_macro() -> str:
    """The real suite's `sdk_env_full_schema!` definition, as `e2e/full_schema.rs` writes it."""
    source = (REPO / FULL_SCHEMA).read_text(encoding="utf-8")
    start = source.index("macro_rules! sdk_env_full_schema {")
    return source[start : source.index("\n}\n", start) + 3]


def _saved_suite(corpora: list[int]) -> str:
    """An e2e suite registering `corpora` and the feature targets, its lists reached by every golden test.

    It closes as the real one does: an unrelated journey, and the `sdk_env_full_schema!` list
    naming that journey beside every golden test.
    """
    features = "".join(
        f'    Corpus {{\n        api: "feature-{n:02d}",\n        unmatched: &[],\n    }},\n'
        for n in range(SAVED_FEATURES)
    )
    goldens = "".join(f'    feature_{n:02d}_matches_fern_output => "feature-{n:02d}",\n' for n in range(SAVED_FEATURES))
    return (
        "use std::path::Path;\n\n"
        "struct Corpus {\n    api: &'static str,\n    unmatched: &'static [&'static str],\n}\n\n"
        + "".join(_corpus_const(n) for n in corpora)
        + "\nconst CORPORA: &[&Corpus] = &[\n"
        + "".join(f"    &C{n:03d},\n" for n in corpora)
        + "];\n\nconst FEATURE_TARGETS: &[Corpus] = &[\n"
        + features
        + "];\n\n"
        'fn fixture_dir(api: &str) -> std::path::PathBuf {\n    Path::new("tests/fixtures").join(api)\n}\n\n'
        "fn registered() -> usize {\n    CORPORA.len() + FEATURE_TARGETS.len()\n}\n\n"
        "fn assert_corpus_matches(c: &Corpus) {\n    assert!(registered() > 0);\n"
        "    assert!(fixture_dir(c.api).exists());\n}\n\n"
        "fn assert_feature_target_matches(api: &str) {\n"
        "    let target = FEATURE_TARGETS.iter().find(|t| t.api == api).unwrap();\n"
        "    assert_corpus_matches(target);\n}\n\n"
        "macro_rules! feature_target_goldens {\n    ($($test:ident => $api:literal),* $(,)?) => {\n"
        "        $(\n            #[test]\n            fn $test() {\n                assert_feature_target_matches($api);\n"
        "            }\n        )*\n    };\n}\n\nfeature_target_goldens! {\n"
        + goldens
        + "}\n\n"
        + "".join(_corpus_test(n) for n in corpora)
        + "\n#[test]\nfn a_journey_of_its_own() {\n    assert_eq!(1 + 1, 2);\n}\n\n"
        + 'sdk_env_full_schema!("e2e.rs";\n    a_journey_of_its_own [\n'
        + '        "GET /probe": "is not valid",\n    ],\n    ;\n    "a registered golden\'s replay":\n'
        + "".join(f"    corpus_{n:03d}_matches_fern_output,\n" for n in corpora)
        + "".join(f"    feature_{n:02d}_matches_fern_output,\n" for n in range(SAVED_FEATURES))
        + ");\n"
    )


def _corpus_files(index: int) -> dict[str, str]:
    return {
        f"tests/fixtures/corpus-{index:03d}/expected/client.py": f"class Client{index}: ...\n",
        f"tests/fixtures/corpus-sources/corpus-{index:03d}/openapi.yaml": f"openapi: 3.0.0\n# {index}\n",
    }


def _sources_tsv(corpora: list[int]) -> str:
    rows = "".join(
        f"corpus-{n:03d}\ttests/fixtures/corpus-sources/corpus-{n:03d}/openapi.yaml\thttps://example.test/{n}\t{n:04x}\n"
        for n in corpora
    )
    return "# corpus_name\tpath\tsource_url\tsha256\n" + rows


SAVED_LIB_KEYS = ("src/lib.rs::render", "src/lib.rs::Model::new", "src/lib.rs::untouched", "src/lib.rs::outer")


@pytest.fixture(scope="module")
def saved_base(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    """A committed tree registering the saved population, and the base store measured at it."""
    root = tmp_path_factory.mktemp("saved") / "repo"
    corpora = list(range(SAVED_CORPORA))
    files = {
        ".gitattributes": GITATTRIBUTES,
        "src/lib.rs": LIB,
        "Cargo.toml": CARGO,
        "Cargo.lock": LOCK,
        "crates/crozier-e2e/tests/e2e.rs": _saved_suite(corpora),
        FULL_SCHEMA: _twin_macro(),
        "tests/fixtures/corpus-sources.tsv": _sources_tsv(corpora),
    }
    for n in corpora:
        files |= _corpus_files(n)
    for n in range(SAVED_FEATURES):
        files[f"tests/fixtures/feature-{n:02d}/expected/client.py"] = f"class Feature{n}: ...\n"
    for n in range(SAVED_FIXTURES):
        files[f"docs/openapi-surface/handwritten/fx-{n:02d}/openapi.yml"] = f"openapi: 3.0.0\n# {n}\n"
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8", newline="\n")
    git(root.parent, "init", "-q", "-b", "main", str(root))
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "saved base")
    population = GR.golden_population(root)
    assert len(population) == SAVED_CORPORA + SAVED_FEATURES, "the saved suite registers every golden test"
    tests = {name: [SAVED_LIB_KEYS[i % len(SAVED_LIB_KEYS)]] for i, name in enumerate(sorted(population))}
    fixtures = {f"fx-{n:02d}": ["src/lib.rs::<Model as Display>::fmt"] for n in range(SAVED_FIXTURES)}
    return root, _store(RS.read_tree(root), git(root, "rev-parse", "HEAD"), tests, fixtures)


@pytest.fixture(scope="module")
def carry_telemetry() -> Any:
    """What each registration-change case selected, written once the module's cases have run."""
    scenarios: dict[str, dict] = {}
    yield scenarios
    TELEMETRY.parent.mkdir(parents=True, exist_ok=True)
    temporary = TELEMETRY.with_name(f".{TELEMETRY.name}.{os.getpid()}.tmp")
    temporary.write_text(json.dumps({"schema": 1, "scenarios": scenarios}, indent=2, sort_keys=True) + "\n")
    os.replace(temporary, TELEMETRY)


def _refresh(saved: tuple[Path, dict], tmp_path: Path, change: Any) -> tuple[Plan, dict, dict, dict]:
    """Clone the saved base, commit `change(root)` over it and plan the refresh as `measure_step` does.

    Returns the plan, the entries the step carries, and the HEAD population and fixtures.
    """
    origin, base = saved
    root = tmp_path / "refresh"
    git(tmp_path, "clone", "-q", str(origin), str(root))
    change(root)
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "refresh")
    population = GR.golden_population(root)
    fixtures = {path.name for path in (root / "docs/openapi-surface/handwritten").iterdir()}
    plan = RS.plan(root, base, RS.read_tree(root), population, fixtures, GR.golden_constants(root), VERSIONS)
    carried = {
        "tests": RS.carried_entries(base["tests"], population, plan.tests),
        "fixtures": RS.carried_entries(base["fixtures"], fixtures, plan.fixtures),
    }
    return plan, carried, population, dict.fromkeys(fixtures)


def _record(scenarios: dict, name: str, base: dict, plan: Plan, added=(), modified=(), removed=()) -> None:
    selected = sorted(plan.tests) + sorted(f"fixture {name}" for name in plan.fixtures)
    affected = set(added) | set(modified) | set(removed)
    scenarios[name] = {
        "saved": {"tests": len(base["tests"]), "fixtures": len(base["fixtures"])},
        "selected": selected,
        "unchanged": sorted(set(selected) - affected),
        "added": sorted(added),
        "modified": sorted(modified),
        "removed": sorted(removed),
        "full": plan.full,
    }


def _rewrite(root: Path, path: str, old: str, new: str) -> None:
    text = (root / path).read_text(encoding="utf-8")
    assert old in text, old
    (root / path).write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")


def test_appending_registrations_measures_only_the_added_comparisons(
    saved_base: tuple[Path, dict], carry_telemetry: dict, tmp_path: Path
) -> None:
    added = [SAVED_CORPORA, SAVED_CORPORA + 1]

    def append(root: Path) -> None:
        corpora = list(range(SAVED_CORPORA)) + added
        (root / "crates/crozier-e2e/tests/e2e.rs").write_text(_saved_suite(corpora), encoding="utf-8", newline="\n")
        (root / "tests/fixtures/corpus-sources.tsv").write_text(_sources_tsv(corpora), encoding="utf-8", newline="\n")
        for n in added:
            for path, text in _corpus_files(n).items():
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text(text, encoding="utf-8", newline="\n")

    plan, carried, population, _fixtures = _refresh(saved_base, tmp_path, append)
    names = {f"corpus_{n:03d}_matches_fern_output" for n in added}
    _record(carry_telemetry, "append", saved_base[1], plan, added=names)
    assert plan.full is None, plan.full
    assert (set(plan.tests), set(plan.fixtures)) == (names, set())
    assert set(carried["tests"]) == set(population) - names and len(carried["fixtures"]) == SAVED_FIXTURES


def test_modifying_a_registration_re_measures_only_the_comparison_it_names(
    saved_base: tuple[Path, dict], carry_telemetry: dict, tmp_path: Path
) -> None:
    def modify(root: Path) -> None:
        _rewrite(
            root,
            "crates/crozier-e2e/tests/e2e.rs",
            '        api: "feature-07",\n        unmatched: &[],',
            '        api: "feature-07",\n        unmatched: &["README.md"],',
        )

    plan, carried, population, _fixtures = _refresh(saved_base, tmp_path, modify)
    _record(carry_telemetry, "modify", saved_base[1], plan, modified={"feature_07_matches_fern_output"})
    assert plan.full is None, plan.full
    assert (set(plan.tests), set(plan.fixtures)) == ({"feature_07_matches_fern_output"}, set())
    assert set(carried["tests"]) == set(population) - {"feature_07_matches_fern_output"}


def test_removing_a_registration_drops_its_evidence_and_re_measures_nothing(
    saved_base: tuple[Path, dict], carry_telemetry: dict, tmp_path: Path
) -> None:
    gone = 150

    def remove(root: Path) -> None:
        corpora = [n for n in range(SAVED_CORPORA) if n != gone]
        (root / "crates/crozier-e2e/tests/e2e.rs").write_text(_saved_suite(corpora), encoding="utf-8", newline="\n")
        (root / "tests/fixtures/corpus-sources.tsv").write_text(_sources_tsv(corpora), encoding="utf-8", newline="\n")
        for path in _corpus_files(gone):
            (root / path).unlink()

    plan, carried, population, _fixtures = _refresh(saved_base, tmp_path, remove)
    name = f"corpus_{gone:03d}_matches_fern_output"
    _record(carry_telemetry, "remove", saved_base[1], plan, removed={name})
    assert plan.full is None, plan.full
    assert (set(plan.tests), set(plan.fixtures)) == (set(), set())
    assert name in saved_base[1]["tests"] and name not in population
    assert set(carried["tests"]) == set(saved_base[1]["tests"]) - {name}, "the removed entry's evidence is dropped"
    assert len(carried["fixtures"]) == SAVED_FIXTURES


TWIN_ENTRY = '        "GET /probe": "is not valid",\n'


def test_modifying_a_full_schema_twin_re_measures_nothing(
    saved_base: tuple[Path, dict], carry_telemetry: dict, tmp_path: Path
) -> None:
    """The edit of 5aedc52103: the list names every golden test, and its macro defines none of them."""

    def modify(root: Path) -> None:
        _rewrite(root, "crates/crozier-e2e/tests/e2e.rs", TWIN_ENTRY, TWIN_ENTRY.replace("is not", "is no longer"))

    plan, carried, population, _fixtures = _refresh(saved_base, tmp_path, modify)
    _record(carry_telemetry, "sdk-env-entry", saved_base[1], plan, modified={"a_journey_of_its_own"})
    assert plan.full is None, plan.full
    assert (set(plan.tests), set(plan.fixtures)) == (set(), set())
    assert set(carried["tests"]) == set(population) and len(carried["fixtures"]) == SAVED_FIXTURES


# Definitions through which the list could reach a golden test: each keeps its edits a full re-measure.
REACHING_MACROS = [
    (
        "a trait impl beside the twins",
        "#[test]\n        fn every_journey",
        "impl Drop for crate::Corpus {}\n\n        ",
    ),
    ("an impl inside a twin's body", "crate::full_schema::run_validated(", "impl Drop for crate::Corpus {}\n"),
    ("a helper at the crate's root", "#[test]\n        fn every_journey", "fn fixture_dir() {}\n\n        "),
    ("an unread macro call", "crate::full_schema::run_validated(", "write_items!();\n"),
]


@pytest.mark.parametrize(("case", "before", "added"), REACHING_MACROS, ids=[c[0] for c in REACHING_MACROS])
def test_a_twin_macro_that_could_reach_a_golden_test_re_measures_every_comparison(
    saved_base: tuple[Path, dict], tmp_path: Path, case: str, before: str, added: str
) -> None:
    def change(root: Path) -> None:
        _rewrite(root, FULL_SCHEMA, before, added + before)
        _rewrite(root, "crates/crozier-e2e/tests/e2e.rs", TWIN_ENTRY, "")

    plan, _carried, population, _fixtures = _refresh(saved_base, tmp_path, change)
    assert plan.full is not None and "sdk_env_full_schema" in plan.full, (case, plan.full)
    assert set(plan.tests) == set(population), case


def test_a_twin_macro_capturing_whole_items_re_measures_every_comparison(
    saved_base: tuple[Path, dict], tmp_path: Path
) -> None:
    def change(root: Path) -> None:
        _rewrite(root, FULL_SCHEMA, "$message:literal", "$message:item")

    plan, _carried, population, _fixtures = _refresh(saved_base, tmp_path, change)
    assert plan.full is not None and "sdk_env_full_schema" in plan.full, plan.full
    assert set(plan.tests) == set(population)


SHARED_CHANGES = [
    (
        "a helper every golden test reaches",
        lambda root: _rewrite(root, "crates/crozier-e2e/tests/e2e.rs", "join(api)", 'join(api).join(".")'),
        "the golden tests reach it",
    ),
    (
        "a registration list's own declaration",
        lambda root: _rewrite(
            root, "crates/crozier-e2e/tests/e2e.rs", "CORPORA: &[&Corpus]", "CORPORA: &[&'static Corpus]"
        ),
        "`const CORPORA` changed",
    ),
    (
        "an entry naming no registration",
        lambda root: _rewrite(root, "crates/crozier-e2e/tests/e2e.rs", "    &C000,\n", "    &C000,\n    &STRAY,\n"),
        "`const CORPORA` changed",
    ),
    (
        "the code every comparison executes outside function bodies",
        lambda root: _rewrite(root, "src/lib.rs", "LIMIT: usize = 3", "LIMIT: usize = 4"),
        "outside function bodies",
    ),
]


@pytest.mark.parametrize(("case", "change", "reason"), SHARED_CHANGES, ids=[c[0] for c in SHARED_CHANGES])
def test_a_shared_input_that_changed_re_measures_every_comparison(
    saved_base: tuple[Path, dict], tmp_path: Path, case: str, change: Any, reason: str
) -> None:
    plan, carried, population, fixtures = _refresh(saved_base, tmp_path, change)
    assert plan.full is not None and reason in plan.full, (case, plan.full)
    assert set(plan.tests) == set(population) and set(plan.fixtures) == set(fixtures), case
    assert len(plan.tests) + len(plan.fixtures) == SAVED_CORPORA + SAVED_FEATURES + SAVED_FIXTURES
    assert carried == {"tests": {}, "fixtures": {}}, case


BUDGET = _load("reach_carry_budget", "reach-carry-budget.py")


def _telemetry(**scenarios: dict) -> dict:
    saved = {"tests": 319, "fixtures": 54}
    base = {
        "append": {"selected": ["a_new"], "added": ["a_new"], "modified": [], "removed": []},
        "modify": {"selected": ["b"], "added": [], "modified": ["b"], "removed": []},
        "remove": {"selected": [], "added": [], "modified": [], "removed": ["c"]},
        "sdk-env-entry": {"selected": [], "added": [], "modified": ["a_journey"], "removed": []},
    }
    for name, change in scenarios.items():
        base[name] = {**base[name], **change}
    return {"schema": 1, "scenarios": {name: {"saved": saved, **body} for name, body in base.items()}}


def test_the_budget_reports_each_unchanged_comparison_a_scenario_selected(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    telemetry, result = tmp_path / "reach-carry.json", tmp_path / "result.json"
    monkeypatch.setenv("ONEBUDGETSPEC_RESULT", str(result))
    telemetry.write_text(json.dumps(_telemetry()))
    assert BUDGET.main(["--telemetry", str(telemetry)]) == 0
    assert json.loads(result.read_text())["value"] == 0
    telemetry.write_text(
        json.dumps(_telemetry(append={"selected": ["a_new", "x", "y"]}, modify={"selected": ["b", "x"]}))
    )
    assert BUDGET.main(["--telemetry", str(telemetry)]) == 0
    reported = json.loads(result.read_text())
    detail = json.loads(reported["detail"])
    assert reported["value"] == 3
    assert detail["append"]["unchanged_selected"] == ["x", "y"] and detail["modify"]["unchanged_selected"] == ["x"]
    assert detail["remove"]["removed"] == ["c"] and detail["append"]["saved"] == {"tests": 319, "fixtures": 54}
    assert "unchanged-comparison-reruns: 3" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("telemetry", "message"),
    [
        (None, "is missing"),
        ({"schema": 1, "scenarios": {"append": {}}}, "incomplete telemetry"),
        (_telemetry(modify={"saved": {"tests": 10, "fixtures": 0}}), "saved base of 319 tests"),
        (_telemetry(remove={"removed": []}), "names no added, modified or removed"),
        (_telemetry(append={"selected": "a_new"}), "no `selected` list"),
    ],
    ids=["missing", "a scenario missing", "another workload", "no change named", "malformed selection"],
)
def test_the_budget_refuses_missing_or_incomplete_telemetry_naming_its_recorder(
    tmp_path: Path, telemetry: dict | None, message: str
) -> None:
    path = tmp_path / "reach-carry.json"
    if telemetry is not None:
        path.write_text(json.dumps(telemetry))
    with pytest.raises(SystemExit, match=message) as refused:
        BUDGET.main(["--telemetry", str(path)])
    assert "surface-census:test-census" in str(refused.value)


# --- The departure catalog -------------------------------------------------

CATALOG = RS.CATALOG
ENTRY = "- id: alias-quoted-forward-names\n"
# The committed catalog's first prose line, which the edits below reword.
PROSE = "    A model or union wrapper whose field names, through other aliases, an alias\n"
CLARIFIED = "    A clarified model or union wrapper whose field names, through other aliases\n"
CATALOG_SOURCES = ("src/departures.rs", "src/parity.rs", "src/yaml.rs")
LOOKUP = ("src/departures.rs::find", "src/departures.rs::catalog", "src/parity.rs::rules_of", "src/yaml.rs::from_str")
RENDER = "src/departures.rs::render_reference"
ALPHA, BETA = "alpha_matches_fern_output", "beta_matches_fern_output"
FIXTURES = ("fx", "rendering")
# What each comparison executes: every golden looks entries up as the real ones do, and
# one golden and one fixture also render the catalog, which reads the prose itself.
EXECUTES = {
    ALPHA: LOOKUP,
    BETA: (*LOOKUP, RENDER),
    "fx": ("src/yaml.rs::from_str",),
    "rendering": ("src/yaml.rs::from_str", RENDER),
}


@pytest.fixture(scope="module")
def catalog_saved(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """A committed tree holding the real catalog and the real sources that read it, under two goldens."""
    root = tmp_path_factory.mktemp("catalog") / "repo"
    files = {name: (REPO / name).read_text(encoding="utf-8") for name in (*CATALOG_SOURCES, CATALOG)}
    files |= {
        ".gitattributes": GITATTRIBUTES,
        "Cargo.toml": CARGO,
        "Cargo.lock": LOCK,
        "crates/crozier-e2e/tests/e2e.rs": E2E.replace("assert_corpus_matches", "assert_committed_corpus_matches"),
        "tests/fixtures/alpha/expected/client.py": "class Client: ...\n",
        "tests/fixtures/beta/expected/client.py": "class Client: ...\n",
        "docs/openapi-surface/handwritten/fx/openapi.yml": "openapi: 3.0.0\n",
        "docs/openapi-surface/handwritten/rendering/openapi.yml": "openapi: 3.0.0\n",
    }
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8", newline="\n")
    git(root.parent, "init", "-q", "-b", "main", str(root))
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base")
    return root


@pytest.fixture
def catalog_repo(catalog_saved: Path, tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    git(tmp_path, "clone", "-q", str(catalog_saved), str(root))
    return root


def _catalog_step(root: Path, edits: Mapping[str, tuple[str, str]]) -> Plan:
    tree = RS.read_tree(root)
    names = {kind: {n: list(EXECUTES[n]) for n in chosen} for kind, chosen in (("t", TESTS), ("f", FIXTURES))}
    base = _store(tree, git(root, "rev-parse", "HEAD"), names["t"], names["f"])
    for path, (old, new) in edits.items():
        _rewrite(root, path, old, new)
    _commit(root)
    return RS.plan(root, base, RS.read_tree(root), TESTS, set(FIXTURES), CONSTANTS, VERSIONS)


def _commit(root: Path) -> None:
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "step")


def test_the_catalogs_prose_re_runs_only_what_can_read_it(catalog_repo: Path) -> None:
    """The edit of 70bb0cab15: an entry's description is reworded, and no comparison's lookup changes."""
    plan = _catalog_step(catalog_repo, {CATALOG: (PROSE, CLARIFIED)})
    assert plan.full is None, plan.full
    assert (set(plan.tests), set(plan.fixtures)) == ({BETA}, {"rendering"})
    assert f"it executed {RENDER}" in plan.reasons[f"test {BETA}"]


CATALOG_FULL = [
    ("an entry renamed", {CATALOG: (ENTRY, "- id: alias-quoted-forward-title\n")}, "beyond its entries' prose"),
    ("an entry's kind", {CATALOG: ("  kind: fern-defect\n", "  kind: branding\n")}, "beyond its entries' prose"),
    (
        "an entry's evidence",
        {CATALOG: ("evidence/alias-quoted-forward-names.md", "evidence/other.md")},
        "beyond its entries' prose",
    ),
    ("prose opening a merge key", {CATALOG: (PROSE, "    A `<<` key\n")}, "beyond its entries' prose"),
    ("prose emptied", {CATALOG: ("  fern: The call without the parameter.\n", "  fern:\n")}, "beyond its entries'"),
    (
        "prose YAML does not read as text",
        {CATALOG: ("  fern: The call without the parameter.\n", "  fern: 1.5\n")},
        "beyond its entries' prose",
    ),
    (
        "prose under-indented",
        {CATALOG: ("  fern: The call without the parameter.\n", '  fern: "The call\n  without"\n')},
        "beyond its entries' prose",
    ),
    (
        "the suite reading the catalog itself",
        {
            CATALOG: (PROSE, CLARIFIED),
            "crates/crozier-e2e/tests/e2e.rs": ("CORPORA.len()\n", "crozier::departures::catalog().len()\n"),
        },
        "reads it where no counter runs",
    ),
]


@pytest.mark.parametrize(("case", "edits", "reason"), CATALOG_FULL, ids=[c[0] for c in CATALOG_FULL])
def test_a_catalog_change_beyond_its_prose_re_runs_every_test(
    catalog_repo: Path, case: str, edits: dict[str, tuple[str, str]], reason: str
) -> None:
    plan = _catalog_step(catalog_repo, edits)
    assert plan.full is not None and CATALOG in plan.full and reason in plan.full, (case, plan.full)
    assert (set(plan.tests), set(plan.fixtures)) == (set(TESTS), set(FIXTURES)), case


def test_prose_re_runs_every_lookup_once_a_function_read_as_blind_to_it_has_changed(catalog_repo: Path) -> None:
    """The base was measured after `find` began to branch on an entry's prose, so its own edit is not in this step."""
    old = "catalog().iter().find(|departure| departure.id == id)"
    _rewrite(catalog_repo, "src/departures.rs", old, f"{old}.filter(|found| found.reason.len() > 9)")
    _commit(catalog_repo)
    plan = _catalog_step(catalog_repo, {CATALOG: (PROSE, CLARIFIED)})
    assert plan.full is None, plan.full
    assert (set(plan.tests), set(plan.fixtures)) == ({ALPHA, BETA}, {"rendering"}), "fx never looked an entry up"


def test_the_functions_read_as_blind_to_the_catalogs_prose_are_the_ones_crozier_has() -> None:
    functions = RS.read_tree(REPO).functions
    drifted = {
        key: functions[key].digest if key in functions else "gone"
        for key, digest in RS.CATALOG_PROSE_BLIND.items()
        if key not in functions or functions[key].digest != digest
    }
    assert not drifted, (
        "these functions run over assets/departures.yml and changed since they were read to execute the same regions "
        "whatever its entries' prose says; re-read each, then restate its digest in reach_store.py's "
        f"CATALOG_PROSE_BLIND (until then every prose edit re-measures every golden test): {drifted}"
    )


def test_the_committed_catalog_is_written_in_the_shape_a_prose_edit_is_attributed_in() -> None:
    outline = RS._catalog_outline((REPO / CATALOG).read_bytes())
    assert outline is not None and len(outline) % 3 == 0 and len(outline) > 300


# --- A step's records equal a full re-measure's ------------------------------


class Machine:
    """What each comparison executes at a tree, standing in for the instrumented binaries alone.

    Every function carries two counter regions. A comparison executes the first region of
    each of its functions, and the second of those `second(root, name)` returns, which is
    how the edit under test reaches it. Everything else `measure_step` runs is real: the
    population, the planner, the carry, the region encoding and the assembled store.
    """

    def __init__(self, monkeypatch: pytest.MonkeyPatch, executes: Mapping[str, tuple[str, ...]], second: Any) -> None:
        self.executes, self.second, self.ran = executes, second, []
        handwritten = GR._load_handwritten_module()
        monkeypatch.setattr(GR, "_load_handwritten_module", lambda: handwritten)
        monkeypatch.setattr(GR, "instrumented_build", lambda root: (root / "e2e", root / "crozier"))
        monkeypatch.setattr(GR, "_llvm_tool", lambda name: name)
        monkeypatch.setattr(GR, "universe_regions", lambda _e2e, _bin, root, *_tools: self._regions(root, None))
        monkeypatch.setattr(GR, "_listed_golden_tests", lambda _e2e, root: sorted(GR.golden_population(root)))
        monkeypatch.setattr(GR, "run_golden_test", self._run)
        monkeypatch.setattr(
            GR, "_export_regions", lambda profiles, *rest: ({}, self._regions(rest[-1], profiles[0].read_text()))
        )
        monkeypatch.setattr(RS, "toolchain", lambda _root: VERSIONS)
        monkeypatch.setattr(
            handwritten, "measured_fixtures", lambda _root, base: {path.name: () for path in sorted(base.iterdir())}
        )
        monkeypatch.setattr(
            handwritten, "scoped_run", lambda spec, *rest: ({}, self._regions(rest[-2], self._ran(spec.parent.name)))
        )

    def _ran(self, name: str) -> str:
        self.ran.append(name)
        return name

    def _run(self, _e2e: object, test: str, _root: Path, env: Mapping[str, str]) -> subprocess.CompletedProcess[str]:
        Path(env["LLVM_PROFILE_FILE"].replace("%p-%m", "run")).write_text(self._ran(test))
        return subprocess.CompletedProcess([test], 0, "", "")

    def _regions(self, root: Path, name: str | None) -> dict[str, list[list[int]]]:
        """Absolute llvm-cov regions: every function's two, or those `name` executes."""
        tree = RS.read_tree(root)
        wanted = {key: (0, 1) for key in tree.functions if not key.endswith(f"::{RS.ITEMS}")}
        if name is not None:
            second = self.second(root, name)
            wanted = {key: (0, 1) if key in second else (0,) for key in self.executes[name]}
        out: dict[str, list[list[int]]] = {}
        for key, regions in wanted.items():
            for k in regions:
                file, place = tree.decode(key, [k, 0, k, 1])
                out.setdefault(file, []).append(list(place))
        return out


def _records(store: dict) -> dict:
    """A store without its provenance: the commits and the time it was measured at."""
    entries = {
        kind: {name: {k: v for k, v in entry.items() if k != "commit"} for name, entry in store[kind].items()}
        for kind in ("tests", "fixtures")
    }
    return {**entries, **{key: store[key] for key in ("schema", "rustc", "llvm", "functions")}}


def _assert_a_step_equals_a_full_re_measure(
    root: Path, monkeypatch: pytest.MonkeyPatch, machine: Machine, change: Any, affected: set[str]
) -> None:
    """Step over `change` from a measured base: it runs `affected` alone, and its records are a full re-measure's.

    Then carry each affected comparison in turn, as a planner missing it would: the records must differ.
    """
    base = GR.measure_step(root, base=None, full_reason="the base").store
    change(root)
    _commit(root)
    full = GR.measure_step(root, base=None, full_reason="everything").store
    machine.ran.clear()
    step = GR.measure_step(root, base=base)
    assert step.full is None, step.full
    assert set(machine.ran) == affected == set(step.tests_run) | set(step.fixtures_run)
    assert step.tests_carried, "the case proves nothing if every comparison ran"
    assert _records(step.store) == _records(full)
    planned = RS.plan
    for missed in sorted(affected):

        def blind(*args: Any, _missed: str = missed, **kwargs: Any) -> Plan:
            plan = planned(*args, **kwargs)
            return plan._replace(tests=plan.tests - {_missed}, fixtures=plan.fixtures - {_missed})

        with monkeypatch.context() as patched:
            patched.setattr(RS, "plan", blind)
            stale = GR.measure_step(root, base=base)
        assert missed in {*stale.tests_carried, *stale.fixtures_carried}
        assert _records(stale.store) != _records(full), f"carrying {missed} went unnoticed"


def test_a_full_schema_list_edit_leaves_the_records_a_full_re_measure_writes(
    saved_base: tuple[Path, dict], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The list's edit beside edits that do reach comparisons: one corpus literal and one shared function."""
    root = tmp_path / "refresh"
    git(tmp_path, "clone", "-q", str(saved_base[0]), str(root))
    git(root, "rm", "-rq", *(f"docs/openapi-surface/handwritten/fx-{n:02d}" for n in range(2, SAVED_FIXTURES)))
    corpora = list(range(6))
    (root / "crates/crozier-e2e/tests/e2e.rs").write_text(_saved_suite(corpora), encoding="utf-8", newline="\n")
    _commit(root)
    render, untouched = "src/lib.rs::render", "src/lib.rs::untouched"
    executes: dict[str, tuple[str, ...]] = dict.fromkeys(GR.golden_population(root), (render,))
    executes |= {"corpus_003_matches_fern_output": (render, untouched), "fx-00": (render,), "fx-01": (untouched,)}

    def second(root: Path, name: str) -> set[str]:
        suite = (root / "crates/crozier-e2e/tests/e2e.rs").read_text(encoding="utf-8")
        literal = 'api: "corpus-002",\n    unmatched: &["README.md"]'
        library = (root / "src/lib.rs").read_text(encoding="utf-8")
        return ({render} if name.startswith("corpus_002_") and literal in suite else set()) | (
            {untouched} if "x * 3" in library else set()
        )

    def change(root: Path) -> None:
        suite = "crates/crozier-e2e/tests/e2e.rs"
        _rewrite(root, suite, TWIN_ENTRY, "")
        _rewrite(root, suite, '"corpus-002",\n    unmatched: &[]', '"corpus-002",\n    unmatched: &["README.md"]')
        _rewrite(root, "src/lib.rs", "x * 2", "x * 3")

    machine = Machine(monkeypatch, executes, second)
    affected = {"corpus_002_matches_fern_output", "corpus_003_matches_fern_output", "fx-01"}
    _assert_a_step_equals_a_full_re_measure(root, monkeypatch, machine, change, affected)


def test_a_catalog_prose_edit_leaves_the_records_a_full_re_measure_writes(
    catalog_repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def second(root: Path, _name: str) -> set[str]:
        return {RENDER} if CLARIFIED in (root / CATALOG).read_text(encoding="utf-8") else set()

    machine = Machine(monkeypatch, EXECUTES, second)
    _assert_a_step_equals_a_full_re_measure(
        catalog_repo,
        monkeypatch,
        machine,
        lambda root: _rewrite(root, CATALOG, PROSE, CLARIFIED),
        {BETA, "rendering"},
    )


# --- The default job count and the full rebuild's record -----------------------

REPIN = _load("census_repin_under_test", "census-repin.py")
REBUILD = _load("full_rebuild_budget", "full-rebuild-budget.py")


@pytest.mark.parametrize("ci", [None, "true"], ids=["outside CI", "in CI"])
def test_every_measuring_command_runs_four_jobs_by_default(ci: str | None, monkeypatch: pytest.MonkeyPatch) -> None:
    if ci is None:
        monkeypatch.delenv("CI", raising=False)
    else:
        monkeypatch.setenv("CI", ci)
    jobs: list[int] = []
    for name in ("measure", "package_base"):
        monkeypatch.setattr(GR, name, lambda args: jobs.append(args.jobs) or 0)
    monkeypatch.setattr(REPIN, "repin", lambda args, _say: jobs.append(args.jobs) or 0)
    assert GR.main(["measure"]) == GR.main(["base", "--package", "."]) == REPIN.main([]) == 0
    assert jobs == [4, 4, 4]
    assert GR.main(["measure", "--jobs", "2"]) == 0 and jobs[-1] == 2


def _rebuild(**change: object) -> dict:
    return {
        "schema": 1,
        "commit": "a" * 40,
        "measured_at": "2026-12-19T20:00:00Z",
        "reason": "no base",
        "jobs": 4,
        "cpus": 20,
        "golden_tests": 436,
        "fixtures": 43,
        "seconds": 3000.0,
        "lock_wait_seconds_excluded": 600.0,
        "phases": {"build": 300.0, "golden_tests": 2400.0, "fixtures": 120.0, "derivation": 150.0, "other": 30.0},
        "slowest_golden_tests": [{"test": "alpha_matches_fern_output", "seconds": 600.0}],
        **change,
    }


def test_the_rebuild_budget_reports_the_records_own_minutes_without_the_lock_wait(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    record, result = tmp_path / "full-rebuild-timing.json", tmp_path / "result.json"
    monkeypatch.setenv("ONEBUDGETSPEC_RESULT", str(result))
    record.write_text(json.dumps(_rebuild()))
    assert REBUILD.main(["--record", str(record)]) == 0
    reported = json.loads(result.read_text())
    detail = json.loads(reported["detail"])
    assert reported["value"] == 50.0 and "full-reach-rebuild-minutes: 50.0" in capsys.readouterr().out
    assert detail["phases_minutes"]["golden_tests"] == 40.0 and detail["jobs"] == 4
    assert detail["lock_wait_seconds_excluded"] == 600.0 and len(detail["slowest_golden_tests"]) == 1


@pytest.mark.parametrize(
    ("record", "message"),
    [
        (None, "is missing"),
        ({"schema": 2}, "not a schema-1"),
        (_rebuild(commit="HEAD"), "names no measured commit"),
        (_rebuild(jobs=0), "`jobs` is not a whole number"),
        (_rebuild(seconds=0), "not a duration above zero"),
        (_rebuild(phases={"build": 3000.0}), "`phases` are not exactly"),
        (_rebuild(seconds=9000.0), "do not add up"),
        (_rebuild(slowest_golden_tests=[]), "`slowest_golden_tests` is not a list"),
    ],
    ids=["missing", "schema", "commit", "jobs", "total", "a phase missing", "phases and total", "no slowest"],
)
def test_the_rebuild_budget_refuses_a_record_no_full_rebuild_wrote(
    tmp_path: Path, record: dict | None, message: str
) -> None:
    path = tmp_path / "full-rebuild-timing.json"
    if record is not None:
        path.write_text(json.dumps(record))
    with pytest.raises(SystemExit, match=message) as refused:
        REBUILD.main(["--record", str(path)])
    assert "just census-repin" in str(refused.value)
