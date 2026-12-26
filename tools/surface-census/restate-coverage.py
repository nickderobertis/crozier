#!/usr/bin/env python3
"""Restate category totals, the FIXTURE ranking and the tier join without re-measuring coverage.

The tier join's `printed` and `by tier` cells come from the committed
`docs/openapi-surface/golden-blind-spots.tsv`, so the drift check needs no
coverage export. `--blind-spots-from DIR` is the one writer of that record: it
reads the exports `just fixtures-coverage` left in DIR through the report's own
reader.

Exit status: 0 on success, 1 on drift or input/write failure, 2 on usage errors.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import io
import json
import re
import sys
import textwrap
from collections import Counter
from enum import StrEnum
from pathlib import Path
from types import ModuleType
from typing import NamedTuple

REPO = Path(__file__).resolve().parents[2]


class Settlement(StrEnum):
    FIXTURE = "FIXTURE"
    PROBE = "PROBE"
    UNREACHABLE = "UNREACHABLE"


SETTLEMENTS = tuple(Settlement)


class CategoryRow(NamedTuple):
    region: str
    key: str
    category: str
    evidence: str
    sites: str
    artifacts: str
    settlement: str


class Totals(NamedTuple):
    total: int
    golden: int
    limitations: int
    handwritten: int
    gap: int
    fixture: int
    probe: int
    unreachable: int


class Score(NamedTuple):
    sites: int
    blind: int
    artifacts: int
    witnesses: int


class Ranked(NamedTuple):
    order: tuple[int, int, int, int, str]
    row: str
    score: Score
    has_file: bool


class Reach(NamedTuple):
    witnesses: str
    unreached_sites: int


class BlindSpots(NamedTuple):
    """What the non-golden tiers reach that no golden does, per `src/` file."""

    tiers: tuple[str, ...]
    files: dict[str, dict[str, int]]
    union: dict[str, int]

    def printed(self, path: str) -> int:
        return sum(self.files[path].values())

    def by_tier(self, path: str) -> str:
        return ", ".join(f"{tier} {self.files[path][tier]}" for tier in self.tiers)


BLIND_SPOTS = Path("docs/openapi-surface/golden-blind-spots.tsv")
BLIND_SPOTS_HEADER = """\
# Regions of each `src/` file that a non-golden test tier executes and no
# committed Fern golden does: one column per tier, and `union` counting a
# region once however many tiers reach it. `restate-coverage.py` writes the
# coverage index's tier join from this record, and is its only writer:
# `just fixtures-coverage`, then
# `python3 tools/surface-census/restate-coverage.py --write --blind-spots-from .local/fixtures-coverage`.
"""
JOIN_HEADER = "| `src/` file | printed | by tier | ranked gaps pointing at it | verdict |"
JOIN_END = "**Where the two backlogs agree."
ARTIFACTS = ("types/", "client.py", "raw_client.py", "errors/", "reference.md", "core/")
SOURCE = r"src/(?:[a-z_]+/)*[a-z_]+\.rs"


def reader(filename: str = "witness-search-region-keys.py") -> ModuleType:
    """Use the region parser shared by the census and its gate."""
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location("coverage_region_reader", path)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def decided_keys(root: Path) -> set[str]:
    """Keys the shared table decides output-insensitive as a whole (context `-`).

    Such a `gap` row is neither proven nor unproven; any invalid evidence or a
    key also claimed proven refuses the restatement rather than counting it.
    """
    path = Path(__file__).with_name("output-insensitive.py")
    spec = importlib.util.spec_from_file_location("coverage_output_insensitive", path)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    try:
        records, failures = module.read_records(root)
    except SystemExit as error:
        raise ValueError(str(error)) from error
    if failures:
        raise ValueError("; ".join(failures))
    return {key for key, context in records if context == "-"}


def read_blind_spots(root: Path) -> BlindSpots:
    path = root / BLIND_SPOTS
    if not path.is_file():
        raise ValueError(
            f"{BLIND_SPOTS.as_posix()} is missing; restore it from git, or rebuild it with --blind-spots-from"
        )
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader((line for line in handle if not line.startswith("#")), delimiter="\t"))
    if not rows or len(rows[0]) < 3 or rows[0][0] != "file" or rows[0][-1] != "union":
        raise ValueError(f"{BLIND_SPOTS.as_posix()}: the header is not `file`, one column per tier, `union`")
    tiers = tuple(rows[0][1:-1])
    files: dict[str, dict[str, int]] = {}
    union: dict[str, int] = {}
    for row in rows[1:]:
        name = row[0] if row else ""
        if len(row) != len(rows[0]) or not re.fullmatch(SOURCE, name) or name in files:
            raise ValueError(f"{BLIND_SPOTS.as_posix()}: malformed or duplicate record {row}")
        if not all(cell.isascii() and cell.isdigit() for cell in row[1:]):
            raise ValueError(f"{BLIND_SPOTS.as_posix()}: {name} carries a count that is not a number")
        *counts, whole = map(int, row[1:])
        if not max(counts) <= whole <= sum(counts):
            raise ValueError(f"{BLIND_SPOTS.as_posix()}: {name}'s union {whole} cannot be the union of {counts}")
        files[name] = dict(zip(tiers, counts, strict=True))
        union[name] = whole
    if not files:
        raise ValueError(f"{BLIND_SPOTS.as_posix()} records no file")
    return BlindSpots(tiers, files, union)


def render_blind_spots(spots: BlindSpots) -> str:
    rows = [
        "\t".join([name, *(str(spots.files[name][tier]) for tier in spots.tiers), str(spots.union[name])])
        for name in sorted(spots.files, key=lambda name: (-spots.printed(name), name))
    ]
    return BLIND_SPOTS_HEADER + "\t".join(["file", *spots.tiers, "union"]) + "\n" + "\n".join(rows) + "\n"


def measured_blind_spots(root: Path, exports: Path) -> BlindSpots:
    """The blind spots of the exports `just fixtures-coverage` wrote, read as its report reads them."""
    recipe = Path(__file__).with_name("fixtures-coverage.sh").read_text(encoding="utf-8")
    golden = re.search(r"^  --golden-tier (\S+)", recipe, re.M)
    names = re.findall(r'--output-path "\$out_dir/([a-z0-9-]+)\.json"', recipe)
    if golden is None or golden[1] not in names:
        raise ValueError("tools/surface-census/fixtures-coverage.sh no longer names its golden tier and exports")
    others = tuple(sorted(name for name in names if name != golden[1]))
    missing = [name for name in (golden[1], *others) if not (exports / f"{name}.json").is_file()]
    if missing:
        raise ValueError(f"no {', '.join(missing)} export in {exports}; run `just fixtures-coverage` first")
    report = reader("fixtures-coverage-report.py")
    try:
        tiers = {name: report.load_tier(exports / f"{name}.json", root) for name in (golden[1], *others)}
        report.drop_test_regions(tiers, root)
    except SystemExit as error:
        raise ValueError(str(error)) from error
    reached = {
        name: {(path, region) for path, counts in tier.items() for region, count in counts.items() if count > 0}
        for name, tier in tiers.items()
    }
    files: dict[str, dict[str, int]] = {}
    union: Counter[str] = Counter()
    for tier in others:
        for path, _region in reached[tier] - reached[golden[1]]:
            files.setdefault(path, dict.fromkeys(others, 0))[tier] += 1
    for path, _region in set().union(*(reached[tier] for tier in others)) - reached[golden[1]]:
        union[path] += 1
    spots = BlindSpots(others, files, dict(union))
    # Held to the report's own block, so this reading cannot drift from what the recipe prints.
    printed = {
        match[1]: (int(match[2]), match[3])
        for line in report.blind_spots(tiers, golden[1], (golden[1], *others))
        if (match := re.match(r"  (src/\S+)\s+(\d+)\s+\((.+)\)$", line))
    }
    if printed != {path: (spots.printed(path), spots.by_tier(path)) for path in files}:
        raise ValueError("the fixtures-coverage report's blind-spot block no longer parses; update this reader")
    return spots


def restate_tier_join(text: str, spots: BlindSpots) -> str:
    """Write the join's measured cells, refusing a table whose files are not the record's."""
    lines = text.splitlines()
    in_join = False
    seen: list[str] = []
    for index, line in enumerate(lines):
        if line == JOIN_HEADER:
            in_join = True
        elif line.startswith(JOIN_END):
            in_join = False
        match = re.match(rf"^\| `({SOURCE})` \|", line)
        if not (in_join and match):
            continue
        cells = line.split("|")
        if len(cells) != 7:
            raise ValueError(f"{match[1]}: truncated blind-spot table row")
        if match[1] not in spots.files:
            raise ValueError(
                f"{match[1]}: the tier join lists a file {BLIND_SPOTS.as_posix()} does not measure; remove its row"
            )
        seen.append(match[1])
        cells[2] = f" {spots.printed(match[1])} "
        cells[3] = f" {spots.by_tier(match[1])} "
        cells[5] = re.sub(r"Measured union: \d+ regions", f"Measured union: {spots.union[match[1]]} regions", cells[5])
        lines[index] = "|".join(cells)
    unlisted = sorted(set(spots.files) - set(seen))
    if unlisted:
        raise ValueError(
            f"the tier join has no row for {', '.join(unlisted)}, which {BLIND_SPOTS.as_posix()} measures; "
            "add each row with its verdict"
        )
    if seen != sorted(seen, key=lambda name: (-spots.printed(name), seen.index(name))):
        raise ValueError("the tier join is not in descending `printed` order, the report's own; reorder its rows")
    text = "\n".join(lines) + "\n"
    return substitute(
        text,
        r"`total \d+ region\(s\) across \d+ file\(s\)`",
        f"`total {sum(spots.union.values())} region(s) across {len(spots.files)} file(s)`",
    )


def substitute(text: str, pattern: str, replacement: str) -> str:
    """Refuse a changed document layout rather than silently leaving stale totals."""
    result, count = re.subn(pattern, lambda _match: replacement, text, count=1, flags=re.M | re.S)
    if count != 1:
        raise ValueError(f"coverage index no longer matches {pattern!r}")
    return result


def source_counts(root: Path) -> tuple[int, int, int]:
    """Use the census's source discovery, without parsing or re-measuring specs."""
    path = Path(__file__).with_name("openapi-surface-census.py")
    spec = importlib.util.spec_from_file_location("coverage_source_reader", path)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot load {path}")
    census = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = census
    spec.loader.exec_module(census)
    fixtures = root / "tests/fixtures"
    if not fixtures.is_dir():
        raise ValueError("tests/fixtures is missing; restore the source population before restating")
    try:
        acquired = census.acquisition_sources(fixtures, fixtures / "corpus-sources", False)
        sources = census.registered_sources(fixtures, fixtures / "corpus-sources", False)
    except SystemExit as error:
        raise ValueError(str(error)) from error
    aliases = census.corpus_aliases(fixtures)
    golden = sum((fixtures / aliases.get(source.fixture, source.fixture) / "expected").is_dir() for source in sources)
    return len(acquired), len(sources), golden


def validate_reach_population(keys: set[str], features: set[str], combinations: set[str]) -> None:
    """Require each measured population in full, without counting combinations as features."""
    prefix = reader().COMBINATION_PREFIX
    for label, expected, actual in (
        ("feature", features, {key for key in keys if not key.startswith(prefix)}),
        ("combination", combinations, {key for key in keys if key.startswith(prefix)}),
    ):
        if actual != expected:
            raise ValueError(
                f"golden-reach.tsv: {label} keys must equal the golden category population; "
                f"missing {sorted(expected - actual)}, extra {sorted(actual - expected)}"
            )


COMBINATION_SENTENCE = (
    r"\*\*Feature combinations are counted apart\.\*\* \d+ combinations are selected\s+"
    r"\(\[the list\]\(openapi-surface/combinations\.md\)\): [^\n.]+\.\n"
    r"\d+ of the `gap` ones (?:is|are) decided output-insensitive in\n"
    r"\[the shared table\]\(openapi-surface/output-insensitive\.tsv\), neither proven nor unproven\."
)


def combination_categories(root: Path) -> tuple[Counter[str], int]:
    """Read combinations apart from features, using the shared category parser.

    Returns every category the combination rows carry, and how many of their
    `gap` rows the shared table decides output-insensitive as a whole.
    """
    parser = reader()
    decided = decided_keys(root)
    settled = 0
    index = root / "docs/openapi-surface-coverage.md"
    categories: Counter[str] = Counter()
    seen: set[str] = set()
    for name in parser.region_files(index):
        text = (root / "docs/openapi-surface" / name).read_text(encoding="utf-8")
        # `region_rows` drops a row it cannot parse; a combination row it drops
        # would leave the population short, so each combination-keyed line
        # must parse on its own.
        for line in text.splitlines():
            key = line.removeprefix("| ").partition(" |")[0].strip("`")
            if line.startswith("| ") and key.startswith(parser.COMBINATION_PREFIX) and not parser.region_rows(line):
                raise ValueError(f"{name}: combination row {key} is not an eight-cell row with a known category")
        for cells in parser.region_rows(text):
            key = cells[0].strip("`")
            if not key.startswith(parser.COMBINATION_PREFIX):
                continue
            if key in seen:
                raise ValueError(f"duplicate combination row {key}")
            seen.add(key)
            categories[cells[3].strip("`")] += 1
            settled += cells[3].strip("`") == "gap" and key in decided
    if not categories:
        raise ValueError("no combination region rows")
    return categories, settled


COMBINATION_PROOF_SENTENCE = r"\*\*Combinations by proof\.\*\*.*?= \d+\."
NAMED_COMBINATIONS_HEADING = "#### Unproven combinations, named"


class ProofSplit(NamedTuple):
    real: int
    independent: int
    measured: int
    handwritten: int
    unproven: int
    decided: int
    # Of `handwritten`, the rows whose fixture's cover reads `witness-blocked`.
    blocked: int = 0
    # Of `unproven`, the rows the named table leaves unproven by the user's ruling.
    ruled: int = 0
    # Of `handwritten`, the rows no measured crozier branch joins both features of, which
    # rest on their fixture apart from real-specification co-occurrence.
    together: int = 0

    @property
    def classes(self) -> tuple[int, ...]:
        """The six classes that sum to every selected combination."""
        return (self.real, self.independent, self.measured, self.handwritten, self.unproven, self.decided)


def witness_blocked_keys(root: Path) -> set[str]:
    """Combination keys a hand-written fixture's feature-level cover reads `witness-blocked` for.

    Raises ValueError when any `evidence.toml` breaks its contract, so invalid evidence
    never moves the hand-written subtotal.
    """
    gate = reader("handwritten-fixtures.py")
    keys = set()
    for path in sorted((root / gate.HANDWRITTEN).glob("*/evidence.toml")):
        fixture, failures = gate.read_evidence(path.parent)
        if failures or fixture is None:
            raise ValueError("; ".join(failures) or f"{path}: unreadable evidence")
        keys |= {cover.key for cover in fixture.covers if cover.verdict == "witness-blocked" and cover.arm is None}
    return keys


def user_ruled_combinations(root: Path) -> set[str]:
    """Keys the `Unproven combinations, named` table leaves unproven by the user's ruling.

    The gate (`finished_state_failures`) holds the reason's form; this only counts it.
    """
    text = (root / "docs/openapi-surface-coverage.md").read_text(encoding="utf-8")
    if NAMED_COMBINATIONS_HEADING not in text:
        return set()
    body = text.split(NAMED_COMBINATIONS_HEADING, 1)[1].split("\n#", 1)[0]
    return set(re.findall(r"^\| `(combo-[^`]+)` \| [^|]+ \| `?user ruling`? — ", body, re.M))


def combination_proofs(root: Path) -> ProofSplit:
    """Split the combination rows by the proof each rests on.

    A `golden` row is a real-specification byte-match only when the reach ledger
    names a golden-only witness for it and reports every interaction site reached;
    an independent row is counted apart only with its explicit audit class.
    Co-occurrence alone, an open search, no witness, no ledger row or an
    unreached interaction site is unproven. A `limitations` row and an undecided
    `UNREACHABLE` gap rest on a committed measurement of non-generation; a gap the
    shared table decides is neither proven nor unproven; every other gap is unproven.
    """
    parser = reader()
    decided = decided_keys(root)
    surface = root / "docs/openapi-surface"
    try:
        ledger = {
            reach.key: reach for _rank, reach in reader("golden-reach.py").read_ledger(surface / "golden-reach.tsv")
        }
    except SystemExit as error:
        raise ValueError(str(error)) from error
    blocked = witness_blocked_keys(root)
    ruled = user_ruled_combinations(root)
    audit, failures = reader("golden-reach.py").read_cooccurrence(surface / "combination-cooccurrence.tsv")
    if failures:
        raise ValueError("; ".join(failures))
    try:
        table = reader("golden-reach.py").read_sites_table(surface / "golden-reach-sites.tsv")
    except SystemExit as error:
        raise ValueError(str(error)) from error
    split: Counter[str] = Counter()
    for name in parser.region_files(root / "docs/openapi-surface-coverage.md"):
        for cells in parser.region_rows((surface / name).read_text(encoding="utf-8")):
            key = cells[0].strip("`")
            if not key.startswith(parser.COMBINATION_PREFIX):
                continue
            category = cells[3].strip("`")
            settlement = cells[7].lstrip("`*").split(" ", 1)[0].strip("`*—")
            reach = ledger.get(key)
            proof = audit.get(key)
            # Co-occurrence alone establishes neither interaction nor independence.
            # An open search stays unproven even if its old region row still says golden.
            if (proof is not None and proof.proof_class == "open") or (
                category == "golden"
                and key in table
                and table[key].cooccurrence
                and (proof is None or proof.proof_class is None)
            ):
                split["unproven"] += 1
                continue
            if proof is not None and proof.proof_class == "independent":
                # Its three-document proof replaces the historical category;
                # it needs no registered interaction witness when no branch joins the features.
                valid_shape = key in table and table[key].cooccurrence and category in {"golden", "handwritten"}
                split["independent" if valid_shape else "unproven"] += 1
                continue
            match category:
                case "golden" if reach is not None and reach.witnesses and reach.sites and not reach.unreached_sites:
                    split["real"] += 1
                case "golden":
                    split["unproven"] += 1
                case "handwritten":
                    split["handwritten"] += 1
                    split["blocked"] += key in blocked
                    split["together"] += key in table and table[key].cooccurrence
                case "limitations":
                    split["measured"] += 1
                case _ if key in decided:
                    split["decided"] += 1
                case _ if settlement == Settlement.UNREACHABLE:
                    split["measured"] += 1
                case _:
                    split["unproven"] += 1
                    split["ruled"] += key in ruled
    return ProofSplit(*(split[field] for field in ProofSplit._fields))


def restate_combinations(root: Path, text: str) -> str:
    """Restate only the combination sentences; category vocabulary comes from rows."""
    categories, decided = combination_categories(root)
    parts = [f"{count} are `{category}`" for category, count in sorted(categories.items())]
    counts = ", ".join(parts[:-1]) + " and " + parts[-1] if len(parts) > 1 else parts[0]
    text = substitute(
        text,
        COMBINATION_SENTENCE,
        f"**Feature combinations are counted apart.** {sum(categories.values())} combinations are selected\n"
        f"([the list](openapi-surface/combinations.md)): {counts}.\n"
        f"{decided} of the `gap` ones {'is' if decided == 1 else 'are'} decided output-insensitive in\n"
        "[the shared table](openapi-surface/output-insensitive.tsv), neither proven nor unproven.",
    )
    split = combination_proofs(root)
    return substitute(
        text,
        COMBINATION_PROOF_SENTENCE,
        "**Combinations by proof.** A combination is proven only where its handling is checked against the certified pair,\n"
        "at an interaction branch or with source-checked independent feature controls. `finished_state_failures` in\n"
        "[the census suite](../tools/surface-census/tests/surface_census_test.py) validates the recorded evidence, with\n"
        "[the hand-written fixture format](openapi-surface/handwritten/AGENTS.md) it reads.\n"
        f"**{split.real}** are byte-matched against a registered real specification at their\n"
        f"interaction branch, **{split.independent}** "
        f"{'has' if split.independent == 1 else 'have'} independent handling, checked against the source,\n"
        "instrumented feature-only controls and fresh certified trees\n"
        "([the audit](openapi-surface/combination-cooccurrence.tsv)), "
        f"**{split.measured}** {'is' if split.measured == 1 else 'are'} compared against a committed measurement of\n"
        f"non-generation, **{split.handwritten}** rest on a hand-written fixture "
        f"({split.blocked} of them witness-blocked, {split.together} of them co-occurrences proven on the "
        f"fixture), **{split.unproven}** "
        f"{'remains' if split.unproven == 1 else 'remain'}\nopen (unproven) "
        f"({split.ruled} left unproven by the user's ruling), and **{split.decided}** "
        f"{'is' if split.decided == 1 else 'are'} decided output-insensitive: "
        f"{' + '.join(map(str, split.classes))} = {sum(split.classes)}.",
    )


def combination_headline_failures(root: Path) -> list[str]:
    """Require the whole category/count mapping, including the total and grammar."""
    text = (root / "docs/openapi-surface-coverage.md").read_text(encoding="utf-8")
    expected = restate_combinations(root, text)
    return [] if text == expected else ["combination headline differs from the complete region category counts"]


AUTHORED_TIER_HEADER = ("schema_version", "case", "tier", "keys", "source", "sha256", "search")


class AuthoredTier(StrEnum):
    HANDWRITTEN = "handwritten"
    OPEN = "open"


class AuthoredEvidence(NamedTuple):
    case: str
    tier: AuthoredTier
    keys: tuple[str, ...]
    source: Path
    sha256: str
    search: str


def region_keys(root: Path) -> frozenset[str]:
    """Every key the region tables declare: the inventory an authored case may cite."""
    parser = reader()
    return frozenset(
        cells[0].strip("`")
        for region in parser.region_files(root / "docs/openapi-surface-coverage.md")
        for cells in parser.region_rows((root / "docs/openapi-surface" / region).read_text(encoding="utf-8"))
    )


def authored_key_refusal(keys: tuple[str, ...], inventory: frozenset[str]) -> str | None:
    """Why one row's `keys` cell cannot be counted, or None when every key is a real, distinct row.

    A tier total counts the case, and the open-combination table renders it under
    each key, so an empty, repeated or undeclared key would move a total with no
    proof row behind it.
    """
    if any(not key for key in keys):
        return "carry an empty key (a stray `;`)"
    if len(set(keys)) != len(keys):
        return "repeat a key"
    unknown = sorted(set(keys) - inventory)
    if unknown:
        return f"name {', '.join(f'`{key}`' for key in unknown)}, which no region table declares"
    return None


def authored_evidence(root: Path) -> list[AuthoredEvidence] | None:
    """Validate the versioned evidence inventory before using any row."""
    path = root / "docs/openapi-surface/authored-probes/evidence-tiers.tsv"
    if not path.exists():
        return None
    with path.open(encoding="utf-8", newline="") as stream:
        records = csv.DictReader(stream, delimiter="\t")
        if tuple(records.fieldnames or ()) != AUTHORED_TIER_HEADER:
            raise ValueError(f"{path}: expected the version-1 authored tier columns")
        result = []
        seen = set()
        inventory = region_keys(root)
        for row in records:
            if None in row or any(not isinstance(row.get(key), str) or not row[key] for key in AUTHORED_TIER_HEADER):
                raise ValueError(f"{path}: incomplete authored tier row")
            name = row["case"]
            if row["schema_version"] != "1" or row["tier"] not in {tier.value for tier in AuthoredTier} or name in seen:
                raise ValueError(f"{path}: invalid version, tier or duplicate case {name}")
            relative = Path(row["source"])
            if relative.is_absolute() or ".." in relative.parts or "\\" in row["source"] or ":" in row["source"]:
                raise ValueError(f"{path}: {name} source must stay inside the repository")
            source = root / relative
            if not source.is_file() or hashlib.sha256(source.read_bytes()).hexdigest() != row["sha256"]:
                raise ValueError(f"{path}: {name} source is missing or its SHA-256 drifted")
            seen.add(name)
            keys = tuple(row["keys"].split(";"))
            refused = authored_key_refusal(keys, inventory)
            if refused:
                raise ValueError(f"{path}: {name} keys `{row['keys']}` {refused}")
            result.append(
                AuthoredEvidence(
                    name,
                    AuthoredTier(row["tier"]),
                    keys,
                    relative,
                    row["sha256"],
                    row["search"],
                )
            )
        return result


def authored_tier_counts(root: Path) -> Counter[AuthoredTier] | None:
    records = authored_evidence(root)
    return None if records is None else Counter(record.tier for record in records)


def restate_authored_tiers(root: Path, text: str) -> str:
    counts = authored_tier_counts(root)
    if counts is None:
        return text
    statement = (
        f"- **Authored-probe evidence tiers ({counts.total()} decided, 0 undecided):** "
        f"{counts[AuthoredTier.HANDWRITTEN]} naming cases now have hand-written covers; "
        f"{counts[AuthoredTier.OPEN]} combination cases remain explicitly **open and unproven** under "
        "`exhausted-combination-fallback`. The [versioned matrix](openapi-surface/authored-probes/evidence-tiers.tsv) "
        "names each case, its source hash, census keys and decided tier. The "
        "[bounded search](openapi-surface/witness-search-ledger-remainders/README.md#authored-verdicts) "
        "lists the missing populations and every unscreened candidate. Restoring those populations "
        "and completing the exact-trigger and certified screens would finish the open searches."
    )
    rendered, count = re.subn(
        r"- \*\*Authored-probe (?:gaps|evidence tiers).*?(?=\n\nWhere crozier)",
        lambda _: statement,
        text,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError("missing authored tier statement")
    return rendered


LEDGER_REMAINDERS_REASON = (
    "`search incomplete` — [bounded search](openapi-surface/witness-search-ledger-remainders/README.md#authored-verdicts); "
    "outstanding candidates: [named census](openapi-surface/witness-search-ledger-remainders/census.tsv)"
)
POPULATION_RECORD = Path("docs/openapi-surface/witness-search-combination-populations")
POPULATION_REASON = (
    "`search incomplete` — [bounded search](openapi-surface/witness-search-combination-populations/README.md#verdicts); "
    "outstanding candidates: [named census](openapi-surface/witness-search-combination-populations/screen.tsv)"
)
# The search records an authored combination gap cites: a row citing either has its declaration count restated.
GAP_SEARCH_RECORDS = ("witness-search-ledger-remainders/", "witness-search-combination-populations/")
# A key the population screen's README reads `exhausted` (manager ruling a17 of the spec-pool search): every candidate
# settled, so it is unproven for want of any real witness rather than for an unfinished search.
POPULATION_EXHAUSTED_REASON = (
    "`search exhausted` — [exhausted search](openapi-surface/witness-search-combination-populations/README.md#verdicts); "
    "every candidate settled: [named census](openapi-surface/witness-search-combination-populations/screen.tsv)"
)
# A key it reads `witness`: a registered corpus row declares the whole combination and byte-matches it, and the region row
# stays `gap` only because no golden run reaches an interaction arm of it.
POPULATION_WITNESS_REASON = (
    "`registered witness` — [byte-matching corpus row](openapi-surface/witness-search-combination-populations/README.md"
    "#verdicts), no interaction arm reached; every candidate settled: [named census](openapi-surface/"
    "witness-search-combination-populations/screen.tsv)"
)


class PopulationVerdict(StrEnum):
    """What the population record's README reads of one key's search."""

    SEARCH_INCOMPLETE = "search-incomplete"
    EXHAUSTED = "exhausted"
    WITNESS = "witness"


POPULATION_REASONS = {
    PopulationVerdict.SEARCH_INCOMPLETE: POPULATION_REASON,
    PopulationVerdict.EXHAUSTED: POPULATION_EXHAUSTED_REASON,
    PopulationVerdict.WITNESS: POPULATION_WITNESS_REASON,
}


def population_screen() -> ModuleType:
    """`tools/witness-search/population_screen.py`, the one reader of the population screen table."""
    path = REPO / "tools/witness-search/population_screen.py"
    spec = importlib.util.spec_from_file_location("restate_population_screen", path)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def open_combination_search(root: Path, keys: set[str]) -> dict[str, str]:
    """The search reason each authored open combination cites, checked against its record.

    Once the population screen's table is committed, each key's candidate count is
    read from it through its reader, and the record's README must state that count
    on the key's verdict line; the line's verdict picks the reason, `search exhausted`,
    `registered witness` or `search incomplete`. Before then the ledger-remainders record is cited.
    """
    table = root / POPULATION_RECORD / "screen.tsv"
    if not table.is_file():
        return dict.fromkeys(keys, LEDGER_REMAINDERS_REASON)
    screen = population_screen()
    counts = screen.pending_counts(screen.read_screen(table))
    readme = (root / POPULATION_RECORD / "README.md").read_text(encoding="utf-8")
    reasons = {}
    for key in sorted(keys):
        stated = re.search(rf"^\| `{re.escape(key)}` \| `({'|'.join(PopulationVerdict)})` \| (\d+) \|", readme, re.M)
        if stated is None or int(stated.group(2)) != counts[key]:
            raise ValueError(
                f"{POPULATION_RECORD}/README.md: {key} states {stated.group(2) if stated else 'no'} candidates, and "
                f"screen.tsv holds {counts[key]} certified-screen-pending; restate the README from the table"
            )
        reasons[key] = POPULATION_REASONS[PopulationVerdict(stated.group(1))]
    return reasons


def restate_open_combinations(root: Path, text: str) -> str:
    """Name authored open combinations without changing another row's reason."""
    records = authored_evidence(root)
    if records is None:
        return text
    owned = {key for record in records if record.tier == AuthoredTier.OPEN for key in record.keys}
    heading = "#### Unproven combinations, named"
    before, separator, tail = text.partition(heading)
    if not separator:
        raise ValueError("missing unproven combination section")
    section, next_heading, after = tail.partition("\n#### ")
    header = "| key | region | why it is unproven |\n|---|---|---|\n"
    prefix, table, remainder = section.partition(header)
    if not table:
        raise ValueError("missing unproven combination table")
    existing = {}
    for line in remainder.splitlines():
        cells = line.split("|")
        if len(cells) == 5:
            existing[cells[1].strip(" `")] = cells[3].strip()
    named = []
    decided = decided_keys(root)
    parser = reader()
    for region in parser.region_files(root / "docs/openapi-surface-coverage.md"):
        for cells in parser.region_rows((root / "docs/openapi-surface" / region).read_text(encoding="utf-8")):
            key = cells[0].strip("`")
            if not key.startswith("combo-") or cells[3].strip("`") != "gap" or key in decided:
                continue
            named.append((key, Path(region).stem, "" if key in owned else existing.get(key, "`not searched`")))
    if any(not reason for _key, _region, reason in named):
        searched = open_combination_search(root, {key for key, _region, reason in named if not reason})
        named = [(key, region, reason or searched[key]) for key, region, reason in named]
    rendered = "".join(f"| `{key}` | `{region}` | {reason} |\n" for key, region, reason in sorted(named))
    return before + separator + prefix + header + rendered + "\n" + next_heading + after


def restate(root: Path) -> str:
    """Derive tables from category rows and the committed blind-spot measurement."""
    index = root / "docs/openapi-surface-coverage.md"
    text = restate_open_combinations(
        root, restate_authored_tiers(root, restate_combinations(root, index.read_text(encoding="utf-8")))
    )
    acquired, registered, golden_sources = source_counts(root)
    text = substitute(
        text,
        r"  acquires \d+ sources.*?evidence only\.",
        f"  acquires {acquired} sources. The walk reads the\n"
        f"  **{registered}** registered sources, of which **{golden_sources}** carry a committed golden; "
        f"the {acquired - registered}\n  others carry none and are acquisition evidence only.",
    )
    parser = reader()
    reach_reader = reader("golden-reach.py")
    decided = decided_keys(root)
    entries: dict[str, CategoryRow] = {}
    golden_combinations: set[str] = set()
    counts: dict[str, Totals] = {}
    locations: Counter[str] = Counter()
    gaps: dict[str, list[str]] = {name: [] for name in SETTLEMENTS}
    for name in parser.region_files(index):
        region = Path(name).stem
        region_text = (index.parent / "openapi-surface" / name).read_text(encoding="utf-8")
        candidates = [
            line
            for line in region_text.splitlines()
            if re.match(r"^\| [^|]+ \| (?:both|3\.[01](?:\.x)?|OAS[^|]*) \|", line)
        ]
        rows = parser.region_rows(region_text)
        if len(candidates) != len(rows):
            raise ValueError(f"{name}: malformed category row")
        for row in rows:
            if row[0].strip("`").startswith(parser.COMBINATION_PREFIX) and row[3].strip("`") == "golden":
                key = row[0].strip("`")
                if key in golden_combinations:
                    raise ValueError(f"duplicate category row: {key}")
                golden_combinations.add(key)
        rows = [row for row in rows if not row[0].strip("`").startswith(parser.COMBINATION_PREFIX)]
        categories = Counter(row[3].strip("`") for row in rows)
        locations.update(row[2] for row in rows)
        settlements: Counter[str] = Counter()
        for cells in rows:
            key = cells[0].strip("`")
            if key in entries:
                raise ValueError(f"duplicate category row: {key}")
            entries[key] = CategoryRow(region, key, cells[3].strip("`"), cells[4], cells[5], cells[6], cells[7])
            if cells[3].strip("`") == "gap":
                settlement = cells[7].lstrip("`*").split(" ", 1)[0].strip("`*—")
                if settlement not in gaps:
                    raise ValueError(f"{key}: unknown settlement {settlement}")
                gaps[settlement].append(key)
                settlements[settlement] += 1
        counts[region] = Totals(
            len(rows),
            *[categories[c] for c in parser.CATEGORIES],
            *[settlements[s] for s in SETTLEMENTS],
        )
    totals = Totals(*(sum(column) for column in zip(*counts.values(), strict=True)))
    for region, numbers in counts.items():
        text = substitute(
            text,
            rf"^\| \[`{re.escape(region)}`\][^\n]+$",
            f"| [`{region}`](openapi-surface/{region}.md) | " + " | ".join(map(str, numbers)) + " |",
        )
    text = substitute(
        text, r"^\| \*\*total\*\* \|[^\n]+$", "| **total** | " + " | ".join(f"**{n}**" for n in totals) + " |"
    )
    total, golden, limitations, handwritten, gap, fixture, probe, unreachable = totals
    verdicts = Counter(
        match.group(1)
        for entry in entries.values()
        if entry.category == "handwritten" and (match := re.search(r"search: ([a-z-]+)", entry.evidence))
    )
    text = substitute(
        text,
        r"Of the `handwritten` rows,\s+\d+ have a search record",
        f"Of the `handwritten` rows,\n  {verdicts['exhausted']} have a search record",
    )
    text = substitute(
        text, r"\d+ read `search-incomplete`\.", f"{verdicts['search-incomplete']} read `search-incomplete`."
    )
    text = substitute(text, r"The \d+ rows carry \d+ distinct", f"The {total} rows carry {total} distinct")
    shared_locations = sum(count > 1 for count in locations.values())
    text = substitute(
        text,
        r"(?:Fifteen|Eighteen|\d+) spec\s+locations carry more than one row",
        f"{shared_locations} spec\nlocations carry more than one row",
    )
    text = substitute(
        text,
        r"(What the census still cannot enumerate\.\*\* The )\d+ features",
        f"What the census still cannot enumerate.** The {total} features",
    )
    text = substitute(
        text, r"bring it to \*\*\d+\*\*, the\s+walk's count above", f"bring it to **{total}**, the\nwalk's count above"
    )
    # A `gap` row the shared table decides at `-` leaves the unproven and
    # committed-proof counts for its own; its region tallies keep the category.
    settled = {key for key, entry in entries.items() if entry.category == "gap" and key in decided}
    fixture -= len(settled & set(gaps["FIXTURE"]))
    unreachable_open = unreachable - len(settled & set(gaps["UNREACHABLE"]))
    gaps["FIXTURE"] = [key for key in gaps["FIXTURE"] if key not in settled]
    text = substitute(
        text,
        r"The walk enumerated \*\*\d+\*\* features.*?`UNREACHABLE`\.",
        f"The walk enumerated **{total}** features and landed each in exactly one category:\n"
        f"**{golden}** `golden`, **{limitations}** `limitations`, **{handwritten}** `handwritten`, **{gap}** `gap`. "
        f"The `gap` column splits by\nsettlement class into **{fixture}** `FIXTURE`, **{probe}** `PROBE` and **{unreachable}** `UNREACHABLE`.",
    )
    if JOIN_HEADER not in text:
        raise ValueError("the committed blind-spot table is missing")
    spots = read_blind_spots(root)
    text = restate_tier_join(text, spots)
    blind = {path: spots.printed(path) for path in spots.files}
    ranked: list[Ranked] = []
    pointing: Counter[str] = Counter()
    for key in gaps["FIXTURE"]:
        entry = entries[key]
        region = entry.region
        sites = [
            (path, int(n)) for path, n in re.findall(rf"({SOURCE})`?(?!:\d)[^0-9A-Za-z]{{0,14}}(\d+)", entry.sites)
        ]
        if sorted(path for path, _count in sites) != sorted(re.findall(SOURCE, entry.sites.partition(" — ")[0])):
            raise ValueError(f"{key}: crozier sites has an unmeasured source file")
        if not sites and not entry.sites.lstrip("`").startswith("none"):
            raise ValueError(f"{key}: crozier sites has no measured count")
        missing = [path for path, _n in sites if path not in blind]
        if missing:
            raise ValueError(f"{key}: no committed blind-spot measurement for {missing}")
        artifacts = [name for name in ARTIFACTS if re.search(r"(?<![\w])" + re.escape(name), entry.artifacts)]
        if not artifacts:
            raise ValueError(f"{key}: artifact cell names none of {ARTIFACTS}")
        witness = re.search(r":\s*(\d+) declarations", entry.evidence)
        if witness is None:
            raise ValueError(f"{key}: evidence has no measured declaration count")
        score = Score(sum(n for _p, n in sites), sum(blind[p] for p, _n in sites), len(artifacts), int(witness[1]))
        pointing.update({path for path, _n in sites})
        own = ", ".join(f"`{path}` {n}" for path, n in sites) or "none"
        reach = ", ".join(f"`{path}` {blind[path]}" for path, _n in sites) or "none"
        row = (
            f"[`{key}`](openapi-surface/{region}.md) | `{region}` | **{score.sites}** ({own}) | "
            f"**{score.blind}** ({reach}) | **{score.artifacts}** ({', '.join(artifacts)}) | **{score.witnesses}** |"
        )
        ranked.append(
            Ranked((score.sites, -score.blind, -score.artifacts, -score.witnesses, key), row, score, bool(sites))
        )
    ranked.sort()
    table = "| # | key | region | 1. crozier sites | 2. blind spots | 3. artifacts | 4. witnesses |\n|---|---|---|---|---|---|---|\n"
    table += "\n".join(f"| {rank} | {row}" for rank, (_order, row, _score, _has_file) in enumerate(ranked, 1))
    text = substitute(
        text,
        r"^\| # \| key \| region \| 1\. crozier sites[^\n]*\n\|---[^\n]*\n(?:\|[^\n]*\n)*",
        table.rstrip("\n") + "\n",
    )
    text = substitute(text, r"All \d+ `FIXTURE` gaps", f"All {fixture} `FIXTURE` gaps")
    zero_witness = sum(score.witnesses == 0 for _order, _row, score, _has_file in ranked)
    text = substitute(
        text,
        r"(?:\d+ of the \d+ score zero|no ranked witnesses remain)",
        f"{zero_witness} of the {fixture} score zero" if fixture else "no ranked witnesses remain",
    )
    no_file = sum(not entry.has_file for entry in ranked)
    no_blind = sum(entry.score.blind == 0 for entry in ranked)
    values = sorted(score.blind for _order, _row, score, _has_file in ranked)
    median = (values[(len(values) - 1) // 2] + values[len(values) // 2]) // 2 if values else None
    if median is None:
        narrative = "The ranked backlog is empty.\n"
    else:
        named = ", ".join(f"{n} entries name `{path}`" for path, n in sorted(pointing.items()))
        narrative = (
            f"**The median blind-spot count of this list is {median}** — {named}. "
            f"{no_file} of the {fixture} entries name no `src/` file at all. "
            f"{no_blind} of the {fixture} ranked entries reach no blind region. "
            "The table follows the five criteria above.\n"
        )
    text = substitute(
        text,
        r"(?:\*\*The median blind-spot count of this list is \d+\*\*|The ranked backlog is empty\.).*?(?=\n\| # \| key)",
        narrative,
    )
    lines = []
    in_join = False
    for line in text.splitlines():
        if line == JOIN_HEADER:
            in_join = True
        elif line.startswith(JOIN_END):
            in_join = False
        match = re.match(rf"^\| `({SOURCE})` \|", line)
        if in_join and match:
            cells = line.split("|")
            cells[4] = f" {pointing[match[1]]} (ranked `FIXTURE` gaps) " if pointing[match[1]] else " none "
            cells[5] = re.sub(
                r"(?:Seven|\d+) (?:named example|ranked feature) gaps point here;",
                f"{pointing[match[1]]} ranked feature gaps point here;",
                cells[5],
            )
            line = "|".join(cells)
        lines.append(line)
    text = "\n".join(lines) + "\n"
    unranked = sorted((spots.printed(path), path) for path in spots.files if not pointing[path])
    if len(unranked) >= 2:
        (second, runner_up), (first, largest) = unranked[-2:]
        text = substitute(
            text,
            rf"`{SOURCE}` and `{SOURCE}`,\s+together [\d,]+ of the block's [\d,]+ printed regions",
            f"`{runner_up}` and `{largest}`,\ntogether {first + second:,} of the block's "
            f"{sum(blind.values()):,} printed regions",
        )
    sources = (
        ", ".join(f"{n} gaps point at `{path}`" for path, n in sorted(pointing.items())) or "no ranked gaps remain"
    )
    text = substitute(
        text,
        r"\*\*Where the two backlogs agree\.\*\*.*?(?=\n\n\*\*Where they do not)",
        f"**Where the two backlogs agree.** {sources}. Criterion 2 reads the committed printed counts above; "
        "per-arm proof and refusal measurements remain independent of the feature backlog.",
    )
    # Only feature totals change here. Arm measurements remain golden-reach's.
    surface = index.parent / "openapi-surface"
    ledger: dict[str, Reach] = {}
    with (surface / "golden-reach.tsv").open(encoding="utf-8", newline="") as handle:
        records = csv.DictReader((line for line in handle if not line.startswith("#")), delimiter="\t")
        if not records.fieldnames or not {"key", "witnesses", "unreached_sites"}.issubset(records.fieldnames):
            raise ValueError("golden-reach.tsv: missing key/witnesses header")
        for row in records:
            if None in row or any(value is None for value in row.values()) or not row["key"]:
                raise ValueError("golden-reach.tsv: incomplete record")
            if row["key"] in ledger:
                raise ValueError(f"golden-reach.tsv: duplicate key {row['key']}")
            if not row["unreached_sites"].isascii() or not row["unreached_sites"].isdigit():
                raise ValueError(f"golden-reach.tsv: invalid unreached_sites for {row['key']}")
            ledger[row["key"]] = Reach("" if row["witnesses"] == "-" else row["witnesses"], int(row["unreached_sites"]))
    golden_keys = {key for key, entry in entries.items() if entry.category == "golden"}
    try:
        listed = set(reach_reader.read_sites_table(surface / "golden-reach-sites.tsv"))
    except SystemExit as error:
        raise ValueError(str(error)) from error
    measured_combinations = {
        key for key in reach_reader.measured_rows(surface, listed) if key.startswith(parser.COMBINATION_PREFIX)
    }
    validate_reach_population(set(ledger), golden_keys, golden_combinations | measured_combinations)
    # The ranking's tie count is every ledger row reaching all its sites, combination rows included.
    reaching = sum(reach.unreached_sites == 0 for reach in ledger.values())
    ledger = {key: reach for key, reach in ledger.items() if key in golden_keys}
    one = [
        f"| `{key}` | `{entries[key].region}` | `{reach.witnesses}` |"
        for key, reach in ledger.items()
        if reach.witnesses and "," not in reach.witnesses
    ]
    thin_heading = "#### Rows resting on one document"
    if text.count(thin_heading) != 1:
        raise ValueError("missing one-document witness section")
    before, _, remaining = text.partition(thin_heading)
    section, following, tail = remaining.partition("\n#### ")
    section = substitute(
        section,
        r"\*\*\d+\*\* golden rows rest on one document",
        f"**{len(one)}** golden rows rest on one document",
    )
    header = "| key | region | only golden-only witness |\n|---|---|---|\n"
    section = substitute(section, re.escape(header) + r"(?:\|[^\n]*\|\n)*", header + "".join(f"{row}\n" for row in one))
    text = before + thin_heading + section + following + tail
    text = substitute(
        text,
        r"\*\*\d+\*\* golden rows reach every handling site",
        f"**{reaching}** golden rows reach every handling site",
    )
    heading = "#### Golden rows resting only on residual goldens"
    if heading not in text:
        raise ValueError("missing residual-golden section")
    residual_section = text.partition(heading)[2].split("\n#", 1)[0]
    residual_rows = [line for line in residual_section.splitlines() if line.startswith("| `")]
    if any(
        len(line.split("|")) != 6 or not re.search(r"\| `(?:open gap|byte-matched|split)` \|$", line)
        for line in residual_rows
    ):
        raise ValueError("malformed residual-golden row")
    residual_keys = [line.split("|")[1].strip().strip("`") for line in residual_rows]
    if len(set(residual_keys)) != len(residual_keys):
        raise ValueError("duplicate residual-golden key")
    if any(key not in entries or entries[key].category != "golden" for key in residual_keys):
        raise ValueError("residual-golden key is not a golden category row")
    residual = set(re.findall(r"^\| `([^`]+)` \|[^\n]*\| `open gap` \|$", residual_section, re.M))
    witnessless = {key for key, entry in entries.items() if entry.category == "golden" and not ledger[key].witnesses}
    if set(residual_keys) & witnessless:
        raise ValueError("residual-golden and witnessless populations overlap")
    spec = importlib.util.spec_from_file_location(
        "coverage_handwritten", Path(__file__).with_name("handwritten-fixtures.py")
    )
    if spec is None or spec.loader is None:
        raise ValueError("cannot load hand-written proof reader")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    supplements, failures = module.read_residual_proofs(root)
    if failures:
        raise ValueError("; ".join(failures))
    supplemental = {proof.key for proof in supplements}
    if supplemental & (set(residual_keys) | witnessless) or any(
        key not in entries or entries[key].category != "golden" for key in supplemental
    ):
        raise ValueError("supplemental proof must name a separate witnessed golden row")
    weak = handwritten + len(supplemental)
    header = "| key | fixture | byte-matched file | proof | real-CLI journey |\n|---|---|---|---|---|\n"
    table = "\n".join(
        f"| `{proof.key}` | `{proof.fixture}` | `{proof.file}` | `{proof.mode}` | `{proof.test}` |"
        for proof in supplements
    )
    if supplements:
        text = substitute(text, re.escape(header) + r"(?:\|[^\n]*\|\n)*", header + table + "\n")
    no_witness = len(witnessless)
    real = golden - len(residual) - no_witness - len(supplemental)
    proof = limitations + unreachable_open
    unproven = fixture + len(residual) + no_witness
    text = substitute(
        text,
        r"- \*\*Features no proof covers \(\d+\):\*\*.*?(?=\n- \*\*Output of a proven row)",
        f"- **Features no proof covers ({unproven}):** the unproven `FIXTURE` gaps and residual-only "
        "`golden` rows named in [Unproven features, named](#unproven-features-named).",
    )
    text = substitute(
        text,
        r"Features and arms resting on hand-written fixtures only \(\d+ features,",
        f"Features and arms resting on hand-written fixtures only ({weak} features,",
    )
    text = substitute(
        text,
        r"The walk enumerates \d+ features\. By category,.*?`gap`\.",
        f"The walk enumerates {total} features. By category, {golden} are `golden`, {limitations}\n`limitations`, {handwritten} `handwritten` and {gap} `gap`.",
    )
    text = substitute(text, r"those \d+\nsplit five ways", f"those {total}\nsplit five ways")
    text = substitute(text, r"\*\*\d+ carry byte-match evidence", f"**{real} carry byte-match evidence")
    text = substitute(text, r"\*\*\d+ carry a committed Fern", f"**{proof} carry a committed Fern")
    text = substitute(text, r"\*\*\d+ rest on a hand-written fixture", f"**{weak} rest on a hand-written fixture")
    text = substitute(text, r"They are not among the\s+\d+", f"They are not among the\n  {real}")
    feature_keys = ", ".join(f"`{key}`" for key in sorted(gaps["FIXTURE"]))
    residual_keys = ", ".join(f"`{key}`" for key in sorted(residual))
    feature_text = f"{feature_keys}. " if feature_keys else ""
    residual_verb = "is a `golden` row" if len(residual) == 1 else "are `golden` rows"
    remainder = (
        f"- **{unproven} remain unproven.** {fixture} are the `FIXTURE` `gap` rows. "
        "Their outstanding evidence is recorded in [Unproven features, named](#unproven-features-named). "
        f"{feature_text}{len(residual)} {residual_verb} resting only on residual goldens whose code moves no "
        f"byte-matched file: {residual_keys} "
        "([the attribution](#golden-rows-resting-only-on-residual-goldens)). "
        f"The other {no_witness} are `golden` rows declared only by corpus rows that carry no golden "
        "([the list](#golden-rows-with-no-golden-only-witness))."
    )
    settled_keys = ", ".join(f"`{key}`" for key in sorted(settled))
    decided_text = (
        f"- **{len(settled)} {'is' if len(settled) == 1 else 'are'} decided output-insensitive.** "
        "Deleting the feature leaves both generators' complete trees byte-identical, as "
        "[the shared table](openapi-surface/output-insensitive.tsv) records for the whole key; "
        "such a `gap` row is neither proven nor unproven" + (f": {settled_keys}." if settled else ".")
    )

    def fill(paragraph: str) -> str:
        return textwrap.fill(
            paragraph, width=88, subsequent_indent="  ", break_long_words=False, break_on_hyphens=False
        )

    text = substitute(
        text,
        r"- \*\*\d+ (?:is|are) decided output-insensitive\.\*\*.*?(?=\n- \*\*\d+ remain unproven)",
        fill(decided_text),
    )
    text = substitute(
        text,
        r"- \*\*\d+ remain unproven\.\*\*.*?(?=\n\n\d+ \+)",
        fill(remainder),
    )
    text = substitute(
        text,
        r"^\d+ \+ \d+ \+ \d+ \+ \d+ \+ \d+ = \d+\.$",
        f"{real} + {proof} + {weak} + {len(settled)} + {unproven} = {total}.",
    )
    text = substitute(
        text,
        r"None is among the \d+ features above, and each other `gap` one is named under",
        f"None is among the {total} features above, and each other `gap` one is named under",
    )
    text = substitute(
        text,
        r"(\*\*What the `gap` count means\.\*\*).*?(?=\n### Reconciliation)",
        f"**What the `gap` count means.** {gap} is the number of OpenAPI shapes no committed\n"
        "golden's source declares and no hand-written fixture covers, so no byte\n"
        f"comparison touches them. The gate is green over all {gap} either way, and it\n"
        f"is not a defect count. {unreachable} of them (`UNREACHABLE`) have no position in a\n"
        "generated Python SDK, each proved so by a committed differential pair\n"
        "that crozier is byte-compared against. The other "
        f"{gap - unreachable} need byte-match proof; their current\n"
        "search evidence and outstanding candidates are recorded in\n"
        "[Unproven features, named](#unproven-features-named), ranked in\n"
        "[the ranked backlog](#the-ranked-fixture-backlog).\n\n",
    )
    return text


class SnapshotOrigin(StrEnum):
    VENDORED = "vendored"
    CORPUS = "corpus"


class SnapshotSource(NamedTuple):
    fixture: str
    origin: SnapshotOrigin


class SnapshotCell(NamedTuple):
    selector: str
    fixture: str
    count: int


def document_snapshot(root: Path, payload: object) -> dict[Path, str]:
    """Render census cells from one native JSON walk before writing anything."""
    if (
        not isinstance(payload, dict)
        or not isinstance(payload.get("sources"), list)
        or not isinstance(payload.get("rows"), list)
    ):
        raise ValueError("snapshot needs native census JSON sources and rows")
    sources: dict[str, SnapshotSource] = {}
    for source in payload["sources"]:
        if (
            not isinstance(source, dict)
            or not isinstance(source.get("fixture"), str)
            or not source["fixture"]
            or not isinstance(source.get("origin"), str)
            or source["origin"] not in {"vendored", "corpus"}
        ):
            raise ValueError("invalid snapshot source")
        parsed_source = SnapshotSource(source["fixture"], SnapshotOrigin(source["origin"]))
        if parsed_source.fixture in sources:
            raise ValueError("duplicate snapshot source")
        sources[parsed_source.fixture] = parsed_source
    measured: dict[str, dict[str, int]] = {}
    for row in payload["rows"]:
        if (
            not isinstance(row, dict)
            or not isinstance(row.get("selector"), str)
            or not row["selector"]
            or not isinstance(row.get("fixture"), str)
            or row["fixture"] not in sources
            or type(row.get("count")) is not int
            or row["count"] <= 0
        ):
            raise ValueError("invalid snapshot census row")
        parsed_cell = SnapshotCell(row["selector"], row["fixture"], row["count"])
        counts = measured.setdefault(parsed_cell.selector, {})
        if parsed_cell.fixture in counts:
            raise ValueError("duplicate snapshot census row")
        counts[parsed_cell.fixture] = parsed_cell.count
    if not sources or "openapi.paths" not in measured:
        raise ValueError("snapshot has no registered sources or paths measurement")
    prefixes = {
        "OpenAPI Object": "openapi",
        "Info Object": "info",
        "Contact Object": "info.contact",
        "License Object": "info.license",
        "Server Object": "server",
        "Server Variable Object": "server.variables",
        "Path Item Object": "pathItem",
        "Operation Object": "operation",
        "Tag Object": "tag",
        "External Documentation Object": "externalDocs",
        "Components Object": "components",
        "Reference Object": "reference",
    }
    special = {
        "operation-id-digit-leading-method": "operation.operationId:digit-leading-method",
        "pathitem-ref": "pathItem.$ref",
        "relative-file-ref": "pathItem.$ref:relative-file",
        "nonascii-info-title": "info.title:non-ascii",
        "multi-tagged-operation": "operation.tags:multiple",
        "templated-path-segment": "openapi.paths:templated-key",
        "several-path-template-variables": "openapi.paths:several-template-expressions",
        "path-leading-literal-segment": "openapi.paths:leading-literal-segment",
        "path-template-before-literal-segment": "openapi.paths:template-before-literal-segment",
        "path-all-segments-templated": "openapi.paths:all-segments-templated",
        "operation-id-hyphenated-tag-method": "operation.operationId:hyphenated-tag-method",
        "camel-case-tag-group-and-prefix": "operation.operationId:camel-case-tag-prefix",
        "operation-id-untagged-list-or-set": "operation.operationId:untagged-list-or-set",
    }
    methods = [f"pathItem.{method}" for method in ("get", "put", "post", "delete", "options", "head", "patch", "trace")]
    for key, field in (("missing-operation-id", "operation.operationId"), ("untagged-operation", "operation.tags")):
        measured[key] = {
            name: count
            for name in sources
            if (
                count := sum(measured.get(method, {}).get(name, 0) for method in methods)
                - measured.get(field, {}).get(name, 0)
            )
        }
        special[key] = key
    paths = set(measured["openapi.paths"])
    webhooks = set(measured.get("openapi.webhooks", {}))
    measured["paths-absent"] = dict.fromkeys(sorted(sources.keys() - paths), 1)
    measured["webhooks-without-paths"] = dict.fromkeys(sorted(webhooks - paths), 1)
    ignored: Counter[str] = Counter()
    for selector in (
        "operation.x-fern-ignore",
        "operation.x-crozier-ignore",
        "schema.x-fern-ignore",
        "schema.x-crozier-ignore",
    ):
        ignored.update(measured.get(selector, {}))
    measured["x-fern-or-crozier-ignore"] = dict(ignored)
    extension_selectors = {
        "json-schema-dialect": "openapi.jsonSchemaDialect",
        "webhooks": "openapi.webhooks",
        "info-summary": "info.summary",
        "license-identifier": "info.license.identifier",
        "reference-description": "reference.description",
        "paths-absent": "paths-absent",
        "webhooks-without-paths": "webhooks-without-paths",
        "x-fern-or-crozier-ignore": "x-fern-or-crozier-ignore",
    }
    outputs = {}
    tick = chr(96)
    pair_pattern = tick + r"([^" + tick + r"]+)" + tick + r" \((\d+)\)"
    for name in ("document-paths.md", "oas31-extensions.md"):
        path = root / "docs/openapi-surface" / name
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        for index, line in enumerate(lines):
            cells = line.replace("\\|", "\x00").split("|")
            if len(cells) != 10 or cells[4].strip() != "golden":
                continue
            key, location, evidence = cells[1].strip().strip(tick), cells[3].strip(), cells[5]
            if key.startswith("combo-"):
                continue
            selector = special.get(key) if name == "document-paths.md" else extension_selectors.get(key)
            if (
                selector is None
                and name == "document-paths.md"
                and key
                not in {
                    "non-identifier-operation-id",
                    "duplicate-operation-id",
                    "duplicate-normalized-paths",
                    "server-description-multiword",
                    "operation-id-digit-leading-method",
                }
            ):
                obj, field = re.sub(r" \([^)]*\)$", "", location).split(".", 1)
                selector = prefixes[obj] + "." + field
            if selector is not None:
                counts = measured.get(selector, {})
                pairs = list(re.finditer(pair_pattern, evidence))
                if pairs:
                    selected = counts
                    if key in {
                        "templated-path-segment",
                        "several-path-template-variables",
                        "path-leading-literal-segment",
                        "path-template-before-literal-segment",
                        "path-all-segments-templated",
                    }:
                        selected = dict(
                            sorted(counts.items(), key=lambda item: (-item[1], item[0]))[
                                : 8 if key in {"templated-path-segment", "several-path-template-variables"} else 5
                            ]
                        )
                    listing = ", ".join(f"{tick}{fixture}{tick} ({count})" for fixture, count in selected.items())
                    evidence = evidence[: pairs[0].start()] + listing + evidence[pairs[-1].end() :]
                elif key == "operation-id-digit-leading-method":
                    listing = ", ".join(f"{tick}{fixture}{tick} ({count})" for fixture, count in counts.items())
                    evidence = f" Snapshot census {tick}{selector}{tick}: {listing}. " + evidence.lstrip()
                elif counts and "golden-bearing witnesses: ." in evidence:
                    listing = ", ".join(f"{tick}{fixture}{tick} ({count})" for fixture, count in counts.items())
                    evidence = evidence.replace(
                        "golden-bearing witnesses: .", f"golden-bearing witnesses: {listing}.", 1
                    )
                elif counts:
                    raise ValueError(f"{key}: missing census list in snapshot template")
                evidence = re.sub(
                    r"\d+ declaration sites across \d+ registered golden sources",
                    f"{sum(counts.values())} declaration sites across {len(counts)} registered golden sources",
                    evidence,
                )
            if name == "oas31-extensions.md" and selector is not None:
                evidence = re.sub(
                    r"\d+ declarations across \d+ registered golden sources",
                    f"{sum(counts.values())} declarations across {len(counts)} registered golden sources",
                    evidence,
                )
                if key == "webhooks-without-paths":
                    evidence = re.sub(
                        r"The other \d+ webhook declarers also declare paths",
                        f"The other {len(webhooks & paths)} webhook declarers also declare paths",
                        evidence,
                    )
                if key == "x-fern-or-crozier-ignore":
                    only_fern_operations = not any(
                        measured.get(name)
                        for name in ("operation.x-crozier-ignore", "schema.x-fern-ignore", "schema.x-crozier-ignore")
                    )
                    description = (
                        f"All {sum(ignored.values())} declarations are on operations under the Fern spelling"
                        if only_fern_operations
                        else f"The {sum(ignored.values())} declarations combine the supported ignore extensions"
                    )
                    evidence = re.sub(
                        r"(?:All \d+ declarations are on operations under the Fern spelling|The \d+ declarations combine the supported ignore extensions)",
                        description,
                        evidence,
                    )
                    other_count = sum(
                        sum(measured.get(name, {}).values())
                        for name in ("operation.x-crozier-ignore", "schema.x-fern-ignore", "schema.x-crozier-ignore")
                    )
                    other_description = (
                        "The other three selectors have zero declarations in the registered-source walk"
                        if not other_count
                        else f"The other three selectors carry {other_count} declarations in the registered-source walk"
                    )
                    evidence = re.sub(
                        r"The other three selectors (?:have zero|carry \d+) declarations in the registered-source walk",
                        other_description,
                        evidence,
                    )
            if name == "oas31-extensions.md" and key == "paths-absent":
                evidence = re.sub(
                    r"Of the \d+ registered golden sources, \d+ declare paths",
                    f"Of the {len(sources)} registered golden sources, {len(measured['openapi.paths'])} declare paths",
                    evidence,
                )
            if name == "oas31-extensions.md" and key == "paths-absent":
                evidence = re.sub(
                    r"and the (?:three|\d+) listed here omit it",
                    f"and the {len(counts)} listed here omit it",
                    evidence,
                )
            evidence = (
                re.sub(
                    r"\d+ declarations across \d+ registered sources",
                    f"{sum(counts.values())} declarations across {len(counts)} registered sources",
                    evidence,
                )
                if selector is not None
                else evidence
            )
            if selector is not None:
                evidence = re.sub(r"20\d\d-\d\d-\d\d census", "Snapshot census", evidence)
            cells[5] = evidence
            lines[index] = "|".join(cells).replace("\x00", "\\|")
        text = "".join(lines)
        if name == "document-paths.md":
            digest = hashlib.sha256(
                json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
            ).hexdigest()
            original = sum(source.origin == SnapshotOrigin.VENDORED for source in sources.values())
            pattern = (
                r"\*\*Snapshot digest:\*\* "
                + tick
                + r"[0-9a-f]{64}"
                + tick
                + r", over \*\*\d+\*\* registered golden sources \(\d+ original fixtures, \d+ corpus sources\)"
            )
            replacement = f"**Snapshot digest:** {tick}{digest}{tick}, over **{len(sources)}** registered golden sources ({original} original fixtures, {len(sources) - original} corpus sources)"
            text, count = re.subn(pattern, replacement, text)
            if count != 1:
                raise ValueError("snapshot template needs exactly one digest")
        if name == "document-paths.md":
            gaps = sum(
                1
                for line in lines
                if len(cells := line.replace("\\|", "\x00").split("|")) == 10
                and cells[4].strip() == "gap"
                and not cells[1].strip(" `").startswith("combo-")
            )
            golden_rows = sum(
                1
                for line in lines
                if len(cells := line.replace("\\|", "\x00").split("|")) == 10
                and cells[4].strip() == "golden"
                and not cells[1].strip(" `").startswith("combo-")
            )
            ledger_keys = len(
                dict(
                    re.findall(
                        r"ledger " + tick + r"([^" + tick + r"]+)" + tick + r" — ([^;|*]+?)(?= \||;| \*\*)", text
                    )
                )
            )
            text = re.sub(
                r"document-paths evidence: ok \(\d+ census rows, \d+ ledger keys, \d+ gap rows?\)",
                f"document-paths evidence: ok ({golden_rows} census rows, {ledger_keys} ledger keys, {gaps} gap rows)",
                text,
                count=1,
            )
            text = re.sub(r", taken on \*\*20\d\d-\d\d-\d\d\*\*\.", ", reproduced from native census JSON.", text)
            text = text.replace("is the result of the **2026-10-08** walk", "is the result of the native census walk")
            text = text.replace("re-transcribed whole from that", "generated whole from that")
        outputs[path] = text
    # Newly inventoried authored scenarios use the same native census snapshot;
    # no declaration count is inferred from an authored measurement tree.
    for path in sorted((root / "docs/openapi-surface").glob("*.md")):
        text = outputs.get(path, path.read_text(encoding="utf-8"))
        lines = text.splitlines(keepends=True)
        changed = False
        for index, line in enumerate(lines):
            cells = line.replace("\\|", "\x00").split("|")
            searched = any(record in cells[5] for record in GAP_SEARCH_RECORDS) if len(cells) == 10 else False
            if not searched or cells[4].strip() != "gap":
                continue
            selector = re.search(r"census `([^`]+)`", cells[5])
            if selector is None:
                raise ValueError(f"{path}: authored gap has no census selector")
            counts = measured.get(selector.group(1), {})
            cells[5] = re.sub(
                r"(census `[^`]+`)(?:: \d+ declarations across \d+ registered golden sources)?",
                rf"\1: {sum(counts.values())} declarations across {len(counts)} registered golden sources",
                cells[5],
            )
            lines[index] = "|".join(cells).replace("\x00", "\\|")
            changed = True
        if changed:
            outputs[path] = "".join(lines)
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=REPO)
    parser.add_argument("--write", action="store_true", help="write the derived tables; otherwise check for drift")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--combinations-only", action="store_true", help="restate only the combination sentence")
    modes.add_argument(
        "--snapshot-json", type=Path, help="restate document snapshot from native surface-census --json output"
    )
    modes.add_argument(
        "--blind-spots-from",
        type=Path,
        metavar="DIR",
        help="first hold (or with --write, rewrite) the blind-spot record to the `just fixtures-coverage` exports in DIR",
    )
    args = parser.parse_args()
    path = args.repo_root / "docs/openapi-surface-coverage.md"
    try:
        if args.blind_spots_from is not None:
            record = args.repo_root / BLIND_SPOTS
            measured = render_blind_spots(measured_blind_spots(args.repo_root, args.blind_spots_from))
            if not record.is_file() or measured != record.read_text(encoding="utf-8"):
                if not args.write:
                    raise ValueError(
                        f"{BLIND_SPOTS.as_posix()} is not the blind spots of {args.blind_spots_from}; rerun with --write"
                    )
                record.write_text(measured, encoding="utf-8", newline="\n")
        if args.snapshot_json is not None:
            outputs = document_snapshot(args.repo_root, json.loads(args.snapshot_json.read_text(encoding="utf-8")))
            for target, content in outputs.items():
                if content != target.read_text(encoding="utf-8"):
                    if not args.write:
                        raise ValueError("document snapshot differs; rerun with --write")
                    target.write_text(content, encoding="utf-8", newline="\n")
            return 0
        result = (
            restate_combinations(args.repo_root, path.read_text(encoding="utf-8"))
            if args.combinations_only
            else restate(args.repo_root)
        )
        if result != path.read_text(encoding="utf-8"):
            if not args.write:
                raise ValueError("derived tables differ; run tools/surface-census/restate-coverage.py --write")
            path.write_text(result, encoding="utf-8", newline="\n")
    except (OSError, ValueError, KeyError) as error:
        print(f"coverage-restatement: {error}; repair the named input and rerun", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
