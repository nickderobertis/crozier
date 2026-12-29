"""`just spec-pool-coverage` over a small tree of goldens and specs, and the committed record it writes.

The small tree's generator paths are what a real instrumented crozier ran for each of its
documents, recorded in `data/spec-pool-coverage-paths.jsonl.xz`. After changing a document
here, record them again (it builds crozier instrumented) with

    uv run --locked python tools/surface-census/tests/spec_pool_coverage_test.py record
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import lzma
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest
from collections import defaultdict
from enum import StrEnum
from pathlib import Path
from types import ModuleType
from typing import Any, NamedTuple
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "tools" / "surface-census" / "spec-pool-coverage.py"
MEASURED = Path(__file__).resolve().parent / "data" / "spec-pool-coverage-paths.jsonl.xz"
RECORD = Path("docs/openapi-surface/spec-pool-coverage")
SETTLEMENT = Path("docs/openapi-surface/witness-search-combination-populations/settlement.tsv")
CLASSES = Path("docs/fern-refusals/classes.tsv")
SPECS_COVERED = 3306

HEAD = """openapi: 3.0.3
info: {title: Pets, version: "1"}
paths:
  /pets:
    get:
      operationId: listPets
      parameters:
        - {name: limit, in: query, schema: {type: integer}}
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Pet"}
components:
  schemas:
    Pet:
      type: object
      properties:
        id: {type: string}
"""
# Two features on two properties: each is the baseline's, and no object declares both.
SPLIT = "        name: {type: string, maxLength: 9}\n        tag: {type: string, deprecated: true}\n"
# The same two on one property, which is a pair no baseline golden has.
JOINED = "        name: {type: string, maxLength: 9, deprecated: true}\n"
# A feature of its own, and the generator code a map takes.
MAPPED = "        labels: {type: object, additionalProperties: {type: string}}\n"
UNIQUE = "        codes: {type: array, uniqueItems: true, items: {type: string}}\n"
PATTERNED = '        code: {type: string, pattern: "^a"}\n'
# Vendor extensions and custom formats, types and schemes, which are no features; crozier's own extension is one.
FOREIGN = """        id2: {type: string, format: vendor-id, x-vendor-column: id}
        kind: {type: vendor-kind}
        name: {type: string, x-crozier-type-name: PetName}
  securitySchemes:
    odd: {type: http, scheme: vendor}
"""
# crozier refuses it, as it names a response the document does not declare.
DANGLING = HEAD.replace("components:\n", '        "404": {$ref: "#/components/responses/Missing"}\ncomponents:\n')


class Golden(NamedTuple):
    """A golden of the small tree: its `CORPUS.md` row number and its committed source."""

    row: int
    source: str


GOLDENS = {"baseline-pets": Golden(7313, HEAD + SPLIT), "mapped-pets": Golden(7314, HEAD + SPLIT + MAPPED)}
SPECS = {
    "split": HEAD.replace("Pets", "Split") + SPLIT,
    "joined": HEAD.replace("Pets", "Joined") + JOINED,
    "mapped": HEAD.replace("Pets", "Mapped") + MAPPED,
    "patterned": HEAD.replace("Pets", "Patterned") + PATTERNED,
    "unique": HEAD.replace("Pets", "Unique") + UNIQUE,
    "foreign": HEAD.replace("Pets", "Foreign") + FOREIGN,
    "refused": DANGLING.replace("Pets", "Refused"),
    "copy": DANGLING.replace("Pets", "Copy") + PATTERNED,
}
PAIR = "schema.deprecated + schema.maxLength"
E2E = """const {constant}: Corpus = Corpus {{
    api: "{name}",
    unmatched: &[],
}};
#[test]
fn {test}_matches_fern_output() {{
    assert_committed_corpus_matches(&{constant});
}}
"""


class Fern(StrEnum):
    """What Fern did with a spec it was run on."""

    ACCEPTED = "accepted"
    REFUSED = "refused"
    EMPTY_SDK = "empty-sdk"
    NO_VERDICT = "no-verdict"


class Verdict(NamedTuple):
    """A row of `fern-verdicts.tsv` after its `sha256`."""

    fern: Fern
    said: str = ""
    task: str = ""


class Item(NamedTuple):
    """What identifies a row of `items.tsv`."""

    kind: str
    item: str


class Holding(NamedTuple):
    """The rest of that row: the golden that exercises the item, or why none does."""

    golden: str
    reason: str


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def table(path: Path) -> list[dict[str, str]]:
    header, *lines = path.read_text(encoding="utf-8").splitlines()
    return [dict(zip(header.split("\t"), line.split("\t"), strict=True)) for line in lines]


def write_rows(path: Path, *rows: tuple[str, ...]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join("\t".join(row) + "\n" for row in rows), encoding="utf-8")


class Tree:
    """A repository of a few goldens and stored specs, laid out as the command reads the real one."""

    def __init__(self, directory: Path) -> None:
        self.root, self.store, self.readings = (directory / name for name in ("tree", "store", "readings"))
        self.paths = directory / "paths.jsonl.xz"
        shutil.copyfile(MEASURED, self.paths) if MEASURED.is_file() else None
        self.store.mkdir()
        fixtures = self.root / "tests" / "fixtures"
        for name, golden in GOLDENS.items():
            (fixtures / name / "expected").mkdir(parents=True)
            self.golden(name).parent.mkdir(parents=True)
            self.golden(name).write_bytes(golden.source.encode())
        rows = [
            f"| {golden.row} | `{name}` | github-raw | https://example.test/{name}/openapi.yaml | `main` | MIT | committed | n |"
            for name, golden in GOLDENS.items()
        ]
        header = [
            "| # | Fixture | Fetch | URL | Pinned ref | License | Decision | Notes |",
            "|---|---|---|---|---|---|---|---|",
        ]
        (fixtures / "CORPUS.md").write_text("\n".join([*header, *rows]) + "\n", encoding="utf-8")
        e2e = self.root / "crates" / "crozier-e2e" / "tests" / "e2e.rs"
        e2e.parent.mkdir(parents=True)
        names = [(name, name.replace("-", "_")) for name in GOLDENS]
        e2e.write_text("".join(E2E.format(constant=c.upper(), name=n, test=c) for n, c in names), encoding="utf-8")
        write_rows(
            self.root / CLASSES,
            ("class", "fern_stage", "fern_exit", "diagnostic"),
            ("unresolved-reference", "check", "1", "Missing does not exist"),
        )
        self.specs: dict[str, str] = dict(SPECS)
        self.verdicts = {
            "patterned": Verdict(Fern.REFUSED, said="a pattern it cannot read"),
            "unique": Verdict(Fern.ACCEPTED, task="catalog-goldens"),
        }
        self.copies = {"copy": "refused"}
        self.publish()

    def golden(self, name: str) -> Path:
        return self.root / "tests" / "fixtures" / "corpus-sources" / name / "openapi.yaml"

    def publish(self) -> None:
        """Store the specs by digest and write the files the command reads of them."""
        for text in self.specs.values():
            (self.store / sha(text)).write_bytes(text.encode())
        named = sorted((sha(text), f"example/{name}.yaml") for name, text in self.specs.items())
        write_rows(self.root / SETTLEMENT, ("sha256", "document", "outcome"), *((*row, "unsettled") for row in named))
        columns = ("answer", "crozier", "new_features", "new_pairs", "new_paths", "held_by", "detail")
        record = self.root / RECORD
        write_rows(record / "specs.tsv", ("sha256", "document", *columns), *((*row, *[""] * 7) for row in named))
        verdicts = sorted((sha(self.specs[name]), *row) for name, row in self.verdicts.items())
        write_rows(record / "fern-verdicts.tsv", ("sha256", *Verdict._fields), *verdicts)
        copies = [(sha(self.specs[name]), sha(self.specs[of])) for name, of in self.copies.items()]
        write_rows(record / "release-copies.tsv", ("sha256", "read_on"), *copies)

    def run(self, *extra: str) -> subprocess.CompletedProcess[str]:
        where = ["--root", str(self.root), "--store", str(self.store), "--readings", str(self.readings)]
        return subprocess.run([sys.executable, str(SCRIPT), *where, *extra], capture_output=True, text=True)

    def take(self) -> dict[str, dict[str, str]]:
        """Each spec's row after a run that builds nothing, by its short name."""
        run = self.run("--paths", str(self.paths))
        assert run.returncode == 0, run.stderr
        self.said = run.stdout
        return {
            re.sub(r"example/(.*)\.yaml", r"\1", row["document"]): row
            for row in table(self.root / RECORD / "specs.tsv")
        }

    def items(self) -> dict[Item, Holding]:
        rows = table(self.root / RECORD / "items.tsv")
        return {Item(row["kind"], row["item"]): Holding(row["golden"], row["reason"]) for row in rows}

    def measured(self) -> dict[str, dict[str, Any]]:  # a test rewrites its fields, of the wrong type too
        with lzma.open(self.paths, "rt", encoding="utf-8") as handle:
            return {reading["key"]: reading for reading in map(json.loads, handle)}

    def remeasured(self, readings: dict[str, dict[str, object]]) -> None:
        with lzma.open(self.paths, "wt", encoding="utf-8") as handle:
            handle.writelines(json.dumps(reading) + "\n" for reading in readings.values())


class SmallTreeCase(unittest.TestCase):
    def setUp(self) -> None:
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.tree = Tree(Path(scratch.name))


class FeaturesAndPairsTests(SmallTreeCase):
    def test_each_spec_gets_its_answer_and_each_new_item_its_golden_or_reason(self) -> None:
        rows = self.tree.take()

        self.assertEqual(
            {name: (row["answer"], row["crozier"]) for name, row in rows.items()},
            {
                "split": ("nothing-new", "generates"),
                "joined": ("new", "generates"),
                "mapped": ("new", "generates"),
                "patterned": ("new", "generates"),
                "unique": ("new", "generates"),
                "foreign": ("new", "generates"),
                "refused": ("refused", "unresolved-reference"),
                "copy": ("represented", "unresolved-reference"),
            },
        )
        items = self.tree.items()
        # A pair on one object is found; the same two features on two objects are none, and neither is new alone.
        self.assertEqual((rows["joined"]["new_features"], rows["joined"]["new_pairs"]), ("0", "1"))
        self.assertIn(("pair", PAIR), items)
        self.assertEqual((rows["split"]["new_features"], rows["split"]["new_pairs"]), ("0", "0"))
        for held in ("schema.maxLength", "schema.deprecated", "schema.type=string"):
            self.assertNotIn(("feature", held), items)
        self.assertEqual(items[Item("feature", "schema.additionalProperties")], Holding("mapped-pets", ""))
        self.assertRegex(
            items[Item("feature", "schema.uniqueItems")].reason,
            r"^`catalog-goldens` registers [0-9a-f]{12} \(example/unique",
        )
        self.assertIn(
            "no golden can hold it, of the specs that have it Fern refuses",
            items[Item("feature", "schema.pattern")].reason,
        )
        self.assertIn("no task registers a spec that has it", items[Item("pair", PAIR)].reason)
        for golden, reason in items.values():
            self.assertNotEqual(bool(golden), bool(reason))

        self.assertEqual(rows["mapped"]["held_by"], "mapped-pets")
        self.assertIn("`catalog-goldens` registers", rows["unique"]["detail"])
        self.assertEqual([rows["refused"][f"new_{kind}"] for kind in ("features", "pairs", "paths")], ["", "", ""])
        self.assertIn("Fern was not run on it; Fern refuses the class, `fern check` exits 1", rows["refused"]["detail"])
        self.assertIn(f"read on {sha(SPECS['refused'])[:12]} (example/refused.yaml)", rows["copy"]["detail"])
        self.assertIn("8 specs: 1 nothing-new, 5 new, 1 refused, 1 represented", self.tree.said)

    def test_a_vendor_s_extensions_and_custom_values_are_no_features(self) -> None:
        self.tree.take()
        named = {feature for _, item in self.tree.items() for feature in item.split(" + ")}
        self.assertIn("schema.x-crozier-type-name", named)
        self.assertIn("securityScheme.scheme", named)
        for foreign in (
            *("schema.x-vendor-column", "schema.format=vendor-id"),
            *("schema.type=vendor-kind", "securityScheme.scheme=vendor"),
        ):
            self.assertNotIn(foreign, named)

    def open_features(self) -> int:
        """How many new features the last run said a golden could hold and nothing says one will."""
        [features] = [line for line in self.tree.said.splitlines() if line.startswith("feature\t")]
        return int(features.split("\t")[-1])

    def test_what_fern_did_with_its_only_spec_decides_whether_an_item_can_be_held(self) -> None:
        self.tree.take()  # Fern refuses it here, so its feature is not among the open ones.
        before = self.open_features()
        spec = sha(SPECS["patterned"])[:12]
        for fern, reason, still_open in (
            (
                Fern.EMPTY_SDK,
                f"no golden can hold it, of the specs that have it Fern writes an empty SDK for {spec}",
                0,
            ),
            (Fern.NO_VERDICT, f"no golden can hold it, of the specs that have it Fern gave no verdict on {spec}", 0),
            (Fern.ACCEPTED, f"no task registers a spec that has it, of the specs that have it Fern accepts {spec}", 1),
        ):
            with self.subTest(fern):
                self.tree.verdicts["patterned"] = Verdict(fern)
                self.tree.publish()
                detail = self.tree.take()["patterned"]["detail"]
                self.assertEqual(self.tree.items()[Item("feature", "schema.pattern")], Holding("", reason))
                self.assertIn(reason, detail)
                self.assertEqual(self.open_features(), before + still_open)

    def test_a_task_s_spec_is_held_by_its_golden_once_registered(self) -> None:
        self.assertIn("`catalog-goldens` registers", self.tree.take()["unique"]["detail"])
        name, spec = "mapped-pets", sha(SPECS["unique"])
        self.tree.golden(name).write_bytes(SPECS["unique"].encode())
        readings = self.tree.measured()
        readings[name] = readings[spec] | {"key": name}
        self.tree.remeasured(readings)
        row = self.tree.take()["unique"]
        self.assertEqual((row["held_by"], row["detail"]), (name, ""))
        self.assertEqual(self.tree.items()[Item("feature", "schema.uniqueItems")], Holding(name, ""))
        self.assertNotIn("`catalog-goldens`", (self.tree.root / RECORD / "README.md").read_text(encoding="utf-8"))

    def test_the_fewest_specs_a_task_registers_are_named_for_what_a_spec_brings(self) -> None:
        readings = self.tree.measured()
        ran = {region for name in ("unique", "patterned") for region in readings[sha(SPECS[name])]["regions"]}

        def add(name: str) -> None:
            text = HEAD.replace("Pets", name) + UNIQUE + PATTERNED
            self.tree.specs[name] = text
            readings[sha(text)] = {
                "key": sha(text),
                "digest": sha(text),
                "status": ["ok", "ok"],
                "regions": sorted(ran),
            }

        add("several")
        self.tree.verdicts["patterned"] = Verdict(Fern.ACCEPTED, task="matching-goldens")
        self.tree.publish()
        self.tree.remeasured(readings)
        detail = self.tree.take()["several"]["detail"]
        # Neither holds everything, so both are named.
        self.assertIn(f"`catalog-goldens` registers {sha(SPECS['unique'])[:12]}", detail)
        self.assertIn(f"`matching-goldens` registers {sha(SPECS['patterned'])[:12]}", detail)

        add("everything")
        self.tree.verdicts["everything"] = Verdict(Fern.ACCEPTED, task="holds-goldens")
        self.tree.publish()
        self.tree.remeasured(readings)
        detail = self.tree.take()["several"]["detail"]
        self.assertIn(f"`holds-goldens` registers {sha(self.tree.specs['everything'])[:12]}", detail)
        self.assertEqual(detail.count(" registers "), 1)

    def test_a_refusal_is_classed_by_what_crozier_said(self) -> None:
        spec = sha(SPECS["patterned"])
        readings = self.tree.measured()
        for status, refused_as in (
            ("timeout", "untyped: no answer in 150 s"),
            ("exit 1: crozier: ruff failed on the output", "invalid-python-generated"),
            ("exit 1: crozier: duplicate entry `a`", "untyped: duplicate key"),
            ("exit 1: crozier: something else", "untyped: not parseable as YAML or JSON"),
            (
                "exit 1: crozier: could not parse OpenAPI document /t/openapi.yaml: unparseable-document: error: line 9",
                "unparseable-document",
            ),
            (
                "exit 1: crozier: could not resolve remote $ref `./a.yaml` in /t/openapi.yaml: "
                "unresolved-reference: could not read /t/a.yaml",
                "unresolved-reference",
            ),
        ):
            with self.subTest(status):
                self.tree.remeasured(readings | {spec: readings[spec] | {"status": ["ok", status], "regions": []}})
                row = self.tree.take()["patterned"]
                self.assertEqual((row["answer"], row["crozier"]), ("refused", refused_as))
                self.assertEqual(row["detail"], "Fern refuses it: a pattern it cannot read")

    def test_a_refusal_after_long_warnings_is_kept_as_its_status(self) -> None:
        warning = "crozier: warning: openapi.yaml#/components/schemas/A: $ref `../b.yaml#B` names ../b.yaml " * 4
        error = "crozier: invalid OpenAPI document openapi.yaml: enum-name-unsuitable: enum value"
        said = load_command().error_said(f'{warning}\n{warning}\n{error} "-1em"\n')
        self.assertEqual(said, f'{error} "-1em"')
        self.assertEqual(
            load_command().refusal_class(f"exit 1: {said}"),
            "enum-name-unsuitable",
        )

    def test_a_spec_answers_the_same_among_enough_documents_to_read_them_in_parallel(self) -> None:
        alone = self.tree.take()
        split = self.tree.measured()[sha(SPECS["split"])]
        more: dict[str, str] = {
            f"split-{number}": SPECS["split"].replace("Split", f"Split{number}") for number in range(20)
        }
        self.tree.specs.update(more)
        self.tree.publish()
        self.tree.remeasured(
            self.tree.measured()
            | {sha(text): split | {"key": sha(text), "digest": sha(text)} for text in more.values()}
        )
        shutil.rmtree(self.tree.readings)
        run = self.tree.run("--paths", str(self.tree.paths), "--workers", "2")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("reading the census of 30 documents", run.stderr)
        among = self.tree.take()
        self.assertEqual({name: among[name] for name in alone}, alone)
        self.assertEqual({among[name]["answer"] for name in more}, {"nothing-new"})

    def test_a_changed_spec_or_golden_changes_the_answers_that_depend_on_it(self) -> None:
        before = self.tree.take()
        # The spec now declares its two features apart; `split`'s measurement is of the same generator code.
        self.tree.specs["joined"] = SPECS["joined"].replace(JOINED, SPLIT)
        self.tree.publish()
        readings = self.tree.measured()
        moved = sha(self.tree.specs["joined"])
        readings[moved] = readings[sha(SPECS["split"])] | {"key": moved, "digest": moved}
        self.tree.remeasured(readings)
        changed = self.tree.take()
        self.assertEqual((before["joined"]["answer"], changed["joined"]["answer"]), ("new", "nothing-new"))
        self.assertNotIn(("pair", PAIR), self.tree.items())

        # The registered golden loses its map, so nothing holds the spec's.
        name = "mapped-pets"
        self.tree.golden(name).write_bytes((HEAD + SPLIT).encode())
        readings[name] = readings["baseline-pets"] | {"key": name}
        self.tree.remeasured(readings)
        unheld = self.tree.take()
        self.assertEqual((changed["mapped"]["held_by"], unheld["mapped"]["held_by"]), ("mapped-pets", ""))
        self.assertEqual(self.tree.items()[Item("feature", "schema.additionalProperties")].golden, "")
        self.assertEqual(unheld["patterned"], changed["patterned"])


class GeneratorPathTests(SmallTreeCase):
    def regions(self, key: str) -> set[str]:
        regions = self.tree.measured()[key]["regions"]
        assert isinstance(regions, list)
        return set(regions)

    def test_new_paths_are_those_no_baseline_golden_takes_and_held_by_names_who_does(self) -> None:
        baseline, golden = self.regions("baseline-pets"), self.regions("mapped-pets")
        rows = self.tree.take()
        for name in ("split", "joined", "mapped", "patterned", "unique"):
            new = self.regions(sha(SPECS[name])) - baseline
            self.assertEqual(rows[name]["new_paths"], str(len(new)), name)
            self.assertEqual(rows[name]["held_by"], "mapped-pets" if new & golden or name == "mapped" else "", name)
        self.assertEqual(rows["split"]["new_paths"], "0")
        self.assertGreater(int(rows["mapped"]["new_paths"]), 0)

    def test_a_changed_measurement_changes_the_path_answers_that_depend_on_it(self) -> None:
        before = self.tree.take()
        readings = self.tree.measured()
        new = self.regions(sha(SPECS["mapped"])) - self.regions("baseline-pets")
        taken = min(new)
        # The baseline golden now takes one of the spec's new paths.
        readings["baseline-pets"]["regions"] = sorted(self.regions("baseline-pets") | {taken})
        self.tree.remeasured(readings)
        self.assertEqual(int(self.tree.take()["mapped"]["new_paths"]), int(before["mapped"]["new_paths"]) - 1)
        # And a spec with nothing else new takes one no golden does.
        split = sha(SPECS["split"])
        readings[split]["regions"] = sorted(self.regions(split) | {"ir:1:1:1:2"})
        self.tree.remeasured(readings)
        after = self.tree.take()
        self.assertEqual((after["split"]["answer"], after["split"]["new_paths"]), ("new", "1"))
        self.assertIn("1 path: no task registers a spec that has it", after["split"]["detail"])

    def test_a_document_is_never_answered_from_a_measurement_of_other_bytes(self) -> None:
        self.tree.take()
        committed = (self.tree.root / RECORD / "specs.tsv").read_bytes()
        with self.subTest("a golden"):
            self.tree.golden("mapped-pets").write_bytes((HEAD + SPLIT + UNIQUE).encode())
            run = self.tree.run("--paths", str(self.tree.paths))
            self.assertEqual(run.returncode, 1)
            self.assertIn("has no reading of mapped-pets as it is now", run.stderr)
        with self.subTest("a reading of another shape"):
            readings = self.tree.measured()
            whole = self.tree.paths.read_bytes()
            reading = readings[sha(SPECS["split"])]
            for wrong in ({"regions": [1]}, {"regions": ["ir:1"]}, {"status": []}, {"status": ["ok", "fine"]}):
                self.tree.remeasured(readings | {sha(SPECS["split"]): reading | wrong})
                run = self.tree.run("--paths", str(self.tree.paths))
                self.assertEqual(run.returncode, 1)
                self.assertIn("holds a malformed reading", run.stderr)
            self.tree.paths.write_bytes(whole)
        with self.subTest("a stored spec"):
            (self.tree.store / sha(SPECS["split"])).write_bytes(SPECS["joined"].encode())
            run = self.tree.run("--paths", str(self.tree.paths))
            self.assertEqual(run.returncode, 1)
            self.assertIn("example/split.yaml", run.stderr)
            self.assertIn("not the document it is named for", run.stderr)
        self.assertEqual((self.tree.root / RECORD / "specs.tsv").read_bytes(), committed)


class KeptReadingsTests(SmallTreeCase):
    """The readings a run keeps, after a run that was stopped or a file that was damaged."""

    def setUp(self) -> None:
        super().setUp()
        self.rows = self.tree.take()
        [self.packed] = self.tree.readings.glob("census-*.jsonl.xz")
        with lzma.open(self.packed, "rt", encoding="utf-8") as handle:
            self.lines = handle.readlines()

    def refused(self) -> str:
        run = self.tree.run("--paths", str(self.tree.paths))
        self.assertEqual(run.returncode, 1)
        return run.stderr

    def test_a_stopped_run_is_taken_up_where_it_stopped(self) -> None:
        self.packed.unlink()
        whole, cut = self.lines[:4], self.lines[4][:40]
        self.packed.with_suffix("").write_text("".join(whole) + cut, encoding="utf-8")
        run = self.tree.run("--paths", str(self.tree.paths))
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn(f"reading the census of {len(self.lines) - len(whole)} documents", run.stderr)
        # What it finished is packed whole, so the next run reads nothing and answers the same.
        again = self.tree.run("--paths", str(self.tree.paths))
        self.assertEqual((again.returncode, again.stderr), (0, ""))
        self.assertEqual(self.tree.take(), self.rows)

    def test_a_damaged_file_is_refused_by_name_and_measured_again_once_moved(self) -> None:
        self.packed.write_bytes(self.packed.read_bytes()[:-40])
        self.assertIn(f"cannot read {self.packed}", self.refused())
        self.packed.unlink()
        self.assertEqual(self.tree.take(), self.rows)

    def test_a_reading_with_a_field_of_another_type_is_refused(self) -> None:
        reading = json.loads(self.lines[0])
        for field, value in (("features", "schema"), ("pairs", [1]), ("error", ["none"]), ("digest", None)):
            with self.subTest(field):
                with lzma.open(self.packed, "wt", encoding="utf-8") as handle:
                    handle.writelines([json.dumps(reading | {field: value}) + "\n", *self.lines[1:]])
                self.assertIn(f"{self.packed} holds a malformed reading", self.refused())


class UnreadDocumentTests(SmallTreeCase):
    """A document the census cannot read stops the run where its features would be counted."""

    UNREADABLE = "openapi: [3.0.3\n"

    def test_a_golden_is_never_left_out_of_the_baseline(self) -> None:
        name = "baseline-pets"
        self.tree.golden(name).write_bytes(self.UNREADABLE.encode())
        readings = self.tree.measured()
        readings[name] |= {"digest": sha(self.UNREADABLE)}
        self.tree.remeasured(readings)
        run = self.tree.run("--paths", str(self.tree.paths))
        self.assertEqual(run.returncode, 1)
        self.assertIn(f"the census cannot read golden {name}: ", run.stderr)

    def test_a_represented_copy_is_refused_by_name_and_a_refused_spec_needs_no_reading(self) -> None:
        readings = self.tree.measured()
        for name, status in (("refused", 0), ("copy", 1)):
            with self.subTest(name):
                was, now = sha(self.tree.specs[name]), sha(self.UNREADABLE + f"# {name}\n")
                self.tree.specs[name] = self.UNREADABLE + f"# {name}\n"
                self.tree.publish()
                readings[now] = readings[was] | {"key": now, "digest": now}
                self.tree.remeasured(readings)
                run = self.tree.run("--paths", str(self.tree.paths))
                self.assertEqual(run.returncode, status, run.stderr)
        self.assertIn("the census cannot read example/copy.yaml, whose features are counted", run.stderr)

    def test_a_golden_crozier_did_not_generate_holds_nothing(self) -> None:
        readings = self.tree.measured()
        for name in GOLDENS:
            with self.subTest(name):
                failed = readings[name] | {"status": ["ok", "timeout"]}
                self.tree.remeasured(readings | {name: failed})
                run = self.tree.run("--paths", str(self.tree.paths))
                self.assertEqual(run.returncode, 1)
                self.assertIn(f"crozier did not generate golden {name} (ok; timeout)", run.stderr)


class CheckTests(SmallTreeCase):
    def test_the_record_a_run_wrote_holds_and_an_edited_one_does_not(self) -> None:
        self.tree.take()
        self.assertEqual(self.tree.run("--check").returncode, 0)
        readme = self.tree.root / RECORD / "README.md"
        written = readme.read_text(encoding="utf-8")
        readme.write_text(written.replace("| `new` | 5 |", "| `new` | 6 |"), encoding="utf-8")
        run = self.tree.run("--check")
        self.assertEqual(run.returncode, 1)
        self.assertIn("run just spec-pool-coverage", run.stderr)
        readme.write_text(written, encoding="utf-8")

        specs = self.tree.root / RECORD / "specs.tsv"
        specs.write_text(specs.read_text(encoding="utf-8").replace("\tnothing-new\t", "\tnew\t"), encoding="utf-8")
        run = self.tree.run("--check")
        self.assertEqual(run.returncode, 1)
        self.assertIn("is new with the counts ('0', '0', '0')", run.stderr)

    def test_a_count_a_refused_spec_cannot_have_is_refused(self) -> None:
        self.tree.take()
        specs = self.tree.root / RECORD / "specs.tsv"
        written = specs.read_text(encoding="utf-8")
        specs.write_text(
            written.replace("\tunresolved-reference\t\t", "\tunresolved-reference\tmany\t"), encoding="utf-8"
        )
        run = self.tree.run("--check")
        self.assertEqual(run.returncode, 1)
        self.assertIn("is refused with the counts ('many', '', '')", run.stderr)

    def test_an_answer_that_is_none_of_the_four_is_refused(self) -> None:
        self.tree.take()
        specs = self.tree.root / RECORD / "specs.tsv"
        specs.write_text(specs.read_text(encoding="utf-8").replace("\tnothing-new\t", "\tnothing\t"), encoding="utf-8")
        run = self.tree.run("--check")
        self.assertEqual(run.returncode, 1)
        self.assertIn("has the answer 'nothing'", run.stderr)

    def test_a_verdict_on_a_spec_the_record_does_not_cover_is_refused(self) -> None:
        stray = (sha("stray"), *Verdict(Fern.ACCEPTED))
        write_rows(self.tree.root / RECORD / "fern-verdicts.tsv", ("sha256", *Verdict._fields), stray)
        run = self.tree.run("--check")
        self.assertEqual(run.returncode, 1)
        self.assertIn(sha("stray"), run.stderr)


def load_command() -> ModuleType:
    spec = importlib.util.spec_from_file_location("spec_pool_coverage", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class CensusReadingTests(unittest.TestCase):
    def test_json_with_a_trailing_comma_is_read_as_the_yaml_crozier_reads(self) -> None:
        command = load_command()
        clean = json.dumps({"openapi": "3.0.3", "info": {"title": "Pets", "version": "1"}, "paths": {}}, indent=2)
        texts = {"clean": clean, "trailing": clean.replace('"paths": {}', '"paths": {},'), "broken": clean[:-1] + "]"}
        with tempfile.TemporaryDirectory() as directory:
            read = {}
            for name, text in texts.items():
                path = Path(directory) / f"{name}.json"
                path.write_text(text, encoding="utf-8")
                read[name] = command.read_census(command.Document(name, path, "0" * 64, ".json"))
        with self.assertRaises(json.JSONDecodeError):
            json.loads(texts["trailing"])
        self.assertTrue(read["clean"].features)
        self.assertEqual((read["trailing"].features, read["trailing"].error), (read["clean"].features, ""))
        self.assertEqual(read["broken"].features, [])
        self.assertNotEqual(read["broken"].error, "")

    @unittest.skipUnless(hasattr(signal, "SIGALRM") and hasattr(os, "mkfifo"), "Windows has no alarm to stop a read")
    def test_a_document_that_never_finishes_reading_is_recorded_as_unread(self) -> None:
        command = load_command()
        with tempfile.TemporaryDirectory() as directory, mock.patch.object(command, "CENSUS_SECONDS", 1):
            endless = Path(directory) / "openapi.yaml"
            # ty checking this module for Windows sees `os.mkfifo` only where it exists.
            if sys.platform != "win32":
                os.mkfifo(endless)
            reading = command.read_census(command.Document("endless", endless, "0" * 64, ".yaml"))
        self.assertEqual((reading.features, reading.pairs), ([], []))
        self.assertEqual(reading.error, "TimeoutError: over 1 s")


@unittest.skipIf(os.name == "nt", "a stand-in crozier is a shell script")
class PathReadingTests(unittest.TestCase):
    def test_how_crozier_ended_in_each_mode_is_recorded(self) -> None:
        command = load_command()
        with tempfile.TemporaryDirectory() as directory, mock.patch.object(command, "GENERATE_SECONDS", 1):
            source, crozier = Path(directory) / "openapi.yaml", Path(directory) / "crozier"
            source.write_text(HEAD, encoding="utf-8")
            crozier.write_text(
                '#!/bin/sh\ncase "$*" in\n*python-enums) exec sleep 30;;\nesac\necho "refused: no" >&2\nexit 3\n'
            )
            crozier.chmod(0o755)
            with mock.patch.object(command, "BINARY", crozier):
                reading = command.read_paths(command.Document("spec", source, sha(HEAD), ".yaml"), "unused", "unused")
        self.assertEqual(reading.status, ["exit 3: refused: no", "timeout"])
        self.assertEqual(reading.regions, [])
        self.assertEqual(command.PathReading.parse(json.dumps(reading._asdict())), reading)


class CommittedRecordTests(unittest.TestCase):
    def test_every_covered_spec_has_one_row_named_by_the_settlement(self) -> None:
        rows = table(ROOT / RECORD / "specs.tsv")
        self.assertEqual(len(rows), SPECS_COVERED)
        self.assertEqual(len({row["sha256"] for row in rows}), SPECS_COVERED)
        settled = {(row["sha256"], row["document"]) for row in table(ROOT / SETTLEMENT)}
        self.assertEqual({(row["sha256"], row["document"]) for row in rows} - settled, set())

    def test_the_tables_hold_to_each_other_and_the_readme_is_what_they_write(self) -> None:
        run = subprocess.run([sys.executable, str(SCRIPT), "--check"], capture_output=True, text=True)
        self.assertEqual((run.returncode, run.stderr), (0, ""))

    def test_every_golden_an_item_names_exercises_it_in_its_committed_source(self) -> None:
        command = load_command()
        named: dict[str, set[tuple[str, str]]] = defaultdict(set)
        for row in table(ROOT / RECORD / "items.tsv"):
            if row["golden"]:
                named[row["golden"]].add((row["kind"], row["item"]))
        goldens = {document.key: document for document in command.goldens(ROOT)}
        self.assertTrue(named)
        for name, items in named.items():
            with self.subTest(name):
                self.assertFalse(goldens[name].is_baseline)
                reading = command.read_census(goldens[name])
                self.assertEqual(reading.error, "")
                has = {("feature", f) for f in reading.features} | {("pair", p) for p in reading.pairs}
                self.assertEqual(items - has, set())


def record() -> None:
    """Measure the small tree's documents with an instrumented build and commit what it ran."""
    with tempfile.TemporaryDirectory() as directory:
        tree = Tree(Path(directory))
        run = tree.run()
        if run.returncode != 0:
            raise SystemExit(run.stderr)
        [taken] = tree.readings.glob("paths-*.jsonl.xz")
        shutil.copyfile(taken, MEASURED)


if __name__ == "__main__":
    record() if sys.argv[1:] == ["record"] else unittest.main()
