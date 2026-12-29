"""`just recorded-comparisons` over small stored Fern trees, with the crozier this checkout builds.

The stored trees are two committed goldens', laid out as the host's certified-tree store
keeps one, and their recorded results are what the departures ledger pins for them.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "tools" / "surface-census" / "recorded-comparisons.py"
CROZIER = ROOT / "target" / "debug" / ("crozier.exe" if os.name == "nt" else "crozier")
FIXTURES = ROOT / "tests" / "fixtures"
RECORD = Path("docs/byte-match-ledger-measurements")
COLUMNS = (
    *("sha256", "document", "mode", "screens", "pair_tree", "fern_exit", "compare_exit", "files_compared"),
    *("files_differing", "departures_applied", "outcome", "refusal_class", "detail"),
)
MATCHING = ("descope-authzcache", "flask-example-heroku")
REFUSED = b"""openapi: 3.0.3
info: {title: t, version: "1"}
paths:
  /a:
    get:
      responses:
        "200": {$ref: "#/components/responses/Gone"}
"""
REFUSAL = (
    "crozier: invalid OpenAPI document <spec>: unresolved-reference: "
    "paths//a/get/responses/200: #/components/responses/Gone"
)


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
        pair = json.loads((ROOT / "assets/scaffolding/metadata.json").read_text(encoding="utf-8"))
        self.trees = self.at / "trees" / f"fern-{pair['cliVersion']}_python-{pair['generatorVersion']}"
        (self.at / "documents").mkdir()
        ledger = (FIXTURES / "departures-ledger.tsv").read_text(encoding="utf-8").splitlines()
        self.rows: dict[str, dict[str, str]] = {}
        for name in MATCHING:
            [source] = (FIXTURES / "corpus-sources" / name).iterdir()
            expected = FIXTURES / name / "expected"
            self.store(source.read_bytes(), expected)
            departures = sum(line.startswith(f"tests/fixtures/{name}/expected\t") for line in ledger)
            files = sum(1 for path in expected.rglob("*") if path.is_file()) - 1  # the golden's own provenance file
            self.record(name, source, "match", "0", str(files), str(departures), "")
        self.publish()

    def store(self, document: bytes, tree: Path) -> Path:
        """Publish `tree` as the pair's output for `document`; its path in the store."""
        digest = sha(document)
        (self.at / "documents" / digest).write_bytes(document)
        entry = self.trees / digest / "python_enums"
        shutil.copytree(tree, entry / "tree", ignore=shutil.ignore_patterns(".crozier-fern-golden.json"))
        for name, text in (("document.sha256", digest), ("exit-code", "0"), ("fern.log", "")):
            (entry / name).write_text(f"{text}\n", encoding="utf-8")
        return entry / "tree"

    def record(
        self, name: str, source: Path, outcome: str, status: str, files: str, departures: str, detail: str
    ) -> None:
        row = dict.fromkeys(COLUMNS, "")
        row |= {"sha256": sha(source.read_bytes()), "document": f"example/{name}{source.suffix}", "fern_exit": "0"}
        row |= {"mode": "python-enums", "pair_tree": "certified-tree store", "compare_exit": status, "detail": detail}
        row |= {"files_compared": files, "files_differing": "0", "departures_applied": departures, "outcome": outcome}
        self.rows[name] = row

    def publish(self, *siblings: tuple[str, ...]) -> None:
        # A row Fern refused has no tree and is not compared.
        unbacked = dict.fromkeys(COLUMNS, "") | {"sha256": "0" * 64, "pair_tree": "none (Fern did not generate)"}
        rows = [tuple(row.values()) for row in (*self.rows.values(), unbacked)]
        write_table(self.at / "root" / RECORD / "comparisons.tsv", COLUMNS, *rows)
        header = ("sha256", "path", "url", "sibling_sha256")
        write_table(self.at / "root" / RECORD / "comparison-siblings.tsv", header, *siblings)

    def run_command(self, *named: str) -> subprocess.CompletedProcess[str]:
        where = {"root": "root", "documents": "documents", "fetched": "fetched", "trees": "trees"}
        options = [part for option, name in where.items() for part in (f"--{option}", str(self.at / name))]
        command = [sys.executable, str(SCRIPT), *named, *options, "--crozier", str(CROZIER)]
        return subprocess.run(command, capture_output=True, text=True)

    def tree_of(self, name: str) -> Path:
        return self.trees / self.rows[name]["sha256"] / "python_enums" / "tree"

    def test_stored_trees_that_still_match_pass(self) -> None:
        # Bytecode a runtime check left in a stored tree is not Fern's output.
        cached = self.tree_of(MATCHING[0]) / "src" / "fern" / "__pycache__" / "client.cpython-314.pyc"
        cached.parent.mkdir()
        cached.write_bytes(b"\0")
        run = self.run_command()
        self.assertEqual((run.returncode, run.stderr), (0, ""))
        self.assertIn("all 2 rows have their recorded result (2 match, 0 crozier-refuses)", run.stdout)

    def test_a_result_other_than_the_recorded_one_fails_naming_the_row(self) -> None:
        changed, same = MATCHING
        client = self.tree_of(changed) / "src" / "fern" / "client.py"
        client.write_text(client.read_text(encoding="utf-8") + "\nCHANGED = 1\n", encoding="utf-8")
        run = self.run_command()
        self.assertEqual(run.returncode, 1)
        self.assertIn(f"{self.rows[changed]['sha256'][:12]} python-enums (example/{changed}.", run.stderr)
        self.assertIn("outcome differs, recorded match; compare_exit 3, recorded 0", run.stderr)
        self.assertIn("files_differing 1, recorded 0", run.stderr)
        self.assertNotIn(same, run.stderr)
        self.assertIn("1 of 2 rows do not have their recorded result", run.stderr)

        only = self.run_command(self.rows[same]["sha256"])
        self.assertEqual((only.returncode, only.stderr), (0, ""))
        self.assertIn("all 1 rows", only.stdout)

    def test_a_missing_tree_or_document_fails_naming_the_row(self) -> None:
        treeless, documentless = MATCHING
        shutil.rmtree(self.tree_of(treeless).parent)
        (self.at / "documents" / self.rows[documentless]["sha256"]).unlink()
        run = self.run_command()
        self.assertEqual(run.returncode, 1)
        self.assertRegex(run.stderr, rf"{self.rows[treeless]['sha256'][:12]} .*: no stored Fern tree at ")
        self.assertRegex(run.stderr, rf"{self.rows[documentless]['sha256'][:12]} .*: its document is not at ")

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

    def test_a_sibling_file_is_fetched_once_and_only_with_its_recorded_bytes(self) -> None:
        name = MATCHING[0]
        served = self.at / "served.yaml"
        served.write_bytes(b"a: 1\n")
        sibling = (self.rows[name]["sha256"], "shared/served.yaml", served.as_uri(), sha(b"a: 1\n"))
        self.publish(sibling)
        served.write_bytes(b"a: 2\n")
        run = self.run_command(self.rows[name]["sha256"])
        self.assertEqual(run.returncode, 1)
        self.assertIn(f"{served.as_uri()} no longer serves the recorded {sha(b'a: 1' + bytes([10]))}", run.stderr)
        served.write_bytes(b"a: 1\n")
        self.assertEqual(self.run_command(self.rows[name]["sha256"]).returncode, 0)
        served.unlink()
        self.assertEqual(self.run_command(self.rows[name]["sha256"]).returncode, 0)

    def test_a_document_no_recorded_comparison_has_is_a_usage_error(self) -> None:
        run = self.run_command("f" * 64)
        self.assertEqual(run.returncode, 2)
        self.assertIn("no recorded comparison backed by a stored tree has a document", run.stderr)


if __name__ == "__main__":
    unittest.main()
