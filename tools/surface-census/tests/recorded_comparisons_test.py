"""`just recorded-comparisons` over small stored Fern trees, with the crozier this checkout builds.

The stored trees are two committed goldens', laid out as the host's certified-tree store
keeps one, and their recorded results are what the departures ledger pins for them.
"""

from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import ModuleType
from typing import NamedTuple
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "tools" / "surface-census" / "recorded-comparisons.py"
CROZIER = ROOT / "target" / "debug" / ("crozier.exe" if os.name == "nt" else "crozier")
FIXTURES = ROOT / "tests" / "fixtures"
RECORD = Path("docs/byte-match-ledger-measurements")


class Row(NamedTuple):
    """One row of `comparisons.tsv`; its field names are the table's columns."""

    sha256: str
    document: str = ""
    mode: str = ""
    screens: str = ""
    pair_tree: str = "certified-tree store"
    fern_exit: str = ""
    compare_exit: str = ""
    files_compared: str = ""
    files_differing: str = ""
    departures_applied: str = ""
    outcome: str = ""
    refusal_class: str = ""
    detail: str = ""


MATCHING = ("descope-authzcache", "flask-example-heroku")
REFUSED = b"""openapi: 3.0.3
info: {title: t, version: "1"}
paths:
  /a:
    get:
      responses:
        "200": {$ref: "#/components/responses/Gone"}
"""
# A `content` map holding a scalar: the YAML parser's message quotes the document over several lines.
SCALAR_ENTRY = b"""openapi: 3.0.3
info: {title: Scalar entry, version: 1.0.0}
paths:
  /a:
    post:
      requestBody:
        content:
          application/json:
            schema: {type: string}
          required: true
      responses: {'200': {description: Done.}}
"""
SCALAR_REFUSAL = "crozier: could not parse OpenAPI document <spec>: error: line 10 column 21: expected mapping start"
REFUSAL = (
    "crozier: invalid OpenAPI document <spec>: unresolved-reference: "
    "paths//a/get/responses/200: #/components/responses/Gone"
)


def load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


certified_tree = load("certified_tree", ROOT / "tools/fern-goldens/certified_tree.py")
MODE = certified_tree.EnumMode.PYTHON_ENUMS
# A comparison names its stored tree through a reference command, which docs/compare.md rules out on Windows.
runs_a_comparison = unittest.skipIf(os.name == "nt", "crozier compare checks nothing on Windows")


def sha(body: bytes) -> str:
    return hashlib.sha256(body).hexdigest()


def write_table(path: Path, *rows: tuple[str, ...]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join("\t".join(row) + "\n" for row in rows), encoding="utf-8")


class RecordedComparisonsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.assertTrue(CROZIER.is_file(), f"no crozier at {CROZIER}; run cargo build -p crozier --bin crozier")
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.at = Path(scratch.name)
        (self.at / "documents").mkdir()
        ledger = (FIXTURES / "departures-ledger.tsv").read_text(encoding="utf-8").splitlines()
        self.rows: dict[str, Row] = {}
        self.trees: dict[str, Path] = {}
        for name in MATCHING:
            [source] = (FIXTURES / "corpus-sources" / name).iterdir()
            expected = FIXTURES / name / "expected"
            self.trees[name] = self.store(source.read_bytes(), expected)
            departures = sum(line.startswith(f"tests/fixtures/{name}/expected\t") for line in ledger)
            files = sum(1 for path in expected.rglob("*") if path.is_file()) - 1  # the golden's own provenance file
            self.record(name, source, "match", "0", str(files), str(departures), "")
        self.publish()

    def store(self, document: bytes, tree: Path) -> Path:
        """Publish `tree` as the pair's output for `document`; its path in the store."""
        kept = self.at / "documents" / sha(document)
        kept.write_bytes(document)
        with tempfile.TemporaryDirectory() as scratch:
            made = Path(scratch) / "tree"
            shutil.copytree(tree, made, ignore=shutil.ignore_patterns(".crozier-fern-golden.json"))
            return certified_tree.publish(kept, made, MODE, root=self.at / "trees") / "tree"

    def record(
        self, name: str, source: Path, outcome: str, status: str, files: str, departures: str, detail: str
    ) -> None:
        self.rows[name] = Row(
            sha256=sha(source.read_bytes()),
            document=f"example/{name}{source.suffix}",
            mode=MODE.value,
            fern_exit="0",
            compare_exit=status,
            files_compared=files,
            files_differing="0",
            departures_applied=departures,
            outcome=outcome,
            detail=detail,
        )

    def publish(self, *siblings: tuple[str, ...]) -> None:
        # A row Fern refused has no tree and is not compared.
        unbacked = Row("0" * 64, pair_tree="none (Fern did not generate)")
        write_table(self.at / "root" / RECORD / "comparisons.tsv", Row._fields, *self.rows.values(), unbacked)
        header = ("sha256", "path", "url", "sibling_sha256")
        write_table(self.at / "root" / RECORD / "comparison-siblings.tsv", header, *siblings)

    def options(self) -> list[str]:
        return [
            part for name in ("root", "documents", "fetched", "trees") for part in (f"--{name}", str(self.at / name))
        ]

    def run_command(self, *named: str, **environment: str) -> subprocess.CompletedProcess[str]:
        command = [sys.executable, str(SCRIPT), *named, *self.options(), "--crozier", str(CROZIER)]
        return subprocess.run(command, capture_output=True, text=True, env=os.environ | environment)

    def tree_of(self, name: str) -> Path:
        return self.trees[name]

    @runs_a_comparison
    def test_stored_trees_that_still_match_pass(self) -> None:
        # Bytecode a runtime check left in a stored tree is not Fern's output.
        cached = self.tree_of(MATCHING[0]) / "src" / "fern" / "__pycache__" / "client.cpython-314.pyc"
        cached.parent.mkdir()
        cached.write_bytes(b"\0")
        run = self.run_command()
        self.assertEqual((run.returncode, run.stderr), (0, ""))
        self.assertIn("all 2 rows have their recorded result (2 match, 0 crozier-refuses)", run.stdout)

    @runs_a_comparison
    def test_a_result_other_than_the_recorded_one_fails_naming_the_row(self) -> None:
        changed, same = MATCHING
        client = self.tree_of(changed) / "src" / "fern" / "client.py"
        client.write_text(client.read_text(encoding="utf-8") + "\nCHANGED = 1\n", encoding="utf-8")
        run = self.run_command()
        self.assertEqual(run.returncode, 1)
        self.assertIn(f"{self.rows[changed].sha256[:12]} python-enums (example/{changed}.", run.stderr)
        self.assertIn("outcome differs, recorded match; compare_exit 3, recorded 0", run.stderr)
        self.assertIn("files_differing 1, recorded 0", run.stderr)
        self.assertNotIn(same, run.stderr)
        self.assertIn("1 of 2 rows do not have their recorded result", run.stderr)

        only = self.run_command(self.rows[same].sha256)
        self.assertEqual((only.returncode, only.stderr), (0, ""))
        self.assertIn("all 1 rows", only.stdout)

    def test_a_missing_tree_or_document_fails_naming_the_row(self) -> None:
        treeless, documentless = MATCHING
        shutil.rmtree(self.tree_of(treeless).parent)
        (self.at / "documents" / self.rows[documentless].sha256).unlink()
        run = self.run_command()
        self.assertEqual(run.returncode, 1)
        self.assertRegex(run.stderr, rf"{self.rows[treeless].sha256[:12]} .*: no stored Fern tree at ")
        self.assertRegex(run.stderr, rf"{self.rows[documentless].sha256[:12]} .*: its document is not at ")

    def test_stored_bytes_that_are_not_the_named_document_fail_naming_the_row(self) -> None:
        row = self.rows[MATCHING[0]]
        (self.at / "documents" / row.sha256).write_bytes(b"openapi: 3.0.3\n")
        run = self.run_command(row.sha256)
        self.assertEqual(run.returncode, 1)
        self.assertRegex(run.stderr, rf"{row.sha256[:12]} .* does not hold the document it is named for")

    def stand_in(self, name: str, body: str) -> Path:
        """An executable that runs `body` in place of a real tool, in a directory of its own."""
        path = self.at / "stand-ins" / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(f"#!/bin/sh\n{body}\n", encoding="utf-8")
        path.chmod(0o755)
        return path

    @unittest.skipIf(os.name == "nt", "a stand-in executable is a shell script")
    def test_a_crozier_that_gives_no_usable_answer_fails_naming_the_row(self) -> None:
        command, row = load("recorded_comparisons", SCRIPT), self.rows[MATCHING[0]]
        for body, said in (
            ("exit 1", "crozier compare wrote no report"),
            ("echo '{' > report.json", "crozier compare wrote no report"),
            ("echo '{}' > report.json", "is not the shape docs/compare.md describes"),
            ("exec sleep 30", "crozier did not finish in 1 s"),
        ):
            crozier = self.stand_in("crozier", body)
            stderr = io.StringIO()
            with (
                self.subTest(body),
                mock.patch.object(command, "COMPARE_SECONDS", 1),
                contextlib.redirect_stderr(stderr),
            ):
                self.assertEqual(command.main([row.sha256, *self.options(), "--crozier", str(crozier)]), 1)
                self.assertRegex(stderr.getvalue(), rf"{row.sha256[:12]} .*: .*{re.escape(said)}")

    @unittest.skipIf(os.name == "nt", "a stand-in executable is a shell script")
    def test_a_failed_release_build_stops_the_run_and_says_so(self) -> None:
        cargo = self.stand_in("cargo", 'echo "error: $*" >&2; exit 101')
        environment = os.environ | {"PATH": f"{cargo.parent}{os.pathsep}{os.environ['PATH']}"}
        command = [sys.executable, str(SCRIPT), *self.options()]
        run = subprocess.run(command, capture_output=True, text=True, env=environment)
        self.assertEqual(run.returncode, 1)
        self.assertIn("error: build --release --locked -p crozier", run.stderr)
        self.assertIn("crozier did not build (above)", run.stderr)

    @runs_a_comparison
    def test_a_recorded_refusal_holds_only_while_crozier_refuses_for_the_same_reason(self) -> None:
        source = self.at / "refused.yaml"
        source.write_bytes(REFUSED)
        self.store(REFUSED, FIXTURES / MATCHING[0] / "expected")
        self.rows.clear()
        self.record("refused", source, "crozier-refuses", "3", "", "0", REFUSAL)
        self.publish()
        run = self.run_command()
        self.assertEqual((run.returncode, run.stderr), (0, ""))
        self.record("refused", source, "crozier-refuses", "3", "", "0", REFUSAL.replace("Gone", "Other"))
        self.publish()
        run = self.run_command()
        self.assertEqual(run.returncode, 1)
        self.assertIn(f"refusal {REFUSAL}, recorded {REFUSAL.replace('Gone', 'Other')}", run.stderr)

    @runs_a_comparison
    def test_a_refusal_of_several_lines_is_held_to_its_first(self) -> None:
        source = self.at / "scalar-entry.yaml"
        source.write_bytes(SCALAR_ENTRY)
        self.store(SCALAR_ENTRY, FIXTURES / MATCHING[0] / "expected")
        self.rows.clear()
        self.record("scalar", source, "crozier-refuses", "4", "", "0", SCALAR_REFUSAL)
        self.publish()
        run = self.run_command()
        self.assertEqual((run.returncode, run.stderr), (0, ""))
        elsewhere = SCALAR_REFUSAL.replace("line 10", "line 11")
        self.record("scalar", source, "crozier-refuses", "4", "", "0", elsewhere)
        self.publish()
        run = self.run_command()
        self.assertEqual(run.returncode, 1)
        self.assertIn(f"{sha(SCALAR_ENTRY)[:12]} python-enums", run.stderr)
        self.assertIn(f"refusal {SCALAR_REFUSAL}, recorded {elsewhere}\n", run.stderr)

    @runs_a_comparison
    def test_a_sibling_file_is_fetched_once_and_only_with_its_recorded_bytes(self) -> None:
        name = MATCHING[0]
        served = self.at / "served.yaml"
        served.write_bytes(b"a: 1\n")
        sibling = (self.rows[name].sha256, "shared/served.yaml", served.as_uri(), sha(b"a: 1\n"))
        self.publish(sibling)
        served.write_bytes(b"a: 2\n")
        run = self.run_command(self.rows[name].sha256)
        self.assertEqual(run.returncode, 1)
        self.assertIn(f"{served.as_uri()} no longer serves the recorded {sha(b'a: 1' + bytes([10]))}", run.stderr)
        served.write_bytes(b"a: 1\n")
        self.assertEqual(self.run_command(self.rows[name].sha256).returncode, 0)
        served.unlink()
        self.assertEqual(self.run_command(self.rows[name].sha256).returncode, 0)

    def test_a_sibling_outside_its_document_s_directory_is_refused_on_every_platform(self) -> None:
        name, digest = MATCHING[0], sha(b"a: 1\n")
        served = self.at / "served.yaml"
        served.write_bytes(b"a: 1\n")
        for path in ("", "/up.yaml", "../up.yaml", "..\\up.yaml", "a\\..\\..\\up.yaml", "C:\\up.yaml", "\\up.yaml"):
            with self.subTest(path):
                self.publish((self.rows[name].sha256, path, served.as_uri(), digest))
                run = self.run_command(self.rows[name].sha256)
                self.assertEqual(run.returncode, 1)
                self.assertIn(f"{path} needs a path under its document's directory", run.stderr)

    def test_a_record_that_names_a_column_twice_is_refused(self) -> None:
        path = self.at / "root" / RECORD / "comparisons.tsv"
        path.write_text(path.read_text(encoding="utf-8").replace("\tscreens\t", "\tdetail\t", 1), encoding="utf-8")
        run = self.run_command()
        self.assertEqual(run.returncode, 1)
        self.assertIn(f"{path} names a column twice", run.stderr)

    def test_a_document_pinned_to_a_commit_is_fetched_from_it_or_named_when_it_cannot_be(self) -> None:
        name, commit = MATCHING[0], "a" * 40
        row = self.rows[name]._replace(document=f"example/{name}:docs/open api.yaml@{commit}")
        self.rows = {name: row}
        self.publish()
        (self.at / "documents" / row.sha256).unlink()
        # A loopback proxy nothing answers at, so no request leaves the machine.
        with socket.socket() as unanswered:
            unanswered.bind(("127.0.0.1", 0))
            proxy = f"http://127.0.0.1:{unanswered.getsockname()[1]}"
            run = self.run_command(https_proxy=proxy, HTTPS_PROXY=proxy, no_proxy="", NO_PROXY="")
        self.assertEqual(run.returncode, 1)
        url = f"https://raw.githubusercontent.com/example/{name}/{commit}/docs/open%20api.yaml"
        self.assertIn(f"cannot fetch {url} (", run.stderr)

    @runs_a_comparison
    def test_a_document_a_fetch_kept_is_read_from_there(self) -> None:
        digest = self.rows[MATCHING[0]].sha256
        (self.at / "fetched").mkdir()
        (self.at / "documents" / digest).replace(self.at / "fetched" / digest)
        run = self.run_command(digest)
        self.assertEqual((run.returncode, run.stderr), (0, ""))

    def test_a_document_no_recorded_comparison_has_is_a_usage_error(self) -> None:
        run = self.run_command("f" * 64)
        self.assertEqual(run.returncode, 2)
        self.assertIn("no recorded comparison backed by a stored tree has a document", run.stderr)


if __name__ == "__main__":
    unittest.main()
