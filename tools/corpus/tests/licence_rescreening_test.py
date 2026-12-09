"""Boundary coverage for the screening-record gate.

`docs/licence-rescreening.md` is the only record of which licence-blocked
candidates the widened corpus rule admits, and the node that registers
witnesses works from it. Two ways it can lie: a line can omit half its
screening, and a line can cover several documents at once so that the ones
nobody screened are hidden inside a plural. `tools/corpus/licence-rescreening-check.py`
refuses both, and derives the candidate set from the six region ledgers rather
than from the record's own account of its scope.

These tests drive the REAL script. `TheGateHoldsTheFinishedRecord` runs it over
the REAL repository — the invocation `just lint-licence-rescreening` runs. The
mutation cases plant a small but REAL tree (six region files with the sections
the gate reads, and a record answering them) and break one demand at a time,
requiring the failure to name it: without that half, "the gate passes" would be
indistinguishable from "the gate matches nothing at all".

Run: `just test-licence-rescreening` (part of `just check`).
"""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# Every child these tests start has its output decoded as UTF-8, so a Python
# child writes UTF-8 too, whatever the platform locale (cp1252 on Windows).
os.environ["PYTHONUTF8"] = "1"

REPO = Path(__file__).resolve().parents[3]
SCRIPT = REPO / "tools" / "corpus" / "licence-rescreening-check.py"
RECORD = "docs/licence-rescreening.md"
SHA = "0" * 40
OTHER_SHA = "1" * 40

RECORD_HEADER = (
    "| candidate | source | pinned ref | licence | admission |"
    " why the rule reaches it or does not | rows it declares |"
    " document check | generate |\n"
    "|---|---|---|---|---|---|---|---|---|"
)
ENTRIES = (
    "## Entries\n\n"
    "| key | oas | spec location | category | evidence | crozier sites |"
    " why bytes could move | settlement |\n"
    "|---|---|---|---|---|---|---|---|\n"
    "| `format-ipv6` | 3.1 | Schema Object.format | gap | none | none |"
    " none | FIXTURE |\n"
)
LEDGER_HEADER = (
    "| candidate | ref | license | counted in the fetched bytes | what became of it |\n|---|---|---|---|---|"
)


def ledger_row(candidate: str) -> str:
    return (
        f"| {candidate} | commit `{SHA}` | none declared | `format: ipv6`=1 |"
        " not a witness — nothing grants redistribution |"
    )


def record_line(
    candidate: str = "`example/one` `openapi.yaml`",
    source: str = "`schemas.md#{row}`",
    ref: str = (
        "commit `" + SHA + "`, at"
        " `https://raw.githubusercontent.com/example/one/" + SHA + "/openapi.yaml`"
        " (1,024 bytes, MD5 `" + "a" * 32 + "`)"
    ),
    licence: str = "none declared",
    verdict: str = "still-blocked",
    why: str = "nothing grants redistribution, so the widening reaches nothing",
    declares: str = "`format-ipv6` = **1**",
    checked: str = "`fern check` at CLI 5.114.1 → **exit 0**, `All checks passed`",
    generated: str = ("`fern generate --group python-sdk --preview` at 5.20.0 → **exit 0**, 12 `.py` files"),
) -> str:
    cells = [
        candidate,
        source,
        ref,
        licence,
        verdict,
        why,
        declares,
        checked,
        generated,
    ]
    return "| " + " | ".join(cells) + " |"


def region_row(region: str, prefix: str, root: Path = REPO) -> tuple[int, str]:
    """The 1-based line and text of the one row of a region file whose first cell starts with `prefix`.

    Found by content, so an edit above the row moves it without breaking the test.
    """
    lines = (root / f"docs/openapi-surface/{region}.md").read_text(encoding="utf-8").split("\n")
    matches = [(number, line) for number, line in enumerate(lines, 1) if line.startswith(f"| {prefix}")]
    assert len(matches) == 1, f"expected one {region}.md row starting {prefix!r}, found {matches}"
    return matches[0]


def citation(region: str, prefix: str) -> str:
    return f"{region}.md#{load_gate().row_identity(region_row(region, prefix)[1])}"


def load_gate():
    spec = importlib.util.spec_from_file_location("licence_rescreening_check", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_gate(root: Path = REPO, script: Path = SCRIPT):
    """The gate exactly as `just lint-licence-rescreening` runs it."""
    return subprocess.run([sys.executable, str(script)], cwd=root, capture_output=True, text=True, encoding="utf-8")


class TheGateHoldsTheFinishedRecord(unittest.TestCase):
    def test_the_committed_record_passes(self) -> None:
        result = run_gate()
        self.assertEqual(result.returncode, 0, f"{RECORD} does not hold:\n{result.stderr}")

    def test_it_is_quiet_on_success(self) -> None:
        result = run_gate()
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")

    def test_the_record_screens_the_certain_candidate(self) -> None:
        """LORIS is the admitted candidate the record settles a gap row with (and a
        registered corpus row since), so the record must keep naming it at the
        commit it was screened at."""
        text = (REPO / RECORD).read_text(encoding="utf-8")
        self.assertIn("aces/Loris", text)
        self.assertIn("3305a00312178ea75f135be1564beaf222b25822", text)

    def test_no_line_records_a_fern_run_as_not_run(self) -> None:
        gate = load_gate()
        _, rows = gate.record_rows((REPO / RECORD).read_text(encoding="utf-8"))
        self.assertGreater(len(rows), 60, "the record lost most of its lines")
        for line, cells in rows:
            self.assertNotIn("not run", " ".join(cells[-2:]), f"{RECORD}:{line} skips a Fern run")


class TheAuthoritativeSetComesFromTheRegionLedgers(unittest.TestCase):
    """The gate derives its scope; these hold that derivation to the real files."""

    def test_the_real_region_files_yield_the_real_candidate_set(self) -> None:
        gate = load_gate()
        documents, rows = gate.authoritative(REPO)
        self.assertGreater(len(documents), 60)
        self.assertGreater(len(rows), 40)
        for expected in (
            "aces/Loris:modules/dataquery/static/schema.yml",
            "drakkan/sftpgo:openapi/openapi.yaml",
            "https://api.short.io/openapi.json",
            "fulfillment.com/2.0",
            "DANIELCHURCHLEY/vehicle-api/1.0.0",
            "curedao/curedao-monorepo",
        ):
            self.assertIn(expected, documents, f"{expected} fell out of the set")
        for expected in (
            citation("security", "`http-hoba` | `witness-blocked`"),
            citation("parameters", "`parameter-style-spacedelimited-query-scalar` | witness-blocked"),
            citation("schemas", "`api-evangelist/mparticle`"),
        ):
            self.assertIn(expected, rows, f"{expected} fell out of the in-scope rows")

    def test_a_pooled_region_row_splits_into_its_members(self) -> None:
        """The ten SwaggerHub documents of one `schemas.md` row are ten."""
        gate = load_gate()
        row = region_row("schemas", "SwaggerHub `frank-kilcommins/")[1]
        candidate = row.strip().strip("|").split(" | ")[0]
        self.assertEqual(len(gate.documents_in(candidate)), 10)

    def test_a_settled_witness_row_is_not_in_scope(self) -> None:
        """`witness-found` rows are answers, not blocked candidates."""
        gate = load_gate()
        _, rows = gate.authoritative(REPO)
        settled = [
            line
            for line in (REPO / "docs/openapi-surface/bodies-media.md").read_text(encoding="utf-8").split("\n")
            if line.startswith("| `") and "| `witness-found` |" in line
        ]
        self.assertTrue(settled, "bodies-media.md lost its settled witness rows, so this proves nothing")
        for line in settled:
            self.assertNotIn(f"bodies-media.md#{gate.row_identity(line)}", rows)


class TheGateStillDiscriminates(unittest.TestCase):
    """Plant a real tree, break one demand, require a failure naming it."""

    def plant(self, ledger: list[str], lines, extra_region: str = "") -> Path:
        root = Path(tempfile.mkdtemp(prefix="licence-rescreening-probe-"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        surface = root / "docs" / "openapi-surface"
        surface.mkdir(parents=True)
        gate = load_gate()
        body = (
            "# probe\n\n"
            + ENTRIES
            + "\n### Witness search (issue #188)\n\n"
            + LEDGER_HEADER
            + "\n"
            + "\n".join(ledger)
            + "\n"
            + extra_region
        )
        for region in gate.REGIONS:
            text = body if region == "schemas" else "# probe\n\n" + ENTRIES
            (surface / f"{region}.md").write_text(text, encoding="utf-8", newline="\n")
        rows = {}
        schemas = (surface / "schemas.md").read_text(encoding="utf-8").split("\n")
        for line in schemas:
            if line in ledger:
                rows[ledger.index(line)] = gate.row_identity(line)
        rendered = [line.format(**{f"row{n}": rows[n] for n in rows}, row=rows.get(0, "")) for line in lines]
        (root / RECORD).write_text(
            "# probe\n\n## The record\n\n" + RECORD_HEADER + "\n" + "\n".join(rendered) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        script = root / SCRIPT.relative_to(REPO)
        script.parent.mkdir(parents=True)
        script.write_text(SCRIPT.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        return root

    def gate_over(self, ledger, lines, extra_region: str = ""):
        root = self.plant(ledger, lines, extra_region)
        return run_gate(root, root / SCRIPT.relative_to(REPO))

    def one(self, **overrides):
        return [ledger_row("`example/one` `openapi.yaml`")], [record_line(**overrides)]

    def test_the_reference_tree_passes_so_each_planted_break_is_the_break(self) -> None:
        result = self.gate_over(*self.one())
        self.assertEqual(
            result.returncode,
            0,
            f"the reference tree does not pass, so the cases below prove nothing:\n{result.stderr}",
        )

    def test_a_grouped_line_fails(self) -> None:
        """Two documents on one line is the failure this record exists to avoid."""
        ledger = [ledger_row("`example/one` `openapi.yaml`; `example/two` `api.json`")]
        lines = [record_line(candidate="`example/one` `openapi.yaml`; `example/two` `api.json`")]
        result = self.gate_over(ledger, lines)
        self.assertEqual(result.returncode, 1)
        self.assertIn("names 2 documents, not 1", result.stderr)

    def test_an_omitted_member_of_a_pool_fails(self) -> None:
        ledger = [ledger_row("`example/one` `openapi.yaml`; `example/two` `api.json`")]
        result = self.gate_over(ledger, [record_line()])
        self.assertEqual(result.returncode, 1)
        self.assertIn("example/two:api.json", result.stderr)
        self.assertIn("no line of the record screens", result.stderr)

    def test_splitting_the_pool_passes(self) -> None:
        ledger = [ledger_row("`example/one` `openapi.yaml`; `example/two` `api.json`")]
        lines = [
            record_line(),
            record_line(candidate="`example/two` `api.json`"),
        ]
        result = self.gate_over(ledger, lines)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_a_duplicated_document_fails(self) -> None:
        result = self.gate_over(
            [ledger_row("`example/one` `openapi.yaml`")],
            [record_line(), record_line()],
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("is already recorded at line", result.stderr)

    def test_an_uncited_in_scope_row_fails(self) -> None:
        ledger = [
            ledger_row("`example/one` `openapi.yaml`"),
            ledger_row("`example/two` `api.json`"),
        ]
        lines = [record_line(), record_line(candidate="`example/two` `api.json`")]
        # Both documents are screened, but the second line cites the first row.
        result = self.gate_over(ledger, [line.replace("{row1}", "{row}") for line in lines])
        self.assertEqual(result.returncode, 1)
        self.assertIn("no line of the record cites it", result.stderr)

    def test_a_citation_that_does_not_name_the_document_fails(self) -> None:
        ledger = [
            ledger_row("`example/one` `openapi.yaml`"),
            ledger_row("`example/two` `api.json`"),
        ]
        lines = [
            record_line(source="`schemas.md#{row1}`"),
            record_line(candidate="`example/two` `api.json`", source="`schemas.md#{row1}`"),
        ]
        result = self.gate_over(ledger, lines)
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not name example/one:openapi.yaml", result.stderr)

    def test_a_citation_sharing_only_the_file_name_does_not_name_the_document(self) -> None:
        """Another repository's document of the same name is not this one."""
        ledger = [ledger_row("`example/one` `openapi.yaml`"), ledger_row("`example/two` `api.json`")]
        lines = [
            record_line(source="`schemas.md#{row1}`"),
            record_line(candidate="`other/repo` `openapi.yaml`", source="`schemas.md#{row1}`"),
        ]
        result = self.gate_over(ledger, lines)
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not name other/repo:openapi.yaml", result.stderr)

    def test_a_longer_repository_name_does_not_name_the_document(self) -> None:
        """`example/one` is a different repository from `example/one-extra`."""
        ledger = [ledger_row("`example/one-extra` `openapi.yaml`")]
        lines = [
            record_line(candidate="`example/one-extra` `openapi.yaml`", source="`schemas.md#{row}`"),
            record_line(source="`schemas.md#{row}`"),
        ]
        result = self.gate_over(ledger, lines)
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not name example/one:openapi.yaml", result.stderr)
        self.assertNotIn("does not name example/one-extra", result.stderr)

    def test_a_repository_named_only_in_prose_does_not_name_the_document(self) -> None:
        ledger = [
            f"| `example/two` `api.json` | commit `{SHA}` | none declared | `format: ipv6`=1 |"
            " not a witness — nothing grants redistribution, unlike example/one |"
        ]
        lines = [
            record_line(candidate="`example/two` `api.json`", source="`schemas.md#{row}`"),
            record_line(source="`schemas.md#{row}`"),
        ]
        result = self.gate_over(ledger, lines)
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not name example/one:openapi.yaml", result.stderr)

    def test_a_document_named_by_whole_segments_of_an_address_is_named(self) -> None:
        """A SwaggerHub row names its document only in its address."""
        address = "https://api.swaggerhub.com/apis/owner/query/1.0.0"
        ledger = [
            f"| `example/one` `openapi.yaml` | commit `{SHA}` | none declared | `format: ipv6`=1 |"
            f" not a witness — nothing grants redistribution; mirrored at `{address}` |"
        ]
        lines = [
            record_line(source="`schemas.md#{row}`"),
            record_line(candidate="SwaggerHub `owner/query/1.0.0`", source="`schemas.md#{row}`"),
        ]
        passed = self.gate_over(ledger, lines)
        self.assertEqual(0, passed.returncode, passed.stderr)
        lines[1] = record_line(candidate="SwaggerHub `owner/query/1.0`", source="`schemas.md#{row}`")
        result = self.gate_over(ledger, lines)
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not name owner/query/1.0", result.stderr)

    def test_a_malformed_address_in_the_cited_row_is_reported_not_raised(self) -> None:
        ledger = [
            f"| `example/one` `openapi.yaml` | commit `{SHA}` | none declared | `format: ipv6`=1 |"
            " not a witness — nothing grants redistribution; mirrored at `http://[::1/owner/query/1.0.0` |"
        ]
        lines = [
            record_line(source="`schemas.md#{row}`"),
            record_line(candidate="SwaggerHub `owner/query/2.0.0`", source="`schemas.md#{row}`"),
        ]
        result = self.gate_over(ledger, lines)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("does not name owner/query/2.0.0", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_a_missing_source_citation_fails(self) -> None:
        result = self.gate_over(*self.one(source="the schemas ledger"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("no `<region>.md#row-<id>` source citation", result.stderr)

    def test_a_citation_by_physical_line_fails_and_says_what_to_cite(self) -> None:
        result = self.gate_over(*self.one(source="`schemas.md:9`"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("no `<region>.md#row-<id>` source citation", result.stderr)
        self.assertIn("`schemas.md:9` cites a physical line", result.stderr)

    def test_a_citation_naming_no_row_fails(self) -> None:
        result = self.gate_over(*self.one(source="`schemas.md#row-000000000000`"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("schemas.md#row-000000000000 is no table row of that file", result.stderr)

    def test_a_citation_into_a_file_that_is_no_region_fails(self) -> None:
        result = self.gate_over(*self.one(source="`corpus.md#row-000000000000`"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("corpus.md#row-000000000000 is not a region file", result.stderr)

    def test_a_verdict_outside_the_two_words_fails(self) -> None:
        result = self.gate_over(*self.one(verdict="maybe"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("'maybe'", result.stderr)

    def test_a_verdict_with_no_reason_fails(self) -> None:
        result = self.gate_over(*self.one(why="yes"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("carries no reason", result.stderr)

    def test_a_ref_with_no_fetch_url_fails(self) -> None:
        result = self.gate_over(*self.one(ref=f"commit `{SHA}`"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("names no fetch URL", result.stderr)

    def test_a_ref_with_no_fingerprint_fails(self) -> None:
        result = self.gate_over(*self.one(ref=f"commit `{SHA}`, at `https://example.test/openapi.yaml`"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("fingerprint", result.stderr)

    def test_an_unpinned_ref_fails(self) -> None:
        result = self.gate_over(
            *self.one(ref="at `https://example.test/openapi.yaml` (1,024 bytes, MD5 `" + "a" * 32 + "`)")
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("40-character commit", result.stderr)

    def test_no_immutable_ref_passes_when_it_says_why(self) -> None:
        result = self.gate_over(
            *self.one(
                ref="no immutable ref — SwaggerHub republishes a version in place,"
                " so the bytes can change without the address changing; fetched at"
                " `https://example.test/swagger.json` (1,024 bytes, MD5 `" + "a" * 32 + "`)"
            )
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_a_fern_check_recorded_as_not_run_fails(self) -> None:
        result = self.gate_over(*self.one(checked="`fern check` not run — the licence blocks it first"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("records `fern check` as `not run`", result.stderr)

    def test_a_generate_recorded_as_not_run_fails(self) -> None:
        result = self.gate_over(
            *self.one(generated="`fern generate --group python-sdk --preview` not run — the same licence bar")
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("as `not run`", result.stderr)

    def test_a_fern_run_with_no_exit_status_fails(self) -> None:
        result = self.gate_over(*self.one(checked="`fern check` at CLI 5.114.1 → `All checks passed`"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("carries no `fern check` exit status", result.stderr)

    def test_a_missing_generate_command_fails(self) -> None:
        result = self.gate_over(*self.one(generated="**exit 0**, 12 `.py` files"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("names no `fern generate", result.stderr)

    def test_an_unknown_coverage_row_fails(self) -> None:
        result = self.gate_over(*self.one(declares="`format-ipv7` = **1**"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("format-ipv7", result.stderr)
        self.assertIn("no region file carries", result.stderr)

    def test_declaring_nothing_must_say_so(self) -> None:
        result = self.gate_over(*self.one(declares="—"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not say `none`", result.stderr)

    def test_a_short_row_fails(self) -> None:
        ledger, lines = self.one()
        result = self.gate_over(ledger, [lines[0].replace(" | none declared |", " |", 1)])
        self.assertEqual(result.returncode, 1)
        self.assertIn("cells, not 9", result.stderr)


class ACitationFollowsItsRowAndNotItsLine(unittest.TestCase):
    """Issue #371, over a copy of the REAL record and the REAL six region files."""

    def copy(self) -> Path:
        root = Path(tempfile.mkdtemp(prefix="licence-rescreening-probe-"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        gate = load_gate()
        for relative in [RECORD, SCRIPT.relative_to(REPO).as_posix()] + [
            f"docs/openapi-surface/{region}.md" for region in gate.REGIONS
        ]:
            (root / relative).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / relative, root / relative)
        return root

    def gate(self, root: Path, *arguments: str):
        script = root / SCRIPT.relative_to(REPO)
        return subprocess.run(
            [sys.executable, str(script), *arguments], cwd=root, capture_output=True, text=True, encoding="utf-8"
        )

    def cited(self) -> list[tuple[str, str]]:
        gate = load_gate()
        _, rows = gate.record_rows((REPO / RECORD).read_text(encoding="utf-8"))
        return [found for _, cells in rows for found in gate.SOURCE.findall(cells[1])]

    def test_every_committed_citation_is_a_row_identity_and_none_is_a_line(self) -> None:
        gate = load_gate()
        _, rows = gate.record_rows((REPO / RECORD).read_text(encoding="utf-8"))
        self.assertGreater(len(rows), 60, "the record lost most of its lines")
        for line, cells in rows:
            self.assertIsNone(gate.LINE_CITATION.search(cells[1]), f"{RECORD}:{line} cites a physical line")
            self.assertTrue(gate.SOURCE.findall(cells[1]), f"{RECORD}:{line} cites no row identity")
        for region, identity in self.cited():
            self.assertIn(identity, gate.region_rows(REPO, region), f"{region}.md#{identity} resolves to no row")

    def test_unrelated_lines_above_every_cited_row_leave_the_record_passing(self) -> None:
        root = self.copy()
        for region in load_gate().REGIONS:
            path = root / f"docs/openapi-surface/{region}.md"
            path.write_text(
                "# moved\n\nA paragraph nobody cites.\n\n| an | uncited |\n|---|---|\n| table | row |\n\n"
                + path.read_text(encoding="utf-8"),
                encoding="utf-8",
                newline="\n",
            )
        result = self.gate(root)
        self.assertEqual((result.returncode, result.stderr), (0, ""))

    def test_removing_a_cited_row_fails_naming_the_citation(self) -> None:
        root = self.copy()
        region, identity = self.cited()[0]
        path = root / f"docs/openapi-surface/{region}.md"
        _, row = load_gate().region_rows(REPO, region)[identity]
        text = path.read_text(encoding="utf-8")
        self.assertIn(row + "\n", text)
        path.write_text(text.replace(row + "\n", ""), encoding="utf-8", newline="\n")
        result = self.gate(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"{region}.md#{identity} is no table row of that file", result.stderr)

    def test_changing_a_cited_row_fails_and_reports_where_the_row_now_is(self) -> None:
        root = self.copy()
        region, identity = self.cited()[0]
        path = root / f"docs/openapi-surface/{region}.md"
        line, row = load_gate().region_rows(REPO, region)[identity]
        changed = row.rstrip("|").rstrip() + " (re-measured) |"
        path.write_text(path.read_text(encoding="utf-8").replace(row, changed), encoding="utf-8", newline="\n")
        result = self.gate(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"{region}.md#{identity} is no table row of that file", result.stderr)
        # The edited row is still in scope under its new identity, and the
        # diagnostic carries its physical line so the author can find it.
        new = f"{region}.md#{load_gate().row_identity(changed)} ({region}.md:{line})"
        self.assertIn(f"{new} is blocked on a licence and no line of the record cites it", result.stderr)

    def test_identities_lists_each_in_scope_row_by_citation_and_line(self) -> None:
        result = self.gate(self.copy(), "--identities")
        self.assertEqual((result.returncode, result.stderr), (0, ""))
        listed = [line.split("\t") for line in result.stdout.splitlines()]
        gate = load_gate()
        _, in_scope = gate.authoritative(REPO)
        self.assertEqual({cells[0]: cells[1] for cells in listed}, in_scope)
        line, row = region_row("schemas", "`api-evangelist/mparticle`")
        self.assertIn([f"schemas.md#{gate.row_identity(row)}", f"schemas.md:{line}"], [c[:2] for c in listed])

    def test_an_unknown_argument_is_a_usage_error_on_stderr(self) -> None:
        result = self.gate(self.copy(), "--rows")
        self.assertEqual((result.returncode, result.stdout), (2, ""))
        self.assertIn("unknown argument(s) --rows", result.stderr)
        self.assertIn("--identities", result.stderr)


class TheRecordIsWhereTheGateSaysItIs(unittest.TestCase):
    def test_a_record_with_no_table_fails(self) -> None:
        root = Path(tempfile.mkdtemp(prefix="licence-rescreening-probe-"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        (root / "docs").mkdir(parents=True)
        (root / RECORD).write_text("# probe\n\nno table here\n", encoding="utf-8", newline="\n")
        script = root / SCRIPT.relative_to(REPO)
        script.parent.mkdir(parents=True)
        script.write_text(SCRIPT.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        result = run_gate(root, script)
        self.assertEqual(result.returncode, 1)
        self.assertIn("records nothing", result.stderr)

    def test_the_region_keys_it_validates_against_are_the_real_ones(self) -> None:
        keys = load_gate().region_keys(REPO)
        self.assertGreater(len(keys), 300, "the region walk found almost no keys")
        self.assertEqual(keys["parameter-style-spacedelimited-query-scalar"], "parameters")
        self.assertEqual(keys["media-type-range"], "bodies-media")
        self.assertEqual(keys["duplicate-normalized-paths"], "document-paths")
        self.assertEqual(keys["http-hoba"], "security")
        self.assertEqual(keys["reference-summary"], "oas31-extensions")


class TheGateAndItsTestsAreBothInTheDeterministicTier(unittest.TestCase):
    def test_check_runs_both(self) -> None:
        # `just check` runs every affected project's `lint` and `test`; the
        # corpus project's aggregates name these two targets, the targets run
        # these two files, and the project is not promoted out of that tier.
        project = json.loads((REPO / "tools" / "corpus" / "project.json").read_text(encoding="utf-8"))
        targets = project["targets"]
        self.assertNotIn("tier:promoted", project["tags"])
        self.assertIn("lint-licence-rescreening", targets["lint"]["dependsOn"])
        self.assertIn("test-licence-rescreening", targets["test"]["dependsOn"])
        self.assertEqual(
            targets["lint-licence-rescreening"]["options"]["command"],
            f"python3 {SCRIPT.relative_to(REPO).as_posix()}",
        )
        self.assertEqual(
            targets["test-licence-rescreening"]["options"]["command"],
            "uv run --locked --all-packages pytest --cov --cov-report= "
            f"{Path(__file__).resolve().relative_to(REPO).as_posix()}",
        )


if __name__ == "__main__":
    unittest.main()
