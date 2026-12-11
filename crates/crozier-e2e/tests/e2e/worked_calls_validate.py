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
is. jsonschema validates with format assertions on: an OpenAPI 3.1 document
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

One rejection is no example value and is reported apart, on stdout: a
required body the generated method declares no parameter for (the pair's
`text/plain` writes), which no worked call can send.

`--list-accepted` prints each accepted request's call and operation on
stdout, `accepted: WHERE METHOD /path`, as evidence a given operation's calls
validate.

An operation named by `--unsatisfiable` is one whose schema no value
satisfies (`unsatisfiable-schema`): its requests must be rejected, which proves
the schema admits nothing the call could send, and are not failures.

A `pattern` Python's `re` cannot compile (ECMA 262's `\\p{...}` classes) is
reported as a rejection of the value it would have checked, not skipped.

`--rejections FILE` also writes the rejections to FILE, a JSON list of the
lines stderr holds, for a caller holding them to the ones it expects.

Exit 0 prints how many requests were accepted; exit 1 lists each rejection on
stderr; exit 2 reports a tree documenting no call that sends a request.
"""

from __future__ import annotations

import argparse
import ast
import asyncio
import contextlib
import email.parser
import importlib.util
import inspect
import io
import json
import re
import sys
import traceback
import urllib.parse
from collections.abc import Awaitable
from pathlib import Path
from typing import Any, NamedTuple, TypeAlias, cast

import httpx
import jsonschema
import referencing
import referencing.exceptions
import referencing.jsonschema
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import worked_examples_typecheck as documented  # noqa: E402 - beside this script

ROOT = HERE.parents[3]
_spec = importlib.util.spec_from_file_location(
    "invalid_example_validate", ROOT / "docs/departures/evidence/invalid-example-values/validate.py"
)
assert _spec is not None and _spec.loader is not None
formats = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(formats)


class TextLoader(yaml.SafeLoader):
    """PyYAML's safe loader, leaving a timestamp the string it is, as JSON
    Schema reads it."""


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


class Document:
    """The source document, read for request validation."""

    def __init__(self, path: Path) -> None:
        raw = yaml.load(path.read_text(encoding="utf-8"), Loader=TextLoader)  # noqa: S506 - a safe loader
        if not isinstance(raw, dict):
            raise SystemExit(f"{path}: not an OpenAPI document (its root is no mapping)")
        version = str(raw.get("openapi", ""))
        if not version.startswith(("3.0", "3.1")):
            raise SystemExit(f"{path}: OpenAPI {version or '(no version)'} is not 3.0 or 3.1, which this validates")
        self.raw: dict = raw
        self.v31 = version.startswith("3.1")
        self.prepared = self.prepare(self.without_all_of_cycles(json.loads(json.dumps(self.raw))))
        specification = referencing.jsonschema.DRAFT202012 if self.v31 else referencing.jsonschema.DRAFT4
        resource = referencing.Resource.from_contents(self.prepared, default_specification=specification)
        self.registry = referencing.Registry().with_resource("urn:source", resource)
        self.validator_class = jsonschema.Draft202012Validator if self.v31 else jsonschema.Draft4Validator
        self.checker = formats.format_checker(self.validator_class)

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

    def declares(self, ref: str) -> bool:
        """Whether the local `$ref` `ref` names a node of the document."""
        try:
            self.at(ref.removeprefix("#"), self.raw)
        except (KeyError, IndexError, ValueError, TypeError):
            return False
        return True

    def prepare(self, node: object) -> object:
        """`node` with 3.0's `nullable` read as a `null` alternative, a 3.0
        tuple's `prefixItems` (as crozier and the certified pair read it) as
        Draft 4's array `items` beside `additionalItems`, every `readOnly`
        property left out of its object's `required`, and a local `$ref` to
        nothing as the schema accepting anything."""
        match node:
            case list():
                return [self.prepare(item) for item in node]
            case dict():
                pass
            case _:
                return node
        ref = node.get("$ref")
        if isinstance(ref, str) and ref.startswith("#") and not self.declares(ref):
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
        """Follow `schema`'s local `$ref`s in the raw document (cycle-safe)."""
        seen = set()
        while isinstance(schema, dict) and isinstance(schema.get("$ref"), str) and schema["$ref"] not in seen:
            seen.add(schema["$ref"])
            if not self.declares(schema["$ref"]):
                return {}
            schema = self.at(schema["$ref"].removeprefix("#"), self.raw)
        return schema if isinstance(schema, dict) else {}

    @staticmethod
    def at(pointer: Pointer, node: object) -> Any:
        """The node the JSON pointer `pointer` (percent-encoded, as a `$ref`
        fragment may be) names under `node`."""
        for part in urllib.parse.unquote(pointer).split("/")[1:] if pointer else []:
            key = part.replace("~1", "/").replace("~0", "~")
            node = node[int(key)] if isinstance(node, list) else node[key]
        return node

    def resolve(self, pointer: Pointer) -> Resolved:
        """The pointer `pointer`'s node reaches through its local `$ref`s, and the node."""
        node = self.at(pointer, self.raw)
        seen = set()
        while isinstance(node, dict) and isinstance(node.get("$ref"), str) and node["$ref"].startswith("#"):
            if node["$ref"] in seen:
                break
            seen.add(node["$ref"])
            pointer = node["$ref"][1:]
            node = self.at(pointer, self.raw)
        return Resolved(pointer, node)

    def schema(self, pointer: Pointer) -> dict:
        """The prepared schema at `pointer`, its `$ref`s followed, for coercion."""
        node = self.at(pointer, self.prepared)
        seen = set()
        while isinstance(node, dict) and isinstance(node.get("$ref"), str) and node["$ref"].startswith("#"):
            if node["$ref"] in seen:
                break
            seen.add(node["$ref"])
            node = self.at(node["$ref"][1:], self.prepared)
        return node if isinstance(node, dict) else {}

    def validator(self, schema: dict) -> jsonschema.protocols.Validator:
        return self.validator_class(schema, registry=self.registry, format_checker=self.checker)

    def errors(self, pointer: Pointer, value: object) -> str | None:
        """Why the schema at `pointer` rejects `value`, or `None`."""
        validator = self.validator({"$ref": "urn:source#" + urllib.parse.quote(pointer, safe="/~")})
        try:
            error = jsonschema.exceptions.best_match(validator.iter_errors(value))
        except re.error as unread:
            return (
                f"value: a `pattern` of its schema is no Python regular expression ({unread}), so it is not validated"
            )
        except jsonschema.exceptions.UnknownType as unread:
            return f"value: its schema declares the type {unread.type!r}, which JSON Schema does not have, so it is not validated"
        except referencing.exceptions.Unresolvable as unread:
            return f"value: a `$ref` of its schema names {unread.ref!r}, which is not there to read, so it is not validated"
        if error is None:
            return None
        where = "".join(f"[{part!r}]" for part in error.absolute_path)
        return f"{where or 'value'}: {error.message}"

    def schema_type(self, schema: object) -> str | None:
        """The single `type` `schema` declares, its `$ref`s followed."""
        kind = self.deref_raw(schema).get("type") if isinstance(schema, dict) else None
        return kind if isinstance(kind, str) else None

    def operations(self) -> list[Operation]:
        """Every operation the document declares."""
        found = []
        for path in self.raw.get("paths") or {}:
            item_pointer, item = self.resolve(f"/paths/{escape(path)}")
            for method in METHODS:
                if isinstance(item, dict) and isinstance(item.get(method), dict):
                    found.append(Operation(method.upper(), path, f"{item_pointer}/{method}", item_pointer))
        return found


def coerce(document: Document, pointer_schema: dict, raw: object, depth: int = 0) -> object:
    """`raw` (text, a list of text or a dict of them) read as `pointer_schema` types it."""
    schema = pointer_schema
    seen = set()
    while isinstance(schema, dict) and isinstance(schema.get("$ref"), str) and schema["$ref"] not in seen:
        seen.add(schema["$ref"])
        schema = document.at(schema["$ref"][1:], document.prepared)
    if not isinstance(schema, dict) or depth > 20:
        return raw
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
    which member the pairs satisfy."""
    if parameter.get("style", "simple") != "simple" or "schema" not in parameter:
        return None

    def is_object(schema: dict) -> bool:
        schema = document.deref_raw(schema)
        members = schema.get("anyOf") or schema.get("oneOf")
        if isinstance(members, list) and members:
            return all(isinstance(member, dict) and is_object(member) for member in members)
        return schema.get("type", "object" if "properties" in schema else None) == "object"

    if not is_object(parameter["schema"]):
        return None
    parts = raw.split(",")
    if parameter.get("explode", False):
        pairs = [part.split("=", 1) for part in parts]
        return dict(pairs) if all(len(pair) == 2 for pair in pairs) else None
    return dict(zip(parts[::2], parts[1::2], strict=True)) if len(parts) % 2 == 0 else None


class Rejections(list):
    def add(self, where: str, reason: str) -> None:
        self.append(f"{where}: {reason}")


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


def parameters(document: Document, pointer: Pointer, item_pointer: Pointer) -> list[Located]:
    """Each parameter of the operation, the operation's overriding the path
    item's by name and location."""
    found: dict[tuple[object, object], Located] = {}
    for owner in (item_pointer, pointer):
        listed = document.at(owner, document.raw).get("parameters") or []
        for index in range(len(listed)):
            at, parameter = document.resolve(f"{owner}/parameters/{index}")
            located = Located(at, parameter)
            found[(located.name, located.location)] = located
    return list(found.values())


def media_pointer(document: Document, body_pointer: Pointer, content_type: str) -> Pointer | None:
    content = document.at(body_pointer, document.raw).get("content") or {}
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


def body_value(document: Document, schema: dict, request: httpx.Request, content_type: str) -> object:
    content = request.content
    match content_type:
        case json_type if "json" in json_type:
            return json.loads(content)
        case "application/x-www-form-urlencoded":
            form: dict[str, list[str]] = urllib.parse.parse_qs(content.decode(), keep_blank_values=True)
            return coerce(
                document, schema, {key: values if len(values) > 1 else values[0] for key, values in form.items()}
            )
        case "multipart/form-data":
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
    it reached."""
    matched = match_operation(document, request)
    if matched is None:
        rejections.add(where, f"{request.method} {request.url} matches no operation of the document")
        return "?"
    (_, template, pointer, item_pointer), path_values = matched
    label = f"{request.method} {template}"
    items = list(request.url.params.multi_items())
    declared = parameters(document, pointer, item_pointer)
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
        reason = document.errors(schema_at, value)
        if reason is not None:
            rejections.add(f"{where} {label}", f"{location} parameter {name!r}={value!r}: {reason}")
    operation = document.at(pointer, document.raw)
    if "requestBody" in operation:
        body_at, body = document.resolve(f"{pointer}/requestBody")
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
            value = body_value(document, document.schema(schema_at), request, content_type)
            reason = document.errors(schema_at, value)
            if reason is not None:
                rejections.add(f"{where} {label}", f"body {json.dumps(value, default=str)[:400]}: {reason}")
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


def run(code: str) -> tuple[BaseException | None, dict[str, object]]:
    """Run one worked example as written, a streamed download it calls consumed;
    return what it raised and its namespace."""
    tree = ast.parse(code)
    if module_level_yield(tree):
        code = "def __worked():\n" + "".join(f"    {line}\n" for line in code.splitlines()) + "\n"
        code += "for _ in __worked():\n    pass\n"
        tree = ast.parse(code)
    tree = ast.fix_missing_locations(DrainStreams().visit(tree))
    namespace: dict[str, object] = {
        "__name__": "__worked_example__",
        "__drain": drain,
        "__drain_async": drain_async,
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
    arguments = parser.parse_args(argv)
    root = arguments.root.resolve()
    sys.path.insert(0, str(root / "src"))
    document = Document(arguments.spec)
    rejections = Rejections()
    proven: dict[str, int] = dict.fromkeys(arguments.unsatisfiable, 0)
    accepted = 0
    notes: list[str] = []
    for number, (source, code) in enumerate(documented.examples(root)):
        where = f"{source}_{number}"
        with Recorder() as recorder:
            raised, namespace = run(code)
        if not recorder.sent:
            detail = "".join(traceback.format_exception_only(raised)).strip() if raised else "no request"
            rejections.add(where, f"raised before it sent a request: {detail}\n{code}")
            continue
        for request in recorder.sent:
            mine = Rejections()
            label = validate_request(document, request, where, mine, notes, called_signature(code, namespace))
            if label in proven:
                if mine:
                    proven[label] += 1
                else:
                    rejections.add(f"{where} {label}", "is named unsatisfiable, but its schema accepts the request")
                continue
            if mine:
                rejections.extend(mine)
            else:
                accepted += 1
                if arguments.list_accepted:
                    print(f"accepted: {where} {label}")
    for label, count in proven.items():
        if count == 0:
            rejections.add(label, "is named unsatisfiable, but no worked call sent it")
    if arguments.rejections is not None:
        arguments.rejections.write_text(json.dumps(rejections), encoding="utf-8")
    if rejections:
        print("\n".join(rejections), file=sys.stderr)
        return 1
    if accepted == 0 and not any(proven.values()):
        print(f"{root}: no worked call sent a request", file=sys.stderr)
        return 2
    for note in notes:
        print(f"not an example value: {note}")
    print(
        f"{accepted} worked-call requests validate against their full schema, {sum(proven.values())} unsatisfiable ones are rejected"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
