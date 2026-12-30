"""Send every worked call a generated SDK documents and validate each request
against its operation's full schema.

Usage: worked_calls_validate.py SDK_ROOT SPEC [--unsatisfiable 'METHOD /path']...

SDK_ROOT is a generated packaged tree (its package under `src/`), SPEC the
OpenAPI document it was generated from. Each worked example the tree documents
(each client docstring's sync and async `Examples` block, each `reference.md`
usage block and each README block calling the client, as
`worked_examples_typecheck.py` finds them) runs as written against the
generated package, with httpx's transports replaced by one that records the
request and answers `200 {}`. A call that raises before it sends a request is
rejected: a missing required argument, or a value the SDK's own models refuse.

Each recorded request is matched to its operation by method and path template
and validated the way a request-validating mock server reads it: every path,
query and header parameter against its whole schema, every required one
present, and the body against its media type's whole schema (JSON as sent, a
form or multipart body read field by field), required when the request body
is. A urlencoded body's object property is rebuilt from the fields its
`encoding` sends it as before the body is validated: in the default `form`
style, exploded, each of its properties is a field of its own; `deepObject`
writes `name[key]`; unexploded `form` writes one `name=key,value,...` field.
jsonschema validates with format assertions on: an OpenAPI 3.1 document
under Draft 2020-12, a 3.0 one under Draft 4 with `nullable` read as a `null`
alternative and a `prefixItems` tuple as Draft 4's array `items`, and a request's `readOnly` property is never required. Text that
stands for a number, a boolean or a list is read as its schema types it before
it is validated, as such a server reads a query string. An empty `oneOf`,
`anyOf` or `allOf`, which no JSON Schema draft admits, is read as absent, as
crozier and the certified pair read it, and a `readOnly` or `nullable` the
document writes as `1` is read as `true`. So is an `allOf` member whose `$ref`
leads back to the component holding it, which constrains a value by itself;
and a local `$ref` to a node the document does not declare is read as
accepting anything, as they type it.

Other documents. A `$ref` naming another document, by a path relative to the
one holding it or by an absolute `file:`, `http:` or `https:` URL, is read
from that document: a path item held there is an operation like any other,
and its own relative references resolve against its URL. Each document is
fetched once per run, and at most `MAX_DOCUMENTS` of at most `MAX_BYTES`
each, each fetch bounded by `FETCH_SECONDS`, so a journey's validation reads
the same resources its generation did (a local server it started). One that
cannot be fetched makes its requests `validation-unavailable`, never a call
matching no operation.

Patterns. A `pattern` (and a `patternProperties` name) is an ECMA 262 regular
expression, which `regress` (the version `full_schema.rs` pins) evaluates,
with its Unicode flag where the pattern compiles under it, so `\\p{...}`
classes are checked. One that engine cannot compile either way is reported as
`unsupported-pattern`, never as a value the pattern rejects.

File fixtures. A documented call can leave a file argument a placeholder the
SDK cannot read: `...`, which is also the generated `OMIT` a call leaves an
optional file at. Each client call of a worked example goes through
`with_file_fixtures`, which replaces such a value, of a parameter its method
types as a file, with the in-memory file `file_fixture` makes for it (the
parameter's name and fixed bytes), and keeps every other argument as written.
Each replacement is reported as `fixture-substituted`, so a request carrying
one is not mistaken for the documented call unchanged.

Result kinds. Beside an accepted request, each `RESULT_KINDS` names one
result, reported one per line as `KIND: WHERE ...`:

    rejected                the schema rejects a value the request sends
                            (written on stderr without the prefix, as before)
    unsatisfiable           the value is rejected by a schema no value
                            satisfies (an enum none of whose members its other
                            constraints admit, a required property a closed
                            `allOf` member does not declare): a limit of the
                            document, never an example defect
    unsupported-pattern     a `pattern` the ECMA 262 engine cannot compile,
                            so the value it constrains is not checked
    validation-unavailable  a document holding the operation or its schema
                            could not be fetched, so the request is not
                            validated
    fixture-substituted     a file placeholder was replaced by a file fixture
                            before the call was sent

One rejection is no example value and is reported apart, on stdout: a
required body the generated method declares no parameter for (the pair's
`text/plain` writes), which no worked call can send.

`--list-accepted` prints each accepted request's call and operation on
stdout, `accepted: WHERE METHOD /path`, as evidence a given operation's calls
validate.

An operation named by `--unsatisfiable` is one the caller holds no value
satisfies: its requests must be rejected (each is reported `unsatisfiable`),
and one that is accepted is a rejection.

`--rejections FILE` also writes the rejections to FILE, a JSON list of the
lines stderr holds, for a caller holding them to the ones it expects.
`--results FILE` writes every result but an acceptance and a rejection to
FILE, a JSON list of `{"kind": KIND, "line": LINE}`.

Exit 0 prints how many requests were accepted; exit 1 lists each rejection on
stderr; exit 2 reports a tree documenting no call that sends a request.
"""

from __future__ import annotations

import argparse
import ast
import asyncio
import contextlib
import email.parser
import functools
import importlib.util
import inspect
import io
import json
import re
import sys
import traceback
import typing
import urllib.parse
import urllib.request
from collections.abc import Awaitable, Callable, Iterator
from pathlib import Path
from typing import Any, NamedTuple, TypeAlias, cast

import httpx
import jsonschema
import referencing
import referencing.exceptions
import referencing.jsonschema
import regress
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import worked_examples_typecheck as documented  # noqa: E402 - beside this script

ROOT = HERE.parents[1]
_spec = importlib.util.spec_from_file_location(
    "invalid_example_validate", ROOT / "docs/departures/evidence/invalid-example-values/validate.py"
)
assert _spec is not None and _spec.loader is not None
formats = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(formats)


class TextLoader(yaml.SafeLoader):
    """PyYAML's safe loader, leaving a timestamp the string it is, as JSON
    Schema reads it, and reading DEL and the C1 controls (U+007F to U+009F),
    which crozier and Fern accept in a quoted scalar and YAML calls
    unprintable."""

    NON_PRINTABLE = re.compile("[^\t\n\r\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]")


TextLoader.yaml_implicit_resolvers = {
    first: [(tag, regex) for tag, regex in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}

#: A JSON pointer into the source document (`/paths/~1pets/get`).
Pointer: TypeAlias = str

METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")

#: Header parameters OpenAPI 3.x says SHALL be ignored (Parameter Object,
#: `in: header`): the transport, not the operation, owns them. httpx sends its
#: own `Accept: */*` whatever an operation declares, as every client does.
IGNORED_HEADERS = frozenset({"accept", "content-type", "authorization"})

#: Every result a worked call's request can have besides acceptance, named
#: here once (`full_schema.rs` pins this tuple); the module docstring says
#: what each means.
RESULT_KINDS = (
    "rejected",
    "unsatisfiable",
    "unsupported-pattern",
    "validation-unavailable",
    "fixture-substituted",
)
REJECTED, UNSATISFIABLE, UNSUPPORTED_PATTERN, UNAVAILABLE, FIXTURE_SUBSTITUTED = RESULT_KINDS

#: The bounds on reading other documents: how many one run fetches, how
#: large each may be, and how long one fetch may take.
MAX_DOCUMENTS = 64
MAX_BYTES = 16 * 1024 * 1024
FETCH_SECONDS = 30.0
FETCHED_SCHEMES = frozenset({"file", "http", "https"})


class Finding(NamedTuple):
    """One result of a request that is not its acceptance or a rejection."""

    kind: str
    line: str


class Unavailable(Exception):
    """A document a `$ref` names could not be fetched; its text says why."""


class UnsupportedPattern(Exception):
    """A `pattern` the ECMA 262 engine compiles under neither flag set."""

    def __init__(self, pattern: str, reason: str) -> None:
        super().__init__(f"{pattern!r}: {reason}")
        self.pattern = pattern


@functools.cache
def ecma(pattern: str) -> regress.Regex:
    """`pattern` compiled as ECMA 262 reads it: with the Unicode flag (which
    `\\p{...}` needs) where it compiles so, otherwise without it."""
    reasons = []
    for flags in ("u", ""):
        try:
            return regress.Regex(pattern, flags)
        except regress.RegressError as error:
            reasons.append(str(error))
    raise UnsupportedPattern(pattern, reasons[0])


def ecma_pattern(
    validator: Any, pattern: str, instance: object, _schema: object
) -> Iterator[jsonschema.ValidationError]:
    """jsonschema's `pattern`, evaluated by the ECMA 262 engine."""
    if validator.is_type(instance, "string") and ecma(pattern).find(instance) is None:
        yield jsonschema.ValidationError(f"{instance!r} does not match {pattern!r}")


def ecma_pattern_properties(
    validator: Any, properties: dict, instance: object, _schema: object
) -> Iterator[jsonschema.ValidationError]:
    """jsonschema's `patternProperties`, its names matched by the ECMA 262 engine."""
    if not validator.is_type(instance, "object"):
        return
    for pattern, subschema in properties.items():
        for key, value in instance.items():
            if ecma(pattern).find(key) is not None:
                yield from validator.descend(value, subschema, path=key, schema_path=pattern)


def ecma_validator(base: type) -> type:
    return jsonschema.validators.extend(base, {"pattern": ecma_pattern, "patternProperties": ecma_pattern_properties})


def flag(value: object) -> bool:
    """Whether `value` is a boolean keyword's `true`, as `true` or as `1`."""
    return value is True or (type(value) is int and value == 1)


def escape(token: str) -> str:
    return token.replace("~", "~0").replace("/", "~1")


class Operation(NamedTuple):
    """One operation of the document."""

    method: str
    template: str
    pointer: Pointer
    item_pointer: Pointer


class Matched(NamedTuple):
    """The operation a request reached, and the path parameters it sent."""

    operation: Operation
    path_values: dict[str, str]


class Resolved(NamedTuple):
    """A node reached through its local `$ref`s, and the pointer it stands at."""

    pointer: Pointer
    node: Any


class Located(NamedTuple):
    """One parameter of an operation, and the pointer it stands at."""

    pointer: Pointer
    parameter: dict

    @property
    def name(self) -> object:
        return self.parameter.get("name")

    @property
    def location(self) -> object:
        return self.parameter.get("in")


class Rank(NamedTuple):
    """How closely a path template matches a request path, compared in field
    order: a match anchored at a path segment, then more literal characters,
    then fewer parameters."""

    anchored: bool
    literal: int
    fewer_parameters: int


class Loaded(NamedTuple):
    """One document as read: its nodes, and its nodes read for validation."""

    raw: Any
    prepared: Any


class Document:
    """The source document, read for request validation, and every document
    its `$ref`s name.

    A location is a JSON pointer into the source document (`/paths/~1pets`),
    or `URI#POINTER` into another one. Every `$ref` but the source document's
    own `#...` ones is made absolute against the document holding it as that
    document is read, so a node read anywhere names its target whole."""

    def __init__(self, path: Path) -> None:
        raw = yaml.load(path.read_text(encoding="utf-8"), Loader=TextLoader)  # noqa: S506 - a safe loader
        if not isinstance(raw, dict):
            raise SystemExit(f"{path}: not an OpenAPI document (its root is no mapping)")
        version = str(raw.get("openapi", ""))
        if not version.startswith(("3.0", "3.1")):
            raise SystemExit(f"{path}: OpenAPI {version or '(no version)'} is not 3.0 or 3.1, which this validates")
        self.uri = path.resolve().as_uri()
        self.v31 = version.startswith("3.1")
        self.fetched: dict[str, dict | Unavailable] = {}
        self.loaded: dict[str, Loaded] = {}
        self.raw: dict = self.absolute(raw, self.uri, keep_local=True)
        self.prepared = self.prepare(self.without_all_of_cycles(json.loads(json.dumps(self.raw))))
        self.specification = referencing.jsonschema.DRAFT202012 if self.v31 else referencing.jsonschema.DRAFT4
        resource = referencing.Resource.from_contents(self.prepared, default_specification=self.specification)
        self.registry = referencing.Registry(retrieve=self.retrieve).with_resource("urn:source", resource)
        base = jsonschema.Draft202012Validator if self.v31 else jsonschema.Draft4Validator
        self.validator_class = ecma_validator(base)
        self.checker = formats.format_checker(base)
        self.unavailable_paths: list[tuple[str, str]] = []

    @staticmethod
    def absolute(node: object, base: str, keep_local: bool) -> Any:
        """`node` with each `$ref` made absolute against `base`, but a `#...`
        one of the source document (`keep_local`)."""
        match node:
            case list():
                return [Document.absolute(item, base, keep_local) for item in node]
            case dict():
                found = {key: Document.absolute(value, base, keep_local) for key, value in node.items()}
                ref = found.get("$ref")
                if isinstance(ref, str) and not (keep_local and ref.startswith("#")):
                    found["$ref"] = urllib.parse.urljoin(base, ref)
                return found
            case _:
                return node

    def raw_of(self, uri: str) -> dict:
        """The document at `uri` (no fragment) as read, its `$ref`s made
        absolute: fetched once and kept. The source document's own URI is the
        source document, so a `$ref` back to it reads it again from nothing."""
        if uri == self.uri:
            return self.raw
        held = self.fetched.get(uri)
        if isinstance(held, Unavailable):
            raise held
        if held is not None:
            return held
        try:
            raw = self.fetch(uri)
        except Unavailable as error:
            self.fetched[uri] = error
            raise
        self.fetched[uri] = raw
        return raw

    def load(self, uri: str) -> Loaded:
        """The document at `uri` as read and as prepared. Preparing reads only
        other documents as read, so two documents naming each other prepare."""
        if uri == self.uri:
            return Loaded(self.raw, self.prepared)
        held = self.loaded.get(uri)
        if held is None:
            raw = self.raw_of(uri)
            held = self.loaded[uri] = Loaded(raw, self.prepare(json.loads(json.dumps(raw))))
        return held

    def fetch(self, uri: str) -> dict:
        scheme = urllib.parse.urlsplit(uri).scheme
        if scheme not in FETCHED_SCHEMES:
            raise Unavailable(f"{uri}: a `{scheme}:` document is not fetched")
        if sum(isinstance(held, dict) for held in self.fetched.values()) >= MAX_DOCUMENTS:
            raise Unavailable(f"{uri}: past the {MAX_DOCUMENTS} documents one run fetches")
        try:
            with urllib.request.urlopen(uri, timeout=FETCH_SECONDS) as response:
                body = response.read(MAX_BYTES + 1)
        except (OSError, ValueError) as error:
            raise Unavailable(f"{uri}: {error}") from error
        if len(body) > MAX_BYTES:
            raise Unavailable(f"{uri}: larger than the {MAX_BYTES} bytes one document may be")
        try:
            raw = yaml.load(body.decode("utf-8"), Loader=TextLoader)  # noqa: S506 - a safe loader
        except (UnicodeDecodeError, yaml.YAMLError) as error:
            raise Unavailable(f"{uri}: not a YAML or JSON document ({error})") from error
        if not isinstance(raw, dict):
            raise Unavailable(f"{uri}: its root is no mapping")
        return self.absolute(raw, uri, keep_local=False)

    def retrieve(self, uri: str) -> referencing.Resource:
        """The resource of another document, for jsonschema's `$ref`s."""
        return referencing.Resource.from_contents(self.load(uri).prepared, default_specification=self.specification)

    @staticmethod
    def without_all_of_cycles(document: dict) -> dict:
        """`document` without each component `allOf` member whose `$ref` leads
        back, through `allOf` members, to the component holding it."""
        components = document.get("components")
        schemas = components.get("schemas") if isinstance(components, dict) else None
        if not isinstance(schemas, dict):
            return document
        prefix = "#/components/schemas/"
        settled: set[str] = set()

        def settle(name: str, holders: frozenset[str]) -> None:
            schema = schemas.get(name)
            members = schema.get("allOf") if isinstance(schema, dict) else None
            kept = []
            for member in members if isinstance(members, list) else []:
                ref = member.get("$ref") if isinstance(member, dict) else None
                target = ref.removeprefix(prefix) if isinstance(ref, str) and ref.startswith(prefix) else None
                if target in holders:
                    continue
                if target is not None and target not in settled:
                    settle(target, holders | {target})
                kept.append(member)
            if isinstance(members, list):
                schema["allOf"] = kept
            settled.add(name)

        for name in schemas:
            if name not in settled:
                settle(name, frozenset({name}))
        return document

    @staticmethod
    def location_of(ref: str) -> str:
        """The location a `$ref` names: a pointer of the source document for
        its `#...` ones, the absolute `URI#POINTER` otherwise."""
        return ref[1:] if ref.startswith("#") else ref

    def node(self, location: str, prepared: bool = False) -> Any:
        """The node at `location`, in the raw or the prepared reading."""
        if location.startswith("/") or not location:
            return self.at(location, self.prepared if prepared else self.raw)
        uri, _, pointer = location.partition("#")
        return self.at(pointer, self.load(uri).prepared if prepared else self.raw_of(uri))

    def declares(self, ref: str) -> bool:
        """Whether the `$ref` `ref` names a node that is there to read."""
        try:
            self.node(self.location_of(ref))
        except (KeyError, IndexError, ValueError, TypeError, Unavailable):
            return False
        return True

    def prepare(self, node: object) -> object:
        """`node` with 3.0's `nullable` read as a `null` alternative, a 3.0
        tuple's `prefixItems` (as crozier and the certified pair read it) as
        Draft 4's array `items` beside `additionalItems`, every `readOnly`
        property left out of its object's `required`, and a `$ref` to nothing
        in this document or another local file (a file that is not there
        included, which crozier reads as unknown) as the schema accepting
        anything."""
        match node:
            case list():
                return [self.prepare(item) for item in node]
            case dict():
                pass
            case _:
                return node
        ref = node.get("$ref")
        if isinstance(ref, str) and ref.startswith(("#", "file:")) and not self.declares(ref):
            return {}
        node = {
            key: self.prepare(value)
            for key, value in node.items()
            if not (key in ("oneOf", "anyOf", "allOf") and value == [])
        }
        properties = node.get("properties")
        if isinstance(properties, dict) and isinstance(node.get("required"), list):
            read_only = {
                name
                for name, schema in properties.items()
                if isinstance(schema, dict) and flag(self.deref_raw(schema).get("readOnly"))
            }
            node["required"] = [name for name in node["required"] if name not in read_only]
        if not self.v31 and isinstance(node.get("prefixItems"), list):
            rest = node.pop("items", None)
            node["items"] = node.pop("prefixItems")
            if rest is not None:
                node["additionalItems"] = rest
        elif not self.v31 and isinstance(node.get("items"), bool):
            node["items"] = {} if node["items"] else {"not": {}}
        if not self.v31 and flag(node.get("nullable")):
            node.pop("nullable")
            if isinstance(node.get("type"), str):
                node["type"] = [node["type"], "null"]
            if isinstance(node.get("enum"), list) and None not in node["enum"]:
                node["enum"] = [*node["enum"], None]
            if any(key in node for key in ("oneOf", "anyOf", "allOf", "$ref")):
                return {"anyOf": [node, {"type": "null"}]}
        return node

    def deref_raw(self, schema: dict) -> dict:
        """Follow `schema`'s `$ref`s in the raw documents (cycle-safe)."""
        seen = set()
        while isinstance(schema, dict) and isinstance(schema.get("$ref"), str) and schema["$ref"] not in seen:
            seen.add(schema["$ref"])
            if not self.declares(schema["$ref"]):
                return {}
            schema = self.node(self.location_of(schema["$ref"]))
        return schema if isinstance(schema, dict) else {}

    @staticmethod
    def at(pointer: Pointer, node: object) -> Any:
        """The node the JSON pointer `pointer` (percent-encoded, as a `$ref`
        fragment may be) names under `node`."""
        for part in urllib.parse.unquote(pointer).split("/")[1:] if pointer else []:
            key = part.replace("~1", "/").replace("~0", "~")
            node = node[int(key)] if isinstance(node, list) else node[key]
        return node

    def resolve(self, location: str, prepared: bool = False) -> Resolved:
        """The location `location`'s node reaches through its `$ref`s, and the
        node; `Unavailable` where a document on the way cannot be fetched."""
        node = self.node(location, prepared)
        seen = set()
        while isinstance(node, dict) and isinstance(node.get("$ref"), str):
            if node["$ref"] in seen:
                break
            seen.add(node["$ref"])
            location = self.location_of(node["$ref"])
            node = self.node(location, prepared)
        return Resolved(location, node)

    def schema(self, location: str) -> dict:
        """The prepared schema at `location`, its `$ref`s followed, for coercion."""
        try:
            node = self.resolve(location, prepared=True).node
        except (KeyError, IndexError, ValueError, TypeError, Unavailable):
            return {}
        return node if isinstance(node, dict) else {}

    def lookup(self, ref: str) -> Any:
        """The prepared node a `$ref` names, or `{}` where none can be read."""
        try:
            return self.node(self.location_of(ref), prepared=True)
        except (KeyError, IndexError, ValueError, TypeError, Unavailable):
            return {}

    def validator(self, schema: dict) -> jsonschema.protocols.Validator:
        return self.validator_class(schema, registry=self.registry, format_checker=self.checker)

    def reference(self, location: str) -> str:
        """The `$ref` jsonschema reads `location` through."""
        if location.startswith("/") or not location:
            return "urn:source#" + urllib.parse.quote(location, safe="/~")
        return location

    def errors(self, location: str, value: object) -> Finding | None:
        """Why the schema at `location` does not accept `value` (a rejection,
        or the reason it could not be decided), or `None`."""
        validator = self.validator({"$ref": self.reference(location)})
        try:
            error = jsonschema.exceptions.best_match(validator.iter_errors(value))
        except UnsupportedPattern as unread:
            return Finding(
                UNSUPPORTED_PATTERN, f"value: a `pattern` of its schema is no ECMA 262 regular expression ({unread})"
            )
        except re.error as unread:
            return Finding(
                UNSUPPORTED_PATTERN,
                f"value: a `pattern` of its schema is no Python regular expression ({unread}), so it is not validated",
            )
        except jsonschema.exceptions.UnknownType as unread:
            return Finding(
                REJECTED,
                f"value: its schema declares the type {unread.type!r}, which JSON Schema does not have, so it is not validated",
            )
        except referencing.exceptions.Unresolvable as unread:
            # jsonschema wraps the referencing error it meets in one of its own.
            cause = getattr(unread, "_wrapped", unread)
            if isinstance(cause, referencing.exceptions.Unretrievable):
                return Finding(UNAVAILABLE, f"value: the document of its `$ref` {cause.ref!r} could not be fetched")
            return Finding(
                REJECTED,
                f"value: a `$ref` of its schema names {unread.ref!r}, which is not there to read, so it is not validated",
            )
        if error is None:
            return None
        where = "".join(f"[{part!r}]" for part in error.absolute_path)
        return Finding(REJECTED, f"{where or 'value'}: {error.message}")

    def schema_type(self, schema: object) -> str | None:
        """The single `type` `schema` declares, its `$ref`s followed."""
        kind = self.deref_raw(schema).get("type") if isinstance(schema, dict) else None
        return kind if isinstance(kind, str) else None

    def operations(self) -> list[Operation]:
        """Every operation the document declares, and (in `unavailable_paths`)
        each path whose item is held in a document that cannot be fetched."""
        found = []
        self.unavailable_paths = []
        for path in self.raw.get("paths") or {}:
            try:
                item_pointer, item = self.resolve(f"/paths/{escape(path)}")
            except Unavailable as error:
                self.unavailable_paths.append((str(path), str(error)))
                continue
            except (KeyError, IndexError, ValueError, TypeError):
                continue
            for method in METHODS:
                if isinstance(item, dict) and isinstance(item.get(method), dict):
                    found.append(Operation(method.upper(), path, f"{item_pointer}/{method}", item_pointer))
        return found

    def conjunction(self, location: str, depth: int = 0) -> list[Resolved]:
        """The prepared schema at `location` and, recursively, its `allOf`
        members: what a value of it must satisfy at once."""
        try:
            resolved = self.resolve(location, prepared=True)
        except (KeyError, IndexError, ValueError, TypeError, Unavailable):
            return []
        found = [resolved]
        members = resolved.node.get("allOf") if isinstance(resolved.node, dict) else None
        if depth < 16 and isinstance(members, list):
            for index in range(len(members)):
                found += self.conjunction(f"{resolved.pointer}/allOf/{index}", depth + 1)
        return found

    def unsatisfiable(self, location: str, depth: int = 0) -> str | None:
        """Why no value satisfies the schema at `location`, where that can be
        decided from its shape, or `None`."""
        members = self.conjunction(location)
        if not members or depth > 12:
            return None
        if any(member.node is False for member in members):
            return "its schema is `false`"
        nodes = [member for member in members if isinstance(member.node, dict)]
        closed = [
            node for _, node in nodes if node.get("additionalProperties") is False and not node.get("patternProperties")
        ]
        allowed = set.intersection(*[set(node.get("properties") or {}) for node in closed]) if closed else None

        def excluded(names: list[str]) -> str | None:
            """The first of `names` a closed member of the `allOf` does not declare."""
            return next((name for name in names if allowed is not None and name not in allowed), None)

        required = required_of(nodes)
        forbidden = excluded(required)
        if forbidden is not None:
            return f"it requires {forbidden!r}, which a closed member of its `allOf` does not declare"
        for at, node in nodes:
            if node.get("not") == {}:
                return "its `not` excludes every value"
            for keyword in ("anyOf", "oneOf"):
                alternatives = node.get(keyword)
                if isinstance(alternatives, list) and alternatives:
                    reasons = []
                    for index in range(len(alternatives)):
                        where = f"{at}/{keyword}/{index}"
                        reason = self.unsatisfiable(where, depth + 1)
                        # An alternative holds beside the other members, so one
                        # requiring a property a closed member excludes admits nothing.
                        name = excluded(required_of(self.conjunction(where)))
                        if reason is None and name is not None:
                            reason = f"it requires {name!r}, which a closed member of its `allOf` does not declare"
                        reasons.append(reason)
                    if all(reasons):
                        return f"no alternative of its `{keyword}` admits a value ({reasons[0]})"
        declared = [
            set(node["type"]) if isinstance(node["type"], list) else {node["type"]}
            for _, node in nodes
            if "type" in node
        ]
        if declared:
            common = set.intersection(*[kinds | ({"integer"} if "number" in kinds else set()) for kinds in declared])
            if not common:
                return f"its `allOf` members declare no type in common ({', '.join(sorted(set().union(*declared)))})"
        listed = [node["enum"] for _, node in nodes if isinstance(node.get("enum"), list)]
        listed += [[node["const"]] for _, node in nodes if "const" in node]
        if listed:
            candidates = [value for value in listed[0] if all(value in other for other in listed[1:])]
            if not candidates:
                return "its enums share no member"
            outcomes = [self.errors(location, value) for value in candidates]
            if all(outcome is not None and outcome.kind == REJECTED for outcome in outcomes):
                return f"no member of its enum {candidates!r} satisfies its other constraints"
        for name in required:
            for at, node in nodes:
                if name in (node.get("properties") or {}):
                    reason = self.unsatisfiable(f"{at}/properties/{escape(name)}", depth + 1)
                    if reason is not None:
                        return f"its required property {name!r} admits no value: {reason}"
        return None


def required_of(members: list[Resolved]) -> list[str]:
    """The property names `members` (one conjunction's schemas) require, in order."""
    required: list[str] = []
    for member in members:
        names = member.node.get("required") if isinstance(member.node, dict) else None
        required += [name for name in names or [] if isinstance(name, str) and name not in required]
    return required


def coerce(document: Document, pointer_schema: dict, raw: object, depth: int = 0) -> object:
    """`raw` (text, a list of text or a dict of them) read as `pointer_schema` types it."""
    schema = pointer_schema
    seen = set()
    while isinstance(schema, dict) and isinstance(schema.get("$ref"), str) and schema["$ref"] not in seen:
        seen.add(schema["$ref"])
        schema = document.lookup(schema["$ref"])
    if not isinstance(schema, dict) or depth > 20:
        return raw
    if isinstance(raw, dict) and schema.get("allOf"):
        # An object composed of `allOf` members holds every member's
        # properties, so each is read as the member declaring it types it.
        shape = object_shape(document, schema)
        if shape is not None:
            return {key: coerce(document, shape[0].get(key, {}), value, depth + 1) for key, value in raw.items()}
    for keyword in ("oneOf", "anyOf", "allOf"):
        for alternative in schema.get(keyword) or []:
            value = coerce(document, alternative, raw, depth + 1)
            if value is not raw:
                return value
    types = schema.get("type")
    types = [types] if isinstance(types, str) else list(types or [])
    if not types:
        if "properties" in schema or "additionalProperties" in schema:
            types = ["object"]
        elif "items" in schema:
            types = ["array"]
    match raw:
        case list() if "array" in types:
            return [coerce(document, schema.get("items") or {}, item, depth + 1) for item in raw]
        case [only]:
            return coerce(document, schema, only, depth + 1)
        case list():
            return raw
        case dict():
            properties = schema.get("properties") or {}
            extra = schema.get("additionalProperties")
            return {
                key: coerce(document, properties.get(key, extra if isinstance(extra, dict) else {}), value, depth + 1)
                for key, value in raw.items()
            }
        case str():
            pass
        case _:
            return raw
    for kind in types:
        match kind:
            case "integer" if re.fullmatch(r"-?\d+", raw):
                return int(raw)
            case "number" if re.fullmatch(r"-?\d+(\.\d+)?([eE][-+]?\d+)?", raw):
                return float(raw) if re.search(r"[.eE]", raw) else int(raw)
            case "boolean" if raw in ("true", "false"):
                return raw == "true"
            case "null" if raw in ("", "null"):
                return None
            case "array" if raw.startswith("["):
                with contextlib.suppress(json.JSONDecodeError):
                    return [coerce(document, schema.get("items") or {}, item, depth + 1) for item in json.loads(raw)]
                return [coerce(document, schema.get("items") or {}, raw, depth + 1)]
            case "array":
                return [coerce(document, schema.get("items") or {}, raw, depth + 1)]
            case "object":
                with contextlib.suppress(json.JSONDecodeError):
                    return json.loads(raw)
    return raw


def bracketed(name: str, items: list[tuple[str, str]]) -> object | None:
    """The query parameter `name`'s value: its repeated values, or the object
    its `name[key]…` keys spell."""
    plain = [value for key, value in items if key == name]
    nested: dict = {}
    for key, value in items:
        if not key.startswith(name + "["):
            continue
        path = re.findall(r"\[([^\]]*)\]", key[len(name) :])
        node = nested
        for part in path[:-1]:
            node = node.setdefault(part, {})
        existing = node.get(path[-1])
        node[path[-1]] = (
            value if existing is None else [*([existing] if isinstance(existing, str) else existing), value]
        )
    if nested:
        return nested
    return plain or None


def form_object(document: Document, parameter: dict, items: list[tuple[str, str]], claimed: set[str]) -> object | None:
    """An object query parameter's value in the `form` style it takes unless it
    declares another: exploded, its properties are parameters of their own
    (`label=x&rank=2`), never named by a key in `claimed` (another declared
    parameter's name); unexploded, one `name=key,value,...` pair. `None` where
    the parameter is no object or sends nothing."""
    if parameter.get("style", "form") != "form" or "schema" not in parameter:
        return None
    schema = document.deref_raw(parameter["schema"])
    if schema.get("type", "object" if "properties" in schema else None) != "object":
        return None
    if not parameter.get("explode", True):
        joined = [value for key, value in items if key == parameter.get("name")]
        parts = joined[0].split(",") if len(joined) == 1 else []
        return dict(zip(parts[::2], parts[1::2], strict=False)) if parts and len(parts) % 2 == 0 else None
    properties = schema.get("properties") or {}
    open_ended = schema.get("additionalProperties", True) is not False and not properties
    found: dict = {}
    for key, value in items:
        if key in claimed or not (key in properties or open_ended):
            continue
        existing = found.get(key)
        found[key] = value if existing is None else [*([existing] if isinstance(existing, str) else existing), value]
    return found or None


def simple_object(document: Document, parameter: dict, raw: str) -> dict | None:
    """An object path parameter's value in the `simple` style, a path
    parameter's only one: its properties' names and values joined by commas
    (`role,admin,level,5`), or, exploded, each `name=value` (`role=admin,level=5`).
    `None` where the parameter is no object or the segment spells none. An
    `anyOf`/`oneOf` whose every member is an object (a union of key objects)
    is an object too: its value is decoded the same way, and the union checks
    which member the pairs satisfy. So is a schema stating no `type` that is an
    object through a member of its `allOf`."""
    if parameter.get("style", "simple") != "simple" or "schema" not in parameter:
        return None

    def is_object(schema: dict, depth: int = 0) -> bool:
        if depth > 16:
            return False
        schema = document.deref_raw(schema)
        members = schema.get("anyOf") or schema.get("oneOf")
        if isinstance(members, list) and members:
            return all(isinstance(member, dict) and is_object(member, depth + 1) for member in members)
        if "type" not in schema and "properties" not in schema:
            return any(
                isinstance(member, dict) and is_object(member, depth + 1) for member in schema.get("allOf") or []
            )
        return schema.get("type", "object") == "object"

    if not is_object(parameter["schema"]):
        return None
    parts = raw.split(",")
    if parameter.get("explode", False):
        pairs = [part.split("=", 1) for part in parts]
        return dict(pairs) if all(len(pair) == 2 for pair in pairs) else None
    return dict(zip(parts[::2], parts[1::2], strict=True)) if len(parts) % 2 == 0 else None


def object_shape(document: Document, schema: object, depth: int = 0) -> tuple[dict[str, object], bool] | None:
    """The properties a prepared object schema declares (its `allOf` members'
    and a nullable one's object alternative's too) and whether it admits
    others; `None` for a schema that is no object."""
    seen = set()
    while isinstance(schema, dict) and isinstance(schema.get("$ref"), str) and schema["$ref"] not in seen:
        seen.add(schema["$ref"])
        schema = document.lookup(schema["$ref"])
    if not isinstance(schema, dict) or depth > 8:
        return None
    kinds = schema.get("type")
    kinds = [kinds] if isinstance(kinds, str) else list(kinds or [])
    found = "object" in kinds or "properties" in schema
    properties = dict(schema.get("properties") or {})
    open_ended = schema.get("additionalProperties", True) is not False
    members = list(schema.get("allOf") or [])
    alternatives = schema.get("anyOf") or []
    if any(alternative == {"type": "null"} for alternative in alternatives):
        members += [alternative for alternative in alternatives if alternative != {"type": "null"}]
    for member in members:
        shape = object_shape(document, member, depth + 1)
        if shape is not None:
            found = True
            properties.update(shape[0])
            open_ended = open_ended and shape[1]
    return (properties, open_ended) if found else None


def form_body_objects(
    document: Document, schema: dict, encoding: object, fields: dict[str, object], items: list[tuple[str, str]]
) -> dict[str, object]:
    """A urlencoded body's `fields` with each object-valued property rebuilt
    from the fields its `encoding` (the default `form` style, exploded, where
    it names none) sends it as: exploded, the fields named by its own
    properties that are no property of the body; `deepObject`, its
    `name[key]` fields; unexploded, its one `name=key,value,...` field. A
    property sending none of those stays absent."""
    shape = object_shape(document, schema)
    if shape is None:
        return fields
    properties = shape[0]
    settings = encoding if isinstance(encoding, dict) else {}
    rebuilt = dict(fields)
    taken: set[str] = set()
    for name, subschema in properties.items():
        inner = object_shape(document, subschema)
        if inner is None:
            continue
        setting = settings.get(name) if isinstance(settings.get(name), dict) else {}
        style = setting.get("style", "form")
        explode = setting.get("explode", style == "form")
        if name in fields:
            sent = fields[name]
            if style == "form" and not explode and isinstance(sent, str) and not sent.startswith("{"):
                parts = sent.split(",")
                if len(parts) % 2 == 0:
                    rebuilt[name] = dict(zip(parts[::2], parts[1::2], strict=True))
            continue
        if style == "deepObject":
            value = bracketed(name, items)
            if isinstance(value, dict):
                rebuilt[name] = value
                taken |= {key for key, _ in items if key.startswith(name + "[")}
        elif style == "form" and explode:
            own, open_ended = inner
            keys = [key for key in fields if key not in properties and (key in own or (open_ended and not own))]
            if keys:
                rebuilt[name] = {key: fields[key] for key in keys}
                taken |= set(keys)
    for key in taken:
        rebuilt.pop(key, None)
    return rebuilt


class Rejections(list):
    """A request's rejections, as lines; `findings` holds its other results."""

    def __init__(self) -> None:
        super().__init__()
        self.findings: list[Finding] = []

    def add(self, where: str, reason: str) -> None:
        self.append(f"{where}: {reason}")

    def note(self, kind: str, where: str, reason: str) -> None:
        self.findings.append(Finding(kind, f"{kind}: {where}: {reason}"))

    def judge(self, document: Document, where: str, location: str, finding: Finding | None, subject: str) -> None:
        """Record what `finding` (from the schema at `location`) says of
        `subject`: a rejection, unless no value satisfies that schema."""
        if finding is None:
            return
        if finding.kind == REJECTED:
            impossible = document.unsatisfiable(location)
            if impossible is not None:
                self.note(
                    UNSATISFIABLE, where, f"{subject}: {finding.line}; no value satisfies its schema: {impossible}"
                )
                return
            self.add(where, f"{subject}: {finding.line}")
            return
        self.note(finding.kind, where, f"{subject}: {finding.line}")


def template_pattern(template: str) -> re.Pattern[str]:
    parts = re.split(r"(\{[^}]+\})", template)
    regex = "".join(
        f"(?P<p{index}>.+?)" if part.startswith("{") else re.escape(part) for index, part in enumerate(parts)
    )
    return re.compile(f"^(?P<base>.*?){regex}$")


def match_operation(document: Document, request: httpx.Request) -> Matched | None:
    raw_path = request.url.raw_path.split(b"?", 1)[0].decode("ascii")
    best: tuple[Rank, Matched] | None = None
    for operation in document.operations():
        method, template = operation.method, operation.template
        if method != request.method:
            continue
        found = template_pattern(template).match(raw_path)
        if not found:
            continue
        names = re.findall(r"\{([^}]+)\}", template)
        groups = [value for key, value in found.groupdict().items() if key != "base"]
        literal = len(re.sub(r"\{[^}]+\}", "", template))
        rank = Rank(len(found["base"]) == 0 or found["base"].startswith("/"), literal, -len(names))
        params = {name: urllib.parse.unquote(value) for name, value in zip(names, groups, strict=True)}
        if best is None or rank > best[0]:
            best = (rank, Matched(operation, params))
    if best is None:
        return None
    _, matched = best
    return matched


def unavailable_path(document: Document, request: httpx.Request) -> str | None:
    """Why the request's path item could not be read, where its path is one
    whose item is held in a document that could not be fetched."""
    raw_path = request.url.raw_path.split(b"?", 1)[0].decode("ascii")
    for template, reason in document.unavailable_paths:
        if template_pattern(template).match(raw_path):
            return f"the path item of {template} could not be fetched ({reason})"
    return None


def parameters(document: Document, pointer: Pointer, item_pointer: Pointer) -> list[Located]:
    """Each parameter of the operation, the operation's overriding the path
    item's by name and location."""
    found: dict[tuple[object, object], Located] = {}
    for owner in (item_pointer, pointer):
        listed = document.node(owner).get("parameters") or []
        for index in range(len(listed)):
            at, parameter = document.resolve(f"{owner}/parameters/{index}")
            located = Located(at, parameter)
            found[(located.name, located.location)] = located
    return list(found.values())


def media_pointer(document: Document, body_pointer: Pointer, content_type: str) -> Pointer | None:
    content = document.node(body_pointer).get("content") or {}
    keys = list(content)
    for wanted in (
        lambda key: key.split(";")[0].strip() == content_type,
        lambda key: "json" in key and "json" in content_type,
        lambda key: key.split("/")[0] == content_type.split("/")[0],
        lambda key: True,
    ):
        for key in keys:
            if wanted(key) and isinstance(content[key], dict) and "schema" in content[key]:
                return f"{body_pointer}/content/{escape(key)}/schema"
    return None


def body_value(document: Document, schema: dict, request: httpx.Request, content_type: str, encoding: object) -> object:
    content = request.content
    match content_type:
        case json_type if "json" in json_type:
            return json.loads(content)
        case "application/x-www-form-urlencoded":
            items = urllib.parse.parse_qsl(content.decode(), keep_blank_values=True)
            form: dict[str, list[str]] = {}
            for key, value in items:
                form.setdefault(key, []).append(value)
            fields: dict[str, object] = {key: values if len(values) > 1 else values[0] for key, values in form.items()}
            return coerce(document, schema, form_body_objects(document, schema, encoding, fields, items))
        # `multipart/related` (and every other multipart type) is read part
        # by part as form-data is: each part names its field.
        case multipart if multipart.startswith("multipart/"):
            return multipart_value(document, schema, request)
        case _:
            return coerce(document, schema, content.decode("latin-1"))


def multipart_value(document: Document, schema: dict, request: httpx.Request) -> object:
    """A multipart body read field by field, each field as `schema` types it."""
    content = request.content
    message = email.parser.BytesParser().parsebytes(
        b"Content-Type: " + request.headers["content-type"].encode() + b"\r\n\r\n" + content
    )
    fields: dict[str, list[object]] = {}
    properties = schema.get("properties") or {}
    for part in message.get_payload() or []:
        name = part.get_param("name", header="content-disposition")
        payload = part.get_payload(decode=True) or b""
        if part.get_param("filename", header="content-disposition") is not None:
            value: object = payload.decode("latin-1")
        elif part.get_content_type() == "application/json":
            value = json.loads(payload)
        else:
            value = coerce(document, properties.get(name, {}), payload.decode())
        fields.setdefault(name, []).append(value)
    return {
        key: values
        if len(values) > 1 or (document.schema_type(properties.get(key)) == "array" and not isinstance(values[0], list))
        else values[0]
        for key, values in fields.items()
    }


def normalized(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def validate_request(
    document: Document,
    request: httpx.Request,
    where: str,
    rejections: Rejections,
    notes: list[str],
    signature: list[str] | None,
) -> str:
    """Validate `request`, sent by a call whose method takes the parameters
    `signature` (`None` where it cannot be read); return the `METHOD /template`
    it reached. A result that is no rejection lands in `rejections.findings`."""
    matched = match_operation(document, request)
    if matched is None:
        unavailable = unavailable_path(document, request)
        if unavailable is not None:
            rejections.note(UNAVAILABLE, where, f"{request.method} {request.url}: {unavailable}")
        else:
            rejections.add(where, f"{request.method} {request.url} matches no operation of the document")
        return "?"
    (_, template, pointer, item_pointer), path_values = matched
    label = f"{request.method} {template}"
    items = list(request.url.params.multi_items())
    try:
        declared = parameters(document, pointer, item_pointer)
    except Unavailable as error:
        rejections.note(UNAVAILABLE, f"{where} {label}", f"a parameter could not be fetched ({error})")
        return label
    query_names = {located.name for located in declared if located.location == "query"}
    for at, parameter in declared:
        name, location = parameter.get("name"), parameter.get("in")
        if location == "header" and str(name).lower() in IGNORED_HEADERS:
            continue
        raw: object | None
        match location:
            case "path":
                raw = path_values.get(name)
                if isinstance(raw, str):
                    raw = simple_object(document, parameter, raw) or raw
            case "query":
                # A joined object's one `name=key,value,...` pair is read as
                # the object it spells; an exploded one's properties only
                # where neither `name=` nor `name[key]=` was sent.
                raw = bracketed(name, items)
                if raw is None or parameter.get("explode", True) is False:
                    raw = form_object(document, parameter, items, query_names - {name}) or raw
            case "header":
                raw = request.headers.get(name)
            case _:
                raw = request.headers.get("cookie") and None
        if raw is None:
            if parameter.get("required") or location == "path":
                rejections.add(f"{where} {label}", f"required {location} parameter {name!r} is not sent")
            continue
        if "schema" in parameter:
            schema_at = f"{at}/schema"
            value = coerce(document, document.schema(schema_at), raw)
        else:
            media = next(iter(parameter.get("content") or {}), None)
            if media is None:
                continue
            schema_at = f"{at}/content/{escape(media)}/schema"
            # A content parameter is one serialized value: a query one arrives
            # as the list of its repeated values, here that one value.
            if location == "query" and isinstance(raw, list) and len(raw) == 1 and isinstance(raw[0], str):
                raw = raw[0]
            value = raw
            if isinstance(raw, str) and "json" in media:
                try:
                    value = json.loads(raw)
                except json.JSONDecodeError:
                    rejections.add(
                        f"{where} {label}",
                        f"{location} parameter {name!r}={raw!r} is not the JSON its `content` declares",
                    )
                    continue
        rejections.judge(
            document,
            f"{where} {label}",
            schema_at,
            document.errors(schema_at, value),
            f"{location} parameter {name!r}={value!r}",
        )
    operation = document.node(pointer)
    if "requestBody" in operation:
        try:
            body_at, body = document.resolve(f"{pointer}/requestBody")
        except Unavailable as error:
            rejections.note(UNAVAILABLE, f"{where} {label}", f"its request body could not be fetched ({error})")
            return label
        content_type = request.headers.get("content-type", "").split(";")[0].strip()
        if not request.content:
            named = {
                normalized(parameter.get("name", "")) for _, parameter in parameters(document, pointer, item_pointer)
            }
            takes_body = signature is None or any(
                normalized(name) not in named and name != "request_options" for name in signature
            )
            if body.get("required") and takes_body:
                rejections.add(f"{where} {label}", "the required request body is not sent")
            elif body.get("required"):
                notes.append(f"{where} {label}: the generated method declares no parameter for its required body")
            return label
        schema_at = media_pointer(document, body_at, content_type)
        if schema_at is not None:
            media = document.node(schema_at.rsplit("/", 1)[0])
            encoding = media.get("encoding") if isinstance(media, dict) else None
            value = body_value(document, document.schema(schema_at), request, content_type, encoding)
            rejections.judge(
                document,
                f"{where} {label}",
                schema_at,
                document.errors(schema_at, value),
                f"body {json.dumps(value, default=str)[:400]}",
            )
    return label


class Recorder:
    """httpx's transports, replaced for one example by one that records."""

    def __init__(self) -> None:
        self.sent: list[httpx.Request] = []

    def __enter__(self) -> Recorder:
        recorder = self

        def handle(_transport: object, request: httpx.Request) -> httpx.Response:
            request.read()
            recorder.sent.append(request)
            return httpx.Response(200, json={}, request=request)

        async def handle_async(_transport: object, request: httpx.Request) -> httpx.Response:
            await request.aread()
            recorder.sent.append(request)
            return httpx.Response(200, json={}, request=request)

        self.saved = (httpx.HTTPTransport.handle_request, httpx.AsyncHTTPTransport.handle_async_request)
        # llmlint: ignore[e2e_not_mocked] The generated SDK, its models and its serialization are real; only the outbound socket is replaced, because a worked example names a placeholder host, and the recorded request is the exact one a request-validating server would read, which is what this harness validates.
        httpx.HTTPTransport.handle_request = handle  # type: ignore[method-assign]  # the transports are replaced for one example and restored after it
        # llmlint: ignore[e2e_not_mocked] The generated SDK, its models and its serialization are real; only the outbound socket is replaced, because a worked example names a placeholder host, and the recorded request is the exact one a request-validating server would read, which is what this harness validates.
        httpx.AsyncHTTPTransport.handle_async_request = handle_async  # type: ignore[method-assign]  # the transports are replaced for one example and restored after it
        return self

    def __exit__(self, *_: object) -> None:
        httpx.HTTPTransport.handle_request, httpx.AsyncHTTPTransport.handle_async_request = self.saved  # type: ignore[method-assign]  # the transports are replaced for one example and restored after it


def module_level_yield(tree: ast.Module) -> bool:
    def walk(node: ast.AST) -> bool:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
                continue
            if isinstance(child, (ast.Yield, ast.YieldFrom)) or walk(child):
                return True
        return False

    return walk(tree)


def called_signature(code: str, namespace: dict[str, object]) -> list[str] | None:
    """The parameter names of the first client method the example calls."""
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.Call) and ast.unparse(node.func).startswith("client."):
            try:
                method = eval(ast.unparse(node.func), namespace)  # noqa: S307 - an attribute path on the example's own client
                return list(inspect.signature(method).parameters)
            except Exception:
                return None
    return None


def drain(result: object) -> object:
    """A streamed download's generator, iterated so its request is sent."""
    if inspect.isgenerator(result):
        for _ in result:
            pass
    return result


async def drain_async(result: object) -> object:
    """An awaited client call's result: an async generator (a streamed download,
    which Fern's worked call awaits as written) iterated so its request is sent,
    anything awaitable awaited."""
    if inspect.isasyncgen(result):
        async for _ in result:
            pass
        return result
    return await cast("Awaitable[object]", result)  # the example awaits it


class DrainStreams(ast.NodeTransformer):
    """Wrap each statement-level client call so a streamed download it returns
    is consumed: the worked call documents the call alone, and a generator
    sends nothing until it is iterated. An async example whose `main` yields
    the chunks it streams (`async for chunk in response: yield chunk`) is an
    async generator `asyncio.run` refuses, so its `main()` is drained too."""

    @staticmethod
    def client_call(node: ast.AST) -> bool:
        return isinstance(node, ast.Call) and ast.unparse(node.func).startswith("client.")

    @staticmethod
    def asyncio_run(node: ast.AST) -> bool:
        return (
            isinstance(node, ast.Call)
            and ast.unparse(node.func) == "asyncio.run"
            and len(node.args) == 1
            and isinstance(node.args[0], ast.Call)
        )

    def visit_Expr(self, node: ast.Expr) -> ast.AST:
        value = node.value
        if isinstance(value, ast.Await) and self.client_call(value.value):
            value.value = ast.Call(ast.Name("__drain_async", ast.Load()), [value.value], [])
        elif self.client_call(value):
            node.value = ast.Call(ast.Name("__drain", ast.Load()), [value], [])
        elif self.asyncio_run(value):
            assert isinstance(value, ast.Call)
            value.args[0] = ast.Call(ast.Name("__drain_async", ast.Load()), [value.args[0]], [])
        return node


def file_typed(hint: object, depth: int = 0) -> bool:
    """Whether a parameter annotation takes a file (`core.File`, which admits
    `typing.IO[bytes]`), alone, in a union or as a list's items."""
    if hint is typing.IO or typing.get_origin(hint) is typing.IO:
        return True
    return depth < 6 and any(file_typed(argument, depth + 1) for argument in typing.get_args(hint))


def file_fixture(name: str) -> tuple[str, bytes]:
    """The in-memory file a placeholder of the file parameter `name` becomes:
    a file name and fixed bytes, so two runs send the same request."""
    return f"{name}.bin", f"crozier worked-call fixture for {name}\n".encode()


def with_file_fixtures(method: Callable[..., object], substituted: list[str]) -> Callable[..., object]:
    """`method`, called with each file placeholder its call leaves (`...`, the
    generated `OMIT` included) replaced by `file_fixture`'s file, and every
    other argument as given; each replacement is appended to `substituted`."""
    try:
        signature = inspect.signature(method)
        hints = typing.get_type_hints(method)
    except Exception:
        return method
    files = [name for name in signature.parameters if file_typed(hints.get(name))]
    if not files:
        return method

    def call(*args: object, **kwargs: object) -> object:
        bound = signature.bind_partial(*args, **kwargs)
        for name in files:
            given = name in bound.arguments
            value = bound.arguments[name] if given else signature.parameters[name].default
            if value is Ellipsis:
                bound.arguments[name] = file_fixture(name)
                written = "passed `...`" if given else "left at the SDK's `OMIT` (`...`)"
                substituted.append(f"{name} {written}, sent {file_fixture(name)[0]}")
            elif isinstance(value, list) and any(item is Ellipsis for item in value):
                bound.arguments[name] = [file_fixture(name) if item is Ellipsis else item for item in value]
                substituted.append(f"{name} held `...`, sent {file_fixture(name)[0]} in its place")
        return method(*bound.args, **bound.kwargs)

    return call


class FileFixtures(ast.NodeTransformer):
    """Route each client call of a worked example through `with_file_fixtures`."""

    def visit_Call(self, node: ast.Call) -> ast.AST:
        self.generic_visit(node)
        if ast.unparse(node.func).startswith("client."):
            node.func = ast.Call(ast.Name("__file_fixtures", ast.Load()), [node.func], [])
        return node


def run(code: str, substituted: list[str] | None = None) -> tuple[BaseException | None, dict[str, object]]:
    """Run one worked example as written, a streamed download it calls consumed
    and each file placeholder it leaves given a file fixture (appended to
    `substituted`); return what it raised and its namespace."""
    found = substituted if substituted is not None else []
    tree = ast.parse(code)
    if module_level_yield(tree):
        code = "def __worked():\n" + "".join(f"    {line}\n" for line in code.splitlines()) + "\n"
        code += "for _ in __worked():\n    pass\n"
        tree = ast.parse(code)
    tree = ast.fix_missing_locations(FileFixtures().visit(DrainStreams().visit(tree)))
    namespace: dict[str, object] = {
        "__name__": "__worked_example__",
        "__drain": drain,
        "__drain_async": drain_async,
        "__file_fixtures": lambda method: with_file_fixtures(method, found),
    }
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(tree, "<worked example>", "exec"), namespace)  # noqa: S102 - the generated SDK's own documented example
    except BaseException as error:
        return error, namespace
    finally:
        with contextlib.suppress(RuntimeError):
            asyncio.set_event_loop(None)
    return None, namespace


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", type=Path)
    parser.add_argument("spec", type=Path)
    parser.add_argument("--unsatisfiable", action="append", default=[])
    parser.add_argument("--list-accepted", action="store_true")
    parser.add_argument("--rejections", type=Path)
    parser.add_argument("--results", type=Path)
    arguments = parser.parse_args(argv)
    root = arguments.root.resolve()
    sys.path.insert(0, str(root / "src"))
    document = Document(arguments.spec)
    rejections = Rejections()
    proven: dict[str, int] = dict.fromkeys(arguments.unsatisfiable, 0)
    sent: set[str] = set()
    accepted = 0
    notes: list[str] = []
    for number, (source, code) in enumerate(documented.examples(root)):
        where = f"{source}_{number}"
        substituted: list[str] = []
        with Recorder() as recorder:
            raised, namespace = run(code, substituted)
        for substitution in substituted:
            rejections.note(FIXTURE_SUBSTITUTED, where, substitution)
        if not recorder.sent:
            detail = "".join(traceback.format_exception_only(raised)).strip() if raised else "no request"
            rejections.add(where, f"raised before it sent a request: {detail}\n{code}")
            continue
        for request in recorder.sent:
            mine = Rejections()
            label = validate_request(document, request, where, mine, notes, called_signature(code, namespace))
            if label in proven:
                sent.add(label)
                impossible = [finding for finding in mine.findings if finding.kind == UNSATISFIABLE]
                if mine or impossible:
                    proven[label] += 1
                    named = f"{where} {label}: "
                    for line in [*mine, *(finding.line.removeprefix(f"{UNSATISFIABLE}: ") for finding in impossible)]:
                        rejections.note(UNSATISFIABLE, f"{where} {label}", f"named: {line.removeprefix(named)}")
                else:
                    rejections.add(f"{where} {label}", "is named unsatisfiable, but its schema accepts the request")
                rejections.findings += [finding for finding in mine.findings if finding.kind != UNSATISFIABLE]
                continue
            rejections.extend(mine)
            rejections.findings += mine.findings
            if not mine and not mine.findings:
                accepted += 1
                if arguments.list_accepted:
                    print(f"accepted: {where} {label}")
    for label in proven:
        if label not in sent:
            rejections.add(label, "is named unsatisfiable, but no worked call sent it")
    if arguments.rejections is not None:
        arguments.rejections.write_text(json.dumps(rejections), encoding="utf-8")
    if arguments.results is not None:
        arguments.results.write_text(
            json.dumps([finding._asdict() for finding in rejections.findings], ensure_ascii=False), encoding="utf-8"
        )
    for finding in rejections.findings:
        print(finding.line)
    if rejections:
        print("\n".join(rejections), file=sys.stderr)
        return 1
    if accepted == 0 and not any(proven.values()) and not rejections.findings:
        print(f"{root}: no worked call sent a request", file=sys.stderr)
        return 2
    for note in notes:
        print(f"not an example value: {note}")
    print(
        f"{accepted} worked-call requests validate against their full schema, {sum(proven.values())} unsatisfiable ones are rejected"
    )
    return 0


if __name__ == "__main__":
    # The findings quote request values, so they are UTF-8 even where a
    # Windows pipe defaults to the locale's code page (cp1252).
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
