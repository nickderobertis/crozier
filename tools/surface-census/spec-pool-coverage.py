#!/usr/bin/env python3
"""What the stored real specs exercise that no registered golden does (prototype).

The stored specs are the `unsettled` rows of the combination population's
`settlement.tsv`; their exact bytes are in the witness-population store. An
*item* is one of three kinds, and it is **new** when no registered golden's
source has it:

* `feature`: a selector of `openapi-surface-census.py`, tracked combinations
  included, read through that script's own walk and never a second list;
* `path`: a region of `src/{ir,emit,refs,openapi,naming}.rs` an instrumented
  crozier executes while generating the spec, in either enum mode;
* `pair`: two features one object of the spec declares together.

Vendor `x-` extensions other than Fern's and crozier's, and custom `format`,
`type` and `scheme` values, are not features.

It prints the new items by kind, the specs chosen to exercise every one of them
(part `B` covers features and paths; part `C` adds the pairs `B` leaves; each
step takes the spec adding the most items, the smaller one on a tie), and the
specs crozier refuses, by class. `--output DIR` also writes `new-items.tsv`,
`chosen.tsv`, `refusals.tsv` and `refused-items.tsv` (the new features and pairs
each refused class's specs hold) there, whole.

Readings are kept under `--readings` as `census.jsonl` and `paths.jsonl` (each
may also be a `.jsonl.zst` beside it) and only missing ones are measured: the
census takes minutes, the paths about 40, holding the host's instrumented
measurement lock. `readings.json` names the census script and crozier `src/`
they were taken with; readings of another source are refused, never mixed.
`--unmeasured PREFIX` leaves the paths of the specs whose document name starts
with it unread, and the output counts them.

`--screened TSV` (columns `sha256` and `outcome`: accepted, refused or no-verdict)
says what Fern did with the specs already run. The choice then starts from what
the accepted ones hold and never takes a spec already run, and the output lists
the new pairs still without an accepted spec, with how many specs hold each and
how many of those Fern has not run; `--output` writes them as `open-pairs.tsv`.
`--only-open` prints that list alone.

Usage: spec-pool-coverage.py [--readings DIR] [--store DIR] [--population TSV]
                             [--output DIR] [--workers N] [--top N] [--unmeasured PREFIX]...
                             [--screened TSV [--only-open]]

Exit status: 0 when the report printed; 1 when an input is missing or malformed,
the readings are another source's, or a measurement could not run; 2 on a usage error.
"""

from __future__ import annotations

import argparse
import csv
import fcntl
import hashlib
import heapq
import importlib.util
import json
import multiprocessing
import os
import re
import signal
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from types import ModuleType
from typing import Any, NoReturn

ROOT = Path(__file__).resolve().parents[2]
CENSUS = Path("tools/surface-census/openapi-surface-census.py")
POPULATION = Path("docs/openapi-surface/witness-search-combination-populations/settlement.tsv")
FIXTURES = Path("tests/fixtures")
GENERATOR = ("ir", "emit", "refs", "openapi", "naming")
MODES = ("literals", "python-enums")
BINARY = Path("target/llvm-cov-target/e2e/crozier")
KINDS = ("feature", "path", "pair")
OUTCOMES = ("accepted", "refused", "no-verdict")
SHA = re.compile(r"[0-9a-f]{64}")
# A document that cannot be read or generated in this long is a recorded failure, not a hang.
CENSUS_SECONDS = 420
GENERATE_SECONDS = 150

STANDARD_TYPES = "string|number|integer|boolean|object|array|null|http|apiKey|oauth2|openIdConnect|mutualTLS"
FOREIGN = re.compile(rf"(?:^|\.)x-(?!fern|crozier)|\.format=|scheme=|\.type=(?!(?:{STANDARD_TYPES})$)")
# crozier's typed refusal names its class; an untyped one is classed by its message.
TYPED = re.compile(r"invalid OpenAPI document \S*?openapi\.\w+: ([a-z0-9-]+):")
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


def load_census() -> ModuleType:
    spec = importlib.util.spec_from_file_location("surface_census", ROOT / CENSUS)
    if spec is None or spec.loader is None:
        fail(f"cannot load {CENSUS}; restore it with git checkout -- {CENSUS}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


census = load_census()


@dataclass(frozen=True)
class Document:
    """One document to read: a registered golden's source, or a stored spec named by its SHA-256."""

    kind: str
    key: str
    path: Path
    name: str


def documents(population: Path, store: Path) -> list[Document]:
    """Every registered golden source, then every unsettled stored spec."""
    fixtures = ROOT / FIXTURES
    found = [
        Document("golden", source.fixture, source.path, source.fixture)
        for source in census.registered_sources(fixtures, fixtures / "corpus-sources", False)
    ]
    csv.field_size_limit(1 << 30)
    try:
        with population.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
    except OSError as error:
        fail(f"cannot read the population {population} ({error}); pass --population")
    for row in rows:
        digest, name, outcome = row.get("sha256"), row.get("document"), row.get("outcome")
        if not digest or not SHA.fullmatch(digest) or not name or not outcome:
            fail(f"{population} holds a row without a sha256, document and outcome: {row}")
        if outcome == "unsettled":
            found.append(Document("pool", digest, store / digest, name))
    missing = [document for document in found if not document.path.is_file()]
    if missing:
        fail(
            f"{len(missing)} documents have no bytes, first {missing[0].path}; "
            "restore them with tools/witness-search/population_screen.py acquire"
        )
    return found


# --- readings -----------------------------------------------------------------


def source_identity() -> dict[str, str]:
    """What a reading depends on beside the document: the census script and crozier's `src/`."""
    digest = hashlib.sha256()
    for path in sorted((ROOT / "src").rglob("*.rs")):
        digest.update(path.relative_to(ROOT).as_posix().encode() + b"\0" + path.read_bytes() + b"\0")
    return {"census": hashlib.sha256((ROOT / CENSUS).read_bytes()).hexdigest(), "src": digest.hexdigest()}


def claim_readings(directory: Path) -> None:
    """Refuse a directory of another source's readings; name this source in a new one."""
    directory.mkdir(parents=True, exist_ok=True)
    record, identity = directory / "readings.json", source_identity()
    if record.is_file():
        try:
            held = json.loads(record.read_text(encoding="utf-8"))
        except ValueError as error:
            fail(f"{record} is not JSON ({error}); move {directory} aside and re-run to measure again")
        if held != identity:
            fail(f"{directory} holds readings of another census or src/; pass an empty --readings to measure again")
    elif any(directory.glob("*.jsonl*")):
        fail(f"{directory} holds readings but no readings.json naming their source; pass an empty --readings")
    else:
        record.write_text(json.dumps(identity, indent=2) + "\n", encoding="utf-8")


def stored(directory: Path, name: str) -> Iterator[dict[str, Any]]:
    """Every reading kept under `name`, the compressed file first; a line cut short by a stop is skipped."""
    packed, plain = directory / f"{name}.jsonl.zst", directory / f"{name}.jsonl"
    if packed.is_file():
        with subprocess.Popen(["zstd", "-dc", str(packed)], stdout=subprocess.PIPE, text=True) as run:
            assert run.stdout is not None
            yield from map(json.loads, run.stdout)
        if run.returncode != 0:
            fail(f"zstd could not read {packed} (exit {run.returncode})")
    if plain.is_file():
        with plain.open(encoding="utf-8") as handle:
            yield from (json.loads(line) for line in handle if line.endswith("\n"))


def is_foreign(item: str) -> bool:
    return any(FOREIGN.search(part) for part in item.split("\t"))


class PairedCensus(census.Census):
    """The census walk, also keeping each object's own set of single-feature selectors."""

    def __init__(self, document: Any, **kwargs: Any) -> None:
        super().__init__(document, **kwargs)
        self.objects: set[frozenset[str]] = set()
        self.open: list[set[str]] = [set()]
        opened = self.open

        class Recording(defaultdict[str, int]):
            def __setitem__(self, selector: str, count: int) -> None:
                super().__setitem__(selector, count)
                opened[-1].add(selector)

        self.counts = Recording(int)

    def walk(self, *args: Any, **kwargs: Any) -> Any:
        self.open.append(set())
        try:
            return super().walk(*args, **kwargs)
        finally:
            self.objects.add(frozenset(s for s in self.open.pop() if not census.is_conjunction(s)))

    def pairs(self) -> set[str]:
        return {
            f"{first}\t{second}"
            for members in self.objects
            for ordered in [sorted(members)]
            for index, first in enumerate(ordered)
            for second in ordered[index + 1 :]
        }


def read_census(document: Document) -> dict[str, Any]:
    """One census reading: its selectors and same-object pairs, or why it could not be read."""

    def late(*_: object) -> None:
        raise TimeoutError(f"over {CENSUS_SECONDS} s")

    signal.signal(signal.SIGALRM, late)
    signal.alarm(CENSUS_SECONDS)
    reading: dict[str, Any] = {"kind": document.kind, "key": document.key, "bytes": document.path.stat().st_size}
    try:
        text = document.path.read_text(encoding="utf-8").lstrip("\ufeff")
        parsed = json.loads(text) if text.lstrip()[:1] == "{" else census._YamlReader(document.path, text).load()
        context: dict[str, Any] = {}
        if document.kind == "golden":
            fixtures = ROOT / FIXTURES
            context = {
                "root_path": document.path,
                "tree_paths": census.pinned_tree_paths(fixtures, fixtures / "corpus-sources", document.key),
            }
        walk = PairedCensus(parsed, **context)
        walk.walk(parsed, "openapi", "openapi", frozenset())
        walk.finish()
        return reading | {"sel": sorted(walk.counts), "same": sorted(walk.pairs())}
    except Exception as error:
        return reading | {"err": f"{type(error).__name__}: {str(error)[-200:]}"}
    finally:
        signal.alarm(0)


def llvm_tool(name: str) -> str:
    sysroot = subprocess.run(["rustc", "--print", "sysroot"], cwd=ROOT, capture_output=True, text=True, check=True)
    found = sorted(Path(sysroot.stdout.strip()).glob(f"lib/rustlib/*/bin/{name}"))
    if not found:
        fail(f"no {name} in the Rust toolchain; run `just bootstrap`")
    return str(found[0])


def executed_regions(profiles: list[Path], scratch: Path, profdata: str, cov: str) -> list[str]:
    merged = scratch / "merged"
    subprocess.run([profdata, "merge", "-sparse", *map(str, profiles), "-o", str(merged)], check=True)
    sources = {str(ROOT / "src" / f"{name}.rs"): name for name in GENERATOR}
    export = [cov, "export", "-format=text", f"-instr-profile={merged}", str(ROOT / BINARY), *sources]
    report = json.loads(subprocess.run(export, capture_output=True, check=True).stdout)
    hit: set[str] = set()
    for function in report["data"][0]["functions"]:
        names = [sources.get(filename) for filename in function["filenames"]]
        for line, column, end_line, end_column, count, file_id, _expanded, region_kind in function["regions"]:
            if count > 0 and region_kind == 0 and names[file_id]:
                hit.add(f"{names[file_id]}:{line}:{column}:{end_line}:{end_column}")
    return sorted(hit)


def read_paths(document: Document, profdata: str, cov: str) -> dict[str, Any]:
    """One generator-path reading: how crozier ended in each enum mode, and the regions it ran."""
    with tempfile.TemporaryDirectory(prefix="spec-pool-coverage-") as directory:
        scratch, source = Path(directory), document.path
        if document.kind == "pool":
            source = scratch / ("openapi.json" if document.name.endswith(".json") else "openapi.yaml")
            source.symlink_to(document.path)
        environment = {k: v for k, v in os.environ.items() if not k.startswith("CROZIER_")}
        environment |= {"RAYON_NUM_THREADS": "2", "LLVM_PROFILE_FILE": f"{scratch}/%p-%m.profraw"}
        status = []
        for mode in MODES:
            command = [str(ROOT / BINARY), "generate", "--spec", str(source), "--output", str(scratch / mode)]
            command += ["--package-name", "fern", "--project-name", "default_package_name", "--enum-type", mode]
            try:
                run = subprocess.run(
                    command, capture_output=True, text=True, timeout=GENERATE_SECONDS, env=environment, cwd=scratch
                )
                status.append("ok" if run.returncode == 0 else f"exit {run.returncode}: {run.stderr.strip()[:300]}")
            except subprocess.TimeoutExpired:
                status.append("timeout")
        reading: dict[str, Any] = {"kind": document.kind, "key": document.key, "status": status}
        profiles = sorted(scratch.glob("*.profraw"))
        return reading | ({"hit": executed_regions(profiles, scratch, profdata, cov)} if profiles else {})


def build_instrumented() -> None:
    command = ["cargo", "llvm-cov", "--locked", "--no-report", "run", "--profile", "e2e", "-p", "crozier"]
    built = subprocess.run([*command, "--bin", "crozier", "--", "--version"], cwd=ROOT, capture_output=True, text=True)
    if built.returncode != 0 or not (ROOT / BINARY).is_file():
        fail(f"the instrumented build failed (exit {built.returncode}): {built.stderr[-1500:]}")


def record(target: Path, readings: Iterable[dict[str, Any]]) -> None:
    with target.open("a", encoding="utf-8") as handle:
        for reading in readings:
            handle.write(json.dumps(reading) + "\n")
            handle.flush()


def measure(directory: Path, wanted: list[Document], unmeasured: set[str], workers: int) -> None:
    """Take every reading the directory lacks; an interrupted run resumes where it stopped."""
    wanted = sorted(wanted, key=lambda document: document.path.stat().st_size)
    held = {reading["key"] for reading in stored(directory, "census")}
    left = [document for document in wanted if document.key not in held]
    if left:
        print(f"spec-pool-coverage: reading the census of {len(left)} documents", file=sys.stderr)
        with multiprocessing.get_context("fork").Pool(workers, maxtasksperchild=50) as pool:
            record(directory / "census.jsonl", pool.imap_unordered(read_census, left))
    held = {reading["key"] for reading in stored(directory, "paths")} | unmeasured
    left = [document for document in wanted if document.key not in held]
    if left:
        cache = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "crozier"
        cache.mkdir(parents=True, exist_ok=True)
        print(f"spec-pool-coverage: reading the generator paths of {len(left)} documents", file=sys.stderr)
        with (cache / "instrumented-measurement.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            build_instrumented()
            profdata, cov = llvm_tool("llvm-profdata"), llvm_tool("llvm-cov")
            with ThreadPoolExecutor(workers) as threads:
                record(directory / "paths.jsonl", threads.map(lambda d: read_paths(d, profdata, cov), left))


# --- the report ---------------------------------------------------------------


@dataclass
class Findings:
    """The readings reduced to what no golden has. An item is `(kind, name)`."""

    golden: Counter[str] = field(default_factory=Counter)
    new: dict[str, set[tuple[str, str]]] = field(default_factory=dict)
    unread: dict[str, str] = field(default_factory=dict)
    refused: dict[str, str] = field(default_factory=dict)
    unprobed: set[str] = field(default_factory=set)
    size: dict[str, int] = field(default_factory=dict)


def find(directory: Path, wanted: list[Document]) -> Findings:
    """Two passes over each file, so no more than the new items is ever held."""
    kind_of, found = {document.key: document.kind for document in wanted}, Findings()
    foreign: dict[str, bool] = {}

    def features(names: list[str]) -> Iterator[str]:
        for name in names:
            if name not in foreign:
                foreign[name] = is_foreign(name)
            if not foreign[name]:
                yield name

    status: dict[str, list[str]] = {}
    golden_paths: set[str] = set()
    for reading in stored(directory, "paths"):
        if kind_of.get(reading["key"]) == "golden":
            golden_paths.update(reading.get("hit", ()))
        elif reading["key"] in kind_of:
            status[reading["key"]] = reading["status"]
    generates = {key for key, modes in status.items() if set(modes) == {"ok"}}
    found.refused = {key: next(s for s in modes if s != "ok") for key, modes in status.items() if key not in generates}
    found.unprobed = {key for key, kind in kind_of.items() if kind == "pool" and key not in status}
    golden: dict[str, set[str]] = {"sel": set(), "same": set()}
    for reading in stored(directory, "census"):
        key = reading["key"]
        if key not in kind_of:
            continue
        found.size[key] = reading.get("bytes", 0)
        if "err" in reading:
            found.unread[key] = reading["err"]
        elif kind_of[key] == "golden":
            for name, held in golden.items():
                held.update(features(reading[name]))
    found.golden.update({"feature": len(golden["sel"]), "path": len(golden_paths), "pair": len(golden["same"])})
    new: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for reading in stored(directory, "census"):
        if kind_of.get(reading["key"]) == "pool" and "err" not in reading:
            for kind, name in (("feature", "sel"), ("pair", "same")):
                new[reading["key"]].update((kind, f) for f in features(reading[name]) if f not in golden[name])
    for reading in stored(directory, "paths"):
        if reading["key"] in generates:
            new[reading["key"]].update(("path", region) for region in set(reading.get("hit", ())) - golden_paths)
    found.new = {key: items for key, items in new.items() if items}
    found.new.update({key: set() for key in generates if key not in found.new})
    return found


@dataclass(frozen=True)
class Choice:
    """One chosen spec and the new items it added to those chosen before it."""

    key: str
    added: int


def cover(sets: dict[str, set[tuple[str, str]]], left: set[tuple[str, str]], size: dict[str, int]) -> list[Choice]:
    """The greedy cover of `left`: the most items each time, then the smaller document, then its SHA-256."""
    heap = [(-len(items & left), size[key], key) for key, items in sets.items() if items & left]
    heapq.heapify(heap)
    chosen: list[Choice] = []
    left = set(left)
    while left and heap:
        _, bytes_, key = heapq.heappop(heap)
        gain = len(sets[key] & left)
        if not gain:
            continue
        if heap and (-gain, bytes_) > heap[0][:2]:
            heapq.heappush(heap, (-gain, bytes_, key))
            continue
        chosen.append(Choice(key, gain))
        left -= sets[key]
    return chosen


def read_screened(path: Path) -> dict[str, str]:
    """What Fern did with each spec already run, by SHA-256."""
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
    except OSError as error:
        fail(f"cannot read the screened specs {path} ({error}); pass --screened a TSV of sha256 and outcome")
    screened: dict[str, str] = {}
    for row in rows:
        digest, outcome = row.get("sha256") or "", row.get("outcome")
        if not SHA.fullmatch(digest) or outcome not in OUTCOMES or digest in screened:
            fail(f"{path} needs one row per sha256 with an outcome of {', '.join(OUTCOMES)}, not {row}")
        screened[digest] = outcome
    return screened


def accepted_items(found: Findings, screened: dict[str, str]) -> set[tuple[str, str]]:
    """The new items the specs Fern accepted hold, crozier's own refusals included."""
    return set().union(*(found.new.get(key, set()) for key, outcome in screened.items() if outcome == "accepted"))


def open_pairs(found: Findings, screened: dict[str, str]) -> list[tuple[int, int, str]]:
    """Each new pair of a spec crozier generates that no accepted spec has: its holders, those not run, its name."""
    holders: dict[str, list[str]] = defaultdict(list)
    for key, items in found.new.items():
        if key not in found.refused and key not in found.unprobed:
            for kind, name in items:
                if kind == "pair":
                    holders[name].append(key)
    held = accepted_items(found, screened)
    return sorted(
        (len(keys), sum(key not in screened for key in keys), name.replace("\t", " + "))
        for name, keys in holders.items()
        if ("pair", name) not in held
    )


def choose(found: Findings, screened: dict[str, str]) -> list[tuple[str, Choice]]:
    """Part B (features and paths) in order, then part C (the pairs B's specs do not hold).

    Both start from what the accepted `screened` specs hold and pass over every spec already run.
    """
    passed = found.refused.keys() | found.unprobed | screened.keys()
    generating = {key: items for key, items in found.new.items() if key not in passed}
    held = accepted_items(found, screened)
    first = {key: {item for item in items if item[0] != "pair"} for key, items in generating.items()}
    part_b = cover(first, set().union(*first.values()) - held, found.size)
    held = held.union(*(generating[choice.key] for choice in part_b))
    part_c = cover(generating, set().union(*generating.values()) - held, found.size)
    return [("B", choice) for choice in part_b] + [("C", choice) for choice in part_c]


def refusal_class(message: str) -> str:
    typed = TYPED.search(message)
    if typed:
        return typed.group(1)
    return next((name for text, name in UNTYPED if text in message), "untyped: not parseable as YAML or JSON")


def plain(message: str) -> str:
    """One line of a refusal, without the scratch directory it was read in."""
    return re.sub(r"\s+", " ", re.sub(r"/tmp/\S+?/", "", message))[:250]


def write_table(path: Path, header: tuple[str, ...], rows: Iterable[tuple[object, ...]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


OPEN_HEADER = ("specs", "not_run", "pair")


def report_open(found: Findings, screened: dict[str, str], top: int, say: Callable[[str], None]) -> None:
    outcomes = Counter(screened.values())
    left = open_pairs(found, screened)
    say(
        f"new pairs without an accepted spec: {len(left)}, {sum(bool(not_run) for _, not_run, _ in left)} of them in a "
        f"spec not run; Fern ran {', '.join(f'{outcomes[name]} {name}' for name in OUTCOMES)}"
    )
    say("\t".join(OPEN_HEADER))
    for row in left[:top] if top else left:
        say("\t".join(map(str, row)))


def report(
    found: Findings,
    wanted: list[Document],
    screened: dict[str, str],
    top: int,
    output: Path | None,
    say: Callable[[str], None],
) -> None:
    names = {document.key: document.name for document in wanted}
    pool = sum(document.kind == "pool" for document in wanted)
    generating = {key: found.new[key] for key in found.new if key not in found.refused and key not in found.unprobed}
    say(
        f"{pool} stored specs beside {len(wanted) - pool} golden sources: crozier generates {len(generating)}, "
        f"refuses {len(found.refused)}; {len(found.unprobed)} without a generator-path reading; "
        f"{len(found.unread)} the census cannot read"
    )
    exercised: Counter[tuple[str, str]] = Counter(item for items in generating.values() for item in items)
    say("\nnew items by kind\nkind\tgoldens have\tnew\tspecs with one")
    for kind in KINDS:
        holders = sum(any(item[0] == kind for item in items) for items in generating.values())
        say(f"{kind}\t{found.golden[kind]}\t{sum(item[0] == kind for item in exercised)}\t{holders}")
    others = {item for key in found.unprobed for item in found.new.get(key, ())} - set(exercised)
    say(f"items only the specs without a path reading have: {dict(Counter(kind for kind, _ in others)) or 'none'}")
    for kind in KINDS:
        ranked = sorted((-count, name.replace("\t", " + ")) for (k, name), count in exercised.items() if k == kind)
        say(f"\nnew {kind}s\nspecs\t{kind}")
        for count, name in ranked[:top] if top else ranked:
            say(f"{-count}\t{name}")
    chosen = choose(found, screened)
    parts = Counter(part for part, _ in chosen)
    say(f"\nchosen specs, in order: {parts['B']} in part B, {parts['C']} in part C")
    rows = [(i, p, c.key, names[c.key], found.size[c.key], c.added) for i, (p, c) in enumerate(chosen, 1)]
    header = ("order", "part", "sha256", "document", "bytes", "new_items_added")
    say("\t".join(header))
    for row in rows[:top] if top else rows:
        say("\t".join(map(str, row)))
    if screened:
        say("")
        report_open(found, screened, top, say)
    classes = {key: refusal_class(message) for key, message in found.refused.items()}
    say(
        f"\nrefusals by class: {len(classes)} specs, {len(set(classes.values()))} classes "
        "(new: neither a golden nor a spec crozier generates has it)\nspecs\tnew features\tnew pairs\tclass"
    )
    adds: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for key, name in classes.items():
        adds[name] |= found.new.get(key, set()) - set(exercised)
    for name, count in Counter(classes.values()).most_common():
        kinds = Counter(kind for kind, _ in adds[name])
        say(f"{count}\t{kinds['feature']}\t{kinds['pair']}\t{name}")
    if output:
        output.mkdir(parents=True, exist_ok=True)
        write_table(output / "chosen.tsv", header, rows)
        items = sorted((kind, name.replace("\t", " + "), count) for (kind, name), count in exercised.items())
        write_table(output / "new-items.tsv", ("kind", "item", "specs"), items)
        refused = sorted((classes[k], names[k], k, plain(m)) for k, m in found.refused.items())
        lost = sorted((name, kind, item.replace("\t", " + ")) for name, items in adds.items() for kind, item in items)
        write_table(output / "refused-items.tsv", ("class", "kind", "item"), lost)
        if screened:
            write_table(output / "open-pairs.tsv", OPEN_HEADER, open_pairs(found, screened))
        write_table(output / "refusals.tsv", ("class", "document", "sha256", "message"), refused)


def main(argv: list[str] | None = None) -> int:
    cache = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "crozier"
    parser = argparse.ArgumentParser(prog="spec-pool-coverage.py", description=(__doc__ or "").split("\n", 1)[0])
    parser.add_argument(
        "--readings", type=Path, default=cache / "spec-pool" / "coverage", help="where readings are kept"
    )
    parser.add_argument(
        "--store", type=Path, default=cache / "witness-populations", help="the stored specs, by SHA-256"
    )
    parser.add_argument("--population", type=Path, default=ROOT / POPULATION, help="the settlement table to read")
    parser.add_argument("--output", type=Path, help="also write the whole tables here")
    parser.add_argument("--workers", type=int, default=4, help="documents read at once (default 4)")
    parser.add_argument("--top", type=int, default=0, help="print only this many rows of each list (default: all)")
    parser.add_argument("--unmeasured", action="append", default=[], metavar="PREFIX")
    parser.add_argument("--screened", type=Path, metavar="TSV", help="what Fern did with the specs already run")
    parser.add_argument("--only-open", action="store_true", help="print only the pairs without an accepted spec")
    args = parser.parse_args(argv)
    if args.workers < 1 or args.top < 0:
        parser.error("--workers is at least 1 and --top at least 0")
    if args.only_open and (not args.screened or args.output):
        parser.error("--only-open needs --screened and takes no --output")
    screened = read_screened(args.screened) if args.screened else {}
    sys.setrecursionlimit(20000)
    wanted = documents(args.population, args.store)
    unmeasured = {
        document.key
        for prefix in args.unmeasured
        for document in wanted
        if document.kind == "pool" and document.name.startswith(prefix)
    }
    claim_readings(args.readings)
    measure(args.readings, wanted, unmeasured, args.workers)
    found = find(args.readings, wanted)
    if args.only_open:
        report_open(found, screened, args.top, print)
    else:
        report(found, wanted, screened, args.top, args.output, print)
    return 0


if __name__ == "__main__":
    sys.exit(main())
