"""`byte-match-ledger.py` and the committed `docs/byte-match-ledger.tsv`, run as a process.

The ledger is derived: every row comes from a committed record or the decisions
file, so the committed file must be exactly what the script prints over this tree.
The rows themselves are held to the ledger's contract here, read straight from the
committed file: six columns, no `open` row, every departure's evidence an id of
`assets/departures.yml`, every evidence path present, and a ruling on exactly the
`residual-*` rows, each opening with one of the attributions that own an unproven
row: a user ruling or a new-spec search. The mutation cases hand the script an edited copy of the ledger,
the decisions file, the registrations or a measurement record and expect it to
refuse, naming what is wrong.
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
from collections.abc import Callable
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SCRIPT = REPO / "tools/surface-census/byte-match-ledger.py"
LEDGER = REPO / "docs/byte-match-ledger.tsv"
DECISIONS = REPO / "docs/byte-match-ledger-decisions.tsv"
DEPARTURES = REPO / "assets/departures.yml"
REGISTRATIONS = REPO / "docs/byte-match-ledger-measurements/registrations.tsv"
UNCONFIRMED = REPO / "docs/byte-match-ledger-measurements/unconfirmed.tsv"
UNCONFIRMED_EVIDENCE = "docs/byte-match-ledger-measurements/README.md#unconfirmed-at-the-finished-tree"
MEASUREMENTS = "docs/byte-match-ledger-measurements"
SETTLEMENT = "docs/openapi-surface/witness-search-combination-populations/settlement.tsv"
VERDICTS = "docs/openapi-surface/witness-search-fixture-only-schemas-continuation/verdicts.tsv"
CERTIFIED_SCREEN = "docs/openapi-surface/witness-search-combinations-schemas/certified.tsv"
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
# A row left unproven is owned by a ruling the user gave or by a new-spec search the
# user has yet to fund, and its ruling opens with exactly one of these attributions.
RESIDUAL_ATTRIBUTIONS = (
    "user u1:",
    "design-review ruling empty-sdk-refused",
    "awaits the user's",
    "needs a new-spec search",
    "entailment: co-occurrence only",
    "no feature-specific region:",
)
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


def table(path: Path) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(path.read_text(encoding="utf-8")), delimiter="\t", quoting=csv.QUOTE_NONE))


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

    def test_every_residual_is_attributed_to_a_user_ruling_or_a_new_spec_search(self) -> None:
        rows = committed_rows()[1]
        self.assertTrue(any(row["state"] in RESIDUAL for row in rows))
        for row in rows:
            with self.subTest(gap=row["gap_id"]):
                self.assertNotIn("awaiting its catalogued departure", row["ruling"])
                self.assertNotIn("witnessed, not independently proven", row["ruling"])
                if row["state"] in RESIDUAL:
                    self.assertTrue(row["ruling"].startswith(RESIDUAL_ATTRIBUTIONS), row["ruling"])

    def test_a_golden_rejection_names_when_it_was_measured(self) -> None:
        # A rejection the closeout or the fix node measured must not read as the spike's.
        subjects = {row["gap_id"]: row["subject"] for row in committed_rows()[1]}
        records = table(REPO / MEASUREMENTS / "golden-request-validation.tsv")
        self.assertTrue(any("re-measured at closeout" in record["cause"] for record in records))
        self.assertTrue(any("measured at the fix node" in record["cause"] for record in records))
        for record in records:
            with self.subTest(gap=record["gap_id"]):
                when = next(
                    (when for when in ("at closeout", "at the fix node") if when in record["cause"]), "at 99b13e932e"
                )
                self.assertIn(f"the full schema rejected {when} (", subjects[record["gap_id"]])


class UnconfirmedTest(unittest.TestCase):
    """A request-validation row the finished tree could not (fully) re-measure says so on its ledger row,
    naming the commit its count was measured at, and keeps its state and ruling (manager rulings a8, a9)."""

    # Two measured gaps, whether or not the committed list still holds any row.
    LISTED = (
        ("output:7313a0c63d5f/content-type-header-unexposed", "partial", "24a828bf98", "one call had no verdict"),
        ("output:bb74a9e2/refresh-cookie-unexposed", "unconfirmed", "2fe7643605", "the mock never answered it"),
    )

    def derived(self, listed: tuple[tuple[str, ...], ...]) -> list[dict[str, str]]:
        """The ledger rows derived from `listed` as the unconfirmed record."""
        with tempfile.TemporaryDirectory() as scratch:
            record = Path(scratch) / "unconfirmed.tsv"
            lines = [("gap_id", "extent", "measured_at", "why"), *listed]
            record.write_text("".join("\t".join(line) + "\n" for line in lines), encoding="utf-8")
            result = run("--unconfirmed", str(record))
        self.assertEqual(result.returncode, 0, result.stderr)
        header, *body = list(csv.reader(io.StringIO(result.stdout), delimiter="\t", quoting=csv.QUOTE_NONE))
        return [dict(zip(header, cells, strict=True)) for cells in body]

    def assert_qualified(self, rows: list[dict[str, str]], listed: tuple[tuple[str, ...], ...]) -> None:
        by_gap = {row["gap_id"]: row for row in rows}
        for gap, extent, measured_at, why in listed:
            with self.subTest(gap=gap):
                row = by_gap[gap]
                self.assertEqual(row["evidence"], UNCONFIRMED_EVIDENCE)
                self.assertIn(f"{extent} at the finished tree ({why})", row["subject"])
                self.assertIn(measured_at, row["subject"])
        qualified = {row["gap_id"] for row in rows if row["evidence"] == UNCONFIRMED_EVIDENCE}
        self.assertEqual(qualified, {gap for gap, *_ in listed}, "only the listed rows are qualified")

    def test_every_unconfirmed_row_says_so_and_names_its_measurement_commit(self) -> None:
        self.assert_qualified(self.derived(self.LISTED), self.LISTED)
        committed = tuple(
            (record["gap_id"], record["extent"], record["measured_at"], record["why"]) for record in table(UNCONFIRMED)
        )
        self.assert_qualified(committed_rows()[1], committed)

    def test_the_qualification_changes_no_state_or_ruling(self) -> None:
        bare = {row["gap_id"]: row for row in self.derived(())}
        listed = {gap for gap, *_ in self.LISTED}
        for row in self.derived(self.LISTED):
            with self.subTest(gap=row["gap_id"]):
                unqualified = bare[row["gap_id"]]
                self.assertEqual((row["state"], row["ruling"]), (unqualified["state"], unqualified["ruling"]))
                if row["gap_id"] in listed:
                    self.assertNotEqual(unqualified["evidence"], UNCONFIRMED_EVIDENCE)
                    self.assertNotIn("at the finished tree (", unqualified["subject"])
                else:
                    self.assertEqual(row, unqualified)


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

    def written(self, name: str, text: str) -> Path:
        path = self.scratch / name
        path.write_text(text, encoding="utf-8")
        return path

    def overlay(self, rel: str, edit: Callable[[str], str]) -> Path:
        """A root that is this checkout, linked entry by entry, except `rel`, which is `edit` of its text."""
        root = self.scratch / f"root-{len(list(self.scratch.iterdir()))}"
        source, here = REPO, root
        parts = Path(rel).parts
        for depth, part in enumerate(parts):
            here.mkdir()
            for entry in source.iterdir():
                if entry.name != part:
                    try:
                        (here / entry.name).symlink_to(entry, target_is_directory=entry.is_dir())
                    except OSError as error:
                        self.skipTest(f"this host cannot create symbolic links ({error})")
            source, here = source / part, here / part
            if depth == len(parts) - 1:
                here.write_text(edit(source.read_text(encoding="utf-8")), encoding="utf-8")
        return root

    def test_every_invalid_decision_is_refused_naming_its_row(self) -> None:
        text = DECISIONS.read_text(encoding="utf-8")
        decided = table(DECISIONS)
        decided_ids = {row["gap_id"] for row in decided}
        derived = next(
            row for row in committed_rows()[1] if row["kind"] == "feature" and row["gap_id"] not in decided_ids
        )
        appended = [
            "ticket:1\tclosed\tdocs/byte-match-ledger.tsv\t\t",
            "nonsense\tfixed\tdocs/byte-match-ledger.tsv\t\t",
            "\t".join(decided[0][column] or "" for column in ("gap_id", "state", "evidence", "ruling", "subject")),
            "ticket:2\tstale\tdocs/byte-match-ledger.tsv\t\t",
            f"{derived['gap_id']}\t{derived['state']}\t{derived['evidence']}\t{derived['ruling']}\tanother subject",
            "ticket:3\tstale\tdocs/no-such-record.md\t\ta ticket citing a missing record",
            f"ticket:4\tstale\t{MEASUREMENTS}/README.md#no-such-heading\t\ta ticket citing a missing heading",
        ]
        result = run("--decisions", str(self.written("decisions.tsv", text.rstrip("\n") + "\n" + "\n".join(appended))))
        self.assertEqual(result.returncode, 1)
        for message in (
            "state `closed` is not one of",
            "gap_id `nonsense` is not `<kind>:<name>`",
            f"{decided[0]['gap_id']} is decided twice",
            "ticket:2: no committed record derives it, so its decision states a subject",
            f"{derived['gap_id']}: stated subject disagrees with the committed record's",
            "ticket:3: evidence `docs/no-such-record.md` names no file on this tree",
            f"ticket:4: evidence `{MEASUREMENTS}/README.md#no-such-heading` names no heading or anchor",
        ):
            with self.subTest(message=message):
                self.assertIn(message, result.stderr)

    def test_a_decisions_file_with_another_header_is_refused_even_when_empty(self) -> None:
        result = run("--decisions", str(self.written("decisions.tsv", "gap_id\tstate\tevidence\tverdict\n")))
        self.assertEqual(result.returncode, 1)
        self.assertIn("must be ('gap_id', 'state', 'evidence', 'ruling'), optionally followed by", result.stderr)

    def test_a_record_naming_a_column_twice_is_refused(self) -> None:
        lines = REGISTRATIONS.read_text(encoding="utf-8").split("\n")
        lines[0] += "\tkey"
        result = run("--registrations", str(self.written("registrations.tsv", "\n".join(lines))))
        self.assertEqual(result.returncode, 1)
        self.assertIn("registrations.tsv: its header names key more than once", result.stderr)

    def test_a_registration_naming_no_ledger_row_or_registered_twice_fails(self) -> None:
        lines = REGISTRATIONS.read_text(encoding="utf-8").rstrip("\n").split("\n")
        stray = "\t".join(["combo-no-such-key", *lines[1].split("\t")[1:]])
        result = run("--registrations", str(self.written("registrations.tsv", "\n".join([*lines, lines[1], stray]))))
        self.assertEqual(result.returncode, 1)
        key = lines[1].split("\t")[0]
        self.assertIn(f"{key} is registered twice", result.stderr)
        self.assertIn("combo-no-such-key names no ledger row", result.stderr)

    def test_a_malformed_or_duplicated_measurement_record_is_refused(self) -> None:
        def first_row(text: str, change: Callable[[list[str]], list[str]]) -> str:
            lines = text.split("\n")
            lines[1] = "\t".join(change(lines[1].split("\t")))
            return "\n".join(lines)

        def outcome(header: str, value: str) -> Callable[[str], str]:
            def edit(text: str) -> str:
                column = text.split("\n", 1)[0].split("\t").index(header)
                return first_row(text, lambda cells: [*cells[:column], value, *cells[column + 1 :]])

            return edit

        def repeated(text: str) -> str:
            return text + text.split("\n")[1] + "\n"

        def renamed_in_one_mode(text: str) -> str:
            lines = text.split("\n")
            digests = [line.split("\t", 1)[0] for line in lines[1:]]
            twice = next(index for index, digest in enumerate(digests, start=1) if digests.count(digest) > 1)
            cells = lines[twice].split("\t")
            lines[twice] = "\t".join([cells[0], "another/document.yml", *cells[2:]])
            return "\n".join(lines)

        def reclassified(text: str) -> str:
            classified = next(line for line in text.split("\n") if line.endswith("\tempty-sdk-refused"))
            return text.rstrip("\n") + "\n" + classified.removesuffix("empty-sdk-refused") + "fern-defect\n"

        comparisons = f"{MEASUREMENTS}/comparisons.tsv"
        for rel, edit, message in (
            (comparisons, repeated, r"comparisons\.tsv: [0-9a-f]{64} is recorded twice in "),
            (comparisons, outcome("outcome", "maybe"), r"comparisons\.tsv:2: outcome `maybe` is not one of"),
            (comparisons, outcome("sha256", "nothex"), r"comparisons\.tsv:2: sha256 `nothex` is no SHA-256 digest"),
            (comparisons, renamed_in_one_mode, r"[0-9a-f]{64} names more than one document across its modes"),
            (
                f"{MEASUREMENTS}/golden-request-validation.tsv",
                outcome("finished_rejected", "many"),
                "finished_rejected `many` is neither a call count nor `not-measured`",
            ),
            (
                comparisons,
                lambda text: first_row(text, lambda cells: cells[:-1]),
                r"comparisons\.tsv:2: 12 cells where",
            ),
            (f"{MEASUREMENTS}/causes.tsv", repeated, r"(example-value|output):[0-9a-f]{12}/\S+: derived twice"),
            (
                f"{MEASUREMENTS}/registered-unmatched.tsv",
                lambda text: first_row(text, lambda cells: ["no-such-golden", *cells[1:]]),
                "golden `no-such-golden` is registered in no crates/crozier-e2e/tests/e2e.rs entry",
            ),
            # A misspelled file is absent from the unmatched list too, which must not read as a byte-match.
            (
                f"{MEASUREMENTS}/registered-unmatched.tsv",
                lambda text: first_row(text, lambda cells: [cells[0], "src/no_such_file.py", *cells[2:]]),
                r"golden `\S+` has no file `src/no_such_file\.py` under tests/fixtures/\S+/expected",
            ),
            (
                f"{MEASUREMENTS}/crozier-refusal-causes.tsv",
                reclassified,
                r"[0-9a-f]{64} is classified both `empty-sdk-refused` and `fern-defect`",
            ),
        ):
            with self.subTest(record=rel, message=message):
                result = run("--root", str(self.overlay(rel, edit)))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertRegex(result.stderr, message)
        # A misspelled verdict or screen outcome would silently drop its gap, so each is refused.
        for flag, rel, column, message in (
            (
                "--continuation-verdicts",
                VERDICTS,
                "verdict",
                r"verdicts\.tsv:2: verdict `exhuasted` is not `exhausted`",
            ),
            ("--continuation-verdicts", VERDICTS, "kind", r"verdicts\.tsv:2: kind `exhuasted` is not one of"),
            ("--certified-screen", CERTIFIED_SCREEN, "outcome", r"certified\.tsv:2: outcome `exhuasted` is not one of"),
        ):
            with self.subTest(record=rel, column=column):
                text = outcome(column, "exhuasted")((REPO / rel).read_text(encoding="utf-8"))
                result = run(flag, str(self.written(Path(rel).name, text)))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertRegex(result.stderr, message)
        settlement = (REPO / SETTLEMENT).read_text(encoding="utf-8")
        for edit, message in (
            (outcome("outcome", "settled"), "outcome `settled` is not one of"),
            (repeated, r"settlement\.tsv: [0-9a-f]{64} is settled twice"),
            # Its first document has no comparison, so it can only be unsettled.
            (
                outcome("outcome", "byte-matched"),
                r"settlement\.tsv: [0-9a-f]{64} reads `byte-matched` where \S+comparisons\.tsv gives `unsettled`",
            ),
            (lambda text: text.replace("\tdetail\n", "\tdetails\n", 1), r"settlement\.tsv: its header .* must be"),
            (outcome("keys", "combo-no-such-key"), r"is settled for combo-no-such-key, which \S+ does not select"),
            (outcome("keys", "combo-a,combo-a"), r"keys `combo-a,combo-a` is not a list of distinct, non-empty"),
        ):
            with self.subTest(record=SETTLEMENT, message=message):
                result = run("--settlement", str(self.written("settlement.tsv", edit(settlement))))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertRegex(result.stderr, message)

    def test_a_missing_input_record_is_refused_and_restoring_it_recovers(self) -> None:
        root = self.overlay(f"{MEASUREMENTS}/causes.tsv", lambda text: text)
        record = root / MEASUREMENTS / "causes.tsv"
        restored = record.read_text(encoding="utf-8")
        record.unlink()
        result = run("--root", str(root))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertRegex(result.stderr, r"byte-match-ledger: \S+causes\.tsv: cannot be read")
        self.assertEqual(result.stdout, "")
        record.write_text(restored, encoding="utf-8")
        result = run("--root", str(root), "--check")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_a_missing_truncated_or_extended_ledger_fails_the_check(self) -> None:
        text = LEDGER.read_text(encoding="utf-8")
        lines = text.splitlines(keepends=True)
        derived = len(lines)
        for name, ledger, message in (
            ("missing", self.scratch / "absent.tsv", r"absent\.tsv: cannot be read"),
            (
                "truncated",
                self.written("truncated.tsv", "".join(lines[:-1])),
                rf"truncated\.tsv: {derived - 1} lines where the records derive {derived}; regenerate it",
            ),
            (
                "extended",
                self.written("extended.tsv", text + lines[-1]),
                rf"extended\.tsv: {derived + 1} lines where the records derive {derived}; regenerate it",
            ),
        ):
            with self.subTest(ledger=name):
                result = run("--check", "--ledger", str(ledger))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertRegex(result.stderr, message)

    def test_a_tally_disagreeing_with_the_coverage_headline_is_refused(self) -> None:
        """The headline is the census's own count; a ledger that classes one combination
        differently from it must refuse rather than print a ledger the headline contradicts."""
        tools = self.scratch / "surface-census"
        tools.mkdir()
        for entry in SCRIPT.parent.iterdir():
            if entry.name not in {SCRIPT.name, "restate-coverage.py"}:
                try:
                    (tools / entry.name).symlink_to(entry, target_is_directory=entry.is_dir())
                except OSError as error:
                    self.skipTest(f"this host cannot create symbolic links ({error})")
        shutil.copy(SCRIPT, tools / SCRIPT.name)
        real = SCRIPT.with_name("restate-coverage.py")
        (tools / "restate-coverage.py").write_text(
            "import importlib.util\n"
            f"_spec = importlib.util.spec_from_file_location('real_restate_coverage', {str(real)!r})\n"
            "_real = importlib.util.module_from_spec(_spec)\n"
            "_spec.loader.exec_module(_real)\n"
            "globals().update({k: v for k, v in vars(_real).items() if not k.startswith('__')})\n"
            "def combination_proofs(root):\n"
            "    split = _real.combination_proofs(root)\n"
            "    return split._replace(real=split.real + 1)\n",
            encoding="utf-8",
        )
        result = subprocess.run(
            [sys.executable, str(tools / SCRIPT.name), "--root", str(REPO)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=REPO,
            check=False,
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertRegex(result.stderr, r"combination tally \{'real': \d+.* disagrees with the coverage headline's")

    def test_a_residual_ruling_outside_the_attributions_is_refused(self) -> None:
        residual = next(row for row in table(DECISIONS) if row["state"] in RESIDUAL)
        for ruling in (
            "manager a18: a Fern defect crozier departs from, awaiting its catalogued departure",
            "manager a19: witnessed, not independently proven",
            "the worker thinks this is fine",
        ):
            with self.subTest(ruling=ruling):
                result = run("--decisions", str(self.edited(DECISIONS, residual["gap_id"], 3, ruling)))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn(f"{residual['gap_id']}: a residual row's ruling must open with one of", result.stderr)
        edited = self.edited(DECISIONS, residual["gap_id"], 3, "needs a new-spec search: a ruling the script admits")
        self.assertEqual(run("--decisions", str(edited)).returncode, 0)

    def test_an_open_combination_without_an_attribution_is_refused(self) -> None:
        rel = "docs/openapi-surface/combination-cooccurrence.tsv"

        def unattributed(text: str) -> str:
            lines = text.split("\n")
            for number, line in enumerate(lines):
                cells = line.split("\t")
                if cells[-1].startswith("class:open"):
                    search, _, _ = cells[-1].partition(";")
                    cells[-1] = f"{search}; witnessed, not independently proven"
                    lines[number] = "\t".join(cells)
                    return "\n".join(lines)
            self.fail(f"{rel} has no class:open row")

        result = run(
            "--cooccurrence",
            str(self.written("combination-cooccurrence.tsv", unattributed((REPO / rel).read_text(encoding="utf-8")))),
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertRegex(result.stderr, r"`combo-[^`]+` is `class:open` but its why_no_branch does not open")

    def test_an_unconfirmed_list_naming_no_measured_gap_a_departure_or_a_gap_twice_is_refused(self) -> None:
        header = UNCONFIRMED.read_text(encoding="utf-8").split("\n", 1)[0]
        _, rows = committed_rows()
        departure = next(
            row["gap_id"]
            for row in rows
            if row["state"] == "departure"
            and row["gap_id"]
            in {record["gap_id"] for record in table(REPO / MEASUREMENTS / "golden-request-validation.tsv")}
        )
        listed = {"gap_id": UnconfirmedTest.LISTED[0][0]}
        body = [
            "output:000000000000/no-such-gap\tunconfirmed\t24a828bf98\tnot measured",
            f"{departure}\tpartial\t24a828bf98\tnot measured",
            f"{listed['gap_id']}\tunconfirmed\t24a828bf98\tonce",
            f"{listed['gap_id']}\tunconfirmed\t24a828bf98\ttwice",
        ]
        result = run("--unconfirmed", str(self.written("unconfirmed.tsv", "\n".join([header, *body]) + "\n")))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("output:000000000000/no-such-gap names no row of", result.stderr)
        self.assertIn(f"{departure} is a departure, whose evidence must stay its catalogue id", result.stderr)
        self.assertIn(f"{listed['gap_id']} is listed twice; keep one row", result.stderr)

        malformed = run(
            "--unconfirmed",
            str(self.written("malformed.tsv", f"{header}\n{listed['gap_id']}\tsomewhat\tHEAD\tvague\n")),
        )
        self.assertEqual(malformed.returncode, 1, malformed.stderr)
        self.assertIn("extent `somewhat`", malformed.stderr)

    def test_a_refusal_crozier_mirrors_is_parity_and_a_fern_only_one_keeps_its_a19_gap(self) -> None:
        # Manager ruling a10: a `fern-refuses` comparison whose refusal_class names crozier's own matching refusal
        # (`both-refuse:<class>`) settles its document as `both-refuse` and derives no gap.
        comparisons = REPO / MEASUREMENTS / "comparisons.tsv"
        mirrored = [row for row in table(comparisons) if row["refusal_class"].startswith("both-refuse:")]
        self.assertTrue(mirrored, "the committed comparisons record no refusal crozier mirrors")
        digest = mirrored[0]["sha256"]
        settled = {row["sha256"]: row["outcome"] for row in table(REPO / SETTLEMENT)}
        self.assertEqual(settled[digest], "both-refuse")
        self.assertFalse(
            [row["gap_id"] for row in committed_rows()[1] if row["gap_id"].startswith(f"output:{digest[:12]}/")]
        )

        # The same refusal with crozier's class taken away is Fern's alone: settled `differing`, with its a19 gap.
        def fern_only(text: str) -> str:
            return "".join(
                line.replace("\tboth-refuse:", "\t", 1) if line.startswith(digest) else line
                for line in text.splitlines(keepends=True)
            )

        def differing(text: str) -> str:
            lines = text.splitlines(keepends=True)
            for number, line in enumerate(lines):
                cells = line.split("\t")
                if cells[0] == digest:
                    cells[3] = "differing"
                    lines[number] = "\t".join(cells)
            return "".join(lines)

        root = self.overlay(f"{MEASUREMENTS}/comparisons.tsv", fern_only)
        settlement = self.written("settlement.tsv", differing((REPO / SETTLEMENT).read_text(encoding="utf-8")))
        result = run("--root", str(root), "--settlement", str(settlement))
        gap = next(
            (line.split("\t") for line in result.stdout.splitlines() if line.startswith(f"output:{digest[:12]}/")),
            None,
        )
        self.assertIsNotNone(gap, result.stderr)
        assert gap is not None
        self.assertEqual(gap[0], f"output:{digest[:12]}/pair-refuses-crozier-generates")
        self.assertTrue(gap[5].startswith("manager a19:"), gap[5])
        # Still claiming `both-refuse` for it is refused: its comparisons now give `differing`.
        result = run("--root", str(root))
        self.assertEqual(result.returncode, 1)
        self.assertRegex(result.stderr, rf"{digest} reads `both-refuse` where \S+comparisons\.tsv gives `differing`")

    def differing(self, sha256: str) -> Path:
        """`comparisons.tsv` with every row of `sha256` reading `differs`, as before its fix."""
        path = REPO / MEASUREMENTS / "comparisons.tsv"
        lines = path.read_text(encoding="utf-8").split("\n")
        outcome = lines[0].split("\t").index("outcome")
        for number, line in enumerate(lines):
            cells = line.split("\t")
            if cells[0] == sha256:
                cells[outcome] = "differs"
                lines[number] = "\t".join(cells)
        return self.written("comparisons.tsv", "\n".join(lines))

    def classified(self, gap_id: str, classification: str) -> Path:
        """A root whose `causes.tsv` gives `gap_id` this `classification`."""
        rel = f"{MEASUREMENTS}/causes.tsv"

        def edit(text: str) -> str:
            lines = text.split("\n")
            column = lines[0].split("\t").index("classification")
            number = next(number for number, line in enumerate(lines) if line.startswith(f"{gap_id}\t"))
            cells = lines[number].split("\t")
            cells[column] = classification
            lines[number] = "\t".join(cells)
            return "\n".join(lines)

        return self.overlay(rel, edit)

    def test_a_newly_found_difference_awaits_the_users_fix_decision(self) -> None:
        # Manager rulings a6, a9 and a11: a cause classified `awaiting-fix-decision` whose document still differs is a
        # residual awaiting the user. Every committed cause is settled, so one is put back as it was before its fix.
        target = "output:144ccbe10cca/discriminated-variant-allof-of-parent-wrapped-as-value"
        cause = next(row for row in table(REPO / MEASUREMENTS / "causes.tsv") if row["gap_id"] == target)
        comparisons = ("--comparisons", str(self.differing(cause["sha256"])))
        result = run("--root", str(self.classified(target, "awaiting-fix-decision")), *comparisons)
        self.assertEqual(result.returncode, 0, result.stderr)
        row = next(line.split("\t") for line in result.stdout.splitlines() if line.startswith(f"{target}\t"))
        self.assertEqual(row[3], "residual-awaiting-ruling")
        self.assertTrue(row[5].startswith("awaits the user's decision whether to fix"), row[5])
        # Unclassified, the same cause is an open gap, which the ledger refuses.
        result = run("--root", str(self.classified(target, "")), *comparisons)
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"{target}: still `open`", result.stderr)

    def test_a_departure_explains_its_cause_while_its_document_still_differs(self) -> None:
        # Another cause keeps the document differing; the departure's evidence still settles this one.
        target = "output:144ccbe10cca/discriminated-variant-allof-of-parent-wrapped-as-value"
        cause = next(row for row in table(REPO / MEASUREMENTS / "causes.tsv") if row["gap_id"] == target)
        comparisons = ("--comparisons", str(self.differing(cause["sha256"])))
        result = run(*comparisons)
        self.assertEqual(result.returncode, 0, result.stderr)
        row = next(line.split("\t") for line in result.stdout.splitlines() if line.startswith(f"{target}\t"))
        self.assertEqual((row[3], row[4]), ("departure", "self-aliased-variant-value"))
        # Where no departure's evidence names it, the label settles nothing.
        evidence = "docs/departures/evidence/self-aliased-variant-value.md"
        root = self.overlay(evidence, lambda text: text.replace(target, "another gap"))
        result = run("--root", str(root), *comparisons)
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"{target}: still `open`", result.stderr)

    def test_a_cause_whose_classification_its_comparison_contradicts_is_refused(self) -> None:
        # Once its document byte-matches, a cause reads `catalogued-departure` where a departure's evidence names it and
        # `fixed` where none does; any other label is stale.
        causes = table(REPO / MEASUREMENTS / "causes.tsv")
        fixed = next(row["gap_id"] for row in causes if row["classification"] == "fixed")
        departed = next(row["gap_id"] for row in causes if row["classification"] == "catalogued-departure")
        for gap_id, stale, message in (
            (fixed, "valid-difference-to-fix", "no departure names it; classify it `fixed`"),
            (fixed, "catalogued-departure", "no departure names it; classify it `fixed`"),
            (fixed, "", "no departure names it; classify it `fixed`"),
            (departed, "fixed", "'s evidence names it; classify it `catalogued-departure`"),
        ):
            with self.subTest(gap=gap_id, stale=stale):
                result = run("--root", str(self.classified(gap_id, stale)))
                self.assertEqual(result.returncode, 1)
                self.assertIn(
                    f"{gap_id} is classified `{stale}`, but its document byte-matches the pair", result.stderr
                )
                self.assertIn(message, result.stderr)

    def test_a_matched_known_fern_bug_stays_one_when_its_document_byte_matches(self) -> None:
        # Matching the bug is what closed the difference, so the row keeps its attribution instead of reading `fixed`.
        rows = {row["gap_id"]: row for row in committed_rows()[1]}
        comparisons = table(REPO / MEASUREMENTS / "comparisons.tsv")
        matched = {row["sha256"] for row in comparisons} - {
            row["sha256"] for row in comparisons if row["outcome"] != "match"
        }
        bugs = [
            row
            for row in table(REPO / MEASUREMENTS / "causes.tsv")
            if row["classification"] == "known-fern-matching-bug" and row["sha256"] in matched
        ]
        self.assertTrue(bugs)
        for bug in bugs:
            with self.subTest(gap=bug["gap_id"]):
                self.assertEqual(rows[bug["gap_id"]]["state"], "residual-ruled")
                self.assertTrue(rows[bug["gap_id"]]["ruling"].startswith("user u1:"), rows[bug["gap_id"]]["ruling"])

    def test_a_continuation_target_reads_its_verdict_registration_and_differing_executors(self) -> None:
        rows = {row["gap_id"]: row for row in committed_rows()[1]}
        verdicts = table(REPO / VERDICTS)
        registered = next(
            row
            for row in verdicts
            if row["verdict"].startswith("registered:") and row["key"] == ("property-oneof-sole-string-enum-member")
        )
        row = rows[f"feature:{registered['key']}@supplement"]
        self.assertEqual(row["state"], "witness")
        self.assertIn(f"corpus row {registered['verdict'].split(':', 1)[1]}", row["subject"])
        # An arm whose registered document superseded its hand-written cover keeps its row and names the witness ...
        arm = "feature:allof@prop_type_ref"
        self.assertEqual(rows[arm]["state"], "witness")
        self.assertIn("corpus row 7313 `mcuapi`", rows[arm]["subject"])
        self.assertNotIn("no registered witness", rows[arm]["subject"])
        # ... while a retired cover with no registered document behind it leaves nothing to state.
        text = (REPO / VERDICTS).read_text(encoding="utf-8")
        unregistered = text.replace("\tregistered:7313\t", "\tsearch-incomplete\t")
        self.assertNotEqual(unregistered, text)
        registrations = (REPO / MEASUREMENTS / "registrations.tsv").read_text(encoding="utf-8")
        withdrawn = "".join(
            line for line in registrations.splitlines(keepends=True) if not line.startswith("allof@prop_type_ref\t")
        )
        result = run(
            "--continuation-verdicts",
            str(self.written("verdicts.tsv", unregistered)),
            "--registrations",
            str(self.written("registrations.tsv", withdrawn)),
        )
        self.assertNotIn(f"{arm}\t", result.stdout, result.stderr)
        self.assertIn("feature:annotated-ref-target-anyof@prop_type_ref\t", result.stdout)
        # A closeout registration credits the key its corpus row witnesses ...
        key = "undiscriminated-ref-oneof-sibling-properties-dropped"
        self.assertEqual(rows[f"feature:{key}"]["state"], "witness")
        # ... and without one, a search that read every candidate and whose executors all differed awaits the user's
        # fix decision (a9), wherever its record keeps a census in the continuation's columns (the first fixture-only
        # search's).
        uncredited = "".join(line for line in registrations.splitlines(keepends=True) if line.partition("\t")[0] != key)
        result = run("--registrations", str(self.written("registrations.tsv", uncredited)))
        derived = {line.split("\t")[0]: line.split("\t") for line in result.stdout.splitlines()}
        self.assertEqual(derived[f"feature:{key}"][3], "residual-awaiting-ruling", result.stderr)
        self.assertTrue(derived[f"feature:{key}"][5].startswith("awaits the user's decision whether to fix"))
        # An arm whose search read every candidate is exhausted, and the same search left incomplete stays open.
        exhausted = "annotated-ref-target-anyof\tarm\t"
        gap = "feature:annotated-ref-target-anyof@prop_type_ref"
        self.assertEqual(rows[gap]["state"], "exhausted")
        edited = "".join(
            line.replace("\texhausted\t0\t", "\tsearch-incomplete\t0\t", 1) if line.startswith(exhausted) else line
            for line in text.splitlines(keepends=True)
        )
        self.assertNotEqual(edited, text)
        result = run("--continuation-verdicts", str(self.written("verdicts.tsv", edited)))
        derived = {line.split("\t")[0]: line.split("\t") for line in result.stdout.splitlines()}
        self.assertEqual(derived[gap][3], "residual-awaiting-ruling", result.stderr)

    def test_an_exhausted_population_search_closes_its_gap_combination(self) -> None:
        # Manager ruling a17 of the spec-pool search: a `gap` combination whose cited search reads `exhausted` is an
        # exhausted row, a `search incomplete` one stays residual, and the combination tally does not move.
        key = "combo-tag-only-operation-id"
        incomplete = (
            "`search incomplete` — [bounded search](openapi-surface/witness-search-combination-populations/README.md"
            "#verdicts); outstanding candidates: [named census](openapi-surface/witness-search-combination-populations"
            "/screen.tsv)"
        )
        exhausted = (
            "`search exhausted` — [exhausted search](openapi-surface/witness-search-combination-populations/README.md"
            "#verdicts); every candidate settled: [named census](openapi-surface/witness-search-combination-populations"
            "/screen.tsv)"
        )

        def reason(text: str) -> Callable[[str], str]:
            def edit(report: str) -> str:
                line = next(line for line in report.splitlines() if line.startswith(f"| `{key}` |"))
                return report.replace(line, f"| `{key}` | `document-paths` | {text} |", 1)

            return edit

        # Still incomplete, this key is ruled by the one refusal that keeps it open (manager ruling a133).
        for given, state in ((exhausted, "exhausted"), (incomplete, "residual-ruled")):
            with self.subTest(state=state):
                result = run("--root", str(self.overlay("docs/openapi-surface-coverage.md", reason(given))))
                rows = {line.split("\t")[0]: line.split("\t") for line in result.stdout.splitlines()}
                self.assertEqual(rows[f"combination:{key}"][3], state, result.stderr)
                self.assertNotIn("combination tally", result.stderr)

    def test_a_pending_document_that_differs_keeps_its_key_search_incomplete(self) -> None:
        # The population record's verdict: settled rows exhaust a key; a pending document that differs (its fix owed
        # first, ruling a9), one still unsettled, or a fetch still owed keeps it `search-incomplete`.
        import importlib.util

        path = REPO / "tools/witness-search/witness-populations-record.py"
        spec = importlib.util.spec_from_file_location("witness_populations_record_under_test", path)
        assert spec is not None and spec.loader is not None
        record = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = record
        spec.loader.exec_module(record)
        screen = record.SCREEN
        key = "combo-tag-only-operation-id"

        def row(sha: str, status: str) -> object:
            return screen.ScreenRow(key, "github", "o/r/openapi.yaml", "-", sha, "admissible:MIT", "exact", status)

        rejected = row("a" * 64, "rejected-trigger")
        pending = row("b" * 64, "certified-screen-pending")
        gone = row(
            "c" * 64,
            "unfetchable:fetched 1 time(s) at the recorded commit through the guarded raw lane, which gave HTTP 404",
        )
        owed = row(
            "d" * 64,
            "unfetchable:fetched 1 time(s) at the recorded commit through the guarded raw lane, which gave HTTP 502",
        )
        rows = [rejected] * 40 + [pending, gone]
        self.assertEqual(record.key_verdicts(rows, {"b" * 64: "both-refuse"}, {})[key].verdict, "exhausted")
        for outcomes, extra, why in (
            ({"b" * 64: "differing"}, [], "differ from the pair"),
            ({}, [], "unsettled"),
            ({"b" * 64: "both-refuse"}, [owed], "owe a fetch"),
            # A differing document hides no other reason: the ledger may rule a key by its differing documents alone.
            ({"b" * 64: "differing"}, [owed], "(manager ruling a9); 1 candidates owe a fetch"),
        ):
            with self.subTest(why=why):
                verdict = record.key_verdicts(rows + extra, outcomes, {})[key]
                self.assertEqual(verdict.verdict, "search-incomplete")
                self.assertIn(why, verdict.why)
        # A byte-matching document is the key's witness once a registration credits it to that key, and only then.
        matched = {"b" * 64: "byte-matched"}
        witness = record.Witness("7310", "registered-row", "b" * 64)
        for registered, given, expected in (
            ({key: witness}, [], "witness"),
            ({}, [], "search-incomplete"),
            ({key: witness._replace(sha256="e" * 64)}, [], "search-incomplete"),
            ({"combo-array-defs-pointer": witness}, [], "search-incomplete"),
            ({key: witness}, [owed], "search-incomplete"),
        ):
            with self.subTest(registered=registered, owed=bool(given)):
                self.assertEqual(record.key_verdicts(rows + given, matched, {}, registered)[key].verdict, expected)
        # Permanently unfetchable rows over 5% of the key's candidates keep it open too.
        self.assertEqual(
            record.key_verdicts([rejected] * 10 + [pending, gone], {"b" * 64: "both-refuse"}, {})[key].verdict,
            "search-incomplete",
        )

    def test_an_open_population_key_is_ruled_by_the_reason_its_record_states(self) -> None:
        # The spec-pool re-download ran, so an open combination no longer awaits it: its ruling is the reason the
        # population record's verdict table states. No key is past the 5% unfetchable share (a17) today, so the line
        # that says so is authored; the differing line (a9) is the next test's.
        record = REPO / "docs/openapi-surface/witness-search-combination-populations"
        readme = (record / "README.md").read_text(encoding="utf-8")
        key = "combo-tag-only-operation-id"
        line = next(
            line
            for line in readme.splitlines()
            if line.startswith(f"| `{key}` | `search-incomplete` |") and line.count(" | ") == 2
        )
        why = "6 of its 24 candidates are permanently unfetchable, more than 5%"
        for given, opening, closing, evidence in (
            (
                f"| `{key}` | `search-incomplete` | {why} |",
                "awaits the user's ruling on what settles a key past 5%",
                why,
                "docs/openapi-surface/witness-search-combination-populations/README.md#verdicts",
            ),
            ("", "awaits the user's answer on the 40-hour spec-pool re-download", "", None),
        ):
            with self.subTest(given=given or "no record line"):
                # The verdict table is read beside the settlement the ledger is given.
                edited = self.scratch / f"population-{len(list(self.scratch.iterdir()))}"
                edited.mkdir()
                (edited / "settlement.tsv").write_bytes((record / "settlement.tsv").read_bytes())
                (edited / "README.md").write_text(readme.replace(line, given), "utf-8")
                result = run("--settlement", str(edited / "settlement.tsv"))
                self.assertEqual(result.returncode, 0, result.stderr)
                derived = {row.split("\t")[0]: row.split("\t") for row in result.stdout.splitlines()}
                row = derived[f"combination:{key}"]
                self.assertEqual(row[3], "residual-awaiting-ruling", result.stderr)
                self.assertTrue(row[5].startswith(opening), row[5])
                self.assertTrue(row[5].endswith(closing), row[5])
                if evidence is not None:
                    self.assertEqual(row[4], evidence)

    def test_a_key_kept_open_only_by_a_ruled_crozier_refusal_names_that_refusal(self) -> None:
        # Manager ruling a79: combo-tag-only-operation-id's one differing pending candidate is a document crozier
        # refuses under a refusal the ledger carries `residual-ruled`, so the key is ruled by that refusal (a132).
        record = REPO / "docs/openapi-surface/witness-search-combination-populations"
        key = "combination:combo-tag-only-operation-id"
        refusal = "output:4ca23f50f2e3/crozier-refuses-null-component-schema"
        derived_now = run()
        self.assertEqual(derived_now.returncode, 0, derived_now.stderr)
        rows = {
            row["gap_id"]: row
            for row in csv.DictReader(io.StringIO(derived_now.stdout), delimiter="\t", quoting=csv.QUOTE_NONE)
        }
        self.assertEqual(rows[refusal]["state"], "residual-ruled")
        self.assertEqual(rows[key]["state"], "residual-ruled")
        self.assertTrue(rows[key]["ruling"].startswith("design-review ruling empty-sdk-refused (2026-11-01): "))
        self.assertIn(f"`{refusal}`", rows[key]["ruling"])
        self.assertIn("still has no witness", rows[key]["ruling"])
        # Pending beside a differing document crozier generates (tsg's wallet, put back as it was before its fix), the
        # key awaits a fix decision again.
        text = (record / "settlement.tsv").read_text(encoding="utf-8")
        line = next(line for line in text.splitlines() if line.startswith("f0df0b54fdeb"))
        cells = line.split("\t")
        cells[2] += ",combo-tag-only-operation-id"
        cells[3] = "differing"
        edited = self.scratch / "population-mixed"
        edited.mkdir()
        (edited / "settlement.tsv").write_text(text.replace(line, "\t".join(cells)), encoding="utf-8")
        shutil.copy(record / "README.md", edited / "README.md")
        result = run("--settlement", str(edited / "settlement.tsv"), "--comparisons", str(self.differing(cells[0])))
        self.assertEqual(result.returncode, 0, result.stderr)
        derived = {row.split("\t")[0]: row.split("\t") for row in result.stdout.splitlines()}
        self.assertEqual(derived[key][3], "residual-awaiting-ruling")
        self.assertTrue(
            derived[key][5].startswith("awaits the user's decision whether to fix the newly found differences"),
            derived[key][5],
        )

    def test_a_key_open_for_anything_beside_a_ruled_refusal_still_awaits_its_ruling(self) -> None:
        # Manager ruling a133: a ruled refusal rules the key only where nothing else keeps it open.
        record = REPO / "docs/openapi-surface/witness-search-combination-populations"
        key = "combo-tag-only-operation-id"
        refused = "4ca23f50f2e3"
        settlement = (record / "settlement.tsv").read_text(encoding="utf-8")
        readme = (record / "README.md").read_text(encoding="utf-8")
        comparisons = (REPO / MEASUREMENTS / "comparisons.tsv").read_text(encoding="utf-8")
        header = comparisons.split("\n", 1)[0].split("\t")

        def pending(outcome: str) -> str:
            """The settlement with one more candidate of the key, of a document already settled `outcome`."""
            line = next(line for line in settlement.splitlines() if line.split("\t")[3] == outcome)
            cells = line.split("\t")
            cells[2] += f",{key}"
            return settlement.replace(line, "\t".join(cells))

        def differing(mode: str) -> str:
            """The comparisons with the refused document's `mode` row reading `differs`."""
            lines = comparisons.split("\n")
            for number, line in enumerate(lines):
                cells = line.split("\t")
                if cells[0].startswith(refused) and cells[header.index("mode")] == mode:
                    cells[header.index("outcome")] = "differs"
                    lines[number] = "\t".join(cells)
            return "\n".join(lines)

        why = "differ from the pair (manager ruling a9) |"
        line = next(line for line in readme.splitlines() if line.startswith(f"| `{key}` |") and line.endswith(why))
        owed = readme.replace(line, line.removesuffix(" |") + "; 2 candidates owe a fetch that could still answer |")
        for reason, settled, stated, compared in (
            ("an ungenerated candidate", pending("unsettled"), readme, comparisons),
            ("a candidate that byte-matches", pending("byte-matched"), readme, comparisons),
            ("an unfetched candidate", settlement, owed, comparisons),
            ("a refusal in one mode only", settlement, readme, differing("literals")),
        ):
            with self.subTest(reason=reason):
                edited = self.scratch / reason.replace(" ", "-")
                edited.mkdir()
                (edited / "settlement.tsv").write_text(settled, encoding="utf-8")
                (edited / "README.md").write_text(stated, encoding="utf-8")
                (edited / "comparisons.tsv").write_text(compared, encoding="utf-8")
                result = run(
                    "--settlement", str(edited / "settlement.tsv"), "--comparisons", str(edited / "comparisons.tsv")
                )
                derived = {row.split("\t")[0]: row.split("\t") for row in result.stdout.splitlines()}
                self.assertIn(f"combination:{key}", derived, result.stderr)
                row = derived[f"combination:{key}"]
                self.assertEqual(row[3], "residual-awaiting-ruling", row[5])
                self.assertTrue(row[5].startswith("awaits the user's decision whether to fix"), row[5])

        def unruled(causes: str) -> str:
            line = next(line for line in causes.splitlines() if line.startswith(refused))
            return causes.replace(line, line.replace("empty-sdk-refused", "awaiting-fix-decision"))

        with self.subTest(reason="a refusal no ruling covers"):
            result = run("--root", str(self.overlay(f"{MEASUREMENTS}/crozier-refusal-causes.tsv", unruled)))
            derived = {row.split("\t")[0]: row.split("\t") for row in result.stdout.splitlines()}
            refusal = derived[f"output:{refused}/crozier-refuses-null-component-schema"]
            self.assertEqual(refusal[3], "residual-awaiting-ruling", result.stderr)
            self.assertEqual(derived[f"combination:{key}"][3], "residual-awaiting-ruling", result.stderr)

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
