"""The golden-reach store: what each golden test and hand-written fixture executed,
recorded so that it survives a rebuild, and the rule deciding what a change re-runs.

This module is the store's one reader and writer. `golden-reach.py measure` and
`handwritten-fixtures.py measure` write it, `report` reads it back, and the
`census-repin` verb (``tools/surface-census/census-repin.py``) carries it from a
saved base to the tree at ``HEAD``. The base artifact CI publishes
(``golden-reach-base-<sha>``, one ``base.json.gz``) is this store, byte for byte.

The document (``schema`` 1)
---------------------------
The artifact name, its one file, the top-level keys (``TOP_LEVEL``) and the drift
bound (``MAX_AGE_DAYS``, ``MAX_STEPS``) are the contract stated once in
``docs/openapi-surface-coverage.md`` ("Repinning: the store, the base and `just
census-repin`"), which ``reach_store_test.py`` holds these constants to. This
reader refuses any ``schema`` but 1. What the contract leaves to it is below.

**A function key** is ``<file>::<path>``: the repository-relative source file,
then the item path inside it, read off the source — modules by name, an
inherent method as ``Type::name``, a trait impl's method as
``<Type as Trait>::name``, a trait's default method as ``Trait::name``, and a
``fn`` nested in a ``fn`` as ``outer::inner``. Generic parameters are dropped, so
every instantiation of a generic function is one key, and a closure is part of
the ``fn`` item enclosing it (its regions, and its tokens in that item's digest).
Two items of one file with the same path (``#[cfg(windows)]`` and
``#[cfg(not(windows))]`` twins) are told apart by a ``#2``, ``#3`` suffix in
source order. Every file also has the pseudo-function ``<file>::{items}``: the
file's tokens outside every ``fn`` item, attributes of those items included,
which owns any counter region outside a ``fn`` (a ``const`` initializer). Items
under ``#[cfg(test)]`` are not part of either: the measured binaries never
compile them.

``start``/``end`` are the item's 1-indexed first and last line, ``digest`` the
SHA-256 (first 32 hex digits) of its **normalized token stream** — every token
of the item, attributes included, comments and whitespace dropped. Optional final
commas in ordinary lists are dropped for rustfmt reflow; single-element tuple
commas and every comma inside a macro invocation, macro definition or attribute
are retained because those can carry meaning — and
``regions`` the item's counter regions (executed or not: the *universe*), in
the region encoding below, sorted.

**The region encoding.** A region is ``[t0, o0, t1, o1]``: its start and its
(exclusive) end, each a token index into its function's token stream and a byte
offset from that token's first byte — the start from the last token starting at
or before it, the end from the last token starting before it (so an end right
after a token is that token's length, whatever follows it). Because the position is relative to the
item's own tokens, it maps every region exactly onto its line and column in any
later tree where the item's digest is unchanged, through comments, whitespace
and rustfmt reflow inside or above it. llvm-cov reports byte columns; a
boundary that falls inside whitespace (none does in crozier's measured regions
today) is kept as an offset past the token before it, exact while that
whitespace is.

**An entry** is ``{"commit": <40-hex>, "regions": {<function key>: [i, …]}}``:
the commit the test (or fixture) last executed at, and per function it
executed, the indices of its executed regions into that function's
``regions``. The set of keys is the set of functions the run executed. A
fixture entry declaring a generation setting also carries ``"control"``, the
same map for its run without the setting.

The carry rule
--------------
``plan`` decides what a step re-runs; the rule it implements is stated for
readers in the coverage index beside the contract, and ``reach_store_test.py``
proves each of its cases over a real git history.
"""

from __future__ import annotations

import bisect
import contextlib
import datetime
import difflib
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import tomllib
import zlib
from collections.abc import Generator, Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from types import MappingProxyType
from typing import IO, Any, NamedTuple, NoReturn, NotRequired, TypedDict

SCHEMA = 1
ITEMS = "{items}"
DIGEST_HEX = 32
MAX_AGE_DAYS = 7
MAX_STEPS = 20
REPIN = "just census-repin"
SHA = re.compile(r"[0-9a-f]{40}")
DIGEST = re.compile(rf"[0-9a-f]{{{DIGEST_HEX}}}")
# A golden test or hand-written fixture name: it becomes a file name, so no path in it.
NAME = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]*")


class StoreError(ValueError):
    """A store that is not schema 1, or not one this module wrote."""


def fail(message: str) -> NoReturn:
    raise SystemExit(f"golden-reach: {message}")


class Token(NamedTuple):
    """One Rust token: byte offsets `[start, end)` into its file, and its text."""

    start: int
    end: int
    text: str


_IDENT = re.compile(r"(?:r#)?[A-Za-z_\x80-\xff][A-Za-z0-9_\x80-\xff]*")
_NUMBER = re.compile(r"[0-9][0-9A-Za-z_]*(?:\.[0-9][0-9A-Za-z_]*)?")
_RAW = re.compile(r'(?:b|c)?r(#*)"')
_PREFIXED = re.compile(r'(?:b|c)?"')


def tokenize(source: bytes) -> list[Token]:
    """Every token of a Rust source file, comments and whitespace dropped.

    Strings, raw strings, char and byte literals are one token each (so their
    braces and quotes never desynchronize a scan); punctuation is one token per
    character, which keeps every counter-region boundary on a token boundary.
    Bytes are read as Latin-1, so offsets are byte offsets.
    """
    text = source.decode("latin-1")
    tokens: list[Token] = []
    i, n = 0, len(text)
    while i < n:
        match text[i]:
            case " " | "\t" | "\r" | "\n" | "\f" | "\v":
                i += 1
            case "/" if text.startswith("//", i):
                newline = text.find("\n", i)
                i = n if newline == -1 else newline + 1
            case "/" if text.startswith("/*", i):
                i = _comment_end(text, i)
            case _:
                end = _token_end(text, i)
                tokens.append(Token(i, end, text[i:end]))
                i = end
    return tokens


def _comment_end(text: str, i: int) -> int:
    """Just past the (nested) block comment opening at `i`."""
    depth, i = 1, i + 2
    while i < len(text) and depth:
        if text.startswith("/*", i):
            depth, i = depth + 1, i + 2
        elif text.startswith("*/", i):
            depth, i = depth - 1, i + 2
        else:
            i += 1
    return i


def _token_end(text: str, i: int) -> int:
    """Just past the token starting at `i`: a literal whole, an identifier or number, else one character."""
    n, c = len(text), text[i]
    char = i + (1 if c == "'" else 2)
    match c:
        case _ if (raw := _RAW.match(text, i)) is not None:
            closer = '"' + raw.group(1)
            end = text.find(closer, raw.end())
            return n if end == -1 else end + len(closer)
        case _ if (quoted := _PREFIXED.match(text, i)) is not None:
            j = quoted.end()
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            return min(j + 1, n)
        case "'" | "b" if (c == "'" or text.startswith("b'", i)) and (width := _char_width(text, char)):
            return char + width + 1
        case "'":
            # A lifetime or label: the quote and the identifier after it.
            ident = _IDENT.match(text, i + 1)
            return ident.end() if ident else i + 1
        case _ if (ident := _IDENT.match(text, i)) is not None:
            return ident.end()
        case _ if (number := _NUMBER.match(text, i)) is not None:
            return number.end()
        case _:
            return i + 1


def _char_width(text: str, j: int) -> int:
    """The width of a char literal's body starting at `j` (after its quote), or 0 for a lifetime."""
    if j >= len(text):
        return 0
    if text[j] == "\\":
        close = text.find("'", j + 2)
        return close - j if close != -1 and close - j <= 12 else 0
    lead = ord(text[j])
    width = 1 if lead < 0x80 else 2 if lead < 0xE0 else 3 if lead < 0xF0 else 4
    return width if text.startswith("'", j + width) else 0


def _matches(tokens: list[Token]) -> dict[int, int]:
    """Opening bracket index -> its closing index, for `()`, `[]` and `{}`."""
    stack: list[int] = []
    out: dict[int, int] = {}
    for index, token in enumerate(tokens):
        match token.text:
            case "(" | "[" | "{":
                stack.append(index)
            case ")" | "]" | "}" if stack:
                out[stack.pop()] = index
    return out


@dataclass
class Unit:
    """One `fn` item: its token span (attributes from `first`, the item proper from `item`)."""

    key: str
    first: int
    item: int
    last: int
    const_fn: bool
    trait_ctx: bool
    golden_name: str = ""


@dataclass
class Item:
    """One item at module, impl or trait level (the e2e suite's attribution reads these)."""

    key: str
    kind: str
    first: int
    last: int
    attributes: tuple[str, ...]


@dataclass
class ParsedFile:
    """A source file's tokens, its `fn` units, its other items and its test-only spans."""

    path: str
    source: bytes
    tokens: list[Token]
    units: list[Unit]
    items: list[Item]
    test_spans: list[tuple[int, int]]
    test_modules: list[str]
    line_starts: list[int] = field(default_factory=list)

    def position(self, offset: int) -> tuple[int, int]:
        """A byte offset as llvm-cov's 1-based `(line, column)`."""
        line = bisect.bisect_right(self.line_starts, offset)
        return line, offset - self.line_starts[line - 1] + 1

    def offset(self, line: int, column: int) -> int:
        return self.line_starts[line - 1] + column - 1


_QUALIFIERS = {"pub", "const", "async", "unsafe", "extern", "default", "safe"}
_ITEM_KEYWORDS = {"fn", "mod", "impl", "trait", "struct", "enum", "union", "type", "const", "static", "use"}


def _is_cfg_test(tokens: list[Token], lo: int, hi: int) -> bool:
    return [t.text for t in tokens[lo:hi]] == ["cfg", "(", "test", ")"]


def parse(path: str, source: bytes) -> ParsedFile:
    """Every `fn` unit and item of one Rust source file, keyed as the module docstring says."""
    tokens = tokenize(source)
    match = _matches(tokens)
    units: list[Unit] = []
    items: list[Item] = []
    test_spans: list[tuple[int, int]] = []
    test_modules: list[str] = []
    _scan_items(tokens, match, 0, len(tokens), [], False, units, items, test_spans, test_modules)
    seen: dict[str, int] = {}
    for unit in units:
        seen[unit.key] = seen.get(unit.key, 0) + 1
        if seen[unit.key] > 1:
            unit.key = f"{unit.key}#{seen[unit.key]}"
    starts = [0] + [index + 1 for index, byte in enumerate(source) if byte == 0x0A]
    return ParsedFile(path, source, tokens, units, items, test_spans, test_modules, starts)


def _attributes(tokens: list[Token], match: dict[int, int], i: int, hi: int) -> tuple[int, bool, list[str]]:
    """Skip the outer attributes at `i`; return where the item starts, whether one is `cfg(test)`, and their texts."""
    test = False
    texts: list[str] = []
    while i < hi and tokens[i].text == "#":
        j = i + 1
        if j < hi and tokens[j].text == "!":
            j += 1
        if j < hi and tokens[j].text == "[" and j in match:
            close = match[j]
            test = test or _is_cfg_test(tokens, j + 1, close)
            texts.append("".join(t.text for t in tokens[j + 1 : close]))
            i = close + 1
        else:
            break
    return i, test, texts


def _item_end(tokens: list[Token], match: dict[int, int], i: int, hi: int, kind: str) -> int:
    """The last token index of the item whose keyword is at `i`."""
    statement = kind in {"const", "static", "use", "type", "crate", "let"}
    j = i
    while j < hi:
        text = tokens[j].text
        if text == ";":
            return j
        if text in ("(", "[") and j in match:
            j = match[j] + 1
            continue
        if text == "{" and j in match:
            if statement:
                j = match[j] + 1
                continue
            return match[j]
        j += 1
    return hi - 1


def _type_name(tokens: list[Token], lo: int, hi: int) -> str:
    """The last path segment's identifier of a type in `tokens[lo:hi]`, generics dropped."""
    depth, name = 0, ""
    for index in range(lo, hi):
        text = tokens[index].text
        match text:
            case "<":
                depth += 1
            # The `>` of a `->` closes nothing.
            case ">" if not (index and tokens[index - 1].text == "-"):
                depth -= 1
            case "dyn" | "mut" | "const" | "for" | "where" | "impl":
                pass
            case _ if depth == 0 and _IDENT.fullmatch(text):
                name = text
    return name.removeprefix("r#") or "_"


def _scan_items(
    tokens: list[Token],
    match: dict[int, int],
    lo: int,
    hi: int,
    path: list[str],
    trait_ctx: bool,
    units: list[Unit],
    items: list[Item],
    test_spans: list[tuple[int, int]],
    test_modules: list[str],
) -> None:
    i = lo
    while i < hi:
        first = i
        i, test, attributes = _attributes(tokens, match, i, hi)
        if i >= hi:
            break
        if tokens[i].text == ";":
            i += 1
            continue
        start = i
        while i < hi and (tokens[i].text in _QUALIFIERS or (tokens[i].text.startswith('"') and i > start)):
            if tokens[i].text == "pub" and i + 1 < hi and tokens[i + 1].text == "(" and i + 1 in match:
                i = match[i + 1] + 1
                continue
            if tokens[i].text == "const" and i + 1 < hi and tokens[i + 1].text not in _QUALIFIERS | {"fn"}:
                break
            if tokens[i].text == "default" and i + 1 < hi and tokens[i + 1].text not in _QUALIFIERS | {"fn", "type"}:
                break
            i += 1
        if i >= hi:
            break
        keyword = tokens[i].text
        # A macro invocation or `macro_rules!` at item level: one opaque item.
        if i + 1 < hi and tokens[i + 1].text == "!" and keyword not in _ITEM_KEYWORDS:
            j = i + 2
            if j < hi and _IDENT.fullmatch(tokens[j].text):
                j += 1
            end = match.get(j, j) if j < hi else hi - 1
            if end + 1 < hi and tokens[end + 1].text == ";":
                end += 1
            label = f"macro_rules! {tokens[i + 2].text}" if keyword == "macro_rules" and i + 2 < hi else f"{keyword}!"
            items.append(Item("::".join([*path, label]), "macro", first, end, tuple(attributes)))
            if test:
                test_spans.append((first, end))
            i = end + 1
            continue
        if keyword == "extern" and i + 1 < hi and tokens[i + 1].text == "crate":
            keyword = "crate"
        end = _item_end(tokens, match, i, hi, keyword)
        name = tokens[i + 1].text.removeprefix("r#") if i + 1 < hi else ""
        if test:
            test_spans.append((first, end))
            if keyword == "mod" and tokens[end].text == ";":
                test_modules.append(name)
            i = end + 1
            continue
        match keyword:
            case "fn" if _IDENT.fullmatch(name):
                body = _fn_body(tokens, match, i, end + 1)
                const_fn = any(t.text == "const" for t in tokens[start:i])
                key = "::".join([*path, name])
                items.append(Item(key, "fn", first, end, tuple(attributes)))
                if body is not None:
                    units.append(Unit(key, first, start, end, const_fn, trait_ctx))
                    _scan_nested(tokens, match, body + 1, end, [*path, name], units)
            case "mod" if tokens[end].text == "}":
                items.append(Item("::".join([*path, name]), "mod", first, end, tuple(attributes)))
                opening = _first_brace(tokens, i, end)
                _scan_items(
                    tokens, match, opening + 1, end, [*path, name], False, units, items, test_spans, test_modules
                )
            case "impl" | "trait" if tokens[end].text == "}":
                opening = _first_brace(tokens, i, end)
                if keyword == "trait":
                    owner, inside_trait = name, True
                else:
                    header = list(range(i + 1, opening))
                    at_for = next(
                        (k for k in header if tokens[k].text == "for" and _depth(tokens, i + 1, k) == 0),
                        None,
                    )
                    where = next((k for k in header if tokens[k].text == "where"), opening)
                    if at_for is not None:
                        trait = _type_name(tokens, i + 1, at_for)
                        owner, inside_trait = f"<{_type_name(tokens, at_for + 1, where)} as {trait}>", True
                    else:
                        owner, inside_trait = _type_name(tokens, i + 1, where), False
                items.append(Item("::".join([*path, f"{keyword} {owner}"]), keyword, first, end, tuple(attributes)))
                _scan_items(
                    tokens,
                    match,
                    opening + 1,
                    end,
                    [*path, owner],
                    inside_trait,
                    units,
                    items,
                    test_spans,
                    test_modules,
                )
            case _:
                label = name if _IDENT.fullmatch(name) else keyword
                items.append(Item("::".join([*path, f"{keyword} {label}"]), keyword, first, end, tuple(attributes)))
        i = end + 1


def _depth(tokens: list[Token], lo: int, hi: int) -> int:
    depth = 0
    for index in range(lo, hi):
        match tokens[index].text:
            case "<":
                depth += 1
            # The `>` of a `->` closes nothing.
            case ">" if tokens[index - 1].text != "-":
                depth -= 1
    return depth


def _first_brace(tokens: list[Token], lo: int, hi: int) -> int:
    return next(k for k in range(lo, hi + 1) if tokens[k].text == "{")


def _fn_body(tokens: list[Token], match: dict[int, int], i: int, hi: int) -> int | None:
    """The `{` opening the body of the `fn` at `i`, or None for a declaration."""
    j = i + 2
    while j < hi:
        text = tokens[j].text
        if text == ";":
            return None
        if text in ("(", "[") and j in match:
            j = match[j] + 1
            continue
        if text == "{":
            return j
        j += 1
    return None


def _scan_nested(tokens: list[Token], match: dict[int, int], lo: int, hi: int, path: list[str], units: list[Unit]):
    """Every `fn` item nested inside a function body, as `outer::inner`."""
    j = lo
    while j < hi:
        if tokens[j].text == "fn" and j + 1 < hi and _IDENT.fullmatch(tokens[j + 1].text):
            body = _fn_body(tokens, match, j, hi)
            if body is None or body not in match:
                j += 1
                continue
            start = j
            while start > lo and tokens[start - 1].text in _QUALIFIERS:
                start -= 1
            first = start
            while first > lo and tokens[first - 1].text == "]":
                opening = next((k for k, v in match.items() if v == first - 1), None)
                if opening is None or opening - 1 < lo or tokens[opening - 1].text != "#":
                    break
                first = opening - 1
            end = match[body]
            name = tokens[j + 1].text.removeprefix("r#")
            const_fn = any(t.text == "const" for t in tokens[start:j])
            units.append(Unit("::".join([*path, name]), first, start, end, const_fn, False))
            _scan_nested(tokens, match, body + 1, end, [*path, name], units)
            j = end + 1
            continue
        j += 1


def _digest(texts: Iterable[str]) -> str:
    joined = "\x1f".join(texts).encode("latin-1")
    return hashlib.sha256(joined).hexdigest()[:DIGEST_HEX]


@dataclass
class Function:
    """One function key of a tree: where its tokens are, and their digest."""

    key: str
    file: ParsedFile
    indices: list[int]  # token indices into `file.tokens`, in order
    digest: str
    start: int
    end: int
    const_fn: bool = False
    trait_ctx: bool = False
    _starts: list[int] = field(default_factory=list)

    def encode(self, offset: int, *, end: bool = False) -> list[int]:
        """A byte offset as `[token index, offset from that token's start]` within this function.

        A start counts from the last token starting at or before it; an (exclusive)
        end from the last token starting before it, so an end right after a token is
        that token's length whatever follows it — a bracket at once, or a trailing
        comma and a newline after a reflow.
        """
        if not self._starts:
            self._starts = [self.file.tokens[k].start for k in self.indices]
        k = max((bisect.bisect_left if end else bisect.bisect_right)(self._starts, offset) - 1, 0)
        return [k, offset - self._starts[k]]

    def decode(self, position: list[int]) -> int:
        if not self._starts:
            self._starts = [self.file.tokens[k].start for k in self.indices]
        if not 0 <= position[0] < len(self._starts):
            raise StoreError(f"{self.key}: token index {position[0]} is outside its {len(self._starts)} tokens")
        offset = self._starts[position[0]] + position[1]
        if offset > len(self.file.source):
            raise StoreError(f"{self.key}: offset {position} lands past the end of {self.file.path}")
        if not self._starts[0] <= offset <= self.file.tokens[self.indices[-1]].end:
            raise StoreError(f"{self.key}: offset {position} lands outside its function")
        return offset


@dataclass
class Tree:
    """The measured crate's sources at one tree: every function key, and how to place a region."""

    root: Path
    functions: dict[str, Function]
    files: dict[str, ParsedFile]
    _spans: dict[str, list[tuple[int, int, Function]]] = field(default_factory=dict)
    _starts: dict[str, list[int]] = field(default_factory=dict)

    def owner(self, file: str, offset: int) -> Function | None:
        """The innermost `fn` item holding `offset`, else the file's `{items}` pseudo-function.

        Items nest or are disjoint, so walking back from the last item starting at
        or before `offset`, the first that still holds it is the innermost.
        """
        spans = self._spans.get(file)
        if spans is None:
            parsed = self.files.get(file)
            if parsed is None:
                return None
            spans = []
            for function in self.functions.values():
                if function.file is parsed and not function.key.endswith(f"::{ITEMS}"):
                    lo = parsed.tokens[function.indices[0]].start
                    hi = parsed.tokens[function.indices[-1]].end
                    spans.append((lo, hi, function))
            spans.sort(key=lambda span: (span[0], -span[1]))
            self._spans[file] = spans
            self._starts[file] = [span[0] for span in spans]
        index = bisect.bisect_right(self._starts[file], offset) - 1
        while index >= 0:
            lo, hi, function = spans[index]
            if offset < hi:
                return function
            index -= 1
        return self.functions.get(f"{file}::{ITEMS}")

    def encode(self, file: str, region: Iterable[int]) -> tuple[str, list[int]] | None:
        """`(function key, [t0, o0, t1, o1])` for an llvm-cov `[line, col, line, col]` region of `file`."""
        line0, col0, line1, col1 = region
        parsed = self.files.get(file)
        if parsed is None:
            return None
        start, end = parsed.offset(line0, col0), parsed.offset(line1, col1)
        function = self.owner(file, start)
        if function is None:
            return None
        return function.key, function.encode(start) + function.encode(end, end=True)

    def decode(self, key: str, encoded: list[int]) -> tuple[str, tuple[int, int, int, int]]:
        function = self.functions.get(key)
        if function is None:
            raise StoreError(f"function {key} is not in this tree")
        parsed = function.file
        start, end = function.decode(encoded[:2]), function.decode(encoded[2:])
        if start > end:
            raise StoreError(f"{key}: decoded region {encoded} starts after its end")
        line0, col0 = parsed.position(start)
        line1, col1 = parsed.position(end)
        return parsed.path, (line0, col0, line1, col1)

    def table(self) -> dict[str, FunctionRecord]:
        """Every function's record at this tree, its counter regions not yet known (empty)."""
        return {
            key: {
                "file": function.file.path,
                "start": function.start,
                "end": function.end,
                "digest": function.digest,
                "regions": [],
            }
            for key, function in sorted(self.functions.items())
        }


def _module_file(directory: Path, base: Path, name: str) -> list[Path]:
    return [directory / f"{name}.rs", directory / name / "mod.rs", base / name / f"{name}.rs"]


# These words introduce a grouped expression or pattern, rather than a call's
# argument list. `fn(T,)`, `Fn(T,)`, constructors and ordinary calls are lists.
_GROUP_BEFORE_PAREN = frozenset(
    {
        "return",
        "break",
        "yield",
        "if",
        "while",
        "match",
        "for",
        "in",
        "let",
        "else",
        "loop",
        "async",
        "move",
        "unsafe",
        "const",
        "static",
        "type",
        "where",
        "as",
        "impl",
        "trait",
        "struct",
        "enum",
        "mod",
        "use",
        "pub",
        "mut",
        "ref",
        "dyn",
        "await",
    }
)


def _formatting_commas(tokens: list[Token]) -> list[bool]:
    """Commas rustfmt may add to ordinary lists, never punctuation a macro can inspect.

    A singleton tuple's comma is its type/value/pattern constructor. In a call
    or parameter list a final comma is optional; in other parentheses it is
    optional only when another top-level comma already makes a tuple. Angle
    pairs and closure parameter pipes are skipped while counting, so commas
    inside either cannot turn a singleton tuple into an apparent multi-element
    tuple. A comparison or bitwise expression mistaken for a delimiter pair
    only preserves an extra comma (a conservative re-run).
    """
    pairs = _matches(tokens)
    opened = {end: start for start, end in pairs.items()}
    protected = [False] * len(tokens)

    def protect(start: int) -> None:
        if start in pairs:
            for index in range(start, pairs[start] + 1):
                protected[index] = True

    for index, token in enumerate(tokens):
        match token.text:
            case "#":
                start = index + 1
                if start < len(tokens) and tokens[start].text == "!":
                    start += 1
                if start < len(tokens) and tokens[start].text == "[":
                    protect(start)
            case "!" if index and index + 1 in pairs:
                previous = tokens[index - 1].text
                raw = index >= 3 and [t.text for t in tokens[index - 3 : index - 1]] == ["r", "#"]
                if _IDENT.fullmatch(previous) and (previous not in _GROUP_BEFORE_PAREN or raw):
                    protect(index + 1)
            case "macro_rules" if index + 1 < len(tokens) and tokens[index + 1].text == "!":
                # The name can be a raw identifier (`r#name`), too.
                for start in range(index + 2, min(index + 6, len(tokens))):
                    if start in pairs:
                        protect(start)
                        break

    def multiple_tuple_elements(start: int, end: int) -> bool:
        top, index = [], start + 1
        while index < end:
            if index in pairs:
                index = pairs[index] + 1
            else:
                top.append(index)
                index += 1
        angles, angle_pairs = [], {}
        pipe, pipe_pairs = None, {}
        for index in top:
            if tokens[index].text == "|":
                if pipe is None:
                    pipe = index
                else:
                    pipe_pairs[pipe] = index
                    pipe = None
            if tokens[index].text == "<":
                angles.append(index)
            elif tokens[index].text == ">" and angles and (not index or tokens[index - 1].text not in ("-", "=")):
                angle_pairs[angles.pop()] = index
        commas, skip = 0, -1
        for index in top:
            if index <= skip:
                continue
            if index in angle_pairs:
                skip = angle_pairs[index]
            elif index in pipe_pairs:
                skip = pipe_pairs[index]
            elif tokens[index].text == ",":
                commas += 1
        return commas > 1

    excluded = [False] * len(tokens)
    for index, token in enumerate(tokens[:-1]):
        closer = tokens[index + 1].text
        if token.text != "," or protected[index] or closer not in (")", "]", "}", ">"):
            continue
        if closer == ")":
            start = opened.get(index + 1)
            if start is None:
                continue
            previous = tokens[start - 1].text if start else ""
            raw = start >= 3 and [t.text for t in tokens[start - 3 : start - 1]] == ["r", "#"]
            call = (
                (bool(_IDENT.fullmatch(previous)) and (previous not in _GROUP_BEFORE_PAREN or raw))
                or previous in (")", "]")
                or (previous == ">" and start >= 2 and tokens[start - 2].text != "-")
            )
            if not call and not multiple_tuple_elements(start, index + 1):
                continue
        excluded[index] = True
    return excluded


def read_tree(root: Path, sources: Mapping[str, bytes] | None = None) -> Tree:
    """Parse every `src/**/*.rs` of the tree at `root` (or of `sources`, `path -> bytes`).

    A file only a `#[cfg(test)] mod name;` declares is test-only and not measured.
    """
    if sources is None:
        sources = {
            path.relative_to(root).as_posix(): path.read_bytes()
            for path in sorted((root / "src").rglob("*.rs"))
            if path.is_file()
        }
    parsed = {path: parse(path, data) for path, data in sorted(sources.items())}
    test_only: set[str] = set()
    for path, file in parsed.items():
        here = Path(path)
        directory = here.parent if here.name in ("mod.rs", "lib.rs", "main.rs") else here.parent / here.stem
        for name in file.test_modules:
            for candidate in _module_file(directory, here.parent, name):
                test_only.add(candidate.as_posix())
    functions: dict[str, Function] = {}
    files: dict[str, ParsedFile] = {}
    for path, file in parsed.items():
        if path in test_only:
            continue
        files[path] = file
        excluded = _formatting_commas(file.tokens)
        inside = [False] * len(file.tokens)
        tested = [False] * len(file.tokens)
        for lo, hi in file.test_spans:
            for k in range(lo, hi + 1):
                tested[k] = True
        for unit in file.units:
            if tested[unit.item]:
                continue
            indices = [k for k in range(unit.first, unit.last + 1) if not excluded[k]]
            key = f"{path}::{unit.key}"
            functions[key] = Function(
                key,
                file,
                indices,
                _digest(file.tokens[k].text for k in indices),
                file.position(file.tokens[unit.first].start)[0],
                file.position(file.tokens[unit.last].start)[0],
                unit.const_fn,
                unit.trait_ctx,
            )
            for k in range(unit.item, unit.last + 1):
                inside[k] = True
        rest = [k for k in range(len(file.tokens)) if not inside[k] and not excluded[k] and not tested[k]]
        last_line = file.position(max(len(file.source) - 1, 0))[0]
        functions[f"{path}::{ITEMS}"] = Function(
            f"{path}::{ITEMS}",
            file,
            rest,
            _digest(file.tokens[k].text for k in rest),
            1,
            last_line,
        )
    return Tree(root, functions, files)


class FunctionRecord(TypedDict):
    """One `functions` value: where the item is in its tree, its token digest, its counter regions."""

    file: str
    start: int
    end: int
    digest: str
    regions: list[list[int]]


class Entry(TypedDict):
    """One `tests` or `fixtures` value: the commit it last ran at, and per function its executed regions."""

    commit: str
    regions: dict[str, list[int]]
    control: NotRequired[dict[str, list[int]]]


class Store(TypedDict):
    """A schema-1 store, its keys exactly `TOP_LEVEL`."""

    schema: int
    commit: str
    rustc: str
    llvm: str
    full_at: str
    steps_since_full: int
    measured_at: str
    tests: dict[str, Entry]
    fixtures: dict[str, Entry]
    functions: dict[str, FunctionRecord]


# The schema-1 keys, in the order the contract lists them: the model's own fields.
TOP_LEVEL = tuple(Store.__annotations__)


def _valid_regions(value: Any) -> bool:
    """Token-relative regions: four whole numbers each, the start not after the end.

    Whether a token index lies inside its function is known only against a tree,
    so `Tree.decode` refuses one that does not.
    """
    return isinstance(value, list) and all(
        isinstance(r, list)
        and len(r) == 4
        and all(type(n) is int and n >= 0 for n in r)
        and (r[0], r[1]) <= (r[2], r[3])
        for r in value
    )


def _valid_entry(value: Any, functions: Mapping[str, Any]) -> bool:
    if not isinstance(value, dict) or not isinstance(value.get("commit"), str) or not SHA.fullmatch(value["commit"]):
        return False
    for name in ("regions", "control"):
        if name == "control" and name not in value:
            continue
        executed = value.get(name)
        if not isinstance(executed, dict):
            return False
        for key, indices in executed.items():
            universe = functions.get(key, {}).get("regions")
            if (
                universe is None
                or not isinstance(indices, list)
                or not all(type(i) is int and 0 <= i < len(universe) for i in indices)
            ):
                return False
    return True


def validate(store: Any, where: str) -> Store:
    """`store` if it is a schema-1 store, else a `StoreError` naming what is wrong."""
    if not isinstance(store, dict):
        raise StoreError(f"{where} is not a JSON object")
    if type(store.get("schema")) is not int or store["schema"] != SCHEMA:
        raise StoreError(f"{where} is schema {store.get('schema')!r}; this reader reads schema {SCHEMA} only")
    if set(store) != set(TOP_LEVEL):
        raise StoreError(f"{where} carries the keys {sorted(store)}, not exactly {list(TOP_LEVEL)}")
    for name in ("commit", "full_at"):
        if not isinstance(store[name], str) or not SHA.fullmatch(store[name]):
            raise StoreError(f"{where}'s `{name}` is not a 40-hex commit")
    if type(store["steps_since_full"]) is not int or store["steps_since_full"] < 0:
        raise StoreError(f"{where}'s `steps_since_full` is not a whole number")
    if not all(isinstance(store[name], str) and store[name] for name in ("rustc", "llvm", "measured_at")):
        raise StoreError(f"{where}'s `rustc`, `llvm` and `measured_at` must be non-empty strings")
    try:
        measured_at(store)
    except ValueError as error:
        raise StoreError(f"{where}'s `measured_at` is not ISO 8601 ({error})") from error
    functions = store["functions"]
    if not isinstance(functions, dict) or not all(
        isinstance(key, str)
        and isinstance(value, dict)
        and isinstance(value.get("file"), str)
        and key.startswith(f"{value['file']}::")
        and type(value.get("start")) is int
        and type(value.get("end")) is int
        and 1 <= value["start"] <= value["end"]
        and isinstance(value.get("digest"), str)
        and DIGEST.fullmatch(value["digest"]) is not None
        and _valid_regions(value.get("regions"))
        for key, value in functions.items()
    ):
        raise StoreError(
            f"{where}'s `functions` is not a map of `<file>::<path>` -> its file, a 1-based start <= end, "
            f"a {DIGEST_HEX}-hex digest and token-relative regions"
        )
    for name in ("tests", "fixtures"):
        entries = store[name]
        if not isinstance(entries, dict) or not all(NAME.fullmatch(key) for key in entries):
            raise StoreError(f"{where}'s `{name}` names an entry that is not a plain test or fixture name")
        if not all(_valid_entry(e, functions) for e in entries.values()):
            raise StoreError(f"{where}'s `{name}` holds an entry that is not a commit and executed-region indices")
    return store


def measured_at(store: Mapping[str, object]) -> datetime.datetime:
    stamp = datetime.datetime.fromisoformat(str(store["measured_at"]).replace("Z", "+00:00"))
    return stamp if stamp.tzinfo else stamp.replace(tzinfo=datetime.UTC)


def load(path: Path) -> Store:
    """Read a store (gzip JSON) and validate it, or raise `StoreError`."""
    try:
        with gzip.open(path, "rt", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError, EOFError, zlib.error) as error:
        raise StoreError(f"{path} is not a gzip-compressed JSON store ({error})") from error
    return validate(data, str(path))


def save(store: Store, path: Path) -> None:
    """Write `store` to `path` atomically, gzip-compressed and byte-stable for one content."""
    validate(store, "the store being written")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    payload = json.dumps(store, sort_keys=True, separators=(",", ":")).encode("utf-8")
    with temporary.open("wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0, filename="") as handle:
        handle.write(payload)
    os.replace(temporary, path)


def toolchain(root: Path) -> tuple[str, str]:
    """Opaque identities from `rustc -vV`: release/hash/host, and its bundled LLVM version."""
    run = subprocess.run(["rustc", "-vV"], cwd=root, capture_output=True, text=True)
    if run.returncode != 0:
        fail(f"`rustc -vV` exited {run.returncode}: {run.stderr.strip()[-300:]}; install the pinned toolchain")
    fields = dict(line.split(": ", 1) for line in run.stdout.splitlines() if ": " in line)
    missing = [
        name
        for name in ("release", "commit-hash", "LLVM version", "host")
        if not fields.get(name, "").strip() or fields[name] in ("?", "unknown")
    ]
    if missing:
        fail(f"`rustc -vV` omitted a usable {', '.join(missing)}; install the pinned toolchain before measuring")
    return f"{fields['release']} {fields['commit-hash']} {fields['host']}", fields["LLVM version"]


def now_iso() -> str:
    return datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds").replace("+00:00", "Z")


def universe_table(tree: Tree, universe: Mapping[str, Iterable[Iterable[int]]]) -> dict[str, FunctionRecord]:
    """The store's `functions` for `tree`, each with its counter regions from an llvm-cov universe."""
    table = tree.table()
    regions: dict[str, set[tuple[int, ...]]] = {key: set() for key in table}
    for file, spans in universe.items():
        for span in spans:
            placed = tree.encode(file, span)
            if placed is not None:
                regions.setdefault(placed[0], set()).add(tuple(placed[1]))
    for key, value in table.items():
        value["regions"] = [list(r) for r in sorted(regions.get(key, ()))]
    return table


RegionIndex = Mapping[str, Mapping[tuple[int, ...], int]]


def region_index(functions: Mapping[str, FunctionRecord]) -> RegionIndex:
    """Each function's counter regions by position: what `entry_regions` looks every executed one up in."""
    return {key: {tuple(r): i for i, r in enumerate(value["regions"])} for key, value in functions.items()}


def entry_regions(tree: Tree, index: RegionIndex, hit: Mapping[str, Iterable[Iterable[int]]]) -> dict[str, list[int]]:
    """An entry's `regions` map: per function, the indices of `hit`'s regions in its `region_index`."""
    out: dict[str, set[int]] = {}
    for file, spans in hit.items():
        for span in spans:
            placed = tree.encode(file, span)
            if placed is None:
                continue
            position = index.get(placed[0], {}).get(tuple(placed[1]))
            if position is None:
                fail(
                    f"an executed region of {file} {list(span)} is not one of {placed[0]}'s counter regions; "
                    f"the export and the build disagree — re-run `{REPIN}`"
                )
            out.setdefault(placed[0], set()).add(position)
    return {key: sorted(indices) for key, indices in sorted(out.items())}


def remap(
    entry_map: Mapping[str, list[int]], old: Mapping[str, FunctionRecord], new: Mapping[str, FunctionRecord]
) -> dict[str, list[int]] | None:
    """Carry an entry's indices from `old`'s universe to `new`'s; None when a region is gone."""
    out: dict[str, list[int]] = {}
    for key, indices in entry_map.items():
        if key not in new:
            return None
        where = {tuple(r): i for i, r in enumerate(new[key]["regions"])}
        moved = []
        for i in indices:
            position = where.get(tuple(old[key]["regions"][i]))
            if position is None:
                return None
            moved.append(position)
        out[key] = sorted(moved)
    return out


def positions(
    tree: Tree, functions: Mapping[str, FunctionRecord], indices: Mapping[str, list[int]] | None = None
) -> dict[str, set[tuple[int, int, int, int]]]:
    """Absolute llvm-cov regions per file: the universe, or one entry's executed set."""
    out: dict[str, set[tuple[int, int, int, int]]] = {}
    for key, value in functions.items():
        chosen = value["regions"] if indices is None else [value["regions"][i] for i in indices.get(key, ())]
        for encoded in chosen:
            file, region = tree.decode(key, encoded)
            out.setdefault(file, set()).add(region)
    return out


def stale_functions(tree: Tree, functions: Mapping[str, FunctionRecord]) -> list[str]:
    """The keys whose digest in `functions` differs from `tree` (or that only one side has)."""
    here = {key: function.digest for key, function in tree.functions.items()}
    there = {key: value["digest"] for key, value in functions.items()}
    return sorted(key for key in here.keys() | there.keys() if here.get(key) != there.get(key))


def _name(key: str) -> str:
    """The identifier a function key's definition spells: its last path segment."""
    return key.rsplit("::", 1)[1]


def _renamable(key: str) -> bool:
    """A key a rename or move can carry: a plain or nested `fn`, never a twin, trait item or `{items}`."""
    name = _name(key)
    return name != ITEMS and "#" not in name and " as " not in key


def _spelled_as(function: Function, names: Mapping[str, str]) -> str:
    """`function`'s digest with every identifier `names` renamed spelled as it was before the rename."""
    tokens = function.file.tokens
    return _digest(names.get(tokens[k].text, tokens[k].text) for k in function.indices)


def renames(tree: Tree, functions: Mapping[str, FunctionRecord]) -> dict[str, str]:
    """The functions `tree` renamed or moved from `functions`, content unchanged: `{new key: old key}`.

    A removed key and an added key pair when the added function, with the renamed
    identifiers spelled as before (its own name among them), digests to the
    removed key's stored digest, and neither key pairs with any other. Every
    pair holds under ONE substitution, the map from each pair's new name to its
    old one, so a function calling another renamed function pairs too, and a
    name two pairs would map two ways is no pair at all. A trait item, a
    `#2` twin and `{items}` never pair: they stay changed.
    """
    removed = sorted(k for k in functions.keys() - tree.functions.keys() if _renamable(k))
    added = sorted(
        k for k in tree.functions.keys() - functions.keys() if _renamable(k) and not tree.functions[k].trait_ctx
    )
    if not removed or not added:
        return {}
    by_digest: dict[str, list[str]] = {}
    for key in removed:
        by_digest.setdefault(functions[key]["digest"], []).append(key)
    old_names = sorted({_name(key) for key in removed})
    pairs: dict[str, str] = {}
    names: dict[str, str] = {}
    found = True
    while found:
        found = False
        for new in added:
            if new in pairs:
                continue
            own = _name(new)
            hits = set()
            for old_name in old_names:
                if names.get(own, old_name) != old_name:
                    continue
                trial = {**names, own: old_name} if own != old_name else names
                digest = _spelled_as(tree.functions[new], trial)
                hits |= {k for k in by_digest.get(digest, ()) if _name(k) == old_name}
            hits -= set(pairs.values())
            if len(hits) == 1:
                old = hits.pop()
                pairs[new] = old
                if own != _name(old):
                    names[own] = _name(old)
                found = True
    while True:
        # Hold every pair to the one substitution the surviving pairs make.
        conflicted = _conflicted(pairs)
        names = _rename_map(pairs) or {}
        broken = [
            new
            for new, old in pairs.items()
            if _name(new) in conflicted or _spelled_as(tree.functions[new], names) != functions[old]["digest"]
        ]
        if not broken:
            return dict(sorted(pairs.items()))
        for new in broken:
            del pairs[new]


def _conflicted(pairs: Mapping[str, str]) -> set[str]:
    seen: dict[str, set[str]] = {}
    for new, old in pairs.items():
        seen.setdefault(_name(new), set()).add(_name(old))
    return {name for name, olds in seen.items() if len(olds) > 1}


def _rename_map(pairs: Mapping[str, str]) -> dict[str, str] | None:
    """The substitution `pairs` make, new name -> old name; None when one name maps two ways."""
    if _conflicted(pairs):
        return None
    return {_name(new): _name(old) for new, old in pairs.items() if _name(new) != _name(old)}


def carried_functions(tree: Tree, functions: Mapping[str, FunctionRecord], pairs: Mapping[str, str]) -> set[str]:
    """The keys of both sides whose digest differs only by the identifiers `pairs` renamed.

    A caller's digest covers the tokens of the name it calls, so a rename changes
    it; spelled as before the rename, it is the stored digest again. `{items}`
    (a `use` of the renamed name) carries the same way.
    """
    names = _rename_map(pairs) or {}
    if not names:
        return set()
    return {
        key
        for key, function in tree.functions.items()
        if key in functions
        and function.digest != functions[key]["digest"]
        and _spelled_as(function, names) == functions[key]["digest"]
    }


def rekey(base: Store, tree: Tree, pairs: Mapping[str, str]) -> Store:
    """`base` with each renamed or moved function's record and executed regions under its new key.

    A record keeps its stored digest and counter regions, and takes its new file
    and lines. A region boundary measured from the end of a renamed identifier
    (in a carried caller) moves by the identifier's change in length, so it
    still lands just past it. Nothing else changes.
    """
    if not pairs:
        return base
    names = _rename_map(pairs) or {}
    forward = {old: new for new, old in pairs.items()}
    functions: dict[str, FunctionRecord] = {}
    for key, record in base["functions"].items():
        new = forward.get(key, key)
        function = tree.functions.get(new)
        moved: FunctionRecord = {**record, "regions": [list(r) for r in record["regions"]]}
        if new != key and function is not None:
            moved.update(file=function.file.path, start=function.start, end=function.end)
        if function is not None and names and function.digest != record["digest"]:
            moved["regions"] = [_shifted(function, region, names) for region in record["regions"]]
        functions[new] = moved

    return validate(
        {
            **base,
            "functions": dict(sorted(functions.items())),
            "tests": _rekeyed(base["tests"], forward),
            "fixtures": _rekeyed(base["fixtures"], forward),
        },
        "the base carried across renames",
    )


def _rekeyed(entries: Mapping[str, Entry], forward: Mapping[str, str]) -> dict[str, Entry]:
    out: dict[str, Entry] = {}
    for name, entry in entries.items():
        carried: Entry = {
            "commit": entry["commit"],
            "regions": {forward.get(k, k): v for k, v in entry["regions"].items()},
        }
        if "control" in entry:
            carried["control"] = {forward.get(k, k): v for k, v in entry["control"].items()}
        out[name] = carried
    return out


def _shifted(function: Function, region: list[int], names: Mapping[str, str]) -> list[int]:
    out = list(region)
    for at in (0, 2):
        if 0 <= out[at] < len(function.indices) and out[at + 1]:
            text = function.file.tokens[function.indices[out[at]]].text
            if text in names and out[at + 1] >= len(names[text]):
                out[at + 1] += len(text) - len(names[text])
    return out


# Paths whose change no function digest can attribute: every test re-runs. `CATALOG` is
# the one exception: a change to its entries' prose alone is attributed (`catalog_readers`).
NON_ATTRIBUTABLE = (
    re.compile(r"templates/.*"),
    re.compile(r"assets/.*"),
    re.compile(r"rust-toolchain(\.toml)?"),
    re.compile(r"build\.rs"),
    re.compile(r"\.cargo/config(\.toml)?"),
    re.compile(r"src/(?!.*(?:\.rs|\.md|/project\.json)$).*"),
    re.compile(r"tools/corpus/corpus_sources\.py"),
    re.compile(r"tools/corpus/corpus_remote_ref_pins\.py"),
    re.compile(r"crates/crozier-e2e/Cargo\.toml"),
)
FIXTURES = "tests/fixtures/"
CORPUS_SOURCES = "tests/fixtures/corpus-sources/"
ROW_KEYED = (
    "tests/fixtures/corpus-sources.tsv",
    "tests/fixtures/corpus-aliases.tsv",
    "tests/fixtures/corpus-remote-ref-pins.tsv",
)
# What a hand-written fixture's run reads: its document, and its setting.
FIXTURE_INPUTS = ("openapi.yml", "evidence.toml")
E2E = "crates/crozier-e2e/tests/"
HANDWRITTEN = "docs/openapi-surface/handwritten/"


class Plan(NamedTuple):
    """What a step does: a full measurement (with its reason), or which tests and fixtures re-run."""

    full: str | None
    tests: frozenset[str]
    fixtures: frozenset[str]
    changed: tuple[str, ...]
    reasons: Mapping[str, str]
    # The functions renamed or moved with their content unchanged, `{new key: old key}`:
    # carried, not changed. `rekey` moves the base's evidence onto the new keys.
    renamed: Mapping[str, str] = MappingProxyType({})


def git(root: Path, *args: str, check: bool = True) -> str:
    run = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    if check and run.returncode != 0:
        fail(f"`git {' '.join(args)}` exited {run.returncode}: {run.stderr.strip()[-300:]}")
    return run.stdout


def changed_paths(root: Path, base: str, head: str = "HEAD") -> list[str]:
    return sorted(line for line in git(root, "diff", "--name-only", "--no-renames", base, head).splitlines() if line)


def show(root: Path, commit: str, path: str) -> bytes | None:
    run = subprocess.run(["git", "show", f"{commit}:{path}"], cwd=root, capture_output=True)
    return run.stdout if run.returncode == 0 else None


def release_only(root: Path, base: str, path: str) -> bool:
    """Whether `path` (Cargo.toml or Cargo.lock) differs from `base` only in crozier's own version."""
    old, new = show(root, base, path), (root / path).read_bytes() if (root / path).is_file() else None
    if old is None or new is None:
        return False
    try:
        before, after = tomllib.loads(old.decode("utf-8")), tomllib.loads(new.decode("utf-8"))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError):
        return False
    for document in (before, after):
        package = document.get("package")
        if isinstance(package, dict) and package.get("name") == "crozier":
            package.pop("version", None)
        if isinstance(package, list):
            for entry in package:
                if isinstance(entry, dict) and entry.get("name") == "crozier":
                    entry.pop("version", None)
    return before == after


def _row_keys(root: Path, base: str, path: str) -> set[str] | None:
    """The first-column keys of the rows a row-keyed TSV gained or lost since `base`."""
    old = show(root, base, path)
    new = (root / path).read_bytes() if (root / path).is_file() else b""
    if old is None:
        return None
    before = set(old.decode("utf-8", "replace").splitlines())
    after = set(new.decode("utf-8", "replace").splitlines())
    keys = set()
    for line in before ^ after:
        if line.strip() and not line.startswith("#"):
            keys |= {cell.strip() for cell in line.split("\t")[:2] if cell.strip()}
    return keys


E2E_ROOT = "crates/crozier-e2e/tests"
# Identifiers so common that following them would make every item reachable.
_PATH_WORDS = frozenset({"crate", "super", "self", "Self", "std", "core", "alloc"})


def _item_name(item: Item) -> str:
    """The identifier code refers to an item by: its own name, an impl's type, a macro's name."""
    last = item.key.rsplit("::", 1)[-1]
    match item.kind:
        case "impl" | "trait":
            owner = last.split(" ", 1)[1] if " " in last else last
            return owner.removeprefix("<").split(" as ", 1)[0].rstrip(">")
        case "macro":
            return last.removeprefix("macro_rules! ").rstrip("!")
        case _:
            return last.split(" ", 1)[-1]


class _Suite(NamedTuple):
    """Every item of the e2e suite at one tree, and which of them its golden tests can reach."""

    items: dict[str, dict[str, tuple[Item, str]]]  # path -> item key -> (item, digest)
    reachable: frozenset[tuple[str, str]]  # (path, item key)
    strings: frozenset[str]  # string literals the reachable items carry
    tokens: dict[str, list[Token]]  # path -> its tokens, which every item's span indexes

    def texts(self, path: str, item: Item) -> list[str]:
        return [t.text for t in self.tokens[path][item.first : item.last + 1]]


_CLOSURE_OPENERS = frozenset({"(", ",", "=", "move", "{", ";", ">", "return", "["})


def _references(tokens: list[Token], lo: int, hi: int) -> set[str]:
    """The identifiers of `tokens[lo:hi + 1]` that can name an item rather than a local.

    A local shadows an item of the same name within its scope: a `let` binding
    from the end of its statement to the end of its enclosing block, a `for`
    binding and a closure's parameters within their bodies, and a function's
    parameters within its body. A use inside such a scope names the local; every
    other identifier is a reference. Pattern bindings in `match` and `if let` are
    not followed, which only over-approximates what the suite reaches.
    """
    span = tokens[lo : hi + 1]
    match = _matches(span)
    enclosing: list[int] = [len(span) - 1] * len(span)
    stack: list[int] = []
    for k, token in enumerate(span):
        match token.text:
            case "{":
                stack.append(match.get(k, len(span) - 1))
            case "}" if stack:
                stack.pop()
        if stack:
            enclosing[k] = stack[-1]
    scopes: dict[str, list[tuple[int, int]]] = {}
    binders: set[int] = set()

    def bind(position: int, start: int, stop: int) -> None:
        name = span[position].text
        if _IDENT.fullmatch(name) and name not in ("mut", "ref", "_") and not name[0].isupper():
            scopes.setdefault(name, []).append((start, stop))
            binders.add(position)

    def statement_end(k: int, closer: str) -> int:
        depth = 0
        for j in range(k + 1, len(span)):
            text = span[j].text
            if depth == 0 and text == closer:
                return j
            if text in "([{":
                depth += 1
            elif text in ")]}":
                depth -= 1
                if depth < 0:
                    return j
        return len(span) - 1

    for k, token in enumerate(span):
        match token.text:
            case "let":
                end = statement_end(k, ";")
                stop = next((j for j in range(k + 1, end) if span[j].text in ("=", ":")), end)
                for j in range(k + 1, stop):
                    bind(j, end, enclosing[k])
            case "for":
                body = statement_end(k, "{")
                stop = next((j for j in range(k + 1, body) if span[j].text == "in"), body)
                for j in range(k + 1, stop):
                    bind(j, body, match.get(body, len(span) - 1))
            case "fn" if k + 1 < len(span) and _IDENT.fullmatch(span[k + 1].text):
                opening = next((j for j in range(k + 2, len(span)) if span[j].text in ("(", "{", ";")), None)
                if opening is None or span[opening].text != "(" or opening not in match:
                    continue
                body = next((j for j in range(match[opening], len(span)) if span[j].text in ("{", ";")), None)
                if body is None or span[body].text != "{":
                    continue
                for j in range(opening + 1, match[opening]):
                    if span[j + 1].text == ":" and span[j + 2].text != ":":
                        bind(j, body, match.get(body, len(span) - 1))
            case "|" if k and span[k - 1].text in _CLOSURE_OPENERS:
                closing = next((j for j in range(k + 1, len(span)) if span[j].text == "|"), None)
                if closing is None:
                    continue
                body = closing + 1
                if body < len(span) and span[body].text == "-":
                    body = next((j for j in range(body, len(span)) if span[j].text == "{"), body)
                stop = match.get(body, statement_end(closing, ","))
                colon = False
                for j in range(k + 1, closing):
                    match span[j].text:
                        case ":":
                            colon = True
                        case ",":
                            colon = False
                        case _ if not colon:
                            bind(j, closing, stop)
    found = set()
    for k, token in enumerate(span):
        if k in binders or not _IDENT.fullmatch(token.text):
            continue
        if any(start <= k <= stop for start, stop in scopes.get(token.text, ())):
            continue
        found.add(token.text)
    return found


# What a macro whose expansion no golden test can reach may capture and call: a fragment
# that cannot carry an item, and a built-in that expands to a literal.
_INERT_FRAGMENTS = frozenset({"ident", "literal", "meta"})
_INERT_CALLS = frozenset({"stringify", "include_str"})


def _expands_to_unreachable_tests(tokens: list[Token], item: Item, roots: frozenset[str]) -> bool:
    """Whether the `macro_rules!` definition `item` writes nothing a golden test is, or can reach.

    Every arm must capture only names, literals and attributes, and expand to nothing but
    `#[test]` functions and modules of them. A function outside a module must have a name
    the definition fixes, other than a golden test's: a golden test runs by its name at the
    crate's root. An `impl` applies wherever it is written, so one anywhere refuses. What
    this cannot read is refused too, and its invocations keep re-running every test.
    """
    span = tokens[item.first : item.last + 1]
    texts = [t.text for t in span]
    match = _matches(span)

    def repetition(i: int) -> int | None:
        """Just past the `$( … )` at `i` and its `*`, `+` or `?`, its separator included."""
        if texts[i : i + 2] != ["$", "("] or i + 1 not in match:
            return None
        end = match[i + 1] + 1
        return next((k + 1 for k in (end, end + 1) if k < len(texts) and texts[k] in ("*", "+", "?")), None)

    def attributes(i: int, hi: int) -> int | None:
        """Just past the run of attributes at `i`; None when anything else precedes `hi`."""
        while i < hi and texts[i : i + 2] == ["#", "["] and i + 1 in match:
            i = match[i + 1] + 1
        return i if i == hi else None

    def items(i: int, hi: int, nested: bool) -> bool:
        test = False
        while i < hi:
            if texts[i : i + 2] == ["#", "["] and i + 1 in match:
                test = test or texts[i + 2 : match[i + 1]] == ["test"]
                i = match[i + 1] + 1
                continue
            if (past := repetition(i)) is not None:
                inner = (i + 2, match[i + 1])
                if attributes(*inner) is None and (test or not items(*inner, nested)):
                    return False
                i = past
                continue
            if texts[i] == "mod" and i + 2 < hi and texts[i + 2] == "{" and not test:
                if not items(i + 3, match[i + 2], True):
                    return False
                i = match[i + 2] + 1
                continue
            if texts[i] != "fn" or not test:
                return False
            captured = texts[i + 1] == "$"
            name = i + 1 + captured
            if texts[name + 1 : name + 4] != ["(", ")", "{"] or name + 3 not in match:
                return False
            if not nested and (captured or texts[name] in roots):
                return False
            body = range(name + 3, match[name + 3])
            if any(
                texts[k] == "impl"
                or (
                    texts[k + 1] == "!"
                    and texts[k + 2] in ("(", "[", "{")
                    and _IDENT.fullmatch(texts[k])
                    and texts[k] not in _INERT_CALLS
                )
                for k in body
            ):
                return False
            i, test = match[name + 3] + 1, False
        return not test

    opening = next((k for k in range(len(texts)) if texts[k] == "macro_rules"), None)
    if opening is None or opening + 3 not in match:
        return False
    i, hi = opening + 4, match[opening + 3]
    if i >= hi:
        return False
    while i < hi:
        if i not in match or texts[match[i] + 1 : match[i] + 3] != ["=", ">"] or match[i] + 3 not in match:
            return False
        matcher, body = range(i + 1, match[i]), match[i] + 3
        if any(
            texts[k] == "$" and texts[k + 2] == ":" and texts[k + 3] not in _INERT_FRAGMENTS for k in matcher
        ) or not items(body + 1, match[body], False):
            return False
        i = match[body] + 1
        if i < hi and texts[i] == ";":
            i += 1
    return True


def _inert_macros(parsed: Mapping[str, tuple[list[Item], list[Token]]], roots: frozenset[str]) -> frozenset[str]:
    """The suite's macros whose every definition `_expands_to_unreachable_tests`."""
    verdicts: dict[str, bool] = {}
    for found, tokens in parsed.values():
        for item in found:
            if item.kind == "macro" and "macro_rules! " in item.key:
                name = _item_name(item)
                verdicts[name] = verdicts.get(name, True) and _expands_to_unreachable_tests(tokens, item, roots)
    return frozenset(name for name, inert in verdicts.items() if inert)


def _suite(sources: Mapping[str, bytes], roots: frozenset[str]) -> _Suite:
    """Parse the suite and follow identifiers from its golden tests (see `e2e_attribution`)."""
    parsed: dict[str, tuple[list[Item], list[Token]]] = {}
    for path, data in sources.items():
        file = parse(path, data)
        parsed[path] = (file.items, file.tokens)
    inert = _inert_macros(parsed, roots)
    by_name: dict[str, list[tuple[str, Item]]] = {}
    items: dict[str, dict[str, tuple[Item, str]]] = {}
    queue: list[tuple[str, Item]] = []
    for path, (found, tokens) in parsed.items():
        items[path] = {}
        for item in found:
            texts = [t.text for t in tokens[item.first : item.last + 1]]
            items[path][item.key] = (item, _digest(texts))
            name = _item_name(item)
            by_name.setdefault(name, []).append((path, item))
            if name in roots or (item.kind == "macro" and name not in inert and roots & set(texts)):
                queue.append((path, item))
    seen: set[tuple[str, str]] = set()
    names: set[str] = set()
    strings: set[str] = set()
    # What each file's reachable items refer to: a `use` resolves names for its own module only.
    used: dict[str, set[str]] = {}
    while queue:
        path, item = queue.pop()
        if (path, item.key) in seen or item.kind == "use":
            continue
        seen.add((path, item.key))
        tokens = parsed[path][1]
        strings.update(
            t.text for t in tokens[item.first : item.last + 1] if t.text.startswith(('"', 'r"', 'r#"', 'b"'))
        )
        references = _references(tokens, item.first, item.last) - _PATH_WORDS
        used.setdefault(path, set()).update(references)
        for text in references - names:
            names.add(text)
            queue.extend(by_name.get(text, ()))
    for path, (found, tokens) in parsed.items():
        for item in found:
            if item.kind != "use" or path not in used:
                continue
            texts = [t.text for t in tokens[item.first : item.last + 1]]
            leaves = {text for k, text in enumerate(texts) if k + 1 == len(texts) or texts[k + 1] != ":"}
            if "*" in texts or leaves & used[path]:
                seen.add((path, item.key))
    return _Suite(items, frozenset(seen), frozenset(strings), {path: tokens for path, (_, tokens) in parsed.items()})


def _corpus_api(texts: list[str]) -> str | None:
    """The `api` a `const NAME: Corpus = Corpus { api: "…", … }` item names, or None for any other item."""
    if texts[:1] != ["const"] or texts[2:4] != [":", "Corpus"]:
        return None
    return _literal_api(texts)


def _literal_api(texts: list[str]) -> str | None:
    """The first `api: "…"` field a token run spells, unquoted."""
    for k in range(len(texts) - 2):
        if texts[k] == "api" and texts[k + 1] == ":" and texts[k + 2].startswith('"'):
            return texts[k + 2][1:-1]
    return None


def _list_elements(texts: list[str], kind: str) -> tuple[tuple[str, ...], list[tuple[str, ...]]] | None:
    """A registration list's frame and its elements: the item's tokens outside its outermost bracketed list
    (a `const`'s initializer `[…]`, a macro invocation's body), and the comma-separated runs inside it.

    None for an item with no such list.
    """
    # A `const`'s list opens after its `=`; a macro invocation's body after its `!`.
    marker = {"const": "=", "macro": "!"}.get(kind)
    if marker is None or marker not in texts:
        return None
    brackets = ("[",) if kind == "const" else ("(", "[", "{")
    start = texts.index(marker) + 1
    opening = next((k for k in range(start, len(texts)) if texts[k] in brackets), None)
    if opening is None:
        return None
    depth, elements, current, closing = 0, [], [], None
    for k in range(opening + 1, len(texts)):
        text = texts[k]
        if depth == 0 and text in (")", "]", "}"):
            closing = k
            break
        if depth == 0 and text == ",":
            elements.append(tuple(current))
            current = []
            continue
        depth += {"(": 1, "[": 1, "{": 1, ")": -1, "]": -1, "}": -1}.get(text, 0)
        current.append(text)
    if closing is None:
        return None
    if current:
        elements.append(tuple(current))
    return (*texts[: opening + 1], "…", *texts[closing:]), elements


class _Registrations(NamedTuple):
    """What a registration list's entry can name, at the base and at HEAD, and the tests each name selects."""

    tests: frozenset[str]  # every golden test, registered at the base or at HEAD
    constants: Mapping[str, str]  # `Corpus` constant (at either tree) -> its `api`
    apis: frozenset[str]  # every registered `api` or source name, at either tree
    select: Mapping[str, frozenset[str]]  # a test, constant or api -> HEAD's golden tests it selects


def _registrations(
    before: _Suite, after: _Suite, tests: Mapping[str, Inputs], constants: Mapping[str, str], base_tests: Iterable[str]
) -> _Registrations:
    corpus: dict[str, str] = {}
    for suite in (before, after):
        for path, found in suite.items.items():
            for item, _digest in found.values():
                if item.kind == "const" and (api := _corpus_api(suite.texts(path, item))) is not None:
                    corpus[_item_name(item)] = api
    select: dict[str, set[str]] = {}
    for test, inputs in tests.items():
        for name in {test, inputs.api} | inputs.names:
            select.setdefault(name, set()).add(test)
    for constant, test in constants.items():
        select.setdefault(constant, set()).add(test)
    for constant, api in corpus.items():
        select.setdefault(constant, set()).update(select.get(api, ()))
    apis = frozenset(corpus.values()) | frozenset(
        name for inputs in tests.values() for name in {inputs.api} | inputs.names
    )
    return _Registrations(
        frozenset(tests) | frozenset(base_tests),
        corpus,
        apis,
        {name: frozenset(chosen) for name, chosen in select.items()},
    )


def _entry_selects(element: tuple[str, ...], known: _Registrations) -> frozenset[str] | None:
    """The golden tests one registration-list entry selects, or None when it names no registration.

    An entry names a registration through a golden test's name, a `Corpus`
    constant, an inline `Corpus { api: "…" }` literal, or a registered `api` as
    a string. A registration removed with its test selects nothing: its
    evidence is dropped, not re-measured.
    """
    names = {text for text in element if text in known.tests or text in known.constants}
    names |= {text[1:-1] for text in element if text.startswith('"') and text[1:-1] in known.apis}
    if (api := _literal_api(list(element))) is not None:
        names.add(api)
    if not names:
        return None
    return frozenset(test for name in names for test in known.select.get(name, ()))


def _list_change(was: list[str], now: list[str], kind: str, known: _Registrations) -> frozenset[str] | None:
    """The golden tests a registration list's change selects: those its added, modified or removed entries
    name. None when the change reaches beyond its entries (the list's own declaration, an entry naming no
    registration), which every test reads.
    """
    old, new = _list_elements(was, kind), _list_elements(now, kind)
    if old is None or new is None or old[0] != new[0]:
        return None
    selected: set[str] = set()
    matcher = difflib.SequenceMatcher(None, old[1], new[1], autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        for element in (*old[1][i1:i2], *new[1][j1:j2]):
            chosen = _entry_selects(element, known)
            if chosen is None:
                return None
            selected |= chosen
    return frozenset(selected)


def _registration_change(
    before: _Suite,
    after: _Suite,
    path: str,
    was: tuple[Item, str] | None,
    now: tuple[Item, str] | None,
    known: _Registrations,
) -> frozenset[str] | None:
    """The golden tests a changed reachable item selects when it is a registration, else None.

    A `Corpus` constant added, changed or removed selects the tests of its
    `api`; a registration list changed in place selects what `_list_change` does.
    """
    texts = [before.texts(path, was[0]) if was else None, after.texts(path, now[0]) if now else None]
    apis = {_corpus_api(t) for t in texts if t is not None}
    if apis and None not in apis:
        return frozenset(test for api in apis if api is not None for test in known.select.get(api, ()))
    if was is None or now is None or was[0].kind != now[0].kind:
        return None
    old, new = texts
    assert old is not None and new is not None
    return _list_change(old, new, now[0].kind, known)


def e2e_attribution(
    root: Path,
    base: str,
    paths: Iterable[str],
    tests: Mapping[str, Inputs],
    constants: Mapping[str, str],
    base_tests: Iterable[str] = (),
) -> tuple[set[str], str | None]:
    """The golden tests a change to the e2e suite re-runs, or the reason it re-runs every test.

    A golden test's own `fn`, or the `Corpus` literal it drives, re-runs that test.
    Any other changed item re-runs every test only when the golden tests can reach
    it: following identifiers from their functions (and from the macro invocation
    naming them), through every item those identifiers name and every impl block of
    a type they name. A `#[test]` function, or an item no golden test reaches (a
    corpus list another test iterates, a helper of an unrelated journey), re-runs
    nothing. A changed non-Rust file under the suite re-runs every test when a
    string a reachable item carries names it.

    A registration list the golden tests reach (`CORPORA`, `FEATURE_TARGETS`,
    the `feature_target_goldens!` invocation) is attributed entry by entry: an
    appended, modified or removed entry re-runs only the golden tests it names
    (`_list_change`), and a `Corpus` constant re-runs the tests of its `api`. A
    change to the list beyond its entries, or an entry naming no registration,
    still re-runs every test. A macro that names golden tests without defining them
    (`sdk_env_full_schema!`, whose twins are tests of their own inside a module) is no
    way to a golden test, as long as its definition, at either tree, can be read to
    write only such tests (`_expands_to_unreachable_tests`). `base_tests` are the base's measured tests, so an
    entry naming a test since removed is still recognised as a registration.
    """
    roots = frozenset(tests) | frozenset(constants)
    files = sorted(p.relative_to(root).as_posix() for p in (root / E2E_ROOT).rglob("*.rs") if p.is_file())
    changed = sorted(set(paths))
    new_sources = {path: (root / path).read_bytes() for path in files}
    old_sources = dict(new_sources)
    for path in changed:
        if not path.endswith(".rs"):
            continue
        old = show(root, base, path)
        if old is None:
            old_sources.pop(path, None)
        else:
            old_sources[path] = old
    after, before = _suite(new_sources, roots), _suite(old_sources, roots)
    known: _Registrations | None = None
    rerun: set[str] = set()
    for path in changed:
        if not path.endswith(".rs"):
            leaf = path.rsplit("/", 1)[-1]
            if any(leaf in text for text in after.strings | before.strings):
                return set(), f"{path} changed, and code the golden tests reach names it"
            continue
        old_items, new_items = before.items.get(path, {}), after.items.get(path, {})
        for key in sorted(old_items.keys() | new_items.keys()):
            was, now = old_items.get(key), new_items.get(key)
            if was is not None and now is not None and was[1] == now[1]:
                continue
            entry = now if now is not None else was
            assert entry is not None
            item = entry[0]
            name = _item_name(item)
            if item.kind == "fn" and name in tests:
                rerun.add(name)
                continue
            if item.kind == "const" and name in constants:
                rerun.add(constants[name])
                continue
            if item.kind == "fn" and any(a == "test" or a.startswith("test") for a in item.attributes):
                continue
            if (path, key) in after.reachable or (path, key) in before.reachable:
                if known is None:
                    known = _registrations(before, after, tests, constants, base_tests)
                selected = _registration_change(before, after, path, was, now, known)
                if selected is None:
                    return set(), f"{path}: `{key}` changed, and the golden tests reach it"
                rerun |= selected
    return rerun, None


@dataclass(frozen=True)
class Inputs:
    """What one golden test reads besides the crate: its fixture directory and its source names."""

    test: str
    api: str
    names: frozenset[str]


def plan(
    root: Path,
    base: Store,
    tree: Tree,
    tests: Mapping[str, Inputs],
    fixtures: Iterable[str],
    golden_constants: Mapping[str, str],
    versions: tuple[str, str],
    now: datetime.datetime | None = None,
) -> Plan:
    """Which tests and fixtures re-run from `base` to the tree at `root`'s HEAD (see the module docstring)."""
    fixtures = set(fixtures)

    def full(reason: str) -> Plan:
        return Plan(reason, frozenset(tests), frozenset(fixtures), (), {})

    now = now or datetime.datetime.now(datetime.UTC)
    if (base["rustc"], base["llvm"]) != versions:
        return full(
            f"the base was measured with rustc {base['rustc']} and llvm {base['llvm']}, "
            f"this tree builds with rustc {versions[0]} and llvm {versions[1]}"
        )
    age = now - measured_at(base)
    if age > datetime.timedelta(days=MAX_AGE_DAYS):
        return full(f"the base was measured {age.days} days ago, more than {MAX_AGE_DAYS}")
    if base["steps_since_full"] + 1 > MAX_STEPS:
        return full(
            f"a step from the base would be {base['steps_since_full'] + 1} since a full measurement, over {MAX_STEPS}"
        )
    paths = changed_paths(root, base["commit"])
    readers: frozenset[str] = frozenset()
    rerun: dict[str, str] = {}
    rerun_fixtures: dict[str, str] = {}
    by_api: dict[str, list[str]] = {}
    by_name: dict[str, list[str]] = {}
    for inputs in tests.values():
        by_api.setdefault(inputs.api, []).append(inputs.test)
        for name in inputs.names:
            by_name.setdefault(name, []).append(inputs.test)
    for path in paths:
        if path in ("Cargo.toml", "Cargo.lock"):
            if not release_only(root, base["commit"], path):
                return full(f"{path} changed beyond crozier's own version")
            continue
        if path == CATALOG and (root / path).is_file():
            readers, reason = catalog_readers(root, base["commit"], tree)
            if reason:
                return full(reason)
            continue
        for pattern in NON_ATTRIBUTABLE:
            if pattern.fullmatch(path):
                return full(f"{path} changed, and no function digest can attribute it")
        if path.startswith(E2E):
            continue
        match path:
            case path if path.startswith(CORPUS_SOURCES):
                name = path[len(CORPUS_SOURCES) :].split("/", 1)[0]
                for test in by_name.get(name, []) + by_api.get(name, []):
                    rerun.setdefault(test, f"its source document changed ({path})")
            case path if path in ROW_KEYED:
                keys = _row_keys(root, base["commit"], path)
                if keys is None:
                    return full(f"{path} is new since the base")
                for key in keys:
                    for test in by_name.get(key, []) + by_api.get(key, []):
                        rerun.setdefault(test, f"its {Path(path).name} row changed")
            case path if path.startswith(FIXTURES) and path.count("/") >= 3:
                api = path[len(FIXTURES) :].split("/", 1)[0]
                for test in by_api.get(api, []):
                    rerun.setdefault(test, f"its golden's fixture tree changed ({path})")
            case path if path.startswith(HANDWRITTEN) and path.count("/") == 4:
                name, _, leaf = path[len(HANDWRITTEN) :].partition("/")
                if name in fixtures and leaf in FIXTURE_INPUTS:
                    rerun_fixtures.setdefault(name, f"its fixture changed ({path})")
    suite = [path for path in paths if path.startswith(E2E)]
    if suite:
        attributed, reason = e2e_attribution(root, base["commit"], suite, tests, golden_constants, base["tests"])
        if reason:
            return full(reason)
        for test in attributed:
            rerun.setdefault(test, "its own e2e test, Corpus literal or registration entry changed")
    functions = base["functions"]
    renamed = renames(tree, functions)
    # The base's entries name a renamed reader by its old key.
    readers |= {renamed[key] for key in readers & renamed.keys()}
    carried = set(renamed) | set(renamed.values()) | carried_functions(tree, functions, renamed)
    changed = [key for key in stale_functions(tree, functions) if key not in carried]
    old_functions: dict[str, Function] = {}
    old_files: set[str] = set()
    for key in changed:
        if key.endswith(f"::{ITEMS}"):
            return full(f"{key.rsplit('::', 1)[0]} changed outside function bodies")
        here, there = tree.functions.get(key), functions.get(key)
        if there is not None and there["file"] not in old_files:
            path = there["file"]
            source = show(root, base["commit"], path)
            if source is None:
                return full(f"the base source for `{key}` is unavailable")
            old_functions.update(read_tree(root, {path: source}).functions)
            old_files.add(path)
        old = old_functions.get(key)
        if (here is not None and here.const_fn) or (old is not None and old.const_fn):
            return full(f"`{key}` is a const fn, evaluated where no counter runs")
        if (here is None or there is None) and (
            " as " in key or (here is not None and here.trait_ctx) or (old is not None and old.trait_ctx)
        ):
            return full(f"`{key}` was added to or removed from a trait or trait impl")
    changed_set = set(changed)
    try:
        for key, record in rekey(base, tree, renamed)["functions"].items():
            if key not in changed_set:
                for region in record["regions"]:
                    tree.decode(key, region)
    except StoreError as error:
        return full(f"the base has unusable counter regions: {error}")
    for name, entry in base["tests"].items():
        if name in tests and name not in rerun:
            hit = sorted(set(entry["regions"]) & changed_set)
            if hit:
                rerun[name] = f"it executed changed {hit[0]}" + (f" and {len(hit) - 1} more" if len(hit) > 1 else "")
    for kind, known, chosen in (("tests", tests, rerun), ("fixtures", fixtures, rerun_fixtures)):
        for name, entry in base[kind].items():
            read = sorted((entry["regions"].keys() | entry.get("control", {}).keys()) & readers)
            if name in known and read:
                chosen.setdefault(name, f"{CATALOG}'s prose changed, and it executed {read[0]}, which can read it")
    for name in tests:
        if name not in base["tests"]:
            rerun.setdefault(name, "it has no base entry")
    for name, entry in base["fixtures"].items():
        if name in fixtures and name not in rerun_fixtures:
            executed = set(entry["regions"]) | set(entry.get("control", {}))
            hit = sorted(executed & changed_set)
            if hit:
                rerun_fixtures[name] = f"it executed changed {hit[0]}"
    for name in fixtures:
        if name not in base["fixtures"]:
            rerun_fixtures.setdefault(name, "it has no base entry")
    reasons = {**{f"test {k}": v for k, v in rerun.items()}, **{f"fixture {k}": v for k, v in rerun_fixtures.items()}}
    return Plan(None, frozenset(rerun), frozenset(rerun_fixtures), tuple(changed), reasons, renamed)


# The departure catalog compiled into crozier, and how Rust code names it.
CATALOG = "assets/departures.yml"
CATALOG_NAMES = frozenset({"CATALOG_SOURCE", "Departure", "catalog", "render_reference", "validation_failures"})
CATALOG_MODULE = ("src/departures.rs", "src/departures/")
_CATALOG_USE = re.compile(
    r"CATALOG_SOURCE|render_reference|departures\.yml"
    r"|departures\s*::\s*(?:\*|(?:catalog|find|parse)\b|\{[^;]*\b(?:catalog|find|parse)\b)"
)
# The functions that run over the catalog's text and were read to execute the same
# regions whatever its entries' prose says, each by the digest it was read at: they
# parse the file, refuse an entry whose prose is empty, and look an entry up by id.
# `_catalog_outline` admits no text that takes another path through `src/yaml.rs` (a
# `<<`, or a scalar the strict read refuses). Re-read a function that changed against
# that claim before restating its digest; until then a prose edit re-runs every
# comparison that read the catalog.
CATALOG_PROSE_BLIND: Mapping[str, str] = {
    "src/departures.rs::catalog": "af4b76d857c46546374c8dee33151342",
    "src/departures.rs::find": "84be5509be0dd566e062acb2801cb39a",
    "src/departures.rs::parse": "5fb5ddbd5fe961d998997467e99ae6fa",
    "src/departures.rs::validation_failures": "869d1928a9a1b2dc455aecd900e8d928",
    "src/parity.rs::rules_of": "bb97fdb7161fba2e574f64a81f56c8e1",
    "src/yaml.rs::from_str": "52a08b422674d6e557dec534c6c64b2f",
    "src/yaml.rs::merged_in_document_order": "b77bf09ac471049261b62c764f5c15b6",
    "src/yaml.rs::reindented": "e827c5fd6027268c352be1cf3476fe5d",
    "src/yaml.rs::repaired": "c7f20836bcc00baaefebcb9f8922603b",
    "src/yaml.rs::replay_bound": "aca5634c62968351e30bcd210e4f8d37",
    "src/yaml.rs::spaced_flow_value": "67c3a3ad385a1109821dfb62b998853e",
    "src/yaml.rs::underindented_scalar": "aa8fc3faf6b089028f87cb88ebbec4f2",
}
_CATALOG_ID = re.compile(r"- id: [a-z0-9]+(?:-[a-z0-9]+)*")
_CATALOG_FIXED = (re.compile(r"  kind: [a-z]+(?:-[a-z]+)*"), re.compile(r"  evidence: [A-Za-z0-9_./-]+"))
# One-line prose YAML reads as that text and nothing else: several words opening with a
# letter, so no number, boolean, null or quoted scalar, and no key or comment inside.
_CATALOG_PLAIN = re.compile(r"[A-Za-z](?!.*(?::(?: |$)| #)).* \S+")
_CATALOG_PROSE = ("trigger", "fern", "crozier", "reason")


def _catalog_outline(source: bytes | None) -> list[str] | None:
    """The catalog without its entries' prose: each entry's id, kind and evidence lines, in order.

    None unless the file is written exactly as the catalog is: comments and blank lines
    between entries, then per entry its id, its kind, its four prose fields (a non-empty
    folded `>-` block indented by four spaces, or `_CATALOG_PLAIN`), and its evidence. In that shape the prose
    is text to the parser and to nothing else, so two catalogs of one outline differ
    only in what four string fields say.
    """
    try:
        text = (source or b"").decode("utf-8")
    except UnicodeDecodeError:
        return None
    if "<<" in text or not text.endswith("\n") or not all(c == "\n" or c.isprintable() for c in text):
        return None
    lines = text[:-1].split("\n")
    outline: list[str] = []
    i = 0

    def take(pattern: re.Pattern[str]) -> bool:
        nonlocal i
        if i < len(lines) and pattern.fullmatch(lines[i]):
            outline.append(lines[i])
            i += 1
            return True
        return False

    while i < len(lines):
        if not lines[i] or lines[i].startswith("#"):
            i += 1
            continue
        if not take(_CATALOG_ID) or not take(_CATALOG_FIXED[0]):
            return None
        for key in _CATALOG_PROSE:
            if i < len(lines) and _CATALOG_PLAIN.fullmatch(lines[i].removeprefix(f"  {key}: ")):
                i += 1
                continue
            if i >= len(lines) or lines[i] != f"  {key}: >-":
                return None
            start = i = i + 1
            while i < len(lines) and re.match(r"    \S", lines[i]):
                i += 1
            if i == start:
                return None
        if not take(_CATALOG_FIXED[1]):
            return None
    return outline


def _names_catalog(function: Function) -> bool:
    """Whether `function`'s own tokens can reach the catalog's text or one of its entries."""
    texts = [function.file.tokens[k].text for k in function.indices]
    if CATALOG_NAMES & set(texts) or any("departures.yml" in text for text in texts):
        return True
    # `departures::find(…)` anywhere, and `find(…)`, `super::find(…)` inside the module; a
    # method or another type's `parse` is not the catalog's.
    inside = function.file.path.startswith(CATALOG_MODULE)
    owners = {"departures", "super", "self"} if inside else {"departures"}
    for k, text in enumerate(texts):
        if text not in ("find", "parse"):
            continue
        before = texts[max(k - 3, 0) : k]
        if before[-2:] == [":", ":"]:
            if before[0] in owners:
                return True
        elif inside and before[-1:] not in (["."], ["fn"]):
            return True
    return False


def catalog_readers(root: Path, base: str, tree: Tree) -> tuple[frozenset[str], str | None]:
    """The functions whose execution a change to the departure catalog can alter, or why every test re-runs.

    The catalog reaches a run only through a function that names its text or its
    entries, so a run that executed none is unaffected. When only the entries' prose
    changed, the functions of `CATALOG_PROSE_BLIND` execute the same regions as
    before, as long as each is still the one that was read. Any other change (an
    entry added, removed, renamed or moved, another kind or evidence path, another
    layout) re-runs every test, as does code of the e2e suite, or a `use`, naming the
    catalog where no counter shows which test ran it.
    """
    before, after = _catalog_outline(show(root, base, CATALOG)), _catalog_outline((root / CATALOG).read_bytes())
    if before is None or after is None or before != after:
        return frozenset(), f"{CATALOG} changed beyond its entries' prose, and no function digest can attribute it"
    for path in sorted((root / E2E_ROOT).rglob("*.rs")):
        if _CATALOG_USE.search(path.read_text(encoding="utf-8")):
            where = path.relative_to(root).as_posix()
            return frozenset(), f"{CATALOG} changed, and {where} reads it where no counter runs"
    readers = set()
    for key, function in tree.functions.items():
        if key.endswith(f"::{ITEMS}"):
            text = "".join(function.file.tokens[k].text for k in function.indices)
            if not key.startswith(CATALOG_MODULE) and _CATALOG_USE.search(text):
                return frozenset(), f"{CATALOG} changed, and {function.file.path} names it outside function bodies"
        elif _names_catalog(function):
            readers.add(key)
    read_as_reviewed = all(
        key in tree.functions and tree.functions[key].digest == digest for key, digest in CATALOG_PROSE_BLIND.items()
    )
    return frozenset(readers - CATALOG_PROSE_BLIND.keys() if read_as_reviewed else readers), None


def carried_entries(entries: Mapping[str, Entry], registered: Iterable[str], rerun: Iterable[str]) -> dict[str, Entry]:
    """The base entries a step carries: every one still registered that the step does not re-run.

    An entry whose registration was removed is dropped, so its evidence leaves the store.
    """
    keep, skip = set(registered), set(rerun)
    return {name: entry for name, entry in entries.items() if name in keep and name not in skip}


def cache_root() -> Path:
    base = os.environ.get("XDG_CACHE_HOME") or ""
    return (Path(base) if os.path.isabs(base) else Path.home() / ".cache") / "crozier"


def lock_path() -> Path:
    return cache_root() / "instrumented-measurement.lock"


# How deeply this process holds the lock: the verb nests both measurements inside one hold.
_HELD = {"depth": 0}

# Set to `<pid>:<lock path>` while a process holds the lock, so a command started
# under that hold refuses at once where it would otherwise wait on its own ancestor.
LEASE_ENV = "CROZIER_INSTRUMENTED_MEASUREMENT_LEASE"


def _lease_holder(path: Path) -> int | None:
    """The process the inherited marker names as holding `path`, if it names one."""
    pid, _, held = os.environ.get(LEASE_ENV, "").partition(":")
    return int(pid) if pid.isdigit() and held == str(path) else None


@contextlib.contextmanager
def instrumented_lock(label: str) -> Generator[None]:
    """Hold the host-wide lock around an instrumented build or run; say so while waiting.

    Re-entrant within one process, so the verb holds it across both measurements.
    A process started under another's hold never waits for it: the hold belongs
    to an ancestor that is waiting for this process, so it is refused instead.
    """
    path = lock_path()
    holder = _lease_holder(path)
    if _HELD["depth"] or holder == os.getpid():
        _HELD["depth"] += 1
        try:
            yield
        finally:
            _HELD["depth"] -= 1
        return
    if holder is not None:
        raise SystemExit(
            f"{label}: process {holder}, which started this one, already holds the instrumented-measurement "
            f"lock {path}, so waiting for it would never end; a journey that runs a command taking the lock "
            "holds none of its own — drop the outer hold and re-run"
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = path.open("a+")
    try:
        if not _try_lock(handle):
            print(
                f"{label}: waiting for the instrumented-measurement lock {path} "
                "(another instrumented measurement holds it; at most one runs on a host)",
                file=sys.stderr,
                flush=True,
            )
            _lock(handle)
            print(f"{label}: took the instrumented-measurement lock", file=sys.stderr, flush=True)
        _HELD["depth"] = 1
        inherited = os.environ.get(LEASE_ENV)
        os.environ[LEASE_ENV] = f"{os.getpid()}:{path}"
        try:
            yield
        finally:
            _HELD["depth"] = 0
            if inherited is None:
                del os.environ[LEASE_ENV]
            else:
                os.environ[LEASE_ENV] = inherited
            _unlock(handle)
    finally:
        handle.close()


def _try_lock(handle: IO[str]) -> bool:
    if sys.platform == "win32":
        import msvcrt

        try:
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            return True
        except OSError:
            return False
    import fcntl

    try:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except BlockingIOError:
        return False


def _lock(handle: IO[str]) -> None:
    if sys.platform == "win32":
        import msvcrt

        while True:
            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
                return
            except OSError:
                continue
    import fcntl

    fcntl.flock(handle.fileno(), fcntl.LOCK_EX)


def _unlock(handle: IO[str]) -> None:
    if sys.platform == "win32":
        import msvcrt

        with contextlib.suppress(OSError):
            msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        return
    import fcntl

    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
