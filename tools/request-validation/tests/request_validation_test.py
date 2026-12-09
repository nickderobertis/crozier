"""The request-validation sweep's journey: `sweep.py` run as a command over one
small document, against a real Prism it serves locally.

The sweep reads its registry, sources and Prism pin from the checkout it sits in,
so the journey lays out a scratch checkout holding one registered golden (the
document beside this file, in both enum modes) and runs a copy of the tool there.
SDKs come from the real `crozier` binary; a wrapper around it records the digest
of every document it is asked to generate from.

Needs `CROZIER_BIN` (the project's `test` target builds and names it), Node with
Prism or npx, and ruff. A missing one skips locally and fails under `CI`, the
live suite's posture.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
TOOL = REPO / "tools" / "request-validation"
DOCUMENT = Path(__file__).parent / "data" / "journey.openapi.yml"
GOLDEN = "request-validation-journey"

_spec = importlib.util.spec_from_file_location("request_validation_sweep", TOOL / "sweep.py")
assert _spec is not None and _spec.loader is not None
sweep = importlib.util.module_from_spec(_spec)
sys.modules["request_validation_sweep"] = sweep
_spec.loader.exec_module(sweep)

# The document's calls, in the order its reference documents them: the three
# root-client calls (untagged operations) first, then the grouped ones. Stated
# here, not derived from the sweep, so a sweep that skips a class of calls or
# records one twice disagrees with it.
DOCUMENTED_CALLS = [
    "GET /status",  # client.get_status()
    "POST /notes",  # client.create_note(...)
    "POST /files",  # client.upload_file(...), documented as a placeholder
    "GET /widgets",  # client.widgets.list_widgets()
    "POST /widgets",  # client.widgets.create_widget(...)
    "POST /vault",  # client.vault.store_secret(...)
]
BODY = {"location": "request", "pointer": "/body"}
REJECTED_EVERYWHERE = {
    "POST /notes": ("problem+json", [{**BODY, "message": "Request body must have required property 'author'"}]),
    "POST /widgets": ("sl-violations", [{**BODY, "message": "Request body must have required property 'owner'"}]),
}
VAULT = {
    "original": ("problem+json", [{"location": "request", "pointer": "", "message": "Invalid security scheme used"}]),
    "stripped": ("problem+json", [{**BODY, "message": "Request body must have required property 'author'"}]),
}


def _require(tool: str, value: str | None) -> str:
    if value:
        return value
    message = f"the request-validation journey needs {tool}, which is unavailable"
    if os.environ.get("CI"):
        pytest.fail(message)
    pytest.skip(message)


def _script(path: Path, body: str) -> Path:
    path.write_text(body, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR)
    return path


@pytest.fixture(scope="module")
def checkout(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """A scratch checkout whose only registered golden is the journey's document."""
    root = tmp_path_factory.mktemp("checkout")
    for relative in (
        "tools/request-validation/sweep.py",
        "tools/request-validation/_drive.py",
        "tests/live_e2e/_driver.py",
        "tests/live_e2e/conftest.py",
        "tools/corpus/corpus_sources.py",
        "tools/corpus/corpus_remote_ref_pins.py",
    ):
        (root / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / relative, root / relative)
    fixture = root / "tests" / "fixtures" / GOLDEN
    for tree in ("expected", "expected-literals"):
        (fixture / tree).mkdir(parents=True)
    shutil.copyfile(DOCUMENT, fixture / "openapi.yml")
    (root / "tests" / "fixtures" / "corpus-sources.tsv").write_text("# no registered corpus row\n", encoding="utf-8")
    return root


@pytest.fixture(scope="module")
def environment(tmp_path_factory: pytest.TempPathFactory) -> dict[str, str]:
    """The sweep's environment: the real crozier behind a wrapper that appends
    the SHA-256 of each `--spec` it is given to `SPEC_DIGESTS`."""
    crozier = _require("the crozier binary (CROZIER_BIN)", os.environ.get("CROZIER_BIN"))
    _require("Node with Prism or npx", shutil.which("prism") or shutil.which("npx"))
    _require("ruff", shutil.which("ruff"))
    tools = tmp_path_factory.mktemp("tools")
    wrapper = _script(
        tools / "crozier-recording",
        "#!/usr/bin/env bash\n"
        "set -euo pipefail\n"
        'previous=""\n'
        'for argument in "$@"; do\n'
        '  if [ "$previous" = "--spec" ]; then sha256sum "$argument" | cut -d" " -f1 >> "$SPEC_DIGESTS"; fi\n'
        '  previous="$argument"\n'
        "done\n"
        f'exec "{Path(crozier).resolve()}" "$@"\n',
    )
    return {**os.environ, "CROZIER_BIN": str(wrapper), "SPEC_DIGESTS": str(tools / "spec-digests")}


def run_sweep(
    checkout: Path, environment: dict[str, str], output: Path, *arguments: str
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(checkout / "tools/request-validation/sweep.py"), *arguments, "--output", str(output)],
        env=environment,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=900,
        check=False,
    )


CONTRACT = ("--goldens", "all", "--modes", "registered")


@pytest.fixture(scope="module")
def sweeps(
    checkout: Path, environment: dict[str, str], tmp_path_factory: pytest.TempPathFactory
) -> dict[str, tuple[Path, list[str]]]:
    """One sweep per `--mock-security` value: its output and the digests of the
    documents its SDKs were generated from."""
    outputs = {}
    digests = Path(environment["SPEC_DIGESTS"])
    for security in sweep.MOCK_SECURITY:
        digests.unlink(missing_ok=True)
        output = tmp_path_factory.mktemp(f"sweep-{security}") / "records"
        result = run_sweep(checkout, environment, output, *CONTRACT, "--mock-security", security)
        assert result.returncode == 0, result.stderr
        assert result.stdout == "" and result.stderr == "", "a clean sweep is quiet"
        outputs[security] = (output, digests.read_text(encoding="utf-8").split())
    return outputs


def records_of(output: Path) -> list[dict]:
    return [json.loads(line) for line in (output / "calls.jsonl").read_text(encoding="utf-8").splitlines()]


def table(path: Path) -> list[dict[str, str]]:
    with open(path, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


@pytest.mark.parametrize("security", sweep.MOCK_SECURITY)
def test_every_documented_call_has_exactly_one_record_in_documented_order(sweeps, security):
    records = records_of(sweeps[security][0])
    for mode in sweep.MODES:
        swept = [(record["operation"], record["call"]) for record in records if record["mode"] == mode]
        assert swept == [(operation, ordinal) for ordinal, operation in enumerate(DOCUMENTED_CALLS, 1)], mode
    assert len(records) == len(sweep.MODES) * len(DOCUMENTED_CALLS)
    assert {record["golden"] for record in records} == {GOLDEN}
    assert {record["mock_security"] for record in records} == {security}


@pytest.mark.parametrize("security", sweep.MOCK_SECURITY)
def test_each_record_has_exactly_the_contract_fields_and_value_sets(sweeps, security):
    for record in records_of(sweeps[security][0]):
        assert list(record) == [
            "golden",
            "mode",
            "operation",
            "call",
            "mock_security",
            "outcome",
            "violation_transport",
            "violations",
            "error",
        ]
        assert sweep.check_record(record) == []
        assert record["mode"] in ("python-enums", "literals")
        assert record["mock_security"] in ("original", "stripped")
        assert record["outcome"] in ("accepted", "rejected", "sdk-error", "harness-error")
        assert record["violation_transport"] in ("none", "sl-violations", "problem+json", "both")
        for violation in record["violations"]:
            assert list(violation) == ["location", "pointer", "message"] and violation["location"] == "request"


def test_the_record_check_refuses_what_the_contract_does_not_admit():
    good = dict(
        zip(sweep.CALL_FIELDS, ("g", "literals", "GET /x", 1, "original", "accepted", "none", [], None), strict=True)
    )
    assert sweep.check_record(good) == []
    for field, value in (
        ("mode", "enums"),
        ("call", 0),
        ("mock_security", "relaxed"),
        ("outcome", "skipped"),
        ("violation_transport", "header"),
        ("violations", [{"location": "response", "pointer": "", "message": "m"}]),
        ("error", "accepted calls carry none"),
    ):
        assert sweep.check_record({**good, field: value}), field
    assert sweep.check_record({**good, "extra": 1})
    assert sweep.check_record({key: good[key] for key in sweep.CALL_FIELDS[:-1]})


@pytest.mark.parametrize("security", sweep.MOCK_SECURITY)
def test_a_violation_is_rejected_whichever_transport_reports_it(sweeps, security):
    by_operation = {(record["mode"], record["operation"]): record for record in records_of(sweeps[security][0])}
    for mode in sweep.MODES:
        for operation, (transport, violations) in REJECTED_EVERYWHERE.items():
            record = by_operation[mode, operation]
            assert (record["outcome"], record["violation_transport"], record["violations"], record["error"]) == (
                "rejected",
                transport,
                violations,
                None,
            )
        for operation in ("GET /status", "POST /files", "GET /widgets"):
            record = by_operation[mode, operation]
            assert (record["outcome"], record["violation_transport"], record["violations"], record["error"]) == (
                "accepted",
                "none",
                [],
                None,
            )


def test_a_secured_call_meets_authentication_as_written_and_body_validation_when_stripped(sweeps):
    committed = hashlib.sha256(DOCUMENT.read_bytes()).hexdigest()
    for security in sweep.MOCK_SECURITY:
        output, generated_from = sweeps[security]
        for record in records_of(output):
            if record["operation"] == "POST /vault":
                assert (record["outcome"], record["violation_transport"], record["violations"]) == (
                    "rejected",
                    *VAULT[security],
                )
        # One SDK per mode, each generated from the committed bytes: stripping
        # reached only the copy the mock served.
        assert generated_from == [committed] * len(sweep.MODES)
        run = json.loads((output / "run.json").read_text(encoding="utf-8"))
        (document,) = run["documents"]
        assert document["sha256"] == committed
        assert ("removed the security requirement of 1 operation(s)" in document["served_changes"]) == (
            security == "stripped"
        )
        # Prism refuses a document with a dangling pointer; the copy it served
        # had that one schema emptied, and says so.
        assert any(change.endswith("-> #/components/schemas/Missing") for change in document["served_changes"])


@pytest.mark.parametrize("security", sweep.MOCK_SECURITY)
def test_the_summary_counts_are_counts_of_the_records(sweeps, security):
    output = sweeps[security][0]
    records = records_of(output)
    rows = table(output / "summary.tsv")
    assert [(row["golden"], row["mode"]) for row in rows] == [
        (GOLDEN, "python-enums"),
        (GOLDEN, "literals"),
        ("total", "-"),
    ]
    for row in rows:
        selected = [record for record in records if row["golden"] == "total" or record["mode"] == row["mode"]]
        count = {outcome: sum(1 for record in selected if record["outcome"] == outcome) for outcome in sweep.OUTCOMES}
        assert row["mock_security"] == security
        assert int(row["calls"]) == len(selected)
        assert int(row["accepted"]) == count["accepted"]
        assert int(row["rejected"]) == count["rejected"] == (3 if row["golden"] != "total" else 6)
        assert int(row["sdk_errors"]) == count["sdk-error"] == 0
        assert int(row["harness_errors"]) == count["harness-error"] == 0
        assert int(row["endpoints"]) == len({(record["mode"], record["operation"]) for record in selected})


@pytest.mark.parametrize("security", sweep.MOCK_SECURITY)
def test_the_rejections_table_keeps_the_published_columns_and_counts_rejected_records(sweeps, security):
    output = sweeps[security][0]
    with open(REPO / sweep.PUBLISHED_RECORD, encoding="utf-8") as stream:
        published = stream.readline().rstrip("\n").split("\t")
    with open(output / "rejections.tsv", encoding="utf-8") as stream:
        assert stream.readline().rstrip("\n").split("\t") == published == list(sweep.PUBLISHED_COLUMNS)
    rejected = [record for record in records_of(output) if record["outcome"] == "rejected"]
    rows = table(output / "rejections.tsv")
    assert sum(int(row["calls"]) for row in rows) == sum(int(row["finished_rejected"]) for row in rows) == len(rejected)
    assert [row["pointer"].split(" /body")[0] for row in rows] == ["POST /notes", "POST /widgets", "POST /vault"]
    assert all(row["golden"] == GOLDEN and row["gap_id"] == "-" for row in rows)


def test_the_output_records_the_pinned_prism_and_the_invocation(sweeps):
    run = json.loads((sweeps["stripped"][0] / "run.json").read_text(encoding="utf-8"))
    assert f"@stoplight/prism-cli@{run['prism_version']}" == run["prism_package"] == sweep.pinned_prism_package(REPO)
    assert run["invocation"] == {"goldens": "all", "modes": "registered", "mock_security": "stripped"}
    assert run["documents"][0]["document"] == f"tests/fixtures/{GOLDEN}/openapi.yml"
    assert run["documents"][0]["modes"] == ["python-enums", "literals"]


def test_two_invocations_over_one_input_write_identical_calls(sweeps, checkout, environment, tmp_path):
    again = tmp_path / "again"
    result = run_sweep(
        checkout, environment, again, "--goldens", GOLDEN, "--modes", "registered", "--mock-security", "stripped"
    )
    assert result.returncode == 0, result.stderr
    first = sweeps["stripped"][0]
    assert (again / "calls.jsonl").read_bytes() == (first / "calls.jsonl").read_bytes()
    assert (again / "summary.tsv").read_bytes() == (first / "summary.tsv").read_bytes()


def _prism_stand_in(directory: Path, version: str) -> dict[str, str]:
    """A `prism` first on PATH that reports `version` and cannot serve."""
    directory.mkdir()
    _script(
        directory / "prism",
        f'#!/usr/bin/env bash\nif [ "$1" = "--version" ]; then echo "{version}"; exit 0; fi\n'
        'echo "prism stand-in: cannot serve" >&2\nexit 7\n',
    )
    return {"PATH": f"{directory}{os.pathsep}{os.environ['PATH']}"}


def test_a_mock_that_cannot_serve_is_a_harness_error_for_every_call_and_never_a_rejection(
    checkout, environment, tmp_path
):
    pinned = sweep.pinned_prism_package(REPO).rpartition("@")[2]
    output = tmp_path / "records"
    result = run_sweep(
        checkout,
        {**environment, **_prism_stand_in(tmp_path / "bin", pinned)},
        output,
        *CONTRACT,
        "--mock-security",
        "original",
    )
    assert result.returncode == 3, result.stderr
    assert "12 of 12 documented calls were not measured (harness-error)" in result.stderr
    records = records_of(output)
    for mode in sweep.MODES:
        assert [record["operation"] for record in records if record["mode"] == mode] == DOCUMENTED_CALLS
    for record in records:
        assert sweep.check_record(record) == []
        assert (record["outcome"], record["violation_transport"], record["violations"]) == ("harness-error", "none", [])
        assert record["error"] == "Prism exited 7 before listening: prism stand-in: cannot serve"
    total = table(output / "summary.tsv")[-1]
    assert (total["calls"], total["rejected"], total["harness_errors"]) == ("12", "0", "12")
    assert table(output / "rejections.tsv") == []


def test_a_prism_other_than_the_pinned_one_is_refused_before_anything_is_measured(checkout, environment, tmp_path):
    output = tmp_path / "records"
    result = run_sweep(
        checkout,
        {**environment, **_prism_stand_in(tmp_path / "bin", "0.0.1")},
        output,
        *CONTRACT,
        "--mock-security",
        "original",
    )
    assert result.returncode == 1
    assert "reports '0.0.1', not the pinned" in result.stderr and "npm install -g" in result.stderr
    assert result.stdout == "" and not output.exists()


def test_an_invocation_the_contract_does_not_admit_is_refused(checkout, environment, tmp_path):
    missing = run_sweep(checkout, environment, tmp_path / "a", *CONTRACT)
    assert missing.returncode == 2 and "--mock-security" in missing.stderr
    relaxed = run_sweep(checkout, environment, tmp_path / "b", *CONTRACT, "--mock-security", "relaxed")
    assert relaxed.returncode == 2
    unknown = run_sweep(
        checkout,
        environment,
        tmp_path / "c",
        "--goldens",
        "nope",
        "--modes",
        "registered",
        "--mock-security",
        "original",
    )
    assert unknown.returncode == 1 and "not registered: nope" in unknown.stderr
    occupied = tmp_path / "d"
    occupied.mkdir()
    (occupied / "calls.jsonl").write_text("{}\n", encoding="utf-8")
    kept = run_sweep(checkout, environment, occupied, *CONTRACT, "--mock-security", "original")
    assert kept.returncode == 1 and "is not an empty directory" in kept.stderr
    assert (occupied / "calls.jsonl").read_text(encoding="utf-8") == "{}\n"
    assert all(result.stdout == "" for result in (missing, relaxed, unknown, kept))


def test_the_real_registry_lists_every_golden_tree_once_with_its_modes():
    goldens = sweep.registered_goldens(REPO)
    trees = {path.parent.name for path in (REPO / "tests" / "fixtures").glob("*/expected")}
    assert set(goldens) == trees
    literals = {path.parent.name for path in (REPO / "tests" / "fixtures").glob("*/expected-literals")}
    assert {name for name, golden in goldens.items() if golden.modes == sweep.MODES} == literals & trees
    assert goldens["client-class-name"].client_class_name == "AcmeClient"
    assert (
        goldens["audience-filter-strict"].audiences == ("public",) and goldens["audience-filter-strict"].audience_strict
    )
    assert goldens["pydantic-extra-fields"].extra_fields == "ignore"


@pytest.mark.parametrize(
    ("golden", "ordinal", "path", "operation"),
    [
        # A nested group, which the live driver's `client.<sub>.<method>` key splits wrongly.
        ("crozier-sdk-extensions", 3, ("catalog", "widgets", "list"), ("GET", "widgets")),
        # Groups no accessor spells: the snippet cannot run, and is still a documented call.
        ("dystore-api", 86, ("⚠️_not_supported_yet", "login"), ("POST", "login")),
        ("bungie.net", 70, ("_", "getglobalalerts"), ("GET", "GlobalAlerts/")),
        # A root-client call on the document's root path.
        ("anchore.io", 1, ("ping",), ("GET", "")),
    ],
)
def test_committed_reference_snippets_of_every_shape_are_calls_that_name_their_operation(
    golden, ordinal, path, operation
):
    # Structural, over committed goldens: sweeping these four end to end costs
    # four large generations and Prism starts, and the full sweep that drives
    # them is closeout's to take.
    tree = REPO / "tests" / "fixtures" / golden / "expected"
    text = (tree / "reference.md").read_text(encoding="utf-8")
    calls = sweep.documented_calls(text)
    assert [call.ordinal for call in calls] == list(range(1, text.count("```python\n") + 1))
    assert all(call.path for call in calls)
    assert calls[ordinal - 1].path == path
    assert sweep.sdk_operation(tree / "src" / "fern", path) == operation
    assert all(sweep.sdk_operation(tree / "src" / "fern", call.path) for call in calls)


def test_an_sdk_template_and_a_sent_path_both_name_the_documents_operation():
    document = {
        "paths": {
            "/pets/{petId}/toys": {"get": {}, "post": {}},
            "/pets/{id}/toys/": {"delete": {}},
            "/held-elsewhere/{id}": {"$ref": "./paths.yaml#/held"},
        }
    }
    assert sweep.document_operation(document, "POST", "pets/{}/toys", None) == "POST /pets/{petId}/toys"
    assert sweep.document_operation(document, "DELETE", "pets/{}/toys", None) == "DELETE /pets/{id}/toys/"
    assert sweep.document_operation(document, "PUT", "held-elsewhere/{}", None) == "PUT /held-elsewhere/{id}"
    assert sweep.document_operation(document, "GET", None, "/pets/7/toys") == "GET /pets/{petId}/toys"
    assert sweep.document_operation(document, "PATCH", "pets/{}/toys", None) is None
    assert sweep.document_operation({"paths": None}, "GET", "pets", None) is None


def test_the_mock_copy_changes_only_security_and_what_prism_cannot_load(tmp_path):
    # Structural, because no small single-file journey document has a path item
    # in a sibling file: the multi-file goldens (raybot, huatuo-node-tree) do, and
    # sweeping one costs a large generation and Prism start.
    root = tmp_path / "openapi.yaml"
    root.write_text(
        "openapi: 3.0.3\n"
        "security:\n  - key: []\n"
        "paths:\n"
        "  /a:\n    $ref: './paths.yaml#/a'\n"
        "  /gone:\n    $ref: './absent.yaml'\n"
        "  /b:\n"
        "    get:\n"
        "      security: []\n"
        "      parameters:\n        - $ref: '#/components/parameters/Missing'\n        - {name: on, in: query}\n"
        "      responses:\n"
        "        '200':\n"
        "          description: ok\n"
        "          content:\n"
        "            application/json:\n"
        "              example: 2024-01-01\n"
        "              examples:\n                lost: {$ref: '#/components/examples/Missing'}\n"
        "              schema: {$ref: '#/components/schemas/Missing'}\n",
        encoding="utf-8",
    )
    (tmp_path / "paths.yaml").write_text(
        "a:\n  post:\n    security:\n      - key: []\n    responses: {}\n", encoding="utf-8"
    )
    untouched = tmp_path / "kept.yaml"
    untouched.write_text("openapi: 3.0.3\npaths: {}\n", encoding="utf-8")

    _, none = sweep.prepare_mock_document(untouched, "stripped")
    assert none == [] and untouched.read_text(encoding="utf-8") == "openapi: 3.0.3\npaths: {}\n"

    document, changes = sweep.prepare_mock_document(root, "stripped")
    assert changes == [
        "removed the root security requirement",
        "removed the security requirement of 1 operation(s)",
        "removed operation security in paths.yaml (1 path item(s))",
        "dropped paths//gone -> ./absent.yaml",
        "dropped paths//b/get/parameters/0 -> #/components/parameters/Missing",
        "dropped paths//b/get/responses/200/content/application/json/examples/lost -> #/components/examples/Missing",
        "emptied paths//b/get/responses/200/content/application/json/schema -> #/components/schemas/Missing",
    ]
    served = json.loads(root.read_text(encoding="utf-8"))
    assert served == document and "security" not in served
    assert list(served["paths"]) == ["/a", "/b"]
    operation = served["paths"]["/b"]["get"]
    # A YAML 1.1 reader would turn `on` into `true` and the example into a date.
    assert operation["parameters"] == [{"name": "on", "in": "query"}]
    media = operation["responses"]["200"]["content"]["application/json"]
    assert media == {"example": "2024-01-01", "examples": {}, "schema": {}}
    assert json.loads((tmp_path / "paths.yaml").read_text(encoding="utf-8")) == {"a": {"post": {"responses": {}}}}


def test_only_request_violations_and_request_problems_reject():
    header = json.dumps(
        [
            {"location": ["response", "body"], "code": "required", "message": "response is the mock's own"},
            {"location": ["request", "query", "color"], "code": "enum", "message": "bad colour"},
        ]
    )
    colour = {"location": "request", "pointer": "/query/color", "message": "bad colour"}
    assert sweep.header_violations(header) == [colour]
    problem = json.dumps(
        {
            "type": "https://stoplight.io/prism/errors#UNPROCESSABLE_ENTITY",
            "validation": [{"location": ["query", "color"], "message": "bad colour"}],
        }
    )
    assert sweep.problem_violations(problem) == [colour]

    # Prism's form past its header size: a prefix, and the list cut mid-entry.
    cut = "Too many violations! " + header[:-1] + ',{"location":["request","bo'
    assert sweep.header_violations(cut) == [colour]
    with pytest.raises(ValueError, match="no readable entry"):
        sweep.header_violations('Too many violations! [{"location":["requ')

    def exchange(**fields):
        return {"method": "GET", "path": "/x", "status": 200, "sl_violations": None, "problem": None, **fields}

    def observed(*exchanges, raised=None, side=None):
        return sweep.classify({"exchanges": list(exchanges), "raised": raised, "side": side}, "")

    assert observed(exchange(sl_violations=header, problem=problem)) == ("rejected", "both", [colour], None)
    response_only = json.dumps([{"location": ["response", "body"], "message": "m"}])
    assert (
        observed(exchange(status=500, sl_violations=response_only), raised="ApiError: 500", side="sdk")[0] == "accepted"
    )
    no_response = json.dumps({"type": "https://stoplight.io/prism/errors#NOT_FOUND", "title": "no response defined"})
    assert observed(exchange(status=404, problem=no_response), raised="NotFoundError: 404", side="sdk")[0] == "accepted"
    no_path = json.dumps(
        {
            "type": "https://stoplight.io/prism/errors#NO_PATH_MATCHED_ERROR",
            "title": "Route not resolved, no path matched",
        }
    )
    assert observed(exchange(status=404, problem=no_path)) == (
        "rejected",
        "problem+json",
        [{"location": "request", "pointer": "", "message": "Route not resolved, no path matched"}],
        None,
    )
    unreadable = observed(exchange(status=422, sl_violations='Too many violations! [{"loc'))
    assert unreadable[0] == "harness-error" and "no readable entry" in unreadable[3]
    assert observed(raised="TypeError: missing argument", side="sdk") == (
        "sdk-error",
        "none",
        [],
        "TypeError: missing argument",
    )
    assert observed(raised="ConnectError: refused", side="harness") == (
        "harness-error",
        "none",
        [],
        "ConnectError: refused",
    )
    assert observed() == ("harness-error", "none", [], "the documented call sent no request to the mock")
    assert sweep.classify(None, "the driver exited 1: boom") == (
        "harness-error",
        "none",
        [],
        "the driver exited 1: boom",
    )
