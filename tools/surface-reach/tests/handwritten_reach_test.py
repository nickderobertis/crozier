#!/usr/bin/env python3
"""Drive the real `just handwritten-reach` recipe over temporary fixtures.

The recipe builds crozier instrumented and runs it over each hand-written
fixture's `openapi.yml` alone, so this is its journey rather than a mock of it:
two fixtures covering the same arm, one whose document takes it and one whose
document does not, read back from the ledger the recipe writes; one document
measured with and without the `audiences` its fixture declares; a combination
measured at its interaction branch alone, over a document declaring both of its
features and two declaring one each, and a map's discriminated value union
measured at the body its success opens against the untagged union that runs the
same call; fixtures covering combinations alone,
measured at the interaction branch or at each handler the co-occurrence audit
names; and a cover naming an arm the site table does not list, a malformed
audit and an interaction site naming no function, each refused before anything
is written. The same three documents,
joined by the golden ledger's own measurement, show the golden reach of the
interaction branch the same way.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from collections.abc import Callable
from dataclasses import asdict, dataclass, fields
from enum import StrEnum
from pathlib import Path
from typing import IO, Literal, NamedTuple, Protocol

REPO = Path(__file__).resolve().parents[3]
# The certified Fern pair, from its one declaration: the pair a fixture's evidence names.
CERTIFIED = json.loads((REPO / "assets" / "scaffolding" / "metadata.json").read_text(encoding="utf-8"))
PAIR_EVIDENCE = (
    f'fern_cli_version = "{CERTIFIED["cliVersion"]}"\nfern_python_sdk_version = "{CERTIFIED["generatorVersion"]}"\n'
)
HEADER = ["fixture", "key", "site", "regions_executed", "regions"]
ARM = r'src/ir.rs::scalar_body[Some\("email" \x7c "hostname" \x7c "ipv4"]'
DOCUMENT = """openapi: 3.0.3
info:
  title: sample
  version: 1.0.0
paths:
  /probe:
    post:
      operationId: probe
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: string
{format}      responses:
        "200":
          description: ok
"""
EVIDENCE = (
    PAIR_EVIDENCE
    + """digest = "{zero}"

[[covers]]
key = "format-email"
arm = '{arm}'
search = "docs/openapi-surface/golden-reach-witnesses/searches/format-email.md#witness-search-exhaustive"
verdict = "exhausted"
"""
)
# `collect_schema_refs` walks a schema only inside the audience filter's closure,
# so its discriminator arm runs only when the fixture is generated for an audience.
AUDIENCE_ARM = r"src/openapi.rs::collect_schema_refs[if let Some\(disc\) = &schema\.discriminator \{]"
AUDIENCE_DOCUMENT = """openapi: 3.0.3
info:
  title: sample
  version: 1.0.0
paths:
  /pets:
    get:
      operationId: getPet
      x-crozier-audiences: [public]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Pet"
components:
  schemas:
    Pet:
      type: object
      properties:
        kind:
          type: string
      required: [kind]
      discriminator:
        propertyName: kind
        mapping:
          cat: "#/components/schemas/Cat"
    Cat:
      allOf:
        - $ref: "#/components/schemas/Pet"
"""
AUDIENCE_EVIDENCE = (
    PAIR_EVIDENCE
    + """digest = "{zero}"
{audiences}
[[covers]]
key = "discriminator-mapping"
arm = '{arm}'
search = "docs/openapi-surface/golden-reach-witnesses/searches/discriminator-mapping.md#configuration-gate"
verdict = "config-gated"
"""
)


def site_cell(key: str) -> str:
    """The `sites` cell the committed `golden-reach-sites.tsv` declares for `key`."""
    with (REPO / "docs" / "openapi-surface" / "golden-reach-sites.tsv").open(encoding="utf-8", newline="") as handle:
        return next(
            row["sites"] for row in csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE) if row["key"] == key
        )


# A combination's interaction branch, read from the committed site table for
# `combo-array-of-nullable-unknown-item`: the arm of `base_type_ref` an array takes
# when its untyped item schema is nullable. The function holding it is measured whole
# through `property-residual`, the feature row the site table lists it under.
COMBINATION = "combo-array-of-nullable-unknown-item"
INTERACTION = site_cell(COMBINATION)
CONTAINING = ("property-residual", site_cell("property-residual"))
COMBINATION_DOCUMENT = """openapi: 3.0.3
info:
  title: sample
  version: 1.0.0
paths:
  /labels:
    get:
      operationId: getLabels
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Labels"
components:
  schemas:
    Labels:
{labels}"""
# Both features; the untyped item without `nullable`; `nullable` with no untyped item.
LABELS = {
    "array-of-nullable-unknown-items": "      type: array\n      items:\n        nullable: true\n",
    "array-of-unknown-items": "      type: array\n      items: {}\n",
    "nullable-alone": "      nullable: true\n",
}
COMBINATION_EVIDENCE = (
    PAIR_EVIDENCE
    + """digest = "{zero}"

[[covers]]
key = "{key}"
search = "docs/openapi-surface/witness-search-schema-combinations-models-unions-refs/README.md#verdicts"
verdict = "exhausted"

[[covers]]
key = "{feature}"
arm = '{arm}'
search = "docs/openapi-surface/golden-reach-witnesses/searches/{feature}.md#witness-search-exhaustive"
verdict = "exhausted"
"""
)
# A fixture covering a combination alone: no arm-level cover, so the recipe measures it
# only at the combination's interaction sites.
COMBINATION_ONLY_EVIDENCE = (
    PAIR_EVIDENCE
    + """digest = "{zero}"

[[covers]]
key = "{key}"
search = "docs/openapi-surface/witness-search-schema-combinations-models-unions-refs/README.md#verdicts"
verdict = "exhausted"
"""
)
# A combination whose site cell reads `co-occurrence`: no measured branch joins both
# features, so a fixture covering it is measured at each handling function the
# committed audit names, over a document whose body property annotates, through `allOf`,
# a `$ref` to a nullable target.
COOCCURRING = "combo-annotated-ref-to-nullable-target"
ANNOTATED_NULLABLE_TARGET_DOCUMENT = """openapi: 3.0.3
info:
  title: sample
  version: 1.0.0
paths:
  /labels:
    post:
      operationId: setLabels
      requestBody:
        required: false
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Labels"
      responses:
        "204":
          description: done
components:
  schemas:
    Labels:
      type: object
      properties:
        owner:
          allOf:
            - $ref: "#/components/schemas/Owner"
            - description: Who the labels belong to.
    Owner:
      type: object
      nullable: true
      properties:
        name:
          type: string
"""


# `combo-map-of-discriminated-union`: the body `field_type_ref` enters when a
# property-less map's inline value union is one `discriminated_union` builds. The
# call opening it also runs for an ordinary multi-member value union, inside the
# `combo-map-of-oneof` arm, and for a union outside any map the property arm
# `discriminator` lists runs instead.
MAP_UNION = "combo-map-of-discriminated-union"
MAP_UNION_SITES = {
    MAP_UNION: site_cell(MAP_UNION),
    "combo-map-of-oneof": site_cell("combo-map-of-oneof"),
    "discriminator": next(
        site for site in site_cell("discriminator").split(",") if site.startswith("src/ir.rs::Builder::field_type_ref[")
    ),
}
TAGGED = """oneOf:
{indent}  - type: object
{indent}    required: [kind]
{indent}    properties:
{indent}      kind: {{type: string, enum: [single]}}
{indent}      text: {{type: string}}
{indent}  - type: object
{indent}    required: [kind]
{indent}    properties:
{indent}      kind: {{type: string, enum: [multiple]}}
{indent}      picks: {{type: array, items: {{type: string}}}}
"""
UNTAGGED = """oneOf:
{indent}  - type: string
{indent}  - type: integer
"""
MAP_UNION_DOCUMENTS = {
    # Both features: a map whose value is a union its members tag.
    "map-of-tagged-union": "type: object\n          additionalProperties:\n            "
    + TAGGED.format(indent="            "),
    # The map without the discriminated union: two untagged members.
    "map-of-untagged-union": "type: object\n          additionalProperties:\n            "
    + UNTAGGED.format(indent="            "),
    # The discriminated union without the map, at the property itself.
    "tagged-union-property": TAGGED.format(indent="          "),
}
MAP_UNION_COMPONENTS = """openapi: 3.0.3
info:
  title: sample
  version: 1.0.0
paths:
  /answers:
    get:
      operationId: getAnswers
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Answers"
components:
  schemas:
    Answers:
      type: object
      properties:
        byQuestion:
          {value}"""
MAP_UNION_EVIDENCE = (
    PAIR_EVIDENCE
    + """digest = "{zero}"

[[covers]]
key = "combo-map-of-discriminated-union"
search = "docs/openapi-surface/witness-search-schema-combinations-models-unions-refs/README.md#verdicts"
verdict = "exhausted"

[[covers]]
key = "combo-map-of-oneof"
search = "docs/openapi-surface/witness-search-schema-combinations-models-unions-refs/README.md#verdicts"
verdict = "exhausted"

[[covers]]
key = "discriminator"
arm = '{arm}'
search = "docs/openapi-surface/golden-reach-witnesses/searches/discriminator.md#witness-search-exhaustive"
verdict = "exhausted"
"""
)


def golden_reach():
    return _module("golden_reach_recipe", "golden-reach.py")


def cooccurrence_handlers(key: str) -> list[str]:
    """The handling functions the committed `combination-cooccurrence.tsv` names for `key`."""
    reach = golden_reach()
    audit, failures = reach.read_cooccurrence(REPO / "docs" / "openapi-surface" / "combination-cooccurrence.tsv")
    if failures:
        raise AssertionError(failures)
    return reach.handler_specs(audit[key].handlers)


LEASE_WAITING = "waiting for the instrumented-measurement lock"
LEASE_TAKEN = "took the instrumented-measurement lock"


def run_bounded_once_leased(
    argv: list[str], *, timeout: float, cwd: Path | None = None, poll: float = 1.0
) -> subprocess.CompletedProcess[str]:
    """Run a command that takes the measurement lease, bounding only its time off the queue.

    The lease is host-wide, so how long a journey queues behind another worktree's
    measurement says nothing about the code under test; `timeout` counts the seconds
    the command is not waiting for the lease, and a command that outlives it is
    stopped with everything it started.
    """
    with tempfile.TemporaryDirectory() as scratch:
        out_path, err_path = Path(scratch) / "stdout", Path(scratch) / "stderr"
        with out_path.open("w", encoding="utf-8") as out, err_path.open("w", encoding="utf-8") as err:
            process = subprocess.Popen(argv, cwd=cwd, stdout=out, stderr=err, text=True, start_new_session=True)
            spent, last = 0.0, time.monotonic()
            while process.poll() is None:
                time.sleep(poll)
                now = time.monotonic()
                said = err_path.read_text(encoding="utf-8", errors="replace")
                if said.count(LEASE_WAITING) <= said.count(LEASE_TAKEN):
                    spent += now - last
                last = now
                if spent > timeout:
                    if os.name == "posix":
                        os.killpg(process.pid, signal.SIGKILL)
                    else:
                        process.kill()
                    process.wait()
                    raise subprocess.TimeoutExpired(argv, timeout, stderr=said)
        return subprocess.CompletedProcess(
            argv,
            process.returncode,
            out_path.read_text(encoding="utf-8", errors="replace"),
            err_path.read_text(encoding="utf-8", errors="replace"),
        )


class LeasedBoundTest(unittest.TestCase):
    """The journeys' bound is on the command's own work, never on its place in the host's queue."""

    def stand_in(self, body: str) -> list[str]:
        return [sys.executable, "-c", "import sys, time\n" + body]

    def test_time_queued_for_the_lease_is_not_spent_from_the_bound(self) -> None:
        queued = (
            f"print({LEASE_WAITING!r}, file=sys.stderr, flush=True)\n"
            "time.sleep(3)\n"
            f"print({LEASE_TAKEN!r}, file=sys.stderr, flush=True)\n"
            "print('measured')\n"
        )
        run = run_bounded_once_leased(self.stand_in(queued), timeout=1.5, poll=0.1)
        self.assertEqual((0, "measured\n"), (run.returncode, run.stdout), run.stderr)

    def test_a_command_that_stalls_holding_the_lease_is_stopped_at_the_bound(self) -> None:
        stalled = (
            f"print({LEASE_WAITING!r}, file=sys.stderr, flush=True)\n"
            f"print({LEASE_TAKEN!r}, file=sys.stderr, flush=True)\n"
            "time.sleep(600)\n"
        )
        with self.assertRaises(subprocess.TimeoutExpired) as stopped:
            run_bounded_once_leased(self.stand_in(stalled), timeout=0.5, poll=0.1)
        self.assertIn(LEASE_TAKEN, str(stopped.exception.stderr))


class HandwrittenReachRecipeTest(unittest.TestCase):
    def fixture(self, base: Path, name: str, email: bool, arm: str = ARM) -> None:
        directory = base / name
        directory.mkdir(parents=True)
        declared = "              format: email\n" if email else ""
        (directory / "openapi.yml").write_text(DOCUMENT.format(format=declared), encoding="utf-8")
        (directory / "evidence.toml").write_text(EVIDENCE.format(zero="0" * 64, arm=arm), encoding="utf-8")

    def run_recipe(self, base: Path, ledger: Path) -> subprocess.CompletedProcess[str]:
        gates = ledger.with_name("gates.tsv")
        return run_bounded_once_leased(
            [
                "just",
                "handwritten-reach",
                "--handwritten-dir",
                str(base),
                "--ledger",
                str(ledger),
                "--gates",
                str(gates),
            ],
            cwd=REPO,
            timeout=3600,
        )

    def test_the_recipe_measures_each_fixture_alone(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            base, ledger = Path(temporary) / "handwritten", Path(temporary) / "reach.tsv"
            self.fixture(base, "declares-email", email=True)
            self.fixture(base, "declares-no-format", email=False)
            run = self.run_recipe(base, ledger)
            self.assertEqual(0, run.returncode, run.stdout + run.stderr)
            with ledger.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.reader(handle, delimiter="\t"))
            self.assertEqual(HEADER, rows[0])
            measured = {row[0]: row for row in rows[1:]}
            self.assertEqual(["declares-email", "declares-no-format"], [row[0] for row in rows[1:]])
            for row in rows[1:]:
                self.assertEqual(["format-email", ARM], row[1:3])
            executed, total = (int(n) for n in measured["declares-email"][3:])
            self.assertGreaterEqual(total, 1)
            self.assertEqual(total, executed, "the document declaring the format did not take the arm")
            self.assertEqual(
                ["0", str(total)],
                measured["declares-no-format"][3:],
                "a document without the format still counted the arm as executed",
            )

    def test_the_recipe_generates_each_fixture_for_its_declared_audiences(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            base, ledger = Path(temporary) / "handwritten", Path(temporary) / "reach.tsv"
            for name, audiences in (("for-public", 'audiences = ["public"]\n'), ("unfiltered", "")):
                directory = base / name
                directory.mkdir(parents=True)
                (directory / "openapi.yml").write_text(AUDIENCE_DOCUMENT, encoding="utf-8")
                (directory / "evidence.toml").write_text(
                    AUDIENCE_EVIDENCE.format(zero="0" * 64, audiences=audiences, arm=AUDIENCE_ARM),
                    encoding="utf-8",
                )
            run = self.run_recipe(base, ledger)
            self.assertEqual(0, run.returncode, run.stdout + run.stderr)
            with ledger.open(encoding="utf-8", newline="") as handle:
                measured = {row[0]: row for row in list(csv.reader(handle, delimiter="\t"))[1:]}
            executed, total = (int(n) for n in measured["for-public"][3:])
            self.assertGreaterEqual(total, 1)
            self.assertEqual(total, executed, "the run for the declared audience did not take the arm")
            self.assertEqual(
                ["0", str(total)],
                measured["unfiltered"][3:],
                "a fixture declaring no audience was measured with a filter",
            )
            # The configuration gate: the fixture declaring the audience is
            # measured both ways, and only it — the unfiltered one has no setting.
            with ledger.with_name("gates.tsv").open(encoding="utf-8", newline="") as handle:
                gates = list(csv.reader(handle, delimiter="\t"))
            self.assertEqual(["fixture", "key", "site", "setting", "regions_executed", "regions"], gates[0])
            self.assertEqual(
                [
                    ["for-public", "discriminator-mapping", AUDIENCE_ARM, "-", "0", str(total)],
                    ["for-public", "discriminator-mapping", AUDIENCE_ARM, "audiences=public", str(total), str(total)],
                ],
                gates[1:],
            )

    def test_a_combination_is_measured_reached_only_where_both_features_meet(self) -> None:
        """Each document runs the function holding the interaction branch; only the one
        declaring both features executes the branch itself."""
        with tempfile.TemporaryDirectory() as temporary:
            base, ledger = Path(temporary) / "handwritten", Path(temporary) / "reach.tsv"
            for name, labels in LABELS.items():
                directory = base / name
                directory.mkdir(parents=True)
                (directory / "openapi.yml").write_text(COMBINATION_DOCUMENT.format(labels=labels), encoding="utf-8")
                (directory / "evidence.toml").write_text(
                    COMBINATION_EVIDENCE.format(
                        zero="0" * 64, key=COMBINATION, feature=CONTAINING[0], arm=CONTAINING[1]
                    ),
                    encoding="utf-8",
                )
            run = self.run_recipe(base, ledger)
            self.assertEqual(0, run.returncode, run.stdout + run.stderr)
            with ledger.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.reader(handle, delimiter="\t"))
            self.assertEqual(HEADER, rows[0])
            measured = {(row[0], row[1], row[2]): (int(row[3]), int(row[4])) for row in rows[1:]}
            self.assertEqual(
                {(name, key, site) for name in LABELS for key, site in ((COMBINATION, INTERACTION), CONTAINING)},
                set(measured),
                "the recipe did not measure each fixture at the interaction site and the containing function",
            )
            for name in LABELS:
                with self.subTest(document=name):
                    executed, total = measured[(name, *CONTAINING)]
                    self.assertGreater(executed, 0, f"{name} never ran the function holding the branch")
                    executed, total = measured[(name, COMBINATION, INTERACTION)]
                    self.assertGreaterEqual(total, 1)
                    if name == "array-of-nullable-unknown-items":
                        self.assertGreater(executed, 0, "the document declaring both features missed the branch")
                    else:
                        self.assertEqual(0, executed, f"{name} declares one feature, yet reached the branch")

    def test_a_map_value_union_reaches_its_interaction_body_only_when_discriminated(self) -> None:
        """The map of a tagged union, the map of an untagged one and the tagged union
        outside any map each run `field_type_ref`; only the first enters the body
        `discriminated_union`'s success opens, though the second runs that call too."""
        with tempfile.TemporaryDirectory() as temporary:
            base, ledger = Path(temporary) / "handwritten", Path(temporary) / "reach.tsv"
            for name, value in MAP_UNION_DOCUMENTS.items():
                directory = base / name
                directory.mkdir(parents=True)
                (directory / "openapi.yml").write_text(MAP_UNION_COMPONENTS.format(value=value), encoding="utf-8")
                (directory / "evidence.toml").write_text(
                    MAP_UNION_EVIDENCE.format(zero="0" * 64, arm=MAP_UNION_SITES["discriminator"]), encoding="utf-8"
                )
            run = self.run_recipe(base, ledger)
            self.assertEqual(0, run.returncode, run.stdout + run.stderr)
            with ledger.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.reader(handle, delimiter="\t"))
            self.assertEqual(HEADER, rows[0])
            executed = {(row[0], row[1], row[2]): int(row[3]) for row in rows[1:]}
            self.assertEqual(
                {(name, key, site) for name in MAP_UNION_DOCUMENTS for key, site in MAP_UNION_SITES.items()},
                set(executed),
                "the recipe did not measure each fixture at all three sites",
            )
            reached = {
                name: {key for key, site in MAP_UNION_SITES.items() if executed[(name, key, site)] > 0}
                for name in MAP_UNION_DOCUMENTS
            }
            self.assertEqual(
                {
                    "map-of-tagged-union": {MAP_UNION, "combo-map-of-oneof"},
                    # The map's value union runs `discriminated_union`, which returns
                    # `None` for untagged members: the body stays unreached.
                    "map-of-untagged-union": {"combo-map-of-oneof"},
                    "tagged-union-property": {"discriminator"},
                },
                reached,
            )

    def test_a_fixture_covering_only_combinations_is_measured_at_each_interaction_site(self) -> None:
        """A fixture with no arm-level cover still runs: at the combination's interaction
        branch, or at every handler the co-occurrence audit names when no branch joins
        both features; no configuration gate is written for either."""
        handlers = cooccurrence_handlers(COOCCURRING)
        self.assertEqual(
            "co-occurrence",
            site_cell(COOCCURRING),
            f"{COOCCURRING} no longer reads `co-occurrence`; pick a key the site table measures by its handlers",
        )
        with tempfile.TemporaryDirectory() as temporary:
            base, ledger = Path(temporary) / "handwritten", Path(temporary) / "reach.tsv"
            for name, key, document in (
                (
                    "nullable-map-only",
                    COMBINATION,
                    COMBINATION_DOCUMENT.format(labels=LABELS["array-of-nullable-unknown-items"]),
                ),
                ("annotated-nullable-target", COOCCURRING, ANNOTATED_NULLABLE_TARGET_DOCUMENT),
            ):
                directory = base / name
                directory.mkdir(parents=True)
                (directory / "openapi.yml").write_text(document, encoding="utf-8")
                (directory / "evidence.toml").write_text(
                    COMBINATION_ONLY_EVIDENCE.format(zero="0" * 64, key=key), encoding="utf-8"
                )
            run = self.run_recipe(base, ledger)
            self.assertEqual(0, run.returncode, run.stdout + run.stderr)
            with ledger.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.reader(handle, delimiter="\t"))
            self.assertEqual(HEADER, rows[0])
            measured = {(row[0], row[1], row[2]): (int(row[3]), int(row[4])) for row in rows[1:]}
            expected = {("nullable-map-only", COMBINATION, INTERACTION)} | {
                ("annotated-nullable-target", COOCCURRING, handler) for handler in handlers
            }
            self.assertEqual(expected, set(measured), "a combination-only fixture was not measured at its sites")
            for site, (executed, total) in measured.items():
                with self.subTest(site=site):
                    self.assertGreaterEqual(total, 1)
                    self.assertGreater(executed, 0, f"{site[0]} declares both features, yet missed {site[2]}")
            with ledger.with_name("gates.tsv").open(encoding="utf-8", newline="") as handle:
                self.assertEqual(
                    [["fixture", "key", "site", "setting", "regions_executed", "regions"]],
                    list(csv.reader(handle, delimiter="\t")),
                )
            self.assertIn(
                f"measured 0 arm-level cover(s) and {len(expected)} combination interaction site(s) into {ledger}, "
                f"0 configuration gate(s) into {ledger.with_name('gates.tsv')}",
                run.stdout,
            )

    def measure_in(self, root: Path) -> tuple[subprocess.CompletedProcess[str], Path]:
        """`measure` over one combination-only fixture, reading the site table and audit
        under `root`; refusals land before the instrumented build."""
        base, ledger = root / "handwritten", root / "reach.tsv"
        directory = base / "nullable-map-only"
        directory.mkdir(parents=True)
        (directory / "openapi.yml").write_text(
            COMBINATION_DOCUMENT.format(labels=LABELS["array-of-nullable-unknown-items"]), encoding="utf-8"
        )
        (directory / "evidence.toml").write_text(
            COMBINATION_ONLY_EVIDENCE.format(zero="0" * 64, key=COMBINATION), encoding="utf-8"
        )
        run = run_bounded_once_leased(
            [
                sys.executable,
                str(REPO / "tools" / "surface-census" / "handwritten-fixtures.py"),
                "--repo-root",
                str(root),
                "measure",
                "--handwritten-dir",
                str(base),
                "--ledger",
                str(ledger),
                "--gates",
                str(ledger.with_name("gates.tsv")),
            ],
            timeout=600,
        )
        return run, ledger

    def staged_surface(self, root: Path) -> Path:
        surface = root / "docs" / "openapi-surface"
        surface.mkdir(parents=True)
        for name in ("golden-reach-sites.tsv", "combination-cooccurrence.tsv"):
            shutil.copyfile(REPO / "docs" / "openapi-surface" / name, surface / name)
        shutil.copytree(REPO / "src", root / "src")
        return surface

    def test_a_malformed_cooccurrence_audit_is_refused_before_measuring(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            audit = self.staged_surface(root) / "combination-cooccurrence.tsv"
            lines = audit.read_text(encoding="utf-8").splitlines(keepends=True)
            audit.write_text(lines[0].replace("handlers", "functions") + "".join(lines[1:]), encoding="utf-8")
            run, ledger = self.measure_in(root)
            self.assertNotEqual(0, run.returncode)
            self.assertIn(
                "handwritten-reach: combination-cooccurrence.tsv: the header line must be exactly", run.stderr
            )
            self.assertNotIn("Traceback", run.stderr)
            self.assertFalse(ledger.exists(), "a refused measurement wrote a ledger")
            # Restored, the same tree passes the audit and reaches site resolution.
            audit.write_text("".join(lines), encoding="utf-8")
            self.assertEqual([], golden_reach().read_cooccurrence(audit)[1])

    def test_an_interaction_site_naming_no_function_is_refused_before_measuring(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            sites = self.staged_surface(root) / "golden-reach-sites.tsv"
            text = sites.read_text(encoding="utf-8")
            missing = "src/ir.rs::no_such_interaction_branch"
            row = next(line for line in text.splitlines() if line.startswith(f"{COMBINATION}\t"))
            self.assertIn(f"\t{INTERACTION}\t", row)
            sites.write_text(
                text.replace(row, row.replace(f"\t{INTERACTION}\t", f"\t{missing}\t", 1)), encoding="utf-8"
            )
            run, ledger = self.measure_in(root)
            self.assertNotEqual(0, run.returncode)
            self.assertIn(f"site {missing!r} matches 0 functions", run.stderr)
            self.assertNotIn("Traceback", run.stderr)
            self.assertFalse(ledger.exists(), "a refused measurement wrote a ledger")
            self.assertFalse(ledger.with_name("gates.tsv").exists(), "a refused measurement wrote a gate ledger")

    def test_a_cover_naming_an_unlisted_site_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            base, ledger = Path(temporary) / "handwritten", Path(temporary) / "reach.tsv"
            self.fixture(base, "wrong-arm", email=True, arm="src/ir.rs::base_type_ref")
            run = self.run_recipe(base, ledger)
            self.assertNotEqual(0, run.returncode)
            self.assertIn("wrong-arm: cover `format-email` arm `src/ir.rs::base_type_ref` is not a site", run.stderr)
            self.assertFalse(ledger.exists(), "a refused measurement wrote a ledger")
            self.assertFalse(ledger.with_name("gates.tsv").exists(), "a refused measurement wrote a gate ledger")


def _module(name: str, script: str):
    spec = importlib.util.spec_from_file_location(name, REPO / "tools" / "surface-census" / script)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules.setdefault(name, module)
    spec.loader.exec_module(module)
    return module


class GoldenReachInteractionTest(unittest.TestCase):
    """The golden ledger's per-site reach at a combination's interaction branch.

    Each document is one run of the instrumented crozier `just golden-reach`
    builds, written as that measurement writes a golden test's executed regions
    (`tests/<test>.json` beside the build's `universe.json`), then read back and
    joined by golden-reach's own `load_coverage` and `compute`, each document the
    one witness of the combination and of the feature row measuring the function
    whole.
    """

    def test_the_interaction_arm_is_reached_only_by_the_document_declaring_both(self) -> None:
        self.assertEqual(f"{CONTAINING[1]}[", INTERACTION[: len(CONTAINING[1]) + 1], "the branch is not inside it")
        reach = _module("golden_reach_interaction", "golden-reach.py")
        handwritten = _module("handwritten_fixtures_interaction", "handwritten-fixtures.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        profdata, llvm_cov = reach._llvm_tool("llvm-profdata"), reach._llvm_tool("llvm-cov")
        with tempfile.TemporaryDirectory() as temporary:
            out = Path(temporary) / "measurement"
            (out / "tests").mkdir(parents=True)
            for name, labels in LABELS.items():
                spec = Path(temporary) / f"{name}.yml"
                spec.write_text(COMBINATION_DOCUMENT.format(labels=labels), encoding="utf-8")
                universe, hit = handwritten.scoped_run(spec, (), crozier, profdata, llvm_cov, REPO, reach)
                (out / "tests" / f"{name}.json").write_text(json.dumps(hit), encoding="utf-8")
                (out / "universe.json").write_text(json.dumps(universe), encoding="utf-8")
            (out / "provenance.json").write_text(json.dumps({"commit": "0" * 40, "tests": 3}), encoding="utf-8")
            coverage, universe, _commit = reach.load_coverage(out)
            census = {"rows": [], "sources": [{"fixture": name} for name in LABELS]}
            feature, function = CONTAINING
            for name in LABELS:
                with self.subTest(document=name):
                    witness = (f"fixture={name}",)
                    table = {
                        COMBINATION: reach.SiteRow(COMBINATION, witness, (INTERACTION,)),
                        feature: reach.SiteRow(feature, witness, (function,)),
                    }
                    measured = {
                        row.key: row
                        for row in reach.compute(
                            {COMBINATION: "schemas", feature: "schemas"},
                            table,
                            census,
                            {other: other for other in LABELS},
                            coverage,
                            universe,
                            REPO,
                        )
                    }
                    self.assertEqual((name,), measured[COMBINATION].witnesses)
                    ((_spec, executed, _total),) = measured[feature].sites
                    self.assertGreater(executed, 0, f"{name} never ran the function holding the branch")
                    ((spec, executed, total),) = measured[COMBINATION].sites
                    self.assertEqual(INTERACTION, spec)
                    self.assertGreaterEqual(total, 1)
                    if name == "array-of-nullable-unknown-items":
                        self.assertGreater(executed, 0, "the document declaring both features missed the branch")
                    else:
                        self.assertEqual(0, executed, f"{name} declares one feature, yet reached the branch")


# A co-occurrence row whose two features meet in one condition, but whose
# qualifying outcome no counter region's execution implies, is held to an
# outcome proof instead: `combination-cooccurrence.tsv`'s `why_no_branch` for
# each key below names this test. Each case runs the instrumented crozier over
# a from-scratch document declaring both features and over a control declaring
# one, and asserts which operands of that condition ran and what each generated.
def operation_document(paths: str, components: str = "", security: str = "") -> str:
    return (
        "openapi: 3.0.3\ninfo:\n  title: sample\n  version: 1.0.0\n"
        + security
        + "paths:\n"
        + paths
        + ("components:\n" + components if components else "")
    )


def responses(content: str) -> str:
    return (
        "  /archive:\n    get:\n      operationId: getArchive\n      responses:\n"
        '        "200":\n          description: ok\n          content:\n' + content
    )


def optional_body(schema: str) -> str:
    return (
        "  /labels:\n    post:\n      operationId: setLabels\n      requestBody:\n        required: false\n"
        "        content:\n          application/json:\n            schema:\n"
        + schema
        + '      responses:\n        "204":\n          description: done\n'
    )


OPTIONAL_BODY_SCHEMAS = (
    "    Labels:\n      type: object\n      additionalProperties:\n        type: string\n"
    "    Pick:\n      oneOf:\n        - type: string\n        - type: integer\n"
)
ECHO_PATHS = (
    "  /kennels:\n    post:\n      operationId: createKennel\n      requestBody:\n        content:\n"
    "          application/xml:\n            schema:\n              type: object\n"
    '          application/json:\n            schema:\n              $ref: "#/components/schemas/Kennel"\n'
    '      responses:\n        "200":\n          description: ok\n          content:\n            application/json:\n'
    '              schema:\n                $ref: "#/components/schemas/Kennel"\n'
)
KENNEL = "    Kennel:\n      type: object\n      properties:\n        name:\n          type: string\n"
BEARER = "  securitySchemes:\n    bearerAuth:\n      type: http\n      scheme: bearer\n"
ENTRY = (
    '  /entries:\n    get:\n      operationId: getEntry\n      responses:\n        "200":\n'
    "          description: ok\n          content:\n            application/json:\n              schema:\n"
    '                $ref: "#/components/schemas/Entry"\n'
)


def entry_schemas(memo: str) -> str:
    return (
        "    Entry:\n      type: object\n      required: [memo]\n      properties:\n        memo:\n"
        "          description: A note kept beside the entry.\n          allOf:\n"
        '            - $ref: "#/components/schemas/Memo"\n            - description: The wording.\n'
        "    Memo:\n      type: string\n" + memo
    )


def parcel_query(schema: str) -> str:
    return (
        "  /parcels:\n    get:\n      operationId: findParcels\n      parameters:\n        - name: code\n"
        "          in: query\n          required: true\n          example: param-sample\n          schema:\n"
        + schema
        + '      responses:\n        "204":\n          description: done\n'
    )


def craft_path(target: str) -> str:
    return (
        "  /craft/{kind}:\n    get:\n      operationId: listCraft\n      parameters:\n        - name: kind\n"
        f'          in: path\n          required: true\n          schema:\n            $ref: "#/components/schemas/{target}"\n'
        '      responses:\n        "204":\n          description: done\n'
    )


CRAFT = (
    "    Kind:\n      type: string\n      enum: [glider, balloon]\n"
    "    Slot:\n      type: object\n      properties:\n        bay:\n          type: string\n"
)


def watch(method_name: str) -> str:
    return (
        "  /widgets/watch:\n    post:\n      operationId: watchEvents\n"
        + method_name
        + "      x-fern-streaming:\n        format: sse\n"
        '        response: { $ref: "#/components/schemas/Event" }\n'
        '        response-stream: { $ref: "#/components/schemas/Event" }\n'
        "        stream-condition: $request.stream\n      requestBody:\n        required: true\n"
        "        content:\n          application/json:\n            schema:\n"
        '              $ref: "#/components/schemas/WatchFilter"\n      responses:\n        "200":\n'
        "          description: events\n          content:\n            application/json:\n"
        '              schema: { $ref: "#/components/schemas/Event" }\n            text/event-stream:\n'
        '              schema: { $ref: "#/components/schemas/Event" }\n'
    )


WATCH = (
    "    WatchFilter:\n      type: object\n      properties:\n        stream:\n          type: boolean\n"
    "    Event:\n      type: object\n      properties:\n        kind:\n          type: string\n"
)


def secured(operation_security: str) -> str:
    return (
        "  /vaults:\n    get:\n      operationId: listVaults\n"
        + operation_security
        + '      responses:\n        "204":\n          description: done\n'
    )


class ReachSite(Protocol):
    """A resolved `golden-reach-sites.tsv` site: its file, and which counter regions it holds."""

    @property
    def file(self) -> str: ...

    def holds(self, region: tuple[int, int, int, int]) -> bool: ...


class ReachMeasurement(Protocol):
    """What these proofs call of `golden-reach.py`, which loads by path, so has no importable type."""

    def _llvm_tool(self, name: str) -> str: ...

    def run_llvm(self, argv: list[str], stdout: IO[str] | None = None) -> None: ...

    def _covered(self, export: Path, repo_root: Path) -> tuple[dict, dict]: ...

    def resolve_site(self, spec: str, repo_root: Path = ...) -> ReachSite: ...


class Run(NamedTuple):
    """One document's expected outcome: the sites that ran, those that did not, and
    `(file under src/fern, text)` pairs its generated SDK holds and lacks."""

    document: str
    ran: tuple[str, ...] = ()
    skipped: tuple[str, ...] = ()
    holds: tuple[tuple[str, str], ...] = ()
    lacks: tuple[tuple[str, str], ...] = ()


class Outcome(NamedTuple):
    key: str
    both: Run
    control: Run


BINARY = "src/ir.rs::is_binary_response"
JSON_BEATS_DOWNLOAD = BINARY + r"[if declares_json && download_first \{]"
JSON_BESIDE_BINARY = BINARY + r"[if declares_json && binary_schema \{]"
FIRST_KIND_DECIDES = BINARY + r"[&& media_types\(\)\.any\(\x7cmedia_type\x7c is_text_response_media\(media_type\)\)]"
PASSED_WHOLE = r"src/ir.rs::resolve_request_body[=^ {8}\x7c\x7c passed_whole$]"
INLINE_MAP = r"src/ir.rs::resolve_request_body[=^ {8}\x7c\x7c is_map\(schema\) && schema\.all_of\.is_none\(\) && admits_any_value\(schema\)\)$]"
TARGET_NULLABLE = r"src/ir.rs::Builder::collect_fields[=\.is_some_and\(\x7ctarget\x7c schema_accepts_none\(target, self\.schemas\)\)$]"
NOT_REQUIRED = r"src/ir.rs::Builder::collect_fields[=!spec_required\)$]"
SCHEMA_EXAMPLE = r"src/ir.rs::parameter_example_value[=let schema = parameter\.schema\.as_ref\(\)\?;$]"
URL_SCALARS = r"src/ir.rs::build_endpoint[=^ {20}hoister\.needs_convert\(&type_ref\) && !hoister\.reaches_url_as_scalars\(&type_ref\)$]"
NAMED_STREAM = r"src/ir.rs::stream_condition_method_names[if op\.sdk_method_name\(\)\.is_some\(\) \{]"
ID_STREAM = r"src/ir.rs::stream_condition_method_names[\} else if !id\.is_empty\(\) \{]"
UNAUTHENTICATED = r"src/ir.rs::all_operations_authenticated[if !authed \{]"
SECURITY_OPT_OUT = r"src/ir.rs::all_operations_authenticated[&& document\.iter\(\)\.all\(]"
CLIENT, RAW = "client.py", "raw_client.py"
STREAMS = "typing.Iterator[bytes]"
# The constructor's bearer credential, optional; `async_token` is optional always.
OPTIONAL_TOKEN = "        token: typing.Optional["

TALLY = (
    '  /tallies:\n    get:\n      operationId: getTally\n      responses:\n        "200":\n'
    "          description: ok\n          content:\n            application/json:\n              schema:\n"
    '                $ref: "#/components/schemas/Tally"\n'
)


def tally(schemas: str) -> str:
    return operation_document(TALLY, "  schemas:\n" + schemas)


TALLY_MEMBERS = (
    "      allOf:\n"
    '        - $ref: "#/components/schemas/Kennel"\n'
    "        - type: object\n          properties:\n            count:\n              type: integer\n"
)
PEN = (
    "    Tally:\n      required: [badge]\n      allOf:\n"
    '        - $ref: "#/components/schemas/Pen"\n'
    "        - type: object\n          properties:\n            count:\n              type: integer\n"
    "    Pen:\n      type: object\n      properties:\n        badge:\n"
    '          $ref: "#/components/schemas/Badge"\n'
    "    Badge:\n      type: string\n"
)
PINNED = (
    "    Tally:\n      type: object\n      required: [badge]\n      properties:\n        badge:\n"
    '          $ref: "#/components/schemas/Badge"\n'
    "    Badge:\n      type: string\n"
)
VALUES = "          additionalProperties:\n            type: integer\n"
SIZED = (
    "          additionalProperties:\n            type: object\n"
    "            properties:\n              size:\n                type: integer\n"
)
PICK = "          anyOf:\n            - type: string\n            - type: integer\n"


def signal_answer(schema: str) -> str:
    """`GET /signals`, whose success body is `schema` (written at the media type's indent)."""
    return operation_document(
        "  /signals:\n    get:\n      operationId: getSignal\n      responses:\n"
        '        "200":\n          description: ok\n          content:\n            application/json:\n'
        "              schema:\n" + schema
    )


def signal_union(keyword: str, null: bool) -> str:
    """An inline success union of an integer and a boolean, with or without `type: null`."""
    members = ["integer", "boolean"] + (["'null'"] if null else [])
    return f"                {keyword}:\n" + "".join(f"                  - type: {member}\n" for member in members)


def counts(schema: str) -> str:
    return tally(
        "    Tally:\n      type: object\n      properties:\n        counts:\n          type: object\n" + schema
    )


def rejected(body: str) -> str:
    return operation_document(
        '  /kennels:\n    get:\n      operationId: getKennel\n      responses:\n        "200":\n'
        "          description: ok\n          content:\n            application/json:\n              schema:\n"
        '                $ref: "#/components/schemas/Kennel"\n        "400":\n          description: rejected\n'
        "          content:\n            application/json:\n              schema:\n                type: object\n"
        + body,
        "  schemas:\n" + KENNEL,
    )


def emptied(statuses: str) -> str:
    return operation_document(
        '  /kennels:\n    get:\n      operationId: getKennel\n      responses:\n        "200":\n'
        "          description: ok\n          content:\n            application/json:\n              schema:\n"
        '                $ref: "#/components/schemas/Kennel"\n' + statuses,
        "  schemas:\n" + KENNEL,
    )


FLATTEN_ALL = r"src/ir.rs::Builder::add_object[let inlined_by_base = if nullable_annotation \x7c\x7c cyclic_parent \{]"
PROMOTED = r"src/ir.rs::promote_required_parent_properties[if !required && !read_only \{]"
MAP_ARM = r"src/ir.rs::base_type_ref[^ {4}if is_map\(schema\) \{]"
MAP_ANY_OF = r"src/ir.rs::prefer_map_to_union[if schema\.any_of\.is_some\(\)]"
NULLABLE_SUCCESS_ONE_OF = r"src/ir.rs::nullable_success_union[if schema\.one_of\.is_some\(\) \{]"
NULLABLE_SUCCESS_ANY_OF = r"src/ir.rs::nullable_success_union[if schema\.any_of\.is_some\(\) \{]"
NULLABLE_VALUES = r"src/ir.rs::base_type_ref[if nullable_value \{]"
VALUE_HOIST = r"src/ir.rs::Builder::field_type_ref[if let Some\(value\) = inline_value\.filter]"
VALUE_PROPERTIES = r"src/ir.rs::Builder::field_type_ref[let inline_value = if !prop_schema\.properties\.is_empty\(\)]"
VALUE_UNREFERENCED = (
    r"src/ir.rs::Builder::field_type_ref[=(?<=inline_value\.filter\(\x7cvalue\x7c )value\.reference\.is_none\(\)]"
)
NULLABLE_TARGET = r"src/ir.rs::referenced_schema_accepts_none[if target\.nullable_at_references\(\) \{]"
READ_ONLY_OPERAND = r"src/ir.rs::promote_required_parent_properties[=!read_only \{]"
ERROR_STRUCT = r"src/ir.rs::hoist_error_body_types[if is_inline_struct\(schema\) \{]"
BODYLESS = r"src/ir.rs::build_endpoint[if has_bodyless_success\(response_op\) && !has_text_response\(response_op\) \{]"
MIXED_MEDIA_ARM = (
    r"src/ir.rs::build_endpoint[other if empty_beside_body && success_statuses_mix_media\(response_op\) => \{]"
)


# The echo guard's last operand, which the anonymous and OAuth2 echo rows audit as
# their shared condition rather than declare as an interaction site.
ECHO_ANONYMOUS = r"src/ir.rs::body_response_same_ref[=\(false, false\) => true,]"
ECHO_OAUTH = r"src/ir.rs::body_response_same_ref[=\(true, _\) => true,]"
ECHO_GUARD = r"src/ir.rs::body_response_same_ref[=\(false, true\) => false,]"
BASIC_REQUIRED = r"src/emit.rs::auth_wrapper_parts[=^ {16}format!\(.*httpx\.BasicAuth\(self\._get_]"
OBJECT_QUERY = r"src/ir.rs::requires_object_query[=!schema\.properties\.is_empty\(\)]"
REFERENCED_OBJECT_QUERY = r"src/ir.rs::requires_object_query[if declares_object\(target\) \{]"
HEADER_ENUM_ARM = r"src/emit.rs::append_request_call_args[let value = if header_param\.enum_value]"
QUERY_EXAMPLE_DROPPED = r"src/ir.rs::build_endpoint[} else if omit_synthesized_example$]"
QUERY_EXAMPLE_TAKEN = r"src/ir.rs::build_endpoint[=^ {16}query_parameter_example\(doc, p\)$]"
ALIASED_TEMPORAL = r"src/ir.rs::build_endpoint[=TypeRef::Primitive\(Prim::Datetime\) => Some\(Prim::Datetime\),]"
BODY_COLLISION = r"src/ir.rs::build_endpoint[if let Some\(prefix\) = &collision_prefix]"
QUERY_UNION_GLOBAL = r"src/ir.rs::parameter_union_is_global[=parameter\.required\.unwrap_or\(false\) == nullable]"
ONE_OR_MANY = r"src/ir.rs::one_or_many_query_schema[=let nullable = non_null\.len\(\) < members\.len\(\)]"
BASIC = "  securitySchemes:\n    basicAuth:\n      type: http\n      scheme: basic\n"
OAUTH = (
    "  securitySchemes:\n    kennelOAuth:\n      type: oauth2\n      flows:\n        clientCredentials:\n"
    "          tokenUrl: https://kennels.example.com/token\n          scopes: {}\n"
)
# The client wrapper's header line for required basic credentials.
REQUIRED_BASIC = "httpx.BasicAuth(self._get_username(), self._get_password())"
TALLY_FILTER = (
    "    TallyFilter:\n      type: object\n      properties:\n        marks:\n          type: array\n"
    "          items:\n            type: string\n    TallyCode:\n      type: string\n"
)
EXAMPLED_CRAFT = (
    "    Rig:\n      type: string\n      enum: [glider, balloon]\n      example: balloon\n"
    "    Tag:\n      type: string\n      example: hangar-nine\n"
    "    Landed:\n      type: string\n      format: date-time\n"
)
HANGAR_BAY = "hangars/raw_client.py"


def tally_query(schema: str) -> str:
    return (
        "  /tallies:\n    get:\n      operationId: listTallies\n      parameters:\n        - name: filter\n"
        "          in: query\n          required: true\n          schema:\n"
        + schema
        + "        - name: ids\n          in: query\n          required: true\n          schema:\n"
        "            type: array\n            items:\n              type: string\n"
        '      responses:\n        "204":\n          description: done\n'
    )


def craft_query(target: str) -> str:
    return (
        "  /craft:\n    get:\n      operationId: listCraft\n      parameters:\n        - name: kind\n"
        f'          in: query\n          required: true\n          schema:\n            $ref: "#/components/schemas/{target}"\n'
        '      responses:\n        "204":\n          description: done\n'
    )


# A second operation without the header keeps it a per-call argument, not a client-wide global.
def craft_header(target: str) -> str:
    return (
        "  /craft:\n    get:\n      operationId: listCraft\n      parameters:\n        - name: X-Craft-Kind\n"
        f'          in: header\n          required: true\n          schema:\n            $ref: "#/components/schemas/{target}"\n'
        '      responses:\n        "204":\n          description: done\n'
        '  /hangars:\n    get:\n      operationId: listHangars\n      responses:\n        "204":\n          description: done\n'
    )


def locker_claim(header: str) -> str:
    return (
        "  /lockers/{lockerId}/claims:\n    post:\n      operationId: claimLocker\n      parameters:\n"
        "        - name: lockerId\n          in: path\n          required: true\n          schema:\n            type: string\n"
        f"        - name: {header}\n          in: header\n          schema:\n            type: string\n"
        "      requestBody:\n        required: true\n        content:\n          application/json:\n            schema:\n"
        "              type: object\n              properties:\n                owner:\n                  type: string\n"
        "                shelf:\n                  type: string\n"
        '      responses:\n        "204":\n          description: done\n'
        '  /lockers:\n    get:\n      operationId: listLockers\n      responses:\n        "204":\n          description: done\n'
    )


def tagged_union(location: str, keyword: str) -> str:
    return (
        "  /hangars:\n    get:\n      operationId: listHangars\n      tags: [hangars]\n      parameters:\n"
        f"        - name: bay\n          in: {location}\n          schema:\n            {keyword}:\n"
        "              - type: string\n              - type: integer\n"
        '      responses:\n        "204":\n          description: done\n'
        '  /runways:\n    get:\n      operationId: listRunways\n      tags: [hangars]\n      responses:\n        "204":\n          description: done\n'
    )


FORM_JSON_MEDIA = r"src/ir.rs::resolve_request_body[if selected_json_request_media\(rb\)\.is_some\(\) \{]"
FORM_UNION = r"src/ir.rs::resolve_request_body[if let Some\(members\) = obj\.one_of\.as_ref\(\)\.or\(obj\.any_of\.as_ref\(\)\) \{]"
FORM_UNION_SUFFIX = r"src/ir.rs::resolve_request_body[^\s*RequestInputs::Own => \{$]"
# The operation's own parameters beside an inline union body: one arm per keyword.
ANY_OF_BODY_SUFFIX = r"src/ir.rs::resolve_request_body[=\(RequestInputs::Own, false\) => format!]"
ONE_OF_BODY_SUFFIX = r"src/ir.rs::resolve_request_body[=\(RequestInputs::Own, true\) => format!]"
COMPOSED_MEDIA_EXAMPLE = (
    r"src/emit.rs::build_example_inner[let mut example_fields: Vec<&BodyField> = if composed_request_media_example \{]"
)
FALLBACKS_ONLY = r"src/ir.rs::resolve_request_body[=Some\(_\) => ComponentExamplePolicy::PropertyFallbacksOnly,]"
UNION_EXAMPLE = r"src/emit.rs::ExampleCtx::value_from_example[if let TypeRef::Union\(variants\) = t \{]"
MATCHED_VARIANT = r"src/emit.rs::ExampleCtx::value_from_example[if self\.example_matches_type\(variant, &value\) \{]"
MULTIPART_CLAIMS = r"src/ir.rs::rename_claimed_path_params[Some\(RequestBody::Form\(form\)\) if form\.multipart => \{]"
# A path parameter renamed for a name its request body claims.
CLAIMED_RENAME = r'src/ir.rs::rename_claimed_path_params[=^\s+false => format!\("\{\}PathParam"]'


def tally_post(content: str, parameters: str = "") -> str:
    return (
        "  /tallies:\n    post:\n      operationId: postTally\n"
        + parameters
        + "      requestBody:\n        content:\n"
        + content
        + '      responses:\n        "204":\n          description: done\n'
    )


TALLY_JSON = "          application/json:\n            schema:\n"
TALLY_FORM = "          application/x-www-form-urlencoded:\n            schema:\n"
TALLY_QUERY = (
    "      parameters:\n        - name: ledger\n          in: query\n          schema:\n            type: string\n"
)
TALLY_UNION = (
    "              oneOf:\n                - type: object\n                  properties:\n                    count:\n"
    "                      type: integer\n                - type: object\n                  properties:\n"
    "                    label:\n                      type: string\n"
)
TALLY_ANY = TALLY_UNION.replace("oneOf", "anyOf")
LITTER = (
    "              required: [size]\n              properties:\n                note:\n                  type: string\n"
    "                size:\n                  type: integer\n"
)
KENNEL_BASE = '              allOf:\n                - $ref: "#/components/schemas/Kennel"\n'
LITTER_EXAMPLE = "            example:\n              name: Rex\n              note: tidy\n              size: 3\n"
PUPPY = (
    '    Puppy:\n      allOf:\n        - $ref: "#/components/schemas/Kennel"\n'
    "        - type: object\n          required: [size]\n          properties:\n            note:\n"
    "              type: string\n            size:\n              type: integer\n"
    "      example:\n        name: Max\n        note: messy\n        size: 9\n"
)
PUPPY_BODY = '              $ref: "#/components/schemas/Puppy"\n'
PUPPY_EXAMPLE = "            example:\n              name: Rex\n              size: 3\n"
PENS = (
    "    Hutch:\n      type: object\n      required: [name]\n      properties:\n        name:\n          type: string\n"
    "    Cage:\n      type: object\n      required: [width]\n      properties:\n        width:\n          type: integer\n"
)


def crate(union: str, example: str = "") -> str:
    return (
        f"    Crate:\n      type: object\n      required: [pen]\n      properties:\n        pen:\n          {union}:\n"
        '            - $ref: "#/components/schemas/Hutch"\n            - $ref: "#/components/schemas/Cage"\n'
        + example
        + PENS
    )


CRATE_BODY = (
    "              type: object\n              required: [crate]\n              properties:\n                crate:\n"
    '                  $ref: "#/components/schemas/Crate"\n'
)
CAGE_EXAMPLE = "          example:\n            width: 4\n"
PERCH = (
    '    Perch:\n      oneOf:\n        - $ref: "#/components/schemas/Hutch"\n        - $ref: "#/components/schemas/Cage"\n'
    + PENS
)
PERCH_BODY = '              $ref: "#/components/schemas/Perch"\n'
PERCH_EXAMPLE = "            example:\n              width: 4\n"


def bay(body: str) -> str:
    return (
        "  /bays/{slot}:\n    post:\n      operationId: loadBay\n      parameters:\n        - name: slot\n"
        "          in: path\n          required: true\n          schema:\n            type: string\n"
        + body
        + '      responses:\n        "204":\n          description: done\n'
    )


BAY_MULTIPART = (
    "      requestBody:\n        content:\n          multipart/form-data:\n            schema:\n"
    "              type: object\n              properties:\n                slot:\n                  type: string\n"
    "                manifest:\n                  type: string\n                  format: binary\n"
)


OUTCOMES = (
    # Required non-OAuth security holds the echo flag false. The body is its JSON
    # `$ref` whatever media type the document lists first, so the header is dropped
    # with the flag either way: the certified pair sends none for this bearer document
    # (`body-shape-read-from-non-json-media`).
    Outcome(
        "combo-echo-body-effective-non-oauth-required",
        Run(
            operation_document(ECHO_PATHS, BEARER + "  schemas:\n" + KENNEL, "security:\n  - bearerAuth: []\n"),
            ran=(ECHO_GUARD,),
            skipped=(ECHO_ANONYMOUS, ECHO_OAUTH),
            lacks=((RAW, '"content-type"'),),
        ),
        Run(
            operation_document(ECHO_PATHS, "  schemas:\n" + KENNEL),
            ran=(ECHO_ANONYMOUS,),
            skipped=(ECHO_GUARD, ECHO_OAUTH),
            lacks=((RAW, '"content-type"'),),
        ),
    ),
    # A download first beside JSON: JSON beats it, so its own arm returns and
    # the method returns JSON where a download alone streams.
    Outcome(
        "combo-success-json-beside-download",
        Run(
            operation_document(
                responses(
                    "            application/octet-stream: {}\n            application/json:\n              schema:\n                type: object\n"
                )
            ),
            ran=(JSON_BEATS_DOWNLOAD,),
            lacks=((CLIENT, STREAMS),),
        ),
        Run(
            operation_document(responses("            application/octet-stream: {}\n")),
            skipped=(JSON_BEATS_DOWNLOAD,),
            holds=((CLIENT, STREAMS),),
        ),
    ),
    # A binary schema beside JSON streams, where the same media without the schema does not.
    Outcome(
        "combo-success-json-beside-binary-schema",
        Run(
            operation_document(
                responses(
                    "            application/json:\n              schema:\n                type: object\n            application/octet-stream:\n              schema:\n                type: string\n                format: binary\n"
                )
            ),
            ran=(JSON_BESIDE_BINARY,),
            holds=((CLIENT, STREAMS),),
        ),
        Run(
            operation_document(
                responses(
                    "            application/json:\n              schema:\n                type: object\n            application/octet-stream:\n              schema: {}\n"
                )
            ),
            ran=(JSON_BEATS_DOWNLOAD,),
            skipped=(JSON_BESIDE_BINARY,),
            lacks=((CLIENT, STREAMS),),
        ),
    ),
    # Text first beside a download: the first of the two kinds decides, so the method
    # returns `str` where the download streams.
    Outcome(
        "combo-success-text-beside-download",
        Run(
            operation_document(
                responses(
                    "            text/plain:\n              schema:\n                type: string\n            application/octet-stream: {}\n"
                )
            ),
            ran=(FIRST_KIND_DECIDES,),
            holds=((CLIENT, "-> str:"),),
        ),
        Run(
            operation_document(responses("            application/octet-stream: {}\n")),
            skipped=(FIRST_KIND_DECIDES,),
            holds=((CLIENT, STREAMS),),
        ),
    ),
    # An optional body naming a map is passed whole: `passed_whole` reads true, the
    # inline-map operand after it never runs, and the request argument is required.
    Outcome(
        "combo-optional-ref-map-body",
        Run(
            operation_document(
                optional_body('              $ref: "#/components/schemas/Labels"\n'),
                "  schemas:\n" + OPTIONAL_BODY_SCHEMAS,
            ),
            ran=(PASSED_WHOLE,),
            skipped=(INLINE_MAP,),
            holds=((CLIENT, "*, request: Labels,"),),
        ),
        Run(
            operation_document(
                optional_body(
                    "              type: object\n              additionalProperties:\n                type: string\n"
                )
            ),
            ran=(PASSED_WHOLE, INLINE_MAP),
            holds=((CLIENT, "request: typing.Optional["),),
        ),
    ),
    Outcome(
        "combo-optional-ref-union-body",
        Run(
            operation_document(
                optional_body('              $ref: "#/components/schemas/Pick"\n'),
                "  schemas:\n" + OPTIONAL_BODY_SCHEMAS,
            ),
            ran=(PASSED_WHOLE,),
            skipped=(INLINE_MAP,),
            holds=((CLIENT, "*, request: Pick,"),),
        ),
        Run(
            operation_document(
                optional_body(
                    "              type: object\n              additionalProperties:\n                type: string\n"
                )
            ),
            ran=(PASSED_WHOLE, INLINE_MAP),
            holds=((CLIENT, "request: typing.Optional["),),
        ),
    ),
    # An annotated reference to a nullable target reads the target's nullability, so
    # the required property is optional without consulting `required` at all.
    Outcome(
        "combo-annotated-ref-to-nullable-target",
        Run(
            operation_document(ENTRY, "  schemas:\n" + entry_schemas("      nullable: true\n")),
            ran=(TARGET_NULLABLE,),
            skipped=(NOT_REQUIRED,),
            holds=(("types/entry.py", "memo: typing.Optional[str]"),),
        ),
        Run(
            operation_document(ENTRY, "  schemas:\n" + entry_schemas("")),
            ran=(TARGET_NULLABLE, NOT_REQUIRED),
            holds=(("types/entry.py", "memo: str ="),),
        ),
    ),
    # A parameter example beside a `$ref` schema is filtered out, so the referenced
    # schema's example is read instead; beside an inline string declaring no
    # example of its own it is kept (a schema `example` outranks it, as the
    # webflow-v2 golden's `bucketTimeZone` measures).
    Outcome(
        "combo-param-example-beside-ref-schema",
        Run(
            operation_document(
                parcel_query('            $ref: "#/components/schemas/Code"\n'),
                "  schemas:\n    Code:\n      type: string\n      example: ref-sample\n",
            ),
            ran=(SCHEMA_EXAMPLE,),
            holds=((CLIENT, 'code="ref-sample"'),),
        ),
        Run(
            operation_document(parcel_query("            type: string\n")),
            skipped=(SCHEMA_EXAMPLE,),
            holds=((CLIENT, 'code="param-sample"'),),
        ),
    ),
    # A path parameter naming a string enum needs no conversion, so the scalar test
    # after `needs_convert` never runs and the value is interpolated as it is.
    Outcome(
        "combo-path-param-ref-string-enum",
        Run(
            operation_document(craft_path("Kind"), "  schemas:\n" + CRAFT),
            skipped=(URL_SCALARS,),
            holds=((RAW, "encode_path_param(kind)"),),
        ),
        Run(
            operation_document(craft_path("Slot"), "  schemas:\n" + CRAFT),
            ran=(URL_SCALARS,),
            holds=((RAW, "convert_and_respect_annotation_metadata(object_=kind"),),
        ),
    ),
    # A stream-condition operation naming its method takes the method-name arm, not
    # the operationId one, and names its streaming half from the method name.
    Outcome(
        "combo-streaming-method-name",
        Run(
            operation_document(watch("      x-fern-sdk-method-name: watch\n"), "  schemas:\n" + WATCH),
            ran=(NAMED_STREAM,),
            skipped=(ID_STREAM,),
            holds=((CLIENT, "def watch_stream("),),
        ),
        Run(
            operation_document(watch(""), "  schemas:\n" + WATCH),
            ran=(ID_STREAM,),
            skipped=(NAMED_STREAM,),
            holds=((CLIENT, "def watch_events_stream("),),
        ),
    ),
    # An operation's own security replaces the document's: over an unauthenticated
    # document it leaves the API authenticated, so the credential stays required.
    Outcome(
        "combo-document-operation-security",
        Run(
            operation_document(secured("      security:\n        - bearerAuth: []\n"), BEARER, "security: []\n"),
            skipped=(UNAUTHENTICATED,),
            lacks=((CLIENT, OPTIONAL_TOKEN),),
        ),
        Run(
            operation_document(secured(""), BEARER, "security: []\n"),
            ran=(UNAUTHENTICATED,),
            holds=((CLIENT, OPTIONAL_TOKEN),),
        ),
    ),
    # An operation's empty list replaces the document's requirement, so the API is
    # not wholly authenticated and the credential becomes optional.
    Outcome(
        "combo-document-security-security-empty",
        Run(
            operation_document(secured("      security: []\n"), BEARER, "security:\n  - bearerAuth: []\n"),
            ran=(SECURITY_OPT_OUT,),
            holds=((CLIENT, OPTIONAL_TOKEN),),
        ),
        Run(
            operation_document(secured(""), BEARER, "security:\n  - bearerAuth: []\n"),
            skipped=(SECURITY_OPT_OUT,),
            lacks=((CLIENT, OPTIONAL_TOKEN),),
        ),
    ),
    # A nullability-only `allOf` member written OpenAPI 3.1's way sets `flatten_all`,
    # so the model copies its base's fields flat where the same composition without it
    # extends the base (3.0's `nullable: true` member does not: Plaid's
    # `RecurringTransferNullable`).
    Outcome(
        "combo-allof-nullable-member",
        Run(
            tally(KENNEL + "    Tally:\n" + TALLY_MEMBERS + '        - type: [object, "null"]\n'),
            ran=(FLATTEN_ALL,),
            holds=(("types/tally.py", "class Tally(UniversalBaseModel):"),),
        ),
        Run(
            tally(KENNEL + "    Tally:\n" + TALLY_MEMBERS),
            skipped=(FLATTEN_ALL,),
            holds=(("types/tally.py", "class Tally(Kennel):"),),
        ),
    ),
    # The composition's own `required` names a base property, so it is promoted to a
    # required field of a flat model where the composition alone extends the base.
    Outcome(
        "combo-allof-with-required",
        Run(
            tally(KENNEL + "    Tally:\n      required: [name]\n" + TALLY_MEMBERS),
            ran=(PROMOTED,),
            holds=(("types/tally.py", "    name: str\n"),),
        ),
        Run(
            tally(KENNEL + "    Tally:\n" + TALLY_MEMBERS),
            skipped=(PROMOTED,),
            lacks=(("types/tally.py", "name"),),
        ),
    ),
    # A map beside an `anyOf` sets `map_first`: the union arm is passed over for the
    # map arm, and the property is a dict where the `anyOf` alone hoists a union.
    Outcome(
        "combo-map-beside-anyof",
        Run(
            counts(VALUES + PICK),
            ran=(MAP_ANY_OF, MAP_ARM),
            holds=(("types/tally.py", "counts: typing.Optional[typing.Dict[str, int]]"),),
        ),
        Run(
            counts(PICK),
            skipped=(MAP_ANY_OF, MAP_ARM),
            holds=(("types/tally_counts.py", "TallyCounts = typing.Union[str, int]"),),
        ),
    ),
    # The same beside a `oneOf`, which decides `map_first` before the `anyOf` test runs.
    Outcome(
        "combo-map-beside-oneof",
        Run(
            counts(VALUES + PICK.replace("anyOf", "oneOf")),
            ran=(MAP_ARM,),
            skipped=(MAP_ANY_OF,),
            holds=(("types/tally.py", "counts: typing.Optional[typing.Dict[str, int]]"),),
        ),
        Run(
            counts(PICK.replace("anyOf", "oneOf")),
            skipped=(MAP_ANY_OF, MAP_ARM),
            holds=(("types/tally_counts.py", "TallyCounts = typing.Union[str, int]"),),
        ),
    ),
    # A map's nullable value schema opens the optional-value arm, so the dict's value
    # type is `Optional` where a plain value schema leaves it bare.
    Outcome(
        "combo-map-of-nullable-values",
        Run(
            counts(VALUES + "            nullable: true\n"),
            ran=(NULLABLE_VALUES,),
            holds=(("types/tally.py", "typing.Optional[typing.Dict[str, typing.Optional[int]]]"),),
        ),
        Run(
            counts(VALUES),
            skipped=(NULLABLE_VALUES,),
            holds=(("types/tally.py", "typing.Optional[typing.Dict[str, int]]"),),
        ),
    ),
    # Properties beside a map value short-circuit the value-hoisting test, so the
    # property is a model of its own where the bare map hoists `{Owner}{Prop}Value`.
    Outcome(
        "combo-properties-beside-additional-properties",
        Run(
            counts("          properties:\n            label:\n              type: string\n" + SIZED),
            ran=(VALUE_PROPERTIES,),
            skipped=(VALUE_UNREFERENCED, VALUE_HOIST),
            holds=(("types/tally.py", "counts: typing.Optional[TallyCounts]"),),
        ),
        Run(
            counts(SIZED),
            ran=(VALUE_UNREFERENCED, VALUE_HOIST),
            skipped=(VALUE_PROPERTIES,),
            holds=(("types/tally.py", "typing.Dict[str, TallyCountsValue]"),),
        ),
    ),
    # A required property naming a nullable component reads the target's nullability,
    # so it is optional without the `required` test after it ever running.
    Outcome(
        "combo-property-ref-to-nullable-target",
        Run(
            tally(PINNED + "      nullable: true\n"),
            ran=(NULLABLE_TARGET,),
            skipped=(TARGET_NULLABLE, NOT_REQUIRED),
            holds=(("types/tally.py", "badge: typing.Optional[Badge]"),),
        ),
        Run(
            tally(PINNED),
            ran=(TARGET_NULLABLE, NOT_REQUIRED),
            skipped=(NULLABLE_TARGET,),
            holds=(("types/tally.py", "badge: Badge\n"),),
        ),
    ),
    # A parent property naming a `readOnly` component reads `!read_only` false, so the
    # child's `required` never promotes it and the model still extends the parent.
    Outcome(
        "combo-property-ref-to-read-only-target",
        Run(
            tally(PEN + "      readOnly: true\n"),
            ran=(READ_ONLY_OPERAND,),
            skipped=(PROMOTED,),
            holds=(("types/tally.py", "class Tally(Pen):"),),
        ),
        Run(
            tally(PEN),
            ran=(READ_ONLY_OPERAND, PROMOTED),
            holds=(("types/tally.py", "badge: Badge\n"),),
        ),
    ),
    # An error response's inline object with properties is an inline struct, so its
    # error class carries a hoisted body model where a bare object stays a dict.
    Outcome(
        "combo-error-object",
        Run(
            rejected("                properties:\n                  reason:\n                    type: string\n"),
            ran=(ERROR_STRUCT,),
            holds=(("errors/bad_request_error.py", "body: BadRequestErrorBody,"),),
        ),
        Run(
            rejected(""),
            skipped=(ERROR_STRUCT,),
            holds=(("errors/bad_request_error.py", "body: typing.Dict[str, typing.Any],"),),
        ),
    ),
    # A bodyless `204` beside a typed `200` opens the empty-success arm and its mixed-media
    # arm, so the method returns its model optionally where the `200` alone returns it as is.
    Outcome(
        "combo-success-statuses-mixed-media",
        Run(
            emptied('        "204":\n          description: emptied\n'),
            ran=(BODYLESS, MIXED_MEDIA_ARM),
            holds=((CLIENT, "-> typing.Optional[Kennel]:"),),
        ),
        Run(
            emptied(""),
            skipped=(BODYLESS, MIXED_MEDIA_ARM),
            holds=((CLIENT, "-> Kennel:"),),
        ),
    ),
    # A document requirement naming a basic scheme makes the credentials required:
    # the required arm runs, where without it the operation leaves them optional.
    Outcome(
        "combo-basic-auth-document-requirement",
        Run(
            operation_document(secured(""), BASIC, "security:\n  - basicAuth: []\n"),
            ran=(BASIC_REQUIRED,),
            skipped=(UNAUTHENTICATED,),
            holds=(("core/client_wrapper.py", REQUIRED_BASIC),),
        ),
        Run(
            operation_document(secured(""), BASIC),
            ran=(UNAUTHENTICATED,),
            skipped=(BASIC_REQUIRED,),
            lacks=(("core/client_wrapper.py", REQUIRED_BASIC),),
        ),
    ),
    # An operation's own requirement naming a basic scheme, with none on the
    # document, makes the credentials required the same way.
    Outcome(
        "combo-basic-auth-operation-requirement",
        Run(
            operation_document(secured("      security:\n        - basicAuth: []\n"), BASIC),
            ran=(BASIC_REQUIRED,),
            skipped=(UNAUTHENTICATED,),
            holds=(("core/client_wrapper.py", REQUIRED_BASIC),),
        ),
        Run(
            operation_document(secured(""), BASIC),
            ran=(UNAUTHENTICATED,),
            skipped=(BASIC_REQUIRED,),
            lacks=(("core/client_wrapper.py", REQUIRED_BASIC),),
        ),
    ),
    # An anonymous alternative beside a bearer requirement skips the required-security
    # return, so the echo flag holds; the header is dropped with the flag or without it.
    Outcome(
        "combo-echo-body-effective-anonymous",
        Run(
            operation_document(ECHO_PATHS, BEARER + "  schemas:\n" + KENNEL, "security:\n  - bearerAuth: []\n  - {}\n"),
            ran=(ECHO_ANONYMOUS,),
            skipped=(ECHO_GUARD,),
            lacks=((RAW, '"content-type"'),),
        ),
        Run(
            operation_document(ECHO_PATHS, BEARER + "  schemas:\n" + KENNEL, "security:\n  - bearerAuth: []\n"),
            ran=(ECHO_GUARD,),
            skipped=(ECHO_ANONYMOUS,),
            lacks=((RAW, '"content-type"'),),
        ),
    ),
    # Required OAuth2 security skips the required-security return a bearer one takes,
    # so the echo flag holds; the header is dropped with the flag or without it.
    Outcome(
        "combo-echo-body-effective-oauth2",
        Run(
            operation_document(ECHO_PATHS, OAUTH + "  schemas:\n" + KENNEL, "security:\n  - kennelOAuth: []\n"),
            ran=(ECHO_OAUTH,),
            skipped=(ECHO_GUARD,),
            lacks=((RAW, '"content-type"'),),
        ),
        Run(
            operation_document(ECHO_PATHS, BEARER + "  schemas:\n" + KENNEL, "security:\n  - bearerAuth: []\n"),
            ran=(ECHO_GUARD,),
            skipped=(ECHO_OAUTH,),
            lacks=((RAW, '"content-type"'),),
        ),
    ),
    # A required query object with properties is built as its class in the worked call,
    # where a string is passed as text; the required query array beside it is sent in
    # both (the `required-query-array-example` departure).
    Outcome(
        "combo-query-param-inline-object",
        Run(
            operation_document(
                tally_query(
                    "            type: object\n            properties:\n              marks:\n"
                    "                type: array\n                items:\n                  type: string\n"
                )
            ),
            ran=(OBJECT_QUERY,),
            holds=((CLIENT, "filter=ListTalliesRequestFilter(),"), (CLIENT, 'ids=["ids"]')),
        ),
        Run(
            operation_document(tally_query("            type: string\n")),
            skipped=(OBJECT_QUERY,),
            holds=((CLIENT, 'ids=["ids"]'),),
            lacks=((CLIENT, "filter=ListTalliesRequestFilter("),),
        ),
    ),
    # The same through a `$ref` to an object component: the reference is resolved
    # first, and the worked call builds that component's class.
    Outcome(
        "combo-query-param-ref-object",
        Run(
            operation_document(
                tally_query('            $ref: "#/components/schemas/TallyFilter"\n'), "  schemas:\n" + TALLY_FILTER
            ),
            ran=(REFERENCED_OBJECT_QUERY,),
            holds=((CLIENT, "filter=TallyFilter(),"), (CLIENT, 'ids=["ids"]')),
        ),
        Run(
            operation_document(
                tally_query('            $ref: "#/components/schemas/TallyCode"\n'), "  schemas:\n" + TALLY_FILTER
            ),
            skipped=(REFERENCED_OBJECT_QUERY,),
            holds=((CLIENT, 'ids=["ids"]'),),
            lacks=((CLIENT, "filter=TallyFilter("),),
        ),
    ),
    # A header naming a string-enum component is sent by its `.value`; one naming a
    # plain string component is stringified.
    Outcome(
        "combo-header-param-ref-string-enum",
        Run(
            operation_document(craft_header("Rig"), "  schemas:\n" + EXAMPLED_CRAFT),
            ran=(HEADER_ENUM_ARM,),
            holds=((RAW, '"X-Craft-Kind": craft_kind.value if'),),
        ),
        Run(
            operation_document(craft_header("Tag"), "  schemas:\n" + EXAMPLED_CRAFT),
            skipped=(HEADER_ENUM_ARM,),
            holds=((RAW, '"X-Craft-Kind": str(craft_kind) if'),),
        ),
    ),
    # A query parameter naming a string-enum component drops its example, so the call
    # takes the first member; a plain string component's example is kept.
    Outcome(
        "combo-query-param-ref-string-enum",
        Run(
            operation_document(craft_query("Rig"), "  schemas:\n" + EXAMPLED_CRAFT),
            ran=(QUERY_EXAMPLE_DROPPED,),
            skipped=(QUERY_EXAMPLE_TAKEN,),
            holds=((CLIENT, "kind=Rig.GLIDER,"),),
            lacks=((CLIENT, "balloon"),),
        ),
        Run(
            operation_document(craft_query("Tag"), "  schemas:\n" + EXAMPLED_CRAFT),
            ran=(QUERY_EXAMPLE_TAKEN,),
            skipped=(QUERY_EXAMPLE_DROPPED,),
            holds=((CLIENT, 'kind="hangar-nine",'),),
        ),
    ),
    # A query parameter naming a date-time component is serialized as a datetime;
    # one naming a plain string component is sent as it is.
    Outcome(
        "combo-query-param-ref-date-time",
        Run(
            operation_document(craft_query("Landed"), "  schemas:\n" + EXAMPLED_CRAFT),
            ran=(ALIASED_TEMPORAL,),
            holds=((RAW, '"kind": serialize_datetime(kind),'),),
        ),
        Run(
            operation_document(craft_query("Tag"), "  schemas:\n" + EXAMPLED_CRAFT),
            skipped=(ALIASED_TEMPORAL,),
            holds=((RAW, '"kind": kind,'),),
        ),
    ),
    # A body property sharing a header's name takes the body-context prefix; beside
    # a header of another name it keeps its own.
    Outcome(
        "combo-body-property-named-as-header-param",
        Run(
            operation_document(locker_claim("shelf")),
            ran=(BODY_COLLISION,),
            holds=((RAW, '"shelf": claim_locker_request_shelf,'),),
        ),
        Run(
            operation_document(locker_claim("tier")),
            skipped=(BODY_COLLISION,),
            holds=((RAW, '"shelf": shelf,'),),
        ),
    ),
    # An optional, non-nullable query `anyOf` is declared in the root `types/`; the
    # same union on a header stays in its tag's package.
    Outcome(
        "combo-query-param-anyof",
        Run(
            operation_document(tagged_union("query", "anyOf")),
            ran=(QUERY_UNION_GLOBAL, ONE_OR_MANY),
            holds=((HANGAR_BAY, "from ..types.list_hangars_request_bay import"),),
        ),
        Run(
            operation_document(tagged_union("header", "anyOf")),
            skipped=(QUERY_UNION_GLOBAL, ONE_OR_MANY),
            holds=((HANGAR_BAY, "from .types.list_hangars_request_bay import"),),
        ),
    ),
    Outcome(
        "combo-query-param-oneof",
        Run(
            operation_document(tagged_union("query", "oneOf")),
            ran=(QUERY_UNION_GLOBAL, ONE_OR_MANY),
            holds=((HANGAR_BAY, "from ..types.list_hangars_request_bay import"),),
        ),
        Run(
            operation_document(tagged_union("header", "oneOf")),
            skipped=(QUERY_UNION_GLOBAL, ONE_OR_MANY),
            holds=((HANGAR_BAY, "from .types.list_hangars_request_bay import"),),
        ),
    ),
    # A urlencoded union with no JSON beside it skips the JSON `continue` and takes
    # the union arm: the body is one named union sent through `data=`, not `json=`.
    Outcome(
        "combo-form-urlencoded-union-body",
        Run(
            operation_document(tally_post(TALLY_FORM + TALLY_UNION)),
            ran=(FORM_UNION,),
            skipped=(FORM_JSON_MEDIA,),
            holds=((RAW, "object_=request, annotation=PostTallyRequest,"),),
            lacks=((RAW, "json=request"),),
        ),
        Run(
            operation_document(tally_post(TALLY_JSON + "              type: object\n" + TALLY_FORM + TALLY_UNION)),
            ran=(FORM_JSON_MEDIA,),
            skipped=(FORM_UNION,),
            holds=((RAW, "json=request,"),),
            lacks=((RAW, "x-www-form-urlencoded"),),
        ),
    ),
    # A query parameter beside an inline `anyOf` body is an input beside it, so
    # the hoisted union takes the `Body` infix it lacks alone.
    Outcome(
        "combo-params-beside-inline-anyof-body",
        Run(
            operation_document(tally_post(TALLY_JSON + TALLY_ANY, TALLY_QUERY)),
            ran=(ANY_OF_BODY_SUFFIX,),
            holds=((CLIENT, "request: PostTallyRequestBody,"),),
        ),
        Run(
            operation_document(tally_post(TALLY_JSON + TALLY_ANY)),
            skipped=(ANY_OF_BODY_SUFFIX,),
            holds=((CLIENT, "request: PostTallyRequest,"),),
            lacks=((CLIENT, "PostTallyRequestBody"),),
        ),
    ),
    Outcome(
        "combo-params-beside-inline-oneof-body",
        Run(
            operation_document(tally_post(TALLY_JSON + TALLY_UNION, TALLY_QUERY)),
            ran=(ONE_OF_BODY_SUFFIX,),
            holds=((CLIENT, "request: PostTallyRequestBody,"),),
        ),
        Run(
            operation_document(tally_post(TALLY_JSON + TALLY_UNION)),
            skipped=(ONE_OF_BODY_SUFFIX,),
            holds=((CLIENT, "request: PostTallyRequest,"),),
            lacks=((CLIENT, "PostTallyRequestBody"),),
        ),
    ),
    # A query parameter beside a urlencoded union names it in the form arm's own
    # suffix test: the union takes the `Body` infix, the JSON union arm never runs.
    Outcome(
        "combo-form-urlencoded-body-with-params",
        Run(
            operation_document(tally_post(TALLY_FORM + TALLY_UNION, TALLY_QUERY)),
            ran=(FORM_UNION_SUFFIX,),
            skipped=(ANY_OF_BODY_SUFFIX, ONE_OF_BODY_SUFFIX),
            holds=((CLIENT, "request: PostTallyRequestBody,"),),
        ),
        Run(
            operation_document(tally_post(TALLY_FORM + TALLY_UNION)),
            skipped=(FORM_UNION_SUFFIX, ANY_OF_BODY_SUFFIX, ONE_OF_BODY_SUFFIX),
            holds=((CLIENT, "request: PostTallyRequest,"),),
            lacks=((CLIENT, "PostTallyRequestBody"),),
        ),
    ),
    # A media example on an inline `allOf` body is a composed media example: the
    # example passes the inherited field it names, ahead of the body's own.
    Outcome(
        "combo-media-example-on-inline-allof-body",
        Run(
            operation_document(tally_post(TALLY_JSON + KENNEL_BASE + LITTER + LITTER_EXAMPLE), "  schemas:\n" + KENNEL),
            ran=(COMPOSED_MEDIA_EXAMPLE,),
            holds=((CLIENT, 'name="Rex",\n            note="tidy",\n            size=3,'),),
        ),
        Run(
            operation_document(tally_post(TALLY_JSON + LITTER + LITTER_EXAMPLE), "  schemas:\n" + KENNEL),
            skipped=(COMPOSED_MEDIA_EXAMPLE,),
            holds=((CLIENT, 'note="tidy",\n            size=3,'),),
            lacks=((CLIENT, 'name="Rex"'),),
        ),
    ),
    # A media example on a referenced `allOf` body keeps the component's example
    # to property fallbacks only, so the media's values replace the component's.
    Outcome(
        "combo-media-example-on-ref-allof-body",
        Run(
            operation_document(tally_post(TALLY_JSON + PUPPY_BODY + PUPPY_EXAMPLE), "  schemas:\n" + KENNEL + PUPPY),
            ran=(COMPOSED_MEDIA_EXAMPLE, FALLBACKS_ONLY),
            holds=((CLIENT, 'name="Rex",\n            size=3,'),),
            lacks=((CLIENT, 'note="messy"'),),
        ),
        Run(
            operation_document(tally_post(TALLY_JSON + PUPPY_BODY), "  schemas:\n" + KENNEL + PUPPY),
            skipped=(COMPOSED_MEDIA_EXAMPLE, FALLBACKS_ONLY),
            holds=((CLIENT, 'name="Max",\n            note="messy",\n            size=9,'),),
            lacks=((CLIENT, 'name="Rex"'),),
        ),
    ),
    # An `anyOf` property's own example picks the member it matches, where the
    # same property without one synthesizes its first member.
    Outcome(
        "combo-anyof-schema-example",
        Run(
            operation_document(tally_post(TALLY_JSON + CRATE_BODY), "  schemas:\n" + crate("anyOf", CAGE_EXAMPLE)),
            ran=(UNION_EXAMPLE, MATCHED_VARIANT),
            holds=((CLIENT, "pen=Cage("), (CLIENT, "width=4,")),
            lacks=((CLIENT, "pen=Hutch("),),
        ),
        Run(
            operation_document(tally_post(TALLY_JSON + CRATE_BODY), "  schemas:\n" + crate("anyOf")),
            skipped=(UNION_EXAMPLE, MATCHED_VARIANT),
            holds=((CLIENT, "pen=Hutch("),),
            lacks=((CLIENT, "pen=Cage("),),
        ),
    ),
    # A media example on a referenced `oneOf` body is matched to the member it
    # fits; without it the request synthesizes the first member.
    Outcome(
        "combo-media-example-on-ref-union-body",
        Run(
            operation_document(tally_post(TALLY_JSON + PERCH_BODY + PERCH_EXAMPLE), "  schemas:\n" + PERCH),
            ran=(UNION_EXAMPLE, MATCHED_VARIANT),
            holds=((CLIENT, "request=Cage(\n                width=4,"),),
            lacks=((CLIENT, "request=Hutch("),),
        ),
        Run(
            operation_document(tally_post(TALLY_JSON + PERCH_BODY), "  schemas:\n" + PERCH),
            skipped=(UNION_EXAMPLE, MATCHED_VARIANT),
            holds=((CLIENT, 'request=Hutch(\n                name="name",'),),
            lacks=((CLIENT, "request=Cage("),),
        ),
    ),
    # A multipart property claims the name of the path parameter beside it, so
    # the path argument is renamed `slot_path_param`; without the body it is not.
    Outcome(
        "combo-multipart-body-with-params",
        Run(
            operation_document(bay(BAY_MULTIPART)),
            ran=(MULTIPART_CLAIMS, CLAIMED_RENAME),
            holds=((CLIENT, "        slot_path_param: str,\n"), (CLIENT, "slot: typing.Optional[str] = OMIT,")),
        ),
        Run(
            operation_document(bay("")),
            skipped=(MULTIPART_CLAIMS, CLAIMED_RENAME),
            holds=((CLIENT, "def load_bay(self, slot: str, *,"),),
            lacks=((CLIENT, "slot_path_param"),),
        ),
    ),
)


class ReachedRegion(NamedTuple):
    file: str
    start_line: int
    start_column: int
    end_line: int
    end_column: int


@dataclass(frozen=True)
class ControlRegionCounts:
    first: int
    second: int
    both: int


@dataclass(frozen=True)
class RegionUnionReport:
    schema_version: Literal[1]
    key: str
    handlers: tuple[str, ...]
    counts: ControlRegionCounts
    both_only: tuple[ReachedRegion, ...]
    singles_only: tuple[ReachedRegion, ...]

    @classmethod
    def read(cls, path: Path, handler_pattern: str) -> RegionUnionReport:
        raw = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict) or set(raw) != {field.name for field in fields(cls)}:
            raise ValueError(f"{path}: expected the version-1 region report fields")
        if type(raw["schema_version"]) is not int or raw["schema_version"] != 1:
            raise ValueError(f"{path}: expected schema_version = 1")
        key = raw["key"]
        if not isinstance(key, str) or key != path.parent.name or not key.startswith("combo-"):
            raise ValueError(f"{path}: report key must name its combination directory")

        def number(value: object) -> int:
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise ValueError(f"{path}: region coordinates and counts must be non-negative integers")
            return value

        handlers = raw["handlers"]
        if not isinstance(handlers, list) or not handlers:
            raise ValueError(f"{path}: handlers must be a nonempty list")
        parsed_handlers: list[str] = []
        for handler in handlers:
            if not isinstance(handler, str) or re.fullmatch(handler_pattern, handler) is None:
                raise ValueError(f"{path}: invalid handler {handler!r}")
            parsed_handlers.append(handler)
        if len(set(parsed_handlers)) != len(parsed_handlers):
            raise ValueError(f"{path}: duplicate handlers")
        counts = raw["counts"]
        if not isinstance(counts, dict) or set(counts) != {field.name for field in fields(ControlRegionCounts)}:
            raise ValueError(f"{path}: counts must name first, second and both")

        def regions(value: object) -> tuple[ReachedRegion, ...]:
            if not isinstance(value, list):
                raise ValueError(f"{path}: regions must be a list")
            parsed = []
            for region in value:
                if not isinstance(region, list) or len(region) != len(ReachedRegion._fields):
                    raise ValueError(f"{path}: a region needs its source file and four coordinates")
                file, start_line, start_column, end_line, end_column = region
                if (
                    not isinstance(file, str)
                    or not file.startswith("src/")
                    or not file.endswith(".rs")
                    or any(part in {"", ".", ".."} for part in file.split("/"))
                    or "\\" in file
                    or ":" in file
                ):
                    raise ValueError(f"{path}: region file must be a repository-relative Rust source")
                reached = ReachedRegion(
                    file, number(start_line), number(start_column), number(end_line), number(end_column)
                )
                if (reached.start_line, reached.start_column) > (reached.end_line, reached.end_column):
                    raise ValueError(f"{path}: a region must end at or after where it starts")
                parsed.append(reached)
            if parsed != sorted(set(parsed)):
                raise ValueError(f"{path}: regions must be sorted and unique")
            return tuple(parsed)

        return cls(
            1,
            key,
            tuple(parsed_handlers),
            ControlRegionCounts(number(counts["first"]), number(counts["second"]), number(counts["both"])),
            regions(raw["both_only"]),
            regions(raw["singles_only"]),
        )


class RegionUnionReportTest(unittest.TestCase):
    def test_typed_reports_round_trip_every_committed_report_without_changing_its_schema(self) -> None:
        reports = sorted(
            (REPO / "docs/openapi-surface/witness-search-operation-combinations/controls").glob("*/region-union.json")
        )
        self.assertEqual(3, len(reports))
        pattern = golden_reach().HANDLER_SPEC
        for path in reports:
            with self.subTest(report=path.parent.name):
                report = RegionUnionReport.read(path, pattern)
                self.assertEqual(path.read_text(encoding="utf-8"), json.dumps(asdict(report), indent=2) + "\n")

    def test_report_fields_are_validated_before_replay_and_recover_after_repair(self) -> None:
        source = next(
            (REPO / "docs/openapi-surface/witness-search-operation-combinations/controls").glob("*/region-union.json")
        )
        pattern = golden_reach().HANDLER_SPEC
        original = source.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / source.parent.name / source.name
            path.parent.mkdir()
            path.write_text(original, encoding="utf-8")
            self.assertEqual(source.parent.name, RegionUnionReport.read(path, pattern).key)
            variants = []
            raw = json.loads(original)
            raw["schema_version"] = 2
            variants.append(raw)
            raw = json.loads(original)
            raw["counts"]["first"] = True
            variants.append(raw)
            raw = json.loads(original)
            raw["counts"]["extra"] = 0
            variants.append(raw)
            raw = json.loads(original)
            raw["both_only"] = [["src/ir.rs", 1]]
            variants.append(raw)
            raw = json.loads(original)
            raw["both_only"] = [["src/ir.rs", 9, 4, 9, 1]]
            variants.append(raw)
            raw = json.loads(original)
            raw["handlers"] = ["not-a-handler"]
            variants.append(raw)
            for broken in variants:
                with self.subTest(record=broken):
                    path.write_text(json.dumps(broken), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        RegionUnionReport.read(path, pattern)
            path.write_text(original, encoding="utf-8")
            self.assertEqual(source.parent.name, RegionUnionReport.read(path, pattern).key)


def echo_call(security: str = "", answer: str = "Waybill") -> str:
    """One operation posting a `Waybill` and answering `answer`, under `security`."""
    return (
        "  /waybills:\n    post:\n      operationId: fileWaybill\n"
        + security
        + "      requestBody:\n        required: true\n        content:\n          application/json:\n"
        + '            schema:\n              $ref: "#/components/schemas/Waybill"\n'
        + '      responses:\n        "200":\n          description: ok\n          content:\n'
        + f'            application/json:\n              schema:\n                $ref: "#/components/schemas/{answer}"\n'
    )


WAYBILL_SCHEMAS = (
    "  schemas:\n    Waybill:\n      type: object\n      properties:\n        consignee:\n          type: string\n"
    "    Receipt:\n      type: object\n      properties:\n        stamp:\n          type: string\n"
)
OAUTH_SCHEME = (
    "  securitySchemes:\n    gate:\n      type: oauth2\n      flows:\n        clientCredentials:\n"
    "          tokenUrl: https://example.invalid/token\n          scopes: {}\n"
)
KEY_SCHEME = "  securitySchemes:\n    gate:\n      type: apiKey\n      in: header\n      name: X-Gate\n"
BEARER_SCHEME = "  securitySchemes:\n    gate:\n      type: http\n      scheme: bearer\n"
OWN_GATE = "      security:\n        - gate: []\n"
NO_GATE = "      security: []\n"
ROOT_GATE = "security:\n  - gate: []\n"


def gated_call(security: str = "") -> str:
    return (
        "  /gates:\n    get:\n      operationId: listGates\n"
        + security
        + '      responses:\n        "204":\n          description: done\n'
    )


def craft_path_schema(schema: str) -> str:
    return (
        "  /craft/{kind}:\n    get:\n      operationId: getCraft\n      parameters:\n        - name: kind\n"
        f"          in: path\n          required: true\n          schema:\n{schema}"
        '      responses:\n        "204":\n          description: done\n'
    )


def survey_query(schema: str, location: str = "query") -> str:
    return (
        "  /surveys:\n    get:\n      operationId: listSurveys\n      parameters:\n        - name: filter\n"
        f"          in: {location}\n          required: true\n          schema:\n{schema}"
        '      responses:\n        "204":\n          description: done\n'
    )


SURVEY_SCHEMAS = (
    "  schemas:\n    Survey:\n      type: object\n      properties:\n        area:\n          type: string\n"
    "    Label:\n      type: string\n"
)


def form_body(media: str, schema: str) -> str:
    return (
        "  /grants:\n    post:\n      operationId: claimGrant\n      requestBody:\n        required: true\n"
        f"        content:\n          {media}:\n            schema:\n{schema}"
        '      responses:\n        "204":\n          description: done\n'
    )


GRANT_UNION = (
    "              {keyword}:\n"
    "                - type: object\n                  properties:\n                    code:\n"
    "                      type: string\n"
    "                - type: object\n                  properties:\n                    token:\n"
    "                      type: string\n"
)
GRANT_SCHEMAS = (
    "  schemas:\n    Grant:\n      oneOf:\n"
    "        - type: object\n          properties:\n            code:\n              type: string\n"
    "        - type: object\n          properties:\n            token:\n              type: string\n"
)
BINARY_ANSWER = "              schema:\n                type: string\n                format: binary\n"
PLAIN_TEXT = "              schema:\n                type: string\n"
JSON_ANSWER = "              schema:\n                type: object\n                properties:\n                  id:\n                    type: string\n"


def media(*alternatives: tuple[str, str]) -> str:
    return "".join(
        f"            {name}:{chr(10) + schema if schema else ' {}' + chr(10)}" for name, schema in alternatives
    )


def failing_call(content: str, status: str = "404") -> str:
    return (
        "  /depots:\n    get:\n      operationId: listDepots\n      responses:\n"
        '        "204":\n          description: done\n'
        f'        "{status}":\n          description: refused\n          content:\n            application/json:\n'
        f"              schema:\n{content}"
    )


REFUSAL_OBJECT = "                type: object\n                properties:\n                  reason:\n                    type: string\n"
REFUSAL_SCHEMAS = (
    "  schemas:\n    Refusal:\n      type: object\n      properties:\n        reason:\n          type: string\n"
)


def streamed_call(method_name: bool, condition: bool) -> str:
    named = "      x-fern-sdk-method-name: estimate\n" if method_name else ""
    streaming = (
        "      x-fern-streaming:\n        format: sse\n        stream-condition: $request.live\n"
        '        response:\n          $ref: "#/components/schemas/Quote"\n'
        '        response-stream:\n          $ref: "#/components/schemas/Quote"\n'
        if condition
        else ""
    )
    return (
        "  /quotes:\n    post:\n      operationId: requestQuote\n"
        + named
        + streaming
        + "      requestBody:\n        content:\n          application/json:\n            schema:\n"
        + "              type: object\n              properties:\n                live:\n                  type: boolean\n"
        + '      responses:\n        "200":\n          description: ok\n          content:\n'
        + '            application/json:\n              schema:\n                $ref: "#/components/schemas/Quote"\n'
    )


QUOTE_SCHEMAS = (
    "  schemas:\n    Quote:\n      type: object\n      properties:\n        cents:\n          type: integer\n"
)
CRAFT_SCHEMAS = "  schemas:\n" + EXAMPLED_CRAFT + "    Docked:\n      type: string\n      format: date\n"
INLINE_RIG = "            type: string\n            enum: [glider, balloon]\n"


def reference(target: str) -> str:
    return f'            $ref: "#/components/schemas/{target}"\n'


KIOSK_BODY = (
    "              type: object\n              properties:\n                label:\n                  type: string\n"
    "                serial:\n                  type: string\n{flag}"
)
KIOSK_SCHEMAS = (
    "  schemas:\n    Kiosk:\n      type: object\n      properties:\n        label:\n          type: string\n"
    "        serial:\n          type: string\n          readOnly: true\n"
)


# A kiln parameter at `location`, with a second operation so a header stays a
# per-call argument rather than a client-wide global.
def kiln_parameter(schema: str, location: str = "query", required: bool = False) -> str:
    return (
        "  /kilns:\n    get:\n      operationId: listKilns\n      parameters:\n        - name: shelf\n"
        f"          in: {location}\n"
        + ("          required: true\n" if required else "")
        + f"          schema:\n{schema}"
        '      responses:\n        "204":\n          description: done\n'
        '  /glazes:\n    get:\n      operationId: listGlazes\n      responses:\n        "204":\n          description: done\n'
    )


def kiln_union(keyword: str) -> str:
    return f"            {keyword}:\n              - type: string\n              - type: integer\n"


def kiln_array(items: str) -> str:
    return "            type: array\n            items:\n" + items


INLINE_FIRING_ITEMS = "              type: string\n              enum: [bisque, glaze]\n"
FIRING_ITEMS = '              $ref: "#/components/schemas/Firing"\n'
PLAIN_ITEMS = "              type: string\n"
FIRING_SCHEMAS = "  schemas:\n    Firing:\n      type: string\n      enum: [bisque, glaze]\n"


# A posted batch whose JSON body is `body`, beside `parameters` the operation
# declares itself, and `shared` ones its path item declares.
def batch_post(body: str, parameters: str = "", shared: str = "") -> str:
    return (
        "  /batches:\n"
        + shared
        + "    post:\n      operationId: createBatch\n"
        + parameters
        + "      requestBody:\n        required: true\n        content:\n          application/json:\n            schema:\n"
        + body
        + '      responses:\n        "204":\n          description: done\n'
    )


def batch_union(keyword: str) -> str:
    return (
        f"              {keyword}:\n"
        "                - type: object\n                  properties:\n                    cone:\n"
        "                      type: integer\n"
        "                - type: object\n                  properties:\n                    clay:\n"
        "                      type: string\n"
    )


BATCH_OBJECT = (
    "              type: object\n              properties:\n                cone:\n                  type: integer\n"
)
BATCH_QUERY = (
    "      parameters:\n        - name: dryRun\n          in: query\n          schema:\n            type: boolean\n"
)
SHARED_BATCH_QUERY = (
    "    parameters:\n      - name: dryRun\n        in: query\n        schema:\n          type: boolean\n"
)
BASIC_SCHEME = "  securitySchemes:\n    gate:\n      type: http\n      scheme: basic\n"


# One operation, so a header it declares rides every operation and is promoted.
def kiln_version(schema: str, location: str = "header") -> str:
    return (
        "  /kilns:\n    get:\n      operationId: listKilns\n      parameters:\n        - name: X-Kiln-Version\n"
        f"          in: {location}\n          schema:\n{schema}"
        '      responses:\n        "204":\n          description: done\n'
    )


DEFAULTED_VERSION = "            type: string\n            default: '2025-10'\n"


def job_update(properties: str) -> str:
    return (
        "  /jobs/{id}:\n    put:\n      operationId: updateJob\n      parameters:\n        - name: id\n"
        "          in: path\n          required: true\n          schema:\n            type: string\n"
        "      requestBody:\n        required: true\n        content:\n          application/json:\n"
        "            schema:\n              type: object\n              properties:\n"
        + properties
        + '      responses:\n        "204":\n          description: done\n'
    )


JOB_NAME = "                name:\n                  type: string\n"
JOB_ID = "                id:\n                  type: string\n"


def schema_control(key: str, role: str) -> str:
    """One committed document of a `combination-interaction-controls/` manifest entry."""
    path = REPO / "docs/openapi-surface/combination-interaction-controls" / key / role / "openapi.yml"
    return path.read_text(encoding="utf-8")


def berth_call(
    content: str, parameters: str = "", item_parameters: str = "", required: str = "        required: true\n"
) -> str:
    """`POST /berths/{berthId}` with `content` as its request body's media map.

    `parameters` are the Operation Object's own, `item_parameters` its path item's;
    without either, the placeholder is declared by neither.
    """
    return (
        "  /berths/{berthId}:\n"
        + item_parameters
        + "    post:\n      operationId: dockBerth\n"
        + parameters
        + "      requestBody:\n"
        + required
        + "        content:\n"
        + content
        + '      responses:\n        "204":\n          description: docked\n'
        + '  /harbors:\n    get:\n      operationId: listHarbors\n      responses:\n        "204":\n'
        + "          description: listed\n"
    )


def berth_media(name: str, schema: str) -> str:
    return f"          {name}:\n            schema:\n{schema}"


BERTH_ID = "      parameters:\n        - name: berthId\n          in: path\n          required: true\n          schema:\n            type: string\n"
BERTH_ITEM_ID = BERTH_ID.replace("\n      ", "\n    ").replace("      parameters:", "    parameters:", 1)
TIDE_QUERY = (
    "      parameters:\n        - name: tide\n          in: query\n          schema:\n            type: string\n"
)
PILOT_HEADER = (
    "      parameters:\n        - name: X-Pilot\n          in: header\n          schema:\n            type: string\n"
)
PILOT_ITEM_HEADER = PILOT_HEADER.replace("\n      ", "\n    ").replace("      parameters:", "    parameters:", 1)
MOORING_UNION = (
    "              oneOf:\n"
    "                - type: object\n                  properties:\n                    rope:\n                      type: string\n"
    "                - type: object\n                  properties:\n                    chain:\n                      type: string\n"
)
MOORING_OBJECT = (
    "              type: object\n              properties:\n                rope:\n                  type: string\n"
)
MOORING_REF = '              $ref: "#/components/schemas/Mooring"\n'
BYTES = "              type: string\n              format: binary\n"
MOORING_SCHEMAS = (
    "  schemas:\n    Mooring:\n      type: object\n      properties:\n        rope:\n          type: string\n"
    "    Fenders:\n      type: object\n      additionalProperties:\n        type: string\n"
    "    Tether:\n      oneOf:\n        - type: string\n        - type: integer\n"
)


def manifest_call(*statuses: tuple[str, str]) -> str:
    """`GET /manifests` answering each `(status, media map)`; an empty map declares no content."""
    answers = "".join(
        f'        "{status}":\n          description: answered\n'
        + (f"          content:\n{content}" if content else "")
        for status, content in statuses
    )
    return "  /manifests:\n    get:\n      operationId: getManifest\n      responses:\n" + answers


MANIFEST_JSON = "            application/json:\n" + JSON_ANSWER
MANIFEST_TEXT = "            text/plain:\n" + PLAIN_TEXT


class InteractionArm(NamedTuple):
    both: str
    controls: dict[str, str]


# The pointer placements' controls: `Ledger` declares `entry` and not `missing`, and
# `Shape` composes, so `Ledger/properties/missing` names nothing past a declared head,
# `Ledger/properties/entry` resolves, `Absent` names no component at all, and
# `Shape/oneOf/0` ends on a composition member.
LEDGER_SCHEMAS = (
    "  schemas:\n    Ledger:\n      type: object\n      properties:\n        entry:\n"
    "          type: object\n          properties:\n            id:\n              type: string\n"
    "    Shape:\n      oneOf:\n        - type: object\n          properties:\n            side:\n"
    "              type: number\n        - type: string\n"
)


def pointer(target: str, indent: int) -> str:
    return " " * indent + f'$ref: "#/components/schemas/{target}"\n'


def ledger_response(schema: str) -> str:
    return (
        "  /ledgers:\n    get:\n      operationId: getLedger\n      responses:\n"
        '        "200":\n          description: ok\n          content:\n            application/json:\n'
        "              schema:\n" + schema
    )


def ledger_request(schema: str) -> str:
    return (
        "  /ledgers:\n    post:\n      operationId: postLedger\n      requestBody:\n        required: true\n"
        "        content:\n          application/json:\n            schema:\n"
        + schema
        + '      responses:\n        "204":\n          description: done\n'
    )


def ledger_property(schema: str) -> str:
    """`Ledger`'s components with a `Journal` component whose `lines` property is `schema`."""
    return LEDGER_SCHEMAS + "    Journal:\n      type: object\n      properties:\n        lines:\n" + schema


JOURNAL_PATHS = ledger_response(pointer("Journal", 16))
MISSING_PROPERTY = "                type: object\n                properties:\n                  entry:\n" + pointer(
    "Ledger/properties/missing", 20
)


def array_of(target: str) -> str:
    return "          type: array\n          items:\n" + pointer(target, 12)


# Each exclusive interaction arm: the document with both features, and the controls that
# may each hold at most one of them. Where one feature entails the other, no valid
# document has the entailing feature alone, so the controls hold the entailed one.
INTERACTION_ARMS: dict[str, InteractionArm] = {
    # The selector reads `readOnly` on the inline body's own property, so it entails an inline
    # body; the writable body is the entailed feature alone, and the referenced body shows a
    # `readOnly` the inline arm never reads.
    "combo-inline-body-read-only-property": InteractionArm(
        operation_document(
            form_body("application/json", KIOSK_BODY.format(flag="                  readOnly: true\n")), ""
        ),
        {
            "inline body alone": operation_document(form_body("application/json", KIOSK_BODY.format(flag="")), ""),
            "referenced body with a readOnly property": operation_document(
                form_body("application/json", '              $ref: "#/components/schemas/Kiosk"\n'), KIOSK_SCHEMAS
            ),
        },
    ),
    # A pointer past a declared component's head that names nothing, at the success
    # response, the request body and an array's items: each placement's own arm reads it,
    # where an undeclared component, a pointer that resolves, the same pointer at another
    # placement, and (for an element) a pointer ending on a composition member do not.
    "combo-response-unresolved-nested-pointer": InteractionArm(
        operation_document(ledger_response(pointer("Ledger/properties/missing", 16)), LEDGER_SCHEMAS),
        {
            "undeclared component": operation_document(ledger_response(pointer("Absent", 16)), LEDGER_SCHEMAS),
            "resolved nested pointer": operation_document(
                ledger_response(pointer("Ledger/properties/entry", 16)), LEDGER_SCHEMAS
            ),
            "unresolved pointer at a property": operation_document(ledger_response(MISSING_PROPERTY), LEDGER_SCHEMAS),
        },
    ),
    "combo-request-unresolved-nested-pointer": InteractionArm(
        operation_document(ledger_request(pointer("Ledger/properties/missing", 14)), LEDGER_SCHEMAS),
        {
            "undeclared component": operation_document(ledger_request(pointer("Absent", 14)), LEDGER_SCHEMAS),
            "unknown body": operation_document(ledger_request("              {}\n"), LEDGER_SCHEMAS),
            "unresolved pointer at a response": operation_document(
                ledger_response(pointer("Ledger/properties/missing", 16)), LEDGER_SCHEMAS
            ),
        },
    ),
    "combo-array-unresolved-nested-pointer": InteractionArm(
        operation_document(JOURNAL_PATHS, ledger_property(array_of("Ledger/properties/missing"))),
        {
            "composition-member pointer": operation_document(JOURNAL_PATHS, ledger_property(array_of("Shape/oneOf/0"))),
            "undeclared component": operation_document(JOURNAL_PATHS, ledger_property(array_of("Absent"))),
            "unresolved pointer at a property": operation_document(
                JOURNAL_PATHS, ledger_property(pointer("Ledger/properties/missing", 10))
            ),
        },
    ),
    "combo-header-param-ref-string-enum": InteractionArm(
        operation_document(craft_header("Rig"), CRAFT_SCHEMAS),
        {
            "header alone": operation_document(craft_header("Tag"), CRAFT_SCHEMAS),
            "referenced enum alone": operation_document(craft_query("Rig"), CRAFT_SCHEMAS),
            "inline header enum": operation_document(
                craft_header("Rig").replace('            $ref: "#/components/schemas/Rig"\n', INLINE_RIG),
                CRAFT_SCHEMAS,
            ),
        },
    ),
    "combo-path-param-ref-string-enum": InteractionArm(
        operation_document(craft_path_schema(reference("Rig")), CRAFT_SCHEMAS),
        {
            "path alone": operation_document(craft_path_schema(reference("Tag")), CRAFT_SCHEMAS),
            "referenced enum alone": operation_document(craft_query("Rig"), CRAFT_SCHEMAS),
            "inline path enum": operation_document(craft_path_schema(INLINE_RIG), CRAFT_SCHEMAS),
        },
    ),
    "combo-query-param-ref-date-time": InteractionArm(
        operation_document(craft_query("Landed"), CRAFT_SCHEMAS),
        {
            "query alone": operation_document(craft_query("Tag"), CRAFT_SCHEMAS),
            "referenced date-time alone": operation_document(craft_header("Landed"), CRAFT_SCHEMAS),
            "referenced date": operation_document(craft_query("Docked"), CRAFT_SCHEMAS),
        },
    ),
    "combo-query-param-ref-object": InteractionArm(
        operation_document(survey_query(reference("Survey")), SURVEY_SCHEMAS),
        {
            "query alone": operation_document(survey_query(reference("Label")), SURVEY_SCHEMAS),
            "referenced object alone": operation_document(survey_query(reference("Survey"), "header"), SURVEY_SCHEMAS),
            "inline object": operation_document(
                survey_query(
                    "            type: object\n            properties:\n              area:\n                type: string\n"
                ),
                SURVEY_SCHEMAS,
            ),
        },
    ),
    "combo-form-urlencoded-union-body": InteractionArm(
        operation_document(
            form_body("application/x-www-form-urlencoded", GRANT_UNION.format(keyword="oneOf")), GRANT_SCHEMAS
        ),
        {
            "form alone": operation_document(
                form_body(
                    "application/x-www-form-urlencoded",
                    "              type: object\n              properties:\n                code:\n                  type: string\n",
                ),
                GRANT_SCHEMAS,
            ),
            "union alone": operation_document(
                form_body("application/json", GRANT_UNION.format(keyword="oneOf")), GRANT_SCHEMAS
            ),
            "referenced union": operation_document(
                form_body("application/x-www-form-urlencoded", '              $ref: "#/components/schemas/Grant"\n'),
                GRANT_SCHEMAS,
            ),
            "anyOf": operation_document(
                form_body("application/x-www-form-urlencoded", GRANT_UNION.format(keyword="anyOf")), GRANT_SCHEMAS
            ),
        },
    ),
    "combo-success-json-beside-download": InteractionArm(
        operation_document(responses(media(("image/png", ""), ("application/json", JSON_ANSWER)))),
        {
            "download alone": operation_document(responses(media(("image/png", "")))),
            "json alone": operation_document(responses(media(("application/json", JSON_ANSWER)))),
        },
    ),
    "combo-success-text-beside-download": InteractionArm(
        operation_document(responses(media(("text/plain", PLAIN_TEXT), ("image/png", "")))),
        {
            "download alone": operation_document(responses(media(("image/png", "")))),
            "text alone": operation_document(responses(media(("text/plain", PLAIN_TEXT)))),
        },
    ),
    "combo-success-json-beside-binary-schema": InteractionArm(
        operation_document(responses(media(("application/json", JSON_ANSWER), ("application/zip", BINARY_ANSWER)))),
        {
            "binary schema alone": operation_document(responses(media(("application/zip", BINARY_ANSWER)))),
            "json alone": operation_document(responses(media(("application/json", JSON_ANSWER)))),
        },
    ),
    # `operation.context:error-object` entails `operation.responses`: the entailed
    # feature alone is an operation answering no inline error object.
    "combo-error-object": InteractionArm(
        operation_document(failing_call(REFUSAL_OBJECT), REFUSAL_SCHEMAS),
        {
            "responses alone": operation_document(gated_call()),
            "referenced error": operation_document(
                failing_call('                $ref: "#/components/schemas/Refusal"\n'), REFUSAL_SCHEMAS
            ),
            "inline allOf naming no properties": operation_document(
                failing_call('                allOf:\n                  - $ref: "#/components/schemas/Refusal"\n'),
                REFUSAL_SCHEMAS,
            ),
        },
    ),
    "combo-document-security-security-empty": InteractionArm(
        operation_document(gated_call(NO_GATE), BEARER_SCHEME, ROOT_GATE),
        {
            "document requirement alone": operation_document(gated_call(), BEARER_SCHEME, ROOT_GATE),
            "empty list alone": operation_document(gated_call(NO_GATE), BEARER_SCHEME),
        },
    ),
    "combo-document-operation-security": InteractionArm(
        operation_document(gated_call(OWN_GATE), BEARER_SCHEME, ROOT_GATE),
        {
            "document requirement alone": operation_document(gated_call(), BEARER_SCHEME, ROOT_GATE),
            "operation requirement alone": operation_document(gated_call(OWN_GATE), BEARER_SCHEME),
        },
    ),
    "combo-echo-body-effective-oauth2": InteractionArm(
        operation_document(echo_call(OWN_GATE), WAYBILL_SCHEMAS + OAUTH_SCHEME),
        {
            "echo alone": operation_document(echo_call(), WAYBILL_SCHEMAS),
            "oauth2 alone": operation_document(echo_call(OWN_GATE, "Receipt"), WAYBILL_SCHEMAS + OAUTH_SCHEME),
        },
    ),
    "combo-echo-body-effective-non-oauth-required": InteractionArm(
        operation_document(echo_call(OWN_GATE), WAYBILL_SCHEMAS + KEY_SCHEME),
        {
            "echo alone": operation_document(echo_call(), WAYBILL_SCHEMAS),
            "required key alone": operation_document(echo_call(OWN_GATE, "Receipt"), WAYBILL_SCHEMAS + KEY_SCHEME),
        },
    ),
    "combo-echo-body-effective-anonymous": InteractionArm(
        operation_document(echo_call(), WAYBILL_SCHEMAS),
        {
            "echo under a required key": operation_document(echo_call(OWN_GATE), WAYBILL_SCHEMAS + KEY_SCHEME),
            "anonymous alone": operation_document(echo_call("", "Receipt"), WAYBILL_SCHEMAS),
        },
    ),
    "combo-streaming-method-name": InteractionArm(
        operation_document(streamed_call(True, True), QUOTE_SCHEMAS),
        {
            "method name alone": operation_document(streamed_call(True, False), QUOTE_SCHEMAS),
            "stream condition alone": operation_document(streamed_call(False, True), QUOTE_SCHEMAS),
        },
    ),
    "combo-query-param-anyof": InteractionArm(
        operation_document(kiln_parameter(kiln_union("anyOf"))),
        {
            "query alone": operation_document(kiln_parameter("            type: string\n")),
            "anyOf alone": operation_document(kiln_parameter(kiln_union("anyOf"), "header", True)),
            "query oneOf": operation_document(kiln_parameter(kiln_union("oneOf"))),
        },
    ),
    "combo-query-param-oneof": InteractionArm(
        operation_document(kiln_parameter(kiln_union("oneOf"))),
        {
            "query alone": operation_document(kiln_parameter("            type: string\n")),
            "oneOf alone": operation_document(kiln_parameter(kiln_union("oneOf"), "header", True)),
            "query anyOf": operation_document(kiln_parameter(kiln_union("anyOf"))),
        },
    ),
    "combo-query-param-array-inline-enum-items": InteractionArm(
        operation_document(kiln_parameter(kiln_array(INLINE_FIRING_ITEMS))),
        {
            "query array alone": operation_document(kiln_parameter(kiln_array(PLAIN_ITEMS))),
            "inline enum items alone": operation_document(
                kiln_parameter(kiln_array(INLINE_FIRING_ITEMS), "header", True)
            ),
            "referenced enum items": operation_document(kiln_parameter(kiln_array(FIRING_ITEMS)), FIRING_SCHEMAS),
        },
    ),
    "combo-query-param-array-ref-enum-items": InteractionArm(
        operation_document(kiln_parameter(kiln_array(FIRING_ITEMS)), FIRING_SCHEMAS),
        {
            "query array alone": operation_document(kiln_parameter(kiln_array(PLAIN_ITEMS)), FIRING_SCHEMAS),
            "referenced enum items alone": operation_document(
                kiln_parameter(kiln_array(FIRING_ITEMS), "header", True), FIRING_SCHEMAS
            ),
            "inline enum items": operation_document(kiln_parameter(kiln_array(INLINE_FIRING_ITEMS))),
        },
    ),
    # The required key's selector holds every feature of the referenced one and
    # requiredness besides, so each control drops one of them.
    "combo-required-query-array-enum-items": InteractionArm(
        operation_document(kiln_parameter(kiln_array(FIRING_ITEMS), required=True), FIRING_SCHEMAS),
        {
            "optional": operation_document(kiln_parameter(kiln_array(FIRING_ITEMS)), FIRING_SCHEMAS),
            "plain items": operation_document(kiln_parameter(kiln_array(PLAIN_ITEMS), required=True), FIRING_SCHEMAS),
            "header": operation_document(kiln_parameter(kiln_array(FIRING_ITEMS), "header", True), FIRING_SCHEMAS),
        },
    ),
    # The query object's arm places it by its requiredness; an optional object and
    # a required one both run it.
    "combo-query-param-inline-object": InteractionArm(
        operation_document(
            kiln_parameter(
                "            type: object\n            properties:\n              cone:\n                type: integer\n"
            )
        ),
        {
            "query alone": operation_document(kiln_parameter("            type: string\n")),
            "inline object alone": operation_document(
                kiln_parameter(
                    "            type: object\n            properties:\n              cone:\n                type: integer\n",
                    "cookie",
                )
            ),
        },
    ),
    "combo-params-beside-inline-anyof-body": InteractionArm(
        operation_document(batch_post(batch_union("anyOf"), BATCH_QUERY)),
        {
            "parameters alone": operation_document(batch_post(BATCH_OBJECT, BATCH_QUERY)),
            "inline anyOf body alone": operation_document(batch_post(batch_union("anyOf"))),
            "path-item parameters beside it": operation_document(
                batch_post(batch_union("anyOf"), shared=SHARED_BATCH_QUERY)
            ),
            "parameters beside an inline oneOf": operation_document(batch_post(batch_union("oneOf"), BATCH_QUERY)),
        },
    ),
    "combo-params-beside-inline-oneof-body": InteractionArm(
        operation_document(batch_post(batch_union("oneOf"), BATCH_QUERY)),
        {
            "parameters alone": operation_document(batch_post(BATCH_OBJECT, BATCH_QUERY)),
            "inline oneOf body alone": operation_document(batch_post(batch_union("oneOf"))),
            "path-item parameters beside it": operation_document(
                batch_post(batch_union("oneOf"), shared=SHARED_BATCH_QUERY)
            ),
            "parameters beside an inline anyOf": operation_document(batch_post(batch_union("anyOf"), BATCH_QUERY)),
        },
    ),
    "combo-basic-auth-document-requirement": InteractionArm(
        operation_document(gated_call(), BASIC_SCHEME, ROOT_GATE),
        {
            "basic scheme alone": operation_document(gated_call(), BASIC_SCHEME),
            "document requirement alone": operation_document(gated_call(), BEARER_SCHEME, ROOT_GATE),
        },
    ),
    "combo-basic-auth-operation-requirement": InteractionArm(
        operation_document(gated_call(OWN_GATE), BASIC_SCHEME),
        {
            "basic scheme alone": operation_document(gated_call(), BASIC_SCHEME),
            "operation requirement alone": operation_document(gated_call(OWN_GATE), BEARER_SCHEME),
        },
    ),
    "combo-header-string-default": InteractionArm(
        operation_document(kiln_version(DEFAULTED_VERSION)),
        {
            "header alone": operation_document(kiln_version("            type: string\n")),
            "default alone": operation_document(kiln_version(DEFAULTED_VERSION, "query")),
        },
    ),
    # The property named as a path parameter entails the request body, so the body
    # alone is the only single-feature document there is.
    "combo-body-property-named-as-path-param": InteractionArm(
        operation_document(job_update(JOB_ID + JOB_NAME)),
        {"request body alone": operation_document(job_update(JOB_NAME))},
    ),
    # The schema's own example reaches a field its inline `allOf` member declares; every
    # document keeps the model's own `note`, so only the two features vary. The documents
    # are the manifest's, so this arm and the schema-control test drive the same inputs.
    "combo-allof-schema-example": InteractionArm(
        schema_control("combo-allof-schema-example", "both"),
        {
            "allOf alone": schema_control("combo-allof-schema-example", "first"),
            "example alone": schema_control("combo-allof-schema-example", "second"),
        },
    ),
    # The Operation Object's own parameters beside the urlencoded union are what the arm
    # reads; a path item's parameters, or an undeclared placeholder, wrap the request too.
    "combo-form-urlencoded-body-with-params": InteractionArm(
        operation_document(berth_call(berth_media("application/x-www-form-urlencoded", MOORING_UNION), BERTH_ID)),
        {
            "form alone": operation_document(
                berth_call(berth_media("application/x-www-form-urlencoded", MOORING_UNION))
            ),
            "parameters alone": operation_document(
                berth_call(berth_media("application/json", MOORING_UNION), BERTH_ID)
            ),
            "path item's parameters": operation_document(
                berth_call(
                    berth_media("application/x-www-form-urlencoded", MOORING_UNION), item_parameters=BERTH_ITEM_ID
                )
            ),
        },
    ),
    "combo-multipart-body-with-params": InteractionArm(
        operation_document(berth_call(berth_media("multipart/form-data", MOORING_OBJECT), TIDE_QUERY)),
        {
            "multipart alone": operation_document(berth_call(berth_media("multipart/form-data", MOORING_OBJECT))),
            "parameters alone": operation_document(
                berth_call(berth_media("application/json", MOORING_OBJECT), TIDE_QUERY)
            ),
            "path item's parameters": operation_document(
                berth_call(berth_media("multipart/form-data", MOORING_OBJECT), item_parameters=BERTH_ITEM_ID)
            ),
        },
    ),
    # `required` left out is the selector's optional body; a declared `false` is not.
    "combo-optional-ref-map-body": InteractionArm(
        operation_document(
            berth_call(berth_media("application/json", MOORING_REF.replace("Mooring", "Fenders")), required=""),
            MOORING_SCHEMAS,
        ),
        {
            "required map": operation_document(
                berth_call(berth_media("application/json", MOORING_REF.replace("Mooring", "Fenders"))), MOORING_SCHEMAS
            ),
            "declared optional map": operation_document(
                berth_call(
                    berth_media("application/json", MOORING_REF.replace("Mooring", "Fenders")),
                    required="        required: false\n",
                ),
                MOORING_SCHEMAS,
            ),
            "optional object": operation_document(
                berth_call(berth_media("application/json", MOORING_REF), required=""), MOORING_SCHEMAS
            ),
        },
    ),
    "combo-optional-ref-union-body": InteractionArm(
        operation_document(
            berth_call(berth_media("application/json", MOORING_REF.replace("Mooring", "Tether")), required=""),
            MOORING_SCHEMAS,
        ),
        {
            "required union": operation_document(
                berth_call(berth_media("application/json", MOORING_REF.replace("Mooring", "Tether"))), MOORING_SCHEMAS
            ),
            "declared optional union": operation_document(
                berth_call(
                    berth_media("application/json", MOORING_REF.replace("Mooring", "Tether")),
                    required="        required: false\n",
                ),
                MOORING_SCHEMAS,
            ),
            "optional object": operation_document(
                berth_call(berth_media("application/json", MOORING_REF), required=""), MOORING_SCHEMAS
            ),
        },
    ),
    # A `204` repeating the typed `200`'s media is bodyless all the same, but mixes none; a
    # `203` is no status Fern types a method from, so beside an empty `200` no content is selected.
    "combo-success-statuses-mixed-media": InteractionArm(
        operation_document(manifest_call(("200", MANIFEST_JSON), ("204", ""))),
        {
            "success content alone": operation_document(manifest_call(("200", MANIFEST_JSON))),
            "mixed media alone": operation_document(manifest_call(("200", ""), ("203", MANIFEST_TEXT))),
            "204 repeating the media": operation_document(
                manifest_call(("200", MANIFEST_JSON), ("204", MANIFEST_JSON))
            ),
        },
    ),
    # `operation.context:error-multiple-media` entails `operation.responses`: the entailed
    # feature alone is an operation whose errors each declare one media type.
    "combo-error-multiple-media": InteractionArm(
        operation_document(manifest_call(("200", MANIFEST_JSON), ("404", MANIFEST_TEXT + MANIFEST_JSON))),
        {
            "responses alone": operation_document(manifest_call(("200", MANIFEST_JSON), ("404", MANIFEST_JSON))),
            "several success media": operation_document(
                manifest_call(("200", MANIFEST_TEXT + MANIFEST_JSON), ("404", MANIFEST_JSON))
            ),
        },
    ),
    "combo-form-urlencoded-beside-json-body": InteractionArm(
        operation_document(
            berth_call(
                berth_media("application/json", MOORING_REF)
                + berth_media("application/x-www-form-urlencoded", MOORING_REF)
            ),
            MOORING_SCHEMAS,
        ),
        {
            "json alone": operation_document(berth_call(berth_media("application/json", MOORING_REF)), MOORING_SCHEMAS),
            "urlencoded alone": operation_document(
                berth_call(berth_media("application/x-www-form-urlencoded", MOORING_REF)), MOORING_SCHEMAS
            ),
            "json beside multipart": operation_document(
                berth_call(
                    berth_media("application/json", MOORING_REF) + berth_media("multipart/form-data", MOORING_REF)
                ),
                MOORING_SCHEMAS,
            ),
        },
    ),
    "combo-multipart-beside-json-body": InteractionArm(
        operation_document(
            berth_call(berth_media("application/json", MOORING_REF) + berth_media("multipart/form-data", MOORING_REF)),
            MOORING_SCHEMAS,
        ),
        {
            "json alone": operation_document(berth_call(berth_media("application/json", MOORING_REF)), MOORING_SCHEMAS),
            "multipart alone": operation_document(
                berth_call(berth_media("multipart/form-data", MOORING_REF)), MOORING_SCHEMAS
            ),
            "json beside urlencoded": operation_document(
                berth_call(
                    berth_media("application/json", MOORING_REF)
                    + berth_media("application/x-www-form-urlencoded", MOORING_REF)
                ),
                MOORING_SCHEMAS,
            ),
        },
    ),
    # A header the path item declares is dropped the same way, but is not the selector's.
    "combo-octet-stream-body-header-param": InteractionArm(
        operation_document(berth_call(berth_media("application/octet-stream", BYTES), PILOT_HEADER)),
        {
            "bytes alone": operation_document(berth_call(berth_media("application/octet-stream", BYTES))),
            "header alone": operation_document(
                berth_call(berth_media("application/json", MOORING_OBJECT), PILOT_HEADER)
            ),
            "bytes beside a query parameter": operation_document(
                berth_call(berth_media("application/octet-stream", BYTES), TIDE_QUERY)
            ),
            "path item's header": operation_document(
                berth_call(berth_media("application/octet-stream", BYTES), item_parameters=PILOT_ITEM_HEADER)
            ),
        },
    ),
}


class CooccurrenceOutcomeTest(unittest.TestCase):
    """Each outcome-proven co-occurrence row, run through the instrumented crozier."""

    def generate(
        self,
        scratch: Path,
        document: str | Path,
        reach: ReachMeasurement,
        crozier: Path,
        mode: str = "python-enums",
    ) -> tuple[Path, dict, dict]:
        """(the generated package, every production region, the executed ones) for one document.

        `document` is the document's text, or the path of one already staged (whose
        relative references must keep resolving from where it sits).
        """
        if isinstance(document, Path):
            spec = document
        else:
            spec = scratch / "openapi.yml"
            spec.write_text(document, encoding="utf-8")
        raw = scratch / "profile"
        raw.mkdir()
        run = subprocess.run(
            [
                *(str(crozier), "generate", "python", "--spec", str(spec), "--output", str(scratch / "sdk")),
                *("--package-name", "fern", "--project-name", "default_package_name"),
                "--enum-type",
                mode,
            ],
            cwd=REPO,
            capture_output=True,
            text=True,
            env=dict(os.environ, LLVM_PROFILE_FILE=str(raw / "%p-%m.profraw")),
        )
        self.assertEqual(0, run.returncode, run.stderr)
        merged, export = raw / "merged.profdata", raw / "export.json"
        reach.run_llvm(
            [reach._llvm_tool("llvm-profdata"), "merge", "-sparse", *map(str, raw.glob("*.profraw")), "-o", str(merged)]
        )
        with export.open("w", encoding="utf-8") as sink:
            reach.run_llvm(
                [reach._llvm_tool("llvm-cov"), "export", "-format=text", f"-instr-profile={merged}", str(crozier)],
                stdout=sink,
            )
        universe, hit = reach._covered(export, REPO)
        return scratch / "sdk" / "src" / "fern", universe, hit

    def ran(self, reach: ReachMeasurement, spec: str, universe: dict, hit: dict) -> bool:
        """Whether the run executed any counter region of the site `spec` names."""
        site = reach.resolve_site(spec)
        regions = {tuple(r) for r in universe.get(site.file, []) if site.holds(tuple(r))}
        self.assertTrue(regions, f"{spec} spans no counter region")
        return bool(regions & {tuple(r) for r in hit.get(site.file, [])})

    def test_each_interaction_arm_runs_only_with_both_features(self) -> None:
        reach = golden_reach()
        handwritten = _module("handwritten_interaction_arms", "handwritten-fixtures.py")
        table = reach.read_sites_table()
        # Resolve every site before building, so a removed or pooled branch fails directly.
        arms = {key: table[key].sites for key in INTERACTION_ARMS}
        for sites in arms.values():
            self.assertEqual(1, len(sites))
            reach.resolve_site(sites[0])
        census = _module("census_interaction_arms", "openapi-surface-census.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        for key, arm in INTERACTION_ARMS.items():
            selector = table[key].selectors[0]
            conjunctions = {selector: census.compile_conjunction(selector)}
            for label, document, expected in (
                ("both", arm.both, True),
                *((label, control, False) for label, control in arm.controls.items()),
            ):
                with self.subTest(key=key, document=label), tempfile.TemporaryDirectory() as temporary:
                    scratch = Path(temporary)
                    _package, universe, hit = self.generate(scratch, document, reach, crozier)
                    counts = census.census_document(census.load_document(scratch / "openapi.yml"), conjunctions)
                    self.assertEqual(expected, counts.get(selector, 0) > 0, "the census disagrees with this document")
                    self.assertEqual(expected, self.ran(reach, arms[key][0], universe, hit))

    def test_each_interaction_arm_runs_on_the_real_specification_its_audit_names(self) -> None:
        reach = golden_reach()
        handwritten = _module("handwritten_interaction_witnesses", "handwritten-fixtures.py")
        audit, failures = reach.read_cooccurrence()
        self.assertEqual([], failures)
        table = reach.read_sites_table()
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        for key in INTERACTION_ARMS:
            self.assertEqual("interaction", audit[key].proof_class, key)
            with self.subTest(key=key, witness=audit[key].witness), tempfile.TemporaryDirectory() as temporary:
                # Staged as the corpus gates stage it: a witness naming another
                # document by absolute URL (`helios-verifiable-api`) resolves it
                # from the committed copy, so no upstream outage can fail this.
                staged = subprocess.run(
                    [
                        *(sys.executable, str(REPO / "tools/corpus/corpus_sources.py"), "prepare"),
                        *("--fixture", audit[key].witness, "--output", str(Path(temporary) / "source")),
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(0, staged.returncode, staged.stderr)
                document = Path(staged.stdout.strip())
                _package, universe, hit = self.generate(Path(temporary), document, reach, crozier)
                self.assertTrue(self.ran(reach, table[key].sites[0], universe, hit))

    def test_referenced_query_string_enum_has_an_exclusive_region(self) -> None:
        reach = _module("golden_reach_query_enum", "golden-reach.py")
        handwritten = _module("handwritten_query_enum", "handwritten-fixtures.py")
        sites = reach.read_sites_table()["combo-query-param-ref-string-enum"].sites
        self.assertEqual(1, len(sites))
        branch = sites[0]
        # Resolve before building, so a removed or pooled branch fails directly.
        reach.resolve_site(branch)
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        cases = (
            ("both", craft_query("Rig"), True),
            ("query alone", craft_query("Tag"), False),
            ("referenced enum alone", craft_header("Rig"), False),
            (
                "inline query enum",
                craft_query("Rig").replace(
                    '            $ref: "#/components/schemas/Rig"\n',
                    "            type: string\n            enum: [glider, balloon]\n",
                ),
                False,
            ),
        )
        for mode in ("python-enums", "literals"):
            for label, paths, expected in cases:
                with self.subTest(document=label, mode=mode), tempfile.TemporaryDirectory() as temporary:
                    _package, universe, hit = self.generate(
                        Path(temporary),
                        operation_document(paths, "  schemas:\n" + EXAMPLED_CRAFT),
                        reach,
                        crozier,
                        mode,
                    )
                    self.assertEqual(expected, self.ran(reach, branch, universe, hit))

    def test_registered_query_enum_witness_executes_its_interaction_region(self) -> None:
        reach = golden_reach()
        handwritten = _module("handwritten_query_enum_witness", "handwritten-fixtures.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        source = REPO / "tests/fixtures/corpus-sources/adyen-capital/openapi.json"
        with tempfile.TemporaryDirectory() as temporary:
            _package, universe, hit = self.generate(Path(temporary), source.read_text(encoding="utf-8"), reach, crozier)
        self.assertTrue(
            self.ran(
                reach,
                reach.read_sites_table()["combo-query-param-ref-string-enum"].sites[0],
                universe,
                hit,
            )
        )

    def test_open_control_union_reports_replay_against_the_real_generator(self) -> None:
        reach = golden_reach()
        handwritten = _module("handwritten_open_unions", "handwritten-fixtures.py")
        controls = REPO / "docs/openapi-surface/witness-search-operation-combinations/controls"
        reports = [
            (path, RegionUnionReport.read(path, reach.HANDLER_SPEC))
            for path in sorted(controls.glob("*/region-union.json"))
        ]
        self.assertEqual(3, len(reports), "each completed failed-union experiment is replayed")
        audit, failures = reach.read_cooccurrence()
        self.assertEqual([], failures)
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        for path, expected in reports:
            with self.subTest(key=expected.key):
                # A union that fails is what an exclusive arm predicts, so a key since proven at
                # its own interaction branch keeps its experiment as evidence.
                self.assertIn(audit[expected.key].proof_class, {"open", "interaction"})
                self.assertEqual(set(expected.handlers), set(cooccurrence_handlers(expected.key)))
                sites = [reach.resolve_site(handler) for handler in expected.handlers]
                observed = {}
                for label in ("first", "second", "both"):
                    with tempfile.TemporaryDirectory() as temporary:
                        _package, _universe, hit = self.generate(
                            Path(temporary),
                            (path.parent / label / "openapi.yml").read_text(encoding="utf-8"),
                            reach,
                            crozier,
                        )
                    observed[label] = {
                        ReachedRegion(site.file, *region)
                        for site in sites
                        for region in hit.get(site.file, [])
                        if site.holds(tuple(region))
                    }
                union = observed["first"] | observed["second"]
                self.assertNotEqual(union, observed["both"], "a passing union requires reclassification")
                if os.environ.get("CROZIER_UPDATE_COMBINATION_CONTROLS") == "1":
                    expected = RegionUnionReport(
                        1,
                        expected.key,
                        expected.handlers,
                        ControlRegionCounts(len(observed["first"]), len(observed["second"]), len(observed["both"])),
                        tuple(sorted(observed["both"] - union)),
                        tuple(sorted(union - observed["both"])),
                    )
                    path.write_text(json.dumps(asdict(expected), indent=2) + "\n", encoding="utf-8")
                self.assertEqual(
                    expected.counts,
                    ControlRegionCounts(len(observed["first"]), len(observed["second"]), len(observed["both"])),
                )
                self.assertEqual(expected.both_only, tuple(sorted(observed["both"] - union)))
                self.assertEqual(expected.singles_only, tuple(sorted(union - observed["both"])))

    def test_each_outcome_proven_cooccurrence_reaches_its_outcome_only_with_both_features(self) -> None:
        reach = _module("golden_reach_outcomes", "golden-reach.py")
        handwritten = _module("handwritten_fixtures_outcomes", "handwritten-fixtures.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        audited, _failures = reach.read_cooccurrence()
        for outcome in OUTCOMES:
            self.assertIn(outcome.key, audited, "an outcome-proven row is not a co-occurrence row")
            self.assertIn(
                type(self).__name__, audited[outcome.key].why_no_branch, "its audit row cites no outcome proof"
            )
            for label, expected in (("both features", outcome.both), ("one feature", outcome.control)):
                with self.subTest(key=outcome.key, document=label), tempfile.TemporaryDirectory() as temporary:
                    package, universe, hit = self.generate(Path(temporary), expected.document, reach, crozier)
                    for spec in expected.ran:
                        self.assertTrue(self.ran(reach, spec, universe, hit), f"{spec} did not run")
                    for spec in expected.skipped:
                        self.assertFalse(self.ran(reach, spec, universe, hit), f"{spec} ran")
                    for name, text in expected.holds:
                        self.assertIn(text, (package / name).read_text(encoding="utf-8"), name)
                    for name, text in expected.lacks:
                        self.assertNotIn(text, (package / name).read_text(encoding="utf-8"), name)

    def test_schema_interaction_controls_reach_their_region_only_with_both_features(self) -> None:
        reach = golden_reach()
        census = _module("schema_interaction_census", "openapi-surface-census.py")
        handwritten = _module("schema_interaction_handwritten", "handwritten-fixtures.py")
        path = REPO / "docs/openapi-surface/combination-interaction-controls/controls.json"
        controls = schema_interaction_controls(path)
        self.assertEqual(len(controls), len({record.key for record in controls}))
        self.assertEqual(set(SCHEMA_CONTROL_FEATURES), {record.key for record in controls})
        sites = reach.read_sites_table()
        audited, failures = reach.read_cooccurrence()
        self.assertEqual([], failures)
        selected = (REPO / "docs/openapi-surface/combinations.md").read_text(encoding="utf-8").splitlines()
        owned = {
            line.split("|")[1].strip().strip("`") for line in selected if "| `prove-schema-combinations` |" in line
        }
        required = {key for key, row in audited.items() if key in owned and row.proof_class == "interaction"}
        self.assertLessEqual(required, {record.key for record in controls})
        elsewhere = {
            key
            for key, owner in OPERATION_OWNED_CONTROLS.items()
            if any(line.startswith(f"| `{key}` |") and f"| `{owner}` |" in line for line in selected)
        }
        self.assertEqual(set(OPERATION_OWNED_CONTROLS), elsewhere)
        self.assertLessEqual({record.key for record in controls}, owned | elsewhere)
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        for record in controls:
            self.assertIn(record.region, sites[record.key].sites)
            for role, relative in record.documents.items():
                with self.subTest(key=record.key, document=role), tempfile.TemporaryDirectory() as temporary:
                    document = REPO / relative
                    features = SCHEMA_CONTROL_FEATURES[record.key]
                    combination = sites[record.key].selectors[0]
                    declared = census.census_document(
                        census.load_document(document),
                        conjunctions={
                            selector: census.compile_conjunction(selector)
                            for selector in (combination, features.first, features.second)
                        },
                    )
                    self.assertEqual(int(role is DocumentRole.BOTH), declared.get(combination, 0))
                    # Scaffolding may use a feature elsewhere; the zero conjunction
                    # above holds the single-feature controls to the interaction context.
                    if role is not DocumentRole.SECOND:
                        self.assertGreater(declared.get(features.first, 0), 0, features.first)
                    if role is not DocumentRole.FIRST:
                        self.assertGreater(declared.get(features.second, 0), 0, features.second)
                    _package, universe, hit = self.generate(
                        Path(temporary), document.read_text(encoding="utf-8"), reach, crozier
                    )
                    self.assertEqual(role is DocumentRole.BOTH, self.ran(reach, record.region, universe, hit))

    def test_nullable_success_unions_reach_a_keyword_specific_region_only_with_both_features(self) -> None:
        reach = golden_reach()
        handwritten = _module("nullable_success_handwritten", "handwritten-fixtures.py")
        census = _module("nullable_success_census", "openapi-surface-census.py")
        sites = reach.read_sites_table()
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        for keyword, key, region, other in (
            ("oneOf", "combo-success-oneof-nullable", NULLABLE_SUCCESS_ONE_OF, NULLABLE_SUCCESS_ANY_OF),
            ("anyOf", "combo-success-anyof-nullable", NULLABLE_SUCCESS_ANY_OF, NULLABLE_SUCCESS_ONE_OF),
        ):
            self.assertEqual((region,), sites[key].sites)
            selector = sites[key].selectors[0]
            for label, document, expected in (
                ("both", signal_answer(signal_union(keyword, True)), True),
                ("union alone", signal_answer(signal_union(keyword, False)), False),
                (
                    "nullable scalar",
                    signal_answer("                type: integer\n                nullable: true\n"),
                    False,
                ),
                (
                    "type list with null",
                    signal_answer("                type: [integer, boolean, 'null']\n").replace(
                        "openapi: 3.0.3", "openapi: 3.1.0"
                    ),
                    False,
                ),
            ):
                with self.subTest(keyword=keyword, document=label), tempfile.TemporaryDirectory() as temporary:
                    scratch = Path(temporary)
                    package, universe, hit = self.generate(scratch, document, reach, crozier)
                    counts = census.census_document(
                        census.load_document(scratch / "openapi.yml"),
                        {selector: census.compile_conjunction(selector)},
                    )
                    self.assertEqual(expected, counts.get(selector, 0) > 0, "the census disagrees with this document")
                    self.assertEqual(expected, self.ran(reach, region, universe, hit))
                    self.assertFalse(self.ran(reach, other, universe, hit))
                    if expected:
                        self.assertIn(
                            "-> typing.Optional[GetSignalResponse]:",
                            (package / "client.py").read_text(encoding="utf-8"),
                        )

    def test_maps_beside_unions_reach_a_keyword_specific_region_only_with_both_features(self) -> None:
        reach = golden_reach()
        handwritten = _module("map_union_handwritten", "handwritten-fixtures.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        for keyword, region, other in (("oneOf", MAP_ONE_OF, MAP_ANY_OF), ("anyOf", MAP_ANY_OF, MAP_ONE_OF)):
            union = PICK.replace("anyOf", keyword)
            for label, document in (
                ("both", counts(VALUES + union)),
                ("map alone", counts(VALUES)),
                ("union alone", counts(union)),
            ):
                with self.subTest(keyword=keyword, document=label), tempfile.TemporaryDirectory() as temporary:
                    package, universe, hit = self.generate(Path(temporary), document, reach, crozier)
                    self.assertEqual(label == "both", self.ran(reach, region, universe, hit))
                    self.assertFalse(self.ran(reach, other, universe, hit))
                    if label == "both":
                        self.assertIn(
                            "counts: typing.Optional[typing.Dict[str, int]]",
                            (package / "types/tally.py").read_text(encoding="utf-8"),
                        )

    def test_synthesized_type_array_union_does_not_witness_a_written_anyof(self) -> None:
        document = {
            "openapi": "3.1.0",
            "info": {"title": "Reading archive", "version": "1.0.0"},
            "paths": {
                "/readings": {
                    "get": {
                        "operationId": "readReadings",
                        "responses": {
                            "200": {
                                "description": "Reading",
                                "content": {
                                    "application/json": {"schema": {"$ref": "#/components/schemas/ReadingValue"}}
                                },
                            }
                        },
                    }
                }
            },
            "components": {"schemas": {"ReadingValue": {"type": ["string", "integer"], "additionalProperties": True}}},
        }
        census = _module("synthesized_union_census", "openapi-surface-census.py")
        self.assertEqual(0, census.census_document(document).get("schema.anyOf", 0))
        reach = golden_reach()
        handwritten = _module("synthesized_union_handwritten", "handwritten-fixtures.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        with tempfile.TemporaryDirectory() as temporary:
            _package, universe, hit = self.generate(Path(temporary), json.dumps(document), reach, crozier)
            self.assertTrue(self.ran(reach, "src/ir.rs::prefer_map_to_union", universe, hit))
            self.assertFalse(self.ran(reach, MAP_ANY_OF, universe, hit))
            self.assertFalse(self.ran(reach, MAP_ONE_OF, universe, hit))


MAP_ONE_OF = r"src/ir.rs::prefer_map_to_union[if schema\.one_of\.is_some\(\)]"


class DocumentRole(StrEnum):
    FIRST = "first"
    SECOND = "second"
    BOTH = "both"


class SchemaInteractionControl(NamedTuple):
    key: str
    region: str
    documents: dict[DocumentRole, Path]


class ControlFeatures(NamedTuple):
    first: str
    second: str


SCHEMA_CONTROL_FEATURES = {
    "combo-array-unresolved-nested-pointer": ControlFeatures(
        "schema.type=array", "schema.$ref:unresolved-nested-local"
    ),
    "combo-allof-schema-example": ControlFeatures("schema.allOf", "schema.example"),
    "combo-allof-with-required": ControlFeatures("schema.allOf", "schema.required"),
    "combo-map-beside-anyof": ControlFeatures("schema.additionalProperties", "schema.anyOf"),
    "combo-map-beside-oneof": ControlFeatures("schema.additionalProperties", "schema.oneOf"),
    "combo-required-query-array-enum-items": ControlFeatures(
        "parameter.in=query&parameter.required&parameter.schema>schema.type:primary=array",
        "schema.items>schema.$ref~>schema.enum:string-valued",
    ),
    "combo-properties-beside-additional-properties": ControlFeatures(
        "schema.additionalProperties", "schema.properties:non-empty"
    ),
    "combo-property-anyof-composed-sibling": ControlFeatures(
        "schema.properties>schema.anyOf:several-non-null-members", "schema.anyOf>schema.oneOf"
    ),
    "combo-unrequired-tag-oneof-reference": ControlFeatures(
        "schema.oneOf>schema.$ref", "schema.properties>!schema.discriminator&schema.enum:string-valued"
    ),
    "combo-unrequired-tag-anyof-reference": ControlFeatures(
        "schema.anyOf>schema.$ref", "schema.properties>!schema.discriminator&schema.enum:string-valued"
    ),
    "combo-map-of-nullable-values": ControlFeatures("schema.additionalProperties", "schema.nullable"),
    "combo-property-ref-to-nullable-target": ControlFeatures("schema.properties>schema.$ref", "schema.nullable"),
    "combo-property-ref-to-read-only-target": ControlFeatures("schema.properties>schema.$ref", "schema.readOnly"),
    "combo-allof-nullable-member": ControlFeatures("schema.allOf", "schema.nullable"),
    "combo-header-array-accepted-placements": ControlFeatures("parameter.in=header", "schema.type=array"),
}

# An interaction control outside the schema combinations' ownership, beside the owner
# `combinations.md` gives it: its arm reads a parameter's placement, not a schema alone.
OPERATION_OWNED_CONTROLS = {"combo-header-array-accepted-placements": "prove-operation-combinations"}


class SourceCondition(NamedTuple):
    handler: str
    condition: str


class CounterCoordinates(NamedTuple):
    start_line: int
    start_column: int
    end_line: int
    end_column: int


class ScopedCounterRegion(NamedTuple):
    handler: str
    coordinates: CounterCoordinates


class OpenUnionEvidence(NamedTuple):
    key: str
    documents: dict[DocumentRole, Path]
    conditions: tuple[SourceCondition, ...]
    both_only: tuple[ScopedCounterRegion, ...]
    singles_only: tuple[ScopedCounterRegion, ...]


def proof_object(value: object, fields: set[str], context: str) -> dict[str, object]:
    if not isinstance(value, dict) or set(value) != fields:
        raise ValueError(f"{context}: expected exactly {sorted(fields)}")
    return {str(key): item for key, item in value.items()}


def proof_string(value: object, context: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{context}: expected a nonempty string")
    return value


def proof_array(value: object, context: str) -> list[object]:
    if not isinstance(value, list):
        raise ValueError(f"{context}: expected an array")
    return list(value)


def proof_documents(value: object) -> dict[DocumentRole, Path]:
    documents = proof_object(value, {role.value for role in DocumentRole}, "documents")
    result = {}
    for role in DocumentRole:
        text = proof_string(documents[role.value], f"documents.{role.value}")
        if (
            text.startswith("/")
            or "\\" in text
            or ":" in text
            or any(part in {"", ".", ".."} for part in text.split("/"))
        ):
            raise ValueError(f"documents.{role.value}: expected a repository-relative path")
        result[role] = Path(text)
    return result


def proof_records(path: Path) -> list[object]:
    manifest = proof_object(json.loads(path.read_text(encoding="utf-8")), {"schema_version", "combinations"}, str(path))
    if type(manifest["schema_version"]) is not int or manifest["schema_version"] != 1:
        raise ValueError(f"{path}: expected schema_version = 1")
    return proof_array(manifest["combinations"], f"{path}: combinations")


def schema_interaction_controls(path: Path) -> tuple[SchemaInteractionControl, ...]:
    records = []
    for value in proof_records(path):
        record = proof_object(value, {"key", "region", "documents"}, "interaction control")
        records.append(
            SchemaInteractionControl(
                proof_string(record["key"], "key"),
                proof_string(record["region"], "region"),
                proof_documents(record["documents"]),
            )
        )
    return tuple(records)


def proof_coordinate(value: object) -> int:
    if type(value) is not int or value < 1:
        raise ValueError("coordinates: expected positive LLVM coordinates")
    return value


def proof_regions(value: object) -> tuple[ScopedCounterRegion, ...]:
    regions = []
    for raw_region in proof_array(value, "regions"):
        pair = proof_array(raw_region, "region")
        if len(pair) != 2:
            raise ValueError("region: expected a handler and LLVM coordinates")
        coordinates = tuple(proof_coordinate(number) for number in proof_array(pair[1], "coordinates"))
        if len(coordinates) != 4:
            raise ValueError("coordinates: expected four positive LLVM coordinates")
        regions.append(ScopedCounterRegion(proof_string(pair[0], "handler"), CounterCoordinates(*coordinates)))
    return tuple(regions)


def open_union_evidence(path: Path) -> tuple[OpenUnionEvidence, ...]:
    records = []
    for value in proof_records(path):
        record = proof_object(value, {"key", "documents", "conditions", "both_only", "singles_only"}, "open union")
        conditions = []
        for value in proof_array(record["conditions"], "conditions"):
            condition = proof_object(value, {"handler", "condition"}, "source condition")
            conditions.append(
                SourceCondition(
                    proof_string(condition["handler"], "handler"), proof_string(condition["condition"], "condition")
                )
            )
        records.append(
            OpenUnionEvidence(
                proof_string(record["key"], "key"),
                proof_documents(record["documents"]),
                tuple(conditions),
                proof_regions(record["both_only"]),
                proof_regions(record["singles_only"]),
            )
        )
    return tuple(records)


def open_union_json(record: OpenUnionEvidence) -> dict[str, object]:
    return {
        "key": record.key,
        "documents": {role.value: document.as_posix() for role, document in record.documents.items()},
        "conditions": [{"handler": item.handler, "condition": item.condition} for item in record.conditions],
        "both_only": [[region.handler, list(region.coordinates)] for region in record.both_only],
        "singles_only": [[region.handler, list(region.coordinates)] for region in record.singles_only],
    }


class SchemaProofManifestReaderTest(unittest.TestCase):
    def test_controls_refuse_missing_or_extra_document_roles_then_recover(self) -> None:
        original = json.loads(
            (REPO / "docs/openapi-surface/combination-interaction-controls/controls.json").read_text(encoding="utf-8")
        )
        original["combinations"] = original["combinations"][:1]
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "controls.json"
            for invalid in ("missing role", "extra role", "empty region", "outside document"):
                payload = json.loads(json.dumps(original))
                control = payload["combinations"][0]
                match invalid:
                    case "missing role":
                        del control["documents"]["second"]
                    case "extra role":
                        control["documents"]["fourth"] = control["documents"]["first"]
                    case "empty region":
                        control["region"] = ""
                    case "outside document":
                        control["documents"]["both"] = "../outside.yml"
                with self.subTest(invalid=invalid):
                    path.write_text(json.dumps(payload), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        schema_interaction_controls(path)
            path.write_text(json.dumps(original), encoding="utf-8")
            records = schema_interaction_controls(path)
            self.assertEqual(1, len(records))
            self.assertEqual(set(DocumentRole), set(records[0].documents))
            self.assertEqual(original["combinations"][0]["key"], records[0].key)

    def test_open_union_coordinates_are_validated_before_measurement_then_recover(self) -> None:
        # The committed record holds no open union today, so the reader is driven over one
        # written here in the committed schema.
        original = {
            "schema_version": 1,
            "combinations": [
                {
                    "key": "combo-reader-boundary",
                    "documents": {role.value: f"controls/{role.value}/openapi.yml" for role in DocumentRole},
                    "conditions": [{"handler": "src/ir.rs::Builder::add_object", "condition": "if a {"}],
                    "both_only": [],
                    "singles_only": [["src/ir.rs::Builder::add_object", [2, 68, 2, 69]]],
                }
            ],
        }
        committed = REPO / "docs/openapi-surface/combination-open-unions/evidence.json"
        self.assertEqual(
            {record.key for record in open_union_evidence(committed)},
            {
                key
                for key, row in golden_reach().read_cooccurrence()[0].items()
                if f"combination-open-unions/evidence.json under {key}" in row.why_no_branch
            },
        )
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "evidence.json"
            payload = json.loads(json.dumps(original))
            payload["combinations"][0]["singles_only"] = [["src/ir.rs::Builder::add_object", [0, 1, 1, 1]]]
            path.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaises(ValueError):
                open_union_evidence(path)
            path.write_text(json.dumps(original), encoding="utf-8")
            records = open_union_evidence(path)
            self.assertEqual(len(original["combinations"]), len(records))
            self.assertTrue(records[0].singles_only)
            path.write_text(
                json.dumps({"schema_version": 1, "combinations": [open_union_json(record) for record in records]}),
                encoding="utf-8",
            )
            self.assertEqual(records, open_union_evidence(path))


class CooccurrenceOpenUnionTest(unittest.TestCase):
    def test_open_rows_keep_the_failed_union_law_and_its_exact_regions(self) -> None:
        reach = golden_reach()
        audit, failures = reach.read_cooccurrence()
        self.assertEqual([], failures)
        record_dir = REPO / "docs/openapi-surface/combination-open-unions"
        evidence_path = record_dir / "evidence.json"
        evidence = open_union_evidence(evidence_path)
        self.assertEqual(
            {record.key for record in evidence},
            {
                key
                for key, row in audit.items()
                if row.proof_class == "open"
                and f"docs/openapi-surface/combination-open-unions/evidence.json under {key}" in row.why_no_branch
            },
        )
        sites_table = reach.read_sites_table()
        census = _module("open_union_census", "openapi-surface-census.py")
        handwritten = _module("open_union_handwritten", "handwritten-fixtures.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        runner = CooccurrenceOutcomeTest()
        updated = []
        for record in evidence:
            key = record.key
            with self.subTest(key=key):
                handlers = reach.handler_specs(audit[key].handlers)
                self.assertEqual(set(handlers), {item.handler for item in record.conditions})
                for item in record.conditions:
                    site = reach.resolve_site(item.handler)
                    body = "\n".join(
                        (REPO / site.file).read_text(encoding="utf-8").splitlines()[site.start - 1 : site.end]
                    )
                    self.assertIn(item.condition, body, item.handler)
                sites = [(handler, reach.resolve_site(handler)) for handler in handlers]
                executed: dict[DocumentRole, set[ScopedCounterRegion]] = {}
                for role, relative in record.documents.items():
                    document = REPO / relative
                    declared = census.census_document(census.load_document(document))
                    self.assertEqual(int(role is DocumentRole.BOTH), declared.get(sites_table[key].selectors[0], 0))
                    first_selector = "schema.allOf:annotated-ref" if "annotated-ref" in key else "schema.allOf"
                    self.assertEqual(role is not DocumentRole.SECOND, declared.get(first_selector, 0) > 0)
                    self.assertEqual(role is not DocumentRole.FIRST, declared.get("schema.example", 0) > 0)
                    with tempfile.TemporaryDirectory() as temporary:
                        _package, _universe, hit = runner.generate(
                            Path(temporary), document.read_text(encoding="utf-8"), reach, crozier
                        )
                        executed[role] = {
                            ScopedCounterRegion(
                                handler,
                                CounterCoordinates(
                                    region[0] - site.start + 1,
                                    region[1],
                                    region[2] - site.start + 1,
                                    region[3],
                                ),
                            )
                            for handler, site in sites
                            for region in hit.get(site.file, [])
                            if site.holds(tuple(region))
                        }
                singles = executed[DocumentRole.FIRST] | executed[DocumentRole.SECOND]
                both = executed[DocumentRole.BOTH]
                self.assertNotEqual(singles, both, "the union now holds; re-audit this open row")
                measured = record._replace(
                    both_only=tuple(sorted(both - singles)), singles_only=tuple(sorted(singles - both))
                )
                if os.environ.get("CROZIER_UPDATE_OPEN_UNIONS") != "1":
                    self.assertEqual(record.both_only, measured.both_only, key)
                    self.assertEqual(record.singles_only, measured.singles_only, key)
                updated.append(measured)
        if os.environ.get("CROZIER_UPDATE_OPEN_UNIONS") == "1":
            evidence_path.write_text(
                json.dumps(
                    {"schema_version": 1, "combinations": [open_union_json(record) for record in updated]}, indent=2
                )
                + "\n",
                encoding="utf-8",
            )


# `crozier compare` runs its reference command under `sh -c`, which it refuses on
# Windows (exit 4, could_not_check), so the committed-tree comparison is POSIX-only;
# the reach-union half of the independence proof still runs there.
COMPARE_RUNS_REFERENCE_COMMANDS = os.name != "nt"
COMPARE_SKIP_REASON = "`crozier compare` does not run reference commands on Windows"


class IndependentCombinationTest(unittest.TestCase):
    def test_each_independent_combination_is_the_union_of_its_feature_only_runs(self) -> None:
        independence = _module("combination_independence", "combination-independence.py")
        reach = golden_reach()
        records, failures = independence.read_records(REPO)
        self.assertEqual([], failures)
        audit, failures = reach.read_cooccurrence()
        self.assertEqual([], failures)
        independent = {key: row for key, row in audit.items() if row.proof_class == "independent"}
        self.assertEqual(set(independent), set(records), "independent audit rows and three-document proofs must agree")
        if not records:
            return
        handwritten = _module("handwritten_independence", "handwritten-fixtures.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        driver = CooccurrenceOutcomeTest()
        for key, proof in records.items():
            handlers = reach.handler_specs(independent[key].handlers)
            self.assertEqual([], independence.source_failures(REPO, proof, handlers))
            for condition in proof.conditions:
                self.assertIn(f"`{condition.condition}`", independent[key].why_no_branch)
            sites = [reach.resolve_site(handler) for handler in handlers]
            for mode in proof.modes:
                hits = {}
                for label, document in proof.documents.items():
                    with self.subTest(key=key, mode=mode, document=label), tempfile.TemporaryDirectory() as temporary:
                        _package, _universe, hit = driver.generate(
                            Path(temporary),
                            (REPO / document.document).read_text(encoding="utf-8"),
                            reach,
                            crozier,
                            mode.replace("_", "-"),
                        )
                        hits[label] = {
                            ReachedRegion(site.file, *region)
                            for site in sites
                            for region in hit.get(site.file, [])
                            if site.holds(tuple(region))
                        }
                self.assertEqual(hits["first"] | hits["second"], hits["both"], f"{key} ({mode}) has an interaction")
                if not COMPARE_RUNS_REFERENCE_COMMANDS:
                    continue
                for label, document in proof.documents.items():
                    with self.subTest(key=key, mode=mode, tree=label), tempfile.TemporaryDirectory() as temporary:
                        compared = compare_with_tree(
                            Path(temporary), crozier, REPO / document.document, REPO / document.trees[mode], mode
                        )
                        self.assertEqual(0, compared.returncode, f"{key} {label} ({mode}): {compared.stderr[-2000:]}")

    @unittest.skipUnless(COMPARE_RUNS_REFERENCE_COMMANDS, COMPARE_SKIP_REASON)
    def test_a_document_bound_to_another_documents_tree_fails_the_tree_comparison(self) -> None:
        independence = _module("combination_independence_binding", "combination-independence.py")
        reach = golden_reach()
        records, failures = independence.read_records(REPO)
        self.assertEqual([], failures)
        proof = records["combo-annotated-ref-to-nullable-target"]
        handwritten = _module("handwritten_independence_binding", "handwritten-fixtures.py")
        crozier = self.enterContext(handwritten.instrumented_crozier(REPO, reach))
        first, second = proof.documents["first"], proof.documents["second"]
        for mode in proof.modes:
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as temporary:
                swapped = compare_with_tree(
                    Path(temporary) / "swapped", crozier, REPO / first.document, REPO / second.trees[mode], mode
                )
                self.assertEqual(3, swapped.returncode, swapped.stderr[-2000:])
                self.assertIn("1 mismatched", swapped.stderr)
                restored = compare_with_tree(
                    Path(temporary) / "restored", crozier, REPO / first.document, REPO / first.trees[mode], mode
                )
                self.assertEqual(0, restored.returncode, restored.stderr[-2000:])


def compare_with_tree(
    scratch: Path, crozier: Path, document: Path, tree: Path, mode: str
) -> subprocess.CompletedProcess[str]:
    """`crozier compare` of one document against a committed certified tree, in one enum mode.

    The real command generates the document and compares the whole output with the
    tree through the parity engine: exit 0 is a match, 3 a mismatch.
    """
    scratch.mkdir(parents=True, exist_ok=True)
    config = scratch / "crozier.yml"
    config.write_text(
        json.dumps(
            {
                "spec": str(document),
                "package-name": "fern",
                "project-name": "default_package_name",
                "reference": {"command": f'cp -R {shlex.quote(str(tree))}/. "$CROZIER_REFERENCE_OUTPUT"'},
                "generators": {"python": {"type": "python", "enum-type": mode.replace("_", "-")}},
            }
        ),
        encoding="utf-8",
    )
    return subprocess.run(
        [str(crozier), "compare", str(config)],
        cwd=scratch,
        capture_output=True,
        text=True,
        env=dict(os.environ, LLVM_PROFILE_FILE=str(scratch / "%p-%m.profraw")),
    )


NOT_PROVABLE_REASONS = ("entailment: co-occurrence only", "needs a new-spec search", "no feature-specific region:")


class AuditRow(NamedTuple):
    """What the consistency check reads of one audit row."""

    witness: str
    proof_class: str | None
    search_record: str | None
    reason: str


def audit_consistency_failures(
    audit: dict[str, AuditRow],
    handwritten: set[str],
    exhausted: Callable[[str, str], bool],
    obstructed: set[str],
) -> list[str]:
    """Every audit row whose class its own cells do not support.

    A row proven at an arm (`interaction`, `handwritten`) whose witness is a
    hand-written fixture needs a search reading `exhausted`: a fixture is no
    registered witness, and an `interaction` row cites no search at all. An
    `independent` row is proven by its three authored documents, whatever its
    witness cell names. An `open` row states why it is not provable here, in one
    of `NOT_PROVABLE_REASONS`, or has a recorded obstruction (`obstructed`).
    """
    failures = []
    for key, row in sorted(audit.items()):
        match row.proof_class:
            case "interaction" | "handwritten" if row.witness in handwritten:
                if row.search_record is None or not exhausted(key, row.search_record):
                    failures.append(
                        f"{key}: classed {row.proof_class}, but its only witness `{row.witness}` is a hand-written "
                        "fixture and its search does not read `exhausted`"
                    )
            case "open" if not row.reason.startswith(NOT_PROVABLE_REASONS) and key not in obstructed:
                failures.append(
                    f"{key}: an open row must open its reason with one of {list(NOT_PROVABLE_REASONS)} "
                    "or carry a recorded obstruction"
                )
    return failures


def search_reads_exhausted(key: str, record: str) -> bool:
    """Whether the bounded-search record's verdict table reads `exhausted` for `key`."""
    path = REPO / record
    return path.is_file() and bool(
        re.search(rf"^\| `{re.escape(key)}` \| `exhausted` \|", path.read_text(encoding="utf-8"), re.M)
    )


class CooccurrenceAuditConsistencyTest(unittest.TestCase):
    def committed(self) -> tuple[dict[str, AuditRow], set[str], set[str]]:
        rows, failures = golden_reach().read_cooccurrence()
        self.assertEqual([], failures)
        audit = {
            key: AuditRow(
                row.witness,
                None if row.proof_class is None else str(row.proof_class),
                row.search_record,
                row.why_no_branch.partition("; ")[2],
            )
            for key, row in rows.items()
        }
        handwritten = {path.name for path in (REPO / "docs/openapi-surface/handwritten").iterdir() if path.is_dir()}
        obstructed = {
            record.key
            for record in open_union_evidence(REPO / "docs/openapi-surface/combination-open-unions/evidence.json")
        } | {
            path.parent.name
            for path in (REPO / "docs/openapi-surface/witness-search-operation-combinations/controls").glob(
                "*/region-union.json"
            )
        }
        return audit, handwritten, obstructed

    def test_the_committed_audit_supports_every_class_it_declares(self) -> None:
        audit, handwritten, obstructed = self.committed()
        self.assertEqual([], audit_consistency_failures(audit, handwritten, search_reads_exhausted, obstructed))

    def test_a_proof_resting_on_a_fixture_under_an_unexhausted_search_is_refused(self) -> None:
        audit, handwritten, obstructed = self.committed()
        key = "combo-body-property-named-as-header-param"
        row = audit[key]
        self.assertIn(row.witness, handwritten, "the journey needs a row whose witness is a hand-written fixture")
        self.assertFalse(search_reads_exhausted(key, row.search_record or ""))
        for claimed in (
            row._replace(proof_class="handwritten"),
            row._replace(proof_class="interaction", search_record=None),
        ):
            with self.subTest(claimed=claimed.proof_class):
                proven = {**audit, key: claimed}
                failures = audit_consistency_failures(proven, handwritten, search_reads_exhausted, obstructed)
                self.assertEqual(1, len(failures), failures)
                self.assertIn(f"{key}: classed", failures[0])
                self.assertIn("does not read `exhausted`", failures[0])
        # The same hand-written proof stands once its search is exhausted.
        proven = {**audit, key: row._replace(proof_class="handwritten")}
        self.assertEqual([], audit_consistency_failures(proven, handwritten, lambda _key, _record: True, obstructed))

    def test_an_open_row_without_a_reason_or_a_recorded_obstruction_is_refused(self) -> None:
        audit, handwritten, obstructed = self.committed()
        key = "combo-errors-shared-ref"
        row = audit[key]
        self.assertEqual("open", row.proof_class)
        self.assertTrue(row.reason.startswith(NOT_PROVABLE_REASONS))
        self.assertNotIn(key, obstructed)
        vague = {**audit, key: row._replace(reason="The bounded search remains incomplete.")}
        failures = audit_consistency_failures(vague, handwritten, search_reads_exhausted, obstructed)
        self.assertEqual(1, len(failures), failures)
        self.assertIn(f"{key}: an open row must open its reason", failures[0])
        # A recorded obstruction settles the same vague cell, and so does each stated reason.
        self.assertEqual([], audit_consistency_failures(vague, handwritten, search_reads_exhausted, obstructed | {key}))
        for stated in NOT_PROVABLE_REASONS:
            with self.subTest(stated=stated):
                restated = {**audit, key: row._replace(reason=f"{stated} measured.")}
                self.assertEqual(
                    [], audit_consistency_failures(restated, handwritten, search_reads_exhausted, obstructed)
                )


if __name__ == "__main__":
    unittest.main()
