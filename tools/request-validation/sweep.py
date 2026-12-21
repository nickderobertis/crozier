#!/usr/bin/env python3
"""The golden request-validation sweep: every documented call of a registered
golden's SDK, sent to a Prism mock of the golden's document with request
validation on.

    python tools/request-validation/sweep.py --goldens all --modes registered \\
        --mock-security stripped --output <directory>

`--goldens`        `all`, or registered golden names (comma or space separated).
                   A registered golden is a `tests/fixtures/<name>/` directory
                   holding an `expected/` tree.
`--modes`          `registered`: each golden in every enum mode it is registered
                   in (`python-enums` always, `literals` where the golden has an
                   `expected-literals/` tree).
`--mock-security`  required. `original` serves the document's security as written;
                   `stripped` removes the root and per-operation `security` from
                   the MOCK copy only, so a call the mock would refuse for
                   authentication reaches parameter and body validation. The SDK
                   is always generated from the original committed source.
`--output`         a directory that is absent or empty. It receives:

  calls.jsonl      one record per documented call, in documented-call order
                   (`CALL_FIELDS` below is the record, declared here once;
                   each violation is `VIOLATION_FIELDS`)
  summary.tsv      one row per golden and mode, and a `total` row: counts of the
                   records above, one column per outcome
  rejections.tsv   one row per golden and operation with a rejected call, in the
                   columns of docs/byte-match-ledger-measurements/
                   golden-request-validation.tsv; attribution columns read `-`
  run.json         the record contract's version (`CONTRACT_VERSION`), the
                   Prism version served, the invocation, each golden's source
                   document with its SHA-256, what each served copy changed,
                   how many times its mock was started (`mock_starts`) and why
                   none could serve, where none could (`mock_failure`)

`--mock-start-seconds` (default 400) bounds one Prism start; `--jobs` (default 1)
sweeps that many goldens at once. Neither changes a record.

Processes. Every process the sweep starts (each Prism, through whatever wrapper
starts it, each generation and each driver) runs in a process group of its own,
and the sweep stops the whole group: once a golden is swept, when a mock fails to
start, and when the sweep is cancelled (SIGINT, SIGTERM or SIGHUP). It sends
SIGTERM, waits up to `STOP_SECONDS` for every member to exit, then sends SIGKILL,
so no server outlives the sweep that started it.

A documented call is a fenced Python snippet of the SDK's generated
`reference.md`: a root-client call `client.<method>(...)` or a grouped one
`client.<group>[.<group>...].<method>(...)`. Every one gets exactly one record. A
golden whose SDK cannot be generated still gets one `harness-error` record per
documented call, so no call is silently absent.

Driving (`_drive.py`). Each call's client is pointed at the mock: its `base_url`,
or, for a client whose constructor takes none, an `environment` whose every URL
is the mock's. A redirect the mock answers is its answer, and is not followed.
Each request is recorded whole before it is sent. When the mock leaves a request
unanswered (it died, or its reply is no HTTP response), the mock is stopped and a
fresh one serves the calls after that one. A golden whose mock cannot be served
is still driven, with each request recorded and answered locally, unsent.

Judges (`judged_by`). Prism judges each request it answered. A request it did not
answer, or that no mock could be served for, is judged by the offline full-schema
validator `OFFLINE_VALIDATOR` from the recorded request, against the committed
source: its rejection is a violation of severity `Error` (`offline` transport),
a schema no value satisfies too, and a `pattern` it cannot evaluate a `Warning`.
A call that sent no request, or whose request the validator cannot read the
schema of, has no judge and is a `harness-error` whose `error` says why.

Outcomes. A request violation is reported in the mock's `sl-violations` header
(Prism's transport when the operation declares a response for the status it
answers with) or in a generated `application/problem+json` body (its transport
otherwise), each with the severity the mock gave it, kept as written. Prism
refuses a request exactly when one of its violations has a severity in
`REJECTING_SEVERITIES`; a lower one (a deprecated parameter's `Warning`) is
reported beside a normal answer. A generated problem that says the request does
not fit the document and lists no violation (`REQUEST_PROBLEMS`) is that refusal
itself, recorded as one violation of severity `Error`.

`rejected`: the judge reported a request violation of a rejecting severity.
`accepted-with-warnings`: the judge reported request violations, none of a
rejecting severity. `accepted`: the judge reported none; a violation on the
`response` location is the mock validating its own answer, and what the SDK then
made of that answer (a stream it answered as JSON included) is not this
measurement. `sdk-error`: the SDK raised before any request left.
`harness-error`: the measurement itself failed. Only `rejected` counts as a
rejection.

Exit status: 0 when every documented call was measured, 3 when the sweep
completed but holds a `harness-error` record, 1 when a precondition failed (the
message names the next action), 2 for an invalid invocation, and 128 + N when
signal N cancelled it, once every process it started has stopped.
"""

from __future__ import annotations

import argparse
import ast
import base64
import contextlib
import csv
import functools
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from types import ModuleType
from typing import IO, TYPE_CHECKING, ClassVar, Final, Literal, NamedTuple, Protocol, TypedDict, get_args
from urllib.parse import unquote

import httpx
import yaml

if TYPE_CHECKING:
    # The driver's record of a call, which crosses to this process as JSON: the
    # driver runs in a child interpreter, so only its types are imported here.
    from _drive import Exchange, Observation

ROOT = Path(__file__).resolve().parents[2]
DRIVE = Path(__file__).resolve().parent / "_drive.py"
LIVE_CONFTEST = Path("tests/live_e2e/conftest.py")
FIXTURES = Path("tests/fixtures")
GENERATOR_SETTINGS = "fern-generator-config.txt"
GENERATOR_SETTINGS_FIELDS = ("audiences", "audience_strict", "client_class_name", "extra_fields", "organization")

MODES = ("python-enums", "literals")
MOCK_SECURITY = ("original", "stripped")
# The version of the record contract below; `run.json` states it. 2 added each
# violation's `severity` and the `accepted-with-warnings` outcome. 3 added
# `judged_by`, the `offline` transport, and verdicts on requests the mock did
# not answer, judged by the offline validator.
CONTRACT_VERSION = 3
OUTCOMES = ("accepted", "accepted-with-warnings", "rejected", "sdk-error", "harness-error")
VIOLATION_TRANSPORTS = ("none", "sl-violations", "problem+json", "both", "offline")
# Who reached a call's verdict: the Prism mock, the offline full-schema
# validator (`OFFLINE_VALIDATOR`) for a request the mock did not answer, or
# nobody (an `sdk-error` or `harness-error`).
Judge = Literal["prism", "offline-full-schema", "none"]
JUDGES: tuple[Judge, ...] = get_args(Judge)
PRISM: Final[Judge] = "prism"
OFFLINE: Final[Judge] = "offline-full-schema"
NO_JUDGE: Final[Judge] = "none"
OFFLINE_VALIDATOR = Path("tests/support/worked_calls_validate.py")
# The base URL a golden whose mock cannot be served is driven at: nothing is
# sent there, each request is recorded and answered locally.
OFFLINE_BASE_URL = "http://127.0.0.1:9"
# The severities with which Prism refuses a request (`DiagnosticSeverity.Error`,
# which it writes by name); `Warning`, `Information` and `Hint` it reports
# beside a normal answer.
REJECTING_SEVERITIES = frozenset({"Error"})
# How long a stopped process group has to exit after SIGTERM before SIGKILL.
STOP_SECONDS = 10.0
CALL_FIELDS = (
    "golden",
    "mode",
    "operation",
    "call",
    "mock_security",
    "outcome",
    "judged_by",
    "violation_transport",
    "violations",
    "error",
)
VIOLATION_FIELDS = ("location", "pointer", "message", "severity")


class Violation(TypedDict):
    """One violation of a record's `violations`: `VIOLATION_FIELDS`, in order."""

    location: str
    pointer: str
    message: str
    severity: str


SUMMARY_COLUMNS = (
    "golden",
    "mode",
    "mock_security",
    "endpoints",
    "calls",
    "accepted",
    "rejected",
    "sdk_errors",
    "harness_errors",
    "accepted_with_warnings",
)
PUBLISHED_RECORD = Path("docs/byte-match-ledger-measurements/golden-request-validation.tsv")
PUBLISHED_COLUMNS = (
    "gap_id",
    "golden",
    "category",
    "calls",
    "keywords",
    "same_as_pair",
    "example",
    "cause",
    "pointer",
    "departure",
    "finished_rejected",
    "classification",
)
HTTP_METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")
# Prism's generated problems that say the REQUEST does not fit the document and
# carry no `validation` list of their own.
REQUEST_PROBLEMS = frozenset(
    {"UNAUTHORIZED", "NO_PATH_MATCHED_ERROR", "NO_METHOD_MATCHED_ERROR", "INVALID_CONTENT_TYPE", "NOT_ACCEPTABLE"}
)
_FENCE = re.compile(r"```python\n(.*?)```", re.DOTALL)


class SweepError(Exception):
    """A precondition the sweep cannot run without; its text names the next action."""


class SweepCancelled(Exception):
    """A signal cancelled the sweep; every process it started has been stopped."""

    def __init__(self, signum: int) -> None:
        super().__init__(f"cancelled by signal {signum}")
        self.signum = signum


def rejecting(violation: Violation) -> bool:
    return violation["severity"] in REJECTING_SEVERITIES


def check_record(record: object) -> list[str]:
    """Every way `record` departs from the `calls.jsonl` contract; empty when it holds."""
    if not isinstance(record, dict) or tuple(record) != CALL_FIELDS:
        return [f"fields are {list(record) if isinstance(record, dict) else record!r}, not {list(CALL_FIELDS)}"]
    problems = []
    for key in ("golden", "operation"):
        if not isinstance(record[key], str) or not record[key]:
            problems.append(f"{key} is not a non-empty string")
    for key, allowed in (
        ("mode", MODES),
        ("mock_security", MOCK_SECURITY),
        ("outcome", OUTCOMES),
        ("judged_by", JUDGES),
        ("violation_transport", VIOLATION_TRANSPORTS),
    ):
        if record[key] not in allowed:
            problems.append(f"{key} is {record[key]!r}, not one of {list(allowed)}")
    if not isinstance(record["call"], int) or isinstance(record["call"], bool) or record["call"] < 1:
        problems.append("call is not a positive integer")
    violations = record["violations"]
    if not isinstance(violations, list):
        problems.append("violations is not a list")
        violations = []
    for violation in violations:
        if (
            not isinstance(violation, dict)
            or tuple(violation) != VIOLATION_FIELDS
            or violation["location"] != "request"
            or not all(isinstance(violation[key], str) for key in VIOLATION_FIELDS)
        ):
            problems.append(f"violation {violation!r} is not {list(VIOLATION_FIELDS)} with location `request`")
            violations = []
            break
    reported = record["outcome"] in ("rejected", "accepted-with-warnings")
    if reported != bool(violations) or reported != (record["violation_transport"] != "none"):
        problems.append(
            "violations and violation_transport are set exactly when the outcome is rejected or accepted-with-warnings"
        )
    if violations and (record["outcome"] == "rejected") != any(rejecting(violation) for violation in violations):
        problems.append(
            f"the outcome is rejected exactly when a violation's severity is one of {sorted(REJECTING_SEVERITIES)}"
        )
    errored = record["outcome"] in ("sdk-error", "harness-error")
    if errored != isinstance(record["error"], str) or (not errored and record["error"] is not None):
        problems.append("error is a string for an error outcome and null otherwise")
    if errored != (record["judged_by"] == NO_JUDGE):
        problems.append(f"judged_by is {NO_JUDGE!r} exactly for an error outcome")
    if record["violation_transport"] == "offline" and record["judged_by"] != OFFLINE:
        problems.append(f"only a call judged by {OFFLINE!r} has its violations from the offline transport")
    return problems


@dataclass(frozen=True)
class Golden:
    """One registered golden and the naming flags its SDK is generated with."""

    name: str
    package_name: str
    project_name: str
    audiences: tuple[str, ...]
    audience_strict: bool
    client_class_name: str | None
    extra_fields: str | None
    modes: tuple[str, ...]

    def generate_args(self, spec: Path, out: Path, mode: str) -> list[str]:
        args = ["generate", "--spec", str(spec), "--output", str(out)]
        args += ["--package-name", self.package_name, "--project-name", self.project_name]
        for audience in self.audiences:
            args += ["--audience", audience]
        if self.audience_strict:
            args.append("--audience-strict")
        if self.client_class_name:
            args += ["--client-class-name", self.client_class_name]
        if self.extra_fields:
            args += ["--extra-fields", self.extra_fields]
        return [*args, "--enum-type", mode]


def registered_goldens(root: Path) -> dict[str, Golden]:
    """Every golden with a committed tree: a fixture directory holding `expected/`.

    Its modes are the trees it has. Its generation flags are its row of the
    fixtures' generator-settings table, the same row its Fern golden was
    generated with; a fixture with no row uses the scaffold defaults.
    """
    fixtures = root / FIXTURES
    settings: dict[str, list[str]] = {}
    table = fixtures / GENERATOR_SETTINGS
    if table.is_file():
        for number, line in enumerate(table.read_text(encoding="utf-8").splitlines(), 1):
            if not line or line.startswith("#"):
                continue
            name, *cells = line.split("|")
            if name in settings or len(cells) > len(GENERATOR_SETTINGS_FIELDS):
                raise SweepError(f"{table}:{number}: a duplicate or over-long row for `{name}`; restore the table")
            settings[name] = cells + [""] * (len(GENERATOR_SETTINGS_FIELDS) - len(cells))
    goldens: dict[str, Golden] = {}
    for tree in sorted(fixtures.glob("*/expected")):
        name = tree.parent.name
        audiences, strict, client_class_name, extra_fields, organization = settings.get(name, ["", "false", "", "", ""])
        if organization:
            raise SweepError(
                f"golden `{name}` is generated under the organization `{organization}`, whose package naming "
                f"the sweep does not derive; teach `registered_goldens` that row of {table}"
            )
        goldens[name] = Golden(
            name=name,
            package_name="fern",
            project_name="default_package_name",
            audiences=tuple(audience for audience in audiences.split(",") if audience),
            audience_strict=strict == "true",
            client_class_name=client_class_name or None,
            extra_fields=extra_fields or None,
            modes=tuple(
                mode
                for mode, kept in zip(MODES, ("expected", "expected-literals"), strict=True)
                if (tree.parent / kept).is_dir()
            ),
        )
    if not goldens:
        raise SweepError(f"no golden tree under {fixtures}; run the sweep from a crozier checkout")
    return goldens


@dataclass(frozen=True)
class Call:
    """One documented call: its 1-based place in the reference and what it names."""

    ordinal: int
    path: tuple[str, ...]
    source: str
    call_line: int
    worked: bool


def documented_calls(reference_text: str) -> list[Call]:
    """Every fenced Python snippet of a `reference.md`, in the order it documents them.

    A snippet with no `client.` call line is still returned, with an empty path,
    so that it is recorded as unmeasured instead of dropped.
    """
    calls = []
    for ordinal, block in enumerate(_FENCE.findall(reference_text), 1):
        lines = block.splitlines()
        call_line = next((index for index, line in enumerate(lines) if line.startswith("client.")), None)
        path: tuple[str, ...] = ()
        if call_line is not None:
            path = tuple(lines[call_line].split("(", 1)[0].split(".")[1:])
        calls.append(
            Call(
                ordinal=ordinal,
                path=path,
                source=block,
                call_line=call_line or 0,
                worked="client = " in block,
            )
        )
    return calls


@functools.lru_cache(maxsize=256)
def _sync_class_methods(module: Path) -> dict[str, ast.FunctionDef]:
    """The methods of the synchronous client classes in `module` (async ones follow them)."""
    try:
        tree = ast.parse(module.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, ValueError):
        return {}
    methods: dict[str, ast.FunctionDef] = {}
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and not node.name.startswith("Async"):
            for member in node.body:
                if isinstance(member, ast.FunctionDef):
                    methods.setdefault(member.name, member)
    return methods


def _sync_class_method(module: Path, method: str) -> ast.FunctionDef | None:
    return _sync_class_methods(module).get(method)


def _group_directory(directory: Path, group: str) -> Path:
    """Where a sub-client lives: the module its parent's accessor imports it from."""
    accessor = _sync_class_method(directory / "client.py", group)
    if accessor is not None:
        for node in ast.walk(accessor):
            if isinstance(node, ast.ImportFrom) and node.level == 1 and (node.module or "").endswith(".client"):
                return directory.joinpath(*(node.module or "").split(".")[:-1])
    # A reference can spell a group as no accessor does (`client._.method`,
    # `client.⚠️_group.method`): the call cannot run, but the module the name
    # was derived from still says which operation it documents.
    plain = re.sub(r"\W", "", group).strip("_")
    return directory / plain if plain else directory


def sdk_operation(package: Path, path: tuple[str, ...]) -> tuple[str, str] | None:
    """`(METHOD, path template)` the SDK sends for a documented call, read from its
    raw client's source, with each path parameter as `{}`. Static, so a call that
    could not be made still names its operation."""
    if not path:
        return None
    directory = package
    for group in path[:-1]:
        directory = _group_directory(directory, group)
    method = _sync_class_method(directory / "raw_client.py", path[-1])
    if method is None:
        return None
    for node in ast.walk(method):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
            continue
        keywords = {keyword.arg: keyword.value for keyword in node.keywords}
        verb = keywords.get("method")
        if node.func.attr not in ("request", "stream") or not isinstance(verb, ast.Constant):
            continue
        template = ""
        if node.args:
            first = node.args[0]
            if isinstance(first, ast.Constant) and isinstance(first.value, str):
                template = first.value
            elif isinstance(first, ast.JoinedStr):
                template = "".join(
                    str(value.value) if isinstance(value, ast.Constant) else "{}" for value in first.values
                )
            else:
                return None
        return str(verb.value).upper(), template
    return None


def _segments(path: str) -> list[str]:
    return [re.sub(r"\{[^}]*\}", "{}", segment) for segment in path.strip("/").split("/")]


def document_operation(document: object, verb: str, template: str | None, sent_path: str | None) -> str | None:
    """The document's `METHOD /path` for an SDK path template, or for the concrete
    path of a request that was sent; the first documented path that fits."""
    paths = document.get("paths") if isinstance(document, dict) else None
    if not isinstance(paths, dict):
        return None
    for path, item in paths.items():
        if not isinstance(path, str):
            continue
        # A path item held in another file is not read: any method may be there.
        if isinstance(item, dict) and "$ref" not in item and verb.lower() not in item:
            continue
        if template is not None and _segments(path) == _segments(template):
            return f"{verb} {path}"
        if template is None and sent_path is not None:
            pattern = "/".join("[^/]+" if "{}" in segment else re.escape(segment) for segment in _segments(path))
            if re.fullmatch(pattern, sent_path.strip("/")):
                return f"{verb} {path}"
    return None


def call_operation(document: object, resolved: tuple[str, str] | None, observation: Observation | None) -> str | None:
    """A call's `METHOD /path`: the document's spelling of what the SDK's source
    sends, or failing that of the first request the call was seen to send."""
    if resolved is not None:
        verb, template = resolved
        return document_operation(document, verb, template, None) or f"{verb} /{template.lstrip('/')}"
    for exchange in (observation or {}).get("exchanges") or []:
        verb, sent = exchange["method"], exchange["path"]
        return document_operation(document, verb, None, sent) or f"{verb} {sent}"
    return None


class _DocumentLoader(yaml.SafeLoader):
    """YAML as an OpenAPI reader takes it: no timestamps, and only `true`/`false`
    are booleans, so a `no:` key or a date-shaped example survives a rewrite."""


_DocumentLoader.yaml_implicit_resolvers = {
    key: [
        (tag, pattern)
        for tag, pattern in resolvers
        if tag not in ("tag:yaml.org,2002:timestamp", "tag:yaml.org,2002:bool")
    ]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
_DocumentLoader.add_implicit_resolver(
    "tag:yaml.org,2002:bool", re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"), list("tTfF")
)


def load_document(path: Path) -> object:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    # `_DocumentLoader` is a SafeLoader: it constructs no arbitrary object.
    return yaml.load(text, Loader=_DocumentLoader)  # noqa: S506


def _resolves(document: object, pointer: str) -> bool:
    node = document
    for token in pointer.split("/")[1:] if pointer else []:
        key = unquote(token).replace("~1", "/").replace("~0", "~")
        if isinstance(node, dict):
            matches = [candidate for candidate in node if str(candidate) == key]
            if not matches:
                return False
            node = node[matches[0]]
        elif isinstance(node, list) and key.isdigit() and int(key) < len(node):
            node = node[int(key)]
        else:
            return False
    return True


def _dangling(document: object, base: Path, reference: object) -> bool:
    """Whether a `$ref` names nothing Prism could load: a missing internal
    pointer, or a sibling file the committed source does not hold."""
    if not isinstance(reference, str) or re.match(r"[A-Za-z][A-Za-z0-9+.-]*://", reference):
        return False
    target, _, pointer = reference.partition("#")
    if not target:
        return not _resolves(document, pointer)
    return not (base / unquote(target)).is_file()


def empty_dangling_references(document: object, base: Path) -> list[str]:
    """Rewrite `document` in place so that Prism can serve it, and say what moved.

    crozier and Fern generate from a document whose `$ref` names nothing; Prism
    refuses the whole document. A dangling reference becomes `{}` (any value), or
    is dropped where it is a path item, a parameter or a named example, so every
    operation the document does define is still validated.
    """
    changes: list[str] = []

    def is_dangling(node: object) -> bool:
        return isinstance(node, dict) and "$ref" in node and _dangling(document, base, node["$ref"])

    def walk(node: object, trail: tuple[str, ...]) -> None:
        if isinstance(node, dict):
            for key in list(node):
                child = node[key]
                if is_dangling(child):
                    where = "/".join((*trail, str(key)))
                    if trail == ("paths",) or (trail and trail[-1] == "examples"):
                        del node[key]
                        changes.append(f"dropped {where} -> {child['$ref']}")
                    else:
                        node[key] = {}
                        changes.append(f"emptied {where} -> {child['$ref']}")
                else:
                    walk(child, (*trail, str(key)))
        elif isinstance(node, list):
            kept = []
            for index, child in enumerate(node):
                if is_dangling(child):
                    where = "/".join((*trail, str(index)))
                    if trail and trail[-1] == "parameters":
                        changes.append(f"dropped {where} -> {child['$ref']}")
                        continue
                    changes.append(f"emptied {where} -> {child['$ref']}")
                    child = {}
                else:
                    walk(child, (*trail, str(index)))
                kept.append(child)
            node[:] = kept

    walk(document, ())
    return changes


def _strip_path_item(item: object) -> int:
    removed = 0
    if isinstance(item, dict):
        for verb in HTTP_METHODS:
            operation = item.get(verb)
            if isinstance(operation, dict) and operation.pop("security", None) is not None:
                removed += 1
    return removed


def strip_security(document: object, root_document: Path) -> list[str]:
    """Remove every security requirement from the mock copy at `root_document`:
    the root's, each operation's, and those of a path item held in a sibling
    file (which is rewritten in the copy). Scheme definitions stay."""
    changes: list[str] = []
    if not isinstance(document, dict):
        return changes
    if document.pop("security", None) is not None:
        changes.append("removed the root security requirement")
    removed = 0
    siblings: dict[Path, tuple[object, list[str]]] = {}
    paths = document.get("paths")
    for item in paths.values() if isinstance(paths, dict) else []:
        removed += _strip_path_item(item)
        reference = item.get("$ref") if isinstance(item, dict) else None
        if not isinstance(reference, str) or reference.startswith("#") or "://" in reference:
            continue
        target, _, pointer = reference.partition("#")
        sibling = (root_document.parent / unquote(target)).resolve()
        if not sibling.is_file():
            continue
        if sibling not in siblings:
            siblings[sibling] = (load_document(sibling), [])
        node = siblings[sibling][0]
        for token in pointer.split("/")[1:] if pointer else []:
            key = unquote(token).replace("~1", "/").replace("~0", "~")
            node = node.get(key) if isinstance(node, dict) else None
        if _strip_path_item(node):
            siblings[sibling][1].append(reference)
    if removed:
        changes.append(f"removed the security requirement of {removed} operation(s)")
    for sibling, (content, references) in siblings.items():
        if references:
            sibling.write_text(json.dumps(content, default=str), encoding="utf-8")
            changes.append(f"removed operation security in {sibling.name} ({len(references)} path item(s))")
    return changes


def prepare_mock_document(mock_root: Path, mock_security: str) -> tuple[object, list[str]]:
    """Apply the mock-only changes to the copy at `mock_root`; the parsed document
    and the list of what changed. An unchanged copy keeps its committed bytes."""
    document = load_document(mock_root)
    changes = strip_security(document, mock_root) if mock_security == "stripped" else []
    changes += empty_dangling_references(document, mock_root.parent)
    if changes:
        # JSON is YAML, so the copy keeps the name its `$ref`s and Prism expect.
        mock_root.write_text(json.dumps(document, default=str), encoding="utf-8")
    return document, changes


def header_violations(header: str | None) -> list[Violation]:
    """The request violations of an `sl-violations` header.

    Past a size Prism prefixes the list with `Too many violations! ` and cuts it
    off mid-entry, so the entries are read one at a time and the cut one is left.
    Raises `ValueError` for a header that holds no entry at all: a response that
    carries violations nobody could read is not an accepted call.
    """
    if not header:
        return []
    start = header.find("[")
    entries: list[object] = []
    position = start + 1
    decoder = json.JSONDecoder()
    while start >= 0:
        while position < len(header) and header[position] in ", \t":
            position += 1
        if position >= len(header) or header[position] == "]":
            break
        try:
            entry, position = decoder.raw_decode(header, position)
        except ValueError:
            break
        entries.append(entry)
    if not entries and header.strip() != "[]":
        raise ValueError(f"the sl-violations header holds no readable entry: {header[:120]!r}")
    return _request_violations(entries, located=True)


def problem_violations(body: str | None) -> list[Violation]:
    """The request violations of a generated `application/problem+json` body: its
    `validation` list (request input, so it names no `request` location), or the
    problem itself when its type says the request does not fit the document."""
    if not body:
        return []
    try:
        problem = json.loads(body)
    except ValueError:
        return []
    if not isinstance(problem, dict):
        return []
    listed = _request_violations(problem.get("validation"), located=False)
    kind = str(problem.get("type", "")).rpartition("#")[2]
    if not listed and kind in REQUEST_PROBLEMS:
        # The refusal itself: Prism raises it for a validation of severity
        # `Error`, which this problem does not list.
        return [{"location": "request", "pointer": "", "message": str(problem.get("title", kind)), "severity": "Error"}]
    return listed


def _request_violations(entries: object, *, located: bool) -> list[Violation]:
    violations = []
    for entry in entries if isinstance(entries, list) else []:
        if not isinstance(entry, dict):
            continue
        location = [str(part) for part in entry.get("location") or []]
        if located:
            if location[:1] != ["request"]:
                continue
            location = location[1:]
        violation = Violation(
            location="request",
            pointer="".join(f"/{part}" for part in location),
            message=str(entry.get("message", "")),
            severity=str(entry.get("severity", "")),
        )
        if violation not in violations:
            violations.append(violation)
    return violations


class Verdict(NamedTuple):
    """One call's verdict: the record fields `classify` decides."""

    outcome: str
    judged_by: Judge
    violation_transport: str
    violations: list[Violation]
    error: str | None


class OfflineJudgement(NamedTuple):
    """What the offline validator found in a call's recorded requests: their
    violations, or (`unavailable`) why it cannot judge them."""

    violations: list[Violation]
    unavailable: str | None


class RequestJudge(Protocol):
    """What `classify` asks of the validator judging requests the mock did not answer."""

    def judge(self, exchanges: list[Exchange], signature: list[str] | None) -> OfflineJudgement: ...


def classify(observation: Observation | None, missing: str, judge: RequestJudge | None = None) -> Verdict:
    """`(outcome, judged_by, violation_transport, violations, error)` for one
    call's observation; `missing` says why there is none when the driver
    recorded none, and why the mock answered nothing when it was not served.

    Prism judges each request it answered. A request it did not answer (it died,
    or replied with what is no HTTP response, or was never served) is judged by
    `judge`, the offline validator, from the request the driver recorded. What
    the SDK raised once every request had its verdict is not this measurement.
    """
    if observation is None:
        return Verdict("harness-error", NO_JUDGE, "none", [], missing)
    exchanges = observation.get("exchanges") or []
    warned: tuple[str, list[Violation]] | None = None
    for exchange in exchanges:
        if not exchange.get("answered", True):
            continue
        try:
            in_header = header_violations(exchange.get("sl_violations"))
        except ValueError as error:
            return Verdict("harness-error", NO_JUDGE, "none", [], str(error))
        in_body = problem_violations(exchange.get("problem"))
        if in_header or in_body:
            transport = "both" if in_header and in_body else "sl-violations" if in_header else "problem+json"
            violations = in_header + [item for item in in_body if item not in in_header]
            if any(rejecting(violation) for violation in violations):
                return Verdict("rejected", PRISM, transport, violations, None)
            warned = warned or (transport, violations)
    unjudged = [exchange for exchange in exchanges if not exchange.get("answered", True)]
    if unjudged:
        why = unjudged[0].get("failure") or missing or "the mock did not answer"
        if judge is None:
            return Verdict(
                "harness-error", NO_JUDGE, "none", [], f"Prism gave no verdict ({why}) and no offline validator ran"
            )
        found, unavailable = judge.judge(unjudged, observation.get("signature"))
        if unavailable is not None:
            return Verdict(
                "harness-error",
                NO_JUDGE,
                "none",
                [],
                f"Prism gave no verdict ({why}), and the offline validator cannot judge the request: {unavailable}",
            )
        violations = [*(warned[1] if warned else []), *found]
        transport = "offline" if found else warned[0] if warned else "none"
        if any(rejecting(violation) for violation in violations):
            return Verdict("rejected", OFFLINE, transport, violations, None)
        if violations:
            return Verdict("accepted-with-warnings", OFFLINE, transport, violations, None)
        return Verdict("accepted", OFFLINE, "none", [], None)
    if exchanges and warned is not None:
        return Verdict("accepted-with-warnings", PRISM, warned[0], warned[1], None)
    if exchanges:
        return Verdict("accepted", PRISM, "none", [], None)
    raised = observation.get("raised")
    if observation.get("side") == "harness":
        return Verdict("harness-error", NO_JUDGE, "none", [], f"no request was sent, so nothing can judge it: {raised}")
    if raised:
        return Verdict("sdk-error", NO_JUDGE, "none", [], str(raised))
    return Verdict("harness-error", NO_JUDGE, "none", [], "the documented call sent no request to the mock")


# Where an offline rejection points: the parameter it names, or the body.
_OFFLINE_PARAMETER = re.compile(r"^(?:required )?(path|query|header|cookie) parameter (['\"])(.*?)\2")


def _offline_pointer(message: str) -> str:
    named = _OFFLINE_PARAMETER.match(message)
    if named:
        return f"/{named.group(1)}/{named.group(3)}"
    if message.startswith(("body ", "the required request body")):
        return "/body"
    return ""


class OfflineJudge:
    """The offline full-schema validator (`OFFLINE_VALIDATOR`) over one golden's
    committed source, read once, when a request first needs it."""

    _module: ClassVar[ModuleType | None] = None
    _lock: ClassVar[threading.Lock] = threading.Lock()

    def __init__(self, root: Path, spec: Path, scrubbed: list[tuple[str, str]]) -> None:
        self.root = root
        self.spec = spec
        self.scrubbed = scrubbed
        self.document: object = None
        self.unreadable: str | None = None

    @classmethod
    def validator(cls, root: Path) -> ModuleType:
        with cls._lock:
            if cls._module is None:
                path = root / OFFLINE_VALIDATOR
                spec = importlib.util.spec_from_file_location("worked_calls_validate", path)
                if spec is None or spec.loader is None:
                    raise SweepError(f"cannot load {path}; restore it with git checkout")
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                cls._module = module
            return cls._module

    def judge(self, exchanges: list[Exchange], signature: list[str] | None) -> OfflineJudgement:
        """The violations the validator finds in the recorded requests, or why
        it cannot judge them."""
        validator = self.validator(self.root)
        if self.document is None and self.unreadable is None:
            try:
                self.document = validator.Document(self.spec)
            except (Exception, SystemExit) as error:
                self.unreadable = f"it cannot read the document: {error}"
        if self.unreadable is not None:
            return OfflineJudgement([], self.unreadable)
        violations: list[Violation] = []
        for exchange in exchanges:
            request = httpx.Request(
                exchange["method"],
                exchange["url"],
                headers=[(name, value) for name, value in exchange["headers"]],
                content=base64.b64decode(exchange["body"]),
            )
            found = validator.Rejections()
            try:
                label = validator.validate_request(self.document, request, "", found, [], signature)
            except Exception as error:
                return OfflineJudgement([], f"it failed on the request: {type(error).__name__}: {error}")
            unavailable = [finding for finding in found.findings if finding.kind == validator.UNAVAILABLE]
            if unavailable:
                return OfflineJudgement([], _scrub(unavailable[0].line, self.scrubbed))
            # A rejection reads ` METHOD /path: SUBJECT: REASON`; another
            # result `KIND:  METHOD /path: SUBJECT: REASON`.
            lines = [("", line, "Error") for line in found]
            for finding in found.findings:
                severity = {validator.UNSATISFIABLE: "Error", validator.UNSUPPORTED_PATTERN: "Warning"}.get(
                    finding.kind
                )
                if severity is not None:
                    lines.append((f"{finding.kind}: ", finding.line.removeprefix(f"{finding.kind}: "), severity))
            for kind, line, severity in lines:
                subject = line.strip()
                for prefix in (f"{label}: ", ": "):
                    subject = subject.removeprefix(prefix)
                violation = Violation(
                    location="request",
                    pointer=_offline_pointer(subject),
                    message=_scrub(kind + subject, self.scrubbed),
                    severity=severity,
                )
                if violation not in violations:
                    violations.append(violation)
        return OfflineJudgement(violations, None)


class Owned:
    """Every process group the sweep has started and not yet stopped, and
    whether a signal has cancelled the sweep. A group started once the sweep is
    cancelled is stopped at once."""

    lock: ClassVar[threading.Lock] = threading.Lock()
    groups: ClassVar[set[int]] = set()
    cancelled: ClassVar[int | None] = None

    @classmethod
    def start(
        cls, command: list[str], cwd: Path | None = None, stdout: IO[str] | int | None = None, stderr: int | None = None
    ) -> subprocess.Popen[str]:
        """`subprocess.Popen(command)`, as text, in a process group of its own, owned."""
        process = subprocess.Popen(
            command, cwd=cwd, stdout=stdout, stderr=stderr, text=True, encoding="utf-8", start_new_session=True
        )
        with cls.lock:
            cls.groups.add(process.pid)
            cancelled = cls.cancelled
        if cancelled is not None:
            stop_group(process)
            raise SweepCancelled(cancelled)
        return process

    @classmethod
    def check(cls) -> None:
        if cls.cancelled is not None:
            raise SweepCancelled(cls.cancelled)

    @classmethod
    def cancel(cls, signum: int) -> None:
        """Mark the sweep cancelled and stop every group it owns."""
        with cls.lock:
            cls.cancelled = signum
            groups = list(cls.groups)
        for group in groups:
            _signal_group(group, signal.SIGTERM)
        deadline = time.monotonic() + STOP_SECONDS
        while any(_group_alive(group) for group in groups) and time.monotonic() < deadline:
            time.sleep(0.1)
        for group in groups:
            _signal_group(group, signal.SIGKILL)


def _signal_group(group: int, signum: int) -> None:
    with contextlib.suppress(ProcessLookupError, PermissionError):
        os.killpg(group, signum)


def _group_alive(group: int) -> bool:
    try:
        os.killpg(group, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def stop_group(process: subprocess.Popen[str]) -> None:
    """Stop `process` and every process of its group: SIGTERM, up to
    `STOP_SECONDS` for all of them to exit, then SIGKILL. The leader is reaped,
    and the group is no longer owned."""
    group = process.pid
    _signal_group(group, signal.SIGTERM)
    deadline = time.monotonic() + STOP_SECONDS
    while time.monotonic() < deadline:
        if process.poll() is not None and not _group_alive(group):
            break
        time.sleep(0.1)
    if _group_alive(group):
        _signal_group(group, signal.SIGKILL)
    with contextlib.suppress(subprocess.TimeoutExpired):
        process.wait(timeout=STOP_SECONDS)
    with Owned.lock:
        Owned.groups.discard(group)


def run_owned(
    command: list[str], timeout: float | None = None, cwd: Path | None = None
) -> subprocess.CompletedProcess[str]:
    """`subprocess.run(command, capture_output=True, text=True)` in an owned
    process group, stopped whole when it times out, finishes or is cancelled."""
    process = Owned.start(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        stdout, stderr = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        stop_group(process)
        raise
    finally:
        if process.returncode is None or _group_alive(process.pid):
            stop_group(process)
        else:
            with Owned.lock:
                Owned.groups.discard(process.pid)
    Owned.check()
    return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)


def pinned_prism_package(root: Path) -> str:
    """The Prism the live suite pins; that assignment is the single source."""
    source = root / LIVE_CONFTEST
    try:
        found = re.search(r'^PRISM_PKG = "([^"]+)"', source.read_text(encoding="utf-8"), re.MULTILINE)
    except OSError as error:
        raise SweepError(f"cannot read the Prism pin in {source}: {error}; restore it with git checkout") from error
    if found is None:
        raise SweepError(f'{source} assigns no PRISM_PKG; restore its `PRISM_PKG = "…"` line')
    return found.group(1)


def prism_command(root: Path) -> tuple[list[str], str]:
    """The command that runs the pinned Prism, and the version it reports."""
    package = pinned_prism_package(root)
    pinned = package.rpartition("@")[2]
    if shutil.which("prism"):
        command = ["prism"]
    elif shutil.which("npx"):
        command = ["npx", "-y", package]
    else:
        raise SweepError(f"neither prism nor npx is on PATH; install Node 18+ or `npm install -g {package}`")
    try:
        result = run_owned([*command, "--version"], timeout=300)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise SweepError(f"`{' '.join(command)} --version` did not run: {error}; install {package}") from error
    version = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else ""
    if result.returncode != 0 or version != pinned:
        raise SweepError(
            f"`{' '.join(command)} --version` reports {version or result.stderr.strip()!r}, not the pinned {pinned}; "
            f"`npm install -g {package}` (the pin is PRISM_PKG in {LIVE_CONFTEST})"
        )
    return command, version


def crozier_binary(root: Path) -> str:
    """`CROZIER_BIN` when set, otherwise a release build of this tree."""
    explicit = os.environ.get("CROZIER_BIN")
    if explicit:
        if not Path(explicit).is_file():
            raise SweepError(f"CROZIER_BIN names {explicit}, which is not a file; unset it or build that binary")
        return str(Path(explicit).resolve())
    result = run_owned(["cargo", "build", "--release", "--locked", "--bin", "crozier"], cwd=root)
    if result.returncode != 0:
        raise SweepError(f"building the release crozier failed; fix the build, then re-run:\n{result.stderr.strip()}")
    return str(root / "target" / "release" / "crozier")


def load_corpus_sources(root: Path) -> ModuleType:
    path = root / "tools" / "corpus" / "corpus_sources.py"
    if str(path.parent) not in sys.path:
        sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("corpus_sources", path)
    if spec is None or spec.loader is None:
        raise SweepError(f"cannot load {path}; restore it with git checkout")
    module = importlib.util.module_from_spec(spec)
    sys.modules["corpus_sources"] = module
    spec.loader.exec_module(module)
    return module


def _free_port() -> int:
    with contextlib.closing(socket.socket()) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


@dataclass
class Mock:
    """A running Prism, or the reason there is none."""

    process: subprocess.Popen | None = None
    base_url: str = ""
    failure: str | None = None

    def stop(self) -> None:
        """Stop the mock's whole process group: a wrapper (`npx`) and the
        server it started alike."""
        if self.process is not None:
            stop_group(self.process)


def start_mock(prism: list[str], document: Path, log: Path, seconds: float) -> Mock:
    """Serve `document` with request validation on (Prism's default) and seeded
    dynamic responses, as the live suite does. A mock that does not listen is
    stopped, with every process it started, before its failure is returned."""
    port = _free_port()
    with open(log, "w", encoding="utf-8") as stream:
        try:
            process = Owned.start(
                [*prism, "mock", "-p", str(port), "-h", "127.0.0.1", "-d", "--seed", "1", document.name],
                cwd=document.parent,
                stdout=stream,
                stderr=subprocess.STDOUT,
            )
        except OSError as error:
            return Mock(failure=f"Prism did not start: {error}")
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if Owned.cancelled is not None:
            stop_group(process)
            raise SweepCancelled(Owned.cancelled)
        if process.poll() is not None:
            stop_group(process)
            return Mock(failure=f"Prism exited {process.returncode} before listening: {_last_line(log)}")
        with contextlib.closing(socket.socket()) as sock:
            sock.settimeout(1.0)
            if sock.connect_ex(("127.0.0.1", port)) == 0:
                return Mock(process=process, base_url=f"http://127.0.0.1:{port}")
        time.sleep(0.2)
    mock = Mock(process=process)
    mock.stop()
    return Mock(failure=f"Prism did not listen within {seconds:g} s: {_last_line(log)}")


def _last_line(log: Path) -> str:
    lines = [line.strip() for line in log.read_text(encoding="utf-8", errors="replace").splitlines() if line.strip()]
    # Prism colours its log; the codes are not part of the diagnostic.
    return re.sub(r"\x1b\[[0-9;]*m", "", lines[-1]) if lines else "no output"


def drive_calls(
    calls: list[Call], sdk_src: Path, base_url: str, work: Path, batch: int, offline: bool
) -> tuple[dict[int, Observation], str]:
    """Run `_drive.py` over `calls` (`offline`: sending nothing, each request
    answered locally); each call's observation by ordinal, and why a call has
    none when the driver stopped early."""
    listing = work / f"calls-{batch}.json"
    observed = work / f"observations-{batch}.jsonl"
    listing.write_text(
        json.dumps(
            [
                {
                    "call": call.ordinal,
                    "path": list(call.path),
                    "source": call.source,
                    "call_line": call.call_line,
                    "worked": call.worked,
                }
                for call in calls
            ]
        ),
        encoding="utf-8",
    )
    stopped = "the driver recorded no observation for this call"
    try:
        result = run_owned(
            [
                sys.executable,
                str(DRIVE),
                str(sdk_src),
                str(listing),
                base_url,
                str(observed),
                *(["--offline"] if offline else []),
            ],
            timeout=600 + 60 * len(calls),
        )
        if result.returncode != 0:
            tail = (result.stderr.strip().splitlines() or ["no output"])[-1]
            stopped = f"the driver exited {result.returncode}: {tail}"
    except subprocess.TimeoutExpired:
        stopped = "the driver did not finish within its bound"
    observations: dict[int, Observation] = {}
    if observed.is_file():
        for number, line in enumerate(observed.read_text(encoding="utf-8").splitlines(), 1):
            try:
                call, observation = read_observation(line)
            except ValueError as error:
                # A driver killed mid-write leaves its last line cut short.
                stopped = f"the driver's observation {number} is unreadable ({error})"
                break
            observations[call] = observation
    return observations, stopped


_OPTIONAL_TEXT = (str, type(None))
# Each field of a recorded exchange, and the types its JSON value may take.
_EXCHANGE_FIELDS: dict[str, tuple[type, ...]] = {
    "method": (str,),
    "path": (str,),
    "url": (str,),
    "headers": (list,),
    "body": (str,),
    "answered": (bool,),
    "status": (int, type(None)),
    "sl_violations": _OPTIONAL_TEXT,
    "problem": _OPTIONAL_TEXT,
    "failure": _OPTIONAL_TEXT,
}
_EXCHANGE_FLAGS = ("to_mock", "refused")


def read_observation(line: str) -> tuple[int, Observation]:
    """One line `_drive.py` wrote: the call's ordinal and its observation,
    checked against the shape the driver declares, or `ValueError` saying
    where it departs from it."""
    try:
        entry = json.loads(line)
    except ValueError as error:
        raise ValueError(f"not JSON: {error}") from None
    if not isinstance(entry, dict):
        raise ValueError("not a JSON object")
    call = entry.get("call")
    if not isinstance(call, int) or isinstance(call, bool):
        raise ValueError(f"its call is {call!r}, not an ordinal")
    exchanges = entry.get("exchanges")
    if not isinstance(exchanges, list):
        raise ValueError(f"call {call}: its exchanges are no list")
    for index, exchange in enumerate(exchanges):
        if not isinstance(exchange, dict):
            raise ValueError(f"call {call}: exchange {index} is no object")
        for name, types in _EXCHANGE_FIELDS.items():
            if not isinstance(exchange.get(name), types) or (bool not in types and isinstance(exchange[name], bool)):
                raise ValueError(f"call {call}: exchange {index} has no valid {name!r}")
        if not all(
            isinstance(pair, list) and len(pair) == 2 and all(isinstance(part, str) for part in pair)
            for pair in exchange["headers"]
        ):
            raise ValueError(f"call {call}: exchange {index} has a header that is no [name, value] pair")
        for flag in _EXCHANGE_FLAGS:
            if flag in exchange and not isinstance(exchange[flag], bool):
                raise ValueError(f"call {call}: exchange {index} has no valid {flag!r}")
    if not isinstance(entry.get("raised"), _OPTIONAL_TEXT):
        raise ValueError(f"call {call}: what it raised is no text")
    if entry.get("side") not in ("harness", "sdk", None):
        raise ValueError(f"call {call}: its side {entry.get('side')!r} is neither harness nor sdk")
    signature = entry.get("signature")
    if signature is not None and not (isinstance(signature, list) and all(isinstance(name, str) for name in signature)):
        raise ValueError(f"call {call}: its signature is no list of names")
    observation: Observation = {
        "exchanges": exchanges,
        "raised": entry.get("raised"),
        "side": entry.get("side"),
        "signature": signature,
    }
    return call, observation


def _unanswered(observation: Observation) -> bool:
    """Whether a request the call sent the mock got no answer from it."""
    return any(
        not exchange.get("answered", True) and exchange.get("to_mock", True)
        for exchange in observation.get("exchanges") or []
    )


def _refused(observation: Observation) -> bool:
    """Whether the mock refused the call's connection: it was gone before the
    request reached it."""
    return any(exchange.get("refused") for exchange in observation.get("exchanges") or [])


@dataclass
class GoldenResult:
    records: list[dict] = field(default_factory=list)
    document: dict[str, object] = field(default_factory=dict)
    mock_starts: int = 0
    mock_failure: str | None = None


def _harness_record(golden: Golden, mode: str, mock_security: str, call: int, operation: str, error: str) -> dict:
    return dict(
        zip(
            CALL_FIELDS,
            (golden.name, mode, operation, call, mock_security, "harness-error", NO_JUDGE, "none", [], error),
            strict=True,
        )
    )


def _scrub(text: str, replacements: list[tuple[str, str]]) -> str:
    """A diagnostic with what differs between two runs of one input removed: the
    mock's port, the scratch directory and object addresses."""
    for old, new in replacements:
        if old:
            text = text.replace(old, new)
    return re.sub(r"0x[0-9a-fA-F]{6,}", "0x…", text)


def sweep_golden(
    root: Path,
    golden: Golden,
    mock_security: str,
    crozier: str,
    prism: list[str],
    work: Path,
    mock_start_seconds: float,
    sources: ModuleType,
) -> GoldenResult:
    """Every record of one golden, in each of its modes."""
    Owned.check()
    result = GoldenResult()
    work.mkdir(parents=True)
    try:
        spec = Path(sources.prepare(root, golden.name, work / "source"))
    except Exception as error:
        spec = None
        source_failure = f"the committed source could not be staged: {error}"
    mock: Mock | None = None
    document: object = None
    if spec is not None:
        staged = (work / "source") in spec.parents
        relative = spec.relative_to(work / "source") if staged else Path(spec.name)
        result.document = {
            "golden": golden.name,
            "document": relative.as_posix() if staged else spec.relative_to(root).as_posix(),
            "sha256": hashlib.sha256(spec.read_bytes()).hexdigest(),
            "modes": list(golden.modes),
        }
        mock_dir = work / "mock"
        if staged:
            shutil.copytree(work / "source", mock_dir)
        else:
            mock_dir.mkdir()
            shutil.copyfile(spec, mock_dir / spec.name)
        try:
            document, changes = prepare_mock_document(mock_dir / relative, mock_security)
            result.document["served_changes"] = changes
        except Exception as error:
            mock = Mock(failure=f"the mock copy could not be prepared: {type(error).__name__}: {error}")
    else:
        result.document = {"golden": golden.name, "document": None, "sha256": None, "modes": list(golden.modes)}
    scrubbed = [(str(work), "<work>"), (OFFLINE_BASE_URL, "<mock>")]
    judge = OfflineJudge(root, spec, scrubbed) if spec is not None else None
    try:
        for mode in golden.modes:
            Owned.check()
            sdk = work / mode / "sdk"
            generation_failure = None
            if spec is None:
                generation_failure = source_failure
            else:
                generated = run_owned([crozier, *golden.generate_args(spec, sdk, mode)], cwd=work)
                if generated.returncode != 0:
                    tail = (generated.stderr.strip().splitlines() or ["no output"])[-1]
                    generation_failure = f"crozier generate exited {generated.returncode}: {tail}"
            # With no generated SDK the committed golden still says which calls
            # are documented, so each is recorded as unmeasured.
            tree = sdk
            if generation_failure is not None:
                overlay = root / FIXTURES / golden.name / "expected-literals"
                tree = (
                    overlay
                    if mode == "literals" and (overlay / "reference.md").is_file()
                    else overlay.parent / "expected"
                )
            reference = tree / "reference.md"
            calls = documented_calls(reference.read_text(encoding="utf-8")) if reference.is_file() else []
            package = (sdk if generation_failure is None else root / FIXTURES / golden.name / "expected") / "src"
            package = package.joinpath(*golden.package_name.split("."))
            static = {call.ordinal: sdk_operation(package, call.path) for call in calls}

            observations: dict[int, Observation] = {}
            missing = generation_failure
            if missing is None and calls:
                drive_work = work / mode / "drive"
                drive_work.mkdir(parents=True)
                pending = list(calls)
                batch = 0
                while pending:
                    batch += 1
                    if mock is None:
                        mock = start_mock(prism, mock_dir / relative, work / "prism.log", mock_start_seconds)
                        result.mock_starts += 1
                        scrubbed.append((mock.base_url, "<mock>"))
                    if mock.failure is not None:
                        # No mock to judge them: each request is recorded unsent,
                        # and the offline validator judges it.
                        missing = _scrub(mock.failure, scrubbed)
                        result.mock_failure = missing
                        got, stopped = drive_calls(pending, sdk / "src", OFFLINE_BASE_URL, drive_work, batch, True)
                        observations.update(got)
                        missing = f"{missing}; then {stopped}" if len(got) < len(pending) else missing
                        break
                    got, stopped = drive_calls(pending, sdk / "src", mock.base_url, drive_work, batch, False)
                    observations.update(got)
                    driven = [call for call in pending if call.ordinal in got]
                    last = got[driven[-1].ordinal] if driven else None
                    if len(driven) == len(pending) or last is None or not _unanswered(last):
                        missing = stopped
                        break
                    # The mock left a request unanswered, and may be gone: the
                    # calls after it meet a fresh one. A call it refused before
                    # the request reached it meets the fresh one too, unless
                    # it is the first a fresh mock refused.
                    mock.stop()
                    mock = None
                    index = pending.index(driven[-1])
                    if _refused(last) and index > 0:
                        del observations[driven[-1].ordinal]
                    else:
                        index += 1
                    pending = pending[index:]
            for call in calls:
                observation = observations.get(call.ordinal)
                operation = call_operation(document, static[call.ordinal], observation)
                if not call.path or operation is None:
                    named = ".".join(("client", *call.path)) if call.path else "no `client.` call line"
                    result.records.append(
                        _harness_record(
                            golden,
                            mode,
                            mock_security,
                            call.ordinal,
                            operation or "UNRESOLVED",
                            f"the documented snippet ({named}) names no operation the sweep can resolve",
                        )
                    )
                    continue
                outcome, judged_by, transport, violations, error = classify(observation, missing or "", judge)
                result.records.append(
                    dict(
                        zip(
                            CALL_FIELDS,
                            (
                                golden.name,
                                mode,
                                operation,
                                call.ordinal,
                                mock_security,
                                outcome,
                                judged_by,
                                transport,
                                violations,
                                None if error is None else _scrub(error, scrubbed),
                            ),
                            strict=True,
                        )
                    )
                )
    finally:
        if mock is not None:
            mock.stop()
    result.document["mock_starts"] = result.mock_starts
    result.document["mock_failure"] = result.mock_failure
    return result


def summary_rows(records: list[dict], runs: list[tuple[str, str]], mock_security: str) -> list[dict[str, object]]:
    """One row per golden and mode swept, then a `total` row; counts of `records`."""

    def row(golden: str, mode: str, selected: list[dict]) -> dict[str, object]:
        count = {outcome: sum(1 for record in selected if record["outcome"] == outcome) for outcome in OUTCOMES}
        return {
            "golden": golden,
            "mode": mode,
            "mock_security": mock_security,
            "endpoints": len({(record["golden"], record["mode"], record["operation"]) for record in selected}),
            "calls": len(selected),
            "accepted": count["accepted"],
            "rejected": count["rejected"],
            "sdk_errors": count["sdk-error"],
            "harness_errors": count["harness-error"],
            "accepted_with_warnings": count["accepted-with-warnings"],
        }

    rows = [
        row(golden, mode, [record for record in records if (record["golden"], record["mode"]) == (golden, mode)])
        for golden, mode in runs
    ]
    return [*rows, row("total", "-", records)]


def rejection_rows(records: list[dict]) -> list[dict[str, object]]:
    """The rejected calls by golden and operation, in the published record's
    columns. `calls` and `finished_rejected` are the rejected calls over every
    mode swept; `pointer` is the operation and where its rejecting violations
    point; `cause` is the first rejecting violation's message (a warning beside
    it is no cause). What only a reader of the document can attribute reads
    `-`."""
    grouped: dict[tuple[str, str], list[dict]] = {}
    for record in records:
        if record["outcome"] == "rejected":
            grouped.setdefault((record["golden"], record["operation"]), []).append(record)
    rows = []
    for (golden, operation), rejected in grouped.items():
        refusing = [[violation for violation in record["violations"] if rejecting(violation)] for record in rejected]
        pointers = sorted({violation["pointer"] for violations in refusing for violation in violations})
        row: dict[str, object] = dict.fromkeys(PUBLISHED_COLUMNS, "-")
        row.update(
            golden=golden,
            calls=len(rejected),
            cause=refusing[0][0]["message"],
            pointer=" ".join([operation, *pointers]).strip(),
            finished_rejected=len(rejected),
        )
        rows.append(row)
    return rows


def write_tsv(path: Path, columns: tuple[str, ...], rows: list[dict[str, object]]) -> None:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=columns, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    path.write_text(buffer.getvalue(), encoding="utf-8")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="sweep.py",
        description="Send every documented call of the registered goldens' SDKs to a Prism mock and record its request validation.",
        epilog="Exit status: 0 every call measured; 3 completed with harness-error records; 1 a precondition failed; 2 invalid invocation.",
    )
    parser.add_argument("--goldens", nargs="+", required=True, metavar="NAME", help="`all`, or registered golden names")
    parser.add_argument(
        "--modes", required=True, choices=["registered"], help="each golden in every mode it is registered in"
    )
    parser.add_argument(
        "--mock-security",
        required=True,
        choices=MOCK_SECURITY,
        help="the mock document's security; the SDK always reads the original",
    )
    parser.add_argument("--output", required=True, type=Path, help="an absent or empty directory for the records")
    parser.add_argument(
        "--mock-start-seconds", type=float, default=400.0, help="the bound on one Prism start (default 400)"
    )
    parser.add_argument("--jobs", type=int, default=1, help="goldens swept at once (default 1)")
    args = parser.parse_args(argv)
    if args.mock_start_seconds <= 0 or args.jobs < 1:
        parser.error("--mock-start-seconds and --jobs must be positive")
    return args


@contextlib.contextmanager
def cancellable() -> Generator[None]:
    """While held, SIGINT, SIGTERM and SIGHUP cancel the sweep: every process
    group it owns is stopped, then `SweepCancelled` is raised."""

    def cancel(signum: int, _frame: object) -> None:
        Owned.cancel(signum)
        raise SweepCancelled(signum)

    signals = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
    previous = {signum: signal.signal(signum, cancel) for signum in signals}
    try:
        yield
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)


def select_goldens(registered: dict[str, Golden], requested: list[str]) -> list[Golden]:
    names = [name for item in requested for name in item.split(",") if name]
    if names == ["all"]:
        return [registered[name] for name in sorted(registered)]
    unknown = sorted(set(names) - set(registered))
    if unknown or not names or "all" in names:
        raise SweepError(
            f"--goldens takes `all` or registered golden names; not registered: {', '.join(unknown) or '(none named)'}. "
            f"A registered golden is a directory under {FIXTURES} with an `expected/` tree"
        )
    return [registered[name] for name in sorted(set(names))]


def run(args: argparse.Namespace, root: Path) -> int:
    output: Path = args.output
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise SweepError(
            f"{output} is not an empty directory; name an absent or empty one so no earlier record mixes in"
        )
    goldens = select_goldens(registered_goldens(root), args.goldens)
    for module in ("httpx", "pydantic", "jsonschema", "regress"):
        if importlib.util.find_spec(module) is None:
            raise SweepError(
                f"this interpreter has no {module}, which the generated SDKs or the offline validator import; "
                "run the sweep as `uv run --locked --all-packages python tools/request-validation/sweep.py …`"
            )
    if shutil.which("ruff") is None:
        raise SweepError("ruff is not on PATH and crozier formats what it generates with it; run `just bootstrap`")
    prism, prism_version = prism_command(root)
    crozier = crozier_binary(root)
    sources = load_corpus_sources(root)
    with cancellable(), tempfile.TemporaryDirectory(prefix="crozier-request-validation-") as scratch:

        def one(golden: Golden) -> GoldenResult:
            return sweep_golden(
                root,
                golden,
                args.mock_security,
                crozier,
                prism,
                Path(scratch) / golden.name,
                args.mock_start_seconds,
                sources,
            )

        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            results = list(pool.map(one, goldens))
    records = [record for result in results for record in result.records]
    for record in records:
        problems = check_record(record)
        if problems:
            raise SweepError(f"the sweep built a record outside its own contract ({'; '.join(problems)}): {record}")
    output.mkdir(parents=True, exist_ok=True)
    (output / "calls.jsonl").write_text(
        "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records), encoding="utf-8"
    )
    runs = [(golden.name, mode) for golden in goldens for mode in golden.modes]
    write_tsv(output / "summary.tsv", SUMMARY_COLUMNS, summary_rows(records, runs, args.mock_security))
    write_tsv(output / "rejections.tsv", PUBLISHED_COLUMNS, rejection_rows(records))
    version = run_owned([crozier, "--version"])
    (output / "run.json").write_text(
        json.dumps(
            {
                "contract_version": CONTRACT_VERSION,
                "prism_version": prism_version,
                "prism_package": pinned_prism_package(root),
                "crozier_version": version.stdout.strip(),
                "invocation": {
                    "goldens": "all" if args.goldens == ["all"] else [golden.name for golden in goldens],
                    "modes": args.modes,
                    "mock_security": args.mock_security,
                },
                "documents": [result.document for result in results],
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    harness_errors = sum(1 for record in records if record["outcome"] == "harness-error")
    if harness_errors:
        print(
            f"sweep: {harness_errors} of {len(records)} documented calls were not measured (harness-error); "
            f"each record's `error` in {output / 'calls.jsonl'} says why",
            file=sys.stderr,
        )
        return 3
    return 0


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    try:
        return run(args, ROOT)
    except SweepError as error:
        print(f"sweep: {error}", file=sys.stderr)
        return 1
    except SweepCancelled as cancelled:
        print(f"sweep: {cancelled}; every process it started has stopped, and no record was written", file=sys.stderr)
        return 128 + cancelled.signum


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
