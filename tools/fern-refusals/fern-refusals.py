#!/usr/bin/env python3
"""Build the refused-document population of `docs/fern-refusals/`.

The registry's population is every document crozier's committed records name as
refused, crashed on, or falsely reported successful by Fern (the certified CLI
and `fernapi/fern-python-sdk` pair `assets/scaffolding/metadata.json` declares):

* the `DROPPED` rows of `tests/fixtures/CORPUS.md` whose reason is a Fern
  failure — a reason that names Fern; rows dropped for redundancy never do —
  each located by `docs/openapi-surface/fern-refusals/dropped-sources.tsv`;
* every `docs/openapi-surface/**/screens.jsonl` record whose `fern` field is a
  `failed:` or `refused:` verdict, located by its own fields or, for a
  golden-reach witness, by its source's committed enumeration.

Deduplicated by the SHA-256 of the document's bytes.

Subcommands, in the order a refresh runs them:

``select``
    Print the population as TSV (offline).
``measure``
    Fetch each document (through ``tools/witness-search/rate_limit_guard.py``'s paced raw
    lane for a GitHub host), run Fern at the pin where no committed log holds
    its complete diagnostic list, and run crozier's release build over it,
    appending one line per document to ``measurements.jsonl``. Needs network,
    Docker, ``fern`` and ``target/release/crozier``.
``build``
    Rewrite ``documents.tsv``, ``generated.tsv``, ``unretrievable.tsv`` and
    ``classes.tsv``'s ``documents`` and ``population_strict`` columns from the
    committed inputs alone (offline).
``shapes``
    Run Fern at the pin over every class's committed ``*-probe``/``*-control``
    shape, one at a time, writing each log and ``shapes.tsv``.
``check``
    Fail when a committed table differs from what ``build`` writes, when its
    header or cross references drift from the registry contract, or when a
    committed shape's verdict at the pin is not its role's (offline).

A subcommand that runs Fern holds the host's Fern generation lock
(``tools/fern-goldens/fern_generation_lock.py``) from its first Fern run until it
exits, sharing the hold of a caller that already has it; while another Fern run
holds it, the subcommand says so and waits.

Every class a document carries is found by matching each diagnostic in its Fern
log against ``classes.tsv``'s ``diagnostic`` templates, where ``<…>`` stands for
a document-specific part. A diagnostic no template matches fails ``build``, so a
new phrase becomes a class deliberately rather than silently.
"""

from __future__ import annotations

import argparse
import contextlib
import csv
import datetime
import gzip
import hashlib
import importlib.util
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import urllib.parse
import urllib.request
from collections.abc import Iterable, Mapping
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import ModuleType
from typing import Any, Literal, NamedTuple, NoReturn, TypeAlias, TypedDict, TypeGuard, get_args

REPO = Path(__file__).resolve().parents[2]
# A `classes.tsv` class id or a `findings.tsv` finding name, as Fern's logs are classified into them.
ClassId: TypeAlias = str
# The lower-hex SHA-256 of a document's (or a reduced document's) exact bytes: its identity.
Digest: TypeAlias = str
# A parsed OpenAPI document's node, as `json` or PyYAML's safe loader builds it:
# YAML admits non-string mapping keys and plain timestamps, so both are here.
DocumentNode: TypeAlias = (
    "dict[object, DocumentNode] | list[DocumentNode] | str | int | float | bool | datetime.date | None"
)
# The tests point this at a scratch copy to show `check` failing on drift.
REGISTRY = Path(os.environ.get("CROZIER_FERN_REFUSALS_REGISTRY") or REPO / "docs" / "fern-refusals")
EVIDENCE = REPO / "docs" / "openapi-surface" / "fern-refusals"
SURFACE = REPO / "docs" / "openapi-surface"
CORPUS = REPO / "tests" / "fixtures" / "CORPUS.md"
CACHE = REPO / ".local" / "fern-refusals"

CLASSES_HEADER = (
    "class",
    "family",
    "fern_stage",
    "fern_exit",
    "diagnostic",
    "documents",
    "status",
    "crozier_diagnostic",
    "population_strict",
)
DOCUMENTS_HEADER = (
    "digest",
    "source",
    "locator",
    "revision",
    "recorded_by",
    "fern_stage",
    "fern_exit",
    "fern_log",
    "classes",
    "crozier_exit",
    "crozier_files",
    "crozier_strict_exit",
)
UNRETRIEVABLE_HEADER = ("source", "locator", "revision", "recorded_by", "digest", "reason")
GENERATED_HEADER = ("source", "locator", "revision", "recorded_by", "digest", "fern_log", "findings")
CONFIRMATIONS_HEADER = ("class", "digest", "publisher", "generate_exit", "generate_files", "generate_log")
SHAPES_HEADER = (
    "class",
    "shape",
    "role",
    "digest",
    "check_exit",
    "generate_exit",
    "generate_files",
    "classes",
    "verdict",
    "log",
)
# A `shapes.tsv` row as the table spells it, one cell per SHAPES_HEADER column
# (the functional form, since `class` is a keyword).
ShapeCells = TypedDict(
    "ShapeCells",
    {
        "class": ClassId,
        "shape": str,
        "role": str,
        "digest": Digest,
        "check_exit": str,
        "generate_exit": str,
        "generate_files": str,
        "classes": str,
        "verdict": str,
        "log": str,
    },
)
# A class's measured shape beside its probe: `<name>-probe.yml` is one Fern
# refuses with the class, `<name>-control.yml` a near miss Fern generates from.
SHAPE = re.compile(r"(?P<name>.+)-(?P<role>probe|control)\.(?:yml|yaml|json)")
# A refused document crozier's strict run refuses with a class its Fern log does
# not carry, and why that agrees with Fern: a `generate-stage` class Fern's check
# stopped it before reaching, or a check-stage class Fern reports once the
# representative document is reduced (`reduction`, JSON pointers deleted) until
# its own classes are gone (`masked`), or the other class or check-only finding
# Fern reports there instead (`reported-other`). A reduction Fern's check accepts
# shows crozier's detector `over-broad`, which crozier is narrowed to match.
# `reduce` measures each reduction into `log`; `classes` holds the classes and
# findings it names.
DISPOSITIONS_HEADER = (
    "document",
    "crozier_class",
    "disposition",
    "representative",
    "reduction",
    "reduced_digest",
    "check_exit",
    "generate_exit",
    "classes",
    "log",
)
# What a reduction's Fern run shows about crozier's class, and what needs none.
Disposition = Literal[
    "generate-stage", "masked", "over-broad", "reported-other", "unmeasured", "fern-limitation", "both-refuse"
]
DISPOSITIONS: tuple[Disposition, ...] = get_args(Disposition)
# The recorded dispositions that hold a refusal by crozier's class: not
# `over-broad`, which crozier is narrowed to match, nor `unmeasured`, a
# reduction Fern did not finish within `reduce`'s bound.
AGREEING: tuple[Disposition, ...] = ("generate-stage", "masked", "reported-other", "both-refuse")
FINDINGS_HEADER = ("finding", "kind", "check_exit", "generate_exit", "diagnostic", "probe")
DROPPED_HEADER = ("name", "corpus_line", "source", "locator", "revision", "sha256", "evidence", "reason")
# A downloaded spec Fern's generation refused and crozier generates, whose
# generation log at the certified pair is committed without a separate check.
DOWNLOADED_HEADER = ("digest", "repository", "commit", "path")
MEASUREMENT_FIELDS = (
    "key",
    "digest",
    "unretrievable",
    "check_exit",
    "check_log",
    "generate_exit",
    "generate_files",
    "generate_log",
    "crozier_exit",
    "crozier_files",
    "crozier_strict_exit",
    # What crozier's `--fern-strict` run printed: the diagnostic that names the
    # class its refusal is held to.
    "crozier_strict_log",
    # The Fern CLI and fern-python-sdk versions the Fern fields were taken at;
    # empty on a record taken before the pair was recorded.
    "fern_cli",
    "fern_python_sdk",
)
# What a measured value may be, when it is not empty (not yet taken): an exit
# is the run's status (negative when a signal ended it) or `timeout`.
# Spelled canonically, in ASCII digits, so comparing one with "0" reads it right.
_EXIT = (re.compile(r"0|-?[1-9][0-9]*|timeout"), "an exit status or `timeout`")
_COUNT = (re.compile(r"0|[1-9][0-9]*"), "a file count")
MEASUREMENT_GRAMMAR = {
    "digest": (re.compile(r"[0-9a-f]{64}"), "a SHA-256 digest"),
    "check_exit": _EXIT,
    "generate_exit": _EXIT,
    "crozier_exit": _EXIT,
    "crozier_strict_exit": _EXIT,
    "fern_exit": _EXIT,
    "generate_files": _COUNT,
    "crozier_files": _COUNT,
}


# The certified pair, read from its one declaration.
class CertifiedPair(NamedTuple):
    """The Fern CLI and fern-python-sdk versions `assets/scaffolding/metadata.json` declares."""

    cli: str
    sdk: str


def _certified_pair(path: Path) -> CertifiedPair:
    """The pair's declaration, each member an exact version."""
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise SystemExit(f"fern-refusals: cannot read {path} ({error}); restore it from git") from None
    cli = record.get("cliVersion") if isinstance(record, dict) else None
    sdk = record.get("generatorVersion") if isinstance(record, dict) else None
    if not all(isinstance(value, str) and re.fullmatch(r"\d+\.\d+\.\d+", value) for value in (cli, sdk)):
        raise SystemExit(
            f"fern-refusals: {path} must give cliVersion and generatorVersion as exact versions, not {cli!r} and {sdk!r}"
        )
    return CertifiedPair(cli=str(cli), sdk=str(sdk))


_PAIR = _certified_pair(REPO / "assets" / "scaffolding" / "metadata.json")
FERN_CLI, FERN_PYTHON_SDK = _PAIR.cli, _PAIR.sdk
# The first line of every log `measure` and `confirm` write, so the log itself
# names the pair it was taken at.
PAIR_LINE = f"fern-refusals: Fern CLI {FERN_CLI}, fernapi/fern-python-sdk {FERN_PYTHON_SDK}\n"
EMPTY = "—"
# Enumerated golden-reach sources name a document by its enumeration subject;
# searched ones by `<repository>:<path>@<commit>` in their `candidates.jsonl`.
ENUMERATED = ("jentic", "apis.guru", "vendor-portals", "github-publisher-trees")
SEARCHED = ("github-code-search", "sourcegraph")
# The enumeration columns a population entry is built from.
ENUMERATION_COLUMNS = ("walk", "document", "revision", "sha256")


def fail(message: str) -> NoReturn:
    print(f"fern-refusals: {message}", file=sys.stderr)
    raise SystemExit(1)


def rel(path: Path) -> str:
    """`path` as the repository spells it: relative, POSIX separators."""
    return path.relative_to(REPO).as_posix() if path.is_relative_to(REPO) else path.as_posix()


def require(path: Path) -> Path:
    """`path`, once it is known to exist: a committed input that is gone fails with the fix."""
    if not path.is_file():
        fail(f"{rel(path)} is missing; restore it from git")
    return path


def require_fields(
    path: Path, number: int, row: dict[str, Any], fields: tuple[str, ...], may_be_empty: tuple[str, ...] = ()
) -> None:
    """Exit naming line `number` of `path` when its record does not carry every one of
    `fields` as a string — a non-empty one unless the field is in `may_be_empty` — since
    each is read as text, joined into keys and compared."""
    missing = [field for field in fields if field not in row]
    if missing:
        fail(f"{rel(path)} line {number} lacks {', '.join(missing)}; restore it from git")
    wrong = [
        field for field in fields if not isinstance(row[field], str) or (not row[field] and field not in may_be_empty)
    ]
    if wrong:
        fail(f"{rel(path)} line {number} has {wrong[0]} {row[wrong[0]]!r}, not a non-empty string; restore it from git")


def read_jsonl(path: Path, fields: tuple[str, ...]) -> list[tuple[int, dict[str, Any]]]:
    """Each line of a committed JSONL record, numbered, as an object carrying
    `fields`: a malformed line fails naming the file and line, never a traceback."""
    rows = []
    for number, line in enumerate(require(path).read_text(encoding="utf-8").splitlines(), 1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError as error:
            fail(f"{rel(path)} line {number} is not JSON ({error.msg}); restore it from git")
        if not isinstance(row, dict):
            fail(f"{rel(path)} line {number} is not a JSON object; restore it from git")
        require_fields(path, number, row, fields)
        rows.append((number, row))
    return rows


def read_tsv(path: Path, header: tuple[str, ...]) -> list[dict[str, str]]:
    require(path)
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)
        rows = list(reader)
    if not rows or tuple(rows[0]) != header:
        fail(f"{rel(path)}: the header must be exactly {chr(9).join(header)!r}; restore it from git")
    for number, row in enumerate(rows[1:], 2):
        if len(row) != len(header):
            fail(
                f"{rel(path)} line {number}: {len(row)} column(s) where the header has {len(header)}; "
                "restore it from git"
            )
    return [dict(zip(header, row, strict=False)) for row in rows[1:]]


def tsv_text(header: tuple[str, ...], rows: Iterable[Mapping[str, object]]) -> str:
    lines = ["\t".join(header)]
    for row in rows:
        cells = [str(row[column]) for column in header]
        for cell in cells:
            if "\t" in cell or "\n" in cell:
                fail(
                    f"a cell holds a tab or newline: {cell!r}; remove it from the record or class row "
                    "it came from, then rerun `build`"
                )
        lines.append("\t".join(cells))
    return "\n".join(lines) + "\n"


def raw_url(repository: str, commit: str, path: str) -> str:
    repository = repository.removeprefix("github.com/")
    return f"https://raw.githubusercontent.com/{repository}/{commit}/{urllib.parse.quote(path)}"


def dropped_rows() -> list[tuple[int, str, str]]:
    """`(line, name, reason)` of every CORPUS.md `DROPPED` row whose reason is a Fern failure."""
    found = []
    for number, line in enumerate(require(CORPUS).read_text(encoding="utf-8").splitlines(), start=1):
        if "DROPPED" not in line or not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        status = next((cell for cell in cells if "DROPPED" in cell), "")
        if not re.search(r"\bfern\b", status, re.I):
            continue
        # `letta` at `<ref>` and `count-co` (`<where>`) name one document;
        # `pnp-agents-finder` / `pnp-qna` names two.
        head = re.split(r"\(| at ", cells[0])[0]
        for name in re.findall(r"`([^`]+)`", head):
            found.append((number, name, status))
    return found


def enumeration(source: str) -> dict[str, dict[str, str]]:
    path = SURFACE / "golden-reach-witnesses" / source / "enumeration.tsv.gz"
    with gzip.open(require(path), "rt", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)
        rows = list(reader)
        missing = [column for column in ENUMERATION_COLUMNS if column not in (reader.fieldnames or [])]
    if missing:
        fail(f"{rel(path)}: the header lacks {', '.join(missing)}; restore it from git, or re-walk the source")
    for number, row in enumerate(rows, 2):
        # A short row leaves trailing columns None and a long one files its
        # surplus under None; the columns read here must each be text.
        if None in row or any(not isinstance(row.get(column), str) for column in ENUMERATION_COLUMNS):
            fail(
                f"{rel(path)} line {number} is not one cell per column of its header; restore it from git, "
                "or re-walk the source"
            )
        if source == "vendor-portals" and "/" not in row["document"]:
            fail(
                f"{rel(path)} line {number}: vendor-portals document {row['document']!r} is not "
                "`<owner>--<repo>/<path>`; restore it from git, or re-walk the source"
            )
    seen: dict[str, int] = {}
    for row in rows:
        seen[row["document"]] = seen.get(row["document"], 0) + 1
    return {(f"{row['walk']}:{row['document']}" if seen[row["document"]] > 1 else row["document"]): row for row in rows}


def enumerated_locator(source: str, row: dict[str, str]) -> str:
    path = row["document"]
    if source == "vendor-portals":
        # A portal clone is laid out as `<owner>--<repo>/<path>`.
        path = path.split("/", 1)[1]
    return raw_url(row["walk"], row["revision"], path)


def searched_candidates(source: str) -> dict[str, dict[str, Any]]:
    # A search's candidate record is free-form JSON; only its repository, path,
    # commit and sha256 are read.
    path = SURFACE / "golden-reach-witnesses" / source / "candidates.jsonl"
    found = {}
    for _number, row in read_jsonl(path, ("repository", "path", "commit", "sha256")):
        found[f"{row['repository']}:{row['path']}@{row['commit']}"] = row
    return found


class Entry(TypedDict, total=False):
    """One selected document: how the committed records locate it and name it."""

    key: str
    digest: str
    source: str
    locator: str
    revision: str
    records: set[str]
    name: str
    reason: str
    verdict: str
    logs: list[str]


def failed(verdict: object) -> bool:
    return str(verdict).startswith(("failed", "refused"))


def population() -> list[Entry]:
    """Every selected document, merged by digest where the digest is known."""
    entries: list[Entry] = []
    corpus = rel(CORPUS)
    located = {row["name"]: row for row in read_tsv(EVIDENCE / "dropped-sources.tsv", DROPPED_HEADER)}
    for line, name, _reason in dropped_rows():
        row = located.get(name)
        if row is None:
            fail(
                f"CORPUS.md line {line} drops `{name}` for a Fern failure, but "
                f"{rel(EVIDENCE / 'dropped-sources.tsv')} does not locate it; add its row"
            )
        known = {field: "" if row[field] == EMPTY else row[field] for field in ("sha256", "locator", "revision")}
        entries.append(
            {
                "digest": known["sha256"],
                "source": row["source"],
                "locator": known["locator"],
                "revision": known["revision"],
                "records": {corpus},
                "name": name,
                "reason": "" if known["locator"] else row["evidence"],
            }
        )
    enumerations = {source: enumeration(source) for source in ENUMERATED}
    candidates = {source: searched_candidates(source) for source in SEARCHED}
    for screens in sorted(SURFACE.glob("**/screens.jsonl")):
        source = screens.parent.name
        record = rel(screens)
        for number, row in read_jsonl(screens, ("fern",)):
            if not failed(row["fern"]):
                continue
            if "candidate" not in row:
                require_fields(screens, number, row, ("source", "repository", "commit", "path"))
                fern_logs = row.get("fern_logs", [])
                if not isinstance(fern_logs, list) or not all(isinstance(log, str) and log for log in fern_logs):
                    fail(
                        f"{record} line {number} has fern_logs {fern_logs!r}, not a list of log paths; "
                        "restore it from git"
                    )
                if not isinstance(row.get("sha256", ""), str):
                    fail(
                        f"{record} line {number} has sha256 {row['sha256']!r}, not a digest string; restore it from git"
                    )
                logs = [rel(screens.parent / log) for log in fern_logs]
                entries.append(
                    {
                        "digest": row.get("sha256", ""),
                        "source": row["source"],
                        "locator": raw_url(row["repository"], row["commit"], row["path"]),
                        "revision": row["commit"],
                        "records": {record},
                        "verdict": row["fern"],
                        "logs": logs,
                    }
                )
            elif not isinstance(row["candidate"], str) or not row["candidate"]:
                fail(
                    f"{record} line {number} has candidate {row['candidate']!r}, not a candidate name; "
                    "restore it from git"
                )
            elif source not in enumerations and source not in candidates:
                fail(
                    f"{record} line {number} is a screen filed under {source!r}, which is neither an enumerated source "
                    f"({', '.join(ENUMERATED)}) nor a searched one ({', '.join(SEARCHED)}); move the ledger "
                    "under its source's directory, or register the source"
                )
            elif source in enumerations:
                hit = enumerations[source].get(row["candidate"])
                if hit is None:
                    fail(
                        f"{record}: {row['candidate']} is in no {source} enumeration row; restore "
                        f"golden-reach-witnesses/{source}/enumeration.tsv.gz from git, or re-walk the source"
                    )
                entries.append(
                    {
                        "digest": hit["sha256"],
                        "source": source,
                        "locator": enumerated_locator(source, hit),
                        "revision": hit["revision"],
                        "records": {record},
                    }
                )
            else:
                hit = candidates[source].get(row["candidate"])
                if hit is None:
                    fail(
                        f"{record}: {row['candidate']} is in no {source} candidates.jsonl row; restore "
                        f"golden-reach-witnesses/{source}/candidates.jsonl from git"
                    )
                entries.append(
                    {
                        "digest": hit["sha256"],
                        "source": source,
                        "locator": raw_url(hit["repository"], hit["commit"], hit["path"]),
                        "revision": hit["commit"],
                        "records": {record},
                    }
                )
    downloaded = EVIDENCE / "downloaded-specs.tsv"
    if downloaded.is_file():
        for number, row in enumerate(read_tsv(downloaded, DOWNLOADED_HEADER), 2):
            require_fields(downloaded, number, row, DOWNLOADED_HEADER)
            if not re.fullmatch(r"[0-9a-f]{64}", row["digest"]):
                fail(
                    f"{rel(downloaded)} line {number} has digest {row['digest']!r}, not a SHA-256 digest; "
                    "restore it from git"
                )
            entries.append(
                {
                    "digest": row["digest"],
                    "source": "downloaded-specs",
                    "locator": raw_url(row["repository"], row["commit"], row["path"]),
                    "revision": row["commit"],
                    "records": {rel(downloaded)},
                }
            )
    merged: dict[str, Entry] = {}
    for entry in entries:
        key = entry["digest"] or entry["locator"] or f"{corpus}#{entry['name']}"
        if key in merged:
            kept = merged[key]
            kept["records"] |= entry["records"]
            kept.setdefault("logs", [])
            kept["logs"] = sorted(set(kept["logs"]) | set(entry.get("logs", [])))
        else:
            merged[key] = Entry(**entry, key=key)
            merged[key]["logs"] = sorted(entry.get("logs", []))
    return sorted(merged.values(), key=lambda entry: entry["key"])


def select(_args: argparse.Namespace) -> int:
    print("key\tsource\tlocator\trevision\trecorded_by")
    for entry in population():
        print(
            "\t".join(
                [
                    entry["key"],
                    entry["source"],
                    entry["locator"] or EMPTY,
                    entry["revision"] or EMPTY,
                    ";".join(sorted(entry["records"])),
                ]
            )
        )
    return 0


def _load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def local_index(roots: list[Path]) -> dict[str, Path]:
    """Every OpenAPI-looking file under `roots`, by the SHA-256 of its bytes."""
    found: dict[str, Path] = {}
    for root in roots:
        for path in root.rglob("*"):
            if path.is_file() and path.suffix in (".json", ".yaml", ".yml"):
                found.setdefault(hashlib.sha256(path.read_bytes()).hexdigest(), path)
    return found


def suffix_of(locator: str) -> str:
    suffix = Path(urllib.parse.urlparse(locator).path).suffix.lower()
    return suffix if suffix in (".json", ".yaml", ".yml") else ".yml"


class Fetcher:
    """Bytes for a locator: a local copy by digest, else one guarded request."""

    def __init__(self, roots: list[Path]) -> None:
        self.index = local_index(roots)
        github = _load("witness_search_github", REPO / "tools" / "witness-search" / "witness-search-github.py")
        self.acquirer = github.Acquirer(CACHE / "evidence", cache=CACHE / "evidence")

    def get(self, entry: Entry) -> tuple[bytes | None, str]:
        digest = entry["digest"]
        if digest and digest in self.index:
            return self.index[digest].read_bytes(), ""
        locator = entry["locator"]
        if not locator:
            return None, entry.get("reason") or "no committed record locates the screened document"
        try:
            if urllib.parse.urlparse(locator).hostname == "raw.githubusercontent.com":
                status, data = self.acquirer.raw_github_get(locator, "fern-refusals", locator)
            else:
                with urllib.request.urlopen(
                    urllib.request.Request(locator, headers={"User-Agent": "crozier-fern-refusals"}), timeout=90
                ) as response:
                    status, data = response.status, response.read()
        except OSError as error:
            return None, f"fetch failed: {error}"
        if status != 200:
            return None, f"{locator} answered HTTP {status}"
        actual = hashlib.sha256(data).hexdigest()
        if digest and actual != digest:
            return None, f"{locator} now serves bytes hashing to {actual}, not the recorded {digest}"
        return data, ""


def fern_workspace(document: Path, workspace: Path) -> None:
    (workspace / "openapi").mkdir(parents=True)
    shutil.copyfile(document, workspace / "openapi" / "openapi.yml")
    (workspace / "fern.config.json").write_text(
        json.dumps({"organization": "fern", "version": FERN_CLI}) + "\n", encoding="utf-8"
    )
    (workspace / "generators.yml").write_text(
        "api:\n  path: openapi/openapi.yml\ngroups:\n  python-sdk:\n    generators:\n"
        f"      - name: fernapi/fern-python-sdk\n        version: {FERN_PYTHON_SDK}\n"
        "        config:\n          pydantic_config:\n            enum_type: python_enums\n"
        "        output:\n          location: local-file-system\n          path: ../generated/python\n",
        encoding="utf-8",
    )


# Node's default heap cannot hold Fern's model of the largest documents (the
# GitHub REST descriptions run out at 4 GB), so a run that would only report
# the host's memory is given room to report Fern's own diagnostics instead.
NODE_HEAP = "--max-old-space-size=16384"


# The host's Fern generation lock (`tools/fern-goldens/fern_generation_lock.py`):
# the first Fern run of a command takes it (or shares the hold the command was
# started in), and the command keeps it until it ends, so every subcommand that
# runs Fern holds it from its first `fern check` to its exit.
FERN_HOLD = contextlib.ExitStack()
_TAKING = threading.Lock()
_HOLDING: list[bool] = []


def hold_fern_lock() -> None:
    """Take the host's Fern generation lock for the rest of this command, once."""
    with _TAKING:
        if _HOLDING:
            return
        path = REPO / "tools" / "fern-goldens" / "fern_generation_lock.py"
        if not path.is_file():
            fail(f"{rel(path)} is missing; restore it from git")
        FERN_HOLD.enter_context(_load("fern_generation_lock", path).hold("fern-refusals"))
        _HOLDING.append(True)


def fern_run(command: list[str], workspace: Path, timeout: int) -> tuple[str, str]:
    if shutil.which(command[0]) is None:
        fail(
            f"`{command[0]}` is not on PATH; run `just setup-fern` (it installs the Fern CLI and needs Docker "
            "for `fern generate`)"
        )
    hold_fern_lock()
    env = dict(
        os.environ, FERN_TOKEN="preview-only-no-publish", CI="true", GITHUB_ACTIONS="true", NODE_OPTIONS=NODE_HEAP
    )
    if STOPPING.is_set():
        # Terminated: a worker thread's next stage must not start a Fern run
        # nothing would end.
        raise SystemExit(128 + signal.SIGTERM)
    # Fern runs the pinned CLI through `npx`, a tree of processes: a run that
    # outlives `timeout` is ended as a whole, not just the `fern` it started.
    with subprocess.Popen(
        command,
        cwd=workspace,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        errors="replace",
        start_new_session=os.name == "posix",
    ) as run:
        RUNNING.add(run)
        if STOPPING.is_set():
            # Started while `terminated` was ending the others.
            end_tree(run)
        try:
            stdout, stderr = run.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            end_tree(run)
            run.communicate()
            return "timeout", ""
        finally:
            RUNNING.discard(run)
    return str(run.returncode), stdout + stderr


# The Fern runs in flight. Each leads a session of its own, so a signal to the
# script's process group never reaches them: `terminated` ends them itself.
RUNNING: set[subprocess.Popen[str]] = set()
# Set once the script is terminated, so no further Fern run starts.
STOPPING = threading.Event()


def terminated(signum: int, _frame: object) -> NoReturn:
    """End every Fern run in flight, and refuse any further one, then exit as the signal asked."""
    STOPPING.set()
    for run in list(RUNNING):
        end_tree(run)
    raise SystemExit(128 + signum)


def end_tree(run: subprocess.Popen[str]) -> None:
    """Kill a run and every process it started: the session it leads on POSIX,
    its process tree on Windows, where a descendant left alive would hold the
    run's pipes open and `communicate` would never return."""
    killpg = getattr(os, "killpg", None)
    if killpg is not None:
        with contextlib.suppress(ProcessLookupError):
            killpg(run.pid, 9)
    elif os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(run.pid)], capture_output=True, check=False)
    run.kill()


def at_pair(row: dict[str, str]) -> bool:
    """Whether a measurement's Fern fields were taken at the certified pair."""
    return (row.get("fern_cli"), row.get("fern_python_sdk")) == (FERN_CLI, FERN_PYTHON_SDK)


def logged_at_pair(path: str) -> bool:
    """Whether a committed log `measure` or `confirm` wrote names the certified pair."""
    log = REPO / path
    if not path or not log.is_file():
        return False
    with log.open(encoding="utf-8", errors="replace") as handle:
        return handle.readline() == PAIR_LINE


def fern_check(document: Path, digest: str, timeout: int) -> dict[str, str]:
    """`fern check` over one document, its log kept."""
    with tempfile.TemporaryDirectory(prefix="fern-refusals-") as scratch:
        workspace = Path(scratch) / "fern"
        fern_workspace(document, workspace)
        status, output = fern_run(["fern", "check"], workspace, timeout)
    path = EVIDENCE / "logs" / f"{digest}.check.log"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PAIR_LINE + scrub(output), encoding="utf-8")
    return {"check_exit": status, "check_log": rel(path), "fern_cli": FERN_CLI, "fern_python_sdk": FERN_PYTHON_SDK}


def fern_generate(document: Path, digest: str, timeout: int) -> dict[str, str]:
    """`fern generate` over one document whatever the check said — a phrase the
    check refuses may not stop a generation — its log kept and its tree counted."""
    with tempfile.TemporaryDirectory(prefix="fern-refusals-") as scratch:
        workspace = Path(scratch) / "fern"
        fern_workspace(document, workspace)
        preview = Path(scratch) / "preview"
        status, output = fern_run(
            ["fern", "generate", "--group", "python-sdk", "--local", "--preview", "--output", str(preview), "--force"],
            workspace,
            timeout,
        )
        files = sum(1 for path in preview.rglob("*") if path.is_file()) if preview.is_dir() else 0
    path = EVIDENCE / "logs" / f"{digest}.generate.log"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PAIR_LINE + scrub(output), encoding="utf-8")
    return {"generate_exit": status, "generate_files": str(files), "generate_log": rel(path)}


def scrub(log: str) -> str:
    """Fern's output with this host's paths and scratch names made generic, less
    the lines that only repeat it: the `::error`/`::warning` annotations a CI run
    adds, and each stack frame under an error it already printed."""
    log = "".join(
        line for line in log.splitlines(keepends=True) if not line.startswith("::") and not re.match(r"\s+at ", line)
    )
    log = re.sub(r"/home/[^/\s]+/\.npm/_npx/[0-9a-f]+/", "<npx>/", log)
    log = re.sub(r"/tmp/[\w.-]+", "<tmp>", log)
    log = re.sub(r"\b\d+(\.\d+)? seconds\b", "<n> seconds", log)
    return log


# `check exit 1`, or as a screen spells it, `` `fern check` exit 1 ``.
EXIT = re.compile(r"check`? exits? (\d+)")
# How a screen's verdict names the Fern it ran: `CLI 5.67.1`, `fern-python-sdk:5.20.0`.
SCREENED_CLI = re.compile(r"\bCLI v?(\d+\.\d+\.\d+)")
SCREENED_SDK = re.compile(r"fern-python-sdk[: @]v?(\d+\.\d+\.\d+)")


def screened_at_pair(verdict: str) -> bool:
    """Whether a screen's verdict names the certified CLI, and no generator but the certified one."""
    clis = set(SCREENED_CLI.findall(verdict))
    sdks = set(SCREENED_SDK.findall(verdict))
    return clis == {FERN_CLI} and sdks <= {FERN_PYTHON_SDK}


def committed_check(entry: Entry) -> dict[str, str] | None:
    """A committed screen's `fern check` log, when its record states the exit and
    names the certified pair as the Fern it ran: a log another Fern took says
    nothing about what this one does."""
    verdict = entry.get("verdict", "")
    exits = EXIT.findall(verdict)
    log = next((path for path in entry.get("logs", []) if path.endswith("-check.log")), None)
    if log and exits and screened_at_pair(verdict):
        return {"check_exit": exits[0], "check_log": log, "fern_cli": FERN_CLI, "fern_python_sdk": FERN_PYTHON_SDK}
    return None


def upgraded(row: dict[str, str]) -> dict[str, str]:
    """A measurement in today's fields, each one present. One taken before
    generations were measured carries a single log, the check's or the
    generation's."""
    row = dict(dict.fromkeys(MEASUREMENT_FIELDS, ""), **row)
    if "fern_stage" in row:
        stage, status, log = row.pop("fern_stage"), row.pop("fern_exit"), row.pop("fern_log")
        if stage == "check":
            row.update(check_exit=status, check_log=log)
        else:
            row.update(check_exit="0", check_log="", generate_exit=status, generate_log=log)
    return {field: row[field] for field in MEASUREMENT_FIELDS}


def crozier_run(binary: Path, document: Path, timeout: int, log: Path, *flags: str) -> tuple[str, str]:
    """crozier's exit on `document`, and how many files it wrote; its stderr is
    kept in `log`, under the uncommitted cache, to read why it refused."""
    log.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="fern-refusals-crozier-") as scratch:
        output = Path(scratch) / "sdk"
        try:
            run = subprocess.run(
                [
                    str(binary),
                    "--no-config",
                    "generate",
                    "python",
                    *flags,
                    "--spec",
                    str(document),
                    "--output",
                    str(output),
                    "--package-name",
                    "fern",
                    "--project-name",
                    "default_package_name",
                ],
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            log.write_text(f"timed out after {timeout} seconds\n", encoding="utf-8")
            return "timeout", "0"
        log.write_text(run.stderr, encoding="utf-8")
        files = sum(1 for path in output.rglob("*") if path.is_file()) if output.is_dir() else 0
    return str(run.returncode), str(files)


def crozier_strict_measure(binary: Path, document: Path, digest: str, timeout: int) -> dict[str, str]:
    """crozier's `--fern-strict` verdict, its stderr committed beside Fern's logs
    with the scratch paths of the document and of the SDK it wrote made generic."""
    log = EVIDENCE / "crozier-logs" / f"{digest}.strict.log"
    status = crozier_run(binary, document, timeout, log, "--fern-strict")[0]
    text = log.read_text(encoding="utf-8").replace(str(document), "<document>")
    log.write_text(re.sub(r"\S*fern-refusals-crozier-[^/\s]+/sdk", "<output>", text), encoding="utf-8")
    return {"crozier_strict_exit": status, "crozier_strict_log": rel(log)}


# How crozier reports a refusal class: `crozier: invalid OpenAPI document <path>: <class>: <element>…`.
STRICT_REFUSAL = re.compile(r"^crozier: invalid OpenAPI document .*?: (?P<cls>[a-z][a-z0-9]*(?:-[a-z0-9]+)+): ", re.M)


class StrictRefusal(NamedTuple):
    """What crozier's `--fern-strict` run printed: the class it refused with
    (empty when none did) and its first error line (empty when it generated)."""

    cls: ClassId
    error: str


def strict_refusal(log: str) -> StrictRefusal:
    error = next((line for line in log.splitlines() if line.startswith("crozier: ")), "")
    found = STRICT_REFUSAL.match(error)
    return StrictRefusal(found["cls"] if found else "", error)


def strict_problems(
    digest: str, names: list[str], exit_status: str, log: str, disposed: list[DispositionRow] | None = None
) -> list[str]:
    """A refused record held to the diagnostic crozier printed: its strict exit
    agrees with the log, and the refusal is by one of the classes it carries, or
    by a class `dispositions.tsv` shows agrees with Fern for this document."""
    if not (REPO / log).is_file():
        return [f"{digest}: its crozier log {log} is missing; retake it with `measure --crozier-again`"]
    refusal = strict_refusal(read_log(log))
    printed, error = refusal.cls, refusal.error
    if exit_status == "timeout":
        return [
            f"{digest}: crozier --fern-strict ran past `measure`'s time bound ({log}); retake it with a longer --timeout"
        ]
    if exit_status != ("1" if error else "0"):
        return [f"{digest}: crozier_strict_exit {exit_status} disagrees with {log}; retake it with `measure`"]
    limitations = [row for row in disposed or [] if row["disposition"] == "fern-limitation"]
    if limitations and exit_status == "0":
        return limitation_evidence_problems(limitations[0])
    if printed in names:
        return []
    if any(row["crozier_class"] == printed and row["disposition"] in AGREEING for row in disposed or []):
        return []
    said = f"stops at `{error}`" if error else "generates it"
    return [
        f"{digest}: crozier --fern-strict {said} ({log}), not with a diagnostic of its classes "
        f"{', '.join(names)}; repair crozier so the class detector refuses it, then `measure --crozier-again`, "
        "or record why it agrees with Fern in docs/fern-refusals/dispositions.tsv and run `reduce`"
    ]


def read_measurements() -> dict[str, dict[str, str]]:
    path = EVIDENCE / "measurements.jsonl"
    if not path.is_file():
        return {}
    rows = read_jsonl(path, ("key",))
    for number, row in rows:
        if "fern_stage" in row:
            require_fields(path, number, row, ("fern_stage", "fern_exit", "fern_log"), may_be_empty=("fern_log",))
            if row["fern_stage"] not in ("check", "generate"):
                fail(
                    f"{rel(path)} line {number} has fern_stage {row['fern_stage']!r}, not check or generate; "
                    "restore it from git"
                )
        # Every other field `measure` writes is text; `upgraded` fills a missing one.
        present = tuple(field for field in MEASUREMENT_FIELDS if field in row)
        require_fields(path, number, row, present, may_be_empty=present)
        for field in (*present, *(("fern_exit",) if "fern_stage" in row else ())):
            grammar = MEASUREMENT_GRAMMAR.get(field)
            if grammar and row[field] and not grammar[0].fullmatch(row[field]):
                fail(
                    f"{rel(path)} line {number} has {field} {row[field]!r}, not {grammar[1]}; "
                    "restore it from git, or rerun `measure --again` to retake it"
                )
    return {row["key"]: upgraded(row) for _number, row in rows}


def ran_out_below_the_heap(log: str) -> bool:
    """Whether `log` records Node running out of memory under a heap smaller than
    `NODE_HEAP` grants — its garbage-collection trace names the heap in MB."""
    if "heap out of memory" not in log:
        return False
    sizes = [float(size) for size in re.findall(r"\((\d+(?:\.\d+)?)\) -> ", log)]
    return not sizes or max(sizes) < int(NODE_HEAP.rsplit("=", 1)[1]) * 0.9


def check_blocks(row: dict[str, str]) -> bool:
    """Whether the document's `fern check` names a refusal class. Every class's
    probe shows its phrase stopping `fern generate` too, so such a document's
    generation need not be run to know Fern refuses it."""
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    findings = read_tsv(REGISTRY / "findings.tsv", FINDINGS_HEADER)
    carried, _found, _unmatched = classify(
        diagnostics(read_log(row.get("check_log", ""))), class_patterns(classes), finding_patterns(findings)
    )
    return row.get("check_exit") not in ("", "0") and bool(carried)


def generation_refused_alone(row: dict[str, str]) -> bool:
    """Whether the record is a generation Fern refused at the certified pair with
    no separate `fern check`. A generation prints the check's diagnostics before
    it stops, so its log alone names the document's classes."""
    return (
        not row.get("check_exit")
        and at_pair(row)
        and row.get("generate_exit") not in (None, "", "0", "timeout")
        and logged_at_pair(row.get("generate_log", ""))
    )


def missing_measurements(row: dict[str, str]) -> set[str]:
    """Which of `fetch`, `check`, `generate` and `crozier-strict` a document
    still needs. Every Fern field is taken at the certified pair: a
    record another pair took, or a fetch that failed while another pair was
    certified, is taken again."""
    if row.get("unretrievable"):
        return set() if at_pair(row) else {"fetch"}
    missing = set()
    log = row.get("check_log")
    if generation_refused_alone(row):
        pass  # Fern's verdict is on record.
    elif not row.get("check_exit") or not at_pair(row) or (log and ran_out_below_the_heap(read_log(log))):
        # A run that ran out of Node's default heap reported the host, not Fern:
        # take it again. One that exhausts `NODE_HEAP` is Fern's own verdict.
        missing.add("check")
    elif row["check_exit"] != "timeout" and not row.get("generate_files") and not check_blocks(row):
        missing.add("generate")
    # crozier's verdict is its `--fern-strict` run, which refuses before it
    # generates anything; nothing reads a default-mode run's exit or file count,
    # so `measure` takes none (`crozier_exit` and `crozier_files` stay as an
    # earlier tree recorded them).
    log = row.get("crozier_strict_log")
    if not row.get("crozier_strict_exit") or not log or not (REPO / log).is_file():
        missing.add("crozier-strict")
    return missing


def measure(args: argparse.Namespace) -> int:
    binary = REPO / "target" / "release" / "crozier"
    if not binary.is_file():
        fail("build crozier's release binary first: run `just fern-refusals-measure`, which builds it and measures")
    done = read_measurements()
    todo = [
        entry
        for entry in population()
        if entry["key"] not in done
        or missing_measurements(done[entry["key"]])
        or args.again
        or (args.crozier_again and not done[entry["key"]]["unretrievable"])
        # A record of other bytes than the committed records name says nothing of these.
        or (entry["digest"] and done[entry["key"]]["digest"] not in ("", entry["digest"]))
    ]
    if args.limit:
        todo = todo[: args.limit]
    fetcher = Fetcher([REPO / ".local", *args.root])
    documents = CACHE / "documents"
    documents.mkdir(parents=True, exist_ok=True)

    # Fern runs one lane `--jobs` wide whatever else runs beside it; crozier's
    # own runs take `--crozier-jobs` lanes of their own.
    crozier_jobs = args.crozier_jobs or args.jobs
    fern_lane = threading.BoundedSemaphore(args.jobs)
    crozier_lane = threading.BoundedSemaphore(crozier_jobs)

    def one(entry: Entry, data: bytes) -> dict[str, str]:
        digest = hashlib.sha256(data).hexdigest()
        path = documents / f"{digest}{suffix_of(entry['locator'])}"
        path.write_bytes(data)
        row: dict[str, str] = {} if args.again else dict(done.get(entry["key"], {}))
        if row.get("digest") not in ("", None, digest):
            # Other bytes than the record measured: nothing it holds describes these.
            row = {}
        row.update(key=entry["key"], digest=digest, unretrievable="")
        needed = (
            missing_measurements(row) - {"fetch"}
            if row.get("check_exit") or row.get("generate_exit") or row.get("crozier_strict_exit")
            else {"check", "crozier-strict"}
        )
        if args.crozier_again:
            needed.add("crozier-strict")
        if "check" in needed:
            # The record's Fern fields are another pair's, or none: retake them all.
            for field in ("check_exit", "check_log", "generate_exit", "generate_files", "generate_log"):
                row[field] = ""
            committed = committed_check(entry)
            if committed is None:
                with fern_lane:
                    committed = fern_check(path, digest, args.timeout)
            row.update(committed)
            if row["check_exit"] != "timeout" and not check_blocks(row):
                # A check that never finished says nothing a generation could add to.
                needed.add("generate")
        if "generate" in needed:
            with fern_lane:
                row.update(fern_generate(path, digest, args.timeout))
        if "crozier-strict" in needed:
            with crozier_lane:
                row.update(crozier_strict_measure(binary, path, digest, args.timeout))
        return row

    lock = threading.Lock()

    def record(result: dict[str, str]) -> None:
        with lock:
            done[result["key"]] = {field: result.get(field, "") for field in MEASUREMENT_FIELDS}
            write_measurements(done)

    # Fetches share one paced lane, so they run in this thread, one at a time;
    # Fern and crozier fan out behind them.
    with ThreadPoolExecutor(max_workers=max(args.jobs, crozier_jobs)) as pool:
        futures = []
        for entry in todo:
            data, reason = fetcher.get(entry)
            if data is None:
                record(
                    {
                        "key": entry["key"],
                        "digest": entry["digest"],
                        "unretrievable": reason,
                        "fern_cli": FERN_CLI,
                        "fern_python_sdk": FERN_PYTHON_SDK,
                    }
                )
                continue
            futures.append(pool.submit(one, entry, data))
            futures[-1].add_done_callback(lambda future: record(future.result()))
        for future in futures:
            future.result()
    print(f"fern-refusals: {len(todo)} measured, {len(done)} on record")
    return 0


def write_measurements(done: dict[str, dict[str, str]]) -> None:
    path = EVIDENCE / "measurements.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(done[key], sort_keys=True) + "\n" for key in sorted(done)), encoding="utf-8")


API_LINE = re.compile(r"\[api\]: (?:python-sdk )?(?:fernapi/fern-python-sdk )?(.*)")


def diagnostics(log: str) -> list[str]:
    """Every distinct thing Fern said was wrong, one message each, in first-seen order.

    `fern check` prints each error as an `issue:` line (the lines under it only
    list where);
    a generation prints it after `[error]`; a document Fern never parsed is an
    `[api]:` line naming what it could not resolve or the exception it hit; and
    a generator container that exits non-zero prints, under `Container execution
    failed`, the Python exception or the lint command it died in — the
    `Failed to format …`/`ParseError` lines before a lint failure only say which
    snippet did not parse, and count only when nothing fatal follows them. The
    bare `Failed to parse openapi document <title>` that heads such a failure
    counts only when nothing more specific follows it, and a schema Fern merely
    coerces to `unknown` is a warning, not a refusal. The `TypeError` reading
    `version` off an absent or null `info` is that more specific message.
    A document that is no YAML at all is named with the reader's own reason
    (`Failed to parse openapi/openapi.yml: duplicated mapping key`), and a value
    the generator cannot read by the type it wanted (`Expected list. Received
    true.`), led by the value's place where that is a schema's.
    """
    found: list[str] = []
    formatting: list[str] = []
    lines = log.splitlines()
    in_container = False
    for line in lines:
        text = line.strip()
        message = ""
        if text.startswith("[api]:"):
            in_container = "Container execution failed" in text
        elif in_container and re.match(r"(Failed to format |ParseError: )", text):
            if text not in formatting:
                formatting.append(text)
        elif in_container and re.match(r"(\w+(Error|Exception): |Failed to run command: )", text):
            message = text
        if text.startswith("issue: "):
            message = text[len("issue: ") :]
        elif "JavaScript heap out of memory" in text:
            message = text
        elif "[error] " in text:
            message = text.split("[error] ", 1)[1]
        elif (api := API_LINE.match(text)) and re.match(
            r"Failed to (resolve|parse openapi( document|/))|Unexpected error|Unsupported |Maximum call stack"
            r"|Response must be an object in order to return property |.* is undefined$|\w*(Error|Exception)\b.*:"
            r"|Cannot use 'in' operator |Cannot read properties of |Cannot convert undefined or null to object"
            r"|Expected list\. Received |types -> .*: Expected \w+\. Received ",
            api.group(1),
        ):
            message = api.group(1)
        # A name Fern could not form leaves the phrase leading with a space.
        message = message.rstrip()
        if message.strip() and message not in found:
            found.append(message)
    specific = [message for message in found if not message.startswith("Failed to parse openapi document")]
    return specific or found or formatting


class Template(NamedTuple):
    """A class's or finding's `diagnostic` as a matcher, with how much literal
    text it pins down."""

    name: str
    pattern: re.Pattern[str]
    literal: int


def template_pattern(template: str) -> re.Pattern[str]:
    parts = [re.escape(part) for part in template.split("<…>")]
    return re.compile("^" + ".*?".join(parts) + "$", re.S)


def template(name: str, diagnostic: str) -> Template:
    return Template(name, template_pattern(diagnostic), len(diagnostic.replace("<…>", "")))


def most_specific(matching: list[Template]) -> list[str]:
    """Of the templates matching one message, those with the most literal text:
    `Default value <…> is not a valid enum value` over `… is not a valid <…>`."""
    best = max((candidate.literal for candidate in matching), default=0)
    return [candidate.name for candidate in matching if candidate.literal == best]


def class_patterns(classes: list[dict[str, str]]) -> list[Template]:
    return [template(row["class"], row["diagnostic"]) for row in classes]


def finding_patterns(findings: list[dict[str, str]]) -> list[Template]:
    """The phrases `fern check` refuses while `fern generate` still writes an SDK."""
    return [template(row["finding"], row["diagnostic"]) for row in findings if row["kind"] == "check-only"]


def classify(
    messages: list[str], patterns: list[Template], findings: list[Template]
) -> tuple[list[str], list[str], list[str]]:
    """The classes and check-only findings `messages` carry, and the messages
    that match no single class or finding."""
    carried: list[str] = []
    found: list[str] = []
    unmatched: list[str] = []
    for message in messages:
        matched = most_specific([candidate for candidate in [*patterns, *findings] if candidate.pattern.match(message)])
        hits = [candidate.name for candidate in patterns if candidate.name in matched]
        near = [candidate.name for candidate in findings if candidate.name in matched]
        if len(hits) + len(near) != 1:
            unmatched.append(f"{message}  [matches: {', '.join(hits + near) or 'none'}]")
        elif hits and hits[0] not in carried:
            carried.append(hits[0])
        elif near and near[0] not in found:
            found.append(near[0])
    return sorted(carried), sorted(found), unmatched


def read_log(path: str) -> str:
    """The Fern log a record names, or nothing when it names none; one it names
    that is gone fails, since reading it as empty would drop its diagnostics."""
    if not path:
        return ""
    if not (REPO / path).is_file():
        fail(f"{path} is missing; restore it from git, or rerun `measure --again` to retake it")
    return (REPO / path).read_text(encoding="utf-8", errors="replace")


def verdict(
    result: dict[str, str], patterns: list[Template], findings: list[Template]
) -> tuple[dict[str, str] | None, list[str], list[str]]:
    """Whether Fern refuses the measured document, and why.

    Fern refuses when its generation exits non-zero, writes nothing, or reports
    a refusal class over a document it did not parse. Its check's own phrases
    then name the classes when the check carries any; otherwise the generation's
    do. A document Fern generates from returns `None` with the check-only
    phrases it printed. The third value lists every message no class or finding
    matches.
    """
    check_classes, check_found, check_unmatched = classify(
        diagnostics(read_log(result["check_log"])), patterns, findings
    )
    if check_classes and result["check_exit"] != "0" and not result.get("generate_exit"):
        # The check named a class, which stops the generation too; it was not run.
        return (
            {
                "fern_stage": "check",
                "fern_exit": result["check_exit"],
                "fern_log": result["check_log"],
                "classes": ",".join(check_classes),
            },
            check_found,
            check_unmatched,
        )
    gen_classes, _gen_found, gen_unmatched = classify(
        diagnostics(read_log(result.get("generate_log", ""))), patterns, findings
    )
    refused = result["generate_exit"] != "0" or result["generate_files"] == "0" or gen_classes
    if not refused:
        return None, check_found, check_unmatched + gen_unmatched
    if check_classes:
        return (
            {
                "fern_stage": "check",
                "fern_exit": result["check_exit"],
                "fern_log": result["check_log"],
                "classes": ",".join(check_classes),
            },
            check_found,
            check_unmatched,
        )
    return (
        {
            "fern_stage": "generate",
            "fern_exit": result["generate_exit"],
            "fern_log": result["generate_log"],
            "classes": ",".join(gen_classes),
        },
        check_found,
        gen_unmatched,
    )


def unmeasured(result: dict[str, str]) -> str:
    """Why Fern gave no verdict on a fetched document: a stage that ran past
    `measure`'s `--timeout` is recorded, not waited on, so one document cannot
    hold the population."""
    stage = next(
        (stage for stage in ("check", "generate") if result[f"{stage}_exit"] == "timeout"),
        "",
    )
    if not stage:
        return ""
    return (
        f"unmeasured: `fern {stage}` ran past `measure`'s time bound at Fern CLI {result['fern_cli']} "
        f"with fernapi/fern-python-sdk {result['fern_python_sdk']}"
    )


def tables() -> tuple[dict[str, str], list[str]]:
    """Every table `build` writes, by file name, and every problem that stops it."""
    problems: list[str] = []
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    findings = read_tsv(REGISTRY / "findings.tsv", FINDINGS_HEADER)
    patterns = class_patterns(classes)
    near = finding_patterns(findings)
    measured = read_measurements()
    disposed: dict[str, list[DispositionRow]] = {}
    for row in read_dispositions():
        disposed.setdefault(row["document"], []).append(row)
    documents: dict[str, dict[str, str]] = {}
    generated: dict[str, dict[str, str]] = {}
    unretrievable: list[dict[str, str]] = []
    counts: dict[str, int] = {row["class"]: 0 for row in classes}
    evaluated = {row["class"] for row in classes if row["status"] != "unevaluated"}
    for entry in population():
        records = ";".join(sorted(entry["records"]))
        result = measured.get(entry["key"])
        missing = missing_measurements(result) - {"crozier-strict"} if result is not None else {"any"}
        if missing or result is None:
            problems.append(
                f"{entry['key']}: not measured ({', '.join(sorted(missing))}); run `just fern-refusals-measure`"
            )
            continue
        identity = {
            "source": entry["source"],
            "locator": entry["locator"] or EMPTY,
            "revision": entry["revision"] or EMPTY,
            "recorded_by": records,
        }
        reason = result["unretrievable"] or unmeasured(result)
        if reason:
            # A record that never located its document is named by the record itself.
            unretrievable.append(
                dict(
                    identity,
                    locator=entry["locator"] or entry["key"],
                    digest=result["digest"] or entry["digest"] or EMPTY,
                    reason=reason,
                )
            )
            continue
        for log in (result["check_log"], result["generate_log"]):
            if log and not (REPO / log).is_file():
                problems.append(
                    f"{entry['key']}: its Fern log {log} is missing; restore it from git, or "
                    "take the document again with `measure --again`"
                )
        refusal, found, unmatched = verdict(result, patterns, near)
        digest = result["digest"]
        problems += [
            f"{digest}: no single class or finding matches {message}; add a classes.tsv or "
            "findings.tsv row for the phrase, or narrow the template that overlaps it"
            for message in unmatched
        ]
        table = documents if refusal else generated
        if digest in table:
            kept = table[digest]
            kept["recorded_by"] = ";".join(sorted(set(kept["recorded_by"].split(";")) | set(entry["records"])))
            continue
        if refusal is None:
            # A document Fern generates from is one crozier's strict run generates.
            if not result["crozier_strict_exit"] or not result["crozier_strict_log"]:
                problems.append(f"{entry['key']}: not measured (crozier-strict); run `just fern-refusals-measure`")
            elif not (REPO / result["crozier_strict_log"]).is_file():
                problems.append(
                    f"{digest}: its crozier log {result['crozier_strict_log']} is missing; "
                    "retake it with `measure --crozier-again`"
                )
            elif result["crozier_strict_exit"] != "0":
                error = strict_refusal(read_log(result["crozier_strict_log"])).error
                problems.append(
                    f"{digest}: Fern generates it, but crozier --fern-strict stops at `{error}` "
                    f"({result['crozier_strict_log']}); narrow crozier to generate it, then `measure --crozier-again`"
                )
            generated[digest] = dict(
                identity,
                digest=digest,
                fern_log=result["check_log"] or result["generate_log"],
                findings=",".join(found) or EMPTY,
            )
            continue
        if not refusal["classes"]:
            problems.append(
                f"{digest}: Fern refuses it, but {refusal['fern_log']} carries no refusal class; "
                "add a class for the phrase that stopped it"
            )
        names = list(filter(None, refusal["classes"].split(",")))
        for name in names:
            counts[name] += 1
        strict = EMPTY
        if evaluated.intersection(names) or any(
            row["disposition"] == "fern-limitation" for row in disposed.get(digest, [])
        ):
            strict = result["crozier_strict_exit"]
            if not strict or not result["crozier_strict_log"]:
                problems.append(f"{entry['key']}: not measured (crozier-strict); run `just fern-refusals-measure`")
                continue
            problems += strict_problems(digest, names, strict, result["crozier_strict_log"], disposed.get(digest, []))
        documents[digest] = dict(
            identity,
            digest=digest,
            **refusal,
            crozier_exit=result["crozier_exit"] or EMPTY,
            crozier_files=result["crozier_files"] or EMPTY,
            crozier_strict_exit=strict,
        )
    # A disposition vouches for a refusal above only if it holds.
    problems += disposition_problems(documents)
    for row in classes:
        row["documents"] = str(counts[row["class"]])
        if row["status"] != "unevaluated":
            # Of the documents carrying an evaluated class, how many crozier's
            # `--fern-strict` run refuses.
            carrying = [doc for doc in documents.values() if row["class"] in doc["classes"].split(",")]
            refused = sum(1 for doc in carrying if doc["crozier_strict_exit"] == "1")
            row["population_strict"] = f"{refused}/{len(carrying)}"
    return (
        {
            "documents.tsv": tsv_text(DOCUMENTS_HEADER, (documents[key] for key in sorted(documents))),
            "generated.tsv": tsv_text(GENERATED_HEADER, (generated[key] for key in sorted(generated))),
            "unretrievable.tsv": tsv_text(
                UNRETRIEVABLE_HEADER,
                sorted(unretrievable, key=lambda row: (row["source"], row["locator"], row["recorded_by"])),
            ),
            "classes.tsv": tsv_text(CLASSES_HEADER, classes),
        },
        problems,
    )


def build(_args: argparse.Namespace) -> int:
    written, problems = tables()
    if problems:
        fail("cannot build the tables:\n  " + "\n  ".join(problems))
    for name, text in written.items():
        (REGISTRY / name).write_text(text, encoding="utf-8")
    counts = {name: text.count("\n") - 1 for name, text in written.items()}
    print(
        f"fern-refusals: {counts['documents.tsv']} refused, {counts['generated.tsv']} generated, "
        f"{counts['unretrievable.tsv']} unretrievable"
    )
    return 0


def cross_reference_problems() -> list[str]:
    """The committed tables against each other and the tree: sort orders, class
    ids, counts, and the logs `documents.tsv` names."""
    problems = []
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    documents = read_tsv(REGISTRY / "documents.tsv", DOCUMENTS_HEADER)
    names = [row["class"] for row in classes]
    if names != sorted(set(names)):
        problems.append("classes.tsv: rows are sorted by class with no class twice")
    digests = [row["digest"] for row in documents]
    if digests != sorted(set(digests)):
        problems.append("documents.tsv: rows are sorted by digest with no digest twice")
    carried: dict[str, int] = {}
    for row in documents:
        ids = [id for id in row["classes"].split(",") if id]
        if not ids:
            problems.append(f"documents.tsv {row['digest']}: carries no class")
        for id in ids:
            if id not in names:
                problems.append(f"documents.tsv {row['digest']}: class `{id}` is not a classes.tsv row")
            carried[id] = carried.get(id, 0) + 1
        if not (REPO / row["fern_log"]).is_file():
            problems.append(f"documents.tsv {row['digest']}: its fern_log {row['fern_log']} is not committed")
    for row in classes:
        if row["documents"] != str(carried.get(row["class"], 0)):
            problems.append(
                f"classes.tsv {row['class']}: documents is {row['documents']}, but "
                f"{carried.get(row['class'], 0)} documents.tsv row(s) carry it"
            )
    # A finding may name a class's own probe: Fern now generates from it, so the
    # class is retiring (the e2e gate then holds crozier to generating it). Any
    # other probe inside the registry names no class.
    class_probes = {f"docs/fern-refusals/{name}/probe.yml" for name in names}
    for row in read_tsv(REGISTRY / "findings.tsv", FINDINGS_HEADER):
        if row["probe"].startswith("docs/fern-refusals/") and row["probe"] not in class_probes:
            problems.append(
                f"findings.tsv {row['finding']}: its probe {row['probe']} is inside the registry but is no "
                "classes.tsv row's probe.yml; name a class's probe (retiring that class) or a probe under "
                "docs/openapi-surface/fern-refusals/findings/"
            )
    return problems


def publisher(locator: str) -> str:
    """Who published a document: the API under an aggregation's tree, else the
    repository owner, lower-cased and without a domain suffix (`Adyen` and
    `adyen.com` are one publisher)."""
    return re.sub(r"\.(com|io|org|net|dev|co|de|app|ai)$", "", _publisher(locator).lower())


def _publisher(locator: str) -> str:
    parts = urllib.parse.urlparse(locator).path.strip("/").split("/")
    if parts[:2] in (["APIs-guru", "openapi-directory"], ["jentic", "jentic-public-apis"]):
        tree = parts[3:]
        tree = tree[2:] if tree[:2] == ["apis", "openapi"] else tree[1:]
        return tree[0] if tree else parts[0]
    return parts[1] if urllib.parse.urlparse(locator).hostname == "api.apis.guru" and len(parts) > 3 else parts[0]


def generation_refused(row: dict[str, str], pattern: re.Pattern[str]) -> bool:
    """Whether Fern refused a sampled document's generation: it failed, wrote
    nothing, or printed the class's phrase. That is what the derivation claims of
    a document carrying the class, so it is what a confirmation shows; a refusal
    the document's other classes caused counts too. Its caller has refused a
    timeout, which is no verdict."""
    return (
        row["generate_exit"] != "0"
        or row["generate_files"] == "0"
        or any(pattern.match(message) for message in diagnostics(read_log(row["generate_log"])))
    )


def confirm(args: argparse.Namespace) -> int:
    """Run `fern generate` on up to `--per-class` real documents carrying each class.

    A document's generation is otherwise not run once its check names a class:
    each class's probe shows the class stopping a generation. This samples the
    population to confirm it — documents carrying only that class first, from
    publishers not yet sampled, smallest first — reusing a generation `measure`
    already took. The results land in `confirmations.tsv`, which `check` holds.
    """
    documents = read_tsv(REGISTRY / "documents.tsv", DOCUMENTS_HEADER)
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    measured = {row["digest"]: row for row in read_measurements().values() if row["digest"] and at_pair(row)}
    cached = {path.stem: path for path in (CACHE / "documents").glob("*") if path.is_file()}
    path = confirmations_path()
    carried = {(name, doc["digest"]) for doc in documents for name in doc["classes"].split(",")}
    # A confirmation another pair took confirms nothing about this one, and one
    # of a document that no longer carries the class confirms nothing about it.
    kept = [
        row
        for row in (read_tsv(path, CONFIRMATIONS_HEADER) if path.is_file() else [])
        if logged_at_pair(row["generate_log"]) and (row["class"], row["digest"]) in carried
    ]
    plan: list[tuple[str, dict[str, str]]] = []
    for row in classes:
        name = row["class"]
        done = [confirmed for confirmed in kept if confirmed["class"] == name]
        carrying = [doc for doc in documents if name in doc["classes"].split(",") and doc["digest"] in cached]
        carrying.sort(
            key=lambda doc: (
                doc["classes"] != name,
                doc["digest"] not in measured or not measured[doc["digest"]]["generate_exit"],
                cached[doc["digest"]].stat().st_size,
            )
        )
        publishers = {confirmed["publisher"] for confirmed in done}
        chosen = {confirmed["digest"] for confirmed in done}
        for doc in carrying:
            if len(done) + sum(1 for planned, _ in plan if planned == name) >= args.per_class:
                break
            who = publisher(doc["locator"])
            if who in publishers or doc["digest"] in chosen:
                continue
            publishers.add(who)
            chosen.add(doc["digest"])
            plan.append((name, dict(doc, publisher=who)))

    def one(item: tuple[str, dict[str, str]]) -> dict[str, str]:
        name, doc = item
        digest = doc["digest"]
        previous = measured.get(digest, {})
        result = (
            {key: previous[key] for key in ("generate_exit", "generate_files", "generate_log")}
            if previous.get("generate_exit")
            else fern_generate(cached[digest], digest, args.timeout)
        )
        return {"class": name, "digest": digest, "publisher": doc["publisher"], **result}

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        kept += list(pool.map(one, plan))
    kept.sort(key=lambda row: (row["class"], row["digest"]))
    path.write_text(tsv_text(CONFIRMATIONS_HEADER, kept), encoding="utf-8")
    print(f"fern-refusals: {len(plan)} confirmation(s) taken, {len(kept)} on record")
    return 0


def confirmations_path() -> Path:
    # The tests point this at a scratch copy to show `check` failing on a contradiction.
    return Path(os.environ.get("CROZIER_FERN_REFUSALS_CONFIRMATIONS") or EVIDENCE / "confirmations.tsv")


def confirmation_problems() -> list[str]:
    """Every class carried by a document has a sampled real generation, and each reproduces the refusal."""
    path = confirmations_path()
    if not path.is_file():
        return [f"{rel(path)} is missing; run `tools/fern-refusals/fern-refusals.py confirm`"]
    confirmations = read_tsv(path, CONFIRMATIONS_HEADER)
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    documents = {row["digest"]: row for row in read_tsv(REGISTRY / "documents.tsv", DOCUMENTS_HEADER)}
    patterns = {candidate.name: candidate.pattern for candidate in class_patterns(classes)}
    problems = []
    for row in confirmations:
        doc = documents.get(row["digest"])
        if row["class"] not in patterns or doc is None or row["class"] not in doc["classes"].split(","):
            problems.append(
                f"confirmations.tsv {row['class']} {row['digest']}: names no documents.tsv row "
                "carrying that class; rerun `confirm` after `build`"
            )
        elif not _EXIT[0].fullmatch(row["generate_exit"]) or not _COUNT[0].fullmatch(row["generate_files"]):
            problems.append(
                f"confirmations.tsv {row['digest']}: generate_exit {row['generate_exit']!r} and "
                f"generate_files {row['generate_files']!r} must be an exit status or `timeout`, and "
                "a file count; restore it from git, or rerun `confirm`"
            )
        elif not (REPO / row["generate_log"]).is_file():
            problems.append(f"confirmations.tsv {row['digest']}: its log {row['generate_log']} is not committed")
        elif not logged_at_pair(row["generate_log"]):
            problems.append(
                f"confirmations.tsv {row['class']} {row['digest']}: its log {row['generate_log']} was not taken at "
                f"Fern CLI {FERN_CLI} with fernapi/fern-python-sdk {FERN_PYTHON_SDK}; rerun `confirm`"
            )
        elif row["generate_exit"] == "timeout":
            problems.append(
                f"{row['class']}: the generation of {row['digest']} timed out, which confirms "
                "nothing; rerun `confirm` with a longer `--timeout`"
            )
        elif not generation_refused(row, patterns[row["class"]]):
            problems.append(
                f"{row['class']}: Fern generates from {row['digest']} (exit 0, "
                f"{row['generate_files']} files), contradicting the class's probe; measure the "
                "class again, or make the phrase a finding"
            )
    for row in classes:
        if row["documents"] != "0" and not any(confirmed["class"] == row["class"] for confirmed in confirmations):
            problems.append(
                f"{row['class']}: no real document's generation confirms it; run "
                "`tools/fern-refusals/fern-refusals.py confirm`"
            )
    return problems


def check(_args: argparse.Namespace) -> int:
    problems = []
    for name, header in (
        ("classes.tsv", CLASSES_HEADER),
        ("documents.tsv", DOCUMENTS_HEADER),
        ("generated.tsv", GENERATED_HEADER),
        ("unretrievable.tsv", UNRETRIEVABLE_HEADER),
        ("findings.tsv", FINDINGS_HEADER),
    ):
        path = REGISTRY / name
        first = path.read_text(encoding="utf-8").split("\n", 1)[0] if path.is_file() else ""
        if first != "\t".join(header):
            problems.append(f"docs/fern-refusals/{name}: the header must be exactly {chr(9).join(header)!r}")
    if problems:
        fail("\n  ".join(["the registry drifted from its contract:", *problems]))
    # Both stages are reported together: a template that drifts shows in the
    # tables and in every disposition it derives alike.
    agreement = (
        cross_reference_problems()
        + confirmation_problems()
        + unsettled_problems()
        + shape_problems()
        + stray_reduction_logs()
    )
    written, inputs = tables()
    for name, text in written.items():
        if (REGISTRY / name).read_text(encoding="utf-8") != text:
            inputs.append(
                f"docs/fern-refusals/{name} differs from what `build` writes; "
                "run `tools/fern-refusals/fern-refusals.py build` and commit the result"
            )
    sections = []
    if agreement:
        sections += [
            "the registry's tables disagree with each other "
            "(run `tools/fern-refusals/fern-refusals.py build`, or restore the hand-edited one from git):",
            *agreement,
        ]
    if inputs:
        sections += ["the registry drifted from its inputs:", *inputs]
    if sections:
        fail("\n  ".join(sections))
    return 0


# `probe`'s exit status when every probe ran and at least one no longer
# reproduces its recorded refusal: each such change is reported, not recorded.
CHANGED_EXIT = 3
# An exit status a settled refusal records.
STATUS = re.compile(r"0|-?[1-9][0-9]*")
ProbeOutcome = Literal["generates", "refuses-otherwise", "unsettled"]


class ProbeChange(NamedTuple):
    """A class whose probe Fern no longer refuses as its committed record says:
    how the outcome changed, the recorded refusal, and what Fern did now."""

    cls: str
    outcome: ProbeOutcome
    recorded: str
    now: str

    def to_json(self) -> dict[str, str]:
        return {"class": self.cls, "outcome": self.outcome, "recorded": self.recorded, "now": self.now}


class RecordedRefusal(NamedTuple):
    """A class's committed refusal: its `classes.tsv` stage and that stage's
    exit, and its `fern-refusal.txt` generation exit, diagnostic and pair."""

    stage: str
    stage_exit: str
    generate_exit: str
    diagnostic: str
    cli: str
    sdk: str

    def describe(self) -> str:
        return (
            f"the {self.stage} stage exits {self.stage_exit} and the generation {self.generate_exit}, "
            f"with `{self.diagnostic}`, at Fern CLI {self.cli} / fern-python-sdk {self.sdk}"
        )


def recorded_refusal(name: str, row: dict[str, str]) -> RecordedRefusal | None:
    """The refusal `name`'s committed `fern-refusal.txt` and `classes.tsv` row
    record, or `None` when the class has no record yet."""
    path = REGISTRY / name / "fern-refusal.txt"
    if not path.is_file():
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    fields = dict(line.split(": ", 1) for line in lines if ": " in line)
    needed = ("fern_cli_version", "fern_python_sdk_version", "generate_exit", "diagnostic")
    if any(": " not in line for line in lines) or not all(fields.get(key) for key in needed):
        fail(f"{name}: {rel(path)} is no refusal record (it needs {', '.join(needed)}); restore it from git")
    # A record is a settled refusal: each exit a status, never `timeout`.
    exits = (fields["generate_exit"], row["fern_exit"])
    if row["fern_stage"] not in ("check", "generate") or not all(STATUS.fullmatch(code) for code in exits):
        fail(
            f"{name}: its record's generate_exit {exits[0]!r} and classes.tsv's fern_stage {row['fern_stage']!r} "
            f"and fern_exit {exits[1]!r} must be a stage and exit statuses; restore them from git"
        )
    return RecordedRefusal(
        row["fern_stage"],
        row["fern_exit"],
        fields["generate_exit"],
        fields["diagnostic"],
        fields["fern_cli_version"],
        fields["fern_python_sdk_version"],
    )


def changed_outcome(
    check: tuple[str, str], generate: tuple[str, str], tree: list[Path], stage: str, timeout: int
) -> tuple[ProbeOutcome, str]:
    """How a probe that no longer reproduces its class's refusal ended: Fern
    generating from it, a stage running past `timeout` (unsettled: a run cut
    short says nothing about whether Fern would refuse given more time or
    memory), or Fern refusing it some other way."""
    (check_exit, check_log), (generate_exit, generate_log) = check, generate
    exits = f"check exit {check_exit}, generate exit {generate_exit}"
    phrase = f"; the {stage} stage still prints the class's phrase" if stage else ""
    # Any stage cut short leaves the outcome unsettled, whatever else it printed.
    overran = [name for name, status in (("check", check_exit), ("generate", generate_exit)) if status == "timeout"]
    if overran:
        stages = " and ".join(f"`fern {name}`" for name in overran)
        printed = phrase or ", printing no diagnostic matching the template"
        return "unsettled", (
            f"unsettled: {stages} ran past the probe's {timeout}-second bound ({exits}){printed}; "
            "a run cut short says nothing about whether Fern refuses given more time or memory"
        )
    if generate_exit == "0":
        return "generates", f"Fern generates from the probe ({exits}, writing {len(tree)} files){phrase}"
    said = diagnostics(generate_log) or diagnostics(check_log)
    printed = f"`{said[0]}`" if said else "no diagnostic"
    return "refuses-otherwise", f"Fern refuses the probe otherwise ({exits}), printing {printed}{phrase}"


def probe(args: argparse.Namespace) -> int:
    """Measure Fern on each named class's `probe.yml` and write its `fern-refusal.txt`.

    `fern check`, then `fern generate` whatever the check said, so the record's
    `generate_exit` is always the generation's own. The class's `fern_stage` and
    `fern_exit` in `classes.tsv` are the stage whose output carries the class's
    phrase and that stage's exit. A probe Fern generates from cleanly is no
    refusal class, and this fails rather than record it.

    A class with a committed record whose probe no longer reproduces it — Fern
    generates, refuses with another diagnostic, or runs past `--timeout` — keeps
    its record and is reported instead: on stderr, and with `--changes` one JSON
    object a line in that file. Exit 0 when every probe is recorded,
    `CHANGED_EXIT` when the rest are recorded and at least one changed, 1 when a
    probe could not be measured or a class without a record does not reproduce.
    """
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    by_name = {row["class"]: row for row in classes}
    patterns = {candidate.name: candidate.pattern for candidate in class_patterns(classes)}
    missing = [name for name in args.cls if name not in by_name]
    if missing:
        fail(f"no classes.tsv row for {', '.join(missing)}; add the row first")

    def one(name: str) -> tuple[str, dict[str, str] | ProbeChange]:
        document = REGISTRY / name / "probe.yml"
        if not document.is_file():
            fail(f"{name}: no probe document {rel(document)}; restore it from git")
        check_exit, check_log, generate_exit, generate_log, tree = fern_probe(document, name, args.timeout)
        logs = EVIDENCE / "probe-logs"
        pattern = patterns[name]
        stage = next(
            (
                stage
                for stage, log in (("check", check_log), ("generate", generate_log))
                if any(pattern.match(message) for message in diagnostics(log))
            ),
            "",
        )
        exit_of_stage = (check_exit if stage == "check" else generate_exit) if stage else ""
        timed_out = "timeout" in (check_exit, generate_exit)
        recorded = recorded_refusal(name, by_name[name])
        # The candidate's outcome against the committed one: the stage carrying
        # the phrase, that stage's exit and the generation's, and no overrun.
        if recorded is not None and (
            timed_out
            or (stage, exit_of_stage, generate_exit) != (recorded.stage, recorded.stage_exit, recorded.generate_exit)
        ):
            outcome, now = changed_outcome(
                (check_exit, check_log), (generate_exit, generate_log), tree, stage, args.timeout
            )
            print(
                f"fern-refusals: {name}: Fern no longer reproduces the recorded refusal ({outcome}); "
                f"recorded: {recorded.describe()}; now: {now}; see {rel(logs)}/{name}.*.log",
                file=sys.stderr,
                flush=True,
            )
            return name, ProbeChange(name, outcome, recorded.describe(), now)
        if not stage:
            fail(
                f"{name}: Fern printed no diagnostic matching its template over the probe "
                f"(check exit {check_exit}, generate exit {generate_exit}); see {rel(logs)}/{name}.*.log"
            )
        phrase = next(
            message
            for message in diagnostics(check_log if stage == "check" else generate_log)
            if pattern.match(message)
        )
        if timed_out:
            fail(
                f"{name}: Fern ran past the probe's {args.timeout}-second bound (check exit {check_exit}, "
                f"generate exit {generate_exit}), which settles no refusal; rerun with a longer --timeout"
            )
        if exit_of_stage != generate_exit:
            fail(
                f"{name}: the {stage} stage exits {exit_of_stage} but the generation {generate_exit}, "
                f"writing {len(tree)} files; a phrase Fern still generates past is a finding "
                "(findings.tsv), not a class"
            )
        python = [path for path in tree if path.suffix == ".py"]
        # A false success writes a tree from a document Fern never parsed.
        output_tree = (
            f"{len(tree)} files, {len(python)} Python"
            + (", from a document Fern did not parse" if generate_exit == "0" else "")
            if tree
            else "none"
        )
        record = {
            "fern_cli_version": FERN_CLI,
            "fern_python_sdk_version": FERN_PYTHON_SDK,
            "generate_exit": generate_exit,
            "diagnostic": phrase,
            "output_tree": output_tree,
        }
        (REGISTRY / name / "fern-refusal.txt").write_text(
            "".join(f"{field}: {value}\n" for field, value in record.items()), encoding="utf-8"
        )
        return name, {"fern_stage": stage, "fern_exit": exit_of_stage}

    results: dict[str, dict[str, str]] = {}
    changes: list[ProbeChange] = []
    problems: list[str] = []
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for name, future in [(name, pool.submit(one, name)) for name in args.cls]:
            try:
                _name, result = future.result()
            except SystemExit:
                if STOPPING.is_set():
                    # The signal's exit, not this probe's failure.
                    raise
                problems.append(name)
                continue
            if isinstance(result, ProbeChange):
                changes.append(result)
            else:
                results[name] = result
    for row in classes:
        row.update(results.get(row["class"], {}))
    (REGISTRY / "classes.tsv").write_text(tsv_text(CLASSES_HEADER, classes), encoding="utf-8")
    if args.changes is not None:
        args.changes.parent.mkdir(parents=True, exist_ok=True)
        args.changes.write_text(
            "".join(json.dumps(change.to_json()) + "\n" for change in changes), encoding="utf-8", newline="\n"
        )
    if problems:
        fail(f"{len(problems)} probe(s) not recorded, each explained above: {', '.join(problems)}")
    changed = f", {len(changes)} no longer reproducing the recorded refusal" if changes else ""
    print(f"fern-refusals: {len(results)} probe(s) recorded{changed}")
    return CHANGED_EXIT if changes else 0


def fern_probe(document: Path, name: str, timeout: int) -> tuple[str, str, str, str, list[Path]]:
    """`fern check` and `fern generate` over a probe; both logs kept under `probe-logs/`."""
    with tempfile.TemporaryDirectory(prefix="fern-refusals-probe-") as scratch:
        workspace = Path(scratch) / "fern"
        fern_workspace(document, workspace)
        check_exit, check_log = fern_run(["fern", "check"], workspace, timeout)
        preview = Path(scratch) / "preview"
        generate_exit, generate_log = fern_run(
            ["fern", "generate", "--group", "python-sdk", "--local", "--preview", "--output", str(preview), "--force"],
            workspace,
            timeout,
        )
        tree = (
            sorted(path.relative_to(preview) for path in preview.rglob("*") if path.is_file())
            if preview.is_dir()
            else []
        )
    logs = EVIDENCE / "probe-logs"
    logs.mkdir(parents=True, exist_ok=True)
    (logs / f"{name}.check.log").write_text(scrub(check_log), encoding="utf-8")
    (logs / f"{name}.generate.log").write_text(scrub(generate_log), encoding="utf-8")
    return check_exit, check_log, generate_exit, generate_log, tree


def finding(args: argparse.Namespace) -> int:
    """Measure Fern on each named finding's probe and record its exits in `findings.tsv`.

    A finding is a shape Fern generates from: `check-only` when its check
    refuses a phrase the generation writes an SDK past, `generates` when neither
    stage objects. Either way the generation must exit 0 with a tree, or it is
    no finding.
    """
    findings = read_tsv(REGISTRY / "findings.tsv", FINDINGS_HEADER)
    by_name = {row["finding"]: row for row in findings}
    missing = [name for name in args.name if name not in by_name]
    if missing:
        fail(f"no findings.tsv row for {', '.join(missing)}; add the row first")

    def one(name: str) -> None:
        row = by_name[name]
        check_exit, check_log, generate_exit, _log, tree = fern_probe(REPO / row["probe"], name, args.timeout)
        if generate_exit != "0" or not tree:
            fail(
                f"{name}: the generation exits {generate_exit} with {len(tree)} files, so Fern refuses the "
                "probe; a refusal is a class, not a finding"
            )
        if row["kind"] == "check-only" and not any(
            template_pattern(row["diagnostic"]).match(message) for message in diagnostics(check_log)
        ):
            fail(
                f"{name}: `fern check` printed no diagnostic matching its template; correct the template "
                f"or the probe, reading {rel(EVIDENCE / 'probe-logs')}/{name}.check.log"
            )
        row.update(check_exit=check_exit, generate_exit=generate_exit)

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(one, args.name))
    (REGISTRY / "findings.tsv").write_text(tsv_text(FINDINGS_HEADER, findings), encoding="utf-8")
    print(f"fern-refusals: {len(args.name)} finding(s) recorded")
    return 0


def shapes_path() -> Path:
    return EVIDENCE / "shapes.tsv"


ShapeRole = Literal["probe", "control"]
ShapeVerdict = Literal["refused", "generates", "unmeasured"]
# A Fern stage's outcome: its exit status, or `timeout` when it ran past the bound.
StageExit = int | Literal["timeout"]


def stage_exit(text: str) -> StageExit | None:
    """`text` as a stage's outcome, or `None` when it is neither an exit status nor `timeout`."""
    if text == "timeout":
        return "timeout"
    return int(text) if _EXIT[0].fullmatch(text) else None


class Shape(NamedTuple):
    """A class's committed probe or control shape."""

    cls: ClassId
    path: Path
    role: ShapeRole


class Generation(NamedTuple):
    """A `fern generate` over a shape: its outcome, the files it wrote and its output."""

    exit: StageExit
    files: int
    log: str


class ShapeRun(NamedTuple):
    """What Fern did over a shape: its check, and its generation unless the check
    named a class or ran past the bound."""

    check_exit: StageExit
    check_log: str
    generation: Generation | None


class ShapeRow(NamedTuple):
    """A shape's `shapes.tsv` row, typed; `cells` is the row as the table spells it."""

    shape: Shape
    digest: Digest
    run: ShapeRun
    classes: list[ClassId]
    verdict: ShapeVerdict
    log: Path

    def cells(self) -> ShapeCells:
        generation = self.run.generation
        return {
            "class": self.shape.cls,
            "shape": self.shape.path.name,
            "role": self.shape.role,
            "digest": self.digest,
            "check_exit": str(self.run.check_exit),
            "generate_exit": str(generation.exit) if generation else EMPTY,
            "generate_files": str(generation.files) if generation else EMPTY,
            "classes": ",".join(self.classes) or EMPTY,
            "verdict": self.verdict,
            "log": rel(self.log),
        }


def class_shapes(classes: list[dict[str, str]]) -> list[Shape]:
    """Every measured shape a class directory commits."""
    found = []
    for row in classes:
        directory = REGISTRY / row["class"]
        if not directory.is_dir():
            continue
        for path in sorted(directory.iterdir()):
            match = SHAPE.fullmatch(path.name)
            if match and path.is_file():
                found.append(Shape(row["class"], path, "probe" if match["role"] == "probe" else "control"))
    return found


def shape_log(shape: Shape) -> Path:
    """Where a shape's Fern log lives: `evaluation-logs/fern-<name>.log` beside it,
    or `fern-<name>-<role>.log` when the class commits both roles of one name."""
    match = SHAPE.fullmatch(shape.path.name)
    assert match is not None
    name = match["name"]
    other = "control" if shape.role == "probe" else "probe"
    shared = any((shape.path.parent / f"{name}-{other}.{suffix}").is_file() for suffix in ("yml", "yaml", "json"))
    return shape.path.parent / "evaluation-logs" / (f"fern-{name}-{shape.role}.log" if shared else f"fern-{name}.log")


def shape_log_text(run: ShapeRun) -> str:
    """A shape's log: the pair, the check's exit and output, then the generation's when it ran."""
    text = PAIR_LINE + f"check exit: {run.check_exit}\n" + run.check_log
    if run.generation:
        text += f"\ngenerate exit: {run.generation.exit}\nfiles: {run.generation.files}\n" + run.generation.log
    return text


SHAPE_LOG = re.compile(
    r"check exit: (?P<check_exit>\S+)\n(?P<check_log>.*?)"
    r"(?:\ngenerate exit: (?P<generate_exit>\S+)\nfiles: (?P<generate_files>\S+)\n(?P<generate_log>.*))?",
    re.DOTALL,
)


def read_shape_log(text: str, pair_line: str = PAIR_LINE) -> ShapeRun | None:
    """The run a shape's log records, or `None` when it is not one `shapes` wrote
    at the pair (`pair_line` names it): each exit an exit status or `timeout`,
    the file count a count."""
    if not text.startswith(pair_line):
        return None
    match = SHAPE_LOG.fullmatch(text[len(pair_line) :])
    check = stage_exit(match["check_exit"]) if match else None
    if match is None or check is None:
        return None
    if match["generate_exit"] is None:
        return ShapeRun(check, match["check_log"], None)
    generate = stage_exit(match["generate_exit"])
    if generate is None or not _COUNT[0].fullmatch(match["generate_files"]):
        return None
    return ShapeRun(
        check, match["check_log"], Generation(generate, int(match["generate_files"]), match["generate_log"])
    )


def shape_row(shape: Shape, digest: str, run: ShapeRun, patterns: list[Template], near: list[Template]) -> ShapeRow:
    """A shape's row, derived from its run alone: the classes Fern's logs name, and
    whether it `refused` the shape, `generates` from it, or left it `unmeasured`
    past the time bound — by the rule `verdict` holds a real document to."""
    log = shape_log(shape)
    generation = run.generation
    if run.check_exit == "timeout" or (generation and generation.exit == "timeout"):
        return ShapeRow(shape, digest, run, [], "unmeasured", log)
    check_classes = classify(diagnostics(run.check_log), patterns, near)[0]
    if check_classes and run.check_exit != 0:
        return ShapeRow(shape, digest, run, check_classes, "refused", log)
    generate_classes = classify(diagnostics(generation.log if generation else ""), patterns, near)[0]
    if generation is None or generation.exit != 0 or generation.files == 0 or generate_classes:
        return ShapeRow(shape, digest, run, check_classes or generate_classes, "refused", log)
    return ShapeRow(shape, digest, run, [], "generates", log)


def fern_shape(shape: Shape, timeout: int, patterns: list[Template], near: list[Template]) -> ShapeRun:
    """`fern check` over a shape, then `fern generate` unless the check named a class, each output scrubbed."""
    return fern_document(shape.path, timeout, patterns, near)


def fern_document(document: Path, timeout: int, patterns: list[Template], near: list[Template]) -> ShapeRun:
    """`fern check` over a document, then `fern generate` unless the check named a class, each output scrubbed."""
    with tempfile.TemporaryDirectory(prefix="fern-refusals-shape-") as scratch:
        workspace = Path(scratch) / "fern"
        fern_workspace(document, workspace)
        status, output = fern_run(["fern", "check"], workspace, timeout)
        check_exit, check_log = stage_exit(status), scrub(output)
        assert check_exit is not None, status
        blocked = check_exit != 0 and classify(diagnostics(check_log), patterns, near)[0]
        if check_exit == "timeout" or blocked:
            return ShapeRun(check_exit, check_log, None)
        preview = Path(scratch) / "preview"
        status, output = fern_run(
            ["fern", "generate", "--group", "python-sdk", "--local", "--preview", "--output", str(preview), "--force"],
            workspace,
            timeout,
        )
        generate_exit = stage_exit(status)
        assert generate_exit is not None, status
        files = sum(1 for file in preview.rglob("*") if file.is_file()) if preview.is_dir() else 0
    return ShapeRun(check_exit, check_log, Generation(generate_exit, files, scrub(output)))


def shapes(args: argparse.Namespace) -> int:
    """Measure Fern on every committed probe and control shape of the named classes (all by default).

    `fern check`, then `fern generate` unless the check names a class, each
    shape's log written to `evaluation-logs/fern-<name>.log` (its first line
    naming the pair) and its verdict to `shapes.tsv`, which `check` holds to
    each shape's role: a probe Fern refuses, a control it generates from. A
    shape already measured at the pair over the same bytes is kept; the table
    is written after every shape, so a stopped run resumes.
    """
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    names = {row["class"] for row in classes}
    missing = [name for name in args.cls if name not in names]
    if missing:
        fail(f"no classes.tsv row for {', '.join(missing)}; add the row first")
    patterns, near = class_patterns(classes), finding_patterns(read_tsv(REGISTRY / "findings.tsv", FINDINGS_HEADER))
    every = class_shapes(classes)
    path = shapes_path()
    on_record = shape_records(path) if path.is_file() else {}
    current = {(shape.cls, shape.path.name) for shape in every}
    table = {key: row for key, row in on_record.items() if key in current}
    taken = 0
    for shape in every:
        if args.cls and shape.cls not in args.cls:
            continue
        digest = hashlib.sha256(shape.path.read_bytes()).hexdigest()
        log = shape_log(shape)
        # A shape renamed between probe and control keeps its bytes and its log,
        # so the measurement it already has is its own.
        kept = table.get((shape.cls, shape.path.name)) or next(
            (
                row
                for row in on_record.values()
                if row["class"] == shape.cls and row["digest"] == digest and row["log"] == rel(log)
            ),
            None,
        )
        recorded = read_shape_log(log.read_text(encoding="utf-8")) if log.is_file() else None
        if not args.again and kept and kept["digest"] == digest and kept["log"] == rel(log) and recorded:
            row = shape_row(shape, digest, recorded, patterns, near).cells()
            if row != kept:
                table[(shape.cls, shape.path.name)] = row
                write_shapes(path, table)
            continue
        run = fern_shape(shape, args.timeout, patterns, near)
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(shape_log_text(run), encoding="utf-8")
        table[(shape.cls, shape.path.name)] = shape_row(shape, digest, run, patterns, near).cells()
        write_shapes(path, table)
        taken += 1
    write_shapes(path, table)
    print(f"fern-refusals: {taken} shape(s) measured, {len(table)} on record")
    return 0


def shape_records(path: Path) -> dict[tuple[ClassId, str], ShapeCells]:
    """`shapes.tsv`'s rows by class and shape; a shape recorded twice is refused,
    never one of its measurements silently kept."""
    records: dict[tuple[ClassId, str], ShapeCells] = {}
    for row in read_tsv(path, SHAPES_HEADER):
        key = (row["class"], row["shape"])
        if key in records:
            fail(f"{rel(path)} records {row['shape']} of {row['class']} twice; delete both rows and rerun `shapes`")
        records[key] = ShapeCells(
            {
                "class": row["class"],
                "shape": row["shape"],
                "role": row["role"],
                "digest": row["digest"],
                "check_exit": row["check_exit"],
                "generate_exit": row["generate_exit"],
                "generate_files": row["generate_files"],
                "classes": row["classes"],
                "verdict": row["verdict"],
                "log": row["log"],
            }
        )
    return records


def write_shapes(path: Path, table: dict[tuple[ClassId, str], ShapeCells]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(tsv_text(SHAPES_HEADER, (table[key] for key in sorted(table))), encoding="utf-8")


def shape_problems() -> list[str]:
    """Every committed shape is measured at the pair over its own bytes, its
    `shapes.tsv` row is what its log derives, and Fern's verdict is its role's:
    a probe refused (its class's phrase or another's, as its evaluation
    explains), a control generated."""
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    patterns, near = class_patterns(classes), finding_patterns(read_tsv(REGISTRY / "findings.tsv", FINDINGS_HEADER))
    every = class_shapes(classes)
    path = shapes_path()
    if not path.is_file():
        return [f"{rel(path)} is missing; run `tools/fern-refusals/fern-refusals.py shapes`"] if every else []
    on_record = shape_records(path)
    unsettled = unsettled_pair_lines()
    problems = []
    for shape in every:
        row = on_record.pop((shape.cls, shape.path.name), None)
        again = f"run `tools/fern-refusals/fern-refusals.py shapes {shape.cls}`"
        digest = hashlib.sha256(shape.path.read_bytes()).hexdigest()
        if row is None or row["digest"] != digest or row["role"] != shape.role:
            problems.append(f"{rel(shape.path)}: not measured over these bytes; {again}")
            continue
        log = REPO / row["log"]
        recorded = read_shape_log(log.read_text(encoding="utf-8")) if log.is_file() else None
        historical = unsettled.get(shape.cls)
        if recorded is None and historical is not None and log.is_file():
            # A class not settled at the pair keeps the logs of the pair its
            # refusal record was taken at, as history (see `unsettled_problems`).
            recorded = read_shape_log(log.read_text(encoding="utf-8"), historical)
        if recorded is None:
            problems.append(
                f"{rel(shape.path)}: its log {row['log']} is not one `shapes` wrote at Fern CLI {FERN_CLI} with "
                f"fernapi/fern-python-sdk {FERN_PYTHON_SDK}; {again}"
            )
        elif (
            dict(shape_row(shape, digest, recorded, patterns, near).cells(), log=row["log"]) != row
            or Path(row["log"]).name != shape_log(shape).name
        ):
            problems.append(f"{rel(shape.path)}: shapes.tsv disagrees with its log {row['log']}; {again}")
        elif row["verdict"] == "unmeasured":
            continue
        elif shape.role == "probe" and row["verdict"] != "refused":
            problems.append(
                f"{rel(shape.path)}: Fern generates from the probe; make it a control and narrow crozier's "
                "detector to match"
            )
        elif shape.role == "control" and row["verdict"] != "generates":
            problems.append(
                f"{rel(shape.path)}: Fern refuses the control with {row['classes']}; make it a probe of the class "
                "that names it"
            )
    problems += [
        f"{rel(path)} names {shape} of {name}, which is not committed; rerun `shapes`"
        for name, shape in sorted(on_record)
    ]
    return problems


# A class whose probe Fern did not settle at the certified pair (each stage ran
# past its bound) records that in `unsettled.txt`, beside the refusal record
# kept from the pair it last settled at.
# The fields of an `unsettled.txt` and the reach a stage cut short by its bound
# must show (its trace starts a moment after the probe's timer, so it reads a few
# seconds under the bound, never far under): one declaration the e2e gate reads
# too, `docs/fern-refusals/unsettled-contract.json`.
# The fields `unsettled_problems` reads; the contract may order them, never drop one.
UNSETTLED_READ = frozenset(
    (
        "fern_cli_version",
        "fern_python_sdk_version",
        "check_exit",
        "check_seconds",
        "generate_exit",
        "generate_seconds",
        "bound_seconds",
        "reason",
        "follow_up",
    )
)


def unsettled_contract(path: Path) -> tuple[tuple[str, ...], float]:
    """The contract's fields (distinct, non-empty names, every one this script
    reads among them) and its reach (a finite fraction above zero, at most one);
    anything else fails naming the file."""
    where = rel(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        fail(f"{where} cannot be read: {error}; restore it from git")
    match data:
        case {"fields": [*fields], "reach": int() | float() as reach} if (
            not isinstance(reach, bool)
            and fields
            and all(isinstance(field, str) and field for field in fields)
            and len(set(fields)) == len(fields)
            and UNSETTLED_READ.issubset(fields)
            and 0 < reach <= 1
            and math.isfinite(reach)
        ):
            return tuple(fields), float(reach)
        case _:
            fail(
                f"{where} must hold `fields`, distinct non-empty names including {sorted(UNSETTLED_READ)}, and "
                "`reach`, a finite fraction above 0 and at most 1; restore it from git"
            )


UNSETTLED_FIELDS, UNSETTLED_REACH = unsettled_contract(REPO / "docs" / "fern-refusals" / "unsettled-contract.json")
SECONDS = re.compile(r"(0|[1-9][0-9]*)(\.[0-9]+)?")
RELEASE = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")


class Unsettled(NamedTuple):
    """A validated `unsettled.txt` (whose own pair is the certified one): the
    earlier pair its kept refusal record was settled at (`cli`, `sdk`), each
    stage's elapsed seconds at the certified pair, the bound, why, and the
    follow-up."""

    cli: str
    sdk: str
    check_seconds: float
    generate_seconds: float
    bound_seconds: float
    reason: str
    follow_up: str


def record_fields(path: Path) -> tuple[list[str], dict[str, str]]:
    """A `key: value` record's field names in order (a repeated one twice) and
    its values."""
    names, values = [], {}
    for line in path.read_text(encoding="utf-8").splitlines():
        name, _, value = line.partition(": ")
        names.append(name.removesuffix(":"))
        values[name.removesuffix(":")] = value
    return names, values


def unsettled_record(name: str) -> tuple[Unsettled | None, list[str]]:
    """The class `name`'s `unsettled.txt`, validated, and its problems. An
    unsettled record is never a silent pass: one missing or repeating a field,
    naming another pair, a stage that did not run to its bound, no reason or no
    follow-up, or beside a refusal record that is at the pair, or that names no
    release, is a problem and validates nothing."""
    path = REGISTRY / name / "unsettled.txt"
    where = f"docs/fern-refusals/{name}/unsettled.txt"
    names, fields = record_fields(path)
    if tuple(names) != UNSETTLED_FIELDS:
        return None, [f"{where} carries {names}; it carries exactly {list(UNSETTLED_FIELDS)}, once each, in order"]
    problems = []
    if (fields["fern_cli_version"], fields["fern_python_sdk_version"]) != (FERN_CLI, FERN_PYTHON_SDK):
        problems.append(
            f"{where} names Fern CLI {fields['fern_cli_version']} / fern-python-sdk "
            f"{fields['fern_python_sdk_version']}, not the certified pair {FERN_CLI} / {FERN_PYTHON_SDK}; "
            "re-run `probe` at the pair and settle the class, or record why it is still unsettled"
        )

    def seconds(text: str) -> float | None:
        value = float(text) if SECONDS.fullmatch(text) else None
        return value if value is not None and math.isfinite(value) else None

    bound = seconds(fields["bound_seconds"]) or 0.0
    if bound <= 0:
        problems.append(f"{where}: bound_seconds must be the probe's positive per-stage bound in seconds")
    for stage in ("check", "generate"):
        elapsed = seconds(fields[f"{stage}_seconds"])
        if fields[f"{stage}_exit"] != "timeout" or elapsed is None:
            problems.append(f"{where}: {stage}_exit must be `timeout` with {stage}_seconds its elapsed seconds")
        elif bound > 0 and elapsed < bound * UNSETTLED_REACH:
            problems.append(
                f"{where}: {stage}_seconds {fields[f'{stage}_seconds']} is short of the "
                f"{fields['bound_seconds']}-second bound; "
                "a stage the bound cut short runs to it"
            )
    for key in ("reason", "follow_up"):
        if not fields[key].strip():
            problems.append(f"{where}: {key} is empty; an unsettled class says why, and names its follow-up")
    record = REGISTRY / name / "fern-refusal.txt"
    recorded = record_fields(record)[1] if record.is_file() else {}
    kept = (recorded.get("fern_cli_version", ""), recorded.get("fern_python_sdk_version", ""))
    if not all(RELEASE.fullmatch(version) for version in kept):
        problems.append(f"{where}: the class has no fern-refusal.txt naming the pair it last settled at")
    elif kept == (FERN_CLI, FERN_PYTHON_SDK):
        problems.append(f"{where}: its refusal record is at the certified pair, so the class is settled; remove it")
    if problems:
        return None, problems
    return Unsettled(
        kept[0],
        kept[1],
        seconds(fields["check_seconds"]) or 0.0,
        seconds(fields["generate_seconds"]) or 0.0,
        bound,
        fields["reason"],
        fields["follow_up"],
    ), []


def unsettled_classes() -> tuple[dict[str, Unsettled], list[str]]:
    """Every class validly unsettled at the certified pair (its record naming the
    pair its kept refusal record was taken at), and every problem found."""
    valid, problems = {}, []
    for directory in sorted(path for path in REGISTRY.iterdir() if (path / "unsettled.txt").is_file()):
        record, found = unsettled_record(directory.name)
        problems += found
        if record is not None:
            valid[directory.name] = record
    return valid, problems


def unsettled_problems() -> list[str]:
    return unsettled_classes()[1]


def unsettled_pair_lines() -> dict[str, str]:
    """Each class validly unsettled at the certified pair, mapped to the first
    line of the logs taken at the pair its refusal record names."""
    return {
        name: f"fern-refusals: Fern CLI {record.cli}, fernapi/fern-python-sdk {record.sdk}\n"
        for name, record in unsettled_classes()[0].items()
    }


def dispositions_path() -> Path:
    return REGISTRY / "dispositions.tsv"


def sdk_evaluator() -> ModuleType:
    return _load("crozier_refusal_sdk_evaluation", Path(__file__).with_name("sdk_evaluation.py"))


def evaluate_sdk(args: argparse.Namespace) -> int:
    return sdk_evaluator().evaluate(args, REPO, FERN_CLI, FERN_PYTHON_SDK)


def verify_sdk(args: argparse.Namespace) -> int:
    return sdk_evaluator().verify(args, FERN_CLI, FERN_PYTHON_SDK)


def sdk_evaluation_schema(_args: argparse.Namespace) -> int:
    evaluator = sdk_evaluator()
    json.dump(
        {"$schema": "https://json-schema.org/draft/2020-12/schema", **evaluator.schema_for(evaluator.SdkEvaluation)},
        sys.stdout,
        indent=2,
        sort_keys=True,
    )
    sys.stdout.write("\n")
    return 0


def limitation_evidence_problems(row: DispositionRow) -> list[str]:
    """A generating exception needs this document's successful SDK evaluation
    and its matching entry in the new-limitations ledger. Never infer soundness
    merely from crozier's successful generation exit.
    """
    digest = row["document"]
    name = f"dispositions.tsv {digest}: fern-limitation"
    expected = f"docs/openapi-surface/fern-refusals/limitations/{digest}.json"
    if row["log"] != expected:
        return [f"{name} needs SDK evidence at {expected}"]
    try:
        evidence = json.loads((REPO / expected).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return [f"{name} cannot read SDK evidence: {error}"]
    problems = [
        f"{name}: {problem}"
        for problem in sdk_evaluator().validate_evaluation(evidence, digest, FERN_CLI, FERN_PYTHON_SDK)
    ]
    ledger = REPO / "docs/fern-limitations.md"
    try:
        section = ledger.read_text(encoding="utf-8").partition("## New limitations at the certified pair\n")[2]
    except OSError as error:
        return [*problems, f"{name} cannot read the new-limitations ledger: {error}"]
    citation = f"openapi-surface/fern-refusals/limitations/{digest}.json"
    matches = [line for line in section.splitlines() if line.startswith(f"| `{digest}` |") and f"]({citation})" in line]
    if len(matches) != 1:
        problems.append(f"{name} needs one matching new-limitations ledger entry linking its SDK evidence")
    return problems


class DispositionRow(TypedDict):
    """A `dispositions.tsv` row, its outcomes parsed; `None` and `[]` are `—`."""

    document: Digest
    crozier_class: ClassId
    disposition: Disposition
    representative: Digest
    reduction: str
    reduced_digest: Digest
    check_exit: StageExit | None
    generate_exit: StageExit | None
    classes: list[ClassId]
    log: str


def is_disposition(text: str) -> TypeGuard[Disposition]:
    return text in DISPOSITIONS


def disposition_row(cells: dict[str, str]) -> DispositionRow:
    """A row read from the table, every cell checked against what it may hold."""
    name = f"dispositions.tsv {cells['document']}"
    for field in ("document", "representative", "reduced_digest"):
        if not (DIGEST.fullmatch(cells[field]) or (field != "document" and cells[field] == EMPTY)):
            fail(f"{name}: {field} {cells[field]!r} is not a SHA-256 digest{'' if field == 'document' else ' or `—`'}")
    disposition = cells["disposition"]
    if not is_disposition(disposition):
        fail(f"{name}: disposition {disposition!r} is not one of {', '.join(DISPOSITIONS)}; restore it from git")

    def outcome(field: str) -> StageExit | None:
        text = cells[field]
        if text == EMPTY:
            return None
        parsed = stage_exit(text)
        if parsed is None:
            fail(f"{name}: {field} {text!r} is not an exit status, `timeout` or `—`; rerun `reduce`")
        return parsed

    return DispositionRow(
        document=cells["document"],
        crozier_class=cells["crozier_class"],
        disposition=disposition,
        representative=cells["representative"],
        reduction=cells["reduction"],
        reduced_digest=cells["reduced_digest"],
        check_exit=outcome("check_exit"),
        generate_exit=outcome("generate_exit"),
        classes=[] if cells["classes"] == EMPTY else cells["classes"].split(","),
        log=cells["log"],
    )


def disposition_text(row: DispositionRow) -> dict[str, str]:
    """A row as the table spells it."""
    return {
        "document": row["document"],
        "crozier_class": row["crozier_class"],
        "disposition": row["disposition"],
        "representative": row["representative"],
        "reduction": row["reduction"],
        "reduced_digest": row["reduced_digest"],
        "check_exit": EMPTY if row["check_exit"] is None else str(row["check_exit"]),
        "generate_exit": EMPTY if row["generate_exit"] is None else str(row["generate_exit"]),
        "classes": ",".join(row["classes"]) or EMPTY,
        "log": row["log"],
    }


def read_dispositions() -> list[DispositionRow]:
    path = dispositions_path()
    return [disposition_row(cells) for cells in read_tsv(path, DISPOSITIONS_HEADER)] if path.is_file() else []


def write_dispositions(rows: list[DispositionRow]) -> None:
    ordered = sorted(rows, key=lambda row: (row["crozier_class"], row["document"]))
    text = tsv_text(DISPOSITIONS_HEADER, [disposition_text(row) for row in ordered])
    dispositions_path().write_text(text, encoding="utf-8")


class Pointer(NamedTuple):
    """One JSON pointer of a reduction: as written, and its unescaped tokens."""

    written: str
    tokens: list[str]


def reduction_pointers(reduction: str) -> list[Pointer]:
    """A reduction's `;`-separated JSON pointers; fails on one that is not a
    pointer. `—` deletes nothing: the representative as it stands. A last token
    `*-a,b` names every member of its parent but `a` and `b`."""
    pointers: list[Pointer] = []
    for pointer in [] if reduction == EMPTY else reduction.split(";"):
        raw = pointer[1:].split("/")
        if not pointer.startswith("/") or not all(ESCAPED.fullmatch(token) for token in raw):
            fail(
                f"dispositions.tsv reduction {pointer!r} is not a JSON pointer; write each as `/a/b`, "
                "`;`-separated, with `~` only as `~0` and `/` as `~1`"
            )
        tokens = [token.replace("~1", "/").replace("~0", "~") for token in raw]
        pointers.append(Pointer(pointer, tokens))
    return pointers


# A document's or reduction's identity: the lower-hex SHA-256 of its bytes.
DIGEST = re.compile(r"[0-9a-f]{64}")
# A JSON pointer token as written: `~` only in its escapes `~0` and `~1` (RFC 6901).
ESCAPED = re.compile(r"(?:[^~]|~[01])*")
# A JSON pointer token naming a list member: a non-negative index, no sign, no leading zero.
INDEX = re.compile(r"0|[1-9][0-9]*")


def pointed(node: DocumentNode, pointer: Pointer) -> DocumentNode:
    """The node a pointer's leading tokens name: the parent of what it deletes."""
    for token in pointer.tokens[:-1]:
        match node:
            case dict() if token in node:
                node = node[token]
            case list() if INDEX.fullmatch(token) and int(token) < len(node):
                node = node[int(token)]
            case _:
                fail(f"dispositions.tsv reduction {pointer.written} names no node of the representative")
    return node


def delete(document: DocumentNode, pointer: Pointer) -> None:
    """Delete what one pointer names: a member, a list item, or, for `*-a,b`,
    every member of its parent but those it keeps."""
    last = pointer.tokens[-1]
    match pointed(document, pointer):
        case dict() as parent if last.startswith("*-"):
            kept = {key for key in last[2:].split(",") if key}
            if not kept <= parent.keys():
                fail(f"dispositions.tsv reduction {pointer.written} keeps a member the representative lacks")
            for key in [key for key in parent if key not in kept]:
                del parent[key]
        case dict() as parent if last in parent:
            del parent[last]
        case list() as parent if INDEX.fullmatch(last) and int(last) < len(parent):
            del parent[int(last)]
        case _:
            fail(f"dispositions.tsv reduction {pointer.written} names no node of the representative")


def yaml_module() -> Any:
    """PyYAML. The tool also runs under the host's `python3`
    (`just fern-refusals-measure`), so it is imported only where a YAML
    representative is reduced. Typed `Any`: PyYAML ships no type information
    and the workspace pins no stubs for it, so a module type would describe
    nothing the checker could hold its loader and dumper calls to."""
    try:
        import yaml
    except ImportError:
        fail("reducing a YAML document needs PyYAML; run `reduce` under the workspace's `uv run`, which installs it")
    return yaml


def load_yaml(text: str) -> DocumentNode:
    """`text` read as Fern's YAML 1.2 parser reads it where PyYAML's 1.1 would
    not: `true` and `false` alone are booleans, never `on` or `yes`, and the `=`
    value tag Jira's description writes is a string."""
    yaml = yaml_module()

    class Loader(yaml.SafeLoader):
        pass

    boolean = "tag:yaml.org,2002:bool"
    Loader.yaml_implicit_resolvers = {
        first: [(tag, pattern) for tag, pattern in resolvers if tag != boolean]
        for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
    }
    Loader.add_implicit_resolver(boolean, re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"), list("tTfF"))
    Loader.add_constructor("tag:yaml.org,2002:value", lambda loader, node: loader.construct_scalar(node))
    return yaml.load(text, Loader=Loader)


def reduced(data: bytes, suffix: str, reduction: str) -> bytes:
    """The document `data` with each node the reduction points at deleted, in
    its own format: a YAML one stays YAML, so a plain timestamp stays plain."""
    text = data.decode("utf-8")
    json_document = suffix == ".json"
    document = json.loads(text) if json_document else load_yaml(text)
    for pointer in reduction_pointers(reduction):
        delete(document, pointer)
    if json_document:
        return (json.dumps(document, ensure_ascii=False) + "\n").encode("utf-8")
    return yaml_module().safe_dump(document, sort_keys=False, allow_unicode=True, width=1 << 30).encode("utf-8")


def reduction_log(reduced_digest: str) -> Path:
    return EVIDENCE / "reductions" / f"{reduced_digest}.log"


class Reduction(NamedTuple):
    """A `dispositions.tsv` row's reduction, derived before Fern runs over it."""

    index: int
    inputs: tuple[Digest, str]
    text: bytes
    digest: Digest


class ReductionLog(NamedTuple):
    """A reduction's log: the representative and reduction it was taken from, and Fern's run."""

    representative: Digest
    reduction: str
    run: ShapeRun


# A reduction log's first line, naming its inputs; the shape log's text follows.
REDUCTION_LINE = re.compile(r"fern-refusals: reduction of (?P<representative>[0-9a-f]{64}): (?P<reduction>[^\n]+)\n")


def reduction_log_text(representative: str, reduction: str, run: ShapeRun) -> str:
    return f"fern-refusals: reduction of {representative}: {reduction}\n" + shape_log_text(run)


def read_reduction_log(text: str) -> ReductionLog | None:
    """The inputs and run a reduction log records, or `None` when it is not one `reduce` wrote at the pair."""
    named = REDUCTION_LINE.match(text)
    run = read_shape_log(text[named.end() :]) if named else None
    if named is None or run is None:
        return None
    return ReductionLog(named["representative"], named["reduction"], run)


class ReductionVerdict(NamedTuple):
    """What a reduction's run shows about crozier's class, and the classes and findings Fern named."""

    disposition: Disposition
    named: list[ClassId]


def disposition_of(
    crozier_class: str, run: ShapeRun, patterns: list[Template], near: list[Template]
) -> ReductionVerdict:
    """`masked` where Fern names crozier's class, `reported-other` where its
    check names another class or a check-only finding, `over-broad` where its
    check names neither, and `unmeasured` where a stage ran past the bound."""
    if run.check_exit == "timeout" or (run.generation and run.generation.exit == "timeout"):
        return ReductionVerdict("unmeasured", [])
    named: set[str] = set()
    checked: set[str] = set()
    for stage, log in (("check", run.check_log), ("generate", run.generation.log if run.generation else "")):
        carried, found, _unmatched = classify(diagnostics(log), patterns, near)
        named |= {*carried, *found}
        if stage == "check" and run.check_exit != 0:
            checked = {*carried, *found}
    if crozier_class in named:
        return ReductionVerdict("masked", sorted(named))
    return ReductionVerdict("reported-other" if checked else "over-broad", sorted(named))


def disposition_cells(
    row: DispositionRow, reduced_digest: str, run: ShapeRun, patterns: list[Template], near: list[Template]
) -> DispositionRow:
    verdict = disposition_of(row["crozier_class"], run, patterns, near)
    relation: Disposition = verdict.disposition
    if (
        row["disposition"] == "both-refuse"
        and verdict.disposition == "over-broad"
        and run.check_exit == 0
        and run.generation is not None
        and run.generation.exit != 0
    ):
        relation = "both-refuse"
    return DispositionRow(
        document=row["document"],
        crozier_class=row["crozier_class"],
        disposition=relation,
        representative=row["representative"],
        reduction=row["reduction"],
        reduced_digest=reduced_digest,
        check_exit=run.check_exit,
        generate_exit=run.generation.exit if run.generation else None,
        classes=verdict.named,
        log=rel(reduction_log(reduced_digest)),
    )


def reduce(args: argparse.Namespace) -> int:
    """Measure Fern, one run at a time, on each `dispositions.tsv` row's reduced
    representative, writing its log and the row's derived cells. A reduction
    already measured at the pair over the same bytes is kept."""
    rows = read_dispositions()
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    patterns, near = class_patterns(classes), finding_patterns(read_tsv(REGISTRY / "findings.tsv", FINDINGS_HEADER))
    entries = {entry["digest"]: entry for entry in population() if entry["digest"]}
    measured = read_measurements()
    for entry in population():
        digest = measured.get(entry["key"], {}).get("digest")
        if digest:
            entries.setdefault(digest, entry)
    fetcher: Fetcher | None = None
    # Every row's reduced bytes first: one log per reduced document names the
    # one input pair it came from, so a pair sharing it is refused before Fern runs.
    reductions: list[Reduction] = []
    provenance: dict[Digest, tuple[Digest, str]] = {}
    for index, row in enumerate(rows):
        if row["representative"] == EMPTY or row["disposition"] == "fern-limitation":
            continue
        entry = entries.get(row["representative"])
        if entry is None:
            fail(f"dispositions.tsv: representative {row['representative']} is no population document")
        fetcher = fetcher or Fetcher([REPO / ".local", *args.root])
        located: Entry = {**entry, "digest": row["representative"]}
        data, reason = fetcher.get(located)
        if data is None:
            fail(f"cannot read representative {row['representative']}: {reason}")
        inputs = (row["representative"], row["reduction"])
        text = reduced(data, suffix_of(entry["locator"]), row["reduction"])
        digest = hashlib.sha256(text).hexdigest()
        if provenance.setdefault(digest, inputs) != inputs:
            fail(shared_reduction(digest, provenance[digest], inputs))
        reductions.append(Reduction(index, inputs, text, digest))
    runs: dict[str, ShapeRun] = {}
    taken = 0
    for index, inputs, text, digest in reductions:
        row = rows[index]
        log = reduction_log(digest)
        found = read_reduction_log(log.read_text(encoding="utf-8")) if log.is_file() else None
        # A log of these bytes from other inputs names other provenance: take it again.
        recorded = found.run if found and (found.representative, found.reduction) == inputs else None
        run = runs.get(digest) or (None if args.again else recorded)
        if run is None:
            with tempfile.TemporaryDirectory(prefix="fern-refusals-reduced-") as scratch:
                document = Path(scratch) / "openapi.json"
                document.write_bytes(text)
                run = fern_document(document, args.timeout, patterns, near)
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_text(reduction_log_text(*inputs, run), encoding="utf-8")
            taken += 1
        runs[digest] = run
        rows[index] = disposition_cells(row, digest, run, patterns, near)
        write_dispositions(rows)
    write_dispositions(rows)
    print(f"fern-refusals: {taken} reduction(s) measured, {len(rows)} disposition(s) on record")
    return 0


def shared_reduction(digest: Digest, first: tuple[Digest, str], second: tuple[Digest, str]) -> str:
    """Why two rows' inputs cannot share one reduced document: its one log names one pair."""
    return (
        f"dispositions.tsv: reduced document {digest} comes from representative {first[0]} reduced by "
        f"{first[1]!r} and from {second[0]} reduced by {second[1]!r}; give the rows one representative and "
        "reduction, or reduce one of them further"
    )


def disposition_problems(documents: dict[str, dict[str, str]] | None = None) -> list[str]:
    """Every `dispositions.tsv` row against the registry and its own log: its
    document is refused (one of `documents`, by default `documents.tsv`'s), its
    class is one the document does not carry, a `generate-stage` row is one by
    the classes' stages, and every other row is what its reduction's log at the
    pair derives."""
    path = dispositions_path()
    if not path.is_file():
        return []
    classes = read_tsv(REGISTRY / "classes.tsv", CLASSES_HEADER)
    stages = {row["class"]: row["fern_stage"] for row in classes}
    patterns, near = class_patterns(classes), finding_patterns(read_tsv(REGISTRY / "findings.tsv", FINDINGS_HEADER))
    if documents is None:
        documents = {row["digest"]: row for row in read_tsv(REGISTRY / "documents.tsv", DOCUMENTS_HEADER)}
    rows = read_dispositions()
    problems = []
    if [(row["crozier_class"], row["document"]) for row in rows] != sorted(
        {(row["crozier_class"], row["document"]) for row in rows}
    ):
        problems.append("dispositions.tsv: rows are sorted by crozier_class then document, no pair twice")
    again = "run `tools/fern-refusals/fern-refusals.py reduce`"
    provenance: dict[Digest, tuple[Digest, str]] = {}
    for row in rows:
        if row["representative"] != EMPTY and row["reduced_digest"] != EMPTY:
            inputs = (row["representative"], row["reduction"])
            first = provenance.setdefault(row["reduced_digest"], inputs)
            if first != inputs:
                problems.append(shared_reduction(row["reduced_digest"], first, inputs))
    for row in rows:
        name = f"dispositions.tsv {row['document']}"
        document = documents.get(row["document"])
        if document is None:
            problems.append(f"{name}: no documents.tsv row; drop the disposition")
            continue
        if row["disposition"] == "fern-limitation":
            text = disposition_text(row)
            if (
                row["crozier_class"] != EMPTY
                or row["representative"] != row["document"]
                or any(text[field] != EMPTY for field in DISPOSITIONS_HEADER[4:9])
                or document["crozier_exit"] != "0"
                or document["crozier_strict_exit"] != "0"
                or not document["crozier_files"].isdigit()
                or int(document["crozier_files"]) == 0
            ):
                problems.append(
                    f"{name}: fern-limitation requires generation in both modes, no crozier class or reduction"
                )
            problems += limitation_evidence_problems(row)
            continue
        if row["crozier_class"] not in stages or row["crozier_class"] in document["classes"].split(","):
            problems.append(f"{name}: {row['crozier_class']} is no class, or one the document carries")
            continue
        if row["disposition"] == "both-refuse" and (
            row["crozier_class"] != "path-parameter-unreferenced"
            or stages[row["crozier_class"]] != "check"
            or document["fern_stage"] != "generate"
            or document["crozier_strict_exit"] != "1"
        ):
            problems.append(
                f"{name}: both-refuse requires Fern generation refusal and crozier's invalid OpenAPI path-parameter refusal"
            )
        if row["representative"] == EMPTY:
            stage = stages[row["crozier_class"]] == "generate" and document["fern_stage"] == "check"
            text = disposition_text(row)
            blank = all(text[field] == EMPTY for field in DISPOSITIONS_HEADER[4:])
            if row["disposition"] != "generate-stage" or not stage or not blank:
                problems.append(
                    f"{name}: with no representative, a disposition is `generate-stage`, for a class only "
                    "`fern generate` reports on a document Fern's check stopped, every other cell `—`"
                )
            continue
        log = REPO / row["log"]
        recorded = read_reduction_log(log.read_text(encoding="utf-8")) if log.is_file() else None
        if recorded is None or log != reduction_log(row["reduced_digest"]):
            problems.append(
                f"{name}: its log {row['log']} is not one `reduce` wrote at Fern CLI {FERN_CLI} with "
                f"fernapi/fern-python-sdk {FERN_PYTHON_SDK}; {again}"
            )
        elif (recorded.representative, recorded.reduction) != (row["representative"], row["reduction"]):
            problems.append(
                f"{name}: its log {row['log']} was taken from representative {recorded.representative} reduced by "
                f"{recorded.reduction!r}, not the row's; {again}"
            )
        elif disposition_cells(row, row["reduced_digest"], recorded.run, patterns, near) != row:
            problems.append(f"{name}: the row disagrees with its log {row['log']}; {again}")
    return problems


def stray_reduction_logs() -> list[str]:
    """Every reduction log no `dispositions.tsv` row names."""
    named = {row["log"] for row in read_dispositions()}
    stray = sorted(rel(log) for log in (EVIDENCE / "reductions").glob("*.log") if rel(log) not in named)
    return [f"{log}: no dispositions.tsv row names this reduction; delete it" for log in stray]


def positive(text: str) -> int:
    """A worker count or a timeout: an integer of at least one."""
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError(f"{text} is not a positive integer")
    return value


def nonnegative(text: str) -> int:
    """An integer of at least zero: `--limit`'s, where 0 means no limit, or
    `--per-class`'s, where 0 samples nothing."""
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError(f"{text} is not a non-negative integer")
    return value


def main(argv: list[str] | None = None) -> int:
    signal.signal(signal.SIGTERM, terminated)
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("select", help="print the selected population").set_defaults(run=select)
    e = sub.add_parser(
        "evaluate-sdk", help="produce a linked SDK evaluation with crozier, a wheel and a fresh installation"
    )
    e.add_argument("--document", type=Path, required=True)
    e.add_argument("--crozier", type=Path, default=REPO / "target/debug/crozier")
    e.add_argument(
        "--work-dir", type=Path, required=True, help="a new directory retaining the SDK, wheel, environments and logs"
    )
    e.add_argument("--output", type=Path, help="evidence JSON (default: the document's limitations evidence path)")
    e.add_argument("--timeout", type=positive, default=600, help="seconds per command")
    e.set_defaults(run=evaluate_sdk)
    v = sub.add_parser("check-sdk-evaluation", help="validate the versioned artifact chain against its source document")
    v.add_argument("evidence", type=Path)
    v.add_argument("--document", type=Path, required=True)
    v.set_defaults(run=verify_sdk)
    sub.add_parser(
        "sdk-evaluation-schema", help="print the JSON Schema derived from the SDK evaluation types"
    ).set_defaults(run=sdk_evaluation_schema)
    m = sub.add_parser("measure", help="fetch, run Fern and crozier, record measurements.jsonl")
    m.add_argument("--jobs", type=positive, default=6, help="how many Fern runs at once")
    m.add_argument("--crozier-jobs", type=positive, default=0, help="how many crozier runs at once (default: --jobs)")
    m.add_argument("--timeout", type=positive, default=3600)
    m.add_argument("--limit", type=nonnegative, default=0)
    m.add_argument("--again", action="store_true", help="re-measure documents already on record")
    m.add_argument(
        "--crozier-again",
        action="store_true",
        help="retake crozier's --fern-strict verdict on every retrievable document (after crozier changes)",
    )
    m.add_argument(
        "--root",
        type=Path,
        action="append",
        default=[],
        help="another directory whose files may supply a document by digest",
    )
    m.set_defaults(run=measure)
    p = sub.add_parser("probe", help="measure Fern on classes' probes and write their fern-refusal.txt")
    p.add_argument("cls", nargs="+", metavar="CLASS")
    p.add_argument("--jobs", type=positive, default=6)
    # A string default goes through `positive` too, so a malformed override is a usage error.
    p.add_argument("--timeout", type=positive, default=os.environ.get("CROZIER_FERN_REFUSALS_PROBE_TIMEOUT", "900"))
    p.add_argument(
        "--changes",
        type=Path,
        help="write each probe that no longer reproduces its recorded refusal here, as JSON lines",
    )
    p.set_defaults(run=probe)
    f = sub.add_parser("finding", help="measure Fern on findings' probes and record their exits")
    f.add_argument("name", nargs="+", metavar="FINDING")
    f.add_argument("--jobs", type=positive, default=6)
    f.add_argument("--timeout", type=positive, default=900)
    f.set_defaults(run=finding)
    s = sub.add_parser("shapes", help="measure Fern on classes' probe and control shapes into shapes.tsv")
    s.add_argument("cls", nargs="*", metavar="CLASS", help="the classes whose shapes to measure (default: every one)")
    s.add_argument("--again", action="store_true", help="re-measure shapes already on record at the pair")
    s.add_argument("--timeout", type=positive, default=1800)
    s.set_defaults(run=shapes)
    c = sub.add_parser("confirm", help="sample each class's real documents through fern generate")
    c.add_argument("--per-class", type=nonnegative, default=3)
    c.add_argument("--jobs", type=positive, default=6)
    c.add_argument("--timeout", type=positive, default=3600)
    c.set_defaults(run=confirm)
    r = sub.add_parser("reduce", help="measure Fern on each disposition's reduced representative")
    r.add_argument("--again", action="store_true", help="re-measure reductions already on record at the pair")
    r.add_argument("--timeout", type=positive, default=1800)
    r.add_argument("--root", type=Path, action="append", default=[], help="a directory supplying documents by digest")
    r.set_defaults(run=reduce)
    sub.add_parser("build", help="rewrite the tables from the committed inputs").set_defaults(run=build)
    sub.add_parser("check", help="fail when the tables drift from the inputs").set_defaults(run=check)
    args = parser.parse_args(argv)
    with FERN_HOLD:
        return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
