#!/usr/bin/env python3
"""`just spec-pool-coverage`: what each downloaded spec exercises that no baseline golden does.

The record is `docs/openapi-surface/spec-pool-coverage/`, and this script is its one
source. It re-takes `specs.tsv` and `items.tsv` from the stored specs and writes the
README from those two tables; it runs crozier, never Fern. An *item* is new when no
golden of corpus rows up to 7313 has it:

* `feature`: a selector of `openapi-surface-census.py`, tracked combinations included,
  read through that script's own walk;
* `pair`: two features one object of the spec declares together;
* `path`: a region of `src/{ir,emit,refs,openapi,naming}.rs` an instrumented crozier
  executes while generating the spec, in either enum mode. Regions move with every
  edit, so they are counted and never listed.

Vendor `x-` extensions other than Fern's and crozier's, and custom `format`, `type`
and `scheme` values, are not features.

Four committed files are read, the last two kept by hand: `specs.tsv` for which specs
the record covers (its `sha256` and `document`), the population's `settlement.tsv`,
which must name each of them, `fern-verdicts.tsv` (what Fern did with each spec it was
run on, and the task that registers it) and `release-copies.tsv` (a release copy of an
API, and the copy whose generator paths were read for it).

Readings are kept under `--readings`, keyed by the census script or crozier `src/` they
were taken with and by the digest of the document, so only what changed is measured
again. Measuring the generator paths of everything takes about an hour and holds the
host's instrumented-measurement lock.

Usage: spec-pool-coverage.py [--root DIR] [--store DIR] [--readings DIR]
                             [--paths FILE] [--workers N]
       spec-pool-coverage.py --check [--root DIR]

`--paths` answers the generator paths from that file alone and builds nothing; a
document it holds no reading for, by digest, is refused by name. `--check` measures
nothing: it holds the committed tables to each other and the README to the tables.

Exit status: 0 when the record was written, or holds under --check; 1 when an input is
missing or malformed, a measurement could not run, or --check found a difference; 2 on
a usage error.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import inspect
import io
import json
import lzma
import multiprocessing
import os
import re
import signal
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from collections.abc import Callable, Collection, Iterable, Iterator, Mapping
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path
from types import ModuleType
from typing import Any, NamedTuple, NoReturn, TypeVar

HERE = Path(__file__).resolve().parent
REPOSITORY = HERE.parents[1]
FIXTURES = Path("tests/fixtures")
RECORD = Path("docs/openapi-surface/spec-pool-coverage")
SETTLEMENT = Path("docs/openapi-surface/witness-search-combination-populations/settlement.tsv")
REFUSAL_CLASSES = Path("docs/fern-refusals/classes.tsv")
LAST_BASELINE_ROW = 7313
GENERATOR = ("ir", "emit", "refs", "openapi", "naming")
MODES = ("literals", "python-enums")
REGION = re.compile(rf"(?:{'|'.join(GENERATOR)}):\d+:\d+:\d+:\d+")
BINARY = Path("target/llvm-cov-target/e2e/crozier")
SHA = re.compile(r"[0-9a-f]{64}")
# A document that cannot be read or generated in this long is a recorded failure, not a hang.
CENSUS_SECONDS = 420
GENERATE_SECONDS = 150
# Fewer documents than this are read in this process: a pool costs more than it saves.
POOL_FROM = 16
# The least that still sees one document's regions repeat the last one's: a seventh of what gzip leaves.
PRESET = 2

STANDARD_TYPES = "string|number|integer|boolean|object|array|null|http|apiKey|oauth2|openIdConnect|mutualTLS"
FOREIGN = re.compile(rf"(?:^|\.)x-(?!fern|crozier)|\.format=|scheme=|\.type=(?!(?:{STANDARD_TYPES})$)")
TIMED_OUT = "timeout"
# How a path reading records that crozier ended in one mode.
STATUS = re.compile(rf"(?:ok|{TIMED_OUT})\Z|exit -?\d+: ")
# crozier's typed refusal names its class; an untyped one is classed by its message.
TYPED = re.compile(
    r"invalid OpenAPI document \S*?openapi\.\w+: ([a-z0-9-]+):"
    r"|could not parse OpenAPI document \S*?openapi\.\w+: (unparseable-document):"
    r"|could not resolve remote .*?: (unresolved-reference): could not read"
)
UNTYPED = (
    ("ruff failed", "invalid-python-generated"),
    ("expected struct Discriminator", "untyped: discriminator is a string"),
    ("invalid type: null", "untyped: null where a list is expected"),
    ("invalid type: map, expected a string", "untyped: object where a string is expected"),
    ("invalid type: boolean", "untyped: boolean where a list is expected"),
    ("expected u64", "untyped: string where a number is expected"),
    ("duplicate", "untyped: duplicate key"),
    ("unexpected character: `\\u", "untyped: control character"),
    ("schema object or a boolean", "untyped: schemas map holds a non-schema"),
    ("expected a string key", "untyped: non-string key"),
    ("could not resolve remote", "untyped: missing sibling file"),
    ("names", "untyped: missing sibling file"),
)


def fail(message: str) -> NoReturn:
    raise SystemExit(f"spec-pool-coverage: {message}")


def load_script(name: str, file: str) -> ModuleType:
    """A sibling script by path: its hyphenated name is no importable module."""
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    if spec is None or spec.loader is None:
        fail(f"cannot load tools/surface-census/{file}; restore it with git checkout -- tools/surface-census/{file}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


census = load_script("surface_census", "openapi-surface-census.py")


class Kind(StrEnum):
    FEATURE = "feature"
    PAIR = "pair"
    PATH = "path"


class Answer(StrEnum):
    NOTHING_NEW = "nothing-new"
    NEW = "new"
    REFUSED = "refused"
    REPRESENTED = "represented"


class Fern(StrEnum):
    """What Fern did with a spec it was run on."""

    ACCEPTED = "accepted"
    REFUSED = "refused"
    EMPTY_SDK = "empty-sdk"
    NO_VERDICT = "no-verdict"


GENERATES = "generates"


class Item(NamedTuple):
    kind: Kind
    name: str


class SpecRow(NamedTuple):
    """One row of `specs.tsv`; a count is empty where crozier refuses the spec."""

    sha256: str
    document: str
    answer: str
    crozier: str
    new_features: str
    new_pairs: str
    new_paths: str
    held_by: str
    detail: str


class ItemRow(NamedTuple):
    """One row of `items.tsv`; exactly one of `golden` and `reason` is filled."""

    kind: str
    item: str
    golden: str
    reason: str


class VerdictRow(NamedTuple):
    """One row of `fern-verdicts.tsv`: `said` is Fern's diagnostic, `task` registers the spec."""

    sha256: str
    fern: str
    said: str
    task: str


class CopyRow(NamedTuple):
    """One row of `release-copies.tsv`."""

    sha256: str
    read_on: str


class Record(NamedTuple):
    """The files of the record's directory beside its README."""

    specs: list[SpecRow]
    verdicts: dict[str, VerdictRow]
    copies: dict[str, str]


def table_rows(path: Path, header: tuple[str, ...]) -> Iterator[list[str]]:
    """The rows of a table this script writes or a reviewer keeps: plain tab-separated, no quoting."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        fail(f"cannot read {path} ({error}); restore it with git checkout -- {path}")
    if not lines or tuple(lines[0].split("\t")) != header:
        fail(f"{path} does not start with the header {' '.join(header)}; restore that line")
    for number, line in enumerate(lines[1:], 2):
        cells = line.split("\t")
        if len(cells) != len(header):
            fail(f"{path}:{number} has {len(cells)} cells, not {len(header)}; separate them with single tabs")
        yield cells


def write_table(path: Path, header: tuple[str, ...], rows: Iterable[tuple[str, ...]]) -> None:
    lines = ["\t".join(header)]
    for row in rows:
        if any("\t" in cell or "\n" in cell for cell in row):
            fail(f"a cell of {path} holds a tab or a newline: {row}")
        lines.append("\t".join(row))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def one_per_digest(path: Path, digests: Iterable[str]) -> None:
    seen: set[str] = set()
    for digest in digests:
        if not SHA.fullmatch(digest):
            fail(f"{path} names {digest!r}, which is no lower-hex SHA-256")
        if digest in seen:
            fail(f"{path} names {digest} twice; keep one row per spec")
        seen.add(digest)


def settled(root: Path) -> dict[str, str]:
    """Every document the population's settlement names, by SHA-256."""
    path = root / SETTLEMENT
    csv.field_size_limit(1 << 30)
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            return {row["sha256"]: row["document"] for row in csv.DictReader(handle, delimiter="\t")}
    except (OSError, KeyError) as error:
        fail(f"cannot read the sha256 and document of {path} ({error!r}); restore it with git checkout -- {path}")


def read_record(root: Path) -> Record:
    directory = root / RECORD
    specs = [SpecRow(*cells) for cells in table_rows(directory / "specs.tsv", SpecRow._fields)]
    verdicts = [VerdictRow(*cells) for cells in table_rows(directory / "fern-verdicts.tsv", VerdictRow._fields)]
    copies = [CopyRow(*cells) for cells in table_rows(directory / "release-copies.tsv", CopyRow._fields)]
    one_per_digest(directory / "specs.tsv", (row.sha256 for row in specs))
    one_per_digest(directory / "fern-verdicts.tsv", (row.sha256 for row in verdicts))
    one_per_digest(directory / "release-copies.tsv", (row.sha256 for row in copies))
    known, population = settled(root), {row.sha256 for row in specs}
    for row in specs:
        if known.get(row.sha256) != row.document:
            fail(f"{directory / 'specs.tsv'} names {row.sha256} {row.document}, which {SETTLEMENT} does not")
    for verdict in verdicts:
        if verdict.fern not in {*Fern} or verdict.sha256 not in population:
            fail(f"{directory / 'fern-verdicts.tsv'}: {verdict.sha256} needs a row of specs.tsv and one of {[*Fern]}")
    copied = {row.sha256 for row in copies}
    for copy in copies:
        if copy.sha256 not in population or copy.read_on not in population - copied:
            fail(f"{directory / 'release-copies.tsv'}: {copy.sha256} and the copy read for it need rows of specs.tsv")
    return Record(specs, {row.sha256: row for row in verdicts}, {row.sha256: row.read_on for row in copies})


def refusal_diagnostics(root: Path) -> dict[str, str]:
    """What Fern says of each refusal class crozier's registry records."""
    path, held = root / REFUSAL_CLASSES, {}
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE):
                held[row["class"]] = f"`fern {row['fern_stage']}` exits {row['fern_exit']}: {row['diagnostic']}"
    except (OSError, KeyError) as error:
        fail(f"cannot read {path} ({error!r}); restore it with git checkout -- {path}")
    return held


@dataclass(frozen=True)
class Document:
    """One document to read: a registered golden's source, or a stored spec named by its SHA-256."""

    key: str
    path: Path
    digest: str
    suffix: str
    # The corpus row of a golden registered after the baseline.
    row: int | None = None
    tree: frozenset[Path] | None = None

    @property
    def is_golden(self) -> bool:
        return self.tree is not None

    @property
    def is_baseline(self) -> bool:
        return self.is_golden and self.row is None


def digest_of(path: Path, beside: Path | None) -> str:
    """The document's SHA-256; that of its whole directory where a golden's source is a tree of files."""
    files = sorted(entry for entry in beside.rglob("*") if entry.is_file()) if beside else [path]
    if files == [path]:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    digest = hashlib.sha256()
    for file in files:
        digest.update(file.relative_to(beside or path).as_posix().encode() + b"\0" + file.read_bytes() + b"\0")
    return digest.hexdigest()


def goldens(root: Path) -> list[Document]:
    fixtures = root / FIXTURES
    corpus = fixtures / "corpus-sources"
    manifest = (fixtures / "CORPUS.md").read_text(encoding="utf-8")
    rows = {name: int(row) for row, name in re.findall(r"^\| *(\d+) *\| *`([^`]+)`", manifest, re.M)}
    found = []
    for source in census.registered_sources(fixtures, corpus, False):
        if source.path is None:
            fail(f"golden {source.fixture} has no committed source; run just lint-corpus-sources")
        from_corpus = source.origin == "corpus"
        if from_corpus and source.fixture not in rows:
            fail(f"golden {source.fixture} has no numbered row in {fixtures / 'CORPUS.md'}")
        row = rows.get(source.fixture, 0)
        found.append(
            Document(
                source.fixture,
                source.path,
                digest_of(source.path, corpus / source.fixture if from_corpus else None),
                source.path.suffix,
                row if row > LAST_BASELINE_ROW else None,
                frozenset(census.pinned_tree_paths(fixtures, corpus, source.fixture)),
            )
        )
    return found


def stored_specs(specs: list[SpecRow], store: Path) -> list[Document]:
    found = []
    for spec in specs:
        path = store / spec.sha256
        if not path.is_file():
            fail(
                f"{spec.document} is not stored at {path}; "
                "restore it with tools/witness-search/population_screen.py acquire"
            )
        digest = digest_of(path, None)
        if digest != spec.sha256:
            fail(f"{spec.document}: {path} holds {digest}, not the document it is named for; acquire it again")
        found.append(Document(spec.sha256, path, digest, ".json" if spec.document.endswith(".json") else ".yaml"))
    return found


def text(value: object) -> str:
    if not isinstance(value, str):
        raise TypeError(f"{value!r:.80} is not a string")
    return value


def texts(value: object) -> list[str]:
    if not isinstance(value, list):
        raise TypeError(f"{value!r:.80} is not a list of strings")
    return [text(item) for item in value]


def fields_of(line: str, names: tuple[str, ...]) -> dict[str, object]:
    """The fields of one reading's line, each still to be checked for its own type."""
    held = json.loads(line)
    if not isinstance(held, dict) or held.keys() != set(names):
        raise TypeError(f"{line!r:.80} does not hold exactly {', '.join(names)}")
    return held


class CensusReading(NamedTuple):
    """A document's selectors and same-object pairs, or why the census could not read it."""

    key: str
    digest: str
    features: list[str]
    pairs: list[str]
    error: str

    @classmethod
    def parse(cls, line: str) -> CensusReading:
        held = fields_of(line, cls._fields)
        lists = texts(held["features"]), texts(held["pairs"])
        return cls(text(held["key"]), text(held["digest"]), *lists, text(held["error"]))


class PathReading(NamedTuple):
    """How crozier ended in each enum mode, and the regions it ran."""

    key: str
    digest: str
    status: list[str]
    regions: list[str]

    @classmethod
    def parse(cls, line: str) -> PathReading:
        held = fields_of(line, cls._fields)
        status = texts(held["status"])
        if len(status) != len(MODES):
            raise TypeError(f"it has {len(status)} statuses, not one for each of {', '.join(MODES)}")
        if unknown := [ended for ended in status if not STATUS.match(ended)]:
            raise TypeError(f"{unknown[0]!r:.80} is no way for crozier to end")
        regions = texts(held["regions"])
        if malformed := [region for region in regions if not REGION.fullmatch(region)]:
            raise TypeError(f"{malformed[0]!r:.80} is no region of the generator")
        return cls(text(held["key"]), text(held["digest"]), status, regions)


Reading = TypeVar("Reading", CensusReading, PathReading)


def source_digest(files: Iterable[Path], *taken_by: Callable[..., object]) -> str:
    """What names a file of readings: the sources read, and this script's own code that takes a reading."""
    digest = hashlib.sha256("\0".join(map(inspect.getsource, taken_by)).encode() + b"\0")
    for path in sorted(files):
        digest.update(path.relative_to(REPOSITORY).as_posix().encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()[:12]


class Readings:
    """One file of readings: `<name>.jsonl.xz`, and what an unfinished run added in `<name>.jsonl`."""

    def __init__(self, path: Path) -> None:
        self.packed = path
        self.added = path.with_suffix("")

    def lines(self) -> Iterator[str]:
        if self.packed.is_file():
            try:
                with lzma.open(self.packed, "rt", encoding="utf-8") as handle:
                    yield from handle
            except (lzma.LZMAError, OSError, EOFError) as error:
                fail(f"cannot read {self.packed} ({error}); move it aside and re-run to measure again")
        if self.added.is_file():
            with self.added.open(encoding="utf-8") as handle:
                # A line a stopped run cut short is measured again.
                yield from (line for line in handle if line.endswith("\n"))

    def each(self, wanted: Mapping[str, Document], parse: Callable[[str], Reading]) -> Iterator[Reading]:
        """Each wanted document's reading, once, and only one of the bytes it has now."""
        seen: set[str] = set()
        for line in self.lines():
            try:
                reading = parse(line)
            except (ValueError, TypeError) as error:
                fail(f"{self.packed} holds a malformed reading ({error}); move it aside to measure again")
            if reading.key in wanted and wanted[reading.key].digest == reading.digest and reading.key not in seen:
                seen.add(reading.key)
                yield reading

    def add(self, readings: Iterable[CensusReading | PathReading]) -> None:
        self.added.parent.mkdir(parents=True, exist_ok=True)
        if self.added.is_file():
            # The line a stopped run cut short goes, or it would run into the next one.
            os.truncate(self.added, self.added.read_bytes().rfind(b"\n") + 1)
        with self.added.open("ab") as handle:
            for reading in readings:
                handle.write(json.dumps(reading._asdict()).encode() + b"\n")
                handle.flush()
        packing = self.packed.with_name(self.packed.name + f".{os.getpid()}")
        with lzma.open(packing, "wt", encoding="utf-8", preset=PRESET) as handle:
            handle.writelines(line for line in self.lines() if line.strip())
        packing.replace(self.packed)
        self.added.unlink()


def census_readings(file: Readings, wanted: Mapping[str, Document]) -> Iterator[CensusReading]:
    return file.each(wanted, CensusReading.parse)


def path_readings(file: Readings, wanted: Mapping[str, Document]) -> Iterator[PathReading]:
    return file.each(wanted, PathReading.parse)


_Census: Any = census.Census  # loaded by path, so the type checker sees no class to extend


class PairedCensus(_Census):
    """The census walk, also keeping each object's own set of single-feature selectors."""

    def __init__(self, document: object, **context: object) -> None:
        super().__init__(document, **context)
        self.objects: set[frozenset[str]] = set()
        self.open: list[set[str]] = [set()]
        opened = self.open

        class Recording(defaultdict[str, int]):
            def __setitem__(self, selector: str, count: int) -> None:
                super().__setitem__(selector, count)
                opened[-1].add(selector)

        self.counts = Recording(int)

    def walk(self, *args: Any, **kwargs: Any) -> Any:  # the overridden method's own open signature
        self.open.append(set())
        try:
            return super().walk(*args, **kwargs)
        finally:
            self.objects.add(frozenset(s for s in self.open.pop() if not census.is_conjunction(s)))

    def pairs(self) -> set[str]:
        return {
            f"{first} + {second}"
            for members in self.objects
            for ordered in [sorted(members)]
            for index, first in enumerate(ordered)
            for second in ordered[index + 1 :]
        }


def deep_recursion() -> None:
    sys.setrecursionlimit(20000)


def parsed_as_crozier_reads(path: Path, written: str) -> Any:
    """JSON, or YAML where it is none: `src/yaml.rs` reads a trailing comma that way."""
    if written.lstrip()[:1] == "{":
        try:
            return json.loads(written)
        except json.JSONDecodeError:
            pass
    return census._YamlReader(path, written).load()


def read_census(document: Document) -> CensusReading:
    def late(*_: object) -> None:
        raise TimeoutError(f"over {CENSUS_SECONDS} s")

    # Windows has no alarm; a document that hangs the walk hangs the command there.
    bounded = hasattr(signal, "SIGALRM")
    if bounded:
        signal.signal(signal.SIGALRM, late)
        signal.alarm(CENSUS_SECONDS)
    try:
        written = document.path.read_text(encoding="utf-8").lstrip("\ufeff")
        parsed = parsed_as_crozier_reads(document.path, written)
        context = {} if document.tree is None else {"root_path": document.path, "tree_paths": set(document.tree)}
        walk = PairedCensus(parsed, **context)
        walk.walk(parsed, "openapi", "openapi", frozenset())
        walk.finish()
        return CensusReading(document.key, document.digest, sorted(walk.counts), sorted(walk.pairs()), "")
    except Exception as error:  # untrusted documents fail the parser in every way; each is a recorded answer
        return CensusReading(document.key, document.digest, [], [], f"{type(error).__name__}: {str(error)[-200:]}")
    finally:
        if bounded:
            signal.alarm(0)


def measure_census(file: Readings, wanted: Mapping[str, Document], workers: int) -> None:
    held = {reading.key for reading in census_readings(file, wanted)}
    left = [document for document in wanted.values() if document.key not in held]
    if not left:
        return
    print(f"spec-pool-coverage: reading the census of {len(left)} documents", file=sys.stderr)
    if workers == 1 or len(left) < POOL_FROM:
        file.add(map(read_census, left))
        return
    with multiprocessing.Pool(workers, initializer=deep_recursion, maxtasksperchild=50) as pool:
        file.add(pool.imap_unordered(read_census, left))


def llvm_tool(name: str) -> str:
    sysroot = subprocess.run(["rustc", "--print", "sysroot"], cwd=REPOSITORY, capture_output=True, text=True)
    found = sorted(Path(sysroot.stdout.strip()).glob(f"lib/rustlib/*/bin/{name}")) if sysroot.returncode == 0 else []
    if not found:
        fail(f"no {name} in the Rust toolchain; run `just bootstrap`")
    return str(found[0])


def executed_regions(profiles: list[Path], scratch: Path, profdata: str, cov: str) -> list[str]:
    merged = scratch / "merged"
    subprocess.run([profdata, "merge", "-sparse", *map(str, profiles), "-o", str(merged)], check=True)
    sources = {str(REPOSITORY / "src" / f"{name}.rs"): name for name in GENERATOR}
    export = [cov, "export", "-format=text", f"-instr-profile={merged}", str(REPOSITORY / BINARY), *sources]
    report = json.loads(subprocess.run(export, capture_output=True, check=True).stdout)
    hit: set[str] = set()
    for function in report["data"][0]["functions"]:
        names = [sources.get(filename) for filename in function["filenames"]]
        for line, column, end_line, end_column, count, file_id, _expanded, region_kind in function["regions"]:
            if count > 0 and region_kind == 0 and names[file_id]:
                hit.add(f"{names[file_id]}:{line}:{column}:{end_line}:{end_column}")
    return sorted(hit)


def error_said(stderr: str) -> str:
    """The start of crozier's error, past the warnings it printed first, which can outrun what is kept."""
    lines = (line for line in stderr.splitlines() if not line.startswith("crozier: warning: "))
    return " ".join(" ".join(lines).split())[:300]


# llmlint: ignore[changed_behavior_has_e2e] The suite drives how it records each way crozier ends; the profile export needs the instrumented build, which `spec_pool_coverage_test.py record` runs it over.
def read_paths(document: Document, profdata: str, cov: str) -> PathReading:
    with tempfile.TemporaryDirectory(prefix="spec-pool-coverage-") as directory:
        scratch, source = Path(directory), document.path
        if not document.is_golden:
            source = scratch / f"openapi{document.suffix}"
            source.symlink_to(document.path)
        environment = {k: v for k, v in os.environ.items() if not k.startswith("CROZIER_")}
        environment |= {"RAYON_NUM_THREADS": "2", "LLVM_PROFILE_FILE": f"{scratch}/%p-%m.profraw"}
        status = []
        for mode in MODES:
            command = [str(REPOSITORY / BINARY), "generate", "--spec", str(source), "--output", str(scratch / mode)]
            command += ["--package-name", "fern", "--project-name", "default_package_name", "--enum-type", mode]
            try:
                run = subprocess.run(
                    command, capture_output=True, text=True, timeout=GENERATE_SECONDS, env=environment, cwd=scratch
                )
                said = run.stderr.replace(f"{scratch}/", "")
                status.append("ok" if run.returncode == 0 else f"exit {run.returncode}: {error_said(said)}")
            except subprocess.TimeoutExpired:
                status.append(TIMED_OUT)
        profiles = sorted(scratch.glob("*.profraw"))
        # A refused spec has no path answer, so its regions are not worth the export.
        kept = bool(profiles) and (document.is_golden or set(status) == {"ok"})
        regions = executed_regions(profiles, scratch, profdata, cov) if kept else []
        return PathReading(document.key, document.digest, status, regions)


def build_instrumented() -> None:
    command = ["cargo", "llvm-cov", "--locked", "--no-report", "run", "--profile", "e2e", "-p", "crozier"]
    built = subprocess.run(
        [*command, "--bin", "crozier", "--", "--version"], cwd=REPOSITORY, capture_output=True, text=True
    )
    if built.returncode != 0 or not (REPOSITORY / BINARY).is_file():
        fail(f"the instrumented build failed (exit {built.returncode}): {built.stderr[-1500:]}")


def unmeasured_paths(file: Readings, wanted: Mapping[str, Document]) -> list[Document]:
    held = {reading.key for reading in path_readings(file, wanted)}
    return [document for document in wanted.values() if document.key not in held]


# llmlint: ignore-block[changed_behavior_has_e2e] A committed test of this needs an instrumented build of crozier, minutes long on every leg; `spec_pool_coverage_test.py record` drives it to record the readings the suite answers from.
def measure_paths(file: Readings, wanted: Mapping[str, Document], workers: int) -> None:
    left = sorted(unmeasured_paths(file, wanted), key=lambda document: document.path.stat().st_size)
    if not left:
        return
    print(f"spec-pool-coverage: reading the generator paths of {len(left)} documents", file=sys.stderr)
    with load_script("reach_store", "reach_store.py").instrumented_lock("spec-pool-coverage"):
        build_instrumented()
        profdata, cov = llvm_tool("llvm-profdata"), llvm_tool("llvm-cov")
        with ThreadPoolExecutor(workers) as threads:
            file.add(threads.map(lambda document: read_paths(document, profdata, cov), left))


# llmlint: ignore-end[changed_behavior_has_e2e]


@dataclass
class Findings:
    """The readings reduced to what no baseline golden has."""

    baseline: Counter[Kind] = field(default_factory=Counter)
    # Of each stored spec, and of each golden registered after the baseline.
    specs: dict[str, set[Item]] = field(default_factory=lambda: defaultdict(set))
    goldens: dict[str, set[Item]] = field(default_factory=lambda: defaultdict(set))
    refused: dict[str, str] = field(default_factory=dict)
    unread: dict[str, str] = field(default_factory=dict)


def refusal_class(status: str) -> str:
    if status == TIMED_OUT:
        return f"untyped: no answer in {GENERATE_SECONDS} s"
    typed = TYPED.search(status)
    if typed:
        return typed[typed.lastindex or 1]
    return next((name for text, name in UNTYPED if text in status), "untyped: not parseable as YAML or JSON")


def find(wanted: Mapping[str, Document], features: Readings, paths: Readings) -> Findings:
    """Two passes over each file, so no more than the new items is ever held."""
    found = Findings()
    native: dict[str, bool] = {}

    def items(kind: Kind, names: list[str]) -> Iterator[Item]:
        for name in names:
            if name not in native:
                native[name] = kind is Kind.PATH or not any(map(FOREIGN.search, name.split(" + ")))
            if native[name]:
                yield Item(kind, name)

    baseline: set[Item] = set()
    for reading in census_readings(features, wanted):
        if wanted[reading.key].is_baseline:
            baseline.update(items(Kind.FEATURE, reading.features), items(Kind.PAIR, reading.pairs))
    for run in path_readings(paths, wanted):
        if wanted[run.key].is_golden and set(run.status) != {"ok"}:
            fail(f"crozier did not generate golden {run.key} ({'; '.join(run.status)}); fix that, then re-run")
        if wanted[run.key].is_baseline:
            baseline.update(items(Kind.PATH, run.regions))
    found.baseline.update(item.kind for item in baseline)

    def new_of(document: Document) -> set[Item]:
        return found.goldens[document.key] if document.is_golden else found.specs[document.key]

    for run in path_readings(paths, wanted):
        document = wanted[run.key]
        if not document.is_golden and set(run.status) != {"ok"}:
            found.refused[run.key] = refusal_class(next(status for status in run.status if status != "ok"))
        elif not document.is_baseline:
            new_of(document).update(set(items(Kind.PATH, run.regions)) - baseline)
    for reading in census_readings(features, wanted):
        document = wanted[reading.key]
        if reading.error and document.is_golden:
            fail(
                f"the census cannot read golden {reading.key}: {reading.error}; fix the reader or its committed source"
            )
        if reading.error:
            found.unread[reading.key] = reading.error
        elif not document.is_baseline:
            both = {*items(Kind.FEATURE, reading.features), *items(Kind.PAIR, reading.pairs)}
            new_of(document).update(both - baseline)
    return found


def cover(items: set[Item], holders: Mapping[str, set[Item]], rank: Callable[[str], object]) -> list[str]:
    """Which holders exercise as many of `items` as any do: the one adding the most first, then by `rank`."""
    left, chosen = set(items), []
    candidates = {key: held & left for key, held in holders.items() if not held.isdisjoint(left)}
    while candidates:
        best = min(candidates, key=lambda key: (-len(candidates[key]), rank(key)))
        chosen.append(best)
        left -= candidates[best]
        candidates = {key: held & left for key, held in candidates.items() if not held.isdisjoint(left)}
    return chosen


def tally(items: Collection[Item]) -> str:
    count = Counter(item.kind for item in items)
    return ", ".join(f"{count[kind]} {kind}{'s' if count[kind] > 1 else ''}" for kind in Kind if count[kind])


@dataclass
class Holding:
    """What holds each new item: a golden, a task that will register one, a reason none can, or nothing yet."""

    record: Record
    found: Findings
    registered: set[str]

    def __post_init__(self) -> None:
        self.names = {row.sha256: row.document for row in self.record.specs}
        self.generating = {
            key: items for key, items in self.found.specs.items() if key not in self.found.refused and items
        }
        self.planned = {
            key: self.found.specs[key]
            for key, verdict in self.record.verdicts.items()
            if verdict.task and key not in self.registered and self.found.specs.get(key)
        }
        self.by_golden = set[Item]().union(*self.found.goldens.values())
        self.by_task = set[Item]().union(*self.planned.values())
        self.having: dict[Item, list[str]] = defaultdict(list)
        for key, items in self.generating.items():
            for item in items:
                self.having[item].append(key)

    def goldens_of(self, items: set[Item], rows: Mapping[str, int]) -> list[str]:
        return cover(items, self.found.goldens, rows.__getitem__)

    def registers(self, key: str) -> str:
        return f"`{self.record.verdicts[key].task}` registers {key[:12]} ({self.names[key]})"

    def by_verdict(self, item: Item) -> dict[Fern | None, list[str]]:
        """The specs crozier generates that have `item`, by what Fern did with each (`None`: not run)."""
        held: dict[Fern | None, list[str]] = defaultdict(list)
        for key in sorted(self.having.get(item, ())):
            verdict = self.record.verdicts.get(key)
            held[Fern(verdict.fern) if verdict else None].append(key[:12])
        return held

    def is_open(self, item: Item) -> bool:
        """Whether a golden could hold the item and nothing says one will."""
        held = self.by_verdict(item)
        return item not in self.by_golden | self.by_task and (None in held or Fern.ACCEPTED in held)

    def why_none(self, item: Item) -> str:
        held = self.by_verdict(item)
        if not held:
            return "no golden can hold it: only release copies crozier refuses have it"
        said = {
            Fern.REFUSED: "Fern refuses {}",
            Fern.EMPTY_SDK: "Fern writes an empty SDK for {}",
            Fern.NO_VERDICT: "Fern gave no verdict on {}",
            Fern.ACCEPTED: "Fern accepts {}",
            None: "Fern was not run on {}",
        }
        lead = "no task registers a spec that has it" if self.is_open(item) else "no golden can hold it"
        reasons = [text.format(", ".join(held[verdict])) for verdict, text in said.items() if verdict in held]
        return f"{lead}, of the specs that have it {' and '.join(reasons)}"

    def item_reason(self, item: Item) -> str:
        holders = [key for key, items in self.planned.items() if item in items]
        if holders:
            return self.registers(min(holders, key=lambda key: (-len(self.planned[key]), key)))
        return self.why_none(item)

    def spec_reasons(self, key: str, items: set[Item]) -> list[str]:
        """Why each of a spec's `items`, none of them a golden's, has no golden."""
        reasons, left = [], set(items)
        chosen = [key] if key in self.planned else cover(left, self.planned, str)
        for holder in chosen:
            reasons.append(f"{tally(left & self.planned[holder])}: {self.registers(holder)}")
            left -= self.planned[holder]
        why: dict[str, set[Item]] = defaultdict(set)
        for item in left:
            why[self.why_none(item)].add(item)
        return reasons + [f"{tally(held)}: {reason}" for reason, held in sorted(why.items())]


def fern_on_refused(key: str, record: Record, refused: Mapping[str, str], registry: Mapping[str, str]) -> str:
    """What Fern does with a spec crozier refuses, or with the class it refuses it as."""
    verdict = record.verdicts.get(key)
    if verdict:
        opening = {
            Fern.ACCEPTED: "Fern accepts it",
            Fern.REFUSED: "Fern refuses it",
            Fern.EMPTY_SDK: "Fern writes an empty SDK for it",
            Fern.NO_VERDICT: "Fern gave no verdict on it",
        }[Fern(verdict.fern)]
        said = f"{opening}: {verdict.said}" if verdict.said else opening
        return f"{said}; `{verdict.task}` registers it" if verdict.task else said
    name, parts = refused[key], []
    if name in registry:
        parts.append(f"Fern refuses the class, {registry[name]}")
    ran = Counter(run.fern for other, run in record.verdicts.items() if refused.get(other) == name)
    if ran:
        parts.append(f"of the class's specs Fern was run on: {', '.join(f'{ran[f]} {f}' for f in Fern if ran[f])}")
    if not parts:
        fail(f"nothing records what Fern does with {key}, refused as {name}; add its class to {REFUSAL_CLASSES}")
    return f"Fern was not run on it; {'; '.join(parts)}"


class Taken(NamedTuple):
    """One taking of the record, and what it says of each kind of new item."""

    specs: list[SpecRow]
    items: list[ItemRow]
    report: str


def take(root: Path, record: Record, wanted: Mapping[str, Document], found: Findings) -> Taken:
    rows = {key: document.row for key, document in wanted.items() if document.row is not None}
    registered = {hashlib.sha256(wanted[key].path.read_bytes()).hexdigest() for key in rows}
    holding, registry = Holding(record, found, registered), refusal_diagnostics(root)
    specs = []
    for spec in record.specs:
        key, items = spec.sha256, found.specs.get(spec.sha256, set())
        count = Counter(item.kind for item in items)
        counts = (str(count[Kind.FEATURE]), str(count[Kind.PAIR]), str(count[Kind.PATH]))
        crozier, held_by = found.refused.get(key, GENERATES), ""
        if key in found.unread and (key not in found.refused or key in record.copies):
            fail(f"the census cannot read {spec.document}, whose features are counted: {found.unread[key]}")
        if key in found.refused and key in record.copies:
            answer, counts = Answer.REPRESENTED, (*counts[:2], "")
            copy = record.copies[key]
            reasons = [f"generator paths read on {copy[:12]} ({holding.names[copy]})"]
            reasons.append(fern_on_refused(key, record, found.refused, registry))
            covered = items & holding.by_golden
            for golden in holding.goldens_of(covered, rows):
                reasons.append(f"{tally(covered & found.goldens[golden])}: golden {golden}")
                covered -= found.goldens[golden]
            reasons += holding.spec_reasons(key, items - holding.by_golden)
        elif key in found.refused:
            answer, counts = Answer.REFUSED, ("", "", "")
            reasons = [fern_on_refused(key, record, found.refused, registry)]
        else:
            answer = Answer.NEW if items else Answer.NOTHING_NEW
            held_by = ",".join(holding.goldens_of(items & holding.by_golden, rows))
            reasons = holding.spec_reasons(key, items - holding.by_golden)
        specs.append(SpecRow(key, spec.document, answer, crozier, *counts, held_by, "; ".join(reasons)))
    copied = {item for key in record.copies if key in found.refused for item in found.specs.get(key, ())}
    listed = sorted(item for item in {*holding.having, *copied} if item.kind is not Kind.PATH)
    items = []
    for item in listed:
        holders = holding.goldens_of({item}, rows)
        items.append(ItemRow(item.kind, item.name, *((holders[0], "") if holders else ("", holding.item_reason(item)))))
    return Taken(specs, items, summary(holding, specs, copied))


def summary(holding: Holding, specs: list[SpecRow], copied: set[Item]) -> str:
    answers = Counter(row.answer for row in specs)
    lines = [f"{len(specs)} specs: " + ", ".join(f"{answers[answer]} {answer}" for answer in Answer)]
    lines.append("kind\tbaseline has\tnew\theld by a golden\tno golden\ta task registers one\tnone can\topen")
    new = set(holding.having)
    unheld = new - holding.by_golden
    for kind in Kind:
        without = {item for item in unheld if item.kind is kind}
        later = without & holding.by_task
        unplanned = {item for item in without - later if holding.is_open(item)}
        total = sum(item.kind is kind for item in new)
        cells = (total, total - len(without), len(without), len(later), len(without - later - unplanned))
        lines.append("\t".join(map(str, (kind, holding.found.baseline[kind], *cells, len(unplanned)))))
    each = Counter[str]()
    for items in holding.generating.values():
        each["golden"] += len(items & holding.by_golden)
        each["task"] += len(items & holding.by_task - holding.by_golden)
        rest = items - holding.by_golden - holding.by_task
        each["open"] += sum(map(holding.is_open, rest))
        each["none"] += sum(not holding.is_open(item) for item in rest)
    lines.append(
        f"over every spec's own new items: {each['golden']} held by a golden of held_by, {each['task']} by a task "
        f"detail names, {each['none']} none can hold, {each['open']} in none of these"
    )
    lines.append(f"only release copies have {tally(copied - new) or 'nothing'} more")
    return "\n".join(lines)


def held_as(row: ItemRow) -> str:
    """The README's line for an item: the golden's side, the task that will hold it, or none."""
    if row.golden:
        return "a golden"
    task = re.match(r"(`[a-z0-9-]+`) registers ", row.reason)
    return task.group(1) if task else "no golden can, or none is planned"


def readme(specs: list[SpecRow], items: list[ItemRow]) -> str:
    answers = Counter(row.answer for row in specs)
    unheld = {Answer(answer): 0 for answer in Answer} | Counter(Answer(row.answer) for row in specs if row.detail)
    paths = sum(row.new_paths not in ("", "0") for row in specs)
    by_holder: dict[str, Counter[str]] = defaultdict(Counter)
    for row in items:
        by_holder[held_as(row)][row.kind] += 1
    holders = sorted(by_holder, key=lambda name: (name != "a golden", name.startswith("no "), name))
    answer_rows = "\n".join(f"| `{answer}` | {answers[answer]} |" for answer in Answer)
    holder_rows = "\n".join(
        f"| {name} | {by_holder[name][Kind.FEATURE]} | {by_holder[name][Kind.PAIR]} |" for name in holders
    )
    totals = Counter(row.kind for row in items)
    return f"""<!-- Written by tools/surface-census/spec-pool-coverage.py; `just spec-pool-coverage` rewrites it. -->
# What the downloaded specs exercise that no golden did

{len(specs)} real specs were downloaded in the search for examples of 15 feature
combinations and left untested. This record says of each whether it exercises
anything no golden of corpus rows up to {LAST_BASELINE_ROW} does, and which goldens hold it now.
`just spec-pool-coverage` takes it again from the stored specs, with no Fern run.

An item is new when no golden of those rows has it. There are three kinds:

- a **feature**: a selector of the [census](../../openapi-surface-coverage.md), or one of
  the [combinations](../combinations.md) it tracks;
- a **pair**: two features on one object of the spec (one schema, operation or parameter);
- a **generator path**: a region of `src/ir.rs`, `src/emit.rs`, `src/refs.rs`,
  `src/openapi.rs` or `src/naming.rs` that runs when crozier generates the spec in
  either enum mode. Regions move with every edit, so `specs.tsv` counts them and
  nothing lists them.

Vendor `x-` extensions other than Fern's and crozier's, and custom `format`, `type` and
`scheme` values, are not features.

`combo-tag-only-operation-id` has no example among these specs.

## The specs

| Answer | Specs |
|---|---|
{answer_rows}

{unheld[Answer.NEW]} of the `new` specs still have an item no golden holds, and {paths} specs take a new
generator path.

[`specs.tsv`](specs.tsv) has one row per spec:

- `answer`: `new` or `nothing-new` for a spec crozier generates; `refused` for one it
  refuses; `represented` for a refused release copy of an API whose generator paths were
  read on another copy, which `detail` names.
- `crozier`: `{GENERATES}`, or the class it refuses the spec with.
- `new_features`, `new_pairs`, `new_paths`: how many new items the spec exercises. Empty
  for a refused spec; a represented one has no path count.
- `held_by`: the goldens that together exercise every new item a golden holds.
- `detail`: why the other new items have no golden, or what Fern does with a refused spec.

## The new features and pairs

| Held by | Features | Pairs |
|---|---|---|
{holder_rows}
| **all** | {totals[Kind.FEATURE]} | {totals[Kind.PAIR]} |

[`items.tsv`](items.tsv) has one row per new feature or pair, with either the `golden`
that exercises it or the `reason` none does: the task that registers a spec with it, or
what Fern does with every spec that has it.

## What is kept by hand

- [`fern-verdicts.tsv`](fern-verdicts.tsv): what Fern CLI 5.216.0 with fern-python-sdk
  5.42.0 did with each of these specs it was run on (`fern`), its diagnostic (`said`),
  and the `task` that registers the spec as a golden.
- [`release-copies.tsv`](release-copies.tsv): each release copy whose paths were not
  read, and the copy they were read on (`read_on`).

Which specs the record covers is `specs.tsv`'s own `sha256` and `document` columns: the
`unsettled` rows of the [population's settlement](../witness-search-combination-populations/settlement.tsv)
at crozier `d797624487`, whose outcomes have moved since.
"""


def check(root: Path) -> None:
    """Hold the committed tables to each other and the README to the tables."""
    record, directory = read_record(root), root / RECORD
    for spec in record.specs:
        if spec.answer not in {*Answer}:
            fail(f"specs.tsv: {spec.sha256} has the answer {spec.answer!r}; run just spec-pool-coverage")
        counts = spec.new_features, spec.new_pairs, spec.new_paths
        filled = {Answer.REFUSED: 0, Answer.REPRESENTED: 2}.get(Answer(spec.answer), 3)
        if not all(map(str.isdecimal, counts[:filled])) or any(counts[filled:]):
            fail(f"specs.tsv: {spec.sha256} is {spec.answer} with the counts {counts}; run just spec-pool-coverage")
        if (spec.answer == Answer.NEW) != (filled == 3 and any(map(int, counts))):
            fail(f"specs.tsv: {spec.sha256} is {spec.answer} with the counts {counts}; run just spec-pool-coverage")
        if (spec.held_by and spec.answer != Answer.NEW) or (
            spec.answer == Answer.NEW and not spec.held_by + spec.detail
        ):
            fail(f"specs.tsv: {spec.sha256} is {spec.answer} held by {spec.held_by!r}; run just spec-pool-coverage")
    items = [ItemRow(*cells) for cells in table_rows(directory / "items.tsv", ItemRow._fields)]
    for item in items:
        if item.kind not in (Kind.FEATURE, Kind.PAIR) or bool(item.golden) == bool(item.reason):
            fail(f"items.tsv: {item.item} needs a kind of feature or pair and one of a golden and a reason")
    path = directory / "README.md"
    if not path.is_file() or path.read_text(encoding="utf-8") != readme(record.specs, items):
        fail(f"{path} is not what the tables say; run just spec-pool-coverage and commit what it writes")


def main(argv: list[str] | None = None) -> int:
    cache = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "crozier"
    parser = argparse.ArgumentParser(prog="spec-pool-coverage.py", description=(__doc__ or "").split("\n", 1)[0])
    parser.add_argument("--root", type=Path, default=REPOSITORY, help="the tree whose goldens and record are read")
    parser.add_argument("--store", type=Path, default=cache / "witness-populations", help="the specs, by SHA-256")
    parser.add_argument("--readings", type=Path, default=cache / "spec-pool" / "readings", help="where they are kept")
    parser.add_argument("--paths", type=Path, help="answer the generator paths from this file alone")
    parser.add_argument("--workers", type=int, default=4, help="documents read at once (default 4)")
    parser.add_argument("--check", action="store_true", help="hold the committed record to itself; measure nothing")
    args = parser.parse_args(argv)
    if args.workers < 1:
        parser.error("--workers is at least 1")
    if args.check:
        check(args.root)
        return 0
    if args.paths and not args.paths.is_file():
        fail(f"--paths {args.paths} is no file; name a recorded <name>.jsonl.xz of path readings")
    deep_recursion()
    record = read_record(args.root)
    wanted = {document.key: document for document in [*goldens(args.root), *stored_specs(record.specs, args.store)]}
    walked = source_digest([HERE / "openapi-surface-census.py"], PairedCensus, read_census, parsed_as_crozier_reads)
    features = Readings(args.readings / f"census-{walked}.jsonl.xz")
    measure_census(features, wanted, args.workers)
    if args.paths:
        paths = Readings(args.paths)
        missing = unmeasured_paths(paths, wanted)
        if missing:
            fail(f"{args.paths} has no reading of {missing[0].key} as it is now ({len(missing)} in all)")
    else:
        source = source_digest((REPOSITORY / "src").rglob("*.rs"), read_paths, error_said, executed_regions)
        paths = Readings(args.readings / f"paths-{source}.jsonl.xz")
        measure_paths(paths, wanted, args.workers)
    taken = take(args.root, record, wanted, find(wanted, features, paths))
    directory = args.root / RECORD
    write_table(directory / "specs.tsv", SpecRow._fields, taken.specs)
    write_table(directory / "items.tsv", ItemRow._fields, taken.items)
    (directory / "README.md").write_text(readme(taken.specs, taken.items), encoding="utf-8", newline="\n")
    print(taken.report)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
