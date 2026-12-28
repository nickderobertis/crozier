#!/usr/bin/env python3
"""Write the combination population search's README from the evidence it rests on.

Every count the record states is read here, not written by hand: the screen table
through `population_screen.read_screen`, the manifest, the acquisition plan and its
ledger, and the guarded lanes' own request logs. Re-run it after the table, the
manifest or an acquisition moves; `--check` exits 1 when the committed README is
not what the evidence gives.

Exit status: 0 when it wrote the README (or `--check` found it current); 1 when an
input is missing or malformed, or `--check` found it stale; 2 on a usage error.
"""

from __future__ import annotations

import argparse
import datetime
import fractions
import gzip
import importlib.util
import json
import math
import re
import sys
import tempfile
from collections import Counter, defaultdict
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from types import MappingProxyType, ModuleType
from typing import Any, NamedTuple

REPO = Path(__file__).resolve().parents[2]


def _load(name: str, path: Path) -> ModuleType:
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"witness-populations-record: cannot load {path}; restore it from git")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


SCREEN = _load("witness_populations_record_screen", Path(__file__).with_name("population_screen.py"))
RECORD = SCREEN.RECORD
SERVED_ONLY = Path("docs") / "openapi-surface" / "witness-search-apis.guru" / "unread-responses.jsonl"
BUILD = _load("witness_populations_record_build", Path(__file__).with_name("witness-populations-build.py"))
GITHUB = BUILD.github()
GUARD = _load("rate_limit_guard", Path(__file__).with_name("rate_limit_guard.py"))
REACH = BUILD.REACH
# The settlement's one reader: its columns, its outcomes and their agreement with `comparisons.tsv`.
LEDGER = _load("byte_match_ledger", REPO / "tools" / "surface-census" / "byte-match-ledger.py")
ARCHIVE = f"`{BUILD.ARCHIVE_REPOSITORY}` at `{BUILD.ARCHIVE_REVISION}`"


def instant(value: Any) -> bool:
    try:
        return isinstance(value, str) and datetime.datetime.fromisoformat(value).tzinfo is not None
    except ValueError:
        return False


FIELD_CHECKS: dict[str, Callable[[Any], bool]] = {
    "at": instant,
    "duration_s": lambda value: (
        isinstance(value, int | float) and not isinstance(value, bool) and math.isfinite(value) and value >= 0
    ),
    "population": lambda value: value in SCREEN.POPULATIONS,
    "document": lambda value: isinstance(value, str) and bool(value),
    "how": lambda value: isinstance(value, str) and SCREEN.acquisition_outcome(value),
    # An HTTP status, or the raw lane's `IncompleteRead` for a transfer cut short.
    "status": lambda value: (type(value) is int and 0 <= value <= 599) or value == "IncompleteRead",
    "url": lambda value: isinstance(value, str) and value.startswith(("https://", "http://")),
    "host": lambda value: value in ("github", "sourcegraph"),
    "source": lambda value: value in BUILD.QUERY_SOURCES,
    "outcome": lambda value: value in BUILD.query_outcomes(),
    "started_at": instant,
    "key": lambda value: value in SCREEN.KEYS,
    "result_count": lambda value: type(value) is int and value >= 0,
    "cause": lambda value: isinstance(value, str) and bool(value),
    "bucket": lambda value: isinstance(value, str) and bool(value),
    "sha256": lambda value: isinstance(value, str) and bool(SCREEN.SHA.fullmatch(value)),
}


OPTIONAL_FIELDS = ("started_at", "cause", "bucket", "result_count")


def allowance_failure(row: dict[str, Any]) -> bool:
    """A guard call reporting an allowance must report a whole remaining and a positive limit."""
    if "remaining" not in row and "limit" not in row:
        return False
    remaining, limit = row.get("remaining"), row.get("limit")
    return not (type(remaining) is int and type(limit) is int and 0 <= remaining <= limit and limit > 0)


def records(path: Path, fields: tuple[str, ...], lines: list[str]) -> list[dict[str, Any]]:
    """Each line of an evidence log as the object it records, refusing one whose `fields` do not hold."""
    out = []
    for number, line in enumerate((line for line in lines if line.strip()), 1):
        try:
            row = json.loads(line)
        except ValueError as error:
            raise ValueError(f"{path}:{number} is no JSON ({error})") from error
        if (
            not isinstance(row, dict)
            or any(field not in row or not FIELD_CHECKS[field](row[field]) for field in fields)
            or any(field in row and not FIELD_CHECKS[field](row[field]) for field in OPTIONAL_FIELDS)
            or allowance_failure(row)
        ):
            raise ValueError(f"{path}:{number} is no record carrying {', '.join(fields)}")
        out.append(row)
    return out


def jsonl(path: Path, fields: tuple[str, ...], *, required: bool = True) -> list[dict[str, Any]]:
    """An evidence log's records; a missing log is refused unless it is one written only when something happened."""
    if not path.is_file():
        if required:
            raise ValueError(f"{path} is missing")
        return []
    return records(path, fields, path.read_text(encoding="utf-8").splitlines())


def queries_log(search: Path) -> list[dict[str, Any]]:
    """The search's recorded answers: live as `queries.jsonl`, or committed packed as `queries.jsonl.gz`."""
    live, packed = search / "queries.jsonl", search / "queries.jsonl.gz"
    if live.is_file():
        return jsonl(live, ("source", "key", "outcome"))
    if not packed.is_file():
        raise ValueError(f"{live} (or {packed.name}) is missing")
    with gzip.open(packed, "rt", encoding="utf-8") as handle:
        return records(packed, ("source", "key", "outcome"), handle.read().splitlines())


def table(header: list[str], rows: list[list[Any]], right: int = 0) -> str:
    """A Markdown table, its last `right` columns right-aligned."""
    align = ["---"] * (len(header) - right) + ["---:"] * right
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(align) + "|"]
    lines += ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]
    return "\n".join(lines) + "\n"


class Attempt(NamedTuple):
    """One acquisition-ledger line: the planned document and how its bytes were had."""

    population: str
    document: SCREEN.DocumentId
    how: str


class RawCall(NamedTuple):
    at: str
    status: str


class Wait(NamedTuple):
    """One pause a lane took: when, why, for how long, and when it began."""

    at: str
    started_at: str
    cause: str
    duration_s: float


class GuardCall(NamedTuple):
    """One request the guard admitted, with the allowance its answer reported (None where it reports none)."""

    at: str
    host: str
    status: str
    bucket: str
    remaining: int | None
    limit: int | None


class Query(NamedTuple):
    source: str
    key: SCREEN.Key
    outcome: str
    result_count: int | None


def attempts_of(rows: list[dict[str, Any]]) -> list[Attempt]:
    return [Attempt(row["population"], row["document"], row["how"]) for row in rows]


def raw_calls_of(rows: list[dict[str, Any]]) -> list[RawCall]:
    return [RawCall(row["at"], str(row["status"])) for row in rows]


def waits_of(rows: list[dict[str, Any]]) -> list[Wait]:
    return [
        Wait(row["at"], row.get("started_at", row["at"]), row.get("cause", "-"), float(row["duration_s"]))
        for row in rows
    ]


def guard_calls_of(rows: list[dict[str, Any]]) -> list[GuardCall]:
    return [
        GuardCall(
            row["at"],
            row["host"],
            str(row["status"]),
            row.get("bucket", "-"),
            row.get("remaining"),
            row.get("limit"),
        )
        for row in rows
    ]


def queries_of(rows: list[dict[str, Any]]) -> list[Query]:
    return [
        Query(
            row["source"],
            str(row.get("key", "")),
            row["outcome"],
            row["result_count"] if type(row.get("result_count")) is int else None,
        )
        for row in rows
    ]


def plan_rows(record: Path) -> list[SCREEN.Identity]:
    """The acquisition plans: the ledgers', the live search's, and the earlier named censuses' once planned."""
    census = record / "census-identities.tsv"
    return (
        SCREEN.read_identities(record / "identities.tsv.gz")
        + SCREEN.read_identities(record / "search-identities.tsv")
        + (SCREEN.read_identities(census) if census.is_file() else [])
    )


def never_asked(root: Path, asked: dict[str, dict[str, str]], listed: set[tuple[str, str]]) -> dict[str, Counter[str]]:
    """Per key and population, the ledger documents never asked that only the plan's field-name ranking ties to it."""
    out: dict[str, Counter[str]] = defaultdict(Counter)
    for document in BUILD.ledger_documents(BUILD.Tree(root)):
        named = (document.identity.population, document.identity.document)
        if document.identity.document in asked.get(named[0], {}) or named in listed:
            continue
        for key in document.keys:
            out[key][named[0]] += 1
    return out


def aggregation_only(entries: list[SCREEN.Entry], root: Path = REPO) -> list[list[str]]:
    """Every registered row whose only recorded grant is an aggregation's: number, name, spec, aggregator."""
    corpus = SCREEN.corpus_rows(root)
    found = []
    with tempfile.TemporaryDirectory(prefix="witness-populations-record-") as scratch:
        for entry in entries:
            if entry.population != "registered":
                continue
            data = SCREEN.registered_bytes(entry.document, root)
            if data is None:
                continue
            try:
                document = SCREEN.parse(data, Path(scratch))
            except Exception:  # an unparseable source grants nothing it can be read for
                continue
            verdict = SCREEN.licence_verdict(document, entry, True, lambda *_args: None)
            if verdict.startswith("inadmissible:") and "aggregation" in verdict:
                row = corpus[entry.document]
                named = SCREEN.aggregator(row.source) or "the aggregation its recorded grant names"
                found.append([row.number, f"`{row.name}`", row.source, named])
    return sorted(found, key=lambda cells: int(cells[0]))


def stamp(value: str) -> str:
    """An evidence instant as the README states it: in UTC, to the minute."""
    return datetime.datetime.fromisoformat(value).astimezone(datetime.UTC).strftime("%Y-%m-%d %H:%M UTC")


def settlement(path: Path, root: Path, pending: dict[str, set[str]]) -> Counter[str]:
    """Each closeout outcome's document count in `settlement.tsv`; empty where the record has none.

    The rows are read through the gap ledger's reader, which refuses a malformed
    record, a key no combination selects or an outcome its comparisons do not
    give. They must settle exactly the screen's `certified-screen-pending`
    documents, each for exactly the keys the screen holds it pending for.
    """
    if not path.is_file():
        return Counter()
    try:
        comparisons = LEDGER.read_comparisons(root / LEDGER.MEASUREMENTS / "comparisons.tsv")
        settled = LEDGER.read_settlement(path, comparisons, set(LEDGER.combination_reasons(root)))
    except LEDGER.LedgerError as error:
        raise ValueError(str(error)) from error
    documents = {row.sha256 for row in settled}
    if documents != set(pending):
        raise ValueError(
            f"{path}: settles {len(documents - set(pending))} document(s) the screen does not hold pending and "
            f"leaves {len(set(pending) - documents)} pending document(s) unsettled"
        )
    for row in settled:
        if set(row.keys) != pending[row.sha256]:
            raise ValueError(
                f"{path}: {row.sha256} is settled for {', '.join(row.keys)}, where the screen holds it pending for "
                f"{', '.join(sorted(pending[row.sha256]))}"
            )
    return Counter(row.outcome.value for row in settled)


# An `unfetchable:` reason no later fetch can answer: the pinned commit is gone (HTTP 404, 410 or 451), or the exact
# bytes are no OpenAPI document any parser reads. Any other reason (no answer, a server error, never asked) is a fetch
# still owed.
PERMANENT_UNFETCHABLE = re.compile(r"\bHTTP (?:404|410|451)\b|do not parse")
# The share of a key's candidates permanent unfetchable rows may hold before its verdict could plausibly turn on them
# (manager ruling a17 of the spec-pool search): above it the key stays `search-incomplete`.
UNFETCHABLE_SHARE = 0.05


class KeyVerdict(NamedTuple):
    verdict: str  # `exhausted`, `witness` or `search-incomplete`
    why: str


def key_verdicts(
    rows: list[SCREEN.ScreenRow],
    outcomes: dict[str, str],
    never: dict[str, Counter[str]],
    registered: Mapping[str, Witness] = MappingProxyType({}),
) -> dict[str, KeyVerdict]:
    """Each key's verdict (manager ruling a17 of the spec-pool search).

    `exhausted` where every candidate row is settled: rejected, or a certified-screen-pending document whose
    settlement is `both-refuse` — or `unfetchable` for a reason no fetch can answer, and those are at most
    `UNFETCHABLE_SHARE` of the key's rows. `witness` where every candidate row is settled that way or byte-matches
    the pair, and `registered` credits the key to one that does. A pending document still unsettled, one that
    byte-matches while no byte-matching candidate is registered for the key, one that differs (its fix is owed
    first, ruling a9), a fetch still owed, or a ledger document never asked keeps the key `search-incomplete`, and
    `why` names the first that does, and beside a document that differs, each later one too.
    """
    verdicts: dict[str, KeyVerdict] = {}
    by_key: dict[str, list[SCREEN.ScreenRow]] = defaultdict(list)
    for row in rows:
        by_key[row.key].append(row)
    for key in sorted(SCREEN.KEYS):
        mine = by_key.get(key, [])
        pending = Counter(outcomes.get(row.sha256, "unsettled") for row in mine if row.status == SCREEN.PENDING)
        unfetchable = [row for row in mine if row.status.startswith("unfetchable:")]
        owed = [row for row in unfetchable if not PERMANENT_UNFETCHABLE.search(row.status)]
        unasked = sum(never.get(key, Counter()).values())
        unread = []
        if owed:
            unread.append(f"{len(owed)} candidates owe a fetch that could still answer")
        if unasked:
            unread.append(f"{unasked} ledger documents tied to it by field name were never asked")
        if mine and len(unfetchable) > UNFETCHABLE_SHARE * len(mine):
            unread.append(
                f"{len(unfetchable)} of its {len(mine)} candidates are permanently unfetchable, more than "
                f"{UNFETCHABLE_SHARE:.0%}"
            )
        witness = registered.get(key)
        witnessed = witness is not None and any(
            row.sha256 == witness.sha256 and outcomes.get(row.sha256) == "byte-matched" for row in mine
        )
        if pending["unsettled"]:
            why = f"{pending['unsettled']} certified-screen-pending documents are unsettled"
        elif pending["byte-matched"] and not witnessed:
            why = f"{pending['byte-matched']} certified-screen-pending documents byte-match: a witness, not a search"
        elif pending["differing"]:
            # Whatever else keeps the key open is named too: the ledger rules a key by its differing documents alone.
            differs = (
                f"{pending['differing']} certified-screen-pending documents differ from the pair (manager ruling a9)"
            )
            why = "; ".join([differs, *unread])
        elif unread:
            why = unread[0]
        elif witness is not None and witnessed:
            settled = len(mine) - len(unfetchable)
            verdicts[key] = KeyVerdict(
                "witness",
                f"corpus row {witness.corpus_row} `{witness.fixture}` declares the whole combination and byte-matches "
                f"the pair in both enum modes; every candidate is settled ({settled} rows), and {len(unfetchable)} are "
                "permanently unfetchable",
            )
            continue
        else:
            settled = len(mine) - len(unfetchable)
            verdicts[key] = KeyVerdict(
                "exhausted",
                f"every candidate is settled ({settled} rows; {pending['both-refuse']} pending documents both refuse), "
                f"and {len(unfetchable)} are permanently unfetchable",
            )
            continue
        verdicts[key] = KeyVerdict("search-incomplete", why)
    return verdicts


class Witness(NamedTuple):
    """The registered corpus row `registrations.tsv` credits a key to."""

    corpus_row: str
    fixture: str
    sha256: str


@dataclass(frozen=True)
class Registration:
    """A row of `registrations.tsv`: its key and the witness it credits."""

    key: str
    corpus_row: str
    fixture: str
    source_sha256: str = field(metadata={"parse": LEDGER.digest})


def registered_witnesses(root: Path) -> dict[str, Witness]:
    """Each key's registered witness, off the closeout registrations the gap ledger credits too."""
    witnesses: dict[str, Witness] = {}
    try:
        rows = LEDGER.read_records(root / LEDGER.REGISTRATIONS, Registration)
    except LEDGER.LedgerError as error:
        raise ValueError(str(error)) from error
    for row in rows:
        if row.key in witnesses:
            raise ValueError(f"{root / LEDGER.REGISTRATIONS}: {row.key} is registered twice; keep one row")
        witnesses[row.key] = Witness(row.corpus_row, row.fixture, row.source_sha256)
    return witnesses


def settled_outcomes(path: Path, root: Path) -> dict[str, str]:
    """Each settled document's outcome in `settlement.tsv`, by SHA-256; empty where the record has none."""
    if not path.is_file():
        return {}
    comparisons = LEDGER.read_comparisons(root / LEDGER.MEASUREMENTS / "comparisons.tsv")
    return {
        row.sha256: row.outcome.value
        for row in LEDGER.read_settlement(path, comparisons, set(LEDGER.combination_reasons(root)))
    }


class Continuation(NamedTuple):
    """The evidence of the second pass: what it verified, what it searched for, and the candidates it added."""

    verifications: list[REACH.Verification]
    answers: list[BUILD.ShapeAnswer]
    entries: list[SCREEN.Entry]
    raw_calls: list[RawCall]
    core: list[GuardCall]
    code: list[GuardCall]


def read_continuation(record: Path, rows: list[SCREEN.ScreenRow]) -> Continuation | None:
    """The second pass's evidence, or None before one ran; refused where the tables disagree with it."""
    ledger = record / "reachability" / REACH.VERIFICATIONS
    if not ledger.is_file():
        return None
    verifications = REACH.read_verifications(ledger)
    removed = record / "removed.tsv"
    if not removed.is_file() or removed.read_text(encoding="utf-8") != BUILD.removed_table(verifications):
        raise ValueError(
            f"{removed}: is not what {ledger} verifies; re-run `witness-populations-build.py continuation`"
        )
    settled = {(key, row.population, row.document, row.source) for row in verifications for key in row.keys}
    left = [
        row
        for row in rows
        if row.status.startswith("unfetchable:") and (row.key, row.population, row.document, row.source) in settled
    ]
    if left:
        raise ValueError(
            f"{record / 'screen.tsv'}: still lists {left[0].document} for {left[0].key}, which {ledger} settles; "
            "re-run `population_screen.py screen --onto`"
        )
    return Continuation(
        verifications,
        BUILD.shape_answers(record / "shape-search"),
        SCREEN.read_manifest(record / "continuation.tsv"),
        [
            call
            for lane in ("reachability", "shape-acquisition")
            for call in raw_calls_of(jsonl(record / lane / "raw-github-calls.jsonl", ("at", "status", "url")))
        ],
        guard_calls_of(jsonl(record / "reachability" / "rate-limit-calls.jsonl", ("at", "host", "status"))),
        [
            call
            for call in guard_calls_of(
                jsonl(record / "shape-search" / "rate-limit-calls.jsonl", ("at", "host", "status"))
            )
            if call.host == "github"
        ],
    )


def lowest_allowance(calls: list[GuardCall]) -> str:
    left = [(call.remaining, call.limit) for call in calls if call.remaining is not None and call.limit]
    if not left:
        return "none reported"
    remaining, limit = min(left, key=lambda pair: pair[0] / pair[1])
    return f"{remaining} of {limit} ({100 * remaining // limit}%)"


def hit_documents(answer: BUILD.ShapeAnswer) -> set[str]:
    return {
        f"{name}/{hit.path}" for hit in answer.hits if (name := BUILD.github_repository(hit.repository)) is not None
    }


def continuation_section(
    found: Continuation, rows: list[SCREEN.ScreenRow], verdicts: dict[str, KeyVerdict], outcomes: dict[str, str]
) -> str:
    """The second pass, per key: what was verified and removed, what the search asked, and what is left to settle."""
    reach = REACH.Reach
    results: dict[str, Counter[REACH.Reach]] = defaultdict(Counter)
    for row in found.verifications:
        for key in row.keys:
            results[key][row.result] += 1
    recovered = {(row.document, row.read_at) for row in found.verifications if row.result is reach.RECOVERED}
    shaped = {
        entry.document for entry in found.entries if entry.document not in {document for document, _at in recovered}
    }
    listing: dict[str, set[str]] = defaultdict(set)
    inventory: dict[str, list[SCREEN.ScreenRow]] = defaultdict(list)
    for row in rows:
        inventory[row.key].append(row)
        listing[row.key].add(row.document)
    out = ["## Unreachable candidates and the shape search\n"]
    out.append(
        "The keys in this section stayed undecided because most of their candidates answered HTTP 404 at the recorded "
        "commit. Each such candidate was asked for again, live, by `witness-populations-reachability.py`: the "
        "repository API for its repository; where that exists, the document at its recorded commit once more and at "
        "its default branch's head. **Repository not found** is a 404 from that API; **document gone** is a repository "
        "that exists where neither commit holds the document. Both are out of the inventory, one line per key and "
        "candidate with every answer in [removed.tsv](removed.tsv). **Recovered** is a document the default branch "
        "still holds: it stays, pinned to the commit it was read at. Every answer is in "
        "[reachability/verifications.jsonl](reachability/verifications.jsonl). A key outside this section that lists "
        "the same document keeps its own row as it was.\n"
    )
    header = [
        "key",
        "verdict",
        "verified",
        "removed",
        "repository not found",
        "document gone",
        "recovered",
        "new from the search",
        "inventory now",
        "settled",
        "unfetchable",
        "unprocessed",
    ]
    body = []
    for key in sorted(BUILD.SHAPES):
        mine = inventory[key]
        unfetchable = [row for row in mine if row.status.startswith("unfetchable:")]
        unprocessed = [row for row in unfetchable if not PERMANENT_UNFETCHABLE.search(row.status)] + [
            row for row in mine if row.status == SCREEN.PENDING and outcomes.get(row.sha256, "unsettled") == "unsettled"
        ]
        gone, missing = results[key][reach.REPOSITORY_NOT_FOUND], results[key][reach.DOCUMENT_GONE]
        body.append(
            [
                f"`{key}`",
                f"`{verdicts[key].verdict}`",
                results[key].total(),
                gone + missing,
                gone,
                missing,
                results[key][reach.RECOVERED],
                len(listing[key] & shaped),
                len(mine),
                len(mine) - len(unfetchable) - sum(1 for row in unprocessed if row.status == SCREEN.PENDING),
                len(unfetchable),
                len(unprocessed),
            ]
        )
    out.append(table(header, body, right=len(header) - 2))
    out.append(
        "\nThe search for new candidates asked for each key's own trigger spelling "
        "(`SHAPES` in `witness-populations-build.py`): regular expressions on Sourcegraph, which match the pointer "
        "itself, and phrases on GitHub code search, which matches words. Every page GitHub serves was read for a "
        "query it counts at 1,000 results or fewer; a larger one is `partitioned`: recorded, not paged. Documents a "
        "population already names were screened before and are not new, and this repository's own files are authored "
        "probes or copies of registered sources, no candidates; every other hit was fetched at the search's "
        "commit and screened for these keys only ([shape-identities.tsv](shape-identities.tsv), "
        "[continuation.tsv](continuation.tsv)). *New documents* counts a query's hits no population named; "
        "*candidates added* those whose bytes declare the key.\n"
    )
    asked: dict[tuple[str, str, str], list[BUILD.ShapeAnswer]] = defaultdict(list)
    for answer in found.answers:
        asked[(answer.key, answer.source, answer.query)].append(answer)
    lines = []
    for (key, source, query), answers in sorted(asked.items()):
        documents = set().union(*map(hit_documents, answers))
        partial = source == "sourcegraph" and not any(answer.whole() for answer in answers)
        outcomes_read = sorted({answer.outcome for answer in answers})
        lines.append(
            [
                f"`{key}`",
                source,
                "`` " + query.replace("|", "\\|") + " ``",
                ", ".join(outcomes_read) + (" (a Sourcegraph backend was unavailable each time)" if partial else ""),
                max((answer.count for answer in answers if answer.count is not None), default="-"),
                len(documents),
                len(documents & shaped),
                len(documents & shaped & listing[key]),
            ]
        )
    out.append(
        table(
            ["key", "source", "query", "outcome", "hits", "documents read", "new documents", "candidates added"],
            lines,
            right=4,
        )
    )
    status = Counter(call.status for call in found.raw_calls)
    out.append(
        f"\nIt spent {len(found.raw_calls)} raw-lane downloads ("
        + ", ".join(f"HTTP {name} {count}" for name, count in sorted(status.items()))
        + f"; {len(found.raw_calls) * GITHUB.RAW_SPACING_S / 3600:.2f} h at the lane's {GITHUB.RAW_SPACING_S:g} s "
        f"spacing), {len(found.core)} core REST requests, whose lowest reported allowance was "
        f"{lowest_allowance(found.core)}, and {len(found.code)} code-search requests, whose lowest was "
        f"{lowest_allowance(found.code)}.\n"
    )
    return "\n".join(out)


def render(record: Path, root: Path = REPO) -> str:
    rows = SCREEN.read_screen(record / "screen.tsv")
    pending: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        if row.status == "certified-screen-pending":
            pending[row.sha256].add(row.key)
    settled = settlement(record / "settlement.tsv", root, pending)
    entries = SCREEN.read_manifest(record / "population.tsv")
    plan = plan_rows(record)
    attempts = attempts_of(jsonl(record / "acquisition" / "acquisitions.jsonl", ("population", "document", "how")))
    raw_calls = raw_calls_of(jsonl(record / "acquisition" / "raw-github-calls.jsonl", ("at", "status", "url")))
    raw_waits = waits_of(jsonl(record / "acquisition" / "raw-github-waits.jsonl", ("at", "duration_s")))
    queries = queries_of(queries_log(record / "search"))
    calls = guard_calls_of(jsonl(record / "search" / "rate-limit-calls.jsonl", ("at", "host", "status")))
    pacing = waits_of(jsonl(record / "search" / "index-pacing-waits.jsonl", ("at", "duration_s")))
    # The guard writes its floor-pause log only when it pauses for the floor.
    floor_waits = waits_of(jsonl(record / "search" / "rate-limit-waits.jsonl", ("at", "duration_s"), required=False))

    by_key: dict[str, Counter[str]] = defaultdict(Counter)
    status: dict[str, Counter[str]] = defaultdict(Counter)
    for row in rows:
        by_key[row.key][row.population] += 1
        status[row.key][row.status.split(":", 1)[0]] += 1
    pending = SCREEN.pending_counts(rows)
    unfetchable_rows = Counter(row.population for row in rows if row.status.startswith("unfetchable:"))
    screened = Counter(entry.population for entry in entries if entry.unfetchable == "-")
    unfetchable_entries = Counter(entry.population for entry in entries if entry.unfetchable != "-")

    planned: dict[str, set[str]] = defaultdict(set)
    for identity in plan:
        planned[identity.population].add(identity.document)
    asked: dict[str, dict[str, str]] = defaultdict(dict)
    for attempt in attempts:
        asked[attempt.population][attempt.document] = attempt.how
    held = {
        population: {document for document, how in done.items() if how in SCREEN.HELD}
        for population, done in asked.items()
    }
    refused = {
        population: Counter(how for how in done.values() if how not in SCREEN.HELD)
        for population, done in asked.items()
    }
    hits = sum(1 for identity in plan if SCREEN.BLOB.fullmatch(identity.pin))
    hit_docs = {identity.document for identity in plan if SCREEN.BLOB.fullmatch(identity.pin)}

    handed = BUILD.handed_off(BUILD.Tree(root))
    no_provenance = [row for row in handed if row.provenance is None]
    served = jsonl(root / SERVED_ONLY, ("sha256",))
    registered_digests = {entry.sha256 for entry in entries if entry.population == "registered"}
    served_registered = sum(1 for row in served if row["sha256"] in registered_digests)

    def unfetched(population: str) -> int:
        return len(planned[population] - set(asked.get(population, {})))

    sourcegraph_queries = [query for query in queries if query.source == "sourcegraph"]
    code = Counter(query.outcome for query in queries if query.source == "github-code-search")
    code_calls = [call for call in calls if call.host == "github"]
    sourcegraph_calls = [call for call in calls if call.host == "sourcegraph"]
    remaining = [
        (call.remaining, call.limit) for call in code_calls if call.remaining is not None and call.limit is not None
    ]
    lowest = min(remaining, key=lambda pair: pair[0] / pair[1]) if remaining else None
    floor = float(GUARD.FLOOR)
    earlier = sum(len(keys) for keys in BUILD.earlier_rows(BUILD.Tree(root)).values())
    census = BUILD.named_census(BUILD.Tree(root))
    census_pairs = sum(len(keys) for keys in census.listed.values()) + sum(
        len(keys) for keys, _why in census.digests.values()
    )
    digest_only = Counter(row.key for row in rows if row.document.startswith("sha256:"))
    heuristic = never_asked(root, asked, set(census.listed))
    outcomes = settled_outcomes(record / "settlement.tsv", root)
    verdicts = key_verdicts(rows, outcomes, heuristic, registered_witnesses(root))
    second = read_continuation(record, rows)
    raw_status = Counter(call.status for call in raw_calls)
    raw_window = (stamp(raw_calls[0].at), stamp(raw_calls[-1].at)) if raw_calls else ("-", "-")

    out: list[str] = []
    w = out.append
    w("# Combination population screen\n")
    w(
        "This record re-acquires the candidate populations the earlier combination searches could not screen, "
        "and screens every candidate of the 22 combination keys below for its complete trigger and an "
        "admissible licence, with crozier's own census and no Fern. Its table, [`screen.tsv`](screen.tsv), is "
        "the input the four combination proof nodes generate from: one row per candidate and key, read only "
        "through `tools/witness-search/population_screen.py`'s `read_screen`, which declares the columns and "
        "admitted values and refuses a malformed, duplicate or self-contradicting row. The screen itself "
        "runs no Fern, registers no corpus row and changes no generator source; the certified screens of its pending "
        "documents, and the rows registered from them, are in the "
        "[measurement record](../../byte-match-ledger-measurements/README.md). The "
        "[ledger-remainders record](../witness-search-ledger-remainders/README.md) stays as history; the "
        "coverage report's `search incomplete` reasons now cite this one.\n"
    )
    w(
        "A `certified-screen-pending` row is an exact trigger over admissible bytes, not a witness: its "
        "certified-pair generation and complete comparison are the proof nodes' work. The exact bytes of every "
        "such row are kept on this host in `${XDG_CACHE_HOME:-$HOME/.cache}/crozier/witness-populations/<sha256>` "
        "(`population_screen.py cached <sha256>` prints the path); elsewhere they are re-fetched from the row's "
        "`source`. That is a raw.githubusercontent.com URL pinned at a commit, except where the publisher has "
        "moved a registered corpus row's bytes off GitHub: such a row's `source` is the URL "
        "`tests/fixtures/corpus-sources.tsv` records for the same SHA-256, and its `document` and licence keep "
        "naming the repository, path and commit that were screened.\n"
    )
    if settled:
        w("### Settlement at closeout\n")
        w(
            "Every `certified-screen-pending` candidate is settled in [`settlement.tsv`](settlement.tsv), one row "
            "per document (`sha256`, `document`, the `keys` it is pending for, `outcome`, `detail`); `screen.tsv` "
            "keeps the screen's own status, a function of licence and trigger alone. `outcome` is `byte-matched`, "
            "`differing`, `both-refuse` or `unsettled`, read from "
            "[`comparisons.tsv`](../../byte-match-ledger-measurements/comparisons.tsv): `crozier compare` over the "
            "finished tree against the document's tree in the certified-tree store, in both enum modes. Of the "
            f"{sum(settled.values()):,} pending documents, {settled['byte-matched'] + settled['differing']:,} had a "
            f"stored pair tree: {settled['byte-matched']:,} byte-match and {settled['differing']:,} differ, their "
            "causes in [`causes.tsv`](../../byte-match-ledger-measurements/causes.tsv). "
            f"{settled['both-refuse']:,} are refused by Fern at the pair and by crozier for the matching reason, which "
            "is parity, not a gap (manager ruling a10); each row's `detail` names both refusals. The other "
            f"{settled['unsettled']:,} stay `unsettled`: untested documents, not known mismatches, whose certified "
            "generation the user left to the next version upgrade (manager rulings a17, a132); "
            "[`docs/byte-match-ledger.tsv`](../../byte-match-ledger.tsv) carries one `residual-ruled` row "
            "per key they leave unsettled. A byte-matched row's `detail` records its registration decision (manager "
            "ruling a18): registered as a corpus row where its key had no registered byte-matching witness, else "
            "`byte-matched, unregistered: key already witnessed by corpus row N`.\n"
        )
    w("## Populations\n")
    w(
        table(
            ["population", "what was read", "documents screened", "unfetchable entries"],
            [
                [
                    "`registered`",
                    "every registered corpus row's committed source document (`tests/fixtures/corpus-sources.tsv`)",
                    screened["registered"],
                    unfetchable_entries["registered"],
                ],
                [
                    "`apis-guru`",
                    f"every `openapi.*` document of the pinned APIs.guru archive, {ARCHIVE}; this is where the earlier census's archive declarations come from",
                    screened["apis-guru"],
                    unfetchable_entries["apis-guru"],
                ],
                [
                    "`github`",
                    "every recorded GitHub code-search identity whose exact bytes this host now holds, recovered from the shared response cache or re-fetched at its commit, and this search's code-search hits fetched the same way",
                    screened["github"],
                    unfetchable_entries["github"],
                ],
                [
                    "`sourcegraph`",
                    "every recorded Sourcegraph identity on github.com whose exact bytes this host now holds, recovered or re-fetched the same way",
                    screened["sourcegraph"],
                    unfetchable_entries["sourcegraph"],
                ],
                [
                    "`archive`",
                    "the APIs.guru served-index versions that have no document at the archive pin (`witness-search-apis.guru/unread-responses.jsonl`)",
                    screened["archive"],
                    unfetchable_entries["archive"],
                ],
                [
                    "`handed-off`",
                    "every handed-off document `docs/fern-measurements/handed-off/documents.tsv` names by repository, path and commit",
                    screened["handed-off"],
                    unfetchable_entries["handed-off"],
                ],
            ],
            right=2,
        )
    )
    w(
        "\nA candidate is a document whose bytes the key's census selector declares, or one the earlier "
        "[named census](../witness-search-ledger-remainders/census.tsv) already listed for the key; every one of "
        f"that census's {earlier} rows has a row here, as has every candidate the earlier combination searches' "
        "named censuses list (below), or a line of [removed.tsv](removed.tsv) where its document was verified gone "
        "([below](#unreachable-candidates-and-the-shape-search)). The table above counts the first pass, "
        "[population.tsv](population.tsv). The archive's documents are named `<provider>[/<service>]/<version>`, "
        "the archive path less `APIs/` and the file name, since one service carries several versions.\n"
    )
    w("## Earlier named censuses\n")
    w(
        "Each earlier combination search's census lists candidates of these keys: "
        + ", ".join(f"[`{relative.split('/')[0]}`](../{relative})" for relative in BUILD.COMBINATION_CENSUSES)
        + f", beside the ledger-remainders one. Read as this table names them, they list {census_pairs} "
        "(key, candidate) pairs, and every one has a row or was verified gone. A GitHub or Sourcegraph document one names was planned "
        "at the commit and SHA-256 the census read it at ([census-identities.tsv](census-identities.tsv); a census "
        "row that kept no digest takes the one a candidate ledger read at that commit, else is pinned by the "
        "commit alone) and fetched through the guarded raw lane; where it was refused or never reached, its row "
        "is `unfetchable:<reason>` naming what was tried. A candidate named by SHA-256 alone takes the rows of "
        "the bytes held under that digest, or the row of the planned identity pinned to it; "
        f"{sum(digest_only.values())} rows name one that neither reaches, as `sha256:<hex>` in both `document` "
        "and `source` (under `github`: the earlier search read them from the retained raw-GitHub response cache), "
        "each `unfetchable:` with why no source is known. Two kinds of listing owe no row and are counted here "
        "only: "
        f"{sum(len(keys) for keys in census.authored.values())} (key, fixture) pairs over "
        f"{len(census.authored)} hand-written fixtures under `tests/fixtures/`, which are crozier's authored "
        "documents and no real-API candidate of any population here, and "
        f"{sum(len(keys) for keys in census.nonpublic.values())} pairs over {len(census.nonpublic)} screened "
        "non-public inputs that kept no digest, which no row could name.\n"
    )
    w("## Verdicts\n")
    header = [
        "key",
        "verdict",
        "certified-screen-pending",
        *[f"`{p}`" for p in SCREEN.POPULATIONS],
        "rejected-trigger",
        "rejected-licence",
        "unfetchable",
    ]
    w(
        table(
            header,
            [
                [
                    f"`{key}`",
                    f"`{verdicts[key].verdict}`",
                    pending[key],
                    *[by_key[key][p] for p in SCREEN.POPULATIONS],
                    status[key]["rejected-trigger"],
                    status[key]["rejected-licence"],
                    status[key]["unfetchable"],
                ]
                for key in sorted(SCREEN.KEYS)
            ],
            right=len(header) - 2,
        )
    )
    w(
        "\nA key reads `exhausted` where every candidate row is settled, or is `unfetchable` for a reason no fetch "
        "can answer (its pinned commit answers HTTP 404, 410 or 451, or its bytes parse as no document), and those "
        f"are at most {UNFETCHABLE_SHARE:.0%} of its rows; a certified-screen-pending document counts as settled "
        "only where both the pair and crozier refuse it (manager ruling a17 of the spec-pool search). It reads "
        "`witness` where a pending document byte-matches the pair and is the registered corpus row "
        "[registrations.tsv](../../byte-match-ledger-measurements/registrations.tsv) credits the key to, and every "
        "other candidate is settled by the same rule. The "
        "population columns count candidate rows; the last three count rows by status.\n"
    )
    w(table(["key", "verdict", "why"], [[f"`{key}`", f"`{v.verdict}`", v.why] for key, v in sorted(verdicts.items())]))
    if second is not None:
        w(continuation_section(second, rows, verdicts, outcomes))
    w("## How a row is read\n")
    w(
        "* **trigger** — each key's sites are found in the parsed document, and each site's conditions are "
        "judged in order: the census selector's own conditions first, then the earlier search's `needs` "
        "(placement, requiredness, tag and default, pointer shape) or, for the five arm keys, the arm's "
        "condition as its `combination-cooccurrence.tsv` audit row states it. `exact` is a site meeting every "
        "condition; otherwise `partial:<condition>` names the first condition the furthest site misses, and "
        "`absent` means no site exists. Nested pointers are resolved by crozier's own component-pointer walk "
        "(the census's `local_schema_pointer_target`), which follows schema keywords only. The conditions are "
        "`CONDITIONS` in the reader, listed below.\n"
        "* **licence** — read as `witness_screen.py` reads one (JSON read as JSON): the document's own "
        "`info.license` decides wherever it says anything. Only a document declaring none falls back: to the "
        "corpus row's recorded grant for a registered one, to nothing for an APIs.guru archive copy (an "
        "aggregation is no publisher grant), and to its repository's licence file at the pinned commit for a "
        "GitHub, Sourcegraph or handed-off one — read from the shared response cache, fetched through the "
        "guarded raw lane only for an exact trigger, and otherwise left `unread:`.\n"
        "* **status** — `unfetchable:<reason>` where neither could be read; `rejected-trigger` for a "
        "`partial:` or `absent` trigger; for an exact one, `certified-screen-pending` under an admissible "
        "licence and `rejected-licence` under an inadmissible one. The reader refuses any other pairing.\n"
    )
    w("### Trigger conditions\n")
    w(
        table(
            ["key", "conditions, in the order judged"],
            [[f"`{key}`", ", ".join(f"`{c}`" for c in SCREEN.CONDITIONS[key])] for key in sorted(SCREEN.KEYS)],
        )
    )
    aggregated = aggregation_only(entries, root)
    w("\n## Registered rows on an aggregation's grant alone\n")
    w(
        f"{len(aggregated)} registered corpus rows declare no `info.license` and record only an aggregation's grant "
        "(or are copied from an aggregation and record no publisher's). Under the ruling corpus rows 223 and 224 "
        "were withdrawn on, an aggregation's grant is no publisher grant, so this screen reads each one "
        "`inadmissible:` wherever it is a candidate. No corpus row is changed here: whether these rows stay "
        "registered is a decision taken to the user.\n"
    )
    w(table(["row", "corpus name", "spec", "aggregator"], aggregated))
    w("\n## Missing populations\n")
    gh_unfetched, sg_unfetched = unfetched("github"), unfetched("sourcegraph")
    gh_why = (
        f"{gh_unfetched} of the {len(planned['github'])} planned GitHub documents were never fetched. The earlier "
        "acquisition's bytes were not retained on this host, so two paced acquisitions asked for them again: the "
        "first spent a manager-ruled bound of about six hours on the highest-ranked identities, and the spec-pool "
        "re-download (the user's, ruled by the manager as about 40 hours of paced fetching) asked every identity "
        f"the first left unasked. {sum(refused.get('github', Counter()).values())} "
        "fetched ones were refused ("
        + (", ".join(f"{how} {n}" for how, n in sorted(refused.get("github", Counter()).items())) or "none")
        + f"). {len(hit_docs)} of the planned documents are this search's own code-search hits, of which "
        f"{len(hit_docs & held.get('github', set()))} were fetched. Each refused document its recorded hits tie to "
        f"a key, and each unfetched hit, is a candidate the table keeps; with the earlier named censuses' refused, "
        f"unreached and digest-only candidates (above) they are {unfetchable_rows['github']} `unfetchable:<reason>` rows "
        "naming what was tried: a refused document under the keys its recorded hits match by field name (as the plan ranks it) "
        "with the SHA-256 the ledger recorded, a hit under the key whose query found it with `-`. A ledger "
        "document never asked that no earlier census lists is tied to a key only by the plan's field-name "
        "ranking: by the manager's ruling those heuristic associations, while never asked, are counted (per key, "
        "in the table below) rather than listed, and owe no row."
    )
    sg_why = (
        f"{sg_unfetched} of the {len(planned['sourcegraph'])} planned Sourcegraph documents were never fetched, on "
        "the same terms (asked by the same two acquisitions); "
        f"{sum(refused.get('sourcegraph', Counter()).values())} fetched ones were refused, and are "
        f"{unfetchable_rows['sourcegraph']} `unfetchable:<reason>` rows of the table on the same terms. The "
        "anonymous Sourcegraph search answered "
        + (f"{sourcegraph_queries[0].result_count} matches" if sourcegraph_queries else "nothing")
        + ", which name no content digest to pin a fetch to, so none was planned."
    )
    archive_why = (
        f"{len(served)} served-index versions were acquired by an earlier run from mutable `api.apis.guru` URLs; "
        f"{served_registered} are byte-identical to registered corpus sources and are screened under `registered`, "
        f"and the other {len(served) - served_registered} were not retained on this host. No immutable source "
        "names their bytes, so they were not re-fetched."
    )
    handed_why = (
        f"{len(no_provenance)} of the {len(handed)} handed-off documents record bytes only, with no repository, path "
        "or commit; their bytes were not retained on this host (not in the tree, the preflight cache or the response "
        "cache), so nothing names a source to fetch them from."
    )
    w(
        table(
            ["population", "what could not be had, what was tried, and why it failed"],
            [["`github`", gh_why], ["`sourcegraph`", sg_why], ["`archive`", archive_why], ["`handed-off`", handed_why]],
        )
    )
    w(
        "\nWhat each population above could not give is missing for every key; a key's count of zero pending "
        "candidates stands only beside these rows, and a key reads `exhausted` only where its own unfetchable rows "
        "are permanent and few (the Verdicts section).\n"
    )
    short = {
        "archive": f"{len(served) - served_registered} served-index versions not retained on this host, behind mutable URLs",
        "handed-off": f"{len(no_provenance)} bytes-only documents not retained on this host, with no source recorded",
    }

    permanent = Counter(
        (row.key, row.population)
        for row in rows
        if row.status.startswith("unfetchable:") and PERMANENT_UNFETCHABLE.search(row.status)
    )

    def ledger_why(key: str, population: str) -> str:
        return (
            f"{permanent[(key, population)]} candidate rows permanently unfetchable (the pinned commit gone, or bytes "
            f"no parser reads); {heuristic[key][population]} ledger documents tied to the key by field name alone "
            "never asked (counted, not listed)"
        )

    w(
        table(
            ["key", "population", "what stays missing"],
            [
                [f"`{key}`", population, why]
                for key in sorted(SCREEN.KEYS)
                for population, why in (
                    ("github", ledger_why(key, "github")),
                    ("sourcegraph", ledger_why(key, "sourcegraph")),
                    *short.items(),
                )
            ],
        )
    )
    w("\n## Requests\n")
    w(
        f"**GitHub code search** — {len(code_calls)} requests, every one through `tools/witness-search/rate_limit_guard.py` "
        f"and the shared response cache ([search/rate-limit-calls.jsonl](search/rate-limit-calls.jsonl)), for page 1 "
        f"of each key's `path:openapi` YAML and JSON queries: {code['answered']} "
        f"answered, {code['partitioned']} reported over 1,000 results and "
        "were recorded as partitions this bounded pass did not page, and "
        f"{code['not-queryable']} keys name no schema field a code search can "
        f"spell ([search/queries.jsonl.gz](search/queries.jsonl.gz)). They yielded {hits} new blob-pinned identities. "
        + (
            f"The lowest remaining allowance any call reported was {lowest[0]} of {lowest[1]} "
            f"({100 * lowest[0] // lowest[1]}%)"
            if lowest
            else "No call reported an allowance"
        )
        + (
            f"; no call fell below the guard's {floor:.0%} floor"
            if all(fractions.Fraction(left, limit) >= GUARD.FLOOR for left, limit in remaining)
            else f"; some calls fell below the guard's {floor:.0%} floor"
        )
        + f", and it paused {len(floor_waits)} times for the floor. "
        f"It paused {len(pacing)} times for its spacing (one code-search request per "
        f"{GITHUB.CODE_SEARCH_SPACING_S:.0f} s, "
        f"{sum(wait.duration_s for wait in pacing):.0f} s in all, [search/index-pacing-waits.jsonl](search/index-pacing-waits.jsonl)). "
        "No core or contents REST request was made.\n"
    )
    w(
        table(
            ["at", "bucket", "status", "remaining", "limit"],
            [
                [
                    stamp(c.at),
                    c.bucket,
                    c.status,
                    "-" if c.remaining is None else c.remaining,
                    "-" if c.limit is None else c.limit,
                ]
                for c in code_calls
            ],
            right=2,
        )
    )

    def allowance_before(at: str) -> str:
        """The allowance the guard last reported before a pause began."""
        earlier = [c for c in code_calls if c.at <= at and c.remaining is not None]
        return f"{earlier[-1].remaining} of {earlier[-1].limit}" if earlier else "none reported yet"

    w("\nEach pause the guard took on the code-search bucket, with the allowance it last reported:\n")
    w(
        table(
            ["paused at", "cause", "seconds", "remaining allowance"],
            [
                [
                    stamp(wait.at),
                    wait.cause,
                    f"{wait.duration_s:.0f}",
                    allowance_before(wait.started_at),
                ]
                for wait in [*pacing, *floor_waits]
            ],
            right=2,
        )
    )
    w(
        f"\n**Sourcegraph** — {len(sourcegraph_calls)} anonymous search requests through the guard's paced lane, "
        + ", ".join(f"HTTP {c.status}" for c in sourcegraph_calls)
        + (
            ". The first was the one attempt the manager allowed; the second was an unintended repeat by a re-run "
            "of the search command before it learned to skip a recorded answer, and asked the same query.\n"
            if len(sourcegraph_calls) == 2
            else ".\n"
        )
    )
    w(
        f"\n**Raw lane** — {len(raw_calls)} exact-commit downloads from raw.githubusercontent.com between "
        f"{raw_window[0]} and {raw_window[1]}, through the acquirer's paced raw lane ({GITHUB.RAW_SPACING_S:g} s spacing; the host "
        "publishes no allowance, so no remaining figure exists to log), each logged with its status and digest "
        "in [acquisition/raw-github-calls.jsonl](acquisition/raw-github-calls.jsonl): "
        + ", ".join(f"HTTP {s} {n}" for s, n in sorted(raw_status.items()))
        + f". It paused {len(raw_waits)} times for its spacing. Every answer was written to the shared response "
        "cache. Each planned identity it reached is in "
        "[acquisition/acquisitions.jsonl](acquisition/acquisitions.jsonl) with how its bytes were had: "
        + ", ".join(f"{how} {n}" for how, n in sorted(Counter(attempt.how for attempt in attempts).items()))
        + ".\n"
    )
    w("\n## Reproduce\n")
    w(
        "```sh\n"
        "# The acquisition plan from the committed ledgers, and the bounded live search.\n"
        "uv run --locked --all-packages python tools/witness-search/witness-populations-build.py identities \\\n"
        "  --output docs/openapi-surface/witness-search-combination-populations/identities.tsv.gz\n"
        "GITHUB_TOKEN=... uv run --locked --all-packages python tools/witness-search/witness-populations-build.py search \\\n"
        "  --evidence docs/openapi-surface/witness-search-combination-populations/search \\\n"
        "  --identities docs/openapi-surface/witness-search-combination-populations/identities.tsv.gz \\\n"
        "  --output docs/openapi-surface/witness-search-combination-populations/search-identities.tsv\n"
        "# Every GitHub and Sourcegraph document the earlier named censuses list, at the commit they read it at.\n"
        "uv run --locked --all-packages python tools/witness-search/witness-populations-build.py census \\\n"
        "  --output docs/openapi-surface/witness-search-combination-populations/census-identities.tsv\n"
        "# Exact bytes into the host store: the store, the shared cache, then the paced raw lane, by rank.\n"
        "uv run --locked --all-packages python tools/witness-search/population_screen.py acquire \\\n"
        "  --identities <plan> --evidence docs/openapi-surface/witness-search-combination-populations/acquisition \\\n"
        "  --budget-seconds <seconds>\n"
        "# The manifest, the screen and this README.\n"
        "uv run --locked --all-packages python tools/witness-search/witness-populations-build.py manifest \\\n"
        "  --identities docs/openapi-surface/witness-search-combination-populations/identities.tsv.gz \\\n"
        "  --identities docs/openapi-surface/witness-search-combination-populations/search-identities.tsv \\\n"
        "  --identities docs/openapi-surface/witness-search-combination-populations/census-identities.tsv \\\n"
        "  --archive <extracted openapi-directory tree>\n"
        "uv run --locked --all-packages python tools/witness-search/population_screen.py screen --workers 8 --fetch-licence\n"
        "# The second pass: verify what a fetch refused, search for new candidates, and screen both for its keys.\n"
        "GITHUB_TOKEN=... uv run --locked --all-packages python tools/witness-search/witness-populations-reachability.py --key <key>...\n"
        "GITHUB_TOKEN=... uv run --locked --all-packages python tools/witness-search/witness-populations-build.py shapes \\\n"
        "  --evidence docs/openapi-surface/witness-search-combination-populations/shape-search \\\n"
        "  --output docs/openapi-surface/witness-search-combination-populations/shape-identities.tsv\n"
        "uv run --locked --all-packages python tools/witness-search/population_screen.py acquire \\\n"
        "  --identities docs/openapi-surface/witness-search-combination-populations/shape-identities.tsv \\\n"
        "  --evidence docs/openapi-surface/witness-search-combination-populations/shape-acquisition\n"
        "uv run --locked --all-packages python tools/witness-search/witness-populations-build.py continuation\n"
        "uv run --locked --all-packages python tools/witness-search/population_screen.py screen --fetch-licence \\\n"
        "  --manifest docs/openapi-surface/witness-search-combination-populations/continuation.tsv \\\n"
        "  --onto docs/openapi-surface/witness-search-combination-populations/population.tsv --key <key>...\n"
        "uv run --locked --all-packages python tools/witness-search/witness-populations-record.py\n"
        "# The suite holds this README to its evidence (`--check` exits 1 when it is stale).\n"
        "uv run --locked --all-packages python tools/witness-search/witness-populations-record.py --check\n"
        "```\n"
    )
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--record", type=Path, default=RECORD)
    parser.add_argument("--root", type=Path, default=REPO, help="the repository whose records are read")
    parser.add_argument("--check", action="store_true", help="exit 1 when the committed README is stale")
    args = parser.parse_args(argv)
    try:
        text = render(args.record, args.root)
    except (OSError, ValueError, KeyError) as error:
        print(f"witness-populations-record: {error}; restore the record's inputs from git", file=sys.stderr)
        return 1
    readme = args.record / "README.md"
    if args.check:
        if not readme.is_file() or readme.read_text(encoding="utf-8") != text:
            print(
                f"witness-populations-record: {readme} is not what its evidence gives; re-run without --check",
                file=sys.stderr,
            )
            return 1
        return 0
    readme.write_text(text, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
