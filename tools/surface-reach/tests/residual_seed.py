"""A residual-golden population, seeded into a scratch copy of the repository.

No registered golden carries an `unmatched` residual since komga and webflow-v2
reached full parity at Fern CLI 5.216.0 / fern-python-sdk 5.42.0, so
`residual-attribution.py` measures no case and its record is empty. The suites
that drive that machinery, and the census verbs that read its record, seed the
population those two goldens last formed into their scratch tree: both
registered with an `unmatched` file, and the cases that rested on webflow-v2.
"""

from __future__ import annotations

import re
from pathlib import Path

import residual_attribution_record as record_model

REGISTRY = Path("crates/crozier-e2e/tests/e2e.rs")
SCRIPT = Path("tools/surface-census/residual-attribution.py")
RESIDUAL_GOLDENS = ("komga", "webflow-v2")
# A file outside every seeded case's moved files, so each stays `byte-matched`.
UNMATCHED = "README.md"

# The cases webflow-v2 held while it was a residual golden, with their perturbations.
SEEDED_CASES = '''DISTINCT = {"type": "string", "format": "date-time"}


def _retype_true_schemas(node: Any) -> int:
    """Replace every `true` schema at a property or `items` with a typed one."""
    count = 0
    if isinstance(node, dict):
        properties = node.get("properties")
        if isinstance(properties, dict):
            for name, value in properties.items():
                if value is True:
                    properties[name] = dict(DISTINCT)
                    count += 1
        if node.get("items") is True:
            node["items"] = dict(DISTINCT)
            count += 1
        count += sum(_retype_true_schemas(value) for value in node.values())
    elif isinstance(node, list):
        count += sum(_retype_true_schemas(value) for value in node)
    return count


def _stringify_null_examples(node: Any) -> int:
    """Give every Schema Object whose selected example is null a string one instead."""
    count = 0
    if isinstance(node, dict):
        if ("type" in node or "properties" in node or "examples" in node) and CENSUS.selected_example_kind(
            node
        ) == "null":
            node.pop("example", None)
            node["examples"] = ["crozier-perturbed"]
            count += 1
        count += sum(_stringify_null_examples(value) for value in node.values())
    elif isinstance(node, list):
        count += sum(_stringify_null_examples(value) for value in node)
    return count


CASES: dict[str, tuple[str, Callable[[Any], int]]] = {
    "boolean-schema-true": ("webflow-v2", _retype_true_schemas),
    "schema-example-null": ("webflow-v2", _stringify_null_examples),
}
'''


def _scratch_copy(root: Path, relative: Path) -> Path:
    """`root / relative`, refused if it or any directory above it under `root` is a link.

    A write through a linked parent directory would land in this checkout, not
    the scratch tree.
    """
    path = root
    for part in relative.parts:
        path = path / part
        assert not path.is_symlink(), f"{relative} must be a copy in the scratch tree, but {path} is a link"
    return path


def seed_cases(root: Path) -> None:
    """Restore the residual cases in `root`'s copy of the script (a copy, never a link)."""
    script = _scratch_copy(root, SCRIPT)
    text = script.read_text(encoding="utf-8")
    empty = "CASES: dict[str, tuple[str, Callable[[Any], int]]] = {}\n"
    assert text.count(empty) == 1, "residual-attribution.py's empty CASES moved; update residual_seed.py"
    script.write_text(text.replace(empty, SEEDED_CASES), encoding="utf-8")


def register_residual(root: Path) -> None:
    """Give komga and webflow-v2 an `unmatched` file in `root`'s copy of the e2e registry."""
    registry = _scratch_copy(root, REGISTRY)
    text = registry.read_text(encoding="utf-8")
    for api in RESIDUAL_GOLDENS:
        literal = re.compile(
            r'(Corpus \{\n    api: "' + re.escape(api) + r'",\n(?:    [^\n]*\n)*?    unmatched: &)\[\]'
        )
        text, count = literal.subn(rf'\1["{UNMATCHED}"]', text, count=1)
        assert count == 1, f"{api}'s Corpus literal no longer has an empty `unmatched`; update residual_seed.py"
    registry.write_text(text, encoding="utf-8")


def seed_record(root: Path, byte_matched: tuple[str, ...] = ("src/fern/__init__.py",)) -> None:
    """Save a current boolean-schema-true attribution over `root`'s webflow-v2 golden."""
    digests = record_model.fingerprints(root, "webflow-v2")
    rows = record_model.read(root)
    rows["boolean-schema-true"] = record_model.Attribution(
        "boolean-schema-true", "webflow-v2", list(byte_matched), [], digests.golden_digest, digests.inputs_digest
    )
    record_model.write(root, rows)
