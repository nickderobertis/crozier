#!/usr/bin/env python3
"""Print the Fern byte-match gap ledger at the certified pair (prototype).

One row per gap, in six tab-separated columns: `gap_id`, `kind`, `subject`,
`state`, `evidence`, `ruling`. A `gap_id` is `<kind>:<name>`, unique and stable.

* `feature` — each census row of the region files (`docs/openapi-surface/*.md`),
  and each arm or residual-only supplement the fixture-only `schemas` continuation
  search still reads `search-incomplete` for;
* `combination` — each combination `docs/openapi-surface/combinations.md` selects,
  classed by the same rule the coverage headline counts with
  (`restate-coverage.py`'s `combination_proofs`, which this script's tally must
  equal);
* `example-value` — each worked-example value the invalid-example inventory keeps
  unrepaired, and each measured example-value gap of the spike's records;
* `output` — each other generated-code difference from the pair (manager ruling
  `a1`). Both kinds come from `docs/byte-match-ledger-measurements/`, whose rows
  carry the measurement each ledger row states: a cause is
  `<kind>:<sha256[:12]>/<cause-slug>`, and a comparison that matches in every
  mode, refuses, or was not measured is a row of its own. A certified-screen
  document no measurement reaches keeps one derived row,
  `<kind>:<sha256[:12]>`, citing the screen;
* `rescreen` — each candidate the fixture-only `schemas` continuation left
  unscreened because crozier refused it with a class a later fix retired;
* `ticket` — read from `docs/byte-match-ledger-decisions.tsv`.

The decisions file (`gap_id`, `state`, `evidence`, `ruling`, and an optional
`subject`) also overrides the state, evidence and ruling of any derived row. Its
`subject` is used only where no committed record supplies one; a stated subject
that disagrees with a derived one is refused.

`open` is allowed in this prototype's output only: it marks a gap no committed
record settles yet.

Usage: byte-match-ledger.py [--root DIR]

Exit status: 0 when the ledger printed and every row's evidence resolves; 1 when
a record cannot be read, a decisions row is invalid, the combination tally
disagrees with the coverage headline's, or an evidence cell resolves to nothing
(each reason on stderr, the ledger still printed); 2 on a usage error.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import io
import os
import re
import sys
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, replace
from enum import StrEnum
from pathlib import Path
from types import ModuleType

HERE = Path(__file__).resolve().parent
SURFACE = Path("docs/openapi-surface")
DECISIONS = Path("docs/byte-match-ledger-decisions.tsv")
INVENTORY = Path("docs/departures/evidence/invalid-example-values/inventory.tsv")
UNSATISFIABLE_EVIDENCE = "docs/departures/evidence/invalid-example-values/README.md#the-contradictory-schemas"
CONTINUATION = SURFACE / "witness-search-fixture-only-schemas-continuation"
CERTIFIED_SCREEN = SURFACE / "witness-search-combinations-schemas/certified.tsv"
DEPARTURES = Path("assets/departures.yml")
MEASUREMENTS = Path("docs/byte-match-ledger-measurements")
COLUMNS = ("gap_id", "kind", "subject", "state", "evidence", "ruling")
DECISION_COLUMNS = ("gap_id", "state", "evidence", "ruling")
# Owner codes of the certified screen's root-cause table that are worked-example causes.
EXAMPLE_CAUSES = frozenset({"EXS", "EXF", "EXL", "EXV", "PTRBODY"})
# crozier refusal classes a later fix retired for some documents (#985, #991): a
# candidate a recorded screen stopped on one of them owes a rescreen.
RETIRED_REFUSALS = (
    "object-property-name-collision",
    "type-name-collision",
    "example-unexpected-property",
    "example-not-enum-value",
)
LINK = re.compile(r"\]\(([^)\s]+)\)")
SEARCH_VERDICT = re.compile(r"search: ([a-z-]+)")


class Kind(StrEnum):
    EXAMPLE_VALUE = "example-value"
    OUTPUT = "output"
    COMBINATION = "combination"
    FEATURE = "feature"
    RESCREEN = "rescreen"
    TICKET = "ticket"


class State(StrEnum):
    OPEN = "open"
    FIXED = "fixed"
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


def read_tsv(path: Path) -> list[dict[str, str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise LedgerError(f"{path}: cannot be read ({error})") from error
    return list(csv.DictReader(io.StringIO(text), delimiter="\t", quoting=csv.QUOTE_NONE))


def feature_rows(root: Path, gate: ModuleType) -> Iterator[Row]:
    """Every non-combination census row, by its category and its cited search."""
    for key, (region, cells) in sorted(gate.region_rows(root).items()):
        if key.startswith("combo-"):
            continue
        base = SURFACE / region
        category, evidence_cell, settlement = cells[3].strip("`"), cells[4], cells[7]
        where = short(cells[2], 70)
        verdict = match.group(1) if (match := SEARCH_VERDICT.search(evidence_cell)) else None
        cited = first_link(base, evidence_cell)
        searched = first_link(base, evidence_cell.split("search:", 1)[1]) if "search:" in evidence_cell else None
        match category, verdict:
            case "golden", _:
                yield Row(
                    f"feature:{key}",
                    Kind.FEATURE,
                    f"{where}: a registered golden witness byte-matches it",
                    State.WITNESS,
                    (SURFACE / "golden-reach.tsv").as_posix(),
                )
            case "handwritten", "exhausted":
                yield Row(
                    f"feature:{key}",
                    Kind.FEATURE,
                    f"{where}: no real specification is registrable; a hand-written fixture byte-matches it",
                    State.EXHAUSTED,
                    cited or base.as_posix(),
                )
            case "handwritten", _:
                yield Row(
                    f"feature:{key}",
                    Kind.FEATURE,
                    f"{where}: only a hand-written fixture reaches it; its bounded witness search is incomplete",
                    State.OPEN,
                    searched or cited or base.as_posix(),
                )
            case "limitations", _:
                yield Row(
                    f"feature:{key}",
                    Kind.FEATURE,
                    f"{where}: Fern does not generate it, and crozier matches",
                    State.FIXED,
                    cited or "docs/fern-limitations.md",
                )
            case "gap", _ if settlement.lstrip("`*").startswith("UNREACHABLE"):
                yield Row(
                    f"feature:{key}",
                    Kind.FEATURE,
                    f"{where}: a differential pair proves it moves no generated file",
                    State.FIXED,
                    first_link(base, settlement) or base.as_posix(),
                )
            case _:
                yield Row(
                    f"feature:{key}",
                    Kind.FEATURE,
                    f"{where}: no proof recorded ({category})",
                    State.OPEN,
                    base.as_posix(),
                )


def arm_name(arm: str) -> str:
    """`src/ir.rs::Builder::add_object[...]` -> `add_object`."""
    return arm.split("[", 1)[0].rsplit("::", 1)[-1]


def continuation_rows(root: Path, region: dict[str, tuple[str, list[str]]]) -> Iterator[Row]:
    """Arms and residual-only supplements the fixture-only `schemas` continuation leaves incomplete."""
    verdicts = read_tsv(root / CONTINUATION / "verdicts.tsv")
    census = read_tsv(root / CONTINUATION / "census.tsv")
    outstanding: Counter[tuple[str, str]] = Counter(
        (row["key"], row["target"].strip('"')) for row in census if row["screening"].startswith("search-incomplete")
    )
    for target in verdicts:
        if target["verdict"] != "search-incomplete":
            continue
        key, covers = target["key"], [cover.strip() for cover in target["covers"].split(",")]
        # A cover main has since retired leaves the arm nothing hand-written to stand on here.
        if not all((root / SURFACE / "handwritten" / cover).is_dir() for cover in covers if cover):
            continue
        evidence = f"{(CONTINUATION / 'README.md').as_posix()}#{target['anchor']}"
        if target["kind"] == "arm":
            count = outstanding[(key, f"arm {target['arm']}")]
            yield Row(
                f"feature:{key}@{arm_name(target['arm'])}",
                Kind.FEATURE,
                f"`{key}` arm `{arm_name(target['arm'])}`: no registered witness executes it; "
                f"bounded search incomplete, {count} candidates outstanding",
                State.OPEN,
                evidence,
            )
        elif region.get(key, ("", ["", "", "", ""]))[1][3].strip("`") != "handwritten":
            count = outstanding[(key, "feature")]
            yield Row(
                f"feature:{key}@supplement",
                Kind.FEATURE,
                f"`{key}`: its residual-only supplement has no registered witness; "
                f"bounded search incomplete, {count} candidates outstanding",
                State.OPEN,
                evidence,
            )


def combination_rows(root: Path, coverage: ModuleType) -> Iterator[Row]:
    """Each selected combination, classed as `combination_proofs` counts it."""
    parser = coverage.reader()
    reach = coverage.reader("golden-reach.py")
    surface = root / SURFACE
    ledger = {item.key: item for _rank, item in reach.read_ledger(surface / "golden-reach.tsv")}
    audit, failures = reach.read_cooccurrence(surface / "combination-cooccurrence.tsv")
    if failures:
        raise LedgerError("; ".join(failures))
    table = reach.read_sites_table(surface / "golden-reach-sites.tsv")
    decided = coverage.decided_keys(root)
    ruled = coverage.user_ruled_combinations(root)
    why = combination_reasons(root)
    tally: Counter[str] = Counter()
    for name in parser.region_files(root / "docs/openapi-surface-coverage.md"):
        for cells in parser.region_rows((surface / name).read_text(encoding="utf-8")):
            key = cells[0].strip("`")
            if not key.startswith(parser.COMBINATION_PREFIX):
                continue
            category = cells[3].strip("`")
            settlement = cells[7].lstrip("`*").split(" ", 1)[0].strip("`*—")
            proof, measured = audit.get(key), ledger.get(key)
            cooccurrence = key in table and table[key].cooccurrence
            selector, record = why.get(key, ("", None))
            subject_of = f"`{key}` ({selector})"
            cooccurrence_tsv = (SURFACE / "combination-cooccurrence.tsv").as_posix()
            match category:
                case _ if (proof is not None and proof.proof_class == "open") or (
                    category == "golden" and cooccurrence and (proof is None or proof.proof_class is None)
                ):
                    tally["unproven"] += 1
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: no registered witness proves the interaction",
                        State.OPEN,
                        record or cooccurrence_tsv,
                    )
                case _ if proof is not None and proof.proof_class == "independent":
                    shape = cooccurrence and category in {"golden", "handwritten"}
                    tally["independent" if shape else "unproven"] += 1
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: independent handling checked against the pair"
                        if shape
                        else f"{subject_of}: claimed independent without the shape that proof needs",
                        State.FIXED if shape else State.OPEN,
                        cooccurrence_tsv,
                    )
                case "golden" if (
                    measured is not None and measured.witnesses and measured.sites and not measured.unreached_sites
                ):
                    tally["real"] += 1
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: a registered witness byte-matches at its interaction branch",
                        State.WITNESS,
                        (SURFACE / "golden-reach.tsv").as_posix(),
                    )
                case "golden":
                    tally["unproven"] += 1
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: its interaction branch is unreached by every registered witness",
                        State.OPEN,
                        (SURFACE / "golden-reach.tsv").as_posix(),
                    )
                case "handwritten":
                    tally["handwritten"] += 1
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: rests on a hand-written fixture",
                        State.EXHAUSTED,
                        record or cooccurrence_tsv,
                    )
                case "limitations":
                    tally["measured"] += 1
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: a committed measurement shows it generates nothing",
                        State.FIXED,
                        record or cooccurrence_tsv,
                    )
                case _ if key in decided:
                    tally["decided"] += 1
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: decided output-insensitive: no crozier branch reads both features",
                        State.FIXED,
                        (SURFACE / "output-insensitive.tsv").as_posix(),
                    )
                case _ if settlement == coverage.Settlement.UNREACHABLE:
                    tally["measured"] += 1
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: a committed measurement shows it generates nothing",
                        State.FIXED,
                        record or cooccurrence_tsv,
                    )
                case _:
                    tally["unproven"] += 1
                    tally["ruled"] += key in ruled
                    yield Row(
                        f"combination:{key}",
                        Kind.COMBINATION,
                        f"{subject_of}: unproven, no witness or exhausted search",
                        State.RESIDUAL_RULED if key in ruled else State.OPEN,
                        record or cooccurrence_tsv,
                    )
    headline = coverage.combination_proofs(root)
    mine = {field: tally[field] for field in ("real", "independent", "measured", "handwritten", "unproven", "decided")}
    theirs = {field: getattr(headline, field) for field in mine}
    if mine != theirs:
        raise LedgerError(f"combination tally {mine} disagrees with the coverage headline's {theirs}")


def combination_reasons(root: Path) -> dict[str, tuple[str, str | None]]:
    """Each selected combination's selector and the search record its `why` cell cites first."""
    base = SURFACE / "combinations.md"
    reasons: dict[str, tuple[str, str | None]] = {}
    for line in (root / base).read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) == 6 and cells[0].startswith("`combo-"):
            reasons[cells[0].strip("`")] = (cells[1].strip("`"), first_link(base, cells[5]))
    return reasons


def inventory_rows(root: Path) -> Iterator[Row]:
    """The inventory's worked-example values crozier does not repair."""
    for row in read_tsv(root / INVENTORY):
        disposition = row["disposition"]
        if disposition == "repaired" and row["mechanism"] != "-":
            continue
        name = f"{row['golden']}/{row['file']}:{row['line']}:{row['argument']}"
        match disposition:
            case "unsatisfiable-schema":
                yield Row(
                    f"example-value:{name}",
                    Kind.EXAMPLE_VALUE,
                    f"`{row['argument']}` = {short(row['fern_value'], 40)}: its schema admits no value "
                    f"({short(row['constraint'], 60)}); Fern's value kept with proof",
                    State.FIXED,
                    UNSATISFIABLE_EVIDENCE,
                )
            case _:
                yield Row(
                    f"example-value:{name}",
                    Kind.EXAMPLE_VALUE,
                    f"`{row['argument']}` = {short(row['fern_value'], 40)} is rejected by "
                    f"{short(row['constraint'], 60)} and left {disposition}",
                    State.OPEN,
                    INVENTORY.as_posix(),
                )


def screen_causes(root: Path) -> tuple[dict[str, set[str]], dict[str, str]]:
    """The owner codes and document of each certified-screen document recorded as differing."""
    causes: dict[str, set[str]] = {}
    documents: dict[str, str] = {}
    for row in read_tsv(root / CERTIFIED_SCREEN):
        if row["outcome"] not in {"attributed-residual", "open-parity-gap"}:
            continue
        owners = re.search(r"Owners?:\s*(.*)$", row["detail"])
        causes.setdefault(row["sha256"], set()).update(re.findall(r"\b[A-Z]{2,9}\b", owners.group(1)) if owners else ())
        documents[row["sha256"]] = row["document"]
    return causes, documents


def screen_kind(codes: set[str]) -> Kind:
    return Kind.EXAMPLE_VALUE if codes and codes <= EXAMPLE_CAUSES else Kind.OUTPUT


def certified_screen_rows(root: Path, measured: set[str]) -> Iterator[Row]:
    """Screened documents the certified screen records as differing from the pair that no
    measurement reaches, one row each: `example-value` where every cause it names is a
    worked-example cause, else `output`."""
    causes, documents = screen_causes(root)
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


def measured_rows(root: Path) -> tuple[list[Row], set[str]]:
    """The spike's measured rows, each citing the record that holds its measurement, and the
    documents the comparisons reached."""
    base = root / MEASUREMENTS
    causes_tsv, comparisons_tsv = (
        (MEASUREMENTS / "causes.tsv").as_posix(),
        (MEASUREMENTS / "comparisons.tsv").as_posix(),
    )
    rows: list[Row] = []
    attributed: set[str] = set()
    for cause in read_tsv(base / "causes.tsv"):
        attributed.add(cause["sha256"])
        validity = f"; {cause['validity']}" if cause["validity"] not in {"", "n/a"} else ""
        rows.append(
            Row(
                cause["gap_id"],
                Kind(cause["gap_id"].split(":", 1)[0]),
                short(
                    f"{cause['document']} ({cause['modes']}): {cause['cause']} — pair writes `{cause['pair_writes']}`, "
                    f"crozier `{cause['crozier_writes']}`{validity}; assessment {cause['assessment']}",
                    400,
                ),
                State.OPEN,
                causes_tsv,
            )
        )
    refusals: dict[str, list[str]] = {}
    for note in read_tsv(base / "crozier-refusal-causes.tsv"):
        refusals.setdefault(note["sha256"], []).append(f"{note['cause']}; assessment {note['assessment']}")
    codes, _ = screen_causes(root)
    by_document: dict[str, list[dict[str, str]]] = {}
    for comparison in read_tsv(base / "comparisons.tsv"):
        by_document.setdefault(comparison["sha256"], []).append(comparison)
    for digest, modes in sorted(by_document.items()):
        name, outcomes = modes[0]["document"], {mode["outcome"] for mode in modes}
        prefix = f"output:{digest[:12]}"
        if outcomes == {"match"}:
            if digest in codes and digest not in attributed:
                rows.append(
                    Row(
                        f"{screen_kind(codes[digest]).value}:{digest[:12]}",
                        screen_kind(codes[digest]),
                        f"{short(name, 80)}: byte-matches the pair in "
                        f"{', '.join(sorted(mode['mode'] for mode in modes))}",
                        State.FIXED,
                        comparisons_tsv,
                    )
                )
            continue
        seen: set[str] = set()
        for mode in sorted(modes, key=lambda mode: mode["mode"]):
            match mode["outcome"]:
                case "crozier-refuses":
                    gap = f"{prefix}/crozier-refuses-{mode['refusal_class']}"
                    why = "; ".join(refusals.get(digest, []))
                    subject = (
                        f"{name}: the pair generates it ({mode['mode']}) but crozier refuses it: {mode['detail']}"
                        + (f"; cause: {why}" if why else "")
                    )
                    evidence = (MEASUREMENTS / "crozier-refusal-causes.tsv").as_posix() if why else comparisons_tsv
                case "fern-refuses":
                    gap = f"{prefix}/pair-refuses-crozier-generates"
                    subject = (
                        f"{name}: Fern refuses it at the pair (fern generate exit {mode['fern_exit']}: {mode['detail']}) while "
                        "crozier generates it; refused in both modes only if this is not merely a Fern limitation"
                    )
                    evidence = comparisons_tsv
                case "fern-timeout":
                    gap = f"{prefix}/not-measured-fern-timeout"
                    subject = (
                        f"{name} ({mode['mode']}): not measured at the pair: fern generate ran past the 900 s bound"
                    )
                    evidence = comparisons_tsv
                case "not-measured-sibling-missing":
                    gap = f"{prefix}/not-measured-sibling-file-missing"
                    subject = f"{name}: not measured at the pair: {mode['detail']}; fetch the sibling and re-generate"
                    evidence = comparisons_tsv
                case "differs" if digest not in attributed:
                    gap = f"{prefix}/unattributed"
                    subject = f"{name}: differs from the pair ({mode['detail']}); cause not yet attributed"
                    evidence = comparisons_tsv
                case _:
                    continue
            if gap not in seen:
                seen.add(gap)
                rows.append(Row(gap, Kind.OUTPUT, short(subject, 400), State.OPEN, evidence))
    for record, mark in (("golden-request-validation.tsv", "validation"), ("golden-runtime-failures.tsv", "runtime")):
        for gap in read_tsv(base / record):
            if mark == "validation":
                subject = (
                    f"golden {gap['golden']}: {gap['calls']} documented call(s) the full schema rejects ({gap['keywords']}, "
                    f"{gap['category']}, {'same request as the pair' if gap['same_as_pair'] == 'yes' else 'crozier only'}): "
                    f"{gap['cause']} — e.g. {gap['example']}"
                    + (f"; departure {gap['departure']}" if gap["departure"] not in {"", "-"} else "")
                )
            else:
                subject = f"golden {gap['golden']}: {gap['failure']}; the pair's tree {gap['pair_tree']}"
            rows.append(
                Row(
                    gap["gap_id"],
                    Kind(gap["gap_id"].split(":", 1)[0]),
                    short(subject, 400),
                    State.OPEN,
                    (MEASUREMENTS / record).as_posix(),
                )
            )
    return rows, set(by_document) | attributed


def rescreen_rows(root: Path) -> Iterator[Row]:
    """Continuation candidates a now-retired crozier refusal stopped."""
    stopped: dict[str, tuple[str, set[str], set[str]]] = {}
    pattern = re.compile(r"crozier refuses \(`(" + "|".join(map(re.escape, RETIRED_REFUSALS)) + r")`\)")
    for row in read_tsv(root / CONTINUATION / "census.tsv"):
        if not row["screening"].startswith("search-incomplete") or not (found := pattern.search(row["screening"])):
            continue
        document, keys, classes = stopped.setdefault(row["sha256"], (row["document"], set(), set()))
        keys.add(row["key"])
        classes.add(found.group(1))
    for digest, (document, keys, classes) in sorted(stopped.items()):
        yield Row(
            f"rescreen:{digest[:12]}",
            Kind.RESCREEN,
            f"{short(document, 80)}: stopped by crozier's retired `{'`, `'.join(sorted(classes))}` "
            f"refusal; candidate for {', '.join(sorted(keys))}",
            State.OPEN,
            (CONTINUATION / "census.tsv").as_posix(),
        )


def read_decisions(root: Path) -> list[Decision]:
    path = root / DECISIONS
    rows = read_tsv(path)
    header = tuple(rows[0]) if rows else ()
    if rows and header[: len(DECISION_COLUMNS)] != DECISION_COLUMNS:
        raise LedgerError(f"{path}: header {header} must start with {DECISION_COLUMNS}, then optionally `subject`")
    decisions = []
    for number, row in enumerate(rows, start=2):
        try:
            state = State(row["state"])
        except ValueError as error:
            raise LedgerError(
                f"{path}:{number}: state `{row['state']}` is not one of {[s.value for s in State]}"
            ) from error
        if not re.fullmatch(r"[a-z-]+:\S+", row["gap_id"]) or row["gap_id"].split(":", 1)[0] not in set(Kind):
            raise LedgerError(f"{path}:{number}: gap_id `{row['gap_id']}` is not `<kind>:<name>`")
        if bool(row["ruling"]) != (state in RESIDUAL):
            raise LedgerError(f"{path}:{number}: a ruling is given exactly for a residual-* state")
        decisions.append(Decision(row["gap_id"], state, row["evidence"], row["ruling"], row.get("subject") or ""))
    return decisions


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


def evidence_failures(root: Path, rows: Iterable[Row], gate: ModuleType) -> list[str]:
    departure_ids = set(re.findall(r"^- id: (\S+)$", (root / DEPARTURES).read_text(encoding="utf-8"), re.MULTILINE))
    seen: dict[str, set[str]] = {}
    failures = []
    for row in rows:
        evidence = row.evidence
        if re.fullmatch(r"https://github\.com/nickderobertis/crozier/(issues|pull)/\d+", evidence):
            continue
        if evidence in departure_ids:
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


def ledger(root: Path) -> tuple[list[Row], list[str]]:
    gate = load("handwritten-fixtures.py")
    coverage = load("restate-coverage.py")
    region = gate.region_rows(root)
    measured, reached = measured_rows(root)
    derived = [
        *inventory_rows(root),
        *measured,
        *certified_screen_rows(root, reached),
        *combination_rows(root, coverage),
        *feature_rows(root, gate),
        *continuation_rows(root, region),
        *rescreen_rows(root),
    ]
    duplicates = [gap_id for gap_id, count in Counter(row.gap_id for row in derived).items() if count > 1]
    failures = [f"{gap_id}: derived twice; give each record's row its own name" for gap_id in duplicates]
    rows, decision_failures = apply_decisions(derived, read_decisions(root))
    order = list(Kind)
    rows.sort(key=lambda row: (order.index(row.kind), row.gap_id))
    return rows, failures + decision_failures + evidence_failures(root, rows, gate)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--root", type=Path, default=HERE.parents[1], help="the crozier checkout (default: this one)")
    args = parser.parse_args(argv)
    try:
        rows, failures = ledger(args.root.resolve())
    except (LedgerError, OSError, KeyError, ValueError) as error:
        print(f"byte-match-ledger: {error}", file=sys.stderr)
        return 1
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, escapechar="\\")
    out.writerow(COLUMNS)
    out.writerows(row.cells() for row in rows)
    for failure in failures:
        print(f"byte-match-ledger: {failure}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
