"""`byte-match-ledger.py` and the committed `docs/byte-match-ledger.tsv`, run as a process.

The ledger is derived: every row comes from a committed record or the decisions
file, so the committed file must be exactly what the script prints over this tree.
The rows themselves are held to the ledger's contract here, read straight from the
committed file: six columns, no `open` row, every departure's evidence an id of
`assets/departures.yml`, every evidence path present, and a ruling on exactly the
`residual-*` rows. The mutation cases hand the script an edited copy of the ledger
or of the decisions file and expect it to refuse.
"""

from __future__ import annotations

import csv
import io
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SCRIPT = REPO / "tools/surface-census/byte-match-ledger.py"
LEDGER = REPO / "docs/byte-match-ledger.tsv"
DECISIONS = REPO / "docs/byte-match-ledger-decisions.tsv"
DEPARTURES = REPO / "assets/departures.yml"
REGISTRATIONS = REPO / "docs/byte-match-ledger-measurements/registrations.tsv"
COLUMNS = ["gap_id", "kind", "subject", "state", "evidence", "ruling"]
KINDS = {"example-value", "output", "combination", "feature", "rescreen", "ticket"}
CLOSED = {
    "fixed",
    "no-change-owed",
    "departure",
    "witness",
    "exhausted",
    "residual-ruled",
    "residual-awaiting-ruling",
    "stale",
}
RESIDUAL = {"residual-ruled", "residual-awaiting-ruling"}
URL = re.compile(r"https://github\.com/nickderobertis/crozier/(issues|pull)/\d+")


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=REPO,
        check=False,
    )


def committed_rows() -> tuple[list[str], list[dict[str, str]]]:
    text = LEDGER.read_text(encoding="utf-8")
    reader = csv.reader(io.StringIO(text), delimiter="\t", quoting=csv.QUOTE_NONE)
    header, *body = list(reader)
    return header, [dict(zip(header, cells, strict=True)) for cells in body]


def departure_ids() -> set[str]:
    return set(re.findall(r"^- id: (\S+)$", DEPARTURES.read_text(encoding="utf-8"), re.MULTILINE))


class CommittedLedgerTest(unittest.TestCase):
    def test_the_committed_ledger_is_the_scripts_output(self) -> None:
        printed = run()
        self.assertEqual(printed.returncode, 0, printed.stderr)
        self.assertEqual(printed.stdout, LEDGER.read_text(encoding="utf-8"))
        checked = run("--check")
        self.assertEqual((checked.returncode, checked.stdout, checked.stderr), (0, "", ""))

    def test_every_row_has_the_six_columns_and_a_closed_state(self) -> None:
        header, rows = committed_rows()
        self.assertEqual(header, COLUMNS)
        self.assertTrue(rows)
        for row in rows:
            with self.subTest(gap=row["gap_id"]):
                self.assertIn(row["kind"], KINDS)
                self.assertTrue(row["gap_id"].startswith(f"{row['kind']}:"))
                self.assertIn(row["state"], CLOSED, "no committed row may stay `open`")
                self.assertTrue(row["subject"])
        gap_ids = [row["gap_id"] for row in rows]
        self.assertEqual(len(gap_ids), len(set(gap_ids)), "every gap_id is unique")

    def test_every_evidence_resolves(self) -> None:
        known = departure_ids()
        for row in committed_rows()[1]:
            evidence = row["evidence"]
            with self.subTest(gap=row["gap_id"], evidence=evidence):
                if row["state"] == "departure":
                    self.assertIn(evidence, known, "a departure row's evidence is a catalogued departure id")
                elif not URL.fullmatch(evidence) and evidence not in known:
                    self.assertTrue((REPO / evidence.partition("#")[0]).exists(), "its evidence path exists")

    def test_a_ruling_is_given_exactly_on_the_residual_rows(self) -> None:
        for row in committed_rows()[1]:
            with self.subTest(gap=row["gap_id"]):
                self.assertEqual(bool(row["ruling"]), row["state"] in RESIDUAL)


class RegistrationTest(unittest.TestCase):
    def test_every_registered_key_reads_witness_or_names_its_witness(self) -> None:
        rows = {row["gap_id"]: row for row in committed_rows()[1]}
        corpus = (REPO / "tests/fixtures/CORPUS.md").read_text(encoding="utf-8")
        registered = list(
            csv.DictReader(
                io.StringIO(REGISTRATIONS.read_text(encoding="utf-8")), delimiter="\t", quoting=csv.QUOTE_NONE
            )
        )
        self.assertTrue(registered)
        for record in registered:
            with self.subTest(key=record["key"]):
                self.assertIn(f"| {record['corpus_row']} | `{record['fixture']}` |", corpus)
                row = next(
                    rows[gap] for gap in (f"feature:{record['key']}", f"combination:{record['key']}") if gap in rows
                )
                self.assertIn(f"corpus row {record['corpus_row']} `{record['fixture']}`", row["subject"])
                self.assertIn(row["state"], {"witness", "residual-ruled"})


class MutatedInputTest(unittest.TestCase):
    def setUp(self) -> None:
        self.scratch = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.scratch)

    def edited(self, source: Path, gap_id: str, column: int, value: str) -> Path:
        lines = source.read_text(encoding="utf-8").split("\n")
        for number, line in enumerate(lines):
            cells = line.split("\t")
            if cells[0] == gap_id:
                cells[column] = value
                lines[number] = "\t".join(cells)
                break
        else:
            self.fail(f"{source} has no row {gap_id}")
        path = self.scratch / source.name
        path.write_text("\n".join(lines), encoding="utf-8")
        return path

    def test_a_hand_edited_ledger_row_fails_the_check(self) -> None:
        _, rows = committed_rows()
        target = next(row for row in rows if row["state"] == "fixed")
        ledger = self.edited(LEDGER, target["gap_id"], 3, "witness")
        result = run("--check", "--ledger", str(ledger))
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"`{target['gap_id']}` is not what the records derive", result.stderr)
        self.assertIn("byte-match-ledger.py > docs/byte-match-ledger.tsv", result.stderr)

    def test_a_decision_left_open_fails(self) -> None:
        ticket = next(row for row in committed_rows()[1] if row["kind"] == "ticket" and row["state"] == "fixed")
        decisions = self.edited(DECISIONS, ticket["gap_id"], 1, "open")
        result = run("--decisions", str(decisions))
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"{ticket['gap_id']}: still `open`", result.stderr)

    def test_a_departure_naming_no_catalogued_id_fails(self) -> None:
        ticket = next(row for row in committed_rows()[1] if row["kind"] == "ticket" and row["state"] == "fixed")
        decisions = self.edited(
            self.edited(DECISIONS, ticket["gap_id"], 1, "departure"), ticket["gap_id"], 2, "no-such-departure"
        )
        result = run("--decisions", str(decisions))
        self.assertEqual(result.returncode, 1)
        self.assertIn("is no id of assets/departures.yml", result.stderr)

    def test_a_registration_naming_no_corpus_row_fails(self) -> None:
        record = REGISTRATIONS.read_text(encoding="utf-8").split("\n")[1].split("\t")
        registrations = self.edited(REGISTRATIONS, record[0], 1, "9999")
        result = run("--registrations", str(registrations))
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"{record[0]} names corpus row 9999 `{record[2]}`, which", result.stderr)

    def test_a_residual_without_a_ruling_is_refused(self) -> None:
        decided = csv.DictReader(
            io.StringIO(DECISIONS.read_text(encoding="utf-8")), delimiter="\t", quoting=csv.QUOTE_NONE
        )
        residual = next(row for row in decided if row["state"] in RESIDUAL)
        decisions = self.edited(DECISIONS, residual["gap_id"], 3, "")
        result = run("--decisions", str(decisions))
        self.assertEqual(result.returncode, 1)
        self.assertIn("a ruling is given exactly for a residual-* state", result.stderr)


if __name__ == "__main__":
    unittest.main()
