#!/usr/bin/env python3
"""Keep Fern's untouched output reusable: the host's shared certified-tree store.

A certified generation is expensive and deterministic in its inputs, so the tree
Fern wrote — before any comment stripping, overlay reduction or install — is kept
under one key every reader can compute:

    ${XDG_CACHE_HOME:-$HOME/.cache}/crozier/certified-trees/
        fern-<cli>_python-<generator>/<document sha256>/<python_enums|literals>/
            tree/            Fern's output exactly as it wrote it
            document.sha256  the digest of the document Fern read
            exit-code        `fern generate`'s exit status (always 0 here)
            fern.log         its scrubbed output (empty when the caller kept none)
            screen.json      a witness screen's record, when a screen published it

That is the layout the entries already on this host use, so an entry written
before this module stays readable. This module is its one writer and reader:
`fern-references.py`, the witness screen (`tools/witness-search/witness_screen.py`)
and the overlay generation (`fern-overlay-goldens.sh`, through
`generate-fern-fixture.sh`) publish through `publish`, and `find` answers where an
entry is.

Only a tree that describes itself as that key is published: it must be the
packaged SDK (its source package under `src/`, no module at its root), and its
`.fern/metadata.json` must record the pair and the enum mode, and no other
generator setting (a client class name, extra fields, retries), because the key
names nothing else. A caller generating with a setting the metadata does not
record — audiences, a non-default organization, the flat layout, a document whose
remote refs were served from a scratch port — does not publish at all.

Nor is a tree whose metadata records the checkout Fern ran in
(`originGitCommit`, `originGitCommitIsDirty`): the key names no checkout, so
that tree would hand one clone's commit and dirty state to every reader as a
spurious difference. Publication refuses it, saying to generate outside a
checkout, and an entry already stored with those fields is not read: `find` and
a later publication both refuse it, naming the entry. Nothing is ever removed
from the store; clearing a refused entry is its owner's decision.

Publication is atomic (the entry is assembled beside its final name and renamed
into place) and first-wins: an existing entry is kept, so two publications of
one key never need a lock between them, and this module takes none. The Fern
run that produced the tree is its caller's to serialize: every caller holds the
host's Fern generation lock (`fern_generation_lock.py`) while Fern runs.

Usage: certified_tree.py publish DOCUMENT TREE --enum-type python-enums|literals [--log FILE]
       certified_tree.py find DOCUMENT --enum-type python-enums|literals [--cli V --generator V]

Exit status: `publish` 0 when the entry is in place (printing its path), 1 when the
tree or the entry already stored is refused (the reason on stderr); `find` 0
printing the entry's path, 1 when there is none or the one stored is refused (the
reason on stderr); 2 on a usage error.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import NamedTuple

# `scripts/lib.sh`'s `valid_fern_version` (fern_references_test holds this copy to
# it); it also keeps a recorded version from naming any path but one directory.
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z]+(?:[.-][0-9A-Za-z]+)*)?")
# The one generator the store's `python-<generator>` key names.
GENERATOR = "fernapi/fern-python-sdk"
REMEDY = "regenerate with the certified pair and no setting the key does not name, then re-run"
METADATA = Path("assets/scaffolding/metadata.json")
# What Fern adds to `.fern/metadata.json` when it runs inside a git work tree.
CHECKOUT_FIELDS = ("originGitCommit", "originGitCommitIsDirty")
OUTSIDE_A_CHECKOUT = (
    "generate outside a checkout (in a scratch workspace under no git work tree, as "
    "tools/fern-goldens/fern-references.py does), then re-run"
)
RECORD_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


class EnumMode(StrEnum):
    """The enum mode as this repository's commands spell it; `directory` is the store's (Fern's) spelling."""

    PYTHON_ENUMS = "python-enums"
    LITERALS = "literals"

    @property
    def directory(self) -> str:
        return self.value.replace("-", "_")


# The one generatorConfig each mode's untouched tree records, and nothing else.
RECORDED_CONFIG = {
    EnumMode.PYTHON_ENUMS: {"pydantic_config": {"enum_type": "python_enums"}},
    EnumMode.LITERALS: {},
}


class RefusedTree(ValueError):
    """A tree that does not describe itself as the key it would be published under."""

    remedy = REMEDY


class CheckoutProvenance(RefusedTree):
    """A tree or stored entry whose metadata records the checkout Fern ran in."""

    remedy = OUTSIDE_A_CHECKOUT


@dataclass(frozen=True)
class Key:
    cli: str
    generator: str
    document_sha256: str
    mode: EnumMode

    def entry(self, root: Path) -> Path:
        return root / f"fern-{self.cli}_python-{self.generator}" / self.document_sha256 / self.mode.directory


def store_root() -> Path:
    """`${XDG_CACHE_HOME:-$HOME/.cache}/crozier/certified-trees`; a relative XDG_CACHE_HOME is ignored, as XDG asks."""
    base = os.environ.get("XDG_CACHE_HOME") or ""
    cache = Path(base) if os.path.isabs(base) else Path.home() / ".cache"
    return cache / "crozier" / "certified-trees"


def document_digest(document: Path) -> str:
    return hashlib.sha256(document.read_bytes()).hexdigest()


def tree_key(document: Path, tree: Path, mode: EnumMode) -> Key:
    """The key `tree` describes itself as, refused unless it is a complete Fern tree of `mode`."""
    path = tree / ".fern" / "metadata.json"
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise RefusedTree(f"{path} is no Fern metadata record ({error})") from None
    if not isinstance(record, dict):
        raise RefusedTree(f"{path} is no JSON object")
    if record.get("generatorName") != GENERATOR:
        raise RefusedTree(f"{path} records generator {record.get('generatorName')!r}, not {GENERATOR}")
    cli, generator = record.get("cliVersion"), record.get("generatorVersion")
    if not (
        isinstance(cli, str) and VERSION.fullmatch(cli) and isinstance(generator, str) and VERSION.fullmatch(generator)
    ):
        raise RefusedTree(f"{path} records no exact cliVersion and generatorVersion ({cli!r}, {generator!r})")
    stamped = checkout_fields(record)
    if stamped:
        raise CheckoutProvenance(
            f"{path} records {stamped}, the checkout Fern ran in, which the store's key does not name"
        )
    config = record.get("generatorConfig", {})
    if config != RECORDED_CONFIG[mode]:
        raise RefusedTree(
            f"{path} records generatorConfig {json.dumps(config, sort_keys=True)}, not {mode}'s "
            f"{json.dumps(RECORDED_CONFIG[mode])}: the store keys a tree by its pair and enum mode alone"
        )
    if not generated_files(tree):
        raise RefusedTree(f"{tree} holds no generated file beside its .fern/ record, so it is no SDK Fern wrote")
    unpackaged = layout_failure(tree)
    if unpackaged:
        raise RefusedTree(
            f"{tree} is not the packaged SDK the store's key names ({unpackaged}); a flat or partial tree "
            f"is never published under it: {REMEDY}"
        )
    return Key(cli, generator, document_digest(document), mode)


def checkout_fields(record: Mapping[str, object]) -> str:
    """The checkout fields `record` carries, as `name=value, …`; empty when it carries none."""
    return ", ".join(f"{name}={json.dumps(record[name])}" for name in CHECKOUT_FIELDS if name in record)


def stored_checkout_fields(entry: Path) -> str:
    """The checkout fields the tree stored at `entry` records; empty for none or no readable record."""
    try:
        record = json.loads((entry / "tree" / ".fern" / "metadata.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ""
    return checkout_fields(record) if isinstance(record, dict) else ""


def refuse_stored_checkout(entry: Path) -> None:
    """Refuse `entry`, naming it, when its tree records a checkout; the entry is left as it is."""
    stamped = stored_checkout_fields(entry)
    if stamped:
        raise CheckoutProvenance(
            f"the entry at {entry} records {stamped}, the checkout it was generated in, so it is not read; "
            "move that directory aside if its owner agrees"
        )


def generated_files(tree: Path) -> bool:
    """Whether `tree` holds any file outside its `.fern/` provenance record."""
    return any(path.is_file() and ".fern" not in path.relative_to(tree).parts for path in tree.rglob("*"))


def layout_failure(tree: Path) -> str | None:
    """Why `tree` is not the packaged layout every key names, or None when it is.

    The store's key names no layout, because every publisher generates the
    packaged SDK, whose source package lies under `src/`. A flat tree, whose
    modules lie at its root, is a different output and must never answer for
    the key, however many files it holds.
    """
    flat = sorted(path.name for path in tree.glob("*.py") if path.is_file())
    if flat:
        return f"Python modules at its root ({', '.join(flat[:3])}{', …' if len(flat) > 3 else ''}), the flat layout"
    source = tree / "src"
    if not source.is_dir() or not any(path.is_file() for path in source.glob("*/*.py")):
        return "no source package under src/"
    return None


def publish(
    document: Path,
    tree: Path,
    mode: EnumMode,
    log: str = "",
    records: Mapping[str, str] | None = None,
    root: Path | None = None,
) -> Path:
    """Copy `tree`, Fern's untouched output for `document`, into the store; the entry's path.

    `records` are further files the caller keeps beside the tree, by name (the
    witness screen keeps its `screen.json`). First wins: an entry already there is
    kept as it is.
    """
    records = dict(records or {})
    reserved = {"tree", "document.sha256", "exit-code", "fern.log"}
    if any(not RECORD_NAME.fullmatch(name) or name in reserved for name in records):
        raise ValueError(f"record names {sorted(records)} must be plain file names other than {sorted(reserved)}")
    entry = tree_key(document, tree, mode).entry(root or store_root())
    if entry.is_dir():
        return kept(entry)
    entry.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=f".{entry.name}.", dir=entry.parent))
    try:
        shutil.copytree(tree, stage / "tree", symlinks=True)
        (stage / "document.sha256").write_text(f"{entry.parent.name}\n", encoding="utf-8", newline="\n")
        (stage / "exit-code").write_text("0\n", encoding="utf-8", newline="\n")
        (stage / "fern.log").write_text(log, encoding="utf-8", newline="\n")
        for name, text in records.items():
            (stage / name).write_text(text, encoding="utf-8", newline="\n")
        try:
            stage.rename(entry)
        except OSError:
            # llmlint: ignore[changed_behavior_has_e2e] Only a second publisher renaming its entry into place between the check above and this rename reaches this arm, a window no test can open deterministically without a hook in the code under test; it ends in `kept`, the same check the tests drive through an entry already in place, and the `finally` below removes the stage either way.
            # Another publisher renamed its entry in first: kept only if it is whole.
            if not entry.is_dir():
                raise
            return kept(entry)
    finally:
        shutil.rmtree(stage, ignore_errors=True)
    return entry


def kept(entry: Path) -> Path:
    """An entry already in place, which first-wins publication keeps; refused unless it is whole."""
    refuse_stored_checkout(entry)
    incomplete = entry_failure(entry)
    if incomplete:
        raise RefusedTree(
            f"the entry already at {entry} is incomplete ({incomplete}); remove that directory so this "
            "generation can publish it, then re-run"
        )
    return entry


def entry_failure(entry: Path) -> str | None:
    """Why `entry` is not a whole entry of its key's layout, or None when it is.

    A whole entry holds the `document.sha256` its directory names and an integer
    `exit-code`. A refused generation is recorded too, with its status and
    whatever tree it left, if any; one that exited 0 must hold the SDK it generated.
    """
    try:
        digest = (entry / "document.sha256").read_text(encoding="utf-8").strip()
        status = (entry / "exit-code").read_text(encoding="utf-8").strip()
    except OSError as error:
        return f"its records cannot be read: {error}"
    if digest != entry.parent.name:
        return f"its document.sha256 reads {digest!r}, not the {entry.parent.name} it is filed under"
    if not re.fullmatch(r"[0-9]+", status):
        return f"its exit-code reads {status!r}, no exit status"
    if status == "0" and not ((entry / "tree").is_dir() and generated_files(entry / "tree")):
        return "it records a successful generation but holds no generated tree/"
    if status == "0" and (unpackaged := layout_failure(entry / "tree")):
        return f"its tree/ is not the packaged SDK the key names: {unpackaged}"
    return None


def find(document: Path, cli: str, generator: str, mode: EnumMode, root: Path | None = None) -> Path | None:
    """The whole published entry for `document` at the pair and mode, or None.

    Raises `CheckoutProvenance`, naming the entry, for one that records a checkout.
    """
    entry = Key(cli, generator, document_digest(document), mode).entry(root or store_root())
    if not entry.is_dir() or entry_failure(entry) is not None:
        return None
    refuse_stored_checkout(entry)
    return entry


class Pair(NamedTuple):
    """A Fern CLI version and the fern-python-sdk version it runs, as a key names them."""

    cli: str
    generator: str


def certified_pair(repo: Path) -> Pair:
    """The pair `assets/scaffolding/metadata.json` certifies."""
    path = repo / METADATA
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict):
        raise ValueError(f"{path} is no JSON object")
    cli, generator = record.get("cliVersion"), record.get("generatorVersion")
    if not (
        isinstance(cli, str) and VERSION.fullmatch(cli) and isinstance(generator, str) and VERSION.fullmatch(generator)
    ):
        raise ValueError(f"{path} records no exact cliVersion and generatorVersion")
    return Pair(cli, generator)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="certified_tree.py", description=__doc__.split("\n", 1)[0])
    commands = parser.add_subparsers(dest="command", required=True)
    publishing = commands.add_parser("publish", help="keep Fern's untouched tree for DOCUMENT in the store")
    publishing.add_argument("document", type=Path)
    publishing.add_argument("tree", type=Path)
    publishing.add_argument("--enum-type", required=True, choices=tuple(EnumMode))
    publishing.add_argument("--log", type=Path, help="Fern's scrubbed output, kept as the entry's fern.log")
    finding = commands.add_parser("find", help="print the store entry for DOCUMENT, if one is published")
    finding.add_argument("document", type=Path)
    finding.add_argument("--enum-type", required=True, choices=tuple(EnumMode))
    finding.add_argument("--cli", help="the Fern CLI version (default: the certified pair's)")
    finding.add_argument("--generator", help="the fern-python-sdk version (default: the certified pair's)")
    args = parser.parse_args(argv)
    mode = EnumMode(args.enum_type)
    try:
        if args.command == "publish":
            log = args.log.read_text(encoding="utf-8") if args.log else ""
            print(publish(args.document, args.tree, mode, log))
            return 0
        if (args.cli is None) != (args.generator is None):
            parser.error("--cli and --generator name one pair: pass both, or neither for the certified pair")
        repo = Path(__file__).resolve().parents[2]
        cli, generator = Pair(args.cli, args.generator) if args.cli is not None else certified_pair(repo)
        if not (VERSION.fullmatch(cli) and VERSION.fullmatch(generator)):
            parser.error("--cli and --generator are exact versions")
        entry = find(args.document, cli, generator, mode)
    except RefusedTree as error:
        outcome = "not published" if args.command == "publish" else "not read"
        print(f"certified-tree: {outcome}: {error}; {error.remedy}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(
            f"certified-tree: {error}; check the path named exists, or free space or fix its permissions, then re-run",
            file=sys.stderr,
        )
        return 1
    if entry is None:
        print(
            f"certified-tree: no entry for {args.document} at Fern CLI {cli} / python-sdk {generator} ({mode})",
            file=sys.stderr,
        )
        return 1
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
