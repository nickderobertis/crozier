#!/usr/bin/env python3
"""Print the Fern byte-match gap ledger at the certified pair.

`docs/byte-match-ledger.tsv` is this script's output, committed: one row per gap
at Fern CLI 5.216.0 / fern-python-sdk 5.42.0, in six tab-separated columns,
`gap_id`, `kind`, `subject`, `state`, `evidence`, `ruling`. A `gap_id` is
`<kind>:<name>`, unique and stable. `tools/surface-census/tests/byte_match_ledger_test.py`
fails when the committed file and this script part.

Every row except the `ticket` rows is derived from a committed record:

* `feature` — each census row of the region files (`docs/openapi-surface/*.md`),
  and each arm or residual-only supplement the fixture-only `schemas` continuation
  search records;
* `combination` — each combination `docs/openapi-surface/combinations.md` selects,
  classed by the rule the coverage headline counts with (`restate-coverage.py`'s
  `combination_proofs`, which this script's tally must equal), and one row per
  combination key whose certified-screen candidates stay unsettled;
* `example-value` — each worked-example value the invalid-example inventory keeps
  unrepaired, and each measured example-value gap;
* `output` — each other generated-code difference from the pair (manager ruling
  `a1`), and each file a registered golden still lists `unmatched`.
  Both measured kinds come from `docs/byte-match-ledger-measurements/`: a cause is
  `<kind>:<sha256[:12]>/<cause-slug>`, and a comparison that refuses or was not
  measured is a row of its own;
* `rescreen` — each continuation candidate a since-retired crozier refusal had
  stopped, with the outcome its rescreen recorded;
* `ticket` — read from `docs/byte-match-ledger-decisions.tsv`.

A key `docs/byte-match-ledger-measurements/registrations.tsv` names was registered
at closeout as a byte-matching corpus row (manager ruling `a18`): its feature or
search-incomplete combination row reads `witness`, and a proof-blocked combination
names it. Whether its region row moves to `golden` follows the reach measurement of
that document at the key's handling site, recorded in
`docs/byte-match-ledger-measurements/README.md`.

A measured gap's state follows the finished tree's measurement: a cause whose
document now byte-matches the pair in every mode it was seen in is `departure`
when a departure's evidence (`docs/departures/evidence/<id>.md`) names it, else
`fixed`; a gap still measured is classified in its record (`classification`):
`known-fern-matching-bug` (user ruling `u1`), `valid-difference-to-fix` or
`fern-defect` (manager ruling `a18`). A cause's classification must agree with that
measurement: once its document byte-matches it reads `catalogued-departure` where a
departure's evidence names it and `fixed` where none does, and a stale label is
refused. A cause classified `catalogued-departure` that a departure's evidence names
is `departure` while its document still differs by other causes. A `known-fern-matching-bug` stays one when its document byte-matches,
because matching the bug is what closed the difference.

The decisions file (`gap_id`, `state`, `evidence`, `ruling`, and an optional
`subject`) overrides the state, evidence and ruling of any derived row, and adds
the `ticket` rows. Its `subject` is used only where no committed record supplies
one; a stated subject that disagrees with a derived one is refused.

Usage: byte-match-ledger.py [--root DIR] [--decisions FILE] [--registrations FILE] [--settlement FILE]
                            [--continuation-verdicts FILE] [--comparisons FILE] [--certified-screen FILE]
                            [--check [--ledger FILE]]

`--check` prints nothing and compares instead: the ledger this script derives must
equal the committed one (`--ledger`, default `docs/byte-match-ledger.tsv`) line for
line. Regenerate it with
`python3 tools/surface-census/byte-match-ledger.py > docs/byte-match-ledger.tsv`.

Exit status: 0 when the ledger printed (or, with `--check`, matched), no row is
`open` and every row's evidence resolves; 1 when a record cannot be read or is
malformed (a column missing, a row wider or narrower than its header, an unknown
mode or outcome, a record given twice), a decisions row is invalid, the combination tally disagrees with the coverage
headline's, a row is still `open`, an evidence cell resolves to nothing, or
`--check` finds the committed ledger differs (each reason on stderr); 2 on a usage
error.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import io
import os
import re
import sys
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field, fields, replace
from enum import StrEnum
from pathlib import Path
from types import ModuleType
from typing import Any, ClassVar, Protocol, TypeAlias, TypeVar

HERE = Path(__file__).resolve().parent
SURFACE = Path("docs/openapi-surface")
DECISIONS = Path("docs/byte-match-ledger-decisions.tsv")
LEDGER = Path("docs/byte-match-ledger.tsv")
INVENTORY = Path("docs/departures/evidence/invalid-example-values/inventory.tsv")
UNSATISFIABLE_EVIDENCE = "docs/departures/evidence/invalid-example-values/README.md#the-contradictory-schemas"
DEPARTURE_EVIDENCE = Path("docs/departures/evidence")
CONTINUATION = SURFACE / "witness-search-fixture-only-schemas-continuation"
CERTIFIED_SCREEN = SURFACE / "witness-search-combinations-schemas/certified.tsv"
POPULATION_SETTLEMENT = SURFACE / "witness-search-combination-populations/settlement.tsv"
DEPARTURES = Path("assets/departures.yml")
MEASUREMENTS = Path("docs/byte-match-ledger-measurements")
REGISTRATIONS = MEASUREMENTS / "registrations.tsv"
UNCONFIRMED = MEASUREMENTS / "unconfirmed.tsv"
# Where the measurements README lists every request-validation row the finished tree left unconfirmed.
UNCONFIRMED_EVIDENCE = f"{MEASUREMENTS.as_posix()}/README.md#unconfirmed-at-the-finished-tree"
FIXTURES = Path("tests/fixtures")
CORPUS = FIXTURES / "CORPUS.md"
UNWITNESSED = re.compile(r": (?:only a hand-written fixture|search-incomplete|no registered witness)")
E2E = Path("crates/crozier-e2e/tests/e2e.rs")
COLUMNS = ("gap_id", "kind", "subject", "state", "evidence", "ruling")
DECISION_COLUMNS = ("gap_id", "state", "evidence", "ruling")
DECISION_HEADERS = (DECISION_COLUMNS, (*DECISION_COLUMNS, "subject"))
SETTLEMENT_COLUMNS = ("sha256", "document", "keys", "outcome", "detail")
# Owner codes of the certified screen's root-cause table that are worked-example causes.
EXAMPLE_CAUSES = frozenset({"EXS", "EXF", "EXL", "EXV", "PTRBODY"})
# crozier refusal classes a later fix retired for some documents (#985, #991): a
# candidate a recorded screen stopped on one of them owed a rescreen.
RETIRED_REFUSALS = (
    "object-property-name-collision",
    "type-name-collision",
    "example-unexpected-property",
    "example-not-enum-value",
)
LINK = re.compile(r"\]\(([^)\s]+)\)")
SEARCH_VERDICT = re.compile(r"search: ([a-z-]+)")
GAP_CITATION = re.compile(r"(?:example-value|output):[0-9a-f]{12}/[A-Za-z0-9._-]+")

U1 = "user u1: known Fern bug, matched for now"
A18_FIX = (
    "manager a18 (the user's standing ruling: valid differences are fixed in this run): "
    "a valid difference crozier must fix, handed to the fix node a18 adds"
)
A18_DEFECT = (
    "manager a18: a Fern defect crozier departs from, awaiting its catalogued departure "
    "(docs/departures/README.md) from the fix node a18 adds"
)
BOUNDED_POOL = (
    "awaits the user's answer on the 40-hour spec-pool re-download (manager ruling a0 keeps every search "
    "inside the default bounded pool until then)"
)
UNSETTLED_GENERATION = (
    "awaits the user's decision whether to fund the certified generation of the population screen's "
    "unsettled candidates (manager ruling a17)"
)
# What a combination `coverage-proof` left `class:open` is attributed to, as its
# `why_no_branch` cell in `combination-cooccurrence.tsv` opens (after `search:<record>;`):
# only a new specification could settle it; its features entail each other, so no
# feature-alone control exists; or crozier reads both features only in an arm it shares
# with other keywords (manager ruling c0.1).
# The coverage report's reason for a combination whose search read every candidate and found no witness.
EXHAUSTED_SEARCH = "`search exhausted`"
NEW_SPEC_SEARCH = "needs a new-spec search"
# A combination the re-downloaded pool's population screen still leaves open, by the
# reason its record states per key under manager ruling a17's rule: a pending candidate
# that differs awaits the user's fix decision (a9); a key past 5% permanently
# unfetchable candidates can be settled only by documents the pool no longer serves,
# or by a ruling on that bound.
POPULATION_DIFFERS = (
    "awaits the user's decision whether to fix the newly found differences of its pending candidates "
    "(manager ruling a9; the spec-pool re-download ran): "
)
# A combination whose only differing pending candidates are documents crozier refuses
# under a refusal the ledger already carries as ruled (manager ruling a79): no fix node
# owes it a generator change, so the refusal's ruling is the key's (manager ruling a132).
DIFFERS_ALONE = re.compile(r"\d+ certified-screen-pending documents differ from the pair \(manager ruling a9\)")
RULED_REFUSAL_OPEN = (
    "the key's only differing pending candidates are documents crozier refuses under this ruling, so it is no "
    "generator gap, and the combination still has no witness (manager rulings a79, a132): "
)
POPULATION_UNFETCHABLE = (
    "awaits the user's ruling on what settles a key past 5% permanently unfetchable candidates (manager "
    "ruling a17 keeps it search-incomplete; the spec-pool re-download ran, and only new documents remain): "
)
ENTAILMENT = "entailment: co-occurrence only"
NO_FEATURE_REGION = "no feature-specific region:"
OPEN_PROOF_ATTRIBUTIONS = (NEW_SPEC_SEARCH, ENTAILMENT, NO_FEATURE_REGION)
OPEN_PROOF_CELL = re.compile(r"class:open(?: search:\S+)?;\s*(.*)", re.S)
PAIR_REFUSES = (
    "manager a19: decided by evidence: the document's own examples are invalid against its schema, so the pair's "
    "refusal is no mere Fern limitation; crozier's default mode generates it, as docs/fern-refusals/classes.tsv "
    "records for these refusal classes, and --fern-strict must refuse it as the class does but generates it, a "
    "valid difference handed to the fix node a18 adds"
)
AWAITING_FIX = (
    "awaits the user's decision whether to fix the differences the spec-pool witness search newly found "
    "(manager rulings a6, a9): a valid crozier-side difference, grouped by root cause in its cause slug"
)
# A `fern-refuses` comparison whose `refusal_class` opens with this names crozier's own refusal class: both
# sides refuse the document for the matching reason, which is parity (manager ruling a10).
BOTH_REFUSE_CLASS = "both-refuse:"
# A search that read every candidate it names and whose only executors differ from the pair: closing it
# needs the generator fix the user has yet to decide on (manager ruling a9).
EXECUTORS_DIFFER = (
    "awaits the user's decision whether to fix the newly found differences of its executors (manager ruling a9): "
    "its search read every named candidate, and each one that executes it differs from the pair or is not "
    "registrable"
)
NOT_MEASURED = (
    "awaits the user's answer on the 40-hour spec-pool re-download: the relative `$ref` sibling the comparison "
    "needs was never acquired (manager ruling a0)"
)
EMPTY_SDK = (
    "design-review ruling empty-sdk-refused (2026-11-01): a document with an unresolvable reference is refused "
    "in both modes rather than generated as an empty SDK"
)
# The only attributions a row left in a `residual-*` state may open its ruling with: a
# ruling the user gave, or a new-spec search the user has yet to fund (closeout).
RESIDUAL_ATTRIBUTIONS = (
    "user u1:",
    "design-review ruling empty-sdk-refused",
    "awaits the user's",
    *OPEN_PROOF_ATTRIBUTIONS,
)


class Classification(StrEnum):
    """How a measurement record classifies a gap the finished tree still shows; empty when unclassified."""

    UNCLASSIFIED = ""
    UNSATISFIABLE_SCHEMA = "unsatisfiable-schema"
    FIXED = "fixed"
    EMPTY_SDK_REFUSED = "empty-sdk-refused"
    KNOWN_FERN_MATCHING_BUG = "known-fern-matching-bug"
    VALID_DIFFERENCE_TO_FIX = "valid-difference-to-fix"
    FERN_DEFECT = "fern-defect"
    # A valid crozier-side difference the spec-pool witness search newly found; whether to fix it awaits the
    # user (manager rulings a6, a9, a11).
    AWAITING_FIX_DECISION = "awaiting-fix-decision"
    # A cause crozier departs from the pair on, on purpose: the departure's evidence names the gap.
    CATALOGUED_DEPARTURE = "catalogued-departure"


CLASSIFIED = {
    Classification.EMPTY_SDK_REFUSED: EMPTY_SDK,
    Classification.KNOWN_FERN_MATCHING_BUG: U1,
    Classification.VALID_DIFFERENCE_TO_FIX: A18_FIX,
    Classification.FERN_DEFECT: A18_DEFECT,
}


class Kind(StrEnum):
    EXAMPLE_VALUE = "example-value"
    OUTPUT = "output"
    COMBINATION = "combination"
    FEATURE = "feature"
    RESCREEN = "rescreen"
    TICKET = "ticket"


class Mode(StrEnum):
    LITERALS = "literals"
    PYTHON_ENUMS = "python-enums"


class Outcome(StrEnum):
    MATCH = "match"
    DIFFERS = "differs"
    CROZIER_REFUSES = "crozier-refuses"
    FERN_REFUSES = "fern-refuses"
    NOT_MEASURED = "not-measured-sibling-missing"


class Settlement(StrEnum):
    """A certified-screen candidate's closeout outcome, as its comparisons give it."""

    BYTE_MATCHED = "byte-matched"
    DIFFERING = "differing"
    UNSETTLED = "unsettled"
    # Fern refuses it at the pair and crozier refuses it for the matching reason (manager ruling a10).
    BOTH_REFUSE = "both-refuse"


class TargetKind(StrEnum):
    """What a continuation verdict searched for: one code arm, or a whole census feature."""

    ARM = "arm"
    FEATURE = "feature"


class ScreenOutcome(StrEnum):
    """How the certified screen settled a document against the pair."""

    ATTRIBUTED_RESIDUAL = "attributed-residual"
    BYTE_MATCH = "byte-match"
    FERN_LIMITATION = "fern-limitation"
    FERN_REFUSAL = "fern-refusal"
    OPEN_PARITY_GAP = "open-parity-gap"
    REPAIRED_HERE = "repaired-here"


class State(StrEnum):
    OPEN = "open"
    FIXED = "fixed"
    NO_CHANGE_OWED = "no-change-owed"
    DEPARTURE = "departure"
    WITNESS = "witness"
    EXHAUSTED = "exhausted"
    RESIDUAL_RULED = "residual-ruled"
    RESIDUAL_AWAITING_RULING = "residual-awaiting-ruling"
    STALE = "stale"


RESIDUAL = frozenset({State.RESIDUAL_RULED, State.RESIDUAL_AWAITING_RULING})


@dataclass(frozen=True)
class Row:
    gap_id: str
    kind: Kind
    subject: str
    state: State
    evidence: str
    ruling: str = ""

    def cells(self) -> tuple[str, ...]:
        return (self.gap_id, self.kind.value, self.subject, self.state.value, self.evidence, self.ruling)


@dataclass(frozen=True)
class Decision:
    gap_id: str
    state: State
    evidence: str
    ruling: str
    subject: str


# A document's SHA-256, a ledger row's `<kind>:<name>`, and a census combination key:
# each is validated where a record is parsed, and named here so a signature says which.
Digest: TypeAlias = str
GapId: TypeAlias = str
ComboKey: TypeAlias = str
E = TypeVar("E", bound=StrEnum)


class DataclassRecord(Protocol):
    """A dataclass type: what `dataclasses.fields` reads a record's columns from."""

    __dataclass_fields__: ClassVar[dict[str, Any]]


R = TypeVar("R", bound=DataclassRecord)


def digest(value: str) -> Digest:
    if not re.fullmatch(r"[0-9a-f]{64}", value):
        raise ValueError("is no SHA-256 digest (64 lowercase hex digits)")
    return value


def gap_id_of(value: str) -> GapId:
    if not re.fullmatch(r"[a-z-]+:\S+", value) or value.split(":", 1)[0] not in set(Kind):
        raise ValueError("is not `<kind>:<name>`")
    return value


def mode_list(value: str) -> str:
    """`both`, or a comma-separated list of enum modes, kept as written."""
    if value != "both":
        for mode in value.split(","):
            member(Mode)(mode.strip())
    return value


def keys_of(value: str) -> tuple[ComboKey, ...]:
    keys = tuple(value.split(","))
    if not all(keys) or len(set(keys)) != len(keys):
        raise ValueError("is not a list of distinct, non-empty combination keys")
    return keys


def search_verdict(value: str) -> str:
    """A continuation target's verdict: its search's outcome, or the corpus rows that registered it."""
    if not re.fullmatch(r"exhausted|search-incomplete|registered:\d+(?:\+\d+)*", value):
        raise ValueError("is not `exhausted`, `search-incomplete` or `registered:<corpus row>[+<corpus row>...]`")
    return value


def rejected_count(value: str) -> int | None:
    """A call count, or `None` where the finished tree's calls were not measured."""
    if value == "not-measured":
        return None
    if not value.isdigit():
        raise ValueError("is neither a call count nor `not-measured`")
    return int(value)


def member(enum: type[E]) -> Callable[[str], E]:
    def parse(value: str) -> E:
        try:
            return enum(value)
        except ValueError:
            raise ValueError(f"is not one of {[item.value for item in enum]}") from None

    return parse


@dataclass(frozen=True)
class Comparison:
    """One `crozier compare` of a document against its pair tree, in one enum mode."""

    sha256: Digest = field(metadata={"parse": digest})
    document: str
    mode: Mode = field(metadata={"parse": member(Mode)})
    outcome: Outcome = field(metadata={"parse": member(Outcome)})
    refusal_class: str
    fern_exit: str
    detail: str


@dataclass(frozen=True)
class Cause:
    """A measured document's attributed difference from the pair (`causes.tsv`)."""

    gap_id: GapId = field(metadata={"parse": gap_id_of})
    sha256: Digest = field(metadata={"parse": digest})
    document: str
    modes: str = field(metadata={"parse": mode_list})
    pair_writes: str
    crozier_writes: str
    cause: str
    validity: str
    assessment: str
    classification: Classification = field(metadata={"parse": member(Classification)})

    def measured_modes(self) -> set[Mode]:
        return set(Mode) if self.modes == "both" else {Mode(mode.strip()) for mode in self.modes.split(",")}


@dataclass(frozen=True)
class RefusalNote:
    """Why crozier refuses a document the pair generates (`crozier-refusal-causes.tsv`)."""

    sha256: Digest = field(metadata={"parse": digest})
    cause: str
    assessment: str
    classification: Classification = field(metadata={"parse": member(Classification)})


@dataclass(frozen=True)
class RequestValidation:
    """A golden's documented calls the full request schema rejected (`golden-request-validation.tsv`)."""

    gap_id: GapId = field(metadata={"parse": gap_id_of})
    golden: str
    category: str
    calls: str
    keywords: str
    cause: str
    finished_rejected: int | None = field(metadata={"parse": rejected_count})
    classification: Classification = field(metadata={"parse": member(Classification)})


class Extent(StrEnum):
    """How much of a request-validation row the finished tree's sweep measured."""

    UNCONFIRMED = "unconfirmed"
    PARTIAL = "partial"


def commit_of(value: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{10,40}", value):
        raise ValueError("is no abbreviated commit name (10 to 40 lowercase hex digits)")
    return value


@dataclass(frozen=True)
class Unconfirmed:
    """A request-validation row the finished tree's sweep could not (fully) re-measure (`unconfirmed.tsv`)."""

    gap_id: GapId = field(metadata={"parse": gap_id_of})
    extent: Extent = field(metadata={"parse": member(Extent)})
    measured_at: str = field(metadata={"parse": commit_of})
    why: str


@dataclass(frozen=True)
class RuntimeFailure:
    """A golden's runtime failure and how the finished tree fares (`golden-runtime-failures.tsv`)."""

    gap_id: GapId = field(metadata={"parse": gap_id_of})
    golden: str
    failure: str
    finished_tree: str

    @property
    def passes(self) -> bool:
        return self.finished_tree.startswith("passes")


@dataclass(frozen=True)
class UnmatchedFile:
    """A file a registered golden lists `unmatched`, with its cause (`registered-unmatched.tsv`)."""

    golden: str
    file: str
    cause: str
    classification: Classification = field(metadata={"parse": member(Classification)})


@dataclass(frozen=True)
class InventoryEntry:
    """A worked-example value the invalid-example inventory records."""

    golden: str
    file: str
    line: str
    argument: str
    fern_value: str
    constraint: str
    disposition: str
    mechanism: str


@dataclass(frozen=True)
class ContinuationVerdict:
    """A target the fixture-only `schemas` continuation searched, and its verdict."""

    key: ComboKey
    kind: TargetKind = field(metadata={"parse": member(TargetKind)})
    arm: str
    verdict: str = field(metadata={"parse": search_verdict})
    covers: str
    anchor: str


@dataclass(frozen=True)
class ContinuationEntry:
    """A candidate document the continuation screened for one key and target."""

    sha256: Digest = field(metadata={"parse": digest})
    document: str
    key: ComboKey
    target: str
    screening: str


@dataclass(frozen=True)
class ScreenEntry:
    """A document the certified screen compared against the pair."""

    sha256: Digest = field(metadata={"parse": digest})
    document: str
    outcome: ScreenOutcome = field(metadata={"parse": member(ScreenOutcome)})
    detail: str


@dataclass(frozen=True)
class Settled:
    """One `settlement.tsv` row: a pending document, the keys it is pending for, and its outcome."""

    sha256: Digest = field(metadata={"parse": digest})
    document: str
    keys: tuple[ComboKey, ...] = field(metadata={"parse": keys_of})
    outcome: Settlement = field(metadata={"parse": member(Settlement)})
    detail: str


@dataclass(frozen=True)
class Registration:
    """A key closeout registered as a byte-matching corpus row (manager ruling a18)."""

    key: ComboKey
    corpus_row: str
    fixture: str
    licence: str


@dataclass(frozen=True)
class CombinationReason:
    """A selected combination's selector and the search record its `why` cell cites first."""

    selector: str
    record: str | None


@dataclass
class Stopped:
    """A continuation document a since-retired refusal stopped, gathered over its census rows."""

    document: str
    keys: set[ComboKey] = field(default_factory=set)
    classes: set[str] = field(default_factory=set)
    outcomes: Counter[str] = field(default_factory=Counter)


@dataclass(frozen=True)
class Sources:
    """Where the ledger reads each record a caller may substitute (the mutation tests' edited copies)."""

    decisions: Path
    registrations: Path
    settlement: Path
    verdicts: Path
    comparisons: Path
    certified_screen: Path
    cooccurrence: Path
    unconfirmed: Path

    @classmethod
    def at(cls, root: Path, **given: Path | None) -> Sources:
        """Each record at its committed path under `root`, unless `given` names another."""
        committed = {
            "decisions": DECISIONS,
            "registrations": REGISTRATIONS,
            "settlement": POPULATION_SETTLEMENT,
            "verdicts": CONTINUATION / "verdicts.tsv",
            "comparisons": MEASUREMENTS / "comparisons.tsv",
            "certified_screen": CERTIFIED_SCREEN,
            "cooccurrence": SURFACE / "combination-cooccurrence.tsv",
            "unconfirmed": UNCONFIRMED,
        }
        return cls(**{name: given.get(name) or root / path for name, path in committed.items()})


class LedgerError(Exception):
    """A record the ledger reads is missing or malformed."""


def load(name: str) -> ModuleType:
    """One of this directory's hyphen-named scripts, as a module."""
    path = HERE / name
    spec = importlib.util.spec_from_file_location(name.removesuffix(".py").replace("-", "_"), path)
    if spec is None or spec.loader is None:
        raise LedgerError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def one_line(text: str) -> str:
    """A cell's text as one ledger line: markdown links read as their text, no tabs."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", text.replace("\\|", "|")).strip()


def short(text: str, limit: int = 160) -> str:
    text = one_line(text)
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def repo_link(base: Path, target: str) -> str:
    """A markdown link target written in `base`'s directory, as a repository-relative path."""
    path, _, anchor = target.partition("#")
    resolved = os.path.normpath((base.parent / path).as_posix()) if path else base.as_posix()
    return f"{Path(resolved).as_posix()}#{anchor}" if anchor else Path(resolved).as_posix()


def first_link(base: Path, cell: str) -> str | None:
    for target in LINK.findall(cell):
        if not target.startswith(("http://", "https://", "#")):
            return repo_link(base, target)
    return None


def tsv_header(path: Path) -> tuple[str, ...]:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        raise LedgerError(f"{path}: cannot be read ({error})") from error
    if not lines:
        raise LedgerError(f"{path}: has no header row")
    return tuple(lines[0].split("\t"))


def read_tsv(path: Path, columns: Iterable[str]) -> list[dict[str, str]]:
    """`path`'s rows by column, refused unless its header names every one of `columns`
    and every row fills exactly the header's cells."""
    header = tsv_header(path)
    if repeated := sorted({column for column in header if header.count(column) > 1}):
        raise LedgerError(f"{path}: its header names {', '.join(repeated)} more than once")
    if missing := [column for column in columns if column not in header]:
        raise LedgerError(f"{path}: its header lacks {', '.join(missing)}")
    rows = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines()[1:], start=2):
        cells = line.split("\t")
        if len(cells) != len(header):
            raise LedgerError(f"{path}:{number}: {len(cells)} cells where its header names {len(header)}")
        rows.append(dict(zip(header, cells, strict=True)))
    return rows


def read_records(path: Path, record: type[R]) -> list[R]:
    """`path`'s rows as `record`s, each field read from its column as text or through the `parse`
    its field metadata names; a cell that parser rejects is refused, naming its line, column and value."""
    columns = fields(record)
    records = []
    for number, cells in enumerate(read_tsv(path, [column.name for column in columns]), start=2):
        values = {}
        for column in columns:
            try:
                values[column.name] = column.metadata.get("parse", str)(cells[column.name])
            except ValueError as error:
                raise LedgerError(f"{path}:{number}: {column.name} `{cells[column.name]}` {error}") from error
        records.append(record(**values))
    return records


def read_comparisons(path: Path) -> dict[Digest, dict[Mode, Comparison]]:
    """Each document's comparison in each mode it was measured in. A second record of one,
    or a digest whose modes name different documents, is refused."""
    outcomes: dict[Digest, dict[Mode, Comparison]] = defaultdict(dict)
    for comparison in read_records(path, Comparison):
        modes = outcomes[comparison.sha256]
        if comparison.mode in modes:
            raise LedgerError(
                f"{path}: {comparison.sha256} is recorded twice in {comparison.mode}; keep one measurement"
            )
        if any(other.document != comparison.document for other in modes.values()):
            raise LedgerError(f"{path}: {comparison.sha256} names more than one document across its modes")
        modes[comparison.mode] = comparison
    return dict(outcomes)


def residual(gap_id: str, kind: Kind, subject: str, evidence: str, ruling: str, *, ruled: bool = False) -> Row:
    state = State.RESIDUAL_RULED if ruled else State.RESIDUAL_AWAITING_RULING
    return Row(gap_id, kind, subject, state, evidence, ruling)


def feature_rows(root: Path, gate: ModuleType) -> Iterator[Row]:
    """Every non-combination census row, by its category and its cited search."""
    censuses: dict[Path, tuple[Counter[tuple[str, str]], Counter[tuple[str, str]]]] = {}
    for key, (region, cells) in sorted(gate.region_rows(root).items()):
        if key.startswith("combo-"):
            continue
        base = SURFACE / region
        category, evidence_cell, settlement = cells[3].strip("`"), cells[4], cells[7]
        where = short(cells[2], 70)
        verdict = match.group(1) if (match := SEARCH_VERDICT.search(evidence_cell)) else None
        cited = first_link(base, evidence_cell)
        searched = first_link(base, evidence_cell.split("search:", 1)[1]) if "search:" in evidence_cell else None
        gap_id = f"feature:{key}"
        record = searched_census(root, searched) if category == "handwritten" and verdict != "exhausted" else None
        if record is not None and record not in censuses:
            censuses[record] = continuation_census(root, record)
        outstanding, differing = censuses.get(record, (Counter(), Counter())) if record else (Counter(), Counter())
        match category, verdict:
            case "golden", _:
                yield Row(
                    gap_id,
                    Kind.FEATURE,
                    f"{where}: a registered golden witness byte-matches it",
                    State.WITNESS,
                    (SURFACE / "golden-reach.tsv").as_posix(),
                )
            case "handwritten", "exhausted":
                yield Row(
                    gap_id,
                    Kind.FEATURE,
                    f"{where}: no real specification is registrable; a hand-written fixture byte-matches it",
                    State.EXHAUSTED,
                    cited or base.as_posix(),
                )
            case "handwritten", _ if outstanding[(key, "feature")] == 0 and differing[(key, "feature")]:
                yield residual(
                    gap_id,
                    Kind.FEATURE,
                    f"{where}: only a hand-written fixture reaches it; its witness search read every candidate, "
                    f"and its {differing[(key, 'feature')]} candidates that execute it differ from the pair (the "
                    "search record names each)",
                    searched or cited or base.as_posix(),
                    EXECUTORS_DIFFER,
                )
            case "handwritten", _:
                yield residual(
                    gap_id,
                    Kind.FEATURE,
                    f"{where}: only a hand-written fixture reaches it; its bounded witness search stays "
                    "search-incomplete (the search record names the bound and its outstanding candidates)",
                    searched or cited or base.as_posix(),
                    BOUNDED_POOL,
                )
            case "limitations", _:
                yield Row(
                    gap_id,
                    Kind.FEATURE,
                    f"{where}: a Fern limitation: Fern does not generate it, and crozier matches",
                    State.NO_CHANGE_OWED,
                    cited or "docs/fern-limitations.md",
                )
            case "gap", _ if settlement.lstrip("`*").startswith("UNREACHABLE"):
                yield Row(
                    gap_id,
                    Kind.FEATURE,
                    f"{where}: an unreachable differential pair: a committed pair proves it moves no generated file",
                    State.NO_CHANGE_OWED,
                    first_link(base, settlement) or base.as_posix(),
                )
            case _:
                yield Row(
                    gap_id,
                    Kind.FEATURE,
                    f"{where}: no proof recorded ({category})",
                    State.OPEN,
                    base.as_posix(),
                )


def arm_name(arm: str) -> str:
    """`src/ir.rs::Builder::add_object[...]` -> `add_object`."""
    return arm.split("[", 1)[0].rsplit("::", 1)[-1]


def continuation_census(
    root: Path, record: Path = CONTINUATION
) -> tuple[Counter[tuple[str, str]], Counter[tuple[str, str]]]:
    """Per (key, target) of a witness search's `census.tsv` (`record` names the search's directory): its candidates
    still outstanding, and those whose screen differs from the pair. A row's current reading is what precedes its
    `; earlier:` history: outstanding where it is `search-incomplete` or `unsettled`, or an admitted candidate whose
    certified-pair screen is still outstanding; differing where it reads `differs`."""
    census = read_records(root / record / "census.tsv", ContinuationEntry)
    outstanding: Counter[tuple[str, str]] = Counter()
    differing: Counter[tuple[str, str]] = Counter()
    for row in census:
        target = (row.key, row.target.strip('"'))
        current = row.screening.strip('"').split("; earlier:", 1)[0]
        # An `admissible: <grant>; <outcome>` reading (the first fixture-only search's form) states its outcome after
        # the grant; every other reading opens with it.
        admitted = current.startswith("admissible:")
        if current.startswith(("search-incomplete", "unsettled")) or (admitted and "screen outstanding" in current):
            outstanding[target] += 1
        elif current.startswith("differs") or (admitted and "; differs" in current):
            differing[target] += 1
    return outstanding, differing


def searched_census(root: Path, searched: str | None) -> Path | None:
    """The search directory whose `census.tsv` (in the continuation's columns) a feature row's search link names."""
    if not searched or not searched.split("#", 1)[0].endswith("/README.md"):
        return None
    record = Path(searched.split("#", 1)[0]).parent
    census = root / record / "census.tsv"
    if not census.is_file() or not {"key", "target", "screening"} <= set(tsv_header(census)):
        return None
    return record


def continuation_rows(root: Path, region: dict[str, tuple[str, list[str]]], path: Path) -> Iterator[Row]:
    """Arms and residual-only supplements the fixture-only `schemas` continuation searched (`path`'s verdicts)."""
    verdicts = read_records(path, ContinuationVerdict)
    outstanding, differing = continuation_census(root)
    arms = Counter((target.key, arm_name(target.arm)) for target in verdicts if target.kind is TargetKind.ARM)
    for target in verdicts:
        registered = target.verdict.startswith("registered:")
        if target.verdict not in {"search-incomplete", "exhausted"} and not registered:
            continue
        key, covers = target.key, [cover.strip() for cover in target.covers.split(",")]
        # A cover main has since retired leaves the arm nothing hand-written to stand on here, unless a registered
        # document superseded it: that arm keeps its row, naming the witness.
        superseded = registered and target.kind is TargetKind.ARM
        if not superseded and not all((root / SURFACE / "handwritten" / cover).is_dir() for cover in covers if cover):
            continue
        evidence = f"{(CONTINUATION / 'README.md').as_posix()}#{target.anchor}"
        if target.kind is TargetKind.ARM:
            name = arm_name(target.arm)
            if arms[(key, name)] > 1 and (keyword := re.search(r'""(\w+)""', target.arm)):
                name = f"{name}.{keyword.group(1)}"
            gap_id, label = f"feature:{key}@{name}", f"`{key}` arm `{name}`"
            searched = (key, f"arm {target.arm}")
        elif region.get(key, ("", ["", "", "", ""]))[1][3].strip("`") != "handwritten":
            gap_id, label = f"feature:{key}@supplement", f"`{key}`: its residual-only supplement"
            searched = (key, "feature")
        else:
            continue
        count = outstanding[searched]
        if registered:
            rows = target.verdict.removeprefix("registered:").replace("+", ", ")
            yield Row(
                gap_id,
                Kind.FEATURE,
                f"{label}: its search read every candidate; the registered corpus row {rows} is its witness",
                State.WITNESS,
                evidence,
            )
        elif target.verdict == "exhausted":
            yield Row(
                gap_id,
                Kind.FEATURE,
                f"{label}: no registered witness executes it; the bounded search read every candidate and none "
                "is registrable; a hand-written fixture covers it",
                State.EXHAUSTED,
                evidence,
            )
        elif count == 0 and differing[searched]:
            yield residual(
                gap_id,
                Kind.FEATURE,
                f"{label}: no registered witness executes it; its search read every candidate, and its "
                f"{differing[searched]} executors that generate differ from the pair (the census names each)",
                evidence,
                EXECUTORS_DIFFER,
            )
        else:
            yield residual(
                gap_id,
                Kind.FEATURE,
                f"{label}: no registered witness executes it; bounded search incomplete, {count} candidates "
                "outstanding (the census names the bound that stopped each)",
                evidence,
                BOUNDED_POOL,
            )


def combination_rows(root: Path, coverage: ModuleType, audit_path: Path, population_path: Path) -> Iterator[Row]:
    """Each selected combination, classed as `combination_proofs` counts it; `population_path` is the population
    screen's README, whose verdict table rules each key that screen keeps open."""
    parser = coverage.reader()
    reach = coverage.reader("golden-reach.py")
    surface = root / SURFACE
    ledger = {item.key: item for _rank, item in reach.read_ledger(surface / "golden-reach.tsv")}
    audit, failures = reach.read_cooccurrence(audit_path)
    audit_rows = audit
    if failures:
        raise LedgerError("; ".join(failures))
    table = reach.read_sites_table(surface / "golden-reach-sites.tsv")
    decided = coverage.decided_keys(root)
    ruled = coverage.user_ruled_combinations(root)
    why = combination_reasons(root)
    unproven = unproven_reasons(root)
    population = population_incomplete(population_path)
    tally: Counter[str] = Counter()
    cooccurrence_tsv = (SURFACE / "combination-cooccurrence.tsv").as_posix()
    for name in parser.region_files(root / "docs/openapi-surface-coverage.md"):
        for cells in parser.region_rows((surface / name).read_text(encoding="utf-8")):
            key = cells[0].strip("`")
            if not key.startswith(parser.COMBINATION_PREFIX):
                continue
            category = cells[3].strip("`")
            settlement = cells[7].lstrip("`*").split(" ", 1)[0].strip("`*—")
            proof, measured = audit.get(key), ledger.get(key)
            cooccurrence = key in table and table[key].cooccurrence
            reason = why.get(key, CombinationReason("", None))
            record = reason.record
            subject_of = f"`{key}` ({reason.selector})"
            gap_id = f"combination:{key}"
            match category:
                case _ if (proof is not None and proof.proof_class == "open") or (
                    category == "golden" and cooccurrence and (proof is None or proof.proof_class is None)
                ):
                    tally["unproven"] += 1
                    ruling = open_proof_ruling(key, audit_rows[key].why_no_branch if key in audit_rows else "")
                    yield residual(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: a byte-matching witness lands both features, and coverage-proof left it "
                        f"`class:open`: {next(a for a in OPEN_PROOF_ATTRIBUTIONS if ruling.startswith(a)).rstrip(':')}",
                        cooccurrence_tsv,
                        ruling,
                        ruled=True,
                    )
                case _ if proof is not None and proof.proof_class == "independent":
                    if not (cooccurrence and category in {"golden", "handwritten"}):
                        raise LedgerError(
                            f"{cooccurrence_tsv}: `{key}` is `class:independent` without the shape that proof needs "
                            "(a co-occurrence site and a golden or hand-written region row); prove it or class it `open`"
                        )
                    tally["independent"] += 1
                    yield Row(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: independent handling checked against the pair",
                        State.WITNESS,
                        cooccurrence_tsv,
                    )
                case "golden" if (
                    measured is not None and measured.witnesses and measured.sites and not measured.unreached_sites
                ):
                    tally["real"] += 1
                    yield Row(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: a registered witness byte-matches at its interaction branch",
                        State.WITNESS,
                        (SURFACE / "golden-reach.tsv").as_posix(),
                    )
                case "golden":
                    tally["unproven"] += 1
                    yield residual(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: arm-unreached: its interaction branch is unreached by every registered "
                        f"witness ({short(unproven.get(key, 'golden-reach.tsv'), 120)})",
                        (SURFACE / "golden-reach.tsv").as_posix(),
                        BOUNDED_POOL,
                    )
                case "handwritten":
                    tally["handwritten"] += 1
                    yield Row(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: its search is exhausted; a hand-written fixture byte-matches it",
                        State.EXHAUSTED,
                        record or cooccurrence_tsv,
                    )
                case "limitations":
                    tally["measured"] += 1
                    yield Row(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: a Fern limitation: a committed measurement shows it generates nothing",
                        State.NO_CHANGE_OWED,
                        record or cooccurrence_tsv,
                    )
                case _ if key in decided:
                    tally["decided"] += 1
                    yield Row(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: a decided output-insensitive row: no crozier branch reads both features",
                        State.NO_CHANGE_OWED,
                        (SURFACE / "output-insensitive.tsv").as_posix(),
                    )
                case _ if settlement == coverage.Settlement.UNREACHABLE:
                    tally["measured"] += 1
                    yield Row(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: an unreachable differential pair: a committed measurement shows it "
                        "generates nothing",
                        State.NO_CHANGE_OWED,
                        record or cooccurrence_tsv,
                    )
                case _ if unproven.get(key, "").startswith(EXHAUSTED_SEARCH):
                    # Its search read every candidate and none witnesses it (manager ruling a17 of the spec-pool
                    # search): still unproven coverage, so the tally is unchanged; only the row's state closes.
                    tally["unproven"] += 1
                    yield Row(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: its search is exhausted: every candidate is settled and none is a registrable "
                        "witness; no hand-written fixture covers it",
                        State.EXHAUSTED,
                        record or cooccurrence_tsv,
                    )
                case _:
                    tally["unproven"] += 1
                    tally["ruled"] += key in ruled
                    yield residual(
                        gap_id,
                        Kind.COMBINATION,
                        f"{subject_of}: search-incomplete: no witness and no exhausted search "
                        f"({short(unproven.get(key, 'unproven'), 120)})",
                        f"{POPULATION_SETTLEMENT.parent.as_posix()}/README.md#verdicts"
                        if key in population
                        else record or cooccurrence_tsv,
                        population.get(key, BOUNDED_POOL),
                        ruled=key in ruled,
                    )
    headline = coverage.combination_proofs(root)
    mine = {field: tally[field] for field in ("real", "independent", "measured", "handwritten", "unproven", "decided")}
    theirs = {field: getattr(headline, field) for field in mine}
    if mine != theirs:
        raise LedgerError(f"combination tally {mine} disagrees with the coverage headline's {theirs}")


def population_incomplete(path: Path) -> dict[str, str]:
    """The ruling of each key the population screen keeps `search-incomplete`, off its record's verdict table.

    That table's rows are the three-cell `| key | verdict | why |` ones; the README is
    generated beside its settlement from the screen (`witness-populations-record.py`).
    """
    if not path.is_file():
        return {}
    reasons = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")] if line.startswith("| `") else []
        if len(cells) == 3 and cells[1] == "`search-incomplete`":
            differs = "differ from the pair" in cells[2]
            reasons[cells[0].strip("`")] = (POPULATION_DIFFERS if differs else POPULATION_UNFETCHABLE) + cells[2]
    return reasons


def open_proof_ruling(key: str, why_no_branch: str) -> str:
    """The ruling of a combination left `class:open`: its `why_no_branch` cell from its attribution on."""
    found = OPEN_PROOF_CELL.match(why_no_branch)
    attribution = found.group(1).strip() if found else ""
    if not attribution.startswith(OPEN_PROOF_ATTRIBUTIONS):
        raise LedgerError(
            f"{(SURFACE / 'combination-cooccurrence.tsv').as_posix()}: `{key}` is `class:open` but its why_no_branch "
            f"does not open (after `search:<record>;`) with one of {list(OPEN_PROOF_ATTRIBUTIONS)}"
        )
    return short(attribution, 300)


def combination_reasons(root: Path) -> dict[str, CombinationReason]:
    """Each selected combination's selector and the search record its `why` cell cites first."""
    base = SURFACE / "combinations.md"
    reasons: dict[str, CombinationReason] = {}
    for line in (root / base).read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) >= 6 and cells[0].startswith("`combo-"):
            reasons[cells[0].strip("`")] = CombinationReason(cells[1].strip("`"), first_link(base, cells[5]))
    return reasons


def unproven_reasons(root: Path) -> dict[str, str]:
    """The coverage report's `Unproven combinations, named` reason for each key it names."""
    text = (root / "docs/openapi-surface-coverage.md").read_text(encoding="utf-8")
    body = text.split("#### Unproven combinations, named", 1)[-1].split("\n#", 1)[0]
    return {
        found.group(1): found.group(2) for found in re.finditer(r"^\| `(combo-[^`]+)` \| [^|]+ \| (.*) \|$", body, re.M)
    }


def both_refuse(comparison: Comparison) -> bool:
    """A Fern refusal crozier mirrors for the matching reason: parity, not a gap (manager ruling a10)."""
    return comparison.outcome is Outcome.FERN_REFUSES and comparison.refusal_class.startswith(BOTH_REFUSE_CLASS)


def settled_outcome(modes: dict[Mode, Comparison] | None) -> Settlement:
    """The outcome a document's comparisons give: unsettled where none was measured, both-refuse where every
    measured mode is a Fern refusal crozier mirrors, byte-matched where every measured mode matches, else
    differing."""
    measured = [mode for mode in (modes or {}).values() if mode.outcome is not Outcome.NOT_MEASURED]
    if not measured:
        return Settlement.UNSETTLED
    if all(both_refuse(mode) for mode in measured):
        return Settlement.BOTH_REFUSE
    return Settlement.BYTE_MATCHED if all(mode.outcome is Outcome.MATCH for mode in measured) else Settlement.DIFFERING


def read_settlement(
    path: Path, comparisons: dict[Digest, dict[Mode, Comparison]], selected: set[ComboKey]
) -> list[Settled]:
    """`settlement.tsv`'s rows, refused unless each document is settled once, for selected combinations
    only, with the outcome its comparisons give."""
    if (header := tsv_header(path)) != SETTLEMENT_COLUMNS:
        raise LedgerError(f"{path}: its header {header} must be {SETTLEMENT_COLUMNS}")
    settled: dict[Digest, Settled] = {}
    for row in read_records(path, Settled):
        if row.sha256 in settled:
            raise LedgerError(f"{path}: {row.sha256} is settled twice; keep one row")
        if unknown := sorted(set(row.keys) - selected):
            raise LedgerError(
                f"{path}: {row.sha256} is settled for {', '.join(unknown)}, which {(SURFACE / 'combinations.md').as_posix()} "
                "does not select"
            )
        if (given := settled_outcome(comparisons.get(row.sha256))) != row.outcome:
            raise LedgerError(
                f"{path}: {row.sha256} reads `{row.outcome}` where {(MEASUREMENTS / 'comparisons.tsv').as_posix()} gives `{given}`"
            )
        settled[row.sha256] = row
    return list(settled.values())


def settlement_rows(root: Path, path: Path, comparisons_path: Path) -> Iterator[Row]:
    """One row per combination key whose population-screen candidates stay unsettled (manager ruling a17)."""
    comparisons = read_comparisons(comparisons_path)
    unsettled: Counter[str] = Counter()
    for row in read_settlement(path, comparisons, set(combination_reasons(root))):
        if row.outcome is Settlement.UNSETTLED:
            for key in row.keys:
                unsettled[key] += 1
    for key, count in sorted(unsettled.items()):
        yield residual(
            f"combination:{key}@unsettled-candidates",
            Kind.COMBINATION,
            f"`{key}`: {count} certified-screen candidates have no pair tree in the certified-tree store; their "
            "generation is outside closeout's bound, so they stay unsettled",
            POPULATION_SETTLEMENT.as_posix(),
            UNSETTLED_GENERATION,
        )


def ruled_refusal_open(root: Path, rows: list[Row], settlement: Path, comparisons_path: Path) -> list[Row]:
    """Name the ruled refusal that alone keeps a population key open, in place of a fix decision.

    A key the population record keeps open for a differing pending candidate awaits a fix
    decision (ruling a9), unless every such candidate is one crozier refuses under a
    refusal the ledger already carries `residual-ruled` (`output:<sha>/crozier-refuses-*`):
    then the key is `residual-ruled` under that refusal's ruling, which is what leaves it
    without a witness (manager rulings a79, a132). Anything else that keeps the key open
    leaves it awaiting its decision (manager ruling a133): a reason its record names beside
    the differing documents, a candidate neither refused by both sides nor ruled, or a
    refusal crozier gives in only one enum mode.
    """
    comparisons = read_comparisons(comparisons_path)
    differing: dict[str, set[str]] = {}
    otherwise_open: set[str] = set()
    for settled in read_settlement(settlement, comparisons, set(combination_reasons(root))):
        if settled.outcome is Settlement.DIFFERING:
            for key in settled.keys:
                differing.setdefault(key, set()).add(settled.sha256[:12])
            modes = comparisons[settled.sha256].values()
            if any(mode.outcome is not Outcome.CROZIER_REFUSES for mode in modes):
                otherwise_open.update(settled.keys)
        elif settled.outcome is not Settlement.BOTH_REFUSE:
            otherwise_open.update(settled.keys)
    refusals: dict[str, list[Row]] = {}
    for row in rows:
        prefix, _, slug = row.gap_id.partition("/")
        if row.state is State.RESIDUAL_RULED and prefix.startswith("output:") and slug.startswith("crozier-refuses-"):
            refusals.setdefault(prefix.removeprefix("output:"), []).append(row)
    named: list[Row] = []
    for row in rows:
        key = row.gap_id.removeprefix("combination:")
        shas = differing.get(key, set())
        if (
            row.kind is Kind.COMBINATION
            and row.ruling.startswith(POPULATION_DIFFERS)
            and DIFFERS_ALONE.fullmatch(row.ruling.removeprefix(POPULATION_DIFFERS))
            and key not in otherwise_open
            and shas
            and shas <= set(refusals)
        ):
            cited = [refusal for sha in sorted(shas) for refusal in refusals[sha]]
            rulings = "; ".join(dict.fromkeys(refusal.ruling.split(":", 1)[0] for refusal in cited))
            named_refusals = "; ".join(f"`{refusal.gap_id}`" for refusal in cited)
            row = replace(row, state=State.RESIDUAL_RULED, ruling=f"{rulings}: {RULED_REFUSAL_OPEN}{named_refusals}")
        named.append(row)
    return named


def inventory_rows(root: Path) -> Iterator[Row]:
    """The inventory's worked-example values crozier does not repair."""
    for row in read_records(root / INVENTORY, InventoryEntry):
        disposition = row.disposition
        if disposition == "repaired" and row.mechanism != "-":
            continue
        name = f"{row.golden}/{row.file}:{row.line}:{row.argument}"
        value = f"`{row.argument}` = {short(row.fern_value, 40)}"
        match disposition:
            case Classification.UNSATISFIABLE_SCHEMA:
                yield Row(
                    f"example-value:{name}",
                    Kind.EXAMPLE_VALUE,
                    f"{value}: its schema admits no value ({short(row.constraint, 60)}); Fern's value kept "
                    "with proof (the shipped unsatisfiable-schema treatment)",
                    State.FIXED,
                    UNSATISFIABLE_EVIDENCE,
                )
            case "declared-in-spec":
                yield residual(
                    f"example-value:{name}",
                    Kind.EXAMPLE_VALUE,
                    f"{value} is rejected by {short(row.constraint, 60)}: the document declares the value "
                    "itself and both Fern and crozier write it (valid-difference-to-fix: a valid value exists)",
                    INVENTORY.as_posix(),
                    A18_FIX,
                    ruled=True,
                )
            case _:
                yield Row(
                    f"example-value:{name}",
                    Kind.EXAMPLE_VALUE,
                    f"{value} is rejected by {short(row.constraint, 60)} and left {disposition}",
                    State.OPEN,
                    INVENTORY.as_posix(),
                )


def screen_causes(path: Path) -> tuple[dict[str, set[str]], dict[str, str]]:
    """The owner codes and document of each certified-screen document recorded as differing."""
    causes: dict[str, set[str]] = {}
    documents: dict[str, str] = {}
    for row in read_records(path, ScreenEntry):
        if row.outcome not in {ScreenOutcome.ATTRIBUTED_RESIDUAL, ScreenOutcome.OPEN_PARITY_GAP}:
            continue
        owners = re.search(r"Owners?:\s*(.*)$", row.detail)
        causes.setdefault(row.sha256, set()).update(re.findall(r"\b[A-Z]{2,9}\b", owners.group(1)) if owners else ())
        documents[row.sha256] = row.document
    return causes, documents


def screen_kind(codes: set[str]) -> Kind:
    return Kind.EXAMPLE_VALUE if codes and codes <= EXAMPLE_CAUSES else Kind.OUTPUT


def certified_screen_rows(screen: Path, measured: set[str]) -> Iterator[Row]:
    """Screened documents the certified screen records as differing that no measurement reaches."""
    causes, documents = screen_causes(screen)
    for digest, codes in sorted(causes.items()):
        if digest in measured:
            continue
        kind = screen_kind(codes)
        recorded = f"causes {', '.join(sorted(codes))}" if codes else "no cause recorded"
        yield Row(
            f"{kind.value}:{digest[:12]}",
            kind,
            f"{short(documents[digest], 80)}: recorded difference from the pair ({recorded})",
            State.OPEN,
            CERTIFIED_SCREEN.as_posix(),
        )


def departure_citations(root: Path) -> dict[str, str]:
    """Each measured gap a departure's evidence names, and that departure's id."""
    cited: dict[str, str] = {}
    for path in sorted((root / DEPARTURE_EVIDENCE).glob("*.md")):
        for gap in GAP_CITATION.findall(path.read_text(encoding="utf-8")):
            cited.setdefault(gap, path.stem)
    return cited


def closed_row(row: Row, cited: dict[str, str], what: str, evidence: str) -> Row:
    """A measured gap the finished tree no longer shows: a departure where one's evidence names it, else fixed."""
    if row.gap_id in cited:
        return replace(
            row,
            subject=short(f"{row.subject}; {what} through departure {cited[row.gap_id]}", 400),
            state=State.DEPARTURE,
            evidence=cited[row.gap_id],
        )
    return replace(row, subject=short(f"{row.subject}; {what}", 400), state=State.FIXED, evidence=evidence)


def classified_row(row: Row, classification: Classification, evidence: str) -> Row:
    """A measured gap the finished tree still shows, by its record's classification (u1, a18)."""
    match classification:
        case Classification.UNSATISFIABLE_SCHEMA:
            return replace(
                row,
                subject=short(f"{row.subject}; its schema admits no value", 400),
                state=State.NO_CHANGE_OWED,
                evidence=UNSATISFIABLE_EVIDENCE,
            )
        case Classification.FIXED:
            return replace(
                row,
                subject=short(f"{row.subject}; gone from the finished tree's diff", 400),
                state=State.FIXED,
                evidence=evidence,
            )
        case Classification.AWAITING_FIX_DECISION:
            return replace(
                row,
                subject=short(f"{row.subject} [{classification}]", 400),
                state=State.RESIDUAL_AWAITING_RULING,
                evidence=evidence,
                ruling=AWAITING_FIX,
            )
        case _ if classification in CLASSIFIED:
            return replace(
                row,
                subject=short(f"{row.subject} [{classification}]", 400),
                state=State.RESIDUAL_RULED,
                evidence=evidence,
                ruling=CLASSIFIED[classification],
            )
        case _:
            return replace(row, state=State.OPEN, evidence=evidence)


def measured_rows(root: Path, screen: Path, comparisons: Path) -> tuple[list[Row], set[str]]:
    """The measured rows, each stating the finished tree's measurement, and the documents measured."""
    base = root / MEASUREMENTS
    comparisons_tsv = (MEASUREMENTS / "comparisons.tsv").as_posix()
    causes_tsv = (MEASUREMENTS / "causes.tsv").as_posix()
    cited = departure_citations(root)
    outcomes = read_comparisons(comparisons)
    rows: list[Row] = []
    attributed: set[Digest] = set()
    for cause in read_records(base / "causes.tsv", Cause):
        attributed.add(cause.sha256)
        validity = f"; {cause.validity}" if cause.validity not in {"", "n/a"} else ""
        row = Row(
            cause.gap_id,
            Kind(cause.gap_id.split(":", 1)[0]),
            short(
                f"{cause.document} ({cause.modes}): {cause.cause} — pair writes `{cause.pair_writes}`, "
                f"crozier `{cause.crozier_writes}`{validity}; assessment {cause.assessment}",
                320,
            ),
            State.OPEN,
            comparisons_tsv,
        )
        modes = cause.measured_modes()
        seen = outcomes.get(cause.sha256, {})
        matched = modes <= set(seen) and all(seen[mode].outcome is Outcome.MATCH for mode in modes)
        if cause.classification is Classification.KNOWN_FERN_MATCHING_BUG:
            rows.append(classified_row(row, cause.classification, causes_tsv))
        elif matched:
            closed = Classification.CATALOGUED_DEPARTURE if cause.gap_id in cited else Classification.FIXED
            if cause.classification is not closed:
                raise LedgerError(
                    f"{causes_tsv}: {cause.gap_id} is classified `{cause.classification}`, but its document "
                    f"byte-matches the pair and "
                    + (f"departure {cited[cause.gap_id]}'s evidence" if cause.gap_id in cited else "no departure")
                    + f" names it; classify it `{closed}`"
                )
            rows.append(closed_row(row, cited, "the finished tree byte-matches the pair", comparisons_tsv))
        elif cause.classification is Classification.CATALOGUED_DEPARTURE and cause.gap_id in cited:
            # The document still differs, by another cause: the departure explains this one either way.
            rows.append(closed_row(row, cited, "crozier writes its own form on purpose", causes_tsv))
        else:
            rows.append(classified_row(row, cause.classification, causes_tsv))
    refusals: dict[Digest, list[str]] = {}
    refusal_classes: dict[Digest, Classification] = {}
    for note in read_records(base / "crozier-refusal-causes.tsv", RefusalNote):
        refusals.setdefault(note.sha256, []).append(f"{note.cause}; assessment {note.assessment}")
        if note.classification is not Classification.UNCLASSIFIED:
            earlier = refusal_classes.setdefault(note.sha256, note.classification)
            if earlier is not note.classification:
                raise LedgerError(
                    f"{(MEASUREMENTS / 'crozier-refusal-causes.tsv').as_posix()}: {note.sha256} is classified both "
                    f"`{earlier}` and `{note.classification}`; give the document one classification"
                )
    codes, _ = screen_causes(screen)
    for digest, modes in sorted(outcomes.items()):
        first = next(iter(modes.values()))
        name, kinds = first.document, {mode.outcome for mode in modes.values()}
        prefix = f"output:{digest[:12]}"
        if kinds == {Outcome.MATCH}:
            if digest in codes and digest not in attributed:
                kind = screen_kind(codes[digest])
                rows.append(
                    Row(
                        f"{kind.value}:{digest[:12]}",
                        kind,
                        f"{short(name, 80)}: the finished tree byte-matches the pair in {', '.join(sorted(modes))}",
                        State.FIXED,
                        comparisons_tsv,
                    )
                )
            continue
        seen: set[str] = set()
        for mode in sorted(modes.values(), key=lambda mode: mode.mode):
            match mode.outcome:
                case Outcome.CROZIER_REFUSES:
                    gap = f"{prefix}/crozier-refuses-{mode.refusal_class}"
                    why = "; ".join(refusals.get(digest, []))
                    subject = f"{name}: the pair generates it ({mode.mode}) but crozier refuses it: {mode.detail}" + (
                        f"; cause: {why}" if why else ""
                    )
                    row = Row(gap, Kind.OUTPUT, short(subject, 400), State.OPEN, comparisons_tsv)
                    if digest in refusal_classes:
                        row = classified_row(
                            row, refusal_classes[digest], (MEASUREMENTS / "crozier-refusal-causes.tsv").as_posix()
                        )
                case Outcome.FERN_REFUSES if both_refuse(mode):
                    continue
                case Outcome.FERN_REFUSES:
                    gap = f"{prefix}/pair-refuses-crozier-generates"
                    subject = (
                        f"{name}: Fern refuses it at the pair (fern generate exit {mode.fern_exit}: {mode.detail})"
                    )
                    row = residual(gap, Kind.OUTPUT, short(subject, 400), comparisons_tsv, PAIR_REFUSES, ruled=True)
                case Outcome.NOT_MEASURED:
                    gap = f"{prefix}/not-measured-sibling-file-missing"
                    subject = f"{name}: not measured at the pair: {mode.detail}"
                    row = residual(gap, Kind.OUTPUT, short(subject, 400), comparisons_tsv, NOT_MEASURED)
                case Outcome.DIFFERS if digest not in attributed:
                    gap = f"{prefix}/unattributed"
                    subject = f"{name}: differs from the pair ({mode.detail}); cause not yet attributed"
                    row = Row(gap, Kind.OUTPUT, short(subject, 400), State.OPEN, comparisons_tsv)
                case _:
                    continue
            if gap not in seen:
                seen.add(gap)
                rows.append(row)
    rows += golden_rows(root, cited)
    return rows, set(outcomes) | attributed


# The later measurements a golden rejection's cause can name, in the words it names them by.
MEASURED_AT = ("at closeout", "at the fix node")


def golden_rows(root: Path, cited: dict[str, str]) -> list[Row]:
    """The registered goldens' measured gaps: rejected worked calls, runtime failures, unmatched files."""
    base = root / MEASUREMENTS
    rows: list[Row] = []
    validation = (MEASUREMENTS / "golden-request-validation.tsv").as_posix()
    for gap in read_records(base / "golden-request-validation.tsv", RequestValidation):
        # A gap measured at closeout or by the fix node says so in its cause; the rest are the spike's.
        measured_at = next((when for when in MEASURED_AT if when in gap.cause), "at 99b13e932e")
        subject = (
            f"golden {gap.golden}: {gap.calls} documented call(s) the full schema rejected {measured_at} "
            f"({gap.keywords}, {gap.category}): {gap.cause}"
        )
        row = Row(gap.gap_id, Kind(gap.gap_id.split(":", 1)[0]), short(subject, 360), State.OPEN, validation)
        if gap.classification is Classification.KNOWN_FERN_MATCHING_BUG:
            rows.append(classified_row(row, gap.classification, validation))
        elif gap.finished_rejected == 0:
            rows.append(closed_row(row, cited, "the finished tree's calls pass full request validation", validation))
        else:
            rejected = "not-measured" if gap.finished_rejected is None else gap.finished_rejected
            what = f"; {rejected} call(s) still rejected over the finished tree"
            rows.append(
                classified_row(replace(row, subject=short(row.subject + what, 400)), gap.classification, validation)
            )
    runtime = (MEASUREMENTS / "golden-runtime-failures.tsv").as_posix()
    for failure in read_records(base / "golden-runtime-failures.tsv", RuntimeFailure):
        row = Row(
            failure.gap_id,
            Kind(failure.gap_id.split(":", 1)[0]),
            short(f"golden {failure.golden}: {failure.failure} at 99b13e932e", 300),
            State.OPEN,
            runtime,
        )
        if failure.passes:
            rows.append(closed_row(row, cited, f"the finished tree {failure.finished_tree}", runtime))
        else:
            rows.append(row)
    unmatched_tsv = (MEASUREMENTS / "registered-unmatched.tsv").as_posix()
    listed = registered_unmatched(root)
    goldens = set(re.findall(r"api: \"([^\"]+)\"", (root / E2E).read_text(encoding="utf-8")))
    for unmatched in read_records(base / "registered-unmatched.tsv", UnmatchedFile):
        row = Row(
            f"output:{unmatched.golden}/{unmatched.file}",
            Kind.OUTPUT,
            short(f"golden {unmatched.golden} file {unmatched.file}: {unmatched.cause}", 360),
            State.OPEN,
            unmatched_tsv,
        )
        if unmatched.golden not in goldens:
            raise LedgerError(
                f"{(MEASUREMENTS / 'registered-unmatched.tsv').as_posix()}: golden `{unmatched.golden}` is registered in no {E2E.as_posix()} "
                "entry, so nothing shows whether its file still differs"
            )
        if not (root / FIXTURES / unmatched.golden / "expected" / unmatched.file).is_file():
            raise LedgerError(
                f"{(MEASUREMENTS / 'registered-unmatched.tsv').as_posix()}: golden `{unmatched.golden}` has no file "
                f"`{unmatched.file}` under {(FIXTURES / unmatched.golden / 'expected').as_posix()}, so its absence from the "
                "unmatched list proves no byte-match"
            )
        if unmatched.file not in listed.get(unmatched.golden, set()):
            rows.append(
                replace(
                    row,
                    subject=short(row.subject + "; the golden now byte-matches it", 400),
                    state=State.FIXED,
                    evidence=E2E.as_posix(),
                )
            )
        else:
            rows.append(classified_row(row, unmatched.classification, unmatched_tsv))
    return rows


def registered_unmatched(root: Path) -> dict[str, set[str]]:
    """Each registered corpus's `unmatched` files, as the golden suite declares them."""
    text = (root / E2E).read_text(encoding="utf-8")
    listed: dict[str, set[str]] = {}
    for found in re.finditer(r"api: \"([^\"]+)\",(?:(?!api: ).)*?unmatched: &\[(.*?)\]", text, re.S):
        files = set(re.findall(r"\"([^\"]+)\"", found.group(2)))
        if files:
            listed[found.group(1)] = files
    return listed


def rescreen_rows(root: Path) -> Iterator[Row]:
    """Continuation candidates a since-retired crozier refusal had stopped, with their rescreen's outcome."""
    stopped: dict[Digest, Stopped] = {}
    pattern = re.compile(r"crozier refuses \(`(" + "|".join(map(re.escape, RETIRED_REFUSALS)) + r")`\)")
    for row in read_records(root / CONTINUATION / "census.tsv", ContinuationEntry):
        if not (found := pattern.search(row.screening)):
            continue
        aggregate = stopped.setdefault(row.sha256, Stopped(row.document))
        aggregate.keys.add(row.key)
        aggregate.classes.add(found.group(1))
        aggregate.outcomes[row.screening.strip('"').split(";", 1)[0].split(":", 1)[0].strip()] += 1
    for digest, aggregate in sorted(stopped.items()):
        stopped_by = f"stopped by crozier's retired `{'`, `'.join(sorted(aggregate.classes))}` refusal"
        rescreened = ", ".join(f"{count} {outcome}" for outcome, count in sorted(aggregate.outcomes.items()))
        subject = short(
            f"{aggregate.document} (keys {', '.join(sorted(aggregate.keys))}): {stopped_by}; rescreened over the "
            f"finished tree: {rescreened}",
            320,
        )
        open_rows = {"search-incomplete", "unsettled", "certified-screen-pending"} & set(aggregate.outcomes)
        yield Row(
            f"rescreen:{digest[:12]}",
            Kind.RESCREEN,
            subject,
            State.OPEN if open_rows else State.FIXED,
            (CONTINUATION / "census.tsv").as_posix(),
        )


def read_decisions(path: Path) -> tuple[list[Decision], list[str]]:
    """The decisions file's rows, and a failure for each row that is not a valid, first decision of its gap."""
    header = tsv_header(path)
    if header not in DECISION_HEADERS:
        raise LedgerError(f"{path}: header {header} must be {DECISION_COLUMNS}, optionally followed by `subject`")
    decisions: list[Decision] = []
    failures: list[str] = []
    seen: set[str] = set()
    for number, row in enumerate(read_tsv(path, DECISION_COLUMNS), start=2):
        where = f"{path}:{number}"
        if row["state"] not in set(State):
            failures.append(f"{where}: state `{row['state']}` is not one of {[s.value for s in State]}")
            continue
        state = State(row["state"])
        try:
            gap_id_of(row["gap_id"])
        except ValueError:
            failures.append(f"{where}: gap_id `{row['gap_id']}` is not `<kind>:<name>`")
            continue
        if row["gap_id"] in seen:
            failures.append(f"{where}: {row['gap_id']} is decided twice; keep one row")
            continue
        seen.add(row["gap_id"])
        if bool(row["ruling"]) != (state in RESIDUAL):
            failures.append(f"{where}: a ruling is given exactly for a residual-* state")
            continue
        decisions.append(Decision(row["gap_id"], state, row["evidence"], row["ruling"], row.get("subject", "")))
    return decisions, failures


def apply_decisions(rows: list[Row], decisions: Iterable[Decision]) -> tuple[list[Row], list[str]]:
    """Each decision overrides its derived row, or adds one."""
    by_id = {row.gap_id: row for row in rows}
    failures = []
    for decision in decisions:
        derived = by_id.get(decision.gap_id)
        if derived is None:
            if not decision.subject:
                failures.append(f"{decision.gap_id}: no committed record derives it, so its decision states a subject")
                continue
            by_id[decision.gap_id] = Row(
                decision.gap_id,
                Kind(decision.gap_id.split(":", 1)[0]),
                decision.subject,
                decision.state,
                decision.evidence,
                decision.ruling,
            )
            continue
        if decision.subject and decision.subject != derived.subject:
            failures.append(
                f"{decision.gap_id}: stated subject disagrees with the committed record's "
                f"({derived.subject!r}); drop it from the decisions file"
            )
        by_id[decision.gap_id] = replace(
            derived, state=decision.state, evidence=decision.evidence or derived.evidence, ruling=decision.ruling
        )
    return list(by_id.values()), failures


def anchors(path: Path, gate: ModuleType) -> set[str]:
    text = path.read_text(encoding="utf-8")
    return set(gate.heading_anchors(text)) | set(re.findall(r"<a (?:id|name)=\"([^\"]+)\"", text))


def departure_ids(root: Path) -> set[str]:
    return set(re.findall(r"^- id: (\S+)$", (root / DEPARTURES).read_text(encoding="utf-8"), re.MULTILINE))


def evidence_failures(root: Path, rows: Iterable[Row], gate: ModuleType) -> list[str]:
    known_departures = departure_ids(root)
    seen: dict[str, set[str]] = {}
    failures = []
    for row in rows:
        evidence = row.evidence
        if row.state is State.DEPARTURE and evidence not in known_departures:
            failures.append(
                f"{row.gap_id}: a departure row's evidence `{evidence}` is no id of {DEPARTURES.as_posix()}"
            )
            continue
        if re.fullmatch(r"https://github\.com/nickderobertis/crozier/(issues|pull)/\d+", evidence):
            continue
        if evidence in known_departures:
            continue
        path, _, anchor = evidence.partition("#")
        target = root / path
        if not path or not target.exists():
            failures.append(f"{row.gap_id}: evidence `{evidence}` names no file on this tree")
            continue
        if anchor:
            known = seen.setdefault(path, anchors(target, gate) if target.suffix == ".md" else set())
            if anchor not in known:
                failures.append(f"{row.gap_id}: evidence `{evidence}` names no heading or anchor of {path}")
    return failures


def registered(root: Path, rows: list[Row], path: Path) -> tuple[list[Row], list[str]]:
    """Credit each key a closeout registration witnesses (manager ruling a18) with its corpus row.

    A hand-written-only feature or a search-incomplete combination becomes `witness`;
    a combination coverage-proof left `class:open` keeps its attribution and names
    its real witness, as does a key whose region row the witness's
    reach already moved to `golden`. The region row's own category follows the
    document's reach measurement, which this record does not wait for.
    """
    corpus = (root / CORPUS).read_text(encoding="utf-8")
    by_key: dict[str, Registration] = {}
    failures: list[str] = []
    for record in read_records(path, Registration):
        if f"| {record.corpus_row} | `{record.fixture}` |" not in corpus:
            failures.append(
                f"{REGISTRATIONS}: {record.key} names corpus row {record.corpus_row} "
                f"`{record.fixture}`, which {CORPUS} does not register"
            )
        if record.key in by_key:
            failures.append(f"{REGISTRATIONS}: {record.key} is registered twice; keep one row")
            continue
        by_key[record.key] = record
    credited: list[Row] = []
    for row in rows:
        record = by_key.pop(row.gap_id.partition(":")[2], None)
        if record is None:
            credited.append(row)
            continue
        witness = f"corpus row {record.corpus_row} `{record.fixture}` ({record.licence})"
        if row.kind is Kind.COMBINATION and row.ruling.startswith(OPEN_PROOF_ATTRIBUTIONS):
            credited.append(replace(row, subject=f"{row.subject}; its registered witness is {witness}"))
        elif row.state in RESIDUAL:
            credited.append(
                replace(
                    row,
                    subject=f"{UNWITNESSED.split(row.subject, 1)[0]}: registered at closeout: {witness} byte-matches it at "
                    "the certified pair; its region row moves to `golden` only where its reach measurement qualifies it "
                    "(docs/byte-match-ledger-measurements/README.md)",
                    state=State.WITNESS,
                    evidence=REGISTRATIONS.as_posix(),
                    ruling="",
                )
            )
        else:
            # Its region row already reads `golden` on the registered document's reach.
            credited.append(replace(row, subject=f"{row.subject}; its registered witness is {witness}"))
    failures += [f"{REGISTRATIONS}: {key} names no ledger row" for key in sorted(by_key)]
    return credited, failures


def qualification(record: Unconfirmed) -> str:
    """What an unconfirmed or partial row's count rests on, in the words its subject states it."""
    if record.extent is Extent.UNCONFIRMED:
        return f"unconfirmed at the finished tree ({record.why}): its count is the one measured at {record.measured_at}"
    return (
        f"partial at the finished tree ({record.why}): its count is the finished tree's, over the calls that "
        f"reached a verdict; its last whole measurement was at {record.measured_at}"
    )


def qualified(root: Path, rows: list[Row], path: Path) -> tuple[list[Row], list[str]]:
    """State on each request-validation row `path` lists that the finished tree left it unconfirmed or partial,
    naming the commit its recorded count was measured at; its evidence becomes the README's unconfirmed table.
    Its state and ruling stand: the record keeps the earlier count (manager rulings a8, a9)."""
    measured = {
        gap.gap_id for gap in read_records(root / MEASUREMENTS / "golden-request-validation.tsv", RequestValidation)
    }
    listed: dict[str, Unconfirmed] = {}
    failures = []
    for record in read_records(path, Unconfirmed):
        if record.gap_id in listed:
            failures.append(f"{UNCONFIRMED.as_posix()}: {record.gap_id} is listed twice; keep one row")
        elif record.gap_id not in measured:
            failures.append(
                f"{UNCONFIRMED.as_posix()}: {record.gap_id} names no row of "
                f"{(MEASUREMENTS / 'golden-request-validation.tsv').as_posix()}"
            )
        else:
            listed[record.gap_id] = record
    out = []
    for row in rows:
        record = listed.get(row.gap_id)
        if record is None:
            out.append(row)
            continue
        if row.state is State.DEPARTURE:
            failures.append(
                f"{UNCONFIRMED.as_posix()}: {row.gap_id} is a departure, whose evidence must stay its catalogue id; "
                "a departure rests on a measurement the finished tree confirmed"
            )
            out.append(row)
            continue
        out.append(
            replace(
                row,
                subject=short(f"{row.subject}; {qualification(record)}", 700),
                evidence=UNCONFIRMED_EVIDENCE,
            )
        )
    return out, failures


def ledger(root: Path, sources: Sources | None = None) -> tuple[list[Row], list[str]]:
    sources = sources or Sources.at(root)
    gate = load("handwritten-fixtures.py")
    coverage = load("restate-coverage.py")
    region = gate.region_rows(root)
    measured, reached = measured_rows(root, sources.certified_screen, sources.comparisons)
    measured, unconfirmed_failures = qualified(root, measured, sources.unconfirmed)
    derived = [
        *inventory_rows(root),
        *measured,
        *certified_screen_rows(sources.certified_screen, reached),
        *combination_rows(root, coverage, sources.cooccurrence, sources.settlement.parent / "README.md"),
        *settlement_rows(root, sources.settlement, sources.comparisons),
        *feature_rows(root, gate),
        *continuation_rows(root, region, sources.verdicts),
        *rescreen_rows(root),
    ]
    duplicates = [gap_id for gap_id, count in Counter(row.gap_id for row in derived).items() if count > 1]
    failures = [f"{gap_id}: derived twice; give each record's row its own name" for gap_id in duplicates]
    failures += unconfirmed_failures
    derived = ruled_refusal_open(root, derived, sources.settlement, sources.comparisons)
    derived, registration_failures = registered(root, derived, sources.registrations)
    failures += registration_failures
    decided, invalid_decisions = read_decisions(sources.decisions)
    rows, decision_failures = apply_decisions(derived, decided)
    decision_failures = invalid_decisions + decision_failures
    order = list(Kind)
    rows.sort(key=lambda row: (order.index(row.kind), row.gap_id))
    still_open = [
        f"{row.gap_id}: still `open`; settle it in its record or the decisions file"
        for row in rows
        if row.state is State.OPEN
    ]
    unruled = [
        f"{row.gap_id}: a residual row names no ruling" for row in rows if row.state in RESIDUAL and not row.ruling
    ]
    unruled += [
        f"{row.gap_id}: a residual row's ruling must open with one of {list(RESIDUAL_ATTRIBUTIONS)} (a user "
        f"ruling or a new-spec search), not `{short(row.ruling, 60)}`"
        for row in rows
        if row.state in RESIDUAL and row.ruling and not row.ruling.startswith(RESIDUAL_ATTRIBUTIONS)
    ]
    return rows, failures + decision_failures + still_open + unruled + evidence_failures(root, rows, gate)


def drift(derived: str, committed: Path) -> list[str]:
    """The first line where the committed ledger parts from the derived one, as a failure."""
    try:
        text = committed.read_text(encoding="utf-8")
    except OSError as error:
        return [f"{committed}: cannot be read ({error})"]
    if text == derived:
        return []
    mine, theirs = derived.splitlines(), text.splitlines()
    for number, (want, have) in enumerate(zip(mine, theirs, strict=False), start=1):
        if want != have:
            return [
                f"{committed}:{number}: `{have.split(chr(9), 1)[0]}` is not what the records derive "
                f"(`{want.split(chr(9), 1)[0]}`); regenerate it: python3 tools/surface-census/byte-match-ledger.py > "
                f"{LEDGER.as_posix()}"
            ]
    return [f"{committed}: {len(theirs)} lines where the records derive {len(mine)}; regenerate it"]


def render(rows: Iterable[Row]) -> str:
    out = io.StringIO()
    writer = csv.writer(out, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, escapechar="\\")
    writer.writerow(COLUMNS)
    writer.writerows(row.cells() for row in rows)
    return out.getvalue()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--root", type=Path, default=HERE.parents[1], help="the crozier checkout (default: this one)")
    parser.add_argument("--decisions", type=Path, help=f"the decisions file (default: <root>/{DECISIONS})")
    parser.add_argument(
        "--registrations", type=Path, help=f"the closeout registrations (default: <root>/{REGISTRATIONS})"
    )
    parser.add_argument(
        "--settlement", type=Path, help=f"the population screen's settlement (default: <root>/{POPULATION_SETTLEMENT})"
    )
    parser.add_argument(
        "--continuation-verdicts",
        type=Path,
        help=f"the fixture-only continuation's verdicts (default: <root>/{CONTINUATION / 'verdicts.tsv'})",
    )
    parser.add_argument(
        "--comparisons",
        type=Path,
        help=f"the certified-pair comparisons (default: <root>/{(MEASUREMENTS / 'comparisons.tsv').as_posix()})",
    )
    parser.add_argument(
        "--certified-screen", type=Path, help=f"the certified screen's record (default: <root>/{CERTIFIED_SCREEN})"
    )
    parser.add_argument(
        "--cooccurrence",
        type=Path,
        help=f"the combinations' co-occurrence audit (default: <root>/{(SURFACE / 'combination-cooccurrence.tsv').as_posix()})",
    )
    parser.add_argument(
        "--unconfirmed",
        type=Path,
        help=f"the request-validation rows the finished tree left unconfirmed (default: <root>/{UNCONFIRMED.as_posix()})",
    )
    parser.add_argument("--check", action="store_true", help="compare with the committed ledger instead of printing")
    parser.add_argument(
        "--ledger", type=Path, help=f"with --check, the ledger to compare (default: <root>/{LEDGER.as_posix()})"
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        sources = Sources.at(
            root,
            decisions=args.decisions,
            registrations=args.registrations,
            settlement=args.settlement,
            verdicts=args.continuation_verdicts,
            comparisons=args.comparisons,
            certified_screen=args.certified_screen,
            cooccurrence=args.cooccurrence,
            unconfirmed=args.unconfirmed,
        )
        rows, failures = ledger(root, sources)
    except (LedgerError, OSError, KeyError, ValueError) as error:
        print(f"byte-match-ledger: {error}", file=sys.stderr)
        return 1
    if args.check:
        failures = drift(render(rows), args.ledger or root / LEDGER) + failures
    else:
        sys.stdout.write(render(rows))
    for failure in failures:
        print(f"byte-match-ledger: {failure}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
