#!/usr/bin/env python3
"""Boundary tests for `just golden-reach` (run by `just test-fixtures-coverage`).

`tools/surface-census/golden-reach.py` turns the golden-only coverage tier into a per-row
reach cell. Its `measure` half needs an instrumented corpus run and the network,
so it stays outside `just check` exactly as `just fixtures-coverage` does. What
these cases drive instead is everything that decides what a cell *says*:

* the site resolver, over the real `src/` — a declared arm must bound the code
  the arm runs and nothing beside it, or a reached `else` reads as a reached
  `if`;
* the `report` subcommand as a subprocess, over a small repository laid out
  the way this one is (a region file, a site table, `crates/crozier-e2e/tests/e2e.rs`, a census and
  a measurement directory), so the ledger and the rewritten region cells are the
  CLI's own output rather than a function's return value;
* `tools/surface-census/golden-reach-search.py`'s offline readings — the predicate a
  `fixture=` row is searched with, the git blob a publisher-tree pin is checked
  against, and a result URL's quoting — over real bytes, and its `walk`, `screen`
  and `render` stages through `main` over real documents. Its `query` and
  `fetch-pins` stages run the real guarded acquirer against a loopback server,
  and its `fern-rescreen` stage runs against an executable `fern` on PATH.
  Its `probe` stage runs the instrumented build `measure` makes, so it stays
  outside `just check` as `measure` does; only its refusal of a stale build is
  driven here. The one case that runs the real `llvm-profdata` is
  `tools/surface-reach/tests/golden_reach_llvm_test.py`, beside the other suites
  that drive the coverage toolchain. What the stages commit is checked by `RankedBacklogTests`'
  reconciliation of every arm-search record.
"""

from __future__ import annotations

import argparse
import base64
import contextlib
import csv
import gzip
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import unittest
import urllib.parse
from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, ClassVar
from unittest import mock

# Every child these tests start has its output decoded as UTF-8, so a Python
# child writes UTF-8 too, whatever the platform locale (cp1252 on Windows).
os.environ["PYTHONUTF8"] = "1"

REPO = Path(__file__).resolve().parents[3]
SCRIPT = REPO / "tools" / "surface-census" / "golden-reach.py"

_spec = importlib.util.spec_from_file_location("golden_reach", SCRIPT)
assert _spec and _spec.loader
golden_reach = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(golden_reach)


_CACHE: list[tuple[tempfile.TemporaryDirectory[str], str | None]] = []


def setUpModule() -> None:
    """A Fern run these suites start through a stand-in `fern` holds the Fern
    generation lock under `XDG_CACHE_HOME`: this suite's own scratch, never the
    host's, so no case waits on a real Fern run on the same host."""
    cache = tempfile.TemporaryDirectory(prefix="fern-lock-cache-")
    _CACHE.append((cache, os.environ.get("XDG_CACHE_HOME")))
    os.environ["XDG_CACHE_HOME"] = cache.name


def tearDownModule() -> None:
    cache, previous = _CACHE.pop()
    if previous is None:
        os.environ.pop("XDG_CACHE_HOME", None)
    else:
        os.environ["XDG_CACHE_HOME"] = previous
    cache.cleanup()


def recipe_body(name: str) -> str:
    """The command lines of one justfile recipe, so a rewiring fails here."""
    lines = (REPO / "justfile").read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if re.match(rf"^{re.escape(name)}( +[\w*\"=]+)*:", line):
            body = []
            for follower in lines[index + 1 :]:
                if not follower.startswith((" ", "\t")):
                    break
                body.append(follower.strip())
            return "\n".join(body)
    raise AssertionError(f"the justfile has no `{name}` recipe")


class SiteResolutionTests(unittest.TestCase):
    """Declared sites resolve against the real `src/`, at the grain of an arm."""

    def resolve(self, spec: str):
        return golden_reach.resolve_site(spec, REPO)

    def line_of(self, file: str, number: int) -> str:
        return (REPO / file).read_text(encoding="utf-8").splitlines()[number - 1]

    def test_a_function_site_spans_its_whole_item(self) -> None:
        site = self.resolve("src/openapi.rs::filter_ignored")
        self.assertIn("pub fn filter_ignored", self.line_of(site.file, site.start))
        self.assertEqual("}", self.line_of(site.file, site.end))
        self.assertTrue(site.holds((site.start, 1, site.start, 9)))

    def test_a_method_site_is_named_through_its_impl(self) -> None:
        operation = self.resolve("src/openapi.rs::Operation::ignored")
        schema = self.resolve("src/openapi.rs::Schema::ignored")
        self.assertNotEqual(operation.start, schema.start)
        for site in (operation, schema):
            self.assertIn("pub fn ignored", self.line_of(site.file, site.start))

    def test_an_arm_starts_at_its_brace_and_stops_before_the_next_arm(self) -> None:
        taken = self.resolve(r"src/openapi.rs::filter_by_audience[if labels\.is_empty\(\) \{]")
        other = self.resolve(r"src/openapi.rs::filter_by_audience[\} else \{]")
        # The `} else {` line closes one arm and opens the other: a region
        # starting at the `else` body belongs to the second arm only, and the
        # condition before the first arm's brace belongs to neither.
        else_body = (other.start, other.start_col, other.start, other.start_col + 1)
        self.assertTrue(other.holds(else_body))
        self.assertFalse(taken.holds(else_body))
        condition = (taken.start, taken.start_col - 5, taken.start, taken.start_col - 1)
        self.assertFalse(taken.holds(condition))
        self.assertEqual(taken.end, other.start)

    def test_a_multi_line_condition_opens_its_arm_on_a_later_line(self) -> None:
        site = self.resolve(r"src/ir.rs::InlineHoister::hoist_union_variant[^ {8}\{$]")
        self.assertEqual("{", self.line_of(site.file, site.start).strip())
        self.assertIn("return TypeRef::Named(name);", self.line_of(site.file, site.end - 1))

    def test_a_line_only_arm_holds_regions_from_its_match_onward(self) -> None:
        site = self.resolve(r"src/ir.rs::auth_model[=_ => Auth::None,]")
        self.assertEqual(site.start, site.end)
        self.assertTrue(site.holds((site.start, site.start_col, site.start, site.start_col + 5)))
        self.assertFalse(site.holds((site.start, 1, site.start, 2)))

    def test_a_regex_may_hold_a_comma(self) -> None:
        cell = (
            r"src/ir.rs::resolve_request_body[=\(RequestInputs::Own, true\) => format!],src/ir.rs::is_binary_response"
        )
        parts = golden_reach._split_sites(cell)
        self.assertEqual(2, len(parts))
        self.assertTrue(parts[0].endswith("format!]"))
        self.resolve(parts[0])

    def test_an_unqualified_method_or_a_missing_site_is_refused_with_its_name(self) -> None:
        for spec, message in (
            # `ignored` is a method of two types; a bare name means a free function.
            ("src/openapi.rs::ignored", "qualify a method as `Type::name`"),
            ("src/openapi.rs::no_such_function", "matches 0 functions"),
            ("src/nowhere.rs::load", "does not exist"),
            (r"src/openapi.rs::filter_ignored[no such text]", "matches 0 lines"),
            ("src/openapi.rs::filter_by_audience[keep = |op]", "write `\\x7c`"),
        ):
            with self.subTest(spec=spec), self.assertRaises(SystemExit) as refused:
                self.resolve(spec)
            self.assertIn(message, str(refused.exception))
            self.assertIn(spec, str(refused.exception))


DEMO_SOURCE = textwrap.dedent(
    """\
    pub fn handles(flag: bool) -> u8 {
        if flag {
            1
        } else {
            2
        }
    }

    pub fn unrelated() -> u8 {
        3
    }
    """
)

# Counter regions as llvm-cov reports them: [line_start, col_start, line_end, col_end].
UNIVERSE = [
    [1, 1, 1, 35],  # `handles` entry
    [2, 8, 2, 12],  # the condition
    [3, 9, 3, 10],  # the `if` arm
    [4, 12, 6, 6],  # the `else` arm
    [9, 1, 10, 6],  # `unrelated`
]

REGION_FILE = textwrap.dedent(
    """\
    # demo

    ## Entries

    | key | oas | spec location | category | evidence | crozier sites | why bytes could move | settlement |
    |---|---|---|---|---|---|---|---|
    | `flag-set` | both | Demo Object.flag | golden | census `demo.flag`: `demo-a` (1) |  |  |  |
    | `flag-orphan` | both | Demo Object.orphan | golden | census `demo.orphan`: `dropped-doc` (1) |  |  |  |
    | `flag-unread` | both | Demo Object.unread | golden | census `demo.unread`: `demo-b` (1) |  |  |  |
    | `flag-gap` | both | Demo Object.gap | gap | census `demo.gap`: 0 | none | nothing | `UNREACHABLE` nothing to settle |
    """
)

SITES = textwrap.dedent(
    """\
    key\tselectors\tsites\tnote
    flag-set\tdemo.flag\tsrc/demo.rs::handles[if flag \\{],src/demo.rs::handles[\\} else \\{]\t
    flag-orphan\tdemo.orphan\tsrc/demo.rs::unrelated\t
    flag-unread\tdemo.unread\tnone\tno arm of `src/demo.rs` reads it
    """
)

E2E = textwrap.dedent(
    """\
    const DEMO_A: Corpus = Corpus {
        api: "demo-a",
    };

    const DEMO_B: Corpus = Corpus {
        api: "demo-b",
    };

    #[test]
    fn demo_a_matches_fern_output() {
        assert_committed_corpus_matches(&DEMO_A);
    }

    #[test]
    fn demo_b_matches_fern_output() {
        assert_link_ok_corpus_matches(&DEMO_B);
    }
    """
)

CENSUS = {
    "sources": [
        {"fixture": "demo-a", "origin": "corpus", "path": None},
        {"fixture": "demo-b", "origin": "corpus", "path": None},
        {"fixture": "dropped-doc", "origin": "corpus", "path": None},
    ],
    "rows": [
        {"selector": "demo.flag", "fixture": "demo-a", "count": 1},
        {"selector": "demo.orphan", "fixture": "dropped-doc", "count": 1},
        {"selector": "demo.unread", "fixture": "demo-b", "count": 1},
    ],
    "absent_selectors": [],
}


class ReportTests(unittest.TestCase):
    """`golden-reach.py report` over a repository laid out like this one."""

    def setUp(self) -> None:
        self.scratch = tempfile.TemporaryDirectory(prefix="golden-reach-test-")
        root = Path(self.scratch.name)
        self.repo = root / "repo"
        self.measurement = root / "measurement"
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "src" / "demo.rs").write_text(DEMO_SOURCE, encoding="utf-8", newline="\n")
        regions = self.repo / "docs" / "openapi-surface"
        regions.mkdir(parents=True)
        (regions / "demo.md").write_text(REGION_FILE, encoding="utf-8", newline="\n")
        (regions / "golden-reach-sites.tsv").write_text(SITES, encoding="utf-8", newline="\n")
        (self.repo / "tests" / "fixtures").mkdir(parents=True)
        registry = self.repo / "crates" / "crozier-e2e" / "tests" / "e2e.rs"
        registry.parent.mkdir(parents=True)
        registry.write_text(E2E, encoding="utf-8", newline="\n")
        (self.measurement / "tests").mkdir(parents=True)
        (self.measurement / "universe.json").write_text(
            json.dumps({"src/demo.rs": UNIVERSE}), encoding="utf-8", newline="\n"
        )
        # `demo-a` takes the `if` arm and never the `else` one.
        (self.measurement / "tests" / "demo_a_matches_fern_output.json").write_text(
            json.dumps({"src/demo.rs": UNIVERSE[:3]}), encoding="utf-8", newline="\n"
        )
        (self.measurement / "tests" / "demo_b_matches_fern_output.json").write_text(
            json.dumps({"src/demo.rs": [UNIVERSE[4]]}), encoding="utf-8", newline="\n"
        )
        (self.measurement / "provenance.json").write_text(
            json.dumps({"commit": "0123456789abcdef", "tests": 2}), encoding="utf-8", newline="\n"
        )
        (self.measurement / "census.json").write_text(json.dumps(CENSUS), encoding="utf-8", newline="\n")

    def tearDown(self) -> None:
        self.scratch.cleanup()

    def run_report(self, *extra: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--repo-root",
                str(self.repo),
                "--out",
                str(self.measurement),
                "report",
                *extra,
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def cells(self) -> dict[str, list[str]]:
        text = (self.repo / "docs" / "openapi-surface" / "demo.md").read_text(encoding="utf-8")
        return {cells[0].strip("`"): cells for cells in golden_reach.region_rows(text)}

    def test_report_refuses_step_provenance_from_another_measurement_and_recovers(self) -> None:
        rs = golden_reach.RS
        tree = rs.read_tree(self.repo)
        commit = "a" * 40
        functions = rs.universe_table(tree, {"src/demo.rs": UNIVERSE})
        store = {
            "schema": rs.SCHEMA,
            "commit": commit,
            "rustc": "1.96.0 abc",
            "llvm": "22.1.2",
            "full_at": commit,
            "steps_since_full": 0,
            "measured_at": rs.now_iso(),
            "tests": {
                path.stem: {
                    "commit": commit,
                    "regions": rs.entry_regions(
                        tree, rs.region_index(functions), json.loads(path.read_text(encoding="utf-8"))
                    ),
                }
                for path in (self.measurement / "tests").glob("*.json")
            },
            "fixtures": {},
            "functions": functions,
        }
        rs.save(store, self.measurement / golden_reach.STORE_FILE)
        good = {"commit": commit, "tests": 2, "run": 2, "carried": 0, "base": None, "full": "full"}
        provenance = self.measurement / "provenance.json"
        provenance.write_text(json.dumps(good), encoding="utf-8")
        written = self.run_report("--write")
        self.assertEqual(written.returncode, 0, written.stderr)
        ledger = self.repo / "docs/openapi-surface/golden-reach.tsv"
        expected = ledger.read_bytes()
        for fields in ({"run": 1}, {"commit": "b" * 40}, {"tests": 3}):
            with self.subTest(fields=fields):
                provenance.write_text(json.dumps(good | fields), encoding="utf-8")
                refused = self.run_report("--write")
                self.assertNotEqual(refused.returncode, 0, "stale provenance must not be published")
                self.assertIn("just census-repin", refused.stderr)
                self.assertEqual(ledger.read_bytes(), expected)
        provenance.write_text(json.dumps(good), encoding="utf-8")
        recovered = self.run_report("--write")
        self.assertEqual(recovered.returncode, 0, recovered.stderr)
        self.assertEqual(ledger.read_bytes(), expected)

    def test_report_writes_the_ranked_ledger_and_every_golden_rows_reach_cell(self) -> None:
        run = self.run_report("--write")
        self.assertEqual(0, run.returncode, run.stderr)
        ledger = golden_reach.read_ledger(self.repo / "docs" / "openapi-surface" / "golden-reach.tsv")
        self.assertEqual(
            ["flag-orphan", "flag-set", "flag-unread"],
            [reach.key for _rank, reach in ledger],
            "a row with an unreached site ranks above a row reaching all of its own",
        )
        rank, flag_set = ledger[1]
        self.assertEqual(("demo-a",), flag_set.witnesses)
        self.assertEqual(1, flag_set.unreached_sites)
        cells = self.cells()
        self.assertTrue(cells["flag-set"][5].startswith("reach: **1** of **2** handling sites"))
        self.assertIn("its **one** golden-only witness `demo-a`", cells["flag-set"][5])
        self.assertIn(r"unreached `src/demo.rs::handles[\} else \{]` 0/1", cells["flag-set"][5])
        self.assertIn(f"rank {rank})", cells["flag-set"][5])
        self.assertIn("no handling site", cells["flag-unread"][5])
        self.assertIn("not counted: no arm of `src/demo.rs` reads it", cells["flag-unread"][5])
        self.assertEqual("none", cells["flag-gap"][5], "a gap row's cells are not the reach cell's")

    def test_scoped_report_replaces_only_named_rows_and_refuses_unknown_keys(self) -> None:
        self.assertEqual(self.run_report("--write").returncode, 0)
        path = self.repo / "docs/openapi-surface/golden-reach.tsv"
        before = path.read_text(encoding="utf-8")
        cells = self.cells()
        # This run reaches another arm of demo-a. Only flag-set is re-joined.
        (self.measurement / "tests/demo_a_matches_fern_output.json").write_text(
            json.dumps({"src/demo.rs": UNIVERSE}), encoding="utf-8"
        )
        result = self.run_report("--write", "--keys", "flag-set")
        self.assertEqual(result.returncode, 0, result.stderr)
        after = path.read_text(encoding="utf-8")
        before_rows = {line.split("\t")[1]: line for line in before.splitlines()[2:]}
        after_rows = {line.split("\t")[1]: line for line in after.splitlines()[2:]}
        self.assertNotEqual(before_rows["flag-set"], after_rows["flag-set"])
        self.assertIn("measured at commit 0123456789abcdef", after_rows["flag-set"])
        for key in ("flag-orphan", "flag-unread"):
            self.assertEqual(before_rows[key], after_rows[key])
            self.assertEqual(cells[key], self.cells()[key])
        self.assertIn("**2** of **2** handling sites", self.cells()["flag-set"][5])
        failed = self.run_report("--write", "--keys", "missing-key")
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("unknown golden key", failed.stderr)
        self.assertEqual(after, path.read_text(encoding="utf-8"))

    def test_scoped_report_removes_a_row_that_moved_to_handwritten(self) -> None:
        first = self.run_report("--write")
        self.assertEqual(first.returncode, 0, first.stderr)
        ledger = self.repo / "docs/openapi-surface/golden-reach.tsv"
        before = {
            line.split("\t")[1]: line.partition("\t")[2] for line in ledger.read_text(encoding="utf-8").splitlines()[2:]
        }
        region = self.repo / "docs/openapi-surface/demo.md"
        lines = region.read_text(encoding="utf-8").splitlines()
        region.write_text(
            "\n".join(
                line.replace("| golden |", "| handwritten |") if "| `flag-unread` |" in line else line for line in lines
            )
            + "\n",
            encoding="utf-8",
        )
        self.assertNotIn("flag-unread", golden_reach.golden_rows(region.parent))
        result = self.run_report("--write", "--keys", "flag-set")
        self.assertEqual(result.returncode, 0, result.stderr)
        after = {
            line.split("\t")[1]: line.partition("\t")[2] for line in ledger.read_text(encoding="utf-8").splitlines()[2:]
        }
        self.assertNotIn("flag-unread", after)
        self.assertEqual(before["flag-orphan"], after["flag-orphan"])
        self.assertIn("flag-set", after)

    def test_scoped_report_stdout_does_not_write_the_ledger_or_regions(self) -> None:
        self.assertEqual(self.run_report("--write").returncode, 0)
        paths = [self.repo / "docs/openapi-surface" / name for name in ("golden-reach.tsv", "demo.md")]
        before = {path: path.read_bytes() for path in paths}
        (self.measurement / "tests/demo_a_matches_fern_output.json").write_text(
            json.dumps({"src/demo.rs": UNIVERSE}), encoding="utf-8"
        )
        result = self.run_report("--keys", "flag-set")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("flag-set", result.stdout)
        self.assertIn("measured at commit 0123456789abcdef", result.stdout)
        self.assertEqual(before, {path: path.read_bytes() for path in paths})
        expected = result.stdout
        self.assertEqual(self.run_report("--write", "--keys", "flag-set").returncode, 0)
        self.assertEqual(expected, paths[0].read_text(encoding="utf-8"))

    def test_scoped_report_inserts_at_rubric_rank_without_changing_old_measurements(self) -> None:
        self.assertEqual(self.run_report("--write").returncode, 0)
        path = self.repo / "docs/openapi-surface/golden-reach.tsv"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        kept = [line for line in lines[2:] if line.split("\t")[1] != "flag-set"]
        path.write_text(
            "".join(lines[:2] + [f"{rank}\t{line.partition(chr(9))[2]}" for rank, line in enumerate(kept, 1)]),
            encoding="utf-8",
        )
        measurements = {line.split("\t")[1]: line.partition("\t")[2] for line in kept}
        result = self.run_report("--write", "--keys", "flag-set")
        self.assertEqual(result.returncode, 0, result.stderr)
        ledger = golden_reach.read_ledger(path)
        self.assertEqual(["flag-orphan", "flag-set", "flag-unread"], [reach.key for _rank, reach in ledger])
        self.assertEqual([1, 2, 3], [rank for rank, _reach in ledger])
        for line in path.read_text(encoding="utf-8").splitlines(keepends=True)[2:]:
            key = line.split("\t")[1]
            if key in measurements:
                self.assertEqual(measurements[key], line.partition("\t")[2])
        for rank, reach in ledger:
            self.assertIn(f"rank {rank})", self.cells()[reach.key][5])

    def test_a_searched_row_links_its_arm_search_record_and_no_other_row_does(self) -> None:
        records = self.repo / "docs" / "openapi-surface" / "golden-reach-witnesses" / "searches"
        records.mkdir(parents=True)
        (records / "flag-set.md").write_text("# Arm search: `flag-set`\n", encoding="utf-8", newline="\n")
        self.assertEqual(0, self.run_report("--write").returncode)
        cells = self.cells()
        self.assertIn("; arm search [record](golden-reach-witnesses/searches/flag-set.md)", cells["flag-set"][5])
        self.assertNotIn("arm search", cells["flag-orphan"][5])

    def write_search_record(self, *outcomes: tuple[str, str]) -> None:
        """`flag-set`'s ordinary arm-search record, one exhaustive-search row per `(key, outcome)`."""
        records = self.repo / "docs" / "openapi-surface" / "golden-reach-witnesses" / "searches"
        records.mkdir(parents=True, exist_ok=True)
        rows = "".join(f"| `{key}` | `apis.guru` | `{outcome}` | — | — | — | — |\n" for key, outcome in outcomes)
        (records / "flag-set.md").write_text(
            "# Arm search: `flag-set`\n\n"
            f"{golden_reach.EXHAUSTIVE_SEARCH_HEADING}\n\n"
            "| key | source | outcome | queries | walk | candidates | screens |\n"
            "|---|---|---|---|---|---|---|\n" + rows,
            encoding="utf-8",
            newline="\n",
        )

    def reset_arms_index(self) -> None:
        """An openapi-surface-coverage.md holding only the empty arm-count and arm-table blocks `--write` fills."""
        (self.repo / "docs" / "openapi-surface-coverage.md").write_text(
            f"# Index\n\n{golden_reach.ARM_COUNTS_BEGIN}\n{golden_reach.ARM_COUNTS_END}\n\n"
            f"{golden_reach.ARM_TABLE_BEGIN}\n{golden_reach.ARM_TABLE_END}\n",
            encoding="utf-8",
            newline="\n",
        )

    def test_an_ordinary_record_gives_its_unreached_arm_the_one_verdict_it_states(self) -> None:
        self.write_search_record(("flag-set", "exhausted"), ("flag-set", "exhausted"))
        self.reset_arms_index()
        run = self.run_report("--write")
        self.assertEqual(0, run.returncode, run.stderr)
        text = (self.repo / "docs" / "openapi-surface-coverage.md").read_text(encoding="utf-8")
        self.assertIn("| 2 | `flag-set` | `src/demo.rs::handles[\\} else \\{]` | 1 | `exhausted` | — |", text)

    def test_an_ordinary_record_stating_an_unsupported_verdict_is_refused(self) -> None:
        self.write_search_record(("flag-set", "abandoned"))
        self.reset_arms_index()
        run = self.run_report("--write")
        self.assertNotEqual(0, run.returncode)
        self.assertIn("flag-set.md states the verdict 'abandoned', not one of", run.stderr)
        self.assertIn("correct it, then re-run", run.stderr)

    def test_an_ordinary_record_stating_no_verdict_for_its_key_is_refused(self) -> None:
        self.write_search_record(("flag-orphan", "exhausted"))
        self.reset_arms_index()
        run = self.run_report("--write")
        self.assertNotEqual(0, run.returncode)
        self.assertIn("flag-set.md: states no one verdict for `src/demo.rs::handles[\\} else \\{]`", run.stderr)

    def test_an_ordinary_record_stating_conflicting_verdicts_is_refused(self) -> None:
        self.write_search_record(("flag-set", "exhausted"), ("flag-set", "search-incomplete"))
        self.reset_arms_index()
        run = self.run_report("--write")
        self.assertNotEqual(0, run.returncode)
        self.assertIn("flag-set.md: states no one verdict for `src/demo.rs::handles[\\} else \\{]`", run.stderr)

    # `flag-set`'s one unreached arm in the ledger `report --write` takes off the demo measurement.
    FLAG_SET_ARM = "src/demo.rs::handles[\\} else \\{]"

    def run_arms(self, *extra: str) -> subprocess.CompletedProcess[str]:
        """`golden-reach.py arms` over the scratch repository, after `report --write` gives it a ledger."""
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--repo-root", str(self.repo), "arms", *extra],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def headline_fixture(self) -> tuple[Path, Path]:
        self.assertEqual(self.run_report("--write").returncode, 0)
        text = (REPO / "docs/openapi-surface-coverage.md").read_text(encoding="utf-8")
        named = (
            "#### Unproven arms, named\n\n| key | site | reason |\n|---|---|---|\n"
            "| `flag-orphan` | `src/demo.rs::unrelated` | `not searched` |\n"
            "| `flag-set` | `src/demo.rs::handles[\\} else \\{]` | `not searched` |\n"
        )
        text = re.sub(r"#### Unproven arms, named\n.*?(?=\n#|\Z)", lambda _match: named, text, flags=re.S)
        index = self.arms_index(text)
        registry = self.repo / "docs/fern-refusals/classes.tsv"
        registry.parent.mkdir()
        original_classes = (REPO / "docs/fern-refusals/classes.tsv").read_text(encoding="utf-8").splitlines()
        registry.write_text("\n".join(original_classes[:2]) + "\n", encoding="utf-8")
        (self.repo / "docs/fern-limitations.md").write_text(
            "## Arms only a refused document reaches\n\n| key | arm | probe | reason | control | class |\n|---|---|---|---|---|---|\n",
            encoding="utf-8",
        )
        return index, registry

    def test_arm_headline_uses_the_ledger_regions_and_registry_and_refuses_missing_inputs(self) -> None:
        index, registry = self.headline_fixture()
        result = self.run_arms("--headline")
        self.assertEqual(result.returncode, 0, result.stderr)
        after = index.read_text(encoding="utf-8")
        self.assertIn("The 3 `golden` rows declare 3 handling sites", after)
        self.assertIn("**1 are reached by a registered real specification.**", after)
        self.assertIn("1 + 0 + 0 + 0 + 2 = 3.", after)
        self.assertIn("Each of its 1 classes has a decided detector or a fully evaluated document population", after)
        self.assertIn("**Earlier reconstruction from main's 826 of 886.**", after)
        registry.unlink()
        failed = self.run_arms("--headline")
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("classes.tsv", failed.stderr)
        self.assertEqual(index.read_text(encoding="utf-8"), after)

    def test_arm_headline_counts_output_insensitive_and_refuses_changed_comparison(self) -> None:
        index, _registry = self.headline_fixture()
        index.write_text(
            "\n".join(line for line in index.read_text().split("\n") if not line.startswith("| `flag-orphan` |"))
        )
        surface = self.repo / "docs/openapi-surface"
        metadata = self.repo / "assets/scaffolding/metadata.json"
        metadata.parent.mkdir(parents=True, exist_ok=True)
        metadata.write_bytes((REPO / "assets/scaffolding/metadata.json").read_bytes())
        pin = json.loads(metadata.read_text())
        (surface / "search.md").write_text("Measured flag-orphan with unchanged output.")
        (surface / "output-insensitive.tsv").write_text(
            "key\tcontext\tsearch_record\tfern_comparison\tcrozier_comparison\n"
            "flag-orphan\tsrc/demo.rs::unrelated\tdocs/openapi-surface/search.md\t"
            "docs/openapi-surface/fern.json\tdocs/openapi-surface/crozier.json\n"
        )
        for generator in ("fern", "crozier"):
            record = {
                "schema_version": 1,
                "generator": generator,
                "fern_cli_version": pin["cliVersion"],
                "fern_python_sdk_version": pin["generatorVersion"],
                "before": {"sdk.py": "a" * 64},
                "after": {"sdk.py": "a" * 64},
            }
            (surface / f"{generator}.json").write_text(json.dumps(record))
        result = self.run_arms("--headline")
        self.assertEqual(0, result.returncode, result.stderr)
        after = index.read_bytes()
        self.assertIn("**1 is decided output-insensitive**", after.decode())
        self.assertIn("1 + 0 + 0 + 1 + 1 = 3.", after.decode())
        path = surface / "crozier.json"
        record = json.loads(path.read_text())
        original = path.read_text()
        record["after"]["sdk.py"] = "b" * 64
        path.write_text(json.dumps(record))
        result = self.run_arms("--headline")
        self.assertNotEqual(0, result.returncode)
        self.assertIn("generated files differ", result.stderr)
        self.assertEqual(after, index.read_bytes())
        path.unlink()
        result = self.run_arms("--headline")
        self.assertNotEqual(0, result.returncode)
        self.assertIn("missing comparison", result.stderr)
        self.assertEqual(after, index.read_bytes())
        path.write_text(original)
        cover = surface / "handwritten/flag-demo"
        cover.mkdir(parents=True, exist_ok=True)
        (cover / "evidence.toml").write_text(
            '[[covers]]\nkey = "flag-orphan"\narm = \'src/demo.rs::unrelated\'\nverdict = "exhausted"\n'
        )
        result = self.run_arms("--headline")
        self.assertNotEqual(0, result.returncode)
        self.assertIn("also claimed proven", result.stderr)
        self.assertEqual(after, index.read_bytes())

    def test_arm_headline_measured_covers_and_conflicting_verdicts(self) -> None:
        index, _registry = self.headline_fixture()
        original = index.read_text(encoding="utf-8")
        original = "\n".join(line for line in original.split("\n") if not line.startswith("| `flag-set` |"))
        for verdict in ("exhausted", "search-incomplete", "config-gated"):
            with self.subTest(verdict=verdict):
                index.write_text(original, encoding="utf-8")
                self.cover("measured", verdict)
                self.measurements([], [f"measured\tflag-set\t{self.FLAG_SET_ARM}\t1\t1"])
                result = self.run_arms("--headline")
                self.assertEqual(result.returncode, 0, result.stderr)
                after = index.read_text(encoding="utf-8")
                self.assertIn("**1 are reached only by a hand-written fixture.**", after)
                self.assertIn("1 + 1 + 0 + 0 + 1 = 3.", after)
                self.assertIn(f"1 read `{verdict}`", after)
        self.cover("conflicting", "exhausted")
        self.measurements(
            [], [f"{fixture}\tflag-set\t{self.FLAG_SET_ARM}\t1\t1" for fixture in ("measured", "conflicting")]
        )
        before = index.read_bytes()
        result = self.run_arms("--headline")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("conflicting verdicts", result.stderr)
        self.assertEqual(before, index.read_bytes())

    def test_arm_headline_refuses_malformed_class_registry_without_writing(self) -> None:
        index, registry = self.headline_fixture()
        original = registry.read_text(encoding="utf-8")
        header, row = original.splitlines()
        fields = row.split("\t")
        status = header.split("\t").index("status")
        invalid_status = fields.copy()
        invalid_status[status] = "invented"
        for invalid in (
            "class\nname\n",
            header + "\n" + "\t".join(fields[:-1]) + "\n",
            header + "\n" + "\t".join(invalid_status) + "\n",
            original + row + "\n",
        ):
            with self.subTest(registry=invalid):
                registry.write_text(invalid, encoding="utf-8")
                before = index.read_bytes()
                result = self.run_arms("--headline")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("classes.tsv", result.stderr)
                self.assertEqual(before, index.read_bytes())
                registry.write_text(original, encoding="utf-8")
                self.assertEqual(self.run_arms("--headline").returncode, 0)

    def test_arm_headline_refused_partition_and_overlap_or_missing_arm(self) -> None:
        index, _registry = self.headline_fixture()
        original = index.read_text(encoding="utf-8")
        limitations = self.repo / "docs/fern-limitations.md"
        empty = limitations.read_text(encoding="utf-8")
        refused = empty + "| `flag-orphan` | `src/demo.rs::unrelated` | probe | reason | control | class |\n"
        named_without_orphan = "\n".join(
            line for line in original.split("\n") if not line.startswith("| `flag-orphan` |")
        )
        limitations.write_text(refused, encoding="utf-8")
        index.write_text(named_without_orphan, encoding="utf-8")
        result = self.run_arms("--headline")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1 + 0 + 1 + 0 + 1 = 3.", index.read_text(encoding="utf-8"))
        for text, evidence in ((original, refused), (named_without_orphan, empty)):
            index.write_text(text, encoding="utf-8")
            limitations.write_text(evidence, encoding="utf-8")
            before = index.read_bytes()
            result = self.run_arms("--headline")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("overlap or leave an arm unaccounted", result.stderr)
            self.assertEqual(before, index.read_bytes())

    def arms_index(self, text: str | None = None) -> Path:
        """The scratch coverage index: one arm-count and one arm-table section, or `text`."""
        index = self.repo / "docs" / "openapi-surface-coverage.md"
        index.write_text(
            text
            if text is not None
            else f"# Index\n\n{golden_reach.ARM_COUNTS_BEGIN}\n{golden_reach.ARM_COUNTS_END}\n\n"
            f"{golden_reach.ARM_TABLE_BEGIN}\n{golden_reach.ARM_TABLE_END}\n",
            encoding="utf-8",
            newline="\n",
        )
        return index

    def gated_record(self, gate_verdict: str = "config-gated") -> None:
        """`flag-set`'s `config-gated` record: a gate table stating `gate_verdict` for the key."""
        records = self.repo / "docs" / "openapi-surface" / "golden-reach-witnesses" / "searches"
        records.mkdir(parents=True, exist_ok=True)
        (records / "flag-set.md").write_text(
            f"# Arm search: `flag-set`\n\n{golden_reach.CONFIG_GATE_HEADING}\n\n"
            "| key | setting | gate | verdict |\n|---|---|---|---|\n"
            f"| `flag-set` | `audiences` | `src/demo.rs::gate` | `{gate_verdict}` |\n",
            encoding="utf-8",
            newline="\n",
        )

    def measurements(self, gates: list[str], reach: list[str]) -> None:
        """The two `just handwritten-reach` ledgers, header first, each row given verbatim."""
        regions = self.repo / "docs" / "openapi-surface"
        (regions / "handwritten-config-gates.tsv").write_text(
            "\n".join(["\t".join(golden_reach.GATE_COLUMNS), *gates]) + "\n", encoding="utf-8", newline="\n"
        )
        (regions / "handwritten-reach.tsv").write_text(
            "\n".join(["\t".join(golden_reach.REACH_COLUMNS), *reach]) + "\n", encoding="utf-8", newline="\n"
        )

    def cover(
        self,
        fixture: str,
        verdict: str,
        *,
        audiences: bool = False,
        arm: str | None = None,
        search: str | None = None,
    ) -> None:
        """A hand-written fixture whose `evidence.toml` covers `flag-set`'s arm with `verdict`, citing `search`."""
        directory = self.repo / "docs" / "openapi-surface" / "handwritten" / fixture
        directory.mkdir(parents=True, exist_ok=True)
        spelled = (self.FLAG_SET_ARM if arm is None else arm).replace("'", "\\'")
        (directory / "evidence.toml").write_text(
            ('audiences = ["public"]\n\n' if audiences else "")
            + f'[[covers]]\nkey = "flag-set"\narm = \'{spelled}\'\nverdict = "{verdict}"\n'
            + (f'search = "{search}"\n' if search else ""),
            encoding="utf-8",
            newline="\n",
        )

    def witness_search(self, verdict: str) -> str:
        """A bounded witness-search record stating `verdict` for `flag-set`; the reference a cover cites."""
        record = self.repo / "docs" / "openapi-surface" / "witness-search-demo" / "README.md"
        record.parent.mkdir(parents=True, exist_ok=True)
        record.write_text(
            "# Witness search: demo\n\n## Verdicts\n\n| key | candidates | outcome |\n|---|---|---|\n"
            f"| `flag-set` | 3 | `{verdict}` |\n\n## Later\n\n| `flag-set` | 0 | `search-incomplete` |\n",
            encoding="utf-8",
            newline="\n",
        )
        return "docs/openapi-surface/witness-search-demo/README.md#verdicts"

    def arms_table(self) -> str:
        return (self.repo / "docs" / "openapi-surface-coverage.md").read_text(encoding="utf-8")

    def test_arms_restates_both_sections_and_then_reports_them_unchanged(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        self.arms_index()
        run = self.run_arms()
        self.assertEqual(0, run.returncode, run.stderr)
        self.assertEqual("golden-reach: arm sections restated\n", run.stdout)
        self.assertIn(f"| 2 | `flag-set` | `{self.FLAG_SET_ARM}` | 1 | `not searched`", self.arms_table())
        self.assertIn("2 unreached arms in all", self.arms_table())
        again = self.run_arms()
        self.assertEqual("golden-reach: arm sections unchanged\n", again.stdout)

    def test_a_covered_arm_with_no_arm_search_reads_the_witness_search_its_cover_cites(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        self.arms_index()
        # The cover copies another verdict: the table reads the cited record's section, not the copy.
        self.cover("cited-fixture", "search-incomplete", search=self.witness_search("exhausted"))
        run = self.run_arms()
        self.assertEqual(0, run.returncode, run.stderr)
        table = self.arms_table()
        self.assertIn(f"| 2 | `flag-set` | `{self.FLAG_SET_ARM}` | 1 | `exhausted` | `cited-fixture` |", table)
        # `flag-orphan`'s arm has neither an arm search nor a citing cover, so it alone is unsearched.
        self.assertIn("| 1 | `flag-orphan` | `src/demo.rs::unrelated` | 1 | `not searched`", table)
        self.assertIn("1 read `exhausted`, 0 read `search-incomplete`, 0 read `config-gated`, and 1 have", table)

    def test_a_cited_witness_search_stating_no_one_verdict_for_the_key_is_refused(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        index = self.arms_index()
        before = index.read_text(encoding="utf-8")
        for case, reference in {
            "no verdict": self.witness_search("none-registrable"),
            "unresolved anchor": "docs/openapi-surface/witness-search-demo/README.md#no-such-heading",
        }.items():
            with self.subTest(case=case):
                self.cover("cited-fixture", "exhausted", search=reference)
                run = self.run_arms()
                self.assertNotEqual(0, run.returncode)
                self.assertIn(f"`{self.FLAG_SET_ARM}`", run.stderr)
                self.assertEqual(before, index.read_text(encoding="utf-8"), "a refused run rewrote the index")

    def test_arms_refuses_an_index_whose_markers_are_missing_repeated_or_reversed(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        counts = f"{golden_reach.ARM_COUNTS_BEGIN}\n{golden_reach.ARM_COUNTS_END}\n"
        table = f"{golden_reach.ARM_TABLE_BEGIN}\n{golden_reach.ARM_TABLE_END}\n"
        broken = {
            "missing": f"# Index\n\n{table}",
            "repeated": f"# Index\n\n{counts}{counts}{table}",
            "reversed": f"# Index\n\n{golden_reach.ARM_COUNTS_END}\n{golden_reach.ARM_COUNTS_BEGIN}\n{table}",
        }
        for case, text in broken.items():
            with self.subTest(case=case):
                index = self.arms_index(text)
                run = self.run_arms()
                self.assertNotEqual(0, run.returncode)
                self.assertIn("carries no single", run.stderr)
                self.assertIn("restore the markers, then run `just census-repin`", run.stderr)
                self.assertEqual(text, index.read_text(encoding="utf-8"), "a refused run rewrote the index")

    def test_arms_refuses_a_malformed_cover_declaration(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        self.arms_index()
        directory = self.repo / "docs" / "openapi-surface" / "handwritten" / "bad-cover"
        directory.mkdir(parents=True)
        evidence = directory / "evidence.toml"
        cases = {
            "audiences-not-an-array": ('audiences = "public"\n', "`audiences` must be an array"),
            "covers-not-an-array": ('covers = "flag-set"\n', "`audiences` must be an array"),
            "cover-without-key": ('[[covers]]\nverdict = "exhausted"\n', "every cover needs a non-empty string"),
            "empty-arm": ('[[covers]]\nkey = "flag-set"\narm = ""\nverdict = "exhausted"\n', "a non-empty `arm`"),
            "unknown-verdict": ('[[covers]]\nkey = "flag-set"\nverdict = "abandoned"\n', "the verdict 'abandoned'"),
        }
        for case, (text, message) in cases.items():
            with self.subTest(case=case):
                evidence.write_text(text, encoding="utf-8", newline="\n")
                run = self.run_arms()
                self.assertNotEqual(0, run.returncode)
                self.assertIn(str(evidence), run.stderr)
                self.assertIn(message, run.stderr)

    def test_arms_refuses_a_measurement_ledger_that_is_not_its_columns(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        self.arms_index()
        self.gated_record()
        site = self.FLAG_SET_ARM
        cases = {
            "wrong-header": (["fixture\tkey\tsite"], "does not start with the columns"),
            "short-row": ([f"fx\tflag-set\t{site}\t-\t1"], "is not 6 filled cells"),
            "empty-cell": ([f"fx\tflag-set\t{site}\t\t1\t1"], "is not 6 filled cells"),
            "fractional-count": ([f"fx\tflag-set\t{site}\t-\t1.5\t2"], "is not 6 filled cells"),
            "more-executed-than-regions": ([f"fx\tflag-set\t{site}\t-\t3\t2"], "executes 3 of only 2 regions"),
        }
        gates = self.repo / "docs" / "openapi-surface" / "handwritten-config-gates.tsv"
        for case, (rows, message) in cases.items():
            with self.subTest(case=case):
                self.measurements([], [])
                if case == "wrong-header":
                    gates.write_text(rows[0] + "\n", encoding="utf-8", newline="\n")
                else:
                    self.measurements(rows, [])
                run = self.run_arms()
                self.assertNotEqual(0, run.returncode)
                self.assertIn(message, run.stderr)
                self.assertIn("run `just census-repin`", run.stderr)

    def test_a_config_gated_arm_the_gate_measures_reads_the_gate_tables_verdict(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        self.arms_index()
        self.gated_record()
        self.measurements(
            [
                f"fx\tflag-set\t{self.FLAG_SET_ARM}\t-\t0\t1",
                f"fx\tflag-set\t{self.FLAG_SET_ARM}\taudiences=public\t1\t1",
            ],
            [],
        )
        run = self.run_arms()
        self.assertEqual(0, run.returncode, run.stderr)
        self.assertIn(f"| 2 | `flag-set` | `{self.FLAG_SET_ARM}` | 1 | `config-gated` |", self.arms_table())

    def test_a_later_arm_of_a_gated_key_reads_its_settingless_executed_covers_verdict(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        self.arms_index()
        self.gated_record()
        self.cover("plain-fixture", "search-incomplete")
        self.measurements([], [f"plain-fixture\tflag-set\t{self.FLAG_SET_ARM}\t1\t1"])
        run = self.run_arms()
        self.assertEqual(0, run.returncode, run.stderr)
        self.assertIn(
            f"| 2 | `flag-set` | `{self.FLAG_SET_ARM}` | 1 | `search-incomplete` | `plain-fixture` |", self.arms_table()
        )

    def test_a_later_arm_of_a_gated_key_without_one_measured_settingless_verdict_is_refused(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        executed = f"\tflag-set\t{self.FLAG_SET_ARM}\t1\t1"
        cases = {
            # The only cover declares a setting, so its run proves nothing ungated.
            "set-up-cover": ([("set-up", "exhausted", True)], [f"set-up{executed}"]),
            # The settingless cover's fixture never executes the arm.
            "not-executed": ([("plain", "exhausted", False)], [f"plain\tflag-set\t{self.FLAG_SET_ARM}\t0\t1"]),
            # Two settingless covers execute it, citing different verdicts.
            "conflicting": (
                [("plain", "exhausted", False), ("other", "search-incomplete", False)],
                [f"plain{executed}", f"other{executed}"],
            ),
        }
        for case, (covers, reach) in cases.items():
            with self.subTest(case=case):
                shutil.rmtree(self.repo / "docs" / "openapi-surface" / "handwritten", ignore_errors=True)
                self.arms_index()
                self.gated_record()
                for fixture, verdict, audiences in covers:
                    self.cover(fixture, verdict, audiences=audiences)
                self.measurements([], reach)
                run = self.run_arms()
                self.assertNotEqual(0, run.returncode)
                self.assertIn(f"flag-set.md: states no one verdict for `{self.FLAG_SET_ARM}`", run.stderr)

    def test_a_gate_ledger_row_that_is_not_a_measured_gate_is_refused(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        site = self.FLAG_SET_ARM
        cases = {
            # Only the run without the setting: nothing shows the setting reaches the arm.
            "settingless-only": [f"fx\tflag-set\t{site}\t-\t0\t1"],
            # Only the run with the setting: nothing shows the arm is unreached without it.
            "setting-only": [f"fx\tflag-set\t{site}\taudiences=public\t1\t1"],
            # Neither run executes the arm, so the setting gates nothing.
            "neither-executes": [f"fx\tflag-set\t{site}\t-\t0\t1", f"fx\tflag-set\t{site}\taudiences=public\t0\t1"],
            # The arm runs without the setting too, so it is not gated.
            "both-execute": [f"fx\tflag-set\t{site}\t-\t1\t1", f"fx\tflag-set\t{site}\taudiences=public\t1\t1"],
        }
        for case, gates in cases.items():
            with self.subTest(case=case):
                index = self.arms_index()
                before = index.read_text(encoding="utf-8")
                self.gated_record()
                self.measurements(gates, [])
                run = self.run_arms()
                self.assertNotEqual(0, run.returncode)
                self.assertIn(f"`flag-set`'s arm `{site}` is not a measured gate", run.stderr)
                self.assertIn("re-run `just handwritten-reach`", run.stderr)
                self.assertEqual(before, index.read_text(encoding="utf-8"), "a refused run rewrote the index")

    def test_report_restates_the_coverage_index_arm_sections_from_the_ledger_it_writes(self) -> None:
        index = self.repo / "docs" / "openapi-surface-coverage.md"
        index.write_text(
            "# Index\n\n"
            f"{golden_reach.ARM_COUNTS_BEGIN}\nstale\n{golden_reach.ARM_COUNTS_END}\n\n"
            f"{golden_reach.ARM_TABLE_BEGIN}\nstale\n{golden_reach.ARM_TABLE_END}\n",
            encoding="utf-8",
            newline="\n",
        )
        run = self.run_report("--write")
        self.assertEqual(0, run.returncode, run.stderr)
        self.assertIn("arm sections restated", run.stdout)
        text = index.read_text(encoding="utf-8")
        self.assertNotIn("stale", text)
        # `flag-orphan` (rank 1) and `flag-set` (rank 2) each leave one arm unreached; neither is searched.
        self.assertIn(
            "| 1 | `flag-orphan` | `src/demo.rs::unrelated` | 1 | `not searched` — no arm search has run | — |", text
        )
        self.assertIn(
            "| 2 | `flag-set` | `src/demo.rs::handles[\\} else \\{]` | 1 | `not searched` — no arm search has run | — |",
            text,
        )
        self.assertIn("**1** reach every handling site", text)
        self.assertIn("**2** carry at least one handling site", text)
        self.assertIn("2 unreached arms in all", text)
        self.assertIn("0 read `exhausted`, 0 read `search-incomplete`, 0 read `config-gated`, and 2 have", text)
        again = self.run_report("--write")
        self.assertIn("arm sections unchanged", again.stdout)
        self.assertEqual(text, index.read_text(encoding="utf-8"))

    def test_a_row_declared_only_by_a_source_without_a_golden_says_so(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        cell = self.cells()["flag-orphan"][5]
        self.assertIn("**no** golden-only witness", cell)
        self.assertIn("`dropped-doc`, which carries no committed golden", cell)

    def run_sites(self, *extra: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--repo-root", str(self.repo), "sites", *extra],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def test_sites_resolves_every_declared_site_and_names_its_span(self) -> None:
        run = self.run_sites("--verbose", "--census", str(self.measurement / "census.json"))
        self.assertEqual(0, run.returncode, run.stderr)
        lines = run.stdout.splitlines()
        self.assertEqual("golden-reach: 3 site(s) across 3 row(s) resolve", lines[-1])
        self.assertTrue(any(line.startswith("src/demo.rs::unrelated\tsrc/demo.rs:") for line in lines), lines)

    def test_sites_refuses_a_row_no_registered_source_declares(self) -> None:
        census = dict(CENSUS, rows=[r for r in CENSUS["rows"] if r["selector"] != "demo.orphan"])
        (self.measurement / "census.json").write_text(json.dumps(census), encoding="utf-8", newline="\n")
        run = self.run_sites("--census", str(self.measurement / "census.json"))
        self.assertNotEqual(0, run.returncode)
        self.assertIn("flag-orphan: no registered source declares any of demo.orphan", run.stderr)

    def test_report_is_idempotent_over_its_own_output(self) -> None:
        self.assertEqual(0, self.run_report("--write").returncode)
        first = (self.repo / "docs" / "openapi-surface" / "demo.md").read_text(encoding="utf-8")
        again = self.run_report("--write")
        self.assertIn("wrote the ledger and 0 reach cell(s)", again.stdout)
        self.assertEqual(first, (self.repo / "docs" / "openapi-surface" / "demo.md").read_text(encoding="utf-8"))

    def test_a_site_table_missing_a_golden_row_is_refused(self) -> None:
        table = self.repo / "docs" / "openapi-surface" / "golden-reach-sites.tsv"
        table.write_text("\n".join(SITES.splitlines()[:-1]) + "\n", encoding="utf-8", newline="\n")
        run = self.run_report()
        self.assertNotEqual(0, run.returncode)
        self.assertIn("missing ['flag-unread']", run.stderr)

    def add_region_row(self, key: str, sites_cell: str) -> None:
        path = self.repo / "docs" / "openapi-surface" / "demo.md"
        row = f"| {key} | both | Demo Object.combined | golden | census `demo.flag`: `demo-a` (1) | {sites_cell} |  |  |\n"
        path.write_text(path.read_text(encoding="utf-8") + row, encoding="utf-8", newline="\n")

    def test_a_combination_row_claiming_a_pending_measurement_still_needs_its_site_row(self) -> None:
        self.add_region_row("combo-demo-pair", "reach: `pending measurement` — enters the ledger later")
        run = self.run_report()
        self.assertNotEqual(0, run.returncode)
        self.assertIn("missing ['combo-demo-pair']", run.stderr)

    def add_combination(self, key: str, category: str, sites: str, cells: str = " |  |  |  |") -> None:
        """A combination's region row and its site-table row, declared by `demo-a`."""
        path = self.repo / "docs" / "openapi-surface" / "demo.md"
        row = f"| `{key}` | both | Combination — demo | {category} | census `demo.flag`: `demo-a` (1){cells}\n"
        path.write_text(path.read_text(encoding="utf-8") + row, encoding="utf-8", newline="\n")
        table = self.repo / "docs" / "openapi-surface" / "golden-reach-sites.tsv"
        table.write_text(
            table.read_text(encoding="utf-8") + f"{key}\tdemo.flag\t{sites}\t\n", encoding="utf-8", newline="\n"
        )

    def test_a_combination_is_measured_at_its_interaction_branch_alone(self) -> None:
        """`demo-a` runs `handles` but never its `else` arm: the arm reads unreached."""
        self.add_combination("combo-demo-pair", "golden", r"src/demo.rs::handles[\} else \{]")
        self.assertEqual(0, self.run_report("--write").returncode)
        ledger = {
            r.key: r for _rank, r in golden_reach.read_ledger(self.repo / "docs/openapi-surface/golden-reach.tsv")
        }
        self.assertEqual(((r"src/demo.rs::handles[\} else \{]", 0, 1),), ledger["combo-demo-pair"].sites)
        self.assertEqual(
            r"`interaction branch unreached` — unreached `src/demo.rs::handles[\} else \{]` 0/1 by "
            "golden-only witness `demo-a`",
            golden_reach.interaction_unreached_reason(
                ledger["combo-demo-pair"].sites, golden_reach.witnesses_phrase(ledger["combo-demo-pair"].witnesses)
            ),
        )

    def test_a_gap_combination_the_site_table_lists_stays_measured_and_keeps_its_cells(self) -> None:
        self.add_combination(
            "combo-demo-gap",
            "gap",
            r"src/demo.rs::handles[if flag \{]",
            " | `src/demo.rs` 1 — `handles` | x | `FIXTURE` x |",
        )
        self.assertEqual(0, self.run_report("--write").returncode)
        ledger = {
            r.key: r for _rank, r in golden_reach.read_ledger(self.repo / "docs/openapi-surface/golden-reach.tsv")
        }
        self.assertEqual(((r"src/demo.rs::handles[if flag \{]", 1, 1),), ledger["combo-demo-gap"].sites)
        self.assertEqual("`src/demo.rs` 1 — `handles`", self.cells()["combo-demo-gap"][5])
        self.assertNotIn("combo-demo-gap", golden_reach.golden_rows(self.repo / "docs/openapi-surface"))

    def test_a_combination_naming_a_whole_function_or_none_is_refused_by_key(self) -> None:
        for sites in ("src/demo.rs::handles", "none"):
            with self.subTest(sites=sites):
                self.tearDown()
                self.setUp()
                self.add_combination("combo-demo-pair", "golden", sites)
                run = self.run_report()
                self.assertNotEqual(0, run.returncode)
                self.assertIn("combo-demo-pair: ", run.stderr)

    def test_a_cooccurrence_combination_is_ledgered_and_celled_as_one(self) -> None:
        self.add_combination("combo-demo-pair", "golden", "co-occurrence")
        self.assertEqual(0, self.run_report("--write").returncode, self.run_report().stderr)
        ledger_path = self.repo / "docs/openapi-surface/golden-reach.tsv"
        line = next(row for row in ledger_path.read_text(encoding="utf-8").splitlines() if "\tcombo-demo-pair\t" in row)
        self.assertEqual("co-occurrence", line.split("\t")[8])
        reach = {r.key: r for _rank, r in golden_reach.read_ledger(ledger_path)}["combo-demo-pair"]
        self.assertTrue(reach.cooccurrence)
        self.assertEqual(("demo-a",), reach.witnesses)
        self.assertIn(
            "reach: co-occurrence — no measured crozier branch joins both features", self.cells()["combo-demo-pair"][5]
        )

    def test_cooccurrence_on_a_feature_row_is_refused(self) -> None:
        table = self.repo / "docs" / "openapi-surface" / "golden-reach-sites.tsv"
        table.write_text(SITES.replace("\tnone\t", "\tco-occurrence\t"), encoding="utf-8", newline="\n")
        run = self.run_report()
        self.assertNotEqual(0, run.returncode)
        self.assertIn("(flag-unread) reads `co-occurrence`, which only a combination row may", run.stderr)

    def test_a_combination_row_whose_cell_is_not_pending_still_needs_its_site_row(self) -> None:
        self.add_region_row("combo-demo-pair", "reach: measured elsewhere")
        run = self.run_report()
        self.assertNotEqual(0, run.returncode)
        self.assertIn("missing ['combo-demo-pair']", run.stderr)

    def test_a_missing_measurement_names_the_recipe_that_takes_it(self) -> None:
        (self.measurement / "universe.json").unlink()
        run = self.run_report()
        self.assertNotEqual(0, run.returncode)
        self.assertIn("just census-repin", run.stderr)

    @unittest.skipIf(
        os.name == "nt",
        "a stand-in script cannot carry `.exe` there; "
        "tools/surface-reach/tests/golden_reach_llvm_test.py runs the real tool",
    )
    def test_a_tool_is_named_without_the_windows_exe_suffix(self) -> None:
        """Windows' tool path ends `.exe`; the message names the tool as POSIX does.

        A stand-in `llvm-profdata.exe` plays the Windows tool here; on Windows
        itself the real tool's run is `golden_reach_llvm_test.py`'s, in the
        surface-reach project that owns the host-tool suites.
        """
        with tempfile.TemporaryDirectory() as scratch:
            tool = str(Path(scratch) / "llvm-profdata.exe")
            Path(tool).write_text(
                '#!/bin/sh\necho "$3: truncated profile data" >&2\nexit 1\n', encoding="utf-8", newline="\n"
            )
            os.chmod(tool, 0o755)
            with self.assertRaises(SystemExit) as refused:
                golden_reach.run_llvm([tool, "merge", "-sparse", str(Path(scratch) / "stale.profraw")])
        self.assertIn("`llvm-profdata merge` exited 1", str(refused.exception))

    def test_tool_name_drops_the_directory_and_any_exe_suffix(self) -> None:
        self.assertEqual("llvm-profdata", golden_reach.tool_name(r"C:\rustlib\bin\llvm-profdata.EXE"))
        self.assertEqual("llvm-cov", golden_reach.tool_name("/rustlib/bin/llvm-cov"))


_search_spec = importlib.util.spec_from_file_location(
    "golden_reach_search", REPO / "tools" / "surface-census" / "golden-reach-search.py"
)
assert _search_spec and _search_spec.loader
# `Any`, not `ModuleType`: the cases rebind the script's own globals (its evidence
# and source paths), an assignment ty refuses on a plain module.
golden_reach_search: Any = importlib.util.module_from_spec(_search_spec)
sys.modules["golden_reach_search"] = golden_reach_search
_search_spec.loader.exec_module(golden_reach_search)


class ArmSearchTests(unittest.TestCase):
    """What `golden-reach-search.py` decides without a network: its readings of bytes."""

    def document(self, text: str, suffix: str = ".yaml") -> Path:
        directory = tempfile.TemporaryDirectory(prefix="golden-reach-search-test-")
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / f"openapi{suffix}"
        path.write_text(textwrap.dedent(text), encoding="utf-8", newline="\n")
        return path

    def test_a_parameterized_media_key_is_counted_and_a_malformed_one_is_not(self) -> None:
        """The `media-type-key-parameters` reading, over a real document on disk."""
        path = self.document(
            """\
            openapi: 3.0.3
            info: {title: demo, version: "1"}
            paths:
              /a:
                get:
                  responses:
                    "200":
                      description: ok
                      content:
                        application/json; charset=utf-8: {schema: {type: string}}
                        text/plain; utf-8: {schema: {type: string}}
                        application/json: {schema: {type: string}}
            """
        )
        self.assertEqual(1, golden_reach_search.predicate_count("media-type-key-parameters", path))

    def test_a_swagger_2_document_declares_nothing_a_search_can_use(self) -> None:
        path = self.document(
            """\
            swagger: "2.0"
            info: {title: demo, version: "1"}
            paths:
              /a:
                get:
                  produces: [application/json; charset=utf-8]
                  responses:
                    "200":
                      description: ok
                      content:
                        application/json; charset=utf-8: {schema: {type: string}}
            """
        )
        self.assertEqual(0, golden_reach_search.predicate_count("media-type-key-parameters", path))

    def test_a_pin_s_blob_is_the_hash_git_itself_computes(self) -> None:
        """Over the bytes as they are: `--no-filters`, so no host's line-ending setting intervenes."""
        path = self.document("", ".json")
        path.write_bytes(b'{\r\n"openapi": "3.1.0"}\n')
        git = subprocess.run(
            ["git", "hash-object", "--no-filters", str(path)],
            capture_output=True,
            text=True,
            check=True,
            encoding="utf-8",
        )
        self.assertEqual(git.stdout.strip(), golden_reach_search.git_blob(path.read_bytes()))

    def test_a_checkout_s_converted_line_endings_keep_the_committed_blob(self) -> None:
        """A Windows checkout writes CRLF over a blob committed with LF; the pin names the blob."""
        directory = tempfile.TemporaryDirectory(prefix="golden-reach-search-checkout-")
        self.addCleanup(directory.cleanup)
        repo = Path(directory.name)

        def git(*argv: str) -> str:
            return subprocess.run(
                [
                    "git",
                    "-C",
                    str(repo),
                    "-c",
                    "user.name=t",
                    "-c",
                    "user.email=t@t",
                    "-c",
                    "commit.gpgsign=false",
                    *argv,
                ],
                capture_output=True,
                text=True,
                check=True,
                encoding="utf-8",
            ).stdout.strip()

        git("init", "-q")
        git("config", "core.autocrlf", "false")
        committed = b'{\n"openapi": "3.1.0"}\n'
        path = repo / "openapi.json"
        path.write_bytes(committed)
        git("add", "openapi.json")
        git("commit", "-q", "-m", "pin")
        git("config", "core.autocrlf", "true")
        path.unlink()
        git("checkout", "--", "openapi.json")
        self.assertEqual(committed.replace(b"\n", b"\r\n"), path.read_bytes(), "the checkout converted it")
        self.assertEqual("", git("status", "--porcelain"), "git reads the converted copy as unmodified")
        pinned = git("rev-parse", "HEAD:openapi.json")
        self.assertNotEqual(pinned, golden_reach_search.git_blob(path.read_bytes()))
        self.assertEqual(committed, golden_reach_search.committed_bytes(path))
        self.assertEqual(pinned, golden_reach_search.git_blob(golden_reach_search.committed_bytes(path)))
        untracked = repo / "other.json"
        untracked.write_bytes(b"{}\r\n")
        self.assertEqual(b"{}\r\n", golden_reach_search.committed_bytes(untracked))

    def test_a_result_path_holding_a_space_is_quoted_once(self) -> None:
        url = "https://api.github.com/repositories/1/contents/REST Bindings/openapi.yaml?ref=abc"
        quoted = golden_reach_search._quoted(url)
        self.assertEqual("https://api.github.com/repositories/1/contents/REST%20Bindings/openapi.yaml?ref=abc", quoted)
        self.assertEqual(quoted, golden_reach_search._quoted(quoted))

    def test_filing_a_source_s_records_again_never_repeats_a_row(self) -> None:
        """The records a probe files on top of a walk's, read back from disk once each."""
        directory = tempfile.TemporaryDirectory(prefix="golden-reach-search-evidence-")
        self.addCleanup(directory.cleanup)
        original = golden_reach_search.EVIDENCE
        golden_reach_search.EVIDENCE = Path(directory.name)
        self.addCleanup(setattr, golden_reach_search, "EVIDENCE", original)
        walk = [
            {"key": "k", "kind": "walk", "subject": "t@" + "0" * 40, "result": "2", "file": "enumeration.tsv.gz"},
            {"key": "k", "kind": "document", "subject": "a.yaml", "result": "census 1", "file": "enumeration.tsv.gz"},
        ]
        golden_reach_search.write_records("jentic", {"k"}, walk)
        golden_reach_search.file_probes(
            "jentic", "k", [{"key": "k", "candidate": "a.yaml", "status": "generated", "reached": ["site"]}]
        )
        golden_reach_search.file_probes(
            "jentic", "k", [{"key": "k", "candidate": "a.yaml", "status": "generated", "reached": ["site"]}]
        )
        rows = golden_reach_search.read_records("jentic")
        self.assertEqual(2, len(rows), "probing names no candidate; screening does")
        # Filing is the step under test here, so the same screen row is filed twice.
        screen = {
            "licence": "passed",
            "ref": "passed",
            "fern": "failed: Fern check reports 1 error",
            "gap_keys": "",
            "evidence": "",
            "declined": "",
            "registered": "",
        }
        golden_reach_search.file_screen("jentic", "k", "a.yaml", screen)
        golden_reach_search.file_screen("jentic", "k", "a.yaml", screen)
        rows = golden_reach_search.read_records("jentic")
        self.assertEqual(6, len(rows), rows)
        self.assertEqual(
            [("candidate", "census 1")], [(r["kind"], r["result"]) for r in rows if r["kind"] == "candidate"]
        )

    def test_a_row_naming_its_witness_by_fixture_is_read_with_its_predicate(self) -> None:
        self.assertEqual(
            ("predicate:media-type-key-parameters",),
            golden_reach_search.selectors_of("media-type-key-parameters"),
        )
        self.assertEqual(("schema.anyOf>schema.oneOf",), golden_reach_search.selectors_of("anyof-oneof-variant"))


class UnreadableReasonTests(unittest.TestCase):
    """An unreadable document's status names it and keeps the census's whole reason."""

    def test_a_parse_refusal_names_the_document_and_its_line_not_the_local_copy(self) -> None:
        import hashlib

        with tempfile.TemporaryDirectory() as scratch:
            local = Path(scratch) / ("deep/" * 12) / "openapi.yaml"
            local.parent.mkdir(parents=True)
            local.write_text("openapi: 3.0.0\ninfo:\n  title: !!str tagged\n", encoding="utf-8", newline="\n")
            digest = hashlib.sha256(local.read_bytes()).hexdigest()
            result = golden_reach_search._census_one(
                (str(local), digest, "yaml/Pinned-v1.yaml", (("k", ("schema.oneOf",)),), 60)
            )
        status = result["status"]
        self.assertTrue(status.startswith("unreadable: DocumentError: yaml/Pinned-v1.yaml: line 3: "), status)
        self.assertIn("YAML tags are not supported", status)
        self.assertNotIn(scratch, status)

    @unittest.skipUnless(hasattr(__import__("signal"), "SIGALRM"), "no SIGALRM on this platform")
    def test_a_census_past_the_walk_limit_is_recorded_unreadable_with_that_reason(self) -> None:
        """One document's census cannot hold a walk up: it is cut off and named."""
        import hashlib
        import time

        with tempfile.TemporaryDirectory() as scratch:
            local = Path(scratch) / "openapi.yaml"
            local.write_text(
                "openapi: 3.0.0\ninfo: {title: t, version: '1'}\npaths: {}\n", encoding="utf-8", newline="\n"
            )
            digest = hashlib.sha256(local.read_bytes()).hexdigest()
            census = golden_reach_search.CENSUS.census_document
            golden_reach_search.CENSUS.census_document = lambda *_args, **_kwargs: time.sleep(5)
            try:
                started = time.monotonic()
                result = golden_reach_search._census_one(
                    (str(local), digest, "slow.yaml", (("k", ("schema.oneOf",)),), 1)
                )
                elapsed = time.monotonic() - started
            finally:
                golden_reach_search.CENSUS.census_document = census
        self.assertEqual({"status": "unreadable: census exceeded 1s", "matched_keys": ""}, result)
        self.assertLess(elapsed, 4)


class MeasurementInputTests(unittest.TestCase):
    """A missing or malformed measurement or record names the step that makes it."""

    def test_a_measurement_with_no_provenance_names_the_recipe(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            with self.assertRaises(SystemExit) as refused:
                golden_reach.measured_commit(Path(scratch))
            self.assertIn("just census-repin", str(refused.exception))
            (Path(scratch) / "provenance.json").write_text('{"commit": "main"}', encoding="utf-8", newline="\n")
            with self.assertRaises(SystemExit) as refused:
                golden_reach.measured_commit(Path(scratch))
            self.assertIn("not a commit", str(refused.exception))
            commit = "a" * 40
            (Path(scratch) / "provenance.json").write_text(
                json.dumps({"commit": commit}), encoding="utf-8", newline="\n"
            )
            self.assertEqual(commit, golden_reach.measured_commit(Path(scratch)))

    def test_a_tree_that_differs_from_head_is_not_measured(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", scratch]
            subprocess.run([*git, "init", "-q"], check=True)
            (root / "ir.rs").write_text("fn a() {}\n", encoding="utf-8", newline="\n")
            subprocess.run([*git, "add", "ir.rs"], check=True)
            subprocess.run([*git, "commit", "-q", "-m", "base"], check=True)
            (root / "ir.rs").write_text("fn b() {}\n", encoding="utf-8", newline="\n")
            with self.assertRaises(SystemExit) as refused:
                golden_reach.measure(argparse.Namespace(repo_root=root, out=root / "out", tests=None))
            self.assertIn("ir.rs", str(refused.exception))
            self.assertIn("commit them first", str(refused.exception))
            self.assertFalse((root / "out").exists())

    def test_a_golden_test_runs_alone_from_the_e2e_crates_directory(self) -> None:
        """The measured run is launched from where cargo runs the e2e binary.

        A real child stands in for the instrumented e2e binary and reports the
        directory and arguments it was started with; the tooling's `[tool.ruff]`
        at the root must not reach the crozier a golden spawns (`RealRuffTests`
        in surface-reach drives the pinned ruff to show why).
        """
        report = "import json, os, sys; print(json.dumps([os.getcwd(), sys.argv[1:]]))"
        run = golden_reach.run_golden_test(
            [sys.executable, "-c", report], "petstore_matches_fern_output", REPO, dict(os.environ)
        )
        self.assertEqual(0, run.returncode, run.stderr)
        cwd, argv = json.loads(run.stdout)
        self.assertEqual((REPO / "crates" / "crozier-e2e").resolve(), Path(cwd).resolve())
        self.assertEqual(["--exact", "petstore_matches_fern_output", "--test-threads", "1", "--quiet"], argv)

    def test_a_tests_filter_that_is_no_regex_is_refused_before_anything_builds(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            with self.assertRaises(SystemExit) as refused:
                golden_reach.main(
                    ["--repo-root", scratch, "--out", str(Path(scratch) / "out"), "measure", "--tests", "golden_(("]
                )
            self.assertIn("--tests 'golden_((' is not a regex", str(refused.exception))
            self.assertFalse((Path(scratch) / "out").exists())

    def test_a_records_file_with_another_header_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            evidence = golden_reach_search.EVIDENCE
            golden_reach_search.EVIDENCE = Path(scratch)
            self.addCleanup(setattr, golden_reach_search, "EVIDENCE", evidence)
            (Path(scratch) / "jentic").mkdir()
            (Path(scratch) / "jentic" / "records.tsv").write_text(
                "key\tsubject\nk\tx\n", encoding="utf-8", newline="\n"
            )
            with self.assertRaises(SystemExit) as refused:
                golden_reach_search.read_records("jentic")
            self.assertIn("not ['key', 'kind', 'subject', 'result', 'file']", str(refused.exception))

    def scratch_evidence(self) -> Path:
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        evidence = golden_reach_search.EVIDENCE
        golden_reach_search.EVIDENCE = Path(scratch.name)
        self.addCleanup(setattr, golden_reach_search, "EVIDENCE", evidence)
        (Path(scratch.name) / "jentic").mkdir()
        return Path(scratch.name) / "jentic"

    def test_a_records_row_of_the_wrong_width_is_refused(self) -> None:
        source = self.scratch_evidence()
        header = "key\tkind\tsubject\tresult\tfile\n"
        for label, row in (("short", "k\tdocument\ta.yaml\tread\n"), ("long", "k\tdocument\ta.yaml\tread\tf\textra\n")):
            with self.subTest(label):
                (source / "records.tsv").write_text(header + row, encoding="utf-8")
                with self.assertRaises(SystemExit) as refused:
                    golden_reach_search.read_records("jentic")
                self.assertIn("records.tsv:2 has", str(refused.exception))
                self.assertIn("where its header names 5", str(refused.exception))

    def test_a_fallback_row_that_is_not_a_complete_distinct_digest_is_refused(self) -> None:
        source = self.scratch_evidence()
        header = "\t".join(golden_reach_search.FALLBACK_FIELDS) + "\n"
        digest = "a" * 64
        for label, rows, message in (
            ("short", f"a.yaml\t{digest}\n", "has 2 cell(s) where its header names 3"),
            ("empty", f"a.yaml\t{digest}\t\n", ":2 has an empty cell"),
            ("digest", "a.yaml\tnot-a-digest\truamel\n", "`sha256` 'not-a-digest', not a SHA-256 digest"),
            ("duplicate", f"a.yaml\t{digest}\truamel\na.yaml\t{digest}\truamel\n", ":3 names a.yaml a second time"),
        ):
            with self.subTest(label):
                (source / golden_reach_search.FALLBACK_FILE).write_text(header + rows, encoding="utf-8")
                with self.assertRaises(SystemExit) as refused:
                    golden_reach_search.read_fallback("jentic")
                self.assertIn(message, str(refused.exception))
                self.assertIn("recensus --source jentic", str(refused.exception))

    def test_a_probe_row_of_the_wrong_shape_is_refused(self) -> None:
        source = self.scratch_evidence()
        good = {"key": "k", "candidate": "a.yaml", "status": "generated", "reached": ["src/ir.rs::f"]}
        for label, row, message in (
            ("string reached", {**good, "reached": "src/ir.rs::f"}, "`reached` 'src/ir.rs::f', not a list of strings"),
            ("non-string site", {**good, "reached": [1]}, "`reached` [1], not a list of strings"),
            ("numeric status", {**good, "status": 0}, "`status` 0, not a str"),
            ("numeric candidate", {**good, "candidate": 7}, "`candidate` 7, not a str"),
        ):
            with self.subTest(label):
                (source / "probe.jsonl").write_text(json.dumps(good) + "\n" + json.dumps(row) + "\n", encoding="utf-8")
                with self.assertRaises(SystemExit) as refused:
                    golden_reach_search.read_probes("jentic")
                self.assertIn(f"probe.jsonl:2 has {message}", str(refused.exception))
        (source / "probe.jsonl").write_text(json.dumps(good) + "\n", encoding="utf-8")
        self.assertEqual([good], golden_reach_search.read_probes("jentic"))

    def test_a_ledger_row_with_a_field_missing_or_a_count_garbled_is_refused(self) -> None:
        committed = golden_reach.LEDGER.read_text(encoding="utf-8").splitlines()
        row = committed[2].split("\t")
        for label, broken in (("short", "\t".join(row[:-1])), ("garbled", "\t".join(["first", *row[1:]]))):
            with self.subTest(label), tempfile.TemporaryDirectory() as scratch:
                ledger = Path(scratch) / "golden-reach.tsv"
                ledger.write_text("\n".join([*committed[:2], broken]) + "\n", encoding="utf-8", newline="\n")
                with self.assertRaises(SystemExit) as refused:
                    golden_reach.read_ledger(ledger)
                self.assertIn(f"{ledger}:3", str(refused.exception))
                self.assertIn("just census-repin", str(refused.exception))

    def test_an_enumeration_of_another_shape_is_refused_by_every_reader(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "enumeration.tsv.gz"
            header = "\t".join(golden_reach_search.WALK_FIELDS)
            for label, text, message in (
                ("another header", "walk\tdocument\n", "has header ['walk', 'document']"),
                ("a short row", header + "\nw\ta.yaml\tabc\n", ":2 has another number of cells"),
                ("a long row", header + "\nw\ta.yaml\tabc\td\tk\treadable\textra\n", ":2 has another number of cells"),
                ("no document", header + "\nw\t\tabc\td\tk\treadable\n", ":2 names no walk or no document"),
            ):
                with self.subTest(label):
                    with gzip.open(path, "wt", encoding="utf-8") as handle:
                        handle.write(text)
                    with self.assertRaises(SystemExit) as refused:
                        golden_reach_search.earlier_matches(path, set())
                    self.assertIn(message, str(refused.exception))
                    self.assertIn("restore it from git", str(refused.exception))

    def test_a_probe_reads_only_a_coverage_export_of_the_reporters_shape(self) -> None:
        """`executed_regions` keeps the executed code regions of the named files, and
        refuses an export whose records are not llvm-cov's, as the reporter does."""
        with tempfile.TemporaryDirectory() as scratch:
            export = Path(scratch) / "export.json"
            ir = str(REPO / "src" / "ir.rs")

            def write(regions: list) -> None:
                export.write_text(
                    json.dumps(
                        {
                            "type": "llvm.coverage.json.export",
                            "version": "2.0.1",
                            "data": [{"files": [], "functions": [{"filenames": [ir], "regions": regions}]}],
                        }
                    ),
                    encoding="utf-8",
                )

            write([[1, 1, 2, 2, 3, 0, 0, 0], [5, 1, 6, 2, 0, 0, 0, 0], [7, 1, 8, 2, 4, 0, 0, 2]])
            self.assertEqual({"src/ir.rs": {(1, 1, 2, 2)}}, golden_reach_search.executed_regions(export, {"src/ir.rs"}))
            self.assertEqual({}, golden_reach_search.executed_regions(export, {"src/emit.rs"}))
            for label, regions in (
                ("string count", [[1, 1, 2, 2, "3", 0, 0, 0]]),
                ("short region", [[1, 1, 2, 2, 3]]),
                ("file index out of range", [[1, 1, 2, 2, 3, 4, 0, 0]]),
            ):
                with self.subTest(label):
                    write(regions)
                    with self.assertRaises(SystemExit) as refused:
                        golden_reach_search.executed_regions(export, {"src/ir.rs"})
                    self.assertIn(str(export), str(refused.exception))

    def test_a_measurement_or_census_of_another_shape_is_refused_with_the_recipe(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            regions = Path(scratch) / "universe.json"
            census = Path(scratch) / "census.json"
            for path, text, load in (
                (regions, '{"src/ir.rs": [[1, 2, 3]]}', golden_reach.load_regions),
                (regions, "[]", golden_reach.load_regions),
                (regions, '{"src/ir.rs": [[true, 2, 3, 4]]}', golden_reach.load_regions),
                (regions, '{"src/ir.rs": [[1, -2, 3, 4]]}', golden_reach.load_regions),
                (regions, '{"src/ir.rs": [[0, 2, 3, 4]]}', golden_reach.load_regions),
                (regions, '{"src/ir.rs": [[5, 2, 3, 4]]}', golden_reach.load_regions),
                (regions, '{"src/ir.rs": [[3, 9, 3, 4]]}', golden_reach.load_regions),
                (census, '{"sources": []}', golden_reach.load_census),
                (census, '{"sources": [], "rows": [{"selector": "schema.oneOf"}]}', golden_reach.load_census),
                (census, '{"sources": [{"fixture": 7}], "rows": []}', golden_reach.load_census),
                (
                    census,
                    '{"sources": [], "rows": [{"selector": ["schema.oneOf"], "fixture": "f", "count": 1}]}',
                    golden_reach.load_census,
                ),
                (
                    census,
                    '{"sources": [], "rows": [{"selector": "schema.oneOf", "fixture": null, "count": 1}]}',
                    golden_reach.load_census,
                ),
                (
                    census,
                    '{"sources": [], "rows": [{"selector": "schema.oneOf", "fixture": "f", "count": "2"}]}',
                    golden_reach.load_census,
                ),
                (
                    census,
                    '{"sources": [], "rows": [{"selector": "schema.oneOf", "fixture": "f", "count": -1}]}',
                    golden_reach.load_census,
                ),
                (
                    census,
                    '{"sources": [], "rows": [{"selector": "schema.oneOf", "fixture": "f", "count": true}]}',
                    golden_reach.load_census,
                ),
            ):
                with self.subTest(text):
                    path.write_text(text, encoding="utf-8", newline="\n")
                    with self.assertRaises(SystemExit) as refused:
                        load(path)
                    self.assertIn(str(path), str(refused.exception))
                    self.assertIn("run `just census-repin`", str(refused.exception))
            regions.write_text('{"src/ir.rs": [[1, 2, 3, 4]]}', encoding="utf-8", newline="\n")
            self.assertEqual({"src/ir.rs": {(1, 2, 3, 4)}}, golden_reach.load_regions(regions))
            accepted = {
                "sources": [{"fixture": "f"}],
                "rows": [{"selector": "schema.oneOf", "fixture": "f", "count": 0}],
            }
            census.write_text(json.dumps(accepted), encoding="utf-8")
            self.assertEqual(accepted, golden_reach.load_census(census))

    def test_a_hand_off_file_missing_a_column_is_refused_by_name(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            handoff = Path(scratch) / "handoff.tsv"
            handoff.write_text(
                "golden_key\tcandidate_url\nk\thttps://example.test/a.json\n", encoding="utf-8", newline="\n"
            )
            with self.assertRaises(SystemExit) as refused:
                golden_reach_search.read_tsv(handoff, golden_reach_search.HANDOFF_FIELDS, "restore it from git")
            self.assertIn("'unreached_site'", str(refused.exception))
            self.assertIn("restore it from git", str(refused.exception))

    def test_a_tab_separated_row_the_header_does_not_describe_is_refused_by_line(self) -> None:
        """A short row would hand its missing columns on as None; a long one would drop cells."""
        with tempfile.TemporaryDirectory() as scratch:
            queries = Path(scratch) / "queries.tsv"
            for label, row in (
                ("short", "anyof-oneof-variant\tsourcegraph"),
                ("long", "anyof-oneof-variant\tsourcegraph\toneOf\textra"),
            ):
                with self.subTest(label):
                    queries.write_text(f"key\tsource\tphrasing\nk\tsourcegraph\tanyOf\n{row}\n", encoding="utf-8")
                    with self.assertRaises(SystemExit) as refused:
                        golden_reach_search.read_tsv(queries, ("key", "source", "phrasing"), "restore it from git")
                    self.assertIn(f"{queries}:3 has", str(refused.exception))
                    self.assertIn("where its header names 3 — restore it from git", str(refused.exception))
            queries.write_text("key\tsource\tphrasing\nk\tsourcegraph\t\n", encoding="utf-8")
            self.assertEqual(
                [{"key": "k", "source": "sourcegraph", "phrasing": ""}],
                golden_reach_search.read_tsv(queries, ("key", "source", "phrasing"), "restore it from git"),
            )

    def test_every_committed_hand_off_is_disposed_of_in_its_arm_search_record(self) -> None:
        evidence = REPO / "docs" / "openapi-surface" / "golden-reach-witnesses"
        rows = golden_reach_search.read_tsv(
            evidence / "handoff.tsv", golden_reach_search.HANDOFF_FIELDS, "restore it from git"
        )
        self.assertTrue(rows)
        with mock.patch.object(golden_reach_search, "EVIDENCE", evidence):
            for row in rows:
                with self.subTest(candidate=row["candidate_url"]):
                    self.assertRegex(row["disposition"], r"^(registered|byte-identical|rejected): \S")
                    path = evidence / "searches" / f"{row['golden_key']}.md"
                    record = path.read_text(encoding="utf-8")
                    build = golden_reach_search.record_build(record, path)
                    rendered = [
                        line
                        for line in golden_reach_search._dispositions(row["golden_key"], build)
                        if row["candidate_url"] in line
                    ]
                    self.assertEqual(1, len(rendered))
                    self.assertTrue(rendered[0].endswith(f" — disposition: {row['disposition']}"))
                    self.assertIn(rendered[0] + "\n", record)


class FernRescreenVerdictTests(unittest.TestCase):
    """A re-screen's row read as Fern's verdict: its exit status and the first thing Fern printed."""

    # fern check (CLI 5.67.1) over APIs.guru's drchrono.com v4 (Hunt Valley), as printed.
    CHECK = (
        "Warnings for generators.yml:\n"
        "::warning::Warnings for generators.yml:\n"
        '\tUsing "api.path" is deprecated. Please use "api.specs[].openapi" or "api.specs[].asyncapi" instead.\n'
        "[sdk] 54 errors\n"
        "    [error]\n"
        "        path: __package__.yml -> types -> AppointmentVitalsSmokingStatus\n"
        '        issue: Enum value 449868002 is not suitable for code generation; add a "name" property\n'
        "\n"
        "Found 54 errors and 0 warnings in 0.008 seconds.\n"
        "::error::Found 54 errors and 0 warnings in 0.008 seconds.\n"
    )

    def row(self, **fields: object) -> dict[str, object]:
        return {"sha256": "0" * 64, "check_exit": "1", "check_diagnostic": "", **fields}

    def test_a_check_refusal_quotes_its_count_and_first_issue_without_timing_or_a_semicolon(self) -> None:
        diagnostic = golden_reach_search.fern_diagnostic(self.CHECK)
        self.assertEqual(
            "Found 54 errors and 0 warnings. First: Enum value 449868002 is not suitable for "
            'code generation, add a "name" property',
            diagnostic,
        )
        verdict = golden_reach_search.fern_verdict(self.row(check_diagnostic=diagnostic))
        self.assertEqual(f"failed: {golden_reach_search.fern_label()} fern check exit 1: {diagnostic}", verdict)
        # A screen cell quotes each result in backticks and joins them with `; `.
        self.assertNotIn("; ", verdict)
        self.assertNotIn("`", verdict)
        self.assertNotIn("`", golden_reach_search.fern_diagnostic("issue: the `x-fern-enum` extension"))

    def test_only_a_generation_settles_a_document_fern_check_accepts(self) -> None:
        clean = self.row(
            check_exit="0", generate_exit="0", generate_python_files=95, generate_diagnostic="Found 0 errors"
        )
        self.assertEqual("passed", golden_reach_search.fern_verdict(clean))
        unparsed = dict(
            clean,
            generate_python_files=35,
            generate_diagnostic=("[api]: python-sdk Unexpected error: Failed to resolve schema reference: PhoneNumber"),
        )
        self.assertTrue(
            golden_reach_search.fern_verdict(unparsed).startswith(
                f"failed: {golden_reach_search.fern_label()} fern generate exit 0 over an unparsed document, "
                "35 Python files: [api]: python-sdk Unexpected error"
            )
        )
        crashed = dict(clean, generate_exit="1", generate_diagnostic="ParseError: bad input")
        self.assertEqual(
            f"failed: {golden_reach_search.fern_label()} fern generate exit 1 after fern check "
            "exit 0: ParseError: bad input",
            golden_reach_search.fern_verdict(crashed),
        )

    def test_the_screen_workspace_is_generate_fern_fixtures_at_the_corpus_pins(self) -> None:
        """The pins come from the goldens' provenance; the workspace is the fixture script's own."""
        script = (REPO / "tools" / "fern-goldens" / "generate-fern-fixture.sh").read_text(encoding="utf-8")
        certified = json.loads((REPO / "assets" / "scaffolding" / "metadata.json").read_text(encoding="utf-8"))
        cli, name, version, _config = golden_reach_search.corpus_fern_pins()
        self.assertEqual(
            (certified["cliVersion"], certified["generatorName"], certified["generatorVersion"]), (cli, name, version)
        )
        self.assertEqual(f"Fern CLI {cli} / python-sdk {version}", golden_reach_search.fern_label())
        # The script's CLI default is the certified pair's, read from the same record.
        self.assertIn('FERN_CLI_VERSION="$(certified_fern_pair_field cliVersion "$repo_root")"', script)
        heredoc = re.search(r'cat > "\$workdir/fern/generators\.yml" <<YAML\n(.*?)\nYAML\n', script, re.S)
        self.assertIsNotNone(heredoc, "generate-fern-fixture.sh no longer writes generators.yml from a heredoc")
        assert heredoc is not None
        body = heredoc.group(1)
        # The blocks are the script's defaults: an `expected/` golden's
        # python_enums enum type, with no extra-fields or default-max-retries setting.
        for variable, value in (
            ("api_path", "openapi/openapi.yml"),
            ("FERN_PYTHON_VERSION", version),
            ("audiences_block", ""),
            ("client_class_name_block", ""),
            ("default_max_retries_block", ""),
            ("pydantic_config_block", "          pydantic_config:\n            enum_type: python_enums\n"),
        ):
            body = body.replace("${" + variable + "}", value)
        self.assertNotIn("${", body, "a heredoc variable this check does not fill")
        expected = [line for line in body.splitlines() if line.strip() and not line.lstrip().startswith("#")]
        config, generators = golden_reach_search.fern_workspace_files()
        self.assertEqual(expected, generators.splitlines())
        self.assertEqual({"organization": "fern", "version": cli}, json.loads(config))

    def test_a_run_that_timed_out_settles_nothing(self) -> None:
        self.assertIsNone(golden_reach_search.fern_verdict(self.row(check_exit="timeout")))
        self.assertIsNone(golden_reach_search.fern_verdict(self.row(check_exit="0", generate_exit="timeout")))


class ArmSearchOutcomeTests(unittest.TestCase):
    """A search reads `exhausted` only when nothing is outstanding on a build `src/` still matches."""

    SETTLED: ClassVar = {
        "declarers": 3,
        "unreadable": 0,
        "probed": 3,
        "timeouts": 0,
        "unprofiled": 0,
        "failed": 0,
        "reaching": 0,
        "screened": 0,
        "historical": 0,
        "passing": 0,
    }

    def test_a_settled_search_on_an_unmoved_src_is_exhausted(self) -> None:
        self.assertEqual("exhausted", golden_reach_search._outcome({"jentic": dict(self.SETTLED)}))

    def test_every_kind_of_outstanding_declarer_keeps_the_search_incomplete(self) -> None:
        for field, value in (("probed", 2), ("timeouts", 1), ("unprofiled", 1), ("unreadable", 1), ("historical", 1)):
            with self.subTest(field=field):
                tally = dict(self.SETTLED, **{field: value})
                self.assertEqual(1, golden_reach_search._outstanding(tally))
                self.assertEqual("search-incomplete", golden_reach_search._outcome({"jentic": tally}))

    def test_a_moved_src_keeps_even_a_settled_search_incomplete(self) -> None:
        self.assertEqual(
            "search-incomplete",
            golden_reach_search._outcome({"jentic": dict(self.SETTLED)}, src_moved=True),
        )

    def test_a_build_this_checkout_lacks_is_refused_with_the_measurement_to_run(self) -> None:
        head = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True, check=True, encoding="utf-8"
        ).stdout.strip()
        golden_reach_search.src_moved_since(head)
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.src_moved_since("0" * 40)
        self.assertIn("just golden-reach", str(refused.exception))

    def test_only_a_change_to_compiled_src_content_moves_a_build(self) -> None:
        """`src/`'s Nx metadata is no build input; Rust source content is.

        Real git over a scratch history: commits that edit only `src/AGENTS.md`
        or `src/project.json` leave the build current and the content identity
        unchanged, a `.rs` edit moves both, and restoring the build's bytes in a
        later commit restores both, since content is compared and never history.
        """
        repo, git, commit = scratch_history(self)
        build = commit("src/lib.rs", "pub fn a() {}\n")
        commit("src/AGENTS.md", "# src\n")
        commit("src/project.json", "{}\n")
        with mock.patch.object(golden_reach_search, "REPO", repo):
            measured = golden_reach_search.src_content_identity()
            self.assertRegex(measured, r"^sha256:[0-9a-f]{64}$")
            self.assertFalse(golden_reach_search.src_moved_since(build))
            commit("src/lib.rs", "pub fn b() {}\n")
            commit("src/project.json", '{"name": "crozier"}\n')
            self.assertTrue(golden_reach_search.src_moved_since(build))
            self.assertNotEqual(measured, golden_reach_search.src_content_identity())
            commit("src/lib.rs", "pub fn a() {}\n")
            self.assertFalse(golden_reach_search.src_moved_since(build))
            self.assertEqual(measured, golden_reach_search.src_content_identity())


def scratch_history(case: unittest.TestCase) -> tuple[Path, Callable[..., str], Callable[[str, str], str]]:
    """A scratch git repository, with `git(*argv)` and `commit(path, text)` over it."""
    directory = tempfile.TemporaryDirectory(prefix="golden-reach-search-src-")
    case.addCleanup(directory.cleanup)
    repo = Path(directory.name)

    def git(*argv: str) -> str:
        return subprocess.run(
            ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *argv],
            capture_output=True,
            text=True,
            check=True,
            encoding="utf-8",
        ).stdout.strip()

    def commit(path: str, text: str) -> str:
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(text, encoding="utf-8", newline="\n")
        git("add", path)
        git("commit", "-q", "-m", path)
        return git("rev-parse", "HEAD")

    git("init", "-q", "-b", "main")
    return repo, git, commit


class _StageScratch(unittest.TestCase):
    """A scratch evidence tree for the arm search's stages, and three pinned documents.

    The evidence directories are redirected to it; the site table, the reach
    ledger and the census engine are the repository's own.
    """

    KEY = "anyof-oneof-variant"
    DECLARING = """\
        openapi: 3.0.3
        info: {title: declaring, version: "1"}
        paths: {}
        components:
          schemas:
            Pet:
              anyOf:
                - oneOf: [{type: string}, {type: integer}]
                - type: boolean
        """
    PLAIN = """\
        openapi: 3.0.3
        info: {title: plain, version: "1"}
        paths: {}
        components: {schemas: {Pet: {type: string}}}
        """
    # A YAML tag: the stdlib census reader refuses it by name on line 3, and the
    # pinned YAML 1.2 parser reads it.
    UNREADABLE = "openapi: 3.0.0\ninfo:\n  title: !!str tagged\n"
    REVISION = "e" * 40

    def setUp(self) -> None:
        scratch = tempfile.TemporaryDirectory(prefix="golden-reach-search-stage-")
        self.addCleanup(scratch.cleanup)
        self.scratch = Path(scratch.name)
        self.head = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True, check=True, encoding="utf-8"
        ).stdout.strip()
        measurement = self.scratch / "measurement"
        measurement.mkdir()
        (measurement / "provenance.json").write_text(json.dumps({"commit": self.head}), encoding="utf-8", newline="\n")
        surface = self.scratch / "surface"
        for module, name, value in (
            (golden_reach_search, "SURFACE", surface),
            (golden_reach_search, "EVIDENCE", surface / "golden-reach-witnesses"),
            (golden_reach_search, "OUTSTANDING", surface / "golden-reach-witnesses" / "outstanding.tsv"),
            (golden_reach_search, "CACHE", self.scratch / "cache"),
            (golden_reach_search.REACH, "DEFAULT_OUT", measurement),
        ):
            self.addCleanup(setattr, module, name, getattr(module, name))
            setattr(module, name, value)
        self.fern_log = self.scratch / "fern.log"
        self.root = self.scratch / "jentic"
        manifest = ["walk\tdocument\trevision\tsha256"]
        for name, text in (("a.yaml", self.DECLARING), ("b.yaml", self.PLAIN), ("c.yaml", self.UNREADABLE)):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(textwrap.dedent(text), encoding="utf-8", newline="\n")
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            manifest.append(f"jentic/jentic-public-apis\t{name}\t{self.REVISION}\t{digest}")
        shared = surface / "witness-search-jentic"
        shared.mkdir(parents=True)
        (shared / "acquisition-manifest.tsv").write_text("\n".join(manifest) + "\n", encoding="utf-8", newline="\n")

    # Fern's own CLI resolves its pinned version over the network and generates in
    # Docker, so an offline test runs the screening stage against an executable `fern`
    # on PATH: FERN_STUB picks what it does, and each call is logged.
    FERN = """\
        import json, os, pathlib, sys, time
        with open(os.environ["FERN_STUB_LOG"], "a", encoding="utf-8", newline="\\n") as log:
            log.write(json.dumps({"argv": sys.argv[1:], "config": json.loads(pathlib.Path("fern.config.json").read_text(encoding="utf-8")),
                                  "document": pathlib.Path("openapi/openapi.yml").read_text(encoding="utf-8")}) + "\\n")
        mode = os.environ["FERN_STUB"]
        if mode == "hang":
            time.sleep(30)
        if mode == "refuse":
            print("::group::check")
            print("Found 1 error in 0.42 seconds.")
            print("issue: the `x-fern-enum` extension is missing; add it")
            sys.exit(1)
        if sys.argv[1] == "generate":
            package = pathlib.Path(sys.argv[sys.argv.index("--output") + 1]) / "fern-python-sdk"
            package.mkdir(parents=True)
            (package / "client.py").write_text("class Client: ...\\n", encoding="utf-8", newline="\\n")
        """

    def fern(self, mode: str) -> contextlib.AbstractContextManager[object]:
        """`fern` on PATH as the stub, doing `mode`; each call is logged to `self.fern_log`."""
        if os.name == "nt":
            self.skipTest("Windows resolves a bare `fern` only as fern.exe, which a script cannot stand in for")
        fake_bin = self.scratch / "fake-bin"
        if not fake_bin.is_dir():
            fake_bin.mkdir()
            (fake_bin / "fern").write_text(
                f"#!{sys.executable}\n" + textwrap.dedent(self.FERN), encoding="utf-8", newline="\n"
            )
            os.chmod(fake_bin / "fern", 0o755)
            self.fern_log.touch()
        return mock.patch.dict(
            os.environ,
            {
                "PATH": f"{fake_bin}{os.pathsep}{os.environ['PATH']}",
                "FERN_STUB": mode,
                "FERN_STUB_LOG": str(self.fern_log),
            },
        )

    def measured(
        self,
        fern: str = "pass",
        licence: bytes | None = b"MIT License\n\nCopyright (c) the publisher\n",
        document: str = "a.yaml",
    ) -> str:
        """A record the measured stage takes over a pinned document, served in-process at its commit.

        The stage itself runs — the ref read, the licence reading, the stub `fern`
        where both pass — so the record is what `screen --measured` is handed.
        """
        data = (self.root / document).read_bytes()

        def fetch(url: str, _subject: str) -> tuple[int, bytes]:
            if url.endswith(f"/{self.REVISION}/{document}"):
                return 200, data
            if licence is not None and url.endswith(f"/{self.REVISION}/LICENSE"):
                return 200, licence
            return 404, b""

        directory = golden_reach_search.EVIDENCE / "jentic"
        with self.fern(fern) if licence is not None else contextlib.nullcontext():
            record = golden_reach_search.SCREEN.measure(
                repository="jentic/jentic-public-apis",
                commit=self.REVISION,
                path=document,
                fetch=fetch,
                raw_base="http://127.0.0.1:9",
                logs=directory / "screens",
                base=directory,
                expected_sha256=hashlib.sha256(data).hexdigest(),
                timeout=30,
            )
        path = self.scratch / f"measured-{len(list(self.scratch.glob('measured-*.json')))}.json"
        path.write_text(json.dumps(record), encoding="utf-8", newline="\n")
        return str(path)

    def historical_screen(
        self, licence: str = "passed", ref: str = "passed", fern: str = "passed", **disposition: str
    ) -> None:
        """A screen row as one filed before the measured stage stands committed: outcomes, no record."""
        golden_reach_search.file_screen(
            "jentic",
            self.KEY,
            "a.yaml",
            {
                "licence": licence,
                "ref": ref,
                "fern": fern,
                "gap_keys": "",
                "evidence": "screened by hand",
                "declined": disposition.get("declined", ""),
                "registered": disposition.get("registered", ""),
            },
        )


class ArmSearchStageTests(_StageScratch):
    """The `walk`, `screen`, `render` and `probe` stages driven through `main`."""

    def test_probe_publication_preserves_opaque_history_while_replacing_current_rows(self) -> None:
        token = golden_reach_search.INDEX.make_opaque_identity("f" * 32, 81)
        history: dict[str, object] = {
            "key": self.KEY,
            "candidate": f"{token}@{token}",
            "status": "ok",
            "reached": ["historical-arm"],
            "build": self.head[:12],
        }
        current: dict[str, object] = {
            "key": self.KEY,
            "candidate": f"example/metering:flow.yaml@{self.REVISION}",
            "status": "ok",
            "reached": ["current-arm"],
            "build": self.head[:12],
        }
        directory = golden_reach_search.EVIDENCE / "github-code-search"
        directory.mkdir(parents=True)
        path = directory / "probe.jsonl"
        original = (json.dumps(history, sort_keys=True) + "\n").encode("utf-8")
        for stage in ("single", "many"):
            with self.subTest(stage=stage):

                def publish(rows: list[dict[str, object]], stage: str = stage) -> None:
                    if stage == "single":
                        golden_reach_search.file_probes("github-code-search", self.KEY, rows)
                    else:
                        golden_reach_search.file_probes_many("github-code-search", {self.KEY: rows})

                path.write_bytes(original)
                publish([current])
                self.assertEqual([history, current], golden_reach_search.read_probes("github-code-search"))
                publish([history, current])
                self.assertEqual([history, current], golden_reach_search.read_probes("github-code-search"))
                publish([])
                self.assertEqual([history], golden_reach_search.read_probes("github-code-search"))
                self.assertEqual(original, path.read_bytes())
                invalid = original.replace(b":v2:", b":v3:")
                path.write_bytes(invalid)
                with self.assertRaisesRegex(SystemExit, "unsupported opaque identity version v3"):
                    publish([current])
                self.assertEqual(invalid, path.read_bytes())
                path.write_bytes(original)
                publish([])
                self.assertEqual(original, path.read_bytes())

    def walk(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            code = golden_reach_search.main(
                ["walk", "--source", "jentic", "--root", str(self.root), "--key", self.KEY, "--jobs", "1"]
            )
        self.assertEqual(0, code)
        self.assertEqual("golden-reach-search: jentic: 3 documents walked, 1 unreadable\n", printed.getvalue())

    def test_a_walk_records_every_pinned_document_and_the_one_that_declares_the_row(self) -> None:
        self.walk()
        evidence = golden_reach_search.EVIDENCE / "jentic"
        with gzip.open(evidence / "enumeration.tsv.gz", "rt", encoding="utf-8") as handle:
            enumeration = {row["document"]: row for row in csv.DictReader(handle, delimiter="\t")}
        self.assertEqual(self.KEY, enumeration["a.yaml"]["matched_keys"])
        self.assertEqual(("readable", ""), (enumeration["b.yaml"]["status"], enumeration["b.yaml"]["matched_keys"]))
        self.assertTrue(enumeration["c.yaml"]["status"].startswith("unreadable: DocumentError: c.yaml: line 3"))
        records = golden_reach_search.read_records("jentic")
        self.assertEqual(
            [("walk", f"jentic/jentic-public-apis@{self.REVISION}", "3"), ("document", "a.yaml", "census 1")],
            sorted(((r["kind"], r["subject"], r["result"]) for r in records), reverse=True),
        )

    @unittest.skipUnless(
        hasattr(__import__("signal"), "SIGALRM") and "fork" in __import__("multiprocessing").get_all_start_methods(),
        "no SIGALRM or fork start method on this platform",
    )
    def test_a_walk_cuts_off_a_census_past_its_census_timeout(self) -> None:
        """`walk --census-timeout` bounds each document, and names the one it cut off.

        The walk's census runs in worker processes, so the slow census is patched
        in before they fork; the other documents are walked as ever.
        """
        import multiprocessing
        import time

        previous = multiprocessing.get_start_method(allow_none=True)
        multiprocessing.set_start_method("fork", force=True)
        self.addCleanup(multiprocessing.set_start_method, previous, force=True)
        census = golden_reach_search.CENSUS.census_document

        def slow_on_b(parsed, root_path=None):
            if root_path is not None and root_path.name == "b.yaml":
                time.sleep(30)
            return census(parsed, root_path=root_path)

        golden_reach_search.CENSUS.census_document = slow_on_b
        self.addCleanup(setattr, golden_reach_search.CENSUS, "census_document", census)
        started = time.monotonic()
        with contextlib.redirect_stdout(io.StringIO()):
            code = golden_reach_search.main(
                [
                    "walk",
                    "--source",
                    "jentic",
                    "--root",
                    str(self.root),
                    "--key",
                    self.KEY,
                    "--jobs",
                    "1",
                    "--census-timeout",
                    "1",
                ]
            )
        self.assertEqual(0, code)
        self.assertLess(time.monotonic() - started, 25)
        evidence = golden_reach_search.EVIDENCE / "jentic"
        with gzip.open(evidence / "enumeration.tsv.gz", "rt", encoding="utf-8") as handle:
            enumeration = {row["document"]: row for row in csv.DictReader(handle, delimiter="\t")}
        self.assertEqual("unreadable: census exceeded 1s", enumeration["b.yaml"]["status"])
        self.assertEqual(self.KEY, enumeration["a.yaml"]["matched_keys"])
        # `recensus` takes a census cut off by time again, whole, as MongoDB's
        # `v1-deprecated/v1.yaml` needed once the loader stopped being quadratic.
        # `c.yaml` goes, so no fallback parser is needed to walk past it.
        golden_reach_search.CENSUS.census_document = census
        (self.root / "c.yaml").unlink()
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["recensus", "--source", "jentic", "--root", str(self.root)]))
        self.assertIn("1 of 2 documents counted, 0 through", printed.getvalue())
        with gzip.open(evidence / "enumeration.tsv.gz", "rt", encoding="utf-8") as handle:
            enumeration = {row["document"]: row for row in csv.DictReader(handle, delimiter="\t")}
        self.assertEqual(("readable", ""), (enumeration["b.yaml"]["status"], enumeration["b.yaml"]["matched_keys"]))

    def test_a_walk_for_another_key_keeps_the_matches_earlier_walks_recorded(self) -> None:
        """A walk censuses only the keys it is given, and rewrites the whole enumeration.

        The row another key's walk matched keeps that match, so that key's
        `document` record still rests on an enumeration row; walking that key again
        records it once, not twice.
        """
        self.walk()
        evidence = golden_reach_search.EVIDENCE / "jentic"

        def enumeration() -> dict[str, dict[str, str]]:
            with gzip.open(evidence / "enumeration.tsv.gz", "rt", encoding="utf-8") as handle:
                return {row["document"]: row for row in csv.DictReader(handle, delimiter="\t")}

        with contextlib.redirect_stdout(io.StringIO()):
            code = golden_reach_search.main(
                ["walk", "--source", "jentic", "--root", str(self.root), "--key", "format-iri", "--jobs", "1"]
            )
        self.assertEqual(0, code)
        rows = enumeration()
        self.assertEqual(self.KEY, rows["a.yaml"]["matched_keys"])
        self.assertEqual("", rows["b.yaml"]["matched_keys"])
        self.assertTrue(rows["c.yaml"]["status"].startswith("unreadable: "))
        records = {(r["key"], r["kind"], r["subject"], r["result"]) for r in golden_reach_search.read_records("jentic")}
        self.assertIn((self.KEY, "document", "a.yaml", "census 1"), records)
        self.assertIn(("format-iri", "walk", f"jentic/jentic-public-apis@{self.REVISION}", "3"), records)
        self.assertFalse({r for r in records if r[0] == "format-iri" and r[1] == "document"})
        self.walk()
        self.assertEqual(self.KEY, enumeration()["a.yaml"]["matched_keys"])

    def test_a_path_two_trees_pin_unreadable_is_refused_once_per_tree(self) -> None:
        """Two trees pinning one path the census cannot read are two documents to refuse.

        Named by path alone the second copy's refusal overwrote the first, and
        the copy left over read as an outstanding item of every arm search; each
        is filed under its `<walk>:<path>` name, and neither is outstanding.
        """
        manifest = golden_reach_search.SURFACE / "witness-search-jentic" / "acquisition-manifest.tsv"
        other = self.scratch / "other"
        other.mkdir()
        (other / "c.yaml").write_text("openapi: 3.0.0\ninfo: [unclosed\n", encoding="utf-8", newline="\n")
        digest = hashlib.sha256((other / "c.yaml").read_bytes()).hexdigest()
        with manifest.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(f"other-tree\tc.yaml\t{self.REVISION}\t{digest}\n")
        # The walk reads each tree's copy under the one root, so the second copy
        # sits where the listing's path resolves once the first is read.
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    ["walk", "--source", "jentic", "--root", str(self.root), "--key", self.KEY, "--jobs", "1"]
                ),
            )
        unread = golden_reach_search.local_copies("jentic", self.root, fetch=False)
        self.assertEqual({"jentic/jentic-public-apis:c.yaml", "other-tree:c.yaml"}, set(unread))
        if importlib.util.find_spec("ruamel") is None:
            self.skipTest("ruamel.yaml, the YAML 1.2 parser `refuse` reads YAML with, is not installed")
        (self.root / "c.yaml").write_bytes((other / "c.yaml").read_bytes())
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["refuse", "--source", "jentic", "--root", str(self.root)]))
        refused = golden_reach_search.read_refused("jentic")
        self.assertEqual({"other-tree:c.yaml"}, set(refused), "only the copy whose pinned bytes were read is refused")
        self.assertEqual(digest, refused["other-tree:c.yaml"]["sha256"])
        self.assertEqual(
            [("jentic/jentic-public-apis:c.yaml", "unreadable")],
            [
                (document, reason.split(":", 1)[0])
                for document, reason in golden_reach_search._unreadable(self.KEY, "jentic")
            ],
        )

    def test_a_path_two_trees_pin_is_one_declarer_per_tree(self) -> None:
        """The publisher trees pin `openapi.yaml` at the root of several repositories.

        Named by path alone, the copies would be one records row and one probe;
        each is its own declarer, named `<walk>:<path>`, and the declarers a probe
        reads resolve each name to its own copy.
        """
        manifest = golden_reach_search.SURFACE / "witness-search-jentic" / "acquisition-manifest.tsv"
        digest = hashlib.sha256((self.root / "a.yaml").read_bytes()).hexdigest()
        with manifest.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(f"other-tree\ta.yaml\t{self.REVISION}\t{digest}\n")
        with contextlib.redirect_stdout(io.StringIO()):
            code = golden_reach_search.main(
                ["walk", "--source", "jentic", "--root", str(self.root), "--key", self.KEY, "--jobs", "1"]
            )
        self.assertEqual(0, code)
        documents = sorted(r["subject"] for r in golden_reach_search.read_records("jentic") if r["kind"] == "document")
        self.assertEqual(["jentic/jentic-public-apis:a.yaml", "other-tree:a.yaml"], documents)
        self.assertEqual(
            {"jentic/jentic-public-apis:a.yaml", "other-tree:a.yaml"},
            {candidate for candidate, _path in golden_reach_search.declarers("jentic", self.KEY, self.root)},
        )

    def test_a_walk_reads_a_precomputed_census_and_refuses_one_of_another_shape(self) -> None:
        census = self.scratch / "census.jsonl.gz"
        pinned = {
            name: hashlib.sha256((self.root / name).read_bytes()).hexdigest() for name in ("a.yaml", "b.yaml", "c.yaml")
        }
        lines = [
            {
                "document": "a.yaml",
                "sha256": pinned["a.yaml"],
                "sha256_ok": True,
                "openapi": "3.0.3",
                "census": {"schema.anyOf>schema.oneOf": 2},
            },
            {"document": "b.yaml", "sha256": pinned["b.yaml"], "sha256_ok": True, "openapi": "3.0.3", "census": None},
            {"document": "c.yaml", "sha256": pinned["c.yaml"], "sha256_ok": True, "error": "TimeoutError after 60s"},
        ]
        with gzip.open(census, "wt", encoding="utf-8", newline="\n") as handle:
            handle.writelines(json.dumps(line) + "\n" for line in lines)
        argv = [
            "walk",
            "--source",
            "jentic",
            "--root",
            str(self.root),
            "--key",
            self.KEY,
            "--jobs",
            "1",
            "--census",
            str(census),
        ]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(argv))
        records = {(r["kind"], r["subject"]): r["result"] for r in golden_reach_search.read_records("jentic")}
        self.assertEqual("census 2", records[("document", "a.yaml")])
        for label, value in (
            ("string count", {"schema.anyOf>schema.oneOf": "two"}),
            ("boolean count", {"schema.anyOf>schema.oneOf": True}),
            ("negative count", {"schema.anyOf>schema.oneOf": -1}),
            ("a list", []),
            ("false", False),
        ):
            with self.subTest(label):
                with gzip.open(census, "wt", encoding="utf-8", newline="\n") as handle:
                    handle.write(json.dumps({"document": "a.yaml", "census": value}) + "\n")
                with self.assertRaises(SystemExit) as refused:
                    golden_reach_search.main(argv)
                self.assertIn(f"{census}:1", str(refused.exception))
                self.assertIn("take the walk census again", str(refused.exception))

    def test_a_precomputed_census_counts_only_for_the_pinned_bytes_it_affirms_it_read(self) -> None:
        """A row stating no affirmative check of the listing's own bytes is no reading of them.

        One without a boolean `sha256_ok` is refused; one taken over other bytes
        than the listing pins is censused again from the local copy, so its
        stale counts never stand for the document.
        """
        census = self.scratch / "census.jsonl.gz"
        argv = [
            "walk",
            "--source",
            "jentic",
            "--root",
            str(self.root),
            "--key",
            self.KEY,
            "--jobs",
            "1",
            "--census",
            str(census),
        ]
        stale = {
            "document": "a.yaml",
            "sha256": "0" * 64,
            "sha256_ok": True,
            "openapi": "3.0.3",
            "census": {"schema.anyOf>schema.oneOf": 2},
        }
        with gzip.open(census, "wt", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(stale) + "\n")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(argv))
        records = {(r["kind"], r["subject"]): r["result"] for r in golden_reach_search.read_records("jentic")}
        self.assertEqual("census 1", records[("document", "a.yaml")], "the pinned bytes' own census, not the stale 2")
        digest = hashlib.sha256((self.root / "a.yaml").read_bytes()).hexdigest()
        for label, row in (
            (
                "no sha256_ok",
                {
                    "document": "a.yaml",
                    "sha256": digest,
                    "openapi": "3.0.3",
                    "census": {"schema.anyOf>schema.oneOf": 2},
                },
            ),
            (
                "string sha256_ok",
                {
                    "document": "a.yaml",
                    "sha256": digest,
                    "sha256_ok": "yes",
                    "openapi": "3.0.3",
                    "census": {"schema.anyOf>schema.oneOf": 2},
                },
            ),
            (
                "no sha256",
                {
                    "document": "a.yaml",
                    "sha256_ok": True,
                    "openapi": "3.0.3",
                    "census": {"schema.anyOf>schema.oneOf": 2},
                },
            ),
        ):
            with self.subTest(label):
                with gzip.open(census, "wt", encoding="utf-8", newline="\n") as handle:
                    handle.write(json.dumps(row) + "\n")
                with self.assertRaises(SystemExit) as refused:
                    golden_reach_search.main(argv)
                self.assertIn(f"{census}:1", str(refused.exception))
                self.assertIn("boolean `sha256_ok`", str(refused.exception))
                self.assertIn("take the walk census again", str(refused.exception))

    def test_render_writes_one_line_per_declared_source_and_counts_what_is_outstanding(self) -> None:
        self.walk()
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {
                    "key": self.KEY,
                    "candidate": "a.yaml",
                    "status": "generated",
                    "build": self.head[:12],
                    "reached": list(golden_reach_search.unreached_sites(self.KEY)),
                },
            ],
        )
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    [
                        "screen",
                        "--source",
                        "jentic",
                        "--key",
                        self.KEY,
                        "--candidate",
                        "a.yaml",
                        "--measured",
                        self.measured(fern="refuse"),
                    ]
                ),
            )
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        lines = [line for line in record.splitlines() if line.startswith(f"| `{self.KEY}` |")]
        self.assertEqual(
            list(golden_reach_search.DECLARED_SOURCES), [line.split(" | ")[1].strip("`") for line in lines]
        )
        jentic = next(line for line in lines if "| `jentic` |" in line)
        self.assertIn("`search-incomplete`", jentic)
        self.assertIn(f"`jentic/jentic-public-apis` at `{self.REVISION}` → 3 documents", jentic)
        label = golden_reach_search.fern_label()
        self.assertIn(
            "`a.yaml` licence `passed: no info.license, LICENSE at the pinned commit reads as MIT, "
            "which the corpus rule admits` ref `passed: ",
            jentic,
        )
        self.assertIn(
            f" fern `failed: {label} fern check exit 1: Found 1 error. First: the 'x-fern-enum' "
            "extension is missing, add it`",
            jentic,
        )
        # One declarer, probed and reaching the arm and screened; the unreadable
        # document is the one outstanding item.
        self.assertIn("| `jentic` | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 |", record)
        self.assertIn(f"build `{self.head[:12]}` only", record)
        self.assertNotIn("had moved since that build", record)

    def test_outstanding_lists_each_item_a_record_counts_with_its_blocker(self) -> None:
        self.walk()
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["outstanding"]))
        self.assertEqual("golden-reach-search: 2 outstanding item(s) across 1 arm search(es)\n", printed.getvalue())
        with golden_reach_search.OUTSTANDING.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
        build = self.head[:12]
        self.assertEqual(
            [("jentic", "a.yaml", f"unprobed on build {build}"), ("jentic", "c.yaml", "unreadable: DocumentError")],
            [
                (
                    r["source"],
                    r["item"],
                    r["blocker"][: len(f"unprobed on build {build}")]
                    if r["item"] == "a.yaml"
                    else r["blocker"][: len("unreadable: DocumentError")],
                )
                for r in rows
            ],
        )
        self.assertEqual(
            {(self.KEY, build, f"same {golden_reach_search.src_content_identity()}")},
            {(r["key"], r["build"], r["src_content"]) for r in rows},
        )
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        self.assertIn("| `jentic` | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |", record)
        # A probe that timed out stays outstanding, now with its probe's status as the blocker.
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {"key": self.KEY, "candidate": "a.yaml", "status": "timeout after 300s", "build": build, "reached": []},
            ],
        )
        with contextlib.redirect_stdout(io.StringIO()):
            golden_reach_search.main(["outstanding"])
        text = golden_reach_search.OUTSTANDING.read_text(encoding="utf-8")
        self.assertIn(f"a.yaml\tprobe on build {build}: timeout after 300s\t", text)
        (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").write_text(
            "# no build\n", encoding="utf-8", newline="\n"
        )
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main(["outstanding"])
        self.assertIn("names no build its probes were counted on", str(refused.exception))
        # A configuration-gated record counts no probe build and owes no item.
        (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").write_text(
            f"# no build\n\n{golden_reach_search.CONFIG_GATE_HEADING}\n", encoding="utf-8", newline="\n"
        )
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            golden_reach_search.main(["outstanding"])
        self.assertEqual("golden-reach-search: 0 outstanding item(s) across 0 arm search(es)\n", printed.getvalue())

    def test_a_document_a_full_parser_rejects_is_census_refused_and_not_outstanding(self) -> None:
        """`refuse` files a syntax rejection with its parser; the record and the list drop it."""
        broken = self.root / "d.json"
        broken.write_text('{"openapi": "3.0.0", "info": {', encoding="utf-8", newline="\n")
        manifest = golden_reach_search.SURFACE / "witness-search-jentic" / "acquisition-manifest.tsv"
        digest = hashlib.sha256(broken.read_bytes()).hexdigest()
        with manifest.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(f"jentic/jentic-public-apis\td.json\t{self.REVISION}\t{digest}\n")
        with contextlib.redirect_stdout(io.StringIO()):
            golden_reach_search.main(
                ["walk", "--source", "jentic", "--root", str(self.root), "--key", self.KEY, "--jobs", "1"]
            )
        if importlib.util.find_spec("ruamel") is None:
            # Without a YAML 1.2 parser `refuse` cannot read `c.yaml` and says how to get one.
            with self.assertRaises(SystemExit) as refused:
                golden_reach_search.main(["refuse", "--source", "jentic", "--root", str(self.root)])
            self.assertIn("uv run tools/surface-census/golden-reach-search.py", str(refused.exception))
            (self.root / "c.yaml").unlink()
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["refuse", "--source", "jentic", "--root", str(self.root)]))
        self.assertIn("1 census-refused", printed.getvalue())
        rows = list(golden_reach_search.read_refused("jentic").values())
        self.assertEqual([("d.json", digest, "syntax")], [(r["document"], r["sha256"], r["verdict"]) for r in rows])
        self.assertTrue(rows[0]["parser"].startswith("python json "), rows[0]["parser"])
        self.assertIn("JSONDecodeError", rows[0]["evidence"])
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        with contextlib.redirect_stdout(io.StringIO()):
            golden_reach_search.main(["outstanding"])
        items = golden_reach_search.OUTSTANDING.read_text(encoding="utf-8")
        self.assertNotIn("d.json", items)
        self.assertIn("c.yaml", items)
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        # `c.yaml` stays unreadable and outstanding; `d.json` is refused and is not.
        self.assertIn("| `jentic` | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |", record)
        # A refusal filed at another digest is not this document's.
        path = golden_reach_search.source_dir("jentic") / golden_reach_search.REFUSED_FILE
        path.write_text(path.read_text(encoding="utf-8").replace(digest, "0" * 64), encoding="utf-8", newline="\n")
        self.assertEqual([], golden_reach_search._refused(self.KEY, "jentic"))
        path.write_text(
            path.read_text(encoding="utf-8").replace("\tsyntax\t", "\tbroken\t"), encoding="utf-8", newline="\n"
        )
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.read_refused("jentic")
        self.assertIn("re-run `refuse --source jentic`", str(refused.exception))
        # Redacting excluded identities does not admit a malformed ordinary pin.
        path.write_text(
            path.read_text(encoding="utf-8").replace("\tbroken\t", "\tsyntax\t").replace("0" * 64, "invalid-digest"),
            encoding="utf-8",
            newline="\n",
        )
        with self.assertRaises(SystemExit) as invalid_pin:
            golden_reach_search.read_refused("jentic")
        self.assertIn("SHA-256", str(invalid_pin.exception))
        header = path.read_text(encoding="utf-8").splitlines()[0]
        path.write_text(header + "\nd.json\n", encoding="utf-8", newline="\n")
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.read_refused("jentic")
        self.assertIn(
            "refused.tsv:2 has 1 cell(s) where its header names",
            str(refused.exception).replace(golden_reach_search.REFUSED_FILE, "refused.tsv"),
        )

    def test_recensus_counts_what_only_the_full_parser_reads_and_names_its_loader(self) -> None:
        """A declarer written with a YAML tag leaves the unread list once counted."""
        explicit = self.root / "d.yaml"
        explicit.write_text(
            textwrap.dedent("""\
            openapi: 3.0.3
            info:
              title: !!str tagged
              version: "1"
            paths: {}
            components:
              schemas:
                Pet:
                  anyOf:
                    - oneOf: [{type: string}, {type: integer}]
                    - type: boolean
            """),
            encoding="utf-8",
            newline="\n",
        )
        manifest = golden_reach_search.SURFACE / "witness-search-jentic" / "acquisition-manifest.tsv"
        digest = hashlib.sha256(explicit.read_bytes()).hexdigest()
        with manifest.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(f"jentic/jentic-public-apis\td.yaml\t{self.REVISION}\t{digest}\n")
        with contextlib.redirect_stdout(io.StringIO()):
            golden_reach_search.main(
                ["walk", "--source", "jentic", "--root", str(self.root), "--key", self.KEY, "--jobs", "1"]
            )
        self.assertIn(("d.yaml",), [(d,) for d, _reason in golden_reach_search._unreadable(self.KEY, "jentic")])
        if importlib.util.find_spec("ruamel") is None:
            with self.assertRaises(SystemExit) as refused:
                golden_reach_search.main(["recensus", "--source", "jentic", "--root", str(self.root)])
            self.assertIn("uv run tools/surface-census/golden-reach-search.py", str(refused.exception))
            self.skipTest("ruamel.yaml, the YAML 1.2 parser `recensus` reads with, is not installed")
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["recensus", "--source", "jentic", "--root", str(self.root)]))
        # `d.yaml` through the fallback; `c.yaml`'s tag reads too, and declares nothing.
        self.assertIn("2 of 2 documents counted, 2 through ruamel.yaml", printed.getvalue())
        with gzip.open(golden_reach_search.EVIDENCE / "jentic" / "enumeration.tsv.gz", "rt", encoding="utf-8") as h:
            enumeration = {row["document"]: row for row in csv.DictReader(h, delimiter="\t")}
        self.assertEqual(
            ("readable", self.KEY), (enumeration["d.yaml"]["status"], enumeration["d.yaml"]["matched_keys"])
        )
        records = {(r["kind"], r["subject"]): r["result"] for r in golden_reach_search.read_records("jentic")}
        self.assertEqual("census 1", records[("document", "d.yaml")])
        fallback = golden_reach_search.read_fallback("jentic")
        self.assertEqual({"c.yaml", "d.yaml"}, set(fallback))
        self.assertEqual(
            (digest, golden_reach_search.YAML_LOADER), (fallback["d.yaml"]["sha256"], fallback["d.yaml"]["loader"])
        )
        self.assertEqual([], golden_reach_search._unreadable(self.KEY, "jentic"))

    def test_a_full_parser_settles_what_the_census_could_not_read(self) -> None:
        verdict = golden_reach_search.parse_verdict
        self.assertIsNone(verdict(Path("a.json"), b'{"swagger": "2.0"}'))
        parser, kind, evidence = verdict(Path("a.json"), b'["not", "a", "description"]')
        self.assertEqual("not-openapi", kind)
        self.assertIn("top level is a list", evidence)
        self.assertEqual("syntax", verdict(Path("a.json"), b"\xff\xfe{")[1])
        if importlib.util.find_spec("ruamel") is None:
            self.skipTest("ruamel.yaml, the YAML 1.2 parser `refuse` reads YAML with, is not installed")
        # The stdlib census refuses an explicit `?` key; a full parser reads it, so
        # the document stays outstanding as the census's own failure.
        self.assertIsNone(verdict(Path("c.yaml"), textwrap.dedent(self.UNREADABLE).encode("utf-8")))
        parser, kind, evidence = verdict(Path("c.yaml"), b"openapi: 3.0.0\npaths: {a: [\n")
        self.assertEqual("syntax", kind)
        self.assertTrue(parser.startswith("ruamel.yaml "), parser)
        self.assertEqual("not-openapi", verdict(Path("c.yaml"), b"name: x\n")[1])
        # A stream is YAML, not a syntax error: several documents are no description,
        # unless one of them names a version, which leaves it the census's to read.
        self.assertEqual(
            ("not-openapi", "parses as a stream of 2 YAML documents"),
            (lambda v: (v[1], v[2][:38]))(verdict(Path("k.yaml"), b"kind: A\n---\nkind: B\n")),
        )
        self.assertIsNone(verdict(Path("k.yaml"), b"openapi: 3.0.0\n---\nkind: B\n"))

    def test_the_committed_census_refusals_are_unread_documents_and_none_is_outstanding(self) -> None:
        """Counted by name per source, apart from the outstanding items and the exhausted keys."""
        committed = REPO / "docs" / "openapi-surface" / "golden-reach-witnesses"
        for module, name, value in (
            (golden_reach_search, "SURFACE", committed.parent),
            (golden_reach_search, "EVIDENCE", committed),
        ):
            setattr(module, name, value)
        with (committed / "outstanding.tsv").open(encoding="utf-8", newline="") as handle:
            outstanding = {
                (row["source"], row["item"]) for row in csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)
            }
        for source in golden_reach_search.DECLARED_SOURCES:
            refused = golden_reach_search.read_refused(source)
            with self.subTest(source=source, census_refused=len(refused)):
                unread = (
                    {document for document, _reason, _sha in golden_reach_search._unread("", source)}
                    if source in golden_reach_search.WALKS
                    else {
                        r["subject"]
                        for r in golden_reach_search.read_records(source)
                        if r["kind"] == "document" and not r["result"].startswith("census ")
                    }
                )
                self.assertEqual(set(), set(refused) - unread, "a refusal names no unread document")
                self.assertEqual(
                    set(),
                    {(source, d) for d in refused} & outstanding,
                    "a census-refused document is listed as outstanding",
                )

    def check_the_list(self) -> tuple[int | str | None, str]:
        """`outstanding --check`'s exit (a refusal's message when it refuses) and what it printed."""
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            try:
                return golden_reach_search.main(["outstanding", "--check"]), printed.getvalue()
            except SystemExit as refused:
                return refused.code, printed.getvalue()

    def test_the_committed_outstanding_list_is_what_the_committed_evidence_gives(self) -> None:
        """`outstanding.tsv` holds no commit list and is the list this tree's `src/` and evidence give.

        Its `src/` content is compared in every clone. The byte comparison with a
        regenerated list is the tool's to call inapplicable, where a record's
        build is missing from this clone or is no ancestor of the checked tree.
        """
        committed = REPO / "docs" / "openapi-surface" / "golden-reach-witnesses" / "outstanding.tsv"
        with committed.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)
            rows = list(reader)
        self.assertEqual(list(golden_reach_search.OUTSTANDING_FIELDS), reader.fieldnames)
        self.assertNotIn("src_moved_since", reader.fieldnames or ())
        for row in rows:
            # The record's own build is the one commit a row may name; the drift
            # cell names content, which no squash merge rewrites.
            self.assertRegex(row["src_content"], r"^(same|moved) sha256:[0-9a-f]{64}$")
            self.assertEqual(
                set(),
                set(re.findall(r"\b[0-9a-f]{7,40}\b", row["blocker"] + " " + row["src_content"])) - {row["build"]},
                f"{row['key']} names a commit beside its record's build",
            )
        for module, name, value in (
            (golden_reach_search, "SURFACE", committed.parent.parent),
            (golden_reach_search, "EVIDENCE", committed.parent),
            (golden_reach_search, "OUTSTANDING", committed),
        ):
            setattr(module, name, value)
        code, printed = self.check_the_list()
        self.assertEqual(0, code, "the arm searches' outstanding list is stale; run `just census-repin`")
        self.assertRegex(
            printed,
            r"^golden-reach-search: outstanding list (is current|comparison inapplicable: "
            r"(this clone holds no build [0-9a-f]+|build [0-9a-f]+ is not an ancestor of the checked tree))\n$",
        )

    def list_in_a_scratch_clone(self) -> tuple[Path, Callable[..., str], Callable[[str, str], str], str]:
        """A rendered record and its written list over a scratch history, whose head is the measured build."""
        repo, git, commit = scratch_history(self)
        self.head = commit("src/lib.rs", "pub fn a() {}\n")
        (golden_reach_search.REACH.DEFAULT_OUT / "provenance.json").write_text(
            json.dumps({"commit": self.head}), encoding="utf-8", newline="\n"
        )
        patched = mock.patch.object(golden_reach_search, "REPO", repo)
        patched.start()
        self.addCleanup(patched.stop)
        self.walk()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
            self.assertEqual(0, golden_reach_search.main(["outstanding"]))
        self.assertIn("\tsame sha256:", golden_reach_search.OUTSTANDING.read_text(encoding="utf-8"))
        return repo, git, commit, self.head

    def test_a_list_checked_in_its_builds_own_history_is_compared_byte_for_byte(self) -> None:
        _repo, _git, commit, _build = self.list_in_a_scratch_clone()
        self.assertEqual((0, "golden-reach-search: outstanding list is current\n"), self.check_the_list())
        # Metadata beside the crate is no source input: the list still holds.
        commit("src/project.json", "{}\n")
        self.assertEqual((0, "golden-reach-search: outstanding list is current\n"), self.check_the_list())
        listed = golden_reach_search.OUTSTANDING.read_text(encoding="utf-8")
        golden_reach_search.OUTSTANDING.write_text(
            listed.replace("unprobed on build", "probed on build"), encoding="utf-8", newline=""
        )
        code, _printed = self.check_the_list()
        self.assertIn("outstanding.tsv is stale; run `just census-repin`", str(code))

    def test_a_squash_merged_build_leaves_the_list_holding_and_its_comparison_inapplicable(self) -> None:
        """The build survives in the clone, off the checked tree's history, as after a squash merge."""
        _repo, git, _commit, build = self.list_in_a_scratch_clone()
        git("checkout", "-q", "--orphan", "squashed")
        git("commit", "-q", "-m", "squash")
        self.assertEqual(
            (
                0,
                "golden-reach-search: outstanding list comparison inapplicable: "
                f"build {build[:12]} is not an ancestor of the checked tree\n",
            ),
            self.check_the_list(),
        )

    def test_a_clone_without_the_build_leaves_the_list_holding_and_its_comparison_inapplicable(self) -> None:
        repo, git, _commit, build = self.list_in_a_scratch_clone()
        fresh = tempfile.TemporaryDirectory(prefix="golden-reach-search-fresh-")
        self.addCleanup(fresh.cleanup)
        # The same tree under a root commit of its own: no object of the build's history.
        shutil.copytree(repo / "src", Path(fresh.name) / "src")
        subprocess.run(["git", "init", "-q", "-b", "main", fresh.name], check=True, capture_output=True)
        with mock.patch.object(golden_reach_search, "REPO", Path(fresh.name)):
            for argv in (("add", "src"), ("commit", "-q", "-m", "fresh")):
                subprocess.run(
                    ["git", "-C", fresh.name, "-c", "user.name=t", "-c", "user.email=t@t", *argv],
                    check=True,
                    capture_output=True,
                )
            self.assertEqual(
                (
                    0,
                    "golden-reach-search: outstanding list comparison inapplicable: "
                    f"this clone holds no build {build[:12]}\n",
                ),
                self.check_the_list(),
            )
        del git

    def test_a_list_written_against_other_src_content_is_stale_in_every_clone(self) -> None:
        """The content check needs no history, so it fails with the build in, off, or absent from the tree."""
        _repo, git, commit, _build = self.list_in_a_scratch_clone()
        written = golden_reach_search.src_content_identity()
        commit("src/lib.rs", "pub fn b() {}\n")
        now = golden_reach_search.src_content_identity()
        expected = f"was written against src/ content {written}, and this tree's is {now}; run `just census-repin`"
        self.assertIn(expected, str(self.check_the_list()[0]))
        git("checkout", "-q", "--orphan", "squashed")
        git("commit", "-q", "-m", "squash")
        self.assertIn(expected, str(self.check_the_list()[0]))
        # Regenerated on the moved tree, the list says so and holds again.
        git("checkout", "-q", "main")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["outstanding"]))
        self.assertIn(f"\tmoved {now}\n", golden_reach_search.OUTSTANDING.read_text(encoding="utf-8"))
        self.assertEqual((0, "golden-reach-search: outstanding list is current\n"), self.check_the_list())

    def test_a_list_in_the_commit_list_shape_is_refused_with_the_regeneration_to_run(self) -> None:
        self.list_in_a_scratch_clone()
        listed = golden_reach_search.OUTSTANDING.read_text(encoding="utf-8")
        golden_reach_search.OUTSTANDING.write_text(
            listed.replace("src_content", "src_moved_since"), encoding="utf-8", newline=""
        )
        self.assertIn("run `just census-repin`", str(self.check_the_list()[0]))
        golden_reach_search.OUTSTANDING.write_text(
            re.sub(r"same sha256:[0-9a-f]{64}", "bba3a32b c76d12b8", listed), encoding="utf-8", newline=""
        )
        self.assertIn("not `same|moved sha256:<digest>`", str(self.check_the_list()[0]))
        golden_reach_search.OUTSTANDING.unlink()
        self.assertIn("is missing; run `just census-repin`", str(self.check_the_list()[0]))

    def test_a_screened_candidate_only_holds_a_search_open_while_this_builds_probe_reaches_the_arm(self) -> None:
        self.walk()
        build = self.head[:12]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    [
                        "screen",
                        "--source",
                        "jentic",
                        "--key",
                        self.KEY,
                        "--candidate",
                        "a.yaml",
                        "--measured",
                        self.measured(),
                    ]
                ),
            )
        # Screened after an earlier build reached the arm; this build's probe no longer does.
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {"key": self.KEY, "candidate": "a.yaml", "status": "generated", "build": build, "reached": []},
            ],
        )
        tally = golden_reach_search._tally(self.KEY, "jentic", build)
        self.assertEqual((0, 0), (tally["reaching"], tally["passing"]))
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {
                    "key": self.KEY,
                    "candidate": "a.yaml",
                    "status": "generated",
                    "build": build,
                    "reached": list(golden_reach_search.unreached_sites(self.KEY)),
                },
            ],
        )
        tally = golden_reach_search._tally(self.KEY, "jentic", build)
        self.assertEqual((1, 1), (tally["reaching"], tally["passing"]))
        self.assertEqual("search-incomplete", golden_reach_search._outcome({"jentic": dict(tally, unreadable=0)}))

    def test_a_reaching_test_fixture_declined_by_name_leaves_the_arm_exhausted_and_unwitnessed(self) -> None:
        # Only the declaring and the plain document are pinned, so nothing is unreadable.
        (self.root / "c.yaml").unlink()
        manifest = golden_reach_search.SURFACE / "witness-search-jentic" / "acquisition-manifest.tsv"
        manifest.write_text(
            "".join(
                line + "\n" for line in manifest.read_text(encoding="utf-8").splitlines() if "\tc.yaml\t" not in line
            ),
            encoding="utf-8",
            newline="\n",
        )
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    ["walk", "--source", "jentic", "--root", str(self.root), "--key", self.KEY, "--jobs", "1"]
                ),
            )
        build = self.head[:12]
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {
                    "key": self.KEY,
                    "candidate": "a.yaml",
                    "status": "generated",
                    "build": build,
                    "reached": list(golden_reach_search.unreached_sites(self.KEY)),
                },
            ],
        )
        screen = [
            "screen",
            "--source",
            "jentic",
            "--key",
            self.KEY,
            "--candidate",
            "a.yaml",
            "--measured",
            self.measured(),
        ]
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main([*screen, "--declined", golden_reach_search.FIXTURE_DECLINE])
        self.assertIn("name the repository, the path at its pinned commit", str(refused.exception))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(screen))
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        self.assertIn("| `jentic` | `search-incomplete` |", record, "a reaching candidate passing every screen")
        declined = f"{golden_reach_search.FIXTURE_DECLINE} — `acme/tool` at `{'e' * 40}`, `test/a.yaml`"
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main([*screen, "--declined", declined]))
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        self.assertIn("| `jentic` | `exhausted` |", record)
        self.assertIn("**Verdict: `exhausted`.**", record)
        self.assertIn("The 1 test fixture(s) that do reach it are hand-written", record)
        self.assertIn(f"- **Declined** (`jentic`): `a.yaml` — {declined}", record.splitlines())
        # Once this build's probe no longer reaches the arm, the decline is kept as history.
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {"key": self.KEY, "candidate": "a.yaml", "status": "generated", "build": build, "reached": []},
            ],
        )
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        self.assertIn(
            f"- **No longer a candidate** (`jentic`): `a.yaml` — its probe of build `{build}` "
            f"executes no unreached site; declined when screened: {declined}",
            record.splitlines(),
        )
        self.assertNotIn("test fixture(s) that do reach it", record)

    def test_a_historical_candidate_the_eligibility_rule_makes_a_tooling_resource_is_owed_nothing(self) -> None:
        """Issue #953: a query source's candidate screened before the eligibility rule
        was coded, under a test or fixtures directory, is counted by that rule now: it
        is neither outstanding nor a historical screen, while a real-world candidate
        screened the same way still is."""
        build = self.head[:12]
        real = f"acme/shop:api/openapi.yaml@{self.REVISION}"
        tooling = f"acme/generator:test/fixtures/openapi.yaml@{self.REVISION}"
        golden_reach_search.replace_records(
            "sourcegraph",
            [
                {"key": self.KEY, "kind": "document", "subject": c, "result": "census 1", "file": "records.tsv"}
                for c in (real, tooling)
            ],
        )
        reached = list(golden_reach_search.unreached_sites(self.KEY))
        golden_reach_search.file_probes(
            "sourcegraph",
            self.KEY,
            [
                {"key": self.KEY, "candidate": c, "status": "generated", "build": build, "reached": reached}
                for c in (real, tooling)
            ],
        )
        for candidate in (real, tooling):
            golden_reach_search.file_screen(
                "sourcegraph",
                self.KEY,
                candidate,
                {
                    "licence": "passed",
                    "ref": "passed",
                    "fern": "passed",
                    "gap_keys": "",
                    "evidence": "screened by hand",
                    "declined": "",
                    "registered": "",
                },
            )
        tally = golden_reach_search._tally(self.KEY, "sourcegraph", build)
        self.assertEqual((2, 1, 0), (tally["reaching"], tally["historical"], tally["passing"]))
        self.assertEqual(1, golden_reach_search._outstanding(tally))
        (golden_reach_search.EVIDENCE / "searches").mkdir(parents=True, exist_ok=True)
        (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").write_text(
            f"build `{build}` only.\n", encoding="utf-8", newline="\n"
        )
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["outstanding"]))
        self.assertIn("1 outstanding item(s) across 1 arm search(es)", printed.getvalue())
        with golden_reach_search.OUTSTANDING.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
        self.assertEqual(
            [("sourcegraph", real, golden_reach_search.HISTORICAL_SCREEN)],
            [(row["source"], row["item"], row["blocker"]) for row in rows],
        )

    def test_retire_marks_a_candidate_this_build_no_longer_finds_reaching_the_arm_and_keeps_its_row(self) -> None:
        self.walk()
        build = self.head[:12]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    [
                        "screen",
                        "--source",
                        "jentic",
                        "--key",
                        self.KEY,
                        "--candidate",
                        "a.yaml",
                        "--measured",
                        self.measured(licence=None),
                    ]
                ),
            )
        (golden_reach_search.EVIDENCE / "searches").mkdir(parents=True, exist_ok=True)
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))

        def rows() -> list[tuple[str, str, str]]:
            return sorted(
                (r["kind"], r["subject"], r["result"])
                for r in golden_reach_search.read_records("jentic")
                if r["kind"] in ("candidate", "screen")
            )

        screened = rows()
        self.assertEqual(4, len(screened))
        self.assertIn(("candidate", "a.yaml", "census 1"), screened)
        with contextlib.redirect_stdout(io.StringIO()):
            # Unprobed on this build: outstanding, so nothing is marked.
            self.assertEqual(0, golden_reach_search.main(["retire"]))
            self.assertEqual(screened, rows())
            golden_reach_search.file_probes(
                "jentic",
                self.KEY,
                [
                    {
                        "key": self.KEY,
                        "candidate": "a.yaml",
                        "status": "generated",
                        "build": build,
                        "reached": list(golden_reach_search.unreached_sites(self.KEY)),
                    },
                ],
            )
            self.assertEqual(0, golden_reach_search.main(["retire"]))
            self.assertEqual(screened, rows())
            golden_reach_search.file_probes(
                "jentic",
                self.KEY,
                [
                    {"key": self.KEY, "candidate": "a.yaml", "status": "generated", "build": build, "reached": []},
                ],
            )
            self.assertEqual(0, golden_reach_search.main(["retire"]))
        note = golden_reach_search.NOT_REACHING.format(build=build)
        self.assertEqual(
            [row if row[0] != "candidate" else ("candidate", "a.yaml", f"census 1 — {note}") for row in screened],
            rows(),
        )
        # A document the census no longer counts reads the census's own `census 0`.
        records = golden_reach_search.read_records("jentic")
        golden_reach_search.replace_records("jentic", [r for r in records if r["kind"] != "document"])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["retire"]))
        self.assertIn(("candidate", "a.yaml", "census 0"), rows())
        # A configuration-gated record counts no build, so `retire` passes it by
        # rather than refusing it for naming none.
        (golden_reach_search.EVIDENCE / "searches" / "gated.md").write_text(
            f"# gated\n\n{golden_reach_search.CONFIG_GATE_HEADING}\n", encoding="utf-8", newline="\n"
        )
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["retire"]))
        self.assertIn(("candidate", "a.yaml", "census 0"), rows())

    def test_fern_rescreen_measures_a_reaching_declarers_unmeasured_refusal_once_and_refiles_it(self) -> None:
        log = self.fern_log

        def rescreen(mode: str, *extra: str) -> str:
            with self.fern(mode), contextlib.redirect_stdout(io.StringIO()) as printed:
                self.assertEqual(
                    0,
                    golden_reach_search.main(
                        [
                            "fern-rescreen",
                            "--source",
                            "jentic",
                            "--key",
                            self.KEY,
                            "--root",
                            str(self.root),
                            "--jobs",
                            "1",
                            *extra,
                        ]
                    ),
                )
            return printed.getvalue()

        def fern_screen() -> str:
            latest = [
                json.loads(line)
                for line in (golden_reach_search.EVIDENCE / "jentic" / "screens.jsonl")
                .read_text(encoding="utf-8")
                .splitlines()
            ]
            return latest[-1]["fern"]

        def evidence() -> list[dict[str, str]]:
            path = golden_reach_search.EVIDENCE / "jentic" / golden_reach_search.RESCREEN_FILE
            return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

        def calls() -> list[dict[str, str]]:
            return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]

        self.walk()
        # A Fern refusal filed by hand before the measured stage, as committed history holds them.
        unmeasured = "failed: Fern check reports 1 error"
        self.historical_screen(fern=unmeasured)
        summary = (
            "golden-reach-search: jentic: {} documents re-screened, {} screens re-filed, {} left on their "
            "earlier screen by a timeout\n"
        )
        # No probe of this build reaches the arm, so no declarer is a candidate.
        self.assertEqual(summary.format(0, 0, 0), rescreen("refuse"))
        self.assertEqual([], calls())
        # With no `--key`, the keys are the records counted on this build; a
        # configuration-gated record counts none and is passed by, not refused.
        (golden_reach_search.EVIDENCE / "searches").mkdir(parents=True, exist_ok=True)
        (golden_reach_search.EVIDENCE / "searches" / "gated.md").write_text(
            f"# gated\n\n{golden_reach_search.CONFIG_GATE_HEADING}\n", encoding="utf-8", newline="\n"
        )
        with self.fern("refuse"), contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(
                0,
                golden_reach_search.main(
                    ["fern-rescreen", "--source", "jentic", "--root", str(self.root), "--jobs", "1"]
                ),
            )
        self.assertEqual(summary.format(0, 0, 0), printed.getvalue())
        (golden_reach_search.EVIDENCE / "searches" / "gated.md").unlink()

        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {
                    "key": self.KEY,
                    "candidate": "a.yaml",
                    "status": "generated",
                    "build": self.head[:12],
                    "reached": list(golden_reach_search.unreached_sites(self.KEY)),
                },
            ],
        )
        document = (self.root / "a.yaml").read_text(encoding="utf-8")
        digest = hashlib.sha256(document.encode("utf-8")).hexdigest()
        # A run cut off by its timeout is recorded and settles nothing. The bound leaves the
        # stub's interpreter time to start and log its call on a loaded host (one second did
        # not), and is still far short of the 30 seconds it sleeps.
        self.assertEqual(summary.format(1, 0, 1), rescreen("hang", "--timeout", "10"))
        self.assertEqual(unmeasured, fern_screen())
        self.assertEqual(
            [("a.yaml", digest, "timeout")], [(r["candidate"], r["sha256"], r["check_exit"]) for r in evidence()]
        )

        # A timed-out run is taken again; the refusal is filed with its exit status and first issue.
        self.assertEqual(summary.format(1, 1, 0), rescreen("refuse"))
        label = golden_reach_search.fern_label()
        refused = (
            f"failed: {label} fern check exit 1: Found 1 error. First: the 'x-fern-enum' extension is missing, add it"
        )
        self.assertEqual(refused, fern_screen())
        self.assertIn(
            ("screen", "a.yaml fern", refused),
            [(r["kind"], r["subject"], r["result"]) for r in golden_reach_search.read_records("jentic")],
        )
        latest = json.loads(
            (golden_reach_search.EVIDENCE / "jentic" / "screens.jsonl").read_text(encoding="utf-8").splitlines()[-1]
        )
        self.assertEqual(("passed", "passed"), (latest["licence"], latest["ref"]))
        self.assertEqual(
            f"screened by hand — re-screened: fern-rescreen.jsonl sha256 {digest[:12]}", latest["evidence"]
        )
        self.assertEqual(
            [("a.yaml", digest, "1")], [(r["candidate"], r["sha256"], r["check_exit"]) for r in evidence()]
        )
        cli, _name, _version, _config = golden_reach_search.corpus_fern_pins()
        self.assertEqual([["check"], ["check"]], [c["argv"] for c in calls()])
        self.assertEqual({"organization": "fern", "version": cli}, calls()[-1]["config"])
        self.assertEqual(document, calls()[-1]["document"])

        # A refusal already measured stands: nothing runs again.
        self.assertEqual(summary.format(0, 0, 0), rescreen("pass"))
        self.assertEqual(2, len(calls()))

        # Other bytes are another document: Fern checks it, and only a generation passes it.
        (self.root / "a.yaml").write_text(document + "# re-pinned\n", encoding="utf-8", newline="\n")
        self.historical_screen(fern=unmeasured)
        self.assertEqual(summary.format(1, 1, 0), rescreen("pass"))
        self.assertEqual("passed", fern_screen())
        self.assertEqual(["check", "generate"], [c["argv"][0] for c in calls()[2:]])
        rescreened = {r["sha256"]: r for r in evidence()}
        self.assertEqual(
            {digest, hashlib.sha256((document + "# re-pinned\n").encode("utf-8")).hexdigest()}, set(rescreened)
        )
        passed = rescreened[hashlib.sha256((document + "# re-pinned\n").encode("utf-8")).hexdigest()]
        self.assertEqual(
            ("0", "0", 1), (passed["check_exit"], passed["generate_exit"], passed["generate_python_files"])
        )

    def test_a_row_a_witness_has_since_reached_is_probed_for_its_searched_arm_and_reads_witness_found(self) -> None:
        # `anyof-sole-member` reaches every handling site in the committed ledger.
        key = "anyof-sole-member"
        self.assertEqual((), golden_reach_search.ledger_unreached(key))
        arm = "src/ir.rs::InlineHoister::hoist_array_item_type[if members.len\\(\\) == 1 && is_inline_struct]"
        gone = "src/ir.rs::auth_model[_ => Auth::Bearer \\{]"
        searches = golden_reach_search.EVIDENCE / "searches"
        searches.mkdir(parents=True)
        (searches / f"{key}.md").write_text(
            f"# Arm search: `{key}`\n\n{golden_reach_search.SEARCHED_FOR}`{arm}`, `{gone}`.\n",
            encoding="utf-8",
            newline="\n",
        )
        # The arm still resolves in src/; the site a repair restructured away does not.
        self.assertEqual((arm,), golden_reach_search.searched_arm(key))
        self.assertEqual((arm,), golden_reach_search.probe_arms(key))
        self.assertEqual(0, golden_reach_search.main(["render", "--key", key]))
        record = (searches / f"{key}.md").read_text(encoding="utf-8")
        self.assertIn(f"{golden_reach_search.SEARCHED_FOR}`{arm}`, `{gone}`.", record, "the searched arm is kept")
        self.assertIn(f"| `{key}` | `jentic` | `witness-found` |", record)
        self.assertIn("so the search reads\n`witness-found`", record)
        self.assertIn(
            f"resolves nowhere: `{gone}`. The declarers are probed against the arm's remaining sites.", record
        )
        self.assertIn(f"build `{self.head[:12]}` only", record)

    def test_a_screened_candidate_filed_as_registered_renders_as_its_disposition(self) -> None:
        self.walk()
        screen = ["screen", "--source", "jentic", "--key", self.KEY, "--candidate", "a.yaml"]
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main(
                [*screen, "--measured", self.measured(), "--registered", "corpus row 1", "--declined", "a duplicate"]
            )
        self.assertIn("registered or declined, not both", str(refused.exception))
        # A registration claims every screen passed, so a measured refusal cannot carry one.
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main(
                [*screen, "--measured", self.measured(licence=None), "--registered", "corpus row 1 (`a`)"]
            )
        self.assertIn("--registered claims a.yaml passed every screen", str(refused.exception))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    [*screen, "--measured", self.measured(), "--registered", "corpus row 1 (`a`)"]
                ),
            )
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        self.assertIn("- **Registered** (`jentic`): `a.yaml` — corpus row 1 (`a`)", record.splitlines())

    def test_screen_refuses_an_outcome_stated_as_text(self) -> None:
        """`--fern passed` was once enough to file a screen; it is no measurement, so it is refused."""
        self.walk()
        for flags in (["--fern", "passed"], ["--licence", "passed", "--ref", "passed", "--fern", "failed: x"]):
            with self.subTest(flags=flags), self.assertRaises(SystemExit) as refused:
                golden_reach_search.main(
                    ["screen", "--source", "jentic", "--key", self.KEY, "--candidate", "a.yaml", *flags]
                )
            self.assertIn("free text is no longer a measurement", str(refused.exception))
            self.assertIn("--fern", str(refused.exception))
        self.assertFalse((golden_reach_search.EVIDENCE / "jentic" / "screens.jsonl").exists())

    def test_screen_refuses_a_success_claim_without_its_measured_record_naming_what_is_missing(self) -> None:
        self.walk()
        good = json.loads(Path(self.measured()).read_text(encoding="utf-8"))
        broken = self.scratch / "broken.json"

        def refusal(record: dict[str, object]) -> str:
            broken.write_text(json.dumps(record), encoding="utf-8", newline="\n")
            with self.assertRaises(SystemExit) as refused:
                golden_reach_search.main(
                    [
                        "screen",
                        "--source",
                        "jentic",
                        "--key",
                        self.KEY,
                        "--candidate",
                        "a.yaml",
                        "--measured",
                        str(broken),
                    ]
                )
            return str(refused.exception)

        no_log = json.loads(json.dumps(good))
        del no_log["fern"]["log_sha256"]
        self.assertIn("lacks the fern screen's redacted log and its sha256", refusal(no_log))
        no_exit = json.loads(json.dumps(good))
        del no_exit["ref"]["exit"]
        self.assertIn("the ref screen's exit status", refusal(no_exit))
        no_pins = json.loads(json.dumps(good))
        no_pins["fern"]["pins"] = {}
        self.assertIn("the fern screen's pins ['fern_cli', 'generator', 'generator_version']", refusal(no_pins))
        # A Fern pass the recorded run does not yield is a pass nobody measured.
        unmeasured = json.loads(json.dumps(good))
        # A run that is itself whole — `fern check` failing, so no generation —
        # but whose verdict is not the recorded pass.
        unmeasured["fern"]["run"]["check_exit"] = "1"
        for field in ("generate_exit", "generate_diagnostic", "generate_log_sha256", "generate_python_files"):
            unmeasured["fern"]["run"].pop(field, None)
        unmeasured["fern"]["exit"] = "check 1"
        self.assertIn("a fern outcome its run measured: it reads 'passed'", refusal(unmeasured))
        # A log edited after the run no longer carries the digest the record holds.
        log = golden_reach_search.EVIDENCE / "jentic" / good["licence"]["log"]
        log.write_text(log.read_text(encoding="utf-8") + "outcome: passed\n", encoding="utf-8", newline="\n")
        self.assertIn(
            f"the licence screen's log {good['licence']['log']} as recorded: its sha256 differs", refusal(good)
        )
        # A whole record of another document is no screen of this candidate.
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main(
                [
                    "screen",
                    "--source",
                    "jentic",
                    "--key",
                    self.KEY,
                    "--candidate",
                    "a.yaml",
                    "--measured",
                    self.measured(document="b.yaml"),
                ]
            )
        self.assertIn("not a.yaml's pinned document", str(refused.exception))
        self.assertIn("pass the record measured for this candidate", str(refused.exception))
        self.assertFalse((golden_reach_search.EVIDENCE / "jentic" / "screens.jsonl").exists())

    def test_a_historical_screen_settles_nothing_and_its_candidate_is_owed_a_re_screen(self) -> None:
        self.walk()
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {
                    "key": self.KEY,
                    "candidate": "a.yaml",
                    "status": "generated",
                    "build": self.head[:12],
                    "reached": list(golden_reach_search.unreached_sites(self.KEY)),
                },
            ],
        )
        self.historical_screen(licence="failed: the document's info.license names a proprietary EULA")
        build = self.head[:12]
        self.assertEqual({"a.yaml": "historical"}, golden_reach_search.screen_states(self.KEY, "jentic"))
        tally = golden_reach_search._tally(self.KEY, "jentic", build)
        self.assertEqual((1, 0, 1), (tally["reaching"], tally["screened"], tally["historical"]))
        self.assertIn(
            ("a.yaml", golden_reach_search.HISTORICAL_SCREEN),
            golden_reach_search.outstanding_items(self.KEY, "jentic", build),
        )
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        self.assertIn("1 candidate(s) reaching the arm carry only a historical screen", record)
        self.assertIn("| `jentic` | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |", record)
        # The same refusal, measured, settles the candidate.
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    [
                        "screen",
                        "--source",
                        "jentic",
                        "--key",
                        self.KEY,
                        "--candidate",
                        "a.yaml",
                        "--measured",
                        self.measured(licence=None),
                    ]
                ),
            )
        self.assertEqual({"a.yaml": "refused"}, golden_reach_search.screen_states(self.KEY, "jentic"))
        latest = json.loads(
            (golden_reach_search.EVIDENCE / "jentic" / "screens.jsonl").read_text(encoding="utf-8").splitlines()[-1]
        )
        self.assertEqual(
            "failed: grants nothing — no info.license and no licence file at the pinned commit", latest["licence"]
        )
        self.assertEqual("not-run: the licence screen failed", latest["fern"])
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        record = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        self.assertNotIn("historical screen", record)
        self.assertIn("| `jentic` | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 |", record)

    def test_restate_moves_only_what_a_screen_filed_since_changes(self) -> None:
        """`restate` brings a committed record up to its screens and leaves what it did not write."""
        self.walk()
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {
                    "key": self.KEY,
                    "candidate": "a.yaml",
                    "status": "generated",
                    "build": self.head[:12],
                    "reached": list(golden_reach_search.unreached_sites(self.KEY)),
                },
            ],
        )
        self.historical_screen(licence="failed: the document's info.license names a proprietary EULA")
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        path = golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md"
        successor = "\n### Successor arm\n\nWritten by hand after the record was rendered.\n"
        path.write_text(path.read_text(encoding="utf-8") + successor, encoding="utf-8", newline="\n")
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["restate", "--key", self.KEY]))
        self.assertEqual("golden-reach-search: 0 record(s) restated\n", printed.getvalue())

        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    [
                        "screen",
                        "--source",
                        "jentic",
                        "--key",
                        self.KEY,
                        "--candidate",
                        "a.yaml",
                        "--measured",
                        self.measured(licence=None),
                    ]
                ),
            )
            self.assertEqual(0, golden_reach_search.main(["restate", "--key", self.KEY]))
        restated = path.read_text(encoding="utf-8")
        self.assertNotIn(golden_reach_search.HISTORICAL_NOTE, restated)
        self.assertIn("| `jentic` | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 |", restated)
        self.assertIn(
            "licence `failed: grants nothing — no info.license and no licence file at the pinned commit`", restated
        )
        # Exactly what a fresh render writes, with the section it did not write kept.
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        self.assertEqual(path.read_text(encoding="utf-8") + successor, restated)
        path.write_text(restated, encoding="utf-8", newline="\n")
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["restate", "--key", self.KEY]))
        self.assertEqual("golden-reach-search: 0 record(s) restated\n", printed.getvalue())

    def test_a_candidate_is_read_where_its_source_pinned_it(self) -> None:
        digest = hashlib.sha256((self.root / "a.yaml").read_bytes()).hexdigest()
        self.assertEqual(
            ("jentic/jentic-public-apis", self.REVISION, "a.yaml", digest),
            golden_reach_search.candidate_ref("jentic", "a.yaml"),
        )
        self.assertEqual(
            ("example/api", "b" * 40, "docs/open api.yaml", ""),
            golden_reach_search.candidate_ref("sourcegraph", f"github.com/example/api:docs/open api.yaml@{'b' * 40}"),
        )
        for source, candidate, remedy in (
            ("jentic", "missing.yaml", "check the candidate's spelling against jentic's records.tsv"),
            ("github-code-search", "example/api:openapi.yaml@main", "or pass --measured with a record"),
        ):
            with self.subTest(candidate=candidate), self.assertRaises(SystemExit) as refused:
                golden_reach_search.candidate_ref(source, candidate)
            self.assertIn(remedy, str(refused.exception))

    def test_restate_refuses_a_record_its_evidence_now_reads_exhausted(self) -> None:
        """Moving a record to `exhausted` is a full reading, which `restate` leaves to `render`."""
        (self.root / "c.yaml").unlink()
        manifest = golden_reach_search.SURFACE / "witness-search-jentic" / "acquisition-manifest.tsv"
        manifest.write_text(
            "".join(
                line + "\n" for line in manifest.read_text(encoding="utf-8").splitlines() if "\tc.yaml\t" not in line
            ),
            encoding="utf-8",
            newline="\n",
        )
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    ["walk", "--source", "jentic", "--root", str(self.root), "--key", self.KEY, "--jobs", "1"]
                ),
            )
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {
                    "key": self.KEY,
                    "candidate": "a.yaml",
                    "status": "generated",
                    "build": self.head[:12],
                    "reached": list(golden_reach_search.unreached_sites(self.KEY)),
                },
            ],
        )
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    [
                        "screen",
                        "--source",
                        "jentic",
                        "--key",
                        self.KEY,
                        "--candidate",
                        "a.yaml",
                        "--measured",
                        self.measured(licence=None),
                    ]
                ),
            )
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY, "--outcome", "search-incomplete"]))
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main(["restate", "--key", self.KEY])
        self.assertIn(
            f"its evidence now reads `exhausted`; render it with `render --key {self.KEY}`", str(refused.exception)
        )

    def test_render_as_of_an_earlier_build_keeps_the_searched_arm_and_counts_that_builds_probes(self) -> None:
        touched = subprocess.run(
            ["git", "log", "-1", "--format=%H", "--", *golden_reach_search.SRC_PATHSPEC],
            cwd=REPO,
            capture_output=True,
            text=True,
            check=True,
            encoding="utf-8",
        ).stdout.strip()
        before = subprocess.run(
            ["git", "rev-parse", "--verify", "-q", f"{touched}^"],
            cwd=REPO,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if before.returncode != 0:
            self.skipTest("a shallow clone holds no commit before src/'s latest change")
        earlier = before.stdout.strip()[:12]
        self.walk()
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
        path = golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md"
        # The arm this record searched for, since reached by a registered witness:
        # the ledger no longer names it, and the re-render must keep it.
        searched = "The unreached handling site(s) searched for: `src/ir.rs::since_reached`."
        path.write_text(
            re.sub(
                r"(?m)^The unreached handling site\(s\) searched for: .*$", searched, path.read_text(encoding="utf-8")
            ),
            encoding="utf-8",
            newline="\n",
        )
        golden_reach_search.file_probes(
            "jentic",
            self.KEY,
            [
                {"key": self.KEY, "candidate": "a.yaml", "status": "generated", "build": earlier, "reached": []},
            ],
        )
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY, "--build", earlier]))
        record = path.read_text(encoding="utf-8")
        self.assertIn(searched, record.splitlines())
        self.assertIn(
            f"build of commit `{earlier}`, the one the reach ledger was measured on when these probes ran,",
            " ".join(record.split()),
        )
        # The earlier build's probe counts; only the unreadable document is outstanding.
        self.assertIn("| `jentic` | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |", record)
        self.assertIn("had moved since that build", record)
        self.assertNotIn("The arm this search looked for is now reached", record)
        # A witness registered since reaches every site: the ledger, re-read from a
        # copy whose row is fully reached, and the record says the arm is closed.
        ledger = self.scratch / "golden-reach.tsv"
        rows = golden_reach_search.REACH.LEDGER.read_text(encoding="utf-8").splitlines()
        for number, row in enumerate(rows):
            cells = row.split("\t")
            if len(cells) > 8 and cells[1] == self.KEY:
                cells[3] = "0"
                cells[8] = re.sub(r"=(\d+)/(\d+)", r"=\2/\2", cells[8])
                rows[number] = "\t".join(cells)
        ledger.write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
        original = golden_reach_search.REACH.read_ledger
        self.addCleanup(setattr, golden_reach_search.REACH, "read_ledger", original)
        golden_reach_search.REACH.read_ledger = lambda: original(ledger)
        self.assertEqual((), golden_reach_search.ledger_unreached(self.KEY))
        self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY, "--build", earlier]))
        record = path.read_text(encoding="utf-8")
        self.assertIn(searched, record.splitlines())
        self.assertIn("The arm this search looked for is now reached", record)
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main(["render", "--key", self.KEY, "--build", "0" * 40])
        self.assertIn("names no commit in this checkout", str(refused.exception))
        path.unlink()
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main(["render", "--key", self.KEY, "--build", earlier])
        self.assertIn("states no arm it searched for", str(refused.exception))

    def test_a_cached_timeout_is_generated_again_only_when_timeouts_are_retried(self) -> None:
        cache = {
            "a" * 64: {"status": "timeout after 300s", "reached": []},
            "b" * 64: {"status": "generated", "reached": []},
        }
        documents = ["a" * 64, "b" * 64, "c" * 64]
        self.assertEqual(["c" * 64], golden_reach_search.to_generate(documents, cache, False))
        self.assertEqual(["a" * 64, "c" * 64], golden_reach_search.to_generate(documents, cache, True))
        # The probe's cache holds that timeout exactly as a run appends it, and reads it back so.
        golden_reach_search.append_probe_cache("build", "a" * 64, cache["a" * 64])
        reread = golden_reach_search.load_probe_cache("build")
        self.assertEqual(["a" * 64], golden_reach_search.to_generate(["a" * 64], reread, True))

    def test_a_probe_cache_line_that_is_no_run_is_refused_and_a_torn_one_dropped(self) -> None:
        """A cached run's values are used as they stand: a string `reached` would be read
        site by site as its characters, a non-string status meets string operations."""
        path = golden_reach_search.probe_cache_path("build")
        path.parent.mkdir(parents=True, exist_ok=True)
        good = json.dumps({"digest": "a" * 64, "status": "generated", "reached": ["src/ir.rs:1"]})
        path.write_text(good + "\n" + '{"digest": "b', encoding="utf-8")
        self.assertEqual(
            {"a" * 64: {"status": "generated", "reached": ["src/ir.rs:1"]}},
            golden_reach_search.load_probe_cache("build"),
        )
        for label, row in (
            ("string reached", {"digest": "a" * 64, "status": "generated", "reached": "src/ir.rs:1"}),
            ("non-string site", {"digest": "a" * 64, "status": "generated", "reached": [1]}),
            ("non-string status", {"digest": "a" * 64, "status": 0, "reached": []}),
            ("no status", {"digest": "a" * 64, "reached": []}),
            ("no SHA-256 digest", {"digest": "a.yaml", "status": "generated", "reached": []}),
            ("not an object", ["a" * 64]),
        ):
            with self.subTest(label):
                path.write_text(good + "\n" + json.dumps(row) + "\n", encoding="utf-8")
                with self.assertRaises(SystemExit) as refused:
                    golden_reach_search.load_probe_cache("build")
                self.assertIn(f"{path}:2 is not a probe run", str(refused.exception))
                self.assertIn(f"delete {path}", str(refused.exception))
        with self.subTest("a complete line that is not JSON"):
            # Only an unterminated final line can be a torn append; a malformed
            # line anywhere else is no run, wherever it sits.
            for text in (good + "\n" + '{"digest": "b\n' + good + "\n", good + "\n" + '{"digest": "b\n'):
                path.write_text(text, encoding="utf-8")
                with self.assertRaises(SystemExit) as refused:
                    golden_reach_search.load_probe_cache("build")
                self.assertIn(f"{path}:2 is not a probe run", str(refused.exception))

    def test_a_probe_refuses_a_build_src_has_moved_from(self) -> None:
        touched = subprocess.run(
            ["git", "log", "-1", "--format=%H", "--", *golden_reach_search.SRC_PATHSPEC],
            cwd=REPO,
            capture_output=True,
            text=True,
            check=True,
            encoding="utf-8",
        ).stdout.strip()
        before = subprocess.run(
            ["git", "rev-parse", "--verify", "-q", f"{touched}^"],
            cwd=REPO,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if before.returncode != 0:
            self.skipTest("a shallow clone holds no commit before src/'s latest change")
        (golden_reach_search.REACH.DEFAULT_OUT / "provenance.json").write_text(
            json.dumps({"commit": before.stdout.strip()}), encoding="utf-8", newline="\n"
        )
        with self.assertRaises(SystemExit) as refused:
            golden_reach_search.main(["probe", "--source", "jentic", "--key", self.KEY, "--root", str(self.root)])
        self.assertIn("re-run `just golden-reach`", str(refused.exception))


class _LoopbackServer(ThreadingHTTPServer):
    """The loopback's server, with the state a test hands its handler and reads back."""

    requests: list[str]
    extra_items: list[dict[str, Any]]


class _Loopback(BaseHTTPRequestHandler):
    """GitHub's REST search, contents and rate-limit routes, and its exact-commit raw route."""

    COMMIT = "b" * 40
    server: _LoopbackServer

    def log_message(self, format: str, *args: Any) -> None:
        pass

    def do_GET(self) -> None:
        self.server.requests = [*getattr(self.server, "requests", []), self.path]
        base = f"http://127.0.0.1:{self.server.server_port}"
        declaring = textwrap.dedent(_StageScratch.DECLARING).encode("utf-8")
        if self.path == "/rate_limit":
            bucket = {"limit": 100, "used": 0, "remaining": 100, "reset": int(time.time()) + 60}
            self.reply(200, {"resources": {"code_search": bucket, "core": bucket}})
        elif self.path.startswith("/search/code"):
            if "refused" in urllib.parse.unquote_plus(self.path):
                self.reply(422, {"message": "Validation Failed"})
            else:
                self.reply(
                    200,
                    {
                        "total_count": 2,
                        "items": [
                            *getattr(self.server, "extra_items", []),
                            {
                                "repository": {"full_name": "example/api"},
                                "path": "openapi.yaml",
                                "sha": golden_reach_search.git_blob(declaring),
                                "url": f"{base}/repos/example/api/contents/openapi.yaml?ref={self.COMMIT}",
                            },
                        ],
                    },
                )
        elif self.path.startswith("/.api/search/stream"):
            query = urllib.parse.parse_qs(urllib.parse.urlsplit(self.path).query)["q"][0]
            if "refused" in query:
                self.reply(400, {"message": "invalid query"})
                return
            match = {
                "type": "path",
                "repository": "github.com/example/api",
                "path": "openapi.yaml",
                "commit": self.COMMIT,
            }
            body = (
                f"event: matches\ndata: {json.dumps([match])}\n\n"
                'event: progress\ndata: {"done":true,"matchCount":1}\n\n'
            ).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path.startswith("/repos/example/api/contents/openapi.yaml"):
            self.reply(200, {"encoding": "base64", "content": base64.b64encode(declaring).decode("utf-8")})
        elif self.path in (f"/example/api/{self.COMMIT}/openapi.yaml", f"/example/api/{self.COMMIT}/LICENSE"):
            body = declaring if self.path.endswith(".yaml") else b"Apache License\nVersion 2.0, January 2004\n"
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == f"/example/api/{self.COMMIT}/fetched.yaml":
            fetched = declaring + b"# no local copy holds these bytes\n"
            self.send_response(200)
            self.send_header("Content-Length", str(len(fetched)))
            self.end_headers()
            self.wfile.write(fetched)
        else:
            self.reply(404, {"message": "Not Found"})

    def reply(self, status: int, body: object) -> None:
        data = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Ratelimit-Resource", "code_search" if self.path.startswith("/search/") else "core")
        self.end_headers()
        self.wfile.write(data)


class ArmSearchEvidenceSnapshotTests(_StageScratch):
    """A read-only arm-search report reads each source's evidence once, whatever its keys (#459).

    Five keys' evidence for one source is filed through the stages' own writers;
    the real `outstanding` report then runs through `main`, and the script's own
    `EVIDENCE_LOADS` counts each evidence file it reads from disk. With
    `GOLDEN_REACH_LOAD_TELEMETRY` set (only `golden-reach:test-reach` sets it),
    the counts are written there for the `arm-search-evidence-loads` budget
    (tools/golden-reach/budgets.yaml).
    """

    SOURCE = "sourcegraph"
    KEYS = tuple(f"snapshot-arm-{n}" for n in range(5))
    FILES = ("census-refused.tsv", "probe.jsonl", "records.tsv", "screens.jsonl")

    @staticmethod
    def candidate(key: str, name: str) -> str:
        return f"github.com/publisher/{key}:{name}.yaml@{'a' * 40}"

    def file_evidence(self) -> None:
        build = self.head[:12]
        records, probes, refused = [], {}, []
        for key in self.KEYS:
            (golden_reach_search.EVIDENCE / "searches").mkdir(parents=True, exist_ok=True)
            (golden_reach_search.EVIDENCE / "searches" / f"{key}.md").write_text(
                f"# {key}\n\nbuild `{build}` only.\n", encoding="utf-8", newline="\n"
            )
            records += [
                {"key": key, "kind": "document", "subject": self.candidate(key, "unprobed"), "result": "census 2"},
                {"key": key, "kind": "document", "subject": self.candidate(key, "reaching"), "result": "census 1"},
                {"key": key, "kind": "document", "subject": self.candidate(key, "broken"), "result": "unreadable: x"},
                {"key": key, "kind": "document", "subject": self.candidate(key, "refused"), "result": "unreadable: y"},
            ]
            probes[key] = [
                {
                    "key": key,
                    "candidate": self.candidate(key, "reaching"),
                    "status": "generated",
                    "build": build,
                    "reached": ["src/ir.rs::a_site"],
                }
            ]
            refused.append(f"{self.candidate(key, 'refused')}\t{'b' * 64}\truamel.yaml\tsyntax\tline 1")
        golden_reach_search.replace_records(self.SOURCE, [{**row, "file": "candidates.jsonl"} for row in records])
        golden_reach_search.file_probes_many(self.SOURCE, probes)
        for key in self.KEYS:
            golden_reach_search.file_screen(
                self.SOURCE,
                key,
                self.candidate(key, "reaching"),
                {"licence": "passed", "ref": "passed", "fern": "passed", "gap_keys": "", "evidence": "by hand"},
            )
        header = "\t".join(golden_reach_search.REFUSED_FIELDS)
        (golden_reach_search.EVIDENCE / self.SOURCE / golden_reach_search.REFUSED_FILE).write_text(
            "\n".join([header, *refused]) + "\n", encoding="utf-8", newline="\n"
        )

    def loads(self) -> dict[str, int]:
        return {f: n for (source, f), n in golden_reach_search.EVIDENCE_LOADS.items() if source == self.SOURCE}

    def report(self) -> tuple[str, dict[str, int]]:
        """One `outstanding` invocation through `main`: the list it wrote, and the evidence loads it made."""
        golden_reach_search.EVIDENCE_LOADS.clear()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["outstanding"]))
        return golden_reach_search.OUTSTANDING.read_text(encoding="utf-8"), self.loads()

    def test_a_report_loads_each_source_s_evidence_once_and_writes_the_per_key_bytes(self) -> None:
        self.file_evidence()
        # What the per-key reads give: every key reading its source's evidence afresh.
        golden_reach_search.EVIDENCE_LOADS.clear()
        per_key = golden_reach_search._outstanding_text(golden_reach_search.outstanding_rows())
        self.assertTrue(all(n >= len(self.KEYS) for n in self.loads().values()), self.loads())
        text, loads = self.report()
        self.assertEqual(dict.fromkeys(self.FILES, 1), loads, "each evidence file is read once per report")
        self.assertEqual(per_key, text, "the snapshot changes no byte of the report")
        items = [line.split("\t")[:3] for line in text.splitlines()[1:]]
        build = self.head[:12]
        self.assertEqual(
            [
                row
                for key in self.KEYS
                for row in (
                    [key, self.SOURCE, self.candidate(key, "unprobed")],
                    [key, self.SOURCE, self.candidate(key, "reaching")],
                    [key, self.SOURCE, self.candidate(key, "broken")],
                )
            ],
            items,
        )
        self.assertIn(f"\tunprobed on build {build}\t", text)
        self.assertIn(f"\t{golden_reach_search.HISTORICAL_SCREEN}\t", text)
        telemetry = os.environ.get("GOLDEN_REACH_LOAD_TELEMETRY")
        if telemetry:
            Path(telemetry).parent.mkdir(parents=True, exist_ok=True)
            Path(telemetry).write_text(
                json.dumps({"schema": 1, "keys": len(self.KEYS), "sources": {self.SOURCE: loads}}, sort_keys=True)
                + "\n",
                encoding="utf-8",
                newline="\n",
            )

    def test_a_later_report_reads_the_evidence_as_it_changed(self) -> None:
        self.file_evidence()
        before, _loads = self.report()
        key = self.KEYS[0]
        golden_reach_search.file_probes(
            self.SOURCE,
            key,
            [
                {
                    "key": key,
                    "candidate": self.candidate(key, name),
                    "status": "generated",
                    "build": self.head[:12],
                    "reached": [],
                }
                for name in ("unprobed", "reaching")
            ],
        )
        after, loads = self.report()
        self.assertIn(self.candidate(key, "unprobed"), before)
        self.assertNotIn(self.candidate(key, "unprobed"), after, "the next report reads the probe just filed")
        self.assertNotIn(golden_reach_search.HISTORICAL_SCREEN + "\t", after.split(self.KEYS[1], 1)[0])
        self.assertEqual(dict.fromkeys(self.FILES, 1), loads)
        self.assertEqual(golden_reach_search._outstanding_text(golden_reach_search.outstanding_rows()), after)


_budget_spec = importlib.util.spec_from_file_location(
    "arm_search_loads_budget", REPO / "tools" / "golden-reach" / "arm-search-loads-budget.py"
)
assert _budget_spec and _budget_spec.loader
arm_search_loads_budget = importlib.util.module_from_spec(_budget_spec)
_budget_spec.loader.exec_module(arm_search_loads_budget)


class ArmSearchLoadsBudgetTests(unittest.TestCase):
    """`arm-search-loads-budget.py` reports the telemetry it is given, and refuses telemetry it cannot trust."""

    FILES: ClassVar[dict[str, int]] = {"records.tsv": 1, "probe.jsonl": 1, "screens.jsonl": 1, "census-refused.tsv": 1}

    def run_budget(self, telemetry: object | None) -> tuple[dict, str]:
        with tempfile.TemporaryDirectory() as scratch:
            path, result = Path(scratch) / "loads.json", Path(scratch) / "result.json"
            if telemetry is not None:
                path.write_text(json.dumps(telemetry), encoding="utf-8", newline="\n")
            with (
                mock.patch.dict(os.environ, {"ONEBUDGETSPEC_RESULT": str(result)}),
                contextlib.redirect_stdout(io.StringIO()) as printed,
            ):
                self.assertEqual(0, arm_search_loads_budget.main(["--telemetry", str(path)]))
            return json.loads(result.read_text(encoding="utf-8")), printed.getvalue()

    def test_the_figure_is_the_most_reads_of_any_source_s_evidence_file(self) -> None:
        reported, printed = self.run_budget({"schema": 1, "keys": 5, "sources": {"sourcegraph": self.FILES}})
        self.assertEqual(1, reported["value"])
        self.assertEqual({"keys": 5, "loads": {"sourcegraph": self.FILES}}, json.loads(reported["detail"]))
        self.assertEqual("arm-search-evidence-loads: 1\n", printed)
        per_key = {"records.tsv": 15, "probe.jsonl": 10, "screens.jsonl": 5, "census-refused.tsv": 5}
        reported, _printed = self.run_budget({"schema": 1, "keys": 5, "sources": {"sourcegraph": per_key}})
        self.assertEqual(15, reported["value"])

    def test_missing_or_incomplete_telemetry_names_the_target_that_records_it(self) -> None:
        for telemetry, message in (
            (None, "is missing"),
            ({"schema": 1, "keys": 5, "sources": {}}, "incomplete telemetry"),
            ({"schema": 1, "keys": 5, "sources": {"sourcegraph": {"records.tsv": 1}}}, "incomplete telemetry"),
            ({"schema": 1, "keys": 215, "sources": {"sourcegraph": self.FILES}}, "one report of 5 keys"),
            ({"schema": 2}, "not schema-1"),
        ):
            with self.subTest(message=message), tempfile.TemporaryDirectory() as scratch:
                path = Path(scratch) / "loads.json"
                if telemetry is not None:
                    path.write_text(json.dumps(telemetry), encoding="utf-8", newline="\n")
                with self.assertRaises(SystemExit) as refused:
                    arm_search_loads_budget.main(["--telemetry", str(path)])
                self.assertIn(message, str(refused.exception))
                self.assertIn("golden-reach:test-reach", str(refused.exception))


class ArmSearchNetworkStageTests(_StageScratch):
    """`query` and `fetch-pins` through the real guarded acquirer, against a loopback server."""

    def setUp(self) -> None:
        super().setUp()
        server = _LoopbackServer(("127.0.0.1", 0), _Loopback)
        self.loopback = server
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}"
        environment = mock.patch.dict(os.environ, {"CROZIER_GITHUB_API_URL": url, "GITHUB_TOKEN": "offline-test-token"})
        environment.start()
        self.addCleanup(environment.stop)
        options = {
            "github_url": url,
            "sourcegraph_url": url,
            "raw_github_url": url,
            "code_search_spacing_s": 0.01,
            "code_search_refusal_cooldown_s": 0.01,
            "sourcegraph_spacing_s": 0.01,
            "sourcegraph_refusal_cooldown_s": 0.01,
        }
        self.addCleanup(setattr, golden_reach_search, "ACQUIRER_OPTIONS", golden_reach_search.ACQUIRER_OPTIONS)
        golden_reach_search.ACQUIRER_OPTIONS = options

    def test_query_and_screen_skip_opaque_inputs_and_reject_unknown_versions(self) -> None:
        base = f"http://127.0.0.1:{self.loopback.server_port}"
        self.loopback.extra_items = [
            {
                "repository": {"full_name": "fern-api/fern"},
                "path": "harbor-metering/api.yaml",
                "sha": "c" * 40,
                "url": f"{base}/repos/fern-api/fern/contents/harbor-metering/api.yaml?ref={_Loopback.COMMIT}",
            }
        ]
        queries = self.scratch / "queries.tsv"
        queries.write_text(
            f"key\tsource\tphrasing\n{self.KEY}\tgithub-code-search\tanyOf oneOf\n"
            f"{self.KEY}\tgithub-code-search\toneOf anyOf\n",
            encoding="utf-8",
            newline="\n",
        )
        self.addCleanup(setattr, golden_reach_search, "QUERIES", golden_reach_search.QUERIES)
        golden_reach_search.QUERIES = queries
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0, golden_reach_search.main(["query", "--source", "github-code-search", "--key", self.KEY])
            )
        rows = golden_reach_search.read_records("github-code-search")
        excluded = [
            row for row in rows if row["kind"] == "document" and row["subject"].startswith("screened-nonpublic-input:")
        ]
        self.assertEqual(1, len(excluded))
        token = excluded[0]["subject"]
        self.assertRegex(
            token,
            r"^screened-nonpublic-input:v2:[0-9a-f]{32}:[1-9][0-9]*@screened-nonpublic-input:v2:[0-9a-f]{32}:[1-9][0-9]*$",
        )
        self.assertEqual("not-run: screened by repository rule", excluded[0]["result"])
        self.assertFalse(any("fern-api/fern/contents" in path for path in self.loopback.requests))
        self.assertNotIn(token, golden_reach_search.candidate_index("github-code-search"))
        unreadable = {
            "key": self.KEY,
            "kind": "document",
            "subject": f"example/delayed:metering.yaml@{_Loopback.COMMIT}",
            "result": "unreadable: parser refused the document",
            "file": "candidates.jsonl",
        }
        golden_reach_search.replace_records("github-code-search", [*rows, unreadable])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["render", "--key", self.KEY]))
            self.assertEqual(0, golden_reach_search.main(["outstanding"]))
        outstanding = (golden_reach_search.EVIDENCE / "outstanding.tsv").read_text(encoding="utf-8")
        self.assertNotIn(token, outstanding)
        rendered = (golden_reach_search.EVIDENCE / "searches" / f"{self.KEY}.md").read_text(encoding="utf-8")
        summary = next(line for line in rendered.splitlines() if line.startswith("| `github-code-search` |"))
        self.assertEqual(["1", "1", "0"], [cell.strip() for cell in summary.split("|")[2:5]])
        self.assertIn(unreadable["subject"], outstanding)
        self.assertIn(unreadable["result"], outstanding)
        # A historical census result remains historical rather than becoming a new probe.
        excluded[0]["result"] = "census 1"
        golden_reach_search.replace_records("github-code-search", rows)
        self.assertNotIn(
            token, [name for name, _ in golden_reach_search.declarers("github-code-search", self.KEY, None)]
        )
        directory = golden_reach_search.EVIDENCE / "github-code-search"
        original = (directory / "records.tsv").read_bytes()
        requests = list(self.loopback.requests)
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(
                0,
                golden_reach_search.main(
                    ["screen", "--source", "github-code-search", "--key", self.KEY, "--candidate", token]
                ),
            )
        self.assertIn("screened by repository rule", printed.getvalue())
        self.assertEqual(original, (directory / "records.tsv").read_bytes())
        self.assertFalse((directory / "screens.jsonl").exists())
        self.assertEqual(requests, self.loopback.requests)
        (directory / "records.tsv").write_bytes(original.replace(b":v2:", b":v3:"))
        with self.assertRaisesRegex(SystemExit, "unsupported opaque identity version v3"):
            golden_reach_search.main(
                [
                    "screen",
                    "--source",
                    "github-code-search",
                    "--key",
                    self.KEY,
                    "--candidate",
                    f"example/api:openapi.yaml@{_Loopback.COMMIT}",
                ]
            )
        (directory / "records.tsv").write_bytes(original)
        self.assertEqual(requests, self.loopback.requests)
        with self.assertRaisesRegex(SystemExit, "unsupported opaque identity version v3"):
            golden_reach_search.main(
                [
                    "screen",
                    "--source",
                    "github-code-search",
                    "--key",
                    self.KEY,
                    "--candidate",
                    token.replace(":v2:", ":v3:"),
                ]
            )
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    ["screen", "--source", "github-code-search", "--key", self.KEY, "--candidate", token]
                ),
            )
        self.assertEqual(requests, self.loopback.requests)
        invalid_subject = token.split("@", 1)[0] + "@" + _Loopback.COMMIT
        with self.assertRaisesRegex(SystemExit, "opaque subject requires an opaque revision token"):
            golden_reach_search.main(
                ["screen", "--source", "github-code-search", "--key", self.KEY, "--candidate", invalid_subject]
            )
        self.assertEqual(requests, self.loopback.requests)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0,
                golden_reach_search.main(
                    ["screen", "--source", "github-code-search", "--key", self.KEY, "--candidate", token]
                ),
            )

    def test_a_query_records_each_phrasing_s_answer_and_censuses_what_it_fetched(self) -> None:
        queries = self.scratch / "queries.tsv"
        queries.write_text(
            f"key\tsource\tphrasing\n{self.KEY}\tgithub-code-search\tanyOf oneOf\n"
            f"{self.KEY}\tgithub-code-search\trefused anyOf\n",
            encoding="utf-8",
            newline="\n",
        )
        self.addCleanup(setattr, golden_reach_search, "QUERIES", golden_reach_search.QUERIES)
        golden_reach_search.QUERIES = queries
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0, golden_reach_search.main(["query", "--source", "github-code-search", "--key", self.KEY])
            )
        rows = {(r["kind"], r["subject"]): r["result"] for r in golden_reach_search.read_records("github-code-search")}
        self.assertEqual("2", rows[("query", "anyOf oneOf")])
        self.assertEqual("unanswered: HTTP 422 refused", rows[("query", "refused anyOf")])
        self.assertEqual("census 1", rows[("document", f"example/api:openapi.yaml@{_Loopback.COMMIT}")])
        self.assertIn(("wait", "github-code-search guard log rate-limit-calls.jsonl"), rows)

    def test_a_sourcegraph_query_acquires_its_matches_censuses_them_and_files_a_refusal_unanswered(self) -> None:
        """Sourcegraph's stream → the acquirer's pinned raw read → the census count →
        the search's records, with a refused phrasing filed unanswered and the search
        going on to the next."""
        queries = self.scratch / "queries.tsv"
        queries.write_text(
            f"key\tsource\tphrasing\n{self.KEY}\tsourcegraph\trefused anyOf\n{self.KEY}\tsourcegraph\tanyOf oneOf\n",
            encoding="utf-8",
            newline="\n",
        )
        self.addCleanup(setattr, golden_reach_search, "QUERIES", golden_reach_search.QUERIES)
        golden_reach_search.QUERIES = queries
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["query", "--source", "sourcegraph", "--key", self.KEY]))
        self.assertTrue(printed.getvalue().startswith("golden-reach-search: sourcegraph: "), printed.getvalue())
        # Records name the candidate as the index does, `<owner>/<repo>:<path>`,
        # whatever host prefix Sourcegraph's own repository field carries.
        candidate = f"example/api:openapi.yaml@{_Loopback.COMMIT}"
        rows = {(r["kind"], r["subject"]): r["result"] for r in golden_reach_search.read_records("sourcegraph")}
        self.assertEqual("1", rows[("query", "anyOf oneOf")])
        self.assertEqual(
            f"unanswered: Sourcegraph refused search 'refused anyOf': HTTP 400; key {self.KEY} outstanding",
            rows[("query", "refused anyOf")],
        )
        self.assertEqual("census 1", rows[("document", candidate)])
        self.assertIn(("wait", "sourcegraph guard log raw-github-calls.jsonl"), rows)
        directory = golden_reach_search.EVIDENCE / "sourcegraph"
        logged = [json.loads(line) for line in (directory / "queries.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(
            {("refused anyOf", "refused"), ("anyOf oneOf", "answered")},
            {(row["query"], row["outcome"]) for row in logged},
        )
        refused = next(row for row in logged if row["outcome"] == "refused")
        self.assertEqual(400, refused["status"])
        acquired = [
            json.loads(line) for line in (directory / "candidates.jsonl").read_text(encoding="utf-8").splitlines()
        ]
        self.assertEqual(
            [("github.com/example/api", "openapi.yaml", _Loopback.COMMIT, "declares")],
            [(row["repository"], row["path"], row["commit"], row["disposition"]) for row in acquired],
        )
        declaring = textwrap.dedent(self.DECLARING).encode("utf-8")
        self.assertEqual(hashlib.sha256(declaring).hexdigest(), acquired[0]["sha256"])
        # The cached document the census read is the one a later probe resolves the candidate to.
        self.assertEqual(
            [candidate], [name for name, _path in golden_reach_search.declarers("sourcegraph", self.KEY, None)]
        )

    def test_screen_measures_a_queried_candidate_through_the_guarded_acquirer_and_pinned_fern(self) -> None:
        """The whole journey: query, then `screen` reads the bytes and the licence at the
        candidate's commit through the acquirer's raw route, runs the stub `fern`, and
        files every outcome with its exit status, pins and committed redacted log."""
        queries = self.scratch / "queries.tsv"
        queries.write_text(
            f"key\tsource\tphrasing\n{self.KEY}\tgithub-code-search\tanyOf oneOf\n"
            f"{self.KEY}\tgithub-code-search\toneOf anyOf\n",
            encoding="utf-8",
            newline="\n",
        )
        self.addCleanup(setattr, golden_reach_search, "QUERIES", golden_reach_search.QUERIES)
        golden_reach_search.QUERIES = queries
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(
                0, golden_reach_search.main(["query", "--source", "github-code-search", "--key", self.KEY])
            )
        candidate = f"example/api:openapi.yaml@{_Loopback.COMMIT}"
        with self.fern("pass"), contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(
                0,
                golden_reach_search.main(
                    [
                        "screen",
                        "--source",
                        "github-code-search",
                        "--key",
                        self.KEY,
                        "--candidate",
                        candidate,
                        "--timeout",
                        "30",
                    ]
                ),
            )
        self.assertEqual(
            f"golden-reach-search: github-code-search: {candidate} — licence passed, ref passed, fern passed\n",
            printed.getvalue(),
        )
        directory = golden_reach_search.EVIDENCE / "github-code-search"
        row = json.loads((directory / "screens.jsonl").read_text(encoding="utf-8").splitlines()[-1])
        record = row["measured"]
        self.assertEqual([], golden_reach_search.SCREEN.measured_failures(record, directory))
        self.assertEqual(
            "passed: no info.license, LICENSE at the pinned commit reads as Apache-2.0, which the corpus rule admits",
            row["licence"],
        )
        self.assertEqual(
            ("200", "LICENSE:200", "check 0, generate 0"),
            (record["ref"]["exit"], record["licence"]["exit"], record["fern"]["exit"]),
        )
        cli, _name, version, _config = golden_reach_search.corpus_fern_pins()
        self.assertEqual(
            (cli, version), (record["fern"]["pins"]["fern_cli"], record["fern"]["pins"]["generator_version"])
        )
        declaring = textwrap.dedent(self.DECLARING).encode("utf-8")
        self.assertEqual(hashlib.sha256(declaring).hexdigest(), record["document"]["sha256"])
        for name in ("licence", "ref", "fern"):
            log = directory / record[name]["log"]
            self.assertEqual(record[name]["log_sha256"], hashlib.sha256(log.read_bytes()).hexdigest())
            self.assertNotIn("offline-test-token", log.read_text(encoding="utf-8"))
        # Both reads went through the acquirer's raw lane, and its log is filed as evidence.
        calls = [
            json.loads(line) for line in (directory / "raw-github-calls.jsonl").read_text(encoding="utf-8").splitlines()
        ]
        self.assertEqual(["openapi.yaml", "LICENSE"], [c["url"].rsplit("/", 1)[1] for c in calls][-2:])
        rows = {(r["kind"], r["subject"]): r["result"] for r in golden_reach_search.read_records("github-code-search")}
        self.assertEqual("passed", rows[("screen", f"{candidate} fern")])
        self.assertIn(("wait", "github-code-search guard log raw-github-calls.jsonl"), rows)

    def test_continuations_preserve_opaque_history_without_fetching(self) -> None:
        self.loopback.requests = []

        def token(number: int) -> str:
            return golden_reach_search.INDEX.make_opaque_identity("c" * 32, number)

        subject = f"{token(1)}@{token(2)}"
        directory = golden_reach_search.EVIDENCE / "github-code-search"
        directory.mkdir(parents=True)
        ledger = directory / "candidates.jsonl"
        ledger.write_text(
            json.dumps(
                {
                    "key": self.KEY,
                    "repository": "example/copied-input",
                    "path": token(1),
                    "commit": token(2),
                    "sha256": token(3),
                    "document": token(4),
                    "disposition": "parse-failure",
                }
            )
            + "\n",
            encoding="utf-8",
            newline="\n",
        )
        golden_reach_search.replace_records(
            "github-code-search",
            [
                {
                    "key": self.KEY,
                    "kind": "document",
                    "subject": subject,
                    "result": "unreadable: parser refused the document",
                    "file": ledger.name,
                }
            ],
        )
        refusal = directory / golden_reach_search.REFUSED_FILE
        refusal.write_text(
            "\t".join(golden_reach_search.REFUSED_FIELDS)
            + "\n"
            + f"{subject}\t{token(3)}\tpinned-parser\tsyntax\thistorical reading\n",
            encoding="utf-8",
            newline="\n",
        )
        probe = {"key": self.KEY, "candidate": subject, "status": "ok", "reached": ["site"], "build": self.head[:12]}
        (directory / "probe.jsonl").write_text(json.dumps(probe) + "\n", encoding="utf-8", newline="\n")
        screen = {"key": self.KEY, "candidate": subject, "fern": "failed: previous refusal"}
        (directory / "screens.jsonl").write_text(json.dumps(screen) + "\n", encoding="utf-8", newline="\n")
        rescreen = directory / golden_reach_search.RESCREEN_FILE
        rescreen.write_text(
            json.dumps({"candidate": subject, "sha256": token(3), "exit": 1, "diagnostic": "historical refusal"})
            + "\n",
            encoding="utf-8",
            newline="\n",
        )
        original = {
            path: path.read_bytes()
            for path in (ledger, refusal, rescreen, directory / "screens.jsonl", directory / "records.tsv")
        }
        for stage in ("recensus", "refuse", "fern-rescreen"):
            with self.subTest(stage=stage), contextlib.redirect_stdout(io.StringIO()) as printed:
                self.assertEqual(
                    0,
                    golden_reach_search.main(
                        [
                            stage,
                            "--source",
                            "github-code-search",
                            *(["--key", self.KEY] if stage == "fern-rescreen" else []),
                        ]
                    ),
                )
            self.assertIn("1 opaque v2 record(s) screened by repository rule", printed.getvalue())
            self.assertEqual(1, len(printed.getvalue().splitlines()))
            self.assertEqual([], self.loopback.requests)
            for path, data in original.items():
                self.assertEqual(data, path.read_bytes(), str(path))
        ledger.write_bytes(original[ledger].replace(b":v2:", b":v3:"))
        with self.assertRaisesRegex(SystemExit, "unsupported opaque identity version v3"):
            golden_reach_search.main(["recensus", "--source", "github-code-search"])
        self.assertEqual([], self.loopback.requests)
        ledger.write_bytes(original[ledger])
        refusal.write_bytes(
            original[refusal].replace(token(3).encode("utf-8"), token(3).replace(":v2:", ":v3:").encode("utf-8"))
        )
        with self.assertRaisesRegex(SystemExit, "unsupported opaque identity version v3"):
            golden_reach_search.main(["refuse", "--source", "github-code-search"])
        self.assertEqual([], self.loopback.requests)
        refusal.write_bytes(original[refusal])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["recensus", "--source", "github-code-search"]))
        self.assertEqual([], self.loopback.requests)

    def test_fetch_pins_skips_opaque_history_and_refuses_invalid_versions(self) -> None:
        token = "screened-nonpublic-input:v2:" + "d" * 32 + ":31"
        shared = golden_reach_search.SURFACE / "witness-search-github-publisher-trees"
        shared.mkdir(parents=True)
        ledger = shared / "documents.jsonl"
        original = json.dumps({"repository": "fern-api/fern", "path": token, "commit": token, "blob": token}) + "\n"
        ledger.write_text(original, encoding="utf-8", newline="\n")
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["fetch-pins", "--root", str(self.root)]))
        self.assertIn("1 opaque v2 record(s) screened by repository rule", printed.getvalue())
        self.assertEqual(original, ledger.read_text(encoding="utf-8"))
        self.assertEqual([], getattr(self.loopback, "requests", []))
        self.assertEqual([], golden_reach_search.pinned_listing("github-publisher-trees"))
        ledger.write_text(original.replace(":v2:", ":v3:"), encoding="utf-8", newline="\n")
        with self.assertRaisesRegex(SystemExit, "unsupported opaque identity version v3"):
            golden_reach_search.main(["fetch-pins", "--root", str(self.root)])
        self.assertEqual([], getattr(self.loopback, "requests", []))
        ledger.write_text(original, encoding="utf-8", newline="\n")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, golden_reach_search.main(["fetch-pins", "--root", str(self.root)]))
        self.assertEqual([], getattr(self.loopback, "requests", []))

    def test_fetch_pins_resolves_a_local_copy_fetches_a_missing_one_and_leaves_a_wrong_blob_unresolved(self) -> None:
        fetched = textwrap.dedent(self.DECLARING).encode("utf-8") + b"# no local copy holds these bytes\n"
        pins = [
            {
                "repository": "example/api",
                "path": "a.yaml",
                "commit": _Loopback.COMMIT,
                "blob": golden_reach_search.git_blob((self.root / "a.yaml").read_bytes()),
            },
            {
                "repository": "example/api",
                "path": "fetched.yaml",
                "commit": _Loopback.COMMIT,
                "blob": golden_reach_search.git_blob(fetched),
            },
            {"repository": "example/api", "path": "gone.yaml", "commit": _Loopback.COMMIT, "blob": "0" * 40},
        ]
        shared = golden_reach_search.SURFACE / "witness-search-github-publisher-trees"
        shared.mkdir(parents=True)
        (shared / "documents.jsonl").write_text(
            "".join(json.dumps(p) + "\n" for p in pins), encoding="utf-8", newline="\n"
        )
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(0, golden_reach_search.main(["fetch-pins", "--root", str(self.root)]))
        self.assertEqual(
            "golden-reach-search: github-publisher-trees: 3 pins, 1 fetched, 1 unresolved\n", printed.getvalue()
        )
        listing = {
            row["document"]: row["sha256"] for row in golden_reach_search.pinned_listing("github-publisher-trees")
        }
        self.assertEqual(hashlib.sha256((self.root / "a.yaml").read_bytes()).hexdigest(), listing["a.yaml"])
        self.assertEqual(hashlib.sha256(fetched).hexdigest(), listing["fetched.yaml"])
        self.assertEqual("", listing["gone.yaml"])


WITHOUT_POSIX = Path(__file__).resolve().parent / "without-posix-modules"
# The maintenance scripts `check` drives on every OS, Windows included, so each must
# import without the POSIX-only modules; the rate-limit guard comes in through the
# ones that search.
PORTABLE_SCRIPTS = (
    "tools/surface-census/golden-reach.py",
    "tools/surface-census/golden-reach-search.py",
    "tools/llmlint/llmlint-diff.py",
    "tools/surface-census/openapi-surface-census.py",
    "tools/witness-search/witness-scrape-wide.py",
    "tools/witness-search/witness-search-github.py",
    "tools/witness-search/witness_screen.py",
)
LOCK_HOLDER = """\
import importlib.util, os, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("golden_reach_search", sys.argv[1])
search = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = search
spec.loader.exec_module(search)
scratch, key = Path(sys.argv[2]), sys.argv[3]
search.CACHE, search.EVIDENCE = scratch / "cache", scratch / "evidence"
search.CACHE.mkdir(parents=True, exist_ok=True)
log = os.open(scratch / "held.log", os.O_WRONLY | os.O_APPEND | os.O_CREAT)
with search.exclusive_lock(search.CACHE / "jentic.probe.lock"):
    os.write(log, f"enter {key}\\n".encode("utf-8"))
    time.sleep(0.3)
    os.write(log, f"leave {key}\\n".encode("utf-8"))
search.file_probes("jentic", key, [{"key": key, "candidate": "a.yaml", "status": "generated", "reached": []}])
print("fcntl" if search.fcntl else "msvcrt" if search.msvcrt else "exclusive-create")
"""


def python_env(*, posix_modules: bool) -> dict[str, str]:
    """This environment with the POSIX-only modules importable or, as on Windows, not."""
    kept = [p for p in os.environ.get("PYTHONPATH", "").split(os.pathsep) if p and Path(p).resolve() != WITHOUT_POSIX]
    return dict(os.environ, PYTHONPATH=os.pathsep.join(kept if posix_modules else [str(WITHOUT_POSIX), *kept]))


class WithoutPosixModulesTests(unittest.TestCase):
    """The scripts run where `fcntl` and the other POSIX-only modules do not exist.

    Windows has none of them; the `check (windows-latest)` leg is where this
    used to fail, at import. `just test-fixtures-coverage` also runs this whole
    suite under the same condition.
    """

    def test_the_shadow_makes_every_posix_only_module_unimportable(self) -> None:
        for name in ("fcntl", "grp", "pwd", "resource", "termios"):
            with self.subTest(name):
                run = subprocess.run(
                    [sys.executable, "-c", f"import {name}"],
                    capture_output=True,
                    text=True,
                    env=python_env(posix_modules=False),
                    encoding="utf-8",
                )
                self.assertNotEqual(0, run.returncode)
                self.assertIn(f"import of {name} halted", run.stderr)

    def test_every_script_runs_its_command_line_without_them(self) -> None:
        for script in PORTABLE_SCRIPTS:
            with self.subTest(script):
                run = subprocess.run(
                    [sys.executable, str(REPO / script), "--help"],
                    capture_output=True,
                    text=True,
                    env=python_env(posix_modules=False),
                    encoding="utf-8",
                )
                self.assertEqual(0, run.returncode, run.stderr)
                self.assertIn("usage:", run.stdout)

    def test_the_probe_lock_admits_one_process_at_a_time_with_or_without_them(self) -> None:
        for posix_modules in (True, False):
            with self.subTest(posix_modules=posix_modules), tempfile.TemporaryDirectory() as scratch:
                keys = ("k1", "k2", "k3")
                holders = [
                    subprocess.Popen(
                        [
                            sys.executable,
                            "-c",
                            LOCK_HOLDER,
                            str(REPO / "tools" / "surface-census" / "golden-reach-search.py"),
                            scratch,
                            key,
                        ],
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        text=True,
                        env=python_env(posix_modules=posix_modules),
                        encoding="utf-8",
                    )
                    for key in keys
                ]
                mechanisms = set()
                for holder in holders:
                    out, err = holder.communicate(timeout=120)
                    self.assertEqual(0, holder.returncode, err)
                    mechanisms.add(out.strip())
                if not posix_modules:
                    self.assertNotIn("fcntl", mechanisms)
                elif os.name != "nt":
                    self.assertEqual({"fcntl"}, mechanisms)
                held = (Path(scratch) / "held.log").read_text(encoding="utf-8").split()
                spans = [held[i : i + 4] for i in range(0, len(held), 4)]
                self.assertEqual(len(keys), len(spans), held)
                for enter, key, leave, same in spans:
                    self.assertEqual(("enter", "leave", key), (enter, leave, same), f"two holders overlapped: {held}")
                self.assertEqual(
                    set(keys),
                    {
                        row["key"]
                        for row in golden_reach_search.read_jsonl(
                            Path(scratch) / "evidence" / "jentic" / "probe.jsonl", ("key",), ""
                        )
                    },
                )
                self.assertFalse(any(Path(scratch, "cache").glob("*.held")), "a released lock left its marker")


# A measurement process that dies abruptly part-way through `measure_planned`: it
# measures stand-in entries (the instrumented runs' place), logs each run it starts,
# and exits without cleanup on the run named by `stop`, once every earlier result is
# checkpointed, as a killed or timed-out measurement would.
_INTERRUPTED_MEASUREMENT = """
import importlib.util, json, os, sys, time
from pathlib import Path
script, root, key, plan, log, stop = sys.argv[1:7]
spec = importlib.util.spec_from_file_location("golden_reach", script)
reach = importlib.util.module_from_spec(spec)
sys.modules["golden_reach"] = reach
spec.loader.exec_module(reach)
plan, key = json.loads(plan), json.loads(key)
checkpoint = reach.Checkpoint.open(Path(root), key)
functions = plan["functions"]
resumed = (checkpoint.done("tests", functions, "b" * 40), checkpoint.done("fixtures", functions, "b" * 40))

def measured(name, kind):
    with open(log, "a", encoding="utf-8") as handle:
        handle.write(f"{kind} {name}\\n")
    if name == stop:
        earlier = [n for n in plan[kind] if n < name and n not in resumed[0 if kind == "tests" else 1]]
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline and not all((Path(root) / kind / f"{n}.json").is_file() for n in earlier):
            time.sleep(0.01)
        os._exit(9)
    return {"commit": "a" * 40, "regions": {"src/lib.rs::f": [0]}}

reach.measure_planned(
    plan["tests"], plan["fixtures"], checkpoint, resumed,
    lambda name: (measured(name, "tests"), None), lambda name: measured(name, "fixtures"),
)
print("finished")
"""


class ResumableMeasurementTests(unittest.TestCase):
    """An interrupted reach measurement resumes from its checkpoint and publishes nothing partial (#1085)."""

    FUNCTIONS: ClassVar[dict] = {"src/lib.rs::f": {"regions": [[0, 0, 0, 1]]}}
    TESTS: ClassVar[list[str]] = [f"t{n}_matches_fern_output" for n in range(6)]
    FIXTURES: ClassVar[list[str]] = ["f0", "f1", "f2"]

    def key(self, **change: Any) -> dict[str, str]:
        inputs = {
            "tree_id": "c" * 40,
            "versions": ("1.96.0 abc host", "22.1.2"),
            "functions": self.FUNCTIONS,
            "tests": self.TESTS,
            "fixtures": dict.fromkeys(self.FIXTURES, ()),
        }
        inputs.update(change)
        return golden_reach.checkpoint_key(**inputs)

    def interrupted(self, root: Path, log: Path, stop: str) -> subprocess.CompletedProcess[str]:
        plan = {"tests": self.TESTS, "fixtures": self.FIXTURES, "functions": self.FUNCTIONS}
        return subprocess.run(
            [
                sys.executable,
                "-c",
                _INTERRUPTED_MEASUREMENT,
                str(SCRIPT),
                str(root),
                json.dumps(self.key()),
                json.dumps(plan),
                str(log),
                stop,
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )

    @staticmethod
    def checkpointed(root: Path, kind: str) -> set[str]:
        return {path.stem for path in (root / kind).glob("*.json")}

    @staticmethod
    def started(log: Path) -> list[str]:
        lines = log.read_text(encoding="utf-8").splitlines() if log.is_file() else []
        log.unlink(missing_ok=True)
        return lines

    def test_an_interrupted_measurement_re_measures_only_what_it_had_not_finished(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            root, log = Path(scratch) / "checkpoint", Path(scratch) / "started.log"
            # Killed during the golden tests: the two it finished are kept.
            run = self.interrupted(root, log, self.TESTS[2])
            self.assertEqual(9, run.returncode, run.stderr)
            self.assertEqual([f"tests {t}" for t in self.TESTS[:3]], self.started(log))
            self.assertEqual(set(self.TESTS[:2]), self.checkpointed(root, "tests"))
            # Resumed, then killed during the fixtures: no finished test runs again.
            run = self.interrupted(root, log, "f1")
            self.assertEqual(9, run.returncode, run.stderr)
            self.assertEqual([f"tests {t}" for t in self.TESTS[2:]] + ["fixtures f0", "fixtures f1"], self.started(log))
            self.assertEqual(
                (set(self.TESTS), {"f0"}), (self.checkpointed(root, "tests"), self.checkpointed(root, "fixtures"))
            )
            # Resumed again in this process: only the two missing fixtures are measured.
            checkpoint = golden_reach.Checkpoint.open(root, self.key())
            head = "d" * 40
            resumed = (
                checkpoint.done("tests", self.FUNCTIONS, head),
                checkpoint.done("fixtures", self.FUNCTIONS, head),
            )
            measured: list[str] = []
            entry = {"commit": head, "regions": {"src/lib.rs::f": [0]}}
            tests, fixtures = golden_reach.measure_planned(
                self.TESTS,
                self.FIXTURES,
                checkpoint,
                resumed,
                lambda name: (measured.append(name), (entry, None))[1],
                lambda name: (measured.append(name), entry)[1],
            )
            self.assertEqual(["f1", "f2"], measured)
            self.assertEqual((set(self.TESTS), set(self.FIXTURES)), (set(tests), set(fixtures)))
            self.assertTrue(all(e["commit"] == head for e in [*tests.values(), *fixtures.values()]))

    def test_a_checkpoint_of_other_inputs_is_not_resumed(self) -> None:
        changes = {
            "source content": {"tree_id": "e" * 40},
            "toolchain": {"versions": ("1.97.0 def host", "22.1.2")},
            "instrumentation universe": {"functions": {"src/lib.rs::f": {"regions": [[0, 0, 0, 2]]}}},
            "population": {"tests": self.TESTS[:5]},
            "fixture audiences": {"fixtures": {**dict.fromkeys(self.FIXTURES, ()), "f2": ("internal",)}},
        }
        entry = {"commit": "a" * 40, "regions": {"src/lib.rs::f": [0]}}
        for component, change in changes.items():
            with self.subTest(component=component), tempfile.TemporaryDirectory() as scratch:
                root = Path(scratch) / "checkpoint"
                golden_reach.Checkpoint.open(root, self.key()).record("tests", self.TESTS[0], entry)
                other = self.key(**change)
                self.assertNotEqual(self.key(), other)
                checkpoint = golden_reach.Checkpoint.open(root, other)
                self.assertEqual({}, checkpoint.done("tests", self.FUNCTIONS, "a" * 40))
                self.assertEqual(set(), self.checkpointed(root, "tests"), "a checkpoint of other inputs is discarded")
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch) / "checkpoint"
            golden_reach.Checkpoint.open(root, self.key()).record("tests", self.TESTS[0], entry)
            (root / "tests" / f"{self.TESTS[1]}.json").write_text('{"commit": "a', encoding="utf-8")
            resumed = golden_reach.Checkpoint.open(root, self.key()).done("tests", self.FUNCTIONS, "a" * 40)
            self.assertEqual([self.TESTS[0]], list(resumed), "a matching checkpoint resumes; a torn entry is re-run")

    def test_nothing_is_returned_until_every_planned_result_has_succeeded(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch) / "checkpoint"
            checkpoint = golden_reach.Checkpoint.open(root, self.key())
            entry = {"commit": "a" * 40, "regions": {"src/lib.rs::f": [0]}}

            def measure(name: str) -> tuple[dict | None, str | None]:
                return (None, "assertion failed") if name == self.TESTS[3] else (entry, None)

            fixtures: list[str] = []
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as refused:
                golden_reach.measure_planned(
                    self.TESTS, self.FIXTURES, checkpoint, ({}, {}), measure, lambda n: fixtures.append(n) or entry
                )
            self.assertIn("1 golden test(s) failed", str(refused.exception))
            self.assertIn("5 that passed are checkpointed", str(refused.exception))
            self.assertEqual([], fixtures, "no fixture is measured past a failing golden test")
            self.assertEqual(set(self.TESTS) - {self.TESTS[3]}, self.checkpointed(root, "tests"))


class WorkerCountTests(unittest.TestCase):
    """A worker count or timeout below one is refused at the command line, not in an executor."""

    def test_each_entry_point_refuses_a_count_below_one(self) -> None:
        for script, argv in (
            ("golden-reach.py", ["measure", "--jobs", "0"]),
            ("golden-reach-search.py", ["walk", "--source", "jentic", "--root", ".", "--key", "k", "--jobs", "-2"]),
            ("golden-reach-search.py", ["probe", "--source", "jentic", "--key", "k", "--jobs", "four"]),
            ("golden-reach-search.py", ["probe", "--source", "jentic", "--key", "k", "--timeout", "0"]),
        ):
            with self.subTest(script=script, argv=argv):
                run = subprocess.run(
                    [sys.executable, str(REPO / "tools" / "surface-census" / script), *argv],
                    cwd=REPO,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                )
                self.assertEqual(2, run.returncode, run.stderr)
                self.assertIn(f"{argv[-1]!r} is not a whole number above zero", run.stderr)
                self.assertNotIn("Traceback", run.stderr)


class RecipeTests(unittest.TestCase):
    def test_the_recipes_drive_this_script_and_write_the_census_it_reads(self) -> None:
        body = recipe_body("golden-reach")
        self.assertIn("tools/surface-census/golden-reach.py measure", body)
        self.assertIn("openapi-surface-census.py --json > .local/golden-reach/census.json", body)
        self.assertIn("tools/surface-census/golden-reach.py report --write", body)
        self.assertIn("tools/surface-census/golden-reach.py report --write", recipe_body("golden-reach-report"))
        self.assertEqual(REPO / ".local" / "golden-reach", golden_reach.DEFAULT_OUT)


class CooccurrenceProofClassTests(unittest.TestCase):
    def read_reason(self, path: Path, reason: str):
        path.write_text(
            "\t".join(golden_reach.COOCCURRENCE_COLUMNS)
            + "\n"
            + "\t".join(
                (
                    "combo-dispatch",
                    "dispatch",
                    "/components/schemas/Dispatch",
                    "first: src/ir.rs::build ; second: src/emit.rs::generate",
                    reason,
                )
            )
            + "\n",
            encoding="utf-8",
        )
        return golden_reach.read_cooccurrence(path)

    def test_classes_round_trip_through_the_unchanged_audit_header(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "audit.tsv"
            for proof_class in ("interaction", "independent", "handwritten", "open"):
                search = "docs/openapi-surface/search/README.md" if proof_class in ("handwritten", "open") else None
                reason = f"class:{proof_class}" + (f" search:{search}" if search else "") + "; measured reason"
                with self.subTest(proof_class=proof_class):
                    rows, failures = self.read_reason(path, reason)
                    self.assertEqual([], failures)
                    self.assertEqual(proof_class, rows["combo-dispatch"].proof_class)
                    self.assertIsInstance(rows["combo-dispatch"].proof_class, golden_reach.CombinationProofClass)
                    self.assertEqual(search, rows["combo-dispatch"].search_record)
                    self.assertEqual(reason, rows["combo-dispatch"].why_no_branch)
                    self.assertEqual(5, len(path.read_text().splitlines()[0].split("\t")))

    def test_invalid_classes_and_search_paths_are_refused_then_recover(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "audit.tsv"
            for reason in (
                "class:gap; reason",
                "class:open; reason",
                "class:handwritten; reason",
                "class:interaction search:docs/search.md; reason",
                "class:independent search:docs/search.md; reason",
                "class:open search:/absolute.md; reason",
                "class:open search:../outside.md; reason",
                "class:open search:docs//search.md; reason",
                "class:open search:docs/search/; reason",
                "class:open search:./docs/search.md; reason",
                "class:open search:docs/./search.md; reason",
                r"class:open search:C:\outside.md; reason",
                r"class:open search:docs\search.md; reason",
                "class:interaction; ",
            ):
                with self.subTest(reason=reason):
                    _rows, failures = self.read_reason(path, reason)
                    self.assertTrue(failures, reason)
                    self.assertIn("combo-dispatch", "\n".join(failures))
            rows, failures = self.read_reason(path, "class:open search:docs/search.md; retry remains outstanding")
            self.assertEqual([], failures)
            self.assertEqual("open", rows["combo-dispatch"].proof_class)


if __name__ == "__main__":
    # Every case's seconds, for tools/ci-profile: unittest reports them from Python 3.12.
    if sys.version_info >= (3, 12):
        sys.argv[1:1] = ["--verbose", "--durations", "0"]
    else:
        print(
            f"unittest: per-case durations need Python 3.12 or later; this is {sys.version.split()[0]}", file=sys.stderr
        )
    unittest.main()
