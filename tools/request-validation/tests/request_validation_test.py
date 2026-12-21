"""The request-validation sweep's journey: `sweep.py` run as a command over one
small document, against a real Prism it serves locally.

The sweep reads its registry, sources and Prism pin from the checkout it sits in,
so the journey lays out a scratch checkout holding one registered golden (the
document beside this file, in both enum modes) and runs a copy of the tool there.
SDKs come from the real `crozier` binary; a wrapper around it records the digest
of every document it is asked to generate from. Prism is started through a
wrapper too, one that keeps a child process (as `npx` does) and marks every
process it starts, so the journey can see that none outlives the sweep.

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
import signal
import stat
import subprocess
import sys
import time
import tomllib
import uuid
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
    "GET /gauges",  # client.gauges.read_gauge(...), a deprecated parameter
]
BODY = {"location": "request", "pointer": "/body"}
REJECTED_EVERYWHERE = {
    "POST /notes": (
        "problem+json",
        [{**BODY, "message": "Request body must have required property 'author'", "severity": "Error"}],
    ),
    "POST /widgets": (
        "sl-violations",
        [{**BODY, "message": "Request body must have required property 'owner'", "severity": "Error"}],
    ),
}
WARNED_EVERYWHERE = {
    "GET /gauges": (
        "sl-violations",
        [
            {
                "location": "request",
                "pointer": "/query/legacy",
                "message": "Query param legacy is deprecated",
                "severity": "Warning",
            }
        ],
    ),
}
VAULT = {
    "original": (
        "problem+json",
        [{"location": "request", "pointer": "", "message": "Invalid security scheme used", "severity": "Error"}],
    ),
    "stripped": (
        "problem+json",
        [{**BODY, "message": "Request body must have required property 'author'", "severity": "Error"}],
    ),
}
# The variable every process the journey's Prism wrapper starts carries, so a
# survivor is found by what it inherited rather than by its name.
MARK = "REQUEST_VALIDATION_JOURNEY_MARK"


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
    return _scratch_checkout(tmp_path_factory.mktemp("checkout"), {GOLDEN: (DOCUMENT, sweep.MODES)})


# What the sweep reads from the checkout it sits in, beside the goldens.
CHECKOUT_FILES = (
    "tools/request-validation/sweep.py",
    "tools/request-validation/_drive.py",
    "tests/live_e2e/_driver.py",
    "tests/live_e2e/conftest.py",
    "tools/corpus/corpus_sources.py",
    "tools/corpus/corpus_remote_ref_pins.py",
    "tests/support/worked_calls_validate.py",
    "tests/support/worked_examples_typecheck.py",
    "docs/departures/evidence/invalid-example-values/validate.py",
)


def _scratch_checkout(root: Path, goldens: dict[str, tuple[Path, tuple[str, ...]]]) -> Path:
    """A checkout at `root` whose registered goldens are `goldens`: each name's
    document, in its modes."""
    for relative in CHECKOUT_FILES:
        (root / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / relative, root / relative)
    for name, (document, modes) in goldens.items():
        fixture = root / "tests" / "fixtures" / name
        for mode in modes:
            (fixture / ("expected" if mode == "python-enums" else "expected-literals")).mkdir(parents=True)
        shutil.copyfile(document, fixture / "openapi.yml")
    (root / "tests" / "fixtures" / "corpus-sources.tsv").write_text("# no registered corpus row\n", encoding="utf-8")
    return root


def _real_prism() -> str:
    """The pinned Prism's command line, as the sweep would choose it."""
    prism = shutil.which("prism")
    if prism:
        return f'"{prism}"'
    return f'"{_require("Node with Prism or npx", shutil.which("npx"))}" -y {sweep.pinned_prism_package(REPO)}'


def _prism_wrapper(directory: Path, mark: str, mock: str) -> dict[str, str]:
    """A `prism` first on PATH that marks itself and everything it starts with
    `MARK=mark`, answers `--version` as the pinned Prism does, and runs `mock`
    (a shell line) for `prism mock …` as a child it waits on: the shape of
    `npx`, which a signal to the wrapper alone leaves serving."""
    directory.mkdir()
    _script(
        directory / "prism",
        "#!/usr/bin/env bash\n"
        f"export {MARK}={mark}\n"
        f'if [ "$1" = "--version" ]; then exec {_real_prism()} --version; fi\n'
        f"{mock} &\n"
        "wait $!\n",
    )
    return {"PATH": f"{directory}{os.pathsep}{os.environ['PATH']}"}


def survivors(mark: str, settle: float = 5.0) -> list[str]:
    """Every live process carrying `MARK=mark`, after up to `settle` seconds
    for a process already signalled to go. A zombie keeps no environment, and
    is already gone."""
    deadline = time.monotonic() + settle
    while True:
        found = []
        for entry in Path("/proc").iterdir():
            if not entry.name.isdigit():
                continue
            try:
                inherited = (entry / "environ").read_bytes().split(b"\0")
                command = (entry / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
            except OSError:
                continue
            if f"{MARK}={mark}".encode() in inherited:
                found.append(f"{entry.name}: {command}")
        if not found or time.monotonic() > deadline:
            return found
        time.sleep(0.2)


@pytest.fixture(scope="module")
def environment(tmp_path_factory: pytest.TempPathFactory) -> dict[str, str]:
    """The sweep's environment: the real crozier behind a wrapper that appends
    the SHA-256 of each `--spec` it is given to `SPEC_DIGESTS`, and the pinned
    Prism behind a wrapper that keeps it as a child, marked `MARK`."""
    crozier = _require("the crozier binary (CROZIER_BIN)", os.environ.get("CROZIER_BIN"))
    _require("ruff", shutil.which("ruff"))
    if not Path("/proc/self/environ").is_file():
        pytest.skip("the journey reads each process's environment from /proc (Linux)")
    mark = uuid.uuid4().hex
    wrapped = _prism_wrapper(tmp_path_factory.mktemp("prism") / "bin", mark, f'{_real_prism()} "$@"')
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
    return {
        **os.environ,
        **wrapped,
        "CROZIER_BIN": str(wrapper),
        "SPEC_DIGESTS": str(tools / "spec-digests"),
        "JOURNEY_MARK": mark,
    }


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
        # The wrapper and the Prism it kept as a child both stopped with the
        # swept golden.
        assert survivors(environment["JOURNEY_MARK"]) == [], f"the {security} sweep left its mock running"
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
            "judged_by",
            "violation_transport",
            "violations",
            "error",
        ]
        assert sweep.check_record(record) == []
        assert record["mode"] in ("python-enums", "literals")
        assert record["mock_security"] in ("original", "stripped")
        assert record["outcome"] in ("accepted", "accepted-with-warnings", "rejected", "sdk-error", "harness-error")
        # A real mock answered every call of this document.
        assert record["judged_by"] == "prism"
        assert record["violation_transport"] in ("none", "sl-violations", "problem+json", "both")
        for violation in record["violations"]:
            assert list(violation) == ["location", "pointer", "message", "severity"]
            assert violation["location"] == "request" and isinstance(violation["severity"], str)
            assert violation["severity"], "the severity is the mock's, as it reported it"


def test_the_record_check_refuses_what_the_contract_does_not_admit():
    good = dict(
        zip(
            sweep.CALL_FIELDS,
            ("g", "literals", "GET /x", 1, "original", "accepted", "prism", "none", [], None),
            strict=True,
        )
    )
    assert sweep.check_record(good) == []
    warning = {"location": "request", "pointer": "/query/a", "message": "deprecated", "severity": "Warning"}
    error = {**warning, "message": "must be integer", "severity": "Error"}
    warned = {**good, "outcome": "accepted-with-warnings", "violation_transport": "sl-violations"}
    assert sweep.check_record({**warned, "violations": [warning]}) == []
    rejected = {**warned, "outcome": "rejected"}
    assert sweep.check_record({**rejected, "violations": [warning, error]}) == []
    for field, value in (
        ("mode", "enums"),
        ("call", 0),
        ("mock_security", "relaxed"),
        ("outcome", "skipped"),
        ("violation_transport", "header"),
        ("violations", [{"location": "response", "pointer": "", "message": "m", "severity": "Error"}]),
        ("violations", [{"location": "request", "pointer": "", "message": "no severity"}]),
        ("error", "accepted calls carry none"),
        ("judged_by", "ajv"),
        ("judged_by", "none"),
        ("violation_transport", "offline"),
    ):
        assert sweep.check_record({**good, field: value}), field
    offline = {**rejected, "judged_by": "offline-full-schema", "violation_transport": "offline", "violations": [error]}
    assert sweep.check_record(offline) == []
    failed = {**good, "outcome": "harness-error", "judged_by": "none", "error": "why"}
    assert sweep.check_record(failed) == []
    assert sweep.check_record({**failed, "judged_by": "prism"}), "an error outcome names no judge"
    # A warning alone is no rejection, and a rejection names a rejecting severity.
    assert sweep.check_record({**rejected, "violations": [warning]})
    assert sweep.check_record({**warned, "violations": [warning, error]})
    assert sweep.check_record({**warned, "violations": []})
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


@pytest.mark.parametrize("security", sweep.MOCK_SECURITY)
def test_a_warning_alone_is_accepted_with_warnings_and_no_rejection(sweeps, security):
    by_operation = {(record["mode"], record["operation"]): record for record in records_of(sweeps[security][0])}
    for mode in sweep.MODES:
        for operation, (transport, violations) in WARNED_EVERYWHERE.items():
            record = by_operation[mode, operation]
            assert (record["outcome"], record["violation_transport"], record["violations"], record["error"]) == (
                "accepted-with-warnings",
                transport,
                violations,
                None,
            )
    assert not any(row["pointer"].startswith("GET /gauges") for row in table(sweeps[security][0] / "rejections.tsv"))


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
        assert list(row) == list(sweep.SUMMARY_COLUMNS) and list(row)[-1] == "accepted_with_warnings"
        assert row["mock_security"] == security
        assert int(row["calls"]) == len(selected) == sum(count.values())
        assert int(row["accepted"]) == count["accepted"]
        assert (
            int(row["accepted_with_warnings"])
            == count["accepted-with-warnings"]
            == (1 if row["golden"] != "total" else 2)
        )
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
    assert next(iter(run)) == "contract_version" and run["contract_version"] == sweep.CONTRACT_VERSION == 3
    assert f"@stoplight/prism-cli@{run['prism_version']}" == run["prism_package"] == sweep.pinned_prism_package(REPO)
    assert run["invocation"] == {"goldens": "all", "modes": "registered", "mock_security": "stripped"}
    assert run["documents"][0]["document"] == f"tests/fixtures/{GOLDEN}/openapi.yml"
    assert run["documents"][0]["modes"] == ["python-enums", "literals"]
    # One mock served both modes, and it never failed.
    assert (run["documents"][0]["mock_starts"], run["documents"][0]["mock_failure"]) == (1, None)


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


# What the offline validator finds in each journey call when no mock serves it:
# a body lacking a property it requires and never declares is refused (POST
# /vault's too, whose security the validator does not read); the rest are
# valid. Stated here, so a fallback that accepts every request disagrees.
OFFLINE_VERDICTS = {
    "GET /status": ("accepted", []),
    "POST /notes": ("rejected", ['body {"text": "text"}: value: \'author\' is a required property']),
    "POST /files": ("accepted", []),
    "GET /widgets": ("accepted", []),
    "POST /widgets": ("rejected", ['body {"name": "name"}: value: \'owner\' is a required property']),
    "POST /vault": ("rejected", ['body {"text": "text"}: value: \'author\' is a required property']),
    "GET /gauges": ("accepted", []),
}


def test_a_mock_that_cannot_serve_has_every_call_judged_offline_from_its_recorded_request(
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
    assert result.returncode == 0, result.stderr
    records = records_of(output)
    for mode in sweep.MODES:
        assert [record["operation"] for record in records if record["mode"] == mode] == DOCUMENTED_CALLS
    for record in records:
        assert sweep.check_record(record) == []
        outcome, messages = OFFLINE_VERDICTS[record["operation"]]
        assert (record["outcome"], record["judged_by"], record["error"]) == (outcome, "offline-full-schema", None)
        assert [violation["message"] for violation in record["violations"]] == messages
        assert all(violation["pointer"] == "/body" for violation in record["violations"])
        assert record["violation_transport"] == ("offline" if messages else "none")
    (document,) = json.loads((output / "run.json").read_text(encoding="utf-8"))["documents"]
    assert document["mock_failure"] == "Prism exited 7 before listening: prism stand-in: cannot serve"
    assert document["mock_starts"] == 1, "a mock that could not serve is not started again"
    total = table(output / "summary.tsv")[-1]
    assert (total["calls"], total["accepted"], total["rejected"], total["harness_errors"]) == ("14", "8", "6", "0")
    assert [row["pointer"] for row in table(output / "rejections.tsv")] == [
        "POST /notes /body",
        "POST /widgets /body",
        "POST /vault /body",
    ]


# A Prism that never serves: one that exits at once, and one that never listens,
# each leaving behind the child it started.
NEVER_SERVES = {
    "exits": ("sleep 600 & exit 7", ("--mock-start-seconds", "60"), "Prism exited 7 before listening"),
    "never-listens": ("sleep 600", ("--mock-start-seconds", "3"), "Prism did not listen within 3 s"),
}


@pytest.mark.parametrize("failure", NEVER_SERVES)
def test_a_mock_that_fails_to_start_leaves_no_process_it_started(checkout, environment, tmp_path, failure):
    mock, bound, says = NEVER_SERVES[failure]
    mark = uuid.uuid4().hex
    output = tmp_path / "records"
    result = run_sweep(
        checkout,
        {**environment, **_prism_wrapper(tmp_path / "bin", mark, mock)},
        output,
        "--goldens",
        GOLDEN,
        "--modes",
        "registered",
        "--mock-security",
        "original",
        *bound,
    )
    assert result.returncode == 0, result.stderr
    (document,) = json.loads((output / "run.json").read_text(encoding="utf-8"))["documents"]
    assert document["mock_failure"].split(":")[0] == says
    assert {record["judged_by"] for record in records_of(output)} == {"offline-full-schema"}
    assert survivors(mark) == [], "a mock that failed to start left a process running"


@pytest.mark.parametrize("signum", [signal.SIGTERM, signal.SIGINT])
def test_a_cancelled_sweep_stops_every_process_it_started(checkout, environment, tmp_path, signum):
    mark = uuid.uuid4().hex
    started = tmp_path / "started"
    output = tmp_path / "records"
    sweeping = subprocess.Popen(
        [
            sys.executable,
            str(checkout / "tools/request-validation/sweep.py"),
            *CONTRACT,
            "--mock-security",
            "original",
            "--output",
            str(output),
        ],
        env={**environment, **_prism_wrapper(tmp_path / "bin", mark, f"touch {started}; sleep 600")},
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        deadline = time.monotonic() + 300
        while not started.exists() and sweeping.poll() is None and time.monotonic() < deadline:
            time.sleep(0.2)
        assert started.exists(), "the sweep never started its mock"
        assert survivors(mark, settle=0), "the mock is running before the sweep is cancelled"
        sweeping.send_signal(signum)
        _, stderr = sweeping.communicate(timeout=120)
    finally:
        if sweeping.poll() is None:
            sweeping.kill()
            sweeping.wait()
    assert sweeping.returncode == 128 + signum, stderr
    assert "every process it started has stopped" in stderr
    assert not output.exists() or not any(output.iterdir()), "a cancelled sweep writes no record"
    assert survivors(mark) == [], "a cancelled sweep left its mock running"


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


def test_the_offline_judge_runs_under_the_validators_own_pins():
    # The sweep's offline fallback reuses the e2e lane's validator, so it must
    # judge under the jsonschema and regress that lane installs from the
    # validator's requirements: a bump on one side alone would let the two
    # lanes' verdicts on one request diverge silently.
    requirements = (REPO / "tests" / "support" / "worked_calls_validate.requirements.txt").read_text(encoding="utf-8")
    pinned = {line.strip() for line in requirements.splitlines() if line.strip() and not line.startswith("#")}
    assert {requirement.partition("==")[0] for requirement in pinned} == {"jsonschema", "regress"}
    with open(TOOL / "pyproject.toml", "rb") as stream:
        declared = tomllib.load(stream)["project"]["dependencies"]
    assert pinned == {dependency for dependency in declared if dependency.startswith(("jsonschema", "regress"))}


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


def test_only_request_violations_of_a_rejecting_severity_and_request_problems_reject():
    header = json.dumps(
        [
            {
                "location": ["response", "body"],
                "severity": "Error",
                "code": "required",
                "message": "response is the mock's own",
            },
            {"location": ["request", "query", "color"], "severity": "Error", "code": "enum", "message": "bad colour"},
        ]
    )
    colour = {"location": "request", "pointer": "/query/color", "message": "bad colour", "severity": "Error"}
    assert sweep.header_violations(header) == [colour]
    problem = json.dumps(
        {
            "type": "https://stoplight.io/prism/errors#UNPROCESSABLE_ENTITY",
            "validation": [{"location": ["query", "color"], "severity": "Error", "message": "bad colour"}],
        }
    )
    assert sweep.problem_violations(problem) == [colour]
    deprecated = {"location": "request", "pointer": "/query/old", "message": "deprecated", "severity": "Warning"}
    warning = json.dumps([{"location": ["request", "query", "old"], "severity": "Warning", "message": "deprecated"}])
    assert sweep.header_violations(warning) == [deprecated]

    # Prism's form past its header size: a prefix, and the list cut mid-entry.
    cut = "Too many violations! " + header[:-1] + ',{"location":["request","bo'
    assert sweep.header_violations(cut) == [colour]
    with pytest.raises(ValueError, match="no readable entry"):
        sweep.header_violations('Too many violations! [{"location":["requ')

    def exchange(**fields):
        return {
            "method": "GET",
            "path": "/x",
            "answered": True,
            "status": 200,
            "sl_violations": None,
            "problem": None,
            **fields,
        }

    def observed(*exchanges, raised=None, side=None):
        return sweep.classify({"exchanges": list(exchanges), "raised": raised, "side": side}, "")

    assert observed(exchange(sl_violations=header, problem=problem)) == ("rejected", "prism", "both", [colour], None)
    # A warning beside a normal answer is reported, and is no rejection; beside
    # an error it is reported with the rejection it does not cause.
    assert observed(exchange(sl_violations=warning)) == (
        "accepted-with-warnings",
        "prism",
        "sl-violations",
        [deprecated],
        None,
    )
    both = json.dumps([*json.loads(warning), *json.loads(header)])
    assert observed(exchange(status=422, sl_violations=both)) == (
        "rejected",
        "prism",
        "sl-violations",
        [deprecated, colour],
        None,
    )
    assert observed(exchange(sl_violations=warning), exchange(status=422, sl_violations=header))[0] == "rejected"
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
        "prism",
        "problem+json",
        [{"location": "request", "pointer": "", "message": "Route not resolved, no path matched", "severity": "Error"}],
        None,
    )
    unreadable = observed(exchange(status=422, sl_violations='Too many violations! [{"loc'))
    assert unreadable[0] == "harness-error" and "no readable entry" in unreadable[4]
    # What the SDK raised once the mock had answered (a stream the mock answered
    # as JSON) does not undo the mock's verdict.
    assert observed(exchange(), raised="SSEError: expected text/event-stream", side="harness")[:2] == (
        "accepted",
        "prism",
    )
    assert observed(raised="TypeError: missing argument", side="sdk") == (
        "sdk-error",
        "none",
        "none",
        [],
        "TypeError: missing argument",
    )
    assert observed(raised="TypeError: cannot synthesize", side="harness") == (
        "harness-error",
        "none",
        "none",
        [],
        "no request was sent, so nothing can judge it: TypeError: cannot synthesize",
    )
    # A request the mock did not answer, with no offline validator to judge it.
    assert observed(exchange(answered=False, failure="RemoteProtocolError: gone"), side="harness")[::4] == (
        "harness-error",
        "Prism gave no verdict (RemoteProtocolError: gone) and no offline validator ran",
    )
    assert observed() == ("harness-error", "none", "none", [], "the documented call sent no request to the mock")
    assert sweep.classify(None, "the driver exited 1: boom") == (
        "harness-error",
        "none",
        "none",
        [],
        "the driver exited 1: boom",
    )


def test_an_observation_is_read_only_in_the_shape_the_driver_writes():
    exchange = {
        "method": "GET",
        "path": "/x",
        "url": "http://127.0.0.1:4010/x",
        "headers": [["accept", "application/json"]],
        "body": "",
        "answered": True,
        "status": 200,
        "sl_violations": None,
        "problem": None,
        "failure": None,
        "refused": False,
    }
    line = {"call": 3, "exchanges": [exchange], "raised": None, "side": None, "signature": ["self", "id"]}
    assert sweep.read_observation(json.dumps(line)) == (
        3,
        {"exchanges": [exchange], "raised": None, "side": None, "signature": ["self", "id"]},
    )
    refused = {
        "a line a killed driver cut short": json.dumps(line)[:40],
        "a list": "[]",
        "a flag for an ordinal": json.dumps({**line, "call": True}),
        "a header that is no pair": json.dumps({**line, "exchanges": [{**exchange, "headers": [["accept"]]}]}),
        "a status that is text": json.dumps({**line, "exchanges": [{**exchange, "status": "200"}]}),
        "a side the driver never writes": json.dumps({**line, "side": "mock"}),
    }
    for case, text in refused.items():
        with pytest.raises(ValueError):
            sweep.read_observation(text)
            pytest.fail(f"read {case}")


OFFLINE_DOCUMENT = """\
openapi: 3.0.3
info: {title: Offline judge, version: 1.0.0}
servers: [{url: https://offline.invalid}]
paths:
  /runs:
    get:
      operationId: listRuns
      parameters:
        - name: mode
          in: query
          schema: {type: string, enum: [go], minLength: 3}
        - name: page
          in: query
          schema: {type: integer}
      responses: {"200": {description: ok}}
  /archived:
    get:
      operationId: listArchived
      parameters:
        - $ref: "./missing.yml#/components/parameters/Cursor"
      responses: {"200": {description: ok}}
"""


def unanswered(url: str) -> dict[str, object]:
    """A GET the driver recorded and the mock did not answer."""
    return {
        "method": "GET",
        "path": httpx_path(url),
        "url": url,
        "headers": [],
        "body": "",
        "answered": False,
        "failure": "RemoteProtocolError: gone",
    }


def httpx_path(url: str) -> str:
    return "/" + url.split("://", 1)[1].split("/", 1)[1].split("?", 1)[0]


def test_the_offline_judge_rejects_what_no_value_satisfies_and_cannot_judge_what_it_cannot_read(tmp_path):
    spec = tmp_path / "offline.openapi.yml"
    spec.write_text(OFFLINE_DOCUMENT, encoding="utf-8")

    def judged(url: str, document: Path = spec) -> tuple:
        judge = sweep.OfflineJudge(REPO, document, [])
        return sweep.classify({"exchanges": [unanswered(url)], "signature": None}, "", judge)

    # A request the schema accepts is accepted: the judge does not reject everything.
    assert judged("https://offline.invalid/runs?page=2") == ("accepted", "offline-full-schema", "none", [], None)
    # A value no value satisfies (the enum's one member is shorter than its
    # `minLength`) is still a rejection, an `Error` the record says is unsatisfiable.
    outcome, judged_by, transport, violations, error = judged("https://offline.invalid/runs?mode=go")
    assert (outcome, judged_by, transport, error) == ("rejected", "offline-full-schema", "offline", None)
    (violation,) = violations
    assert (violation["pointer"], violation["severity"]) == ("/query/mode", "Error")
    assert violation["message"].startswith("unsatisfiable: query parameter 'mode'='go': ")
    assert "no value satisfies its schema" in violation["message"]
    # A plain rejection, beside it, is an `Error` too.
    assert judged("https://offline.invalid/runs?page=x")[:3] == ("rejected", "offline-full-schema", "offline")

    # A parameter held in a document that cannot be fetched: no verdict, and the record says why.
    outcome, judged_by, transport, violations, error = judged("https://offline.invalid/archived?cursor=c")
    assert (outcome, judged_by, transport, violations) == ("harness-error", "none", "none", [])
    assert error is not None and error.startswith(
        "Prism gave no verdict (RemoteProtocolError: gone), and the offline validator cannot judge the request: "
        "validation-unavailable: "
    )
    assert "a parameter could not be fetched" in error

    # A document the validator cannot read at all.
    swagger = tmp_path / "swagger.yml"
    swagger.write_text("swagger: '2.0'\ninfo: {title: t, version: '1'}\npaths: {}\n", encoding="utf-8")
    outcome, judged_by, transport, violations, error = judged("https://offline.invalid/runs?page=2", swagger)
    assert (outcome, judged_by, transport, violations) == ("harness-error", "none", "none", [])
    assert (
        error is not None and "the offline validator cannot judge the request: it cannot read the document: " in error
    )
    assert "is not 3.0 or 3.1" in error


# The classes of call the sweep once could not point at the mock, or whose
# request the mock could not judge: one golden each, swept together once
# against the real pinned Prism. Each is in python-enums only but the enum
# placeholder, whose argument is an enum there and a `Literal` in literals.
DATA = Path(__file__).parent / "data"
CLASSES = {
    "rv-environment": (DATA / "environment.openapi.yml", ("python-enums",)),
    "rv-redirect": (DATA / "redirect.openapi.yml", ("python-enums",)),
    "rv-scheme-less": (DATA / "scheme-less.openapi.yml", ("python-enums",)),
    "rv-enum-placeholder": (DATA / "enum-placeholder.openapi.yml", sweep.MODES),
    "rv-mock-dies": (DATA / "mock-dies.openapi.yml", ("python-enums",)),
    "rv-unsendable": (DATA / "unsendable.openapi.yml", ("python-enums",)),
}


@pytest.fixture(scope="module")
def classes(environment: dict[str, str], tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, int]:
    """One stripped sweep over the class goldens: its output and exit status."""
    root = _scratch_checkout(tmp_path_factory.mktemp("classes-checkout"), CLASSES)
    output = tmp_path_factory.mktemp("classes") / "records"
    result = run_sweep(root, environment, output, *CONTRACT, "--mock-security", "stripped")
    assert result.returncode in (0, 3), result.stderr
    # Every mock the sweep started, the ones it restarted included, has stopped.
    assert survivors(environment["JOURNEY_MARK"]) == [], "the class sweep left a mock running"
    return output, result.returncode


def verdicts(output: Path, golden: str) -> dict[tuple[str, str], tuple[str, str, list[str], str | None]]:
    """`(mode, operation)` -> `(outcome, judged_by, violation messages, error)`."""
    return {
        (record["mode"], record["operation"]): (
            record["outcome"],
            record["judged_by"],
            [violation["message"] for violation in record["violations"]],
            record["error"],
        )
        for record in records_of(output)
        if record["golden"] == golden
    }


def documents(output: Path) -> dict[str, dict]:
    run = json.loads((output / "run.json").read_text(encoding="utf-8"))
    return {document["golden"]: document for document in run["documents"]}


def test_a_client_that_takes_no_base_url_reaches_the_mock_through_its_environment(classes):
    # Not pointed at the mock, each call would go unsent and be judged offline.
    assert verdicts(classes[0], "rv-environment") == {
        ("python-enums", "GET /items"): ("accepted", "prism", [], None),
        ("python-enums", "POST /uploads"): ("accepted", "prism", [], None),
    }


def test_a_redirect_the_mock_answers_is_its_verdict_and_is_not_followed(classes):
    # Followed, each call would leave for the `Location` host and fail there.
    found = verdicts(classes[0], "rv-redirect")
    assert found[("python-enums", "GET /authorize")] == ("accepted", "prism", [], None)
    assert found[("python-enums", "POST /sessions")] == (
        "rejected",
        "prism",
        ["Request body must have required property 'secret'"],
        None,
    )


def test_a_scheme_less_base_url_is_replaced_and_no_argument_named_like_it_is(classes):
    assert verdicts(classes[0], "rv-scheme-less") == {
        ("python-enums", "POST /computations"): ("accepted", "prism", [], None),
    }


def test_a_placeholders_enum_argument_is_filled_with_its_first_member_in_each_mode(classes):
    assert verdicts(classes[0], "rv-enum-placeholder") == {
        (mode, operation): ("accepted", "prism", [], None)
        for mode in sweep.MODES
        for operation in ("GET /status", "PUT /firmware/{kind}")
    }


def test_a_mock_that_dies_is_restarted_and_the_requests_it_left_unjudged_are_judged_offline(classes):
    found = verdicts(classes[0], "rv-mock-dies")
    # Prism died on each of these; the offline validator judges the request the
    # driver recorded: a valid one accepted (with the warning that one of its
    # patterns could not be evaluated), an invalid one rejected.
    outcome, judged_by, messages, error = found.pop(("python-enums", "GET /jobs/{jobId}"))
    assert (outcome, judged_by, error) == ("accepted-with-warnings", "offline-full-schema", None)
    (warning,) = [
        violation
        for record in records_of(classes[0])
        if record["golden"] == "rv-mock-dies" and record["operation"] == "GET /jobs/{jobId}"
        for violation in record["violations"]
    ]
    assert (warning["pointer"], warning["severity"], warning["message"]) == ("/query/flag", "Warning", messages[0])
    assert warning["message"].startswith("unsupported-pattern: query parameter 'flag'='Blue': ")
    assert found == {
        ("python-enums", "POST /jobs/{jobId}/notes"): (
            "rejected",
            "offline-full-schema",
            ['body {"text": "text"}: value: \'author\' is a required property'],
            None,
        ),
        # The call after them met the mock the sweep restarted.
        ("python-enums", "GET /status"): ("accepted", "prism", [], None),
    }
    # Started once, and again after each of the two that died.
    assert documents(classes[0])["rv-mock-dies"]["mock_starts"] == 3
    rejected = [row for row in table(classes[0] / "rejections.tsv") if row["golden"] == "rv-mock-dies"]
    assert [(row["pointer"], row["calls"]) for row in rejected] == [("POST /jobs/{jobId}/notes /body", "1")]


def test_a_call_that_sends_no_request_is_a_harness_error_that_says_nothing_could_judge_it(classes):
    output, status = classes
    found = verdicts(output, "rv-unsendable")
    assert found[("python-enums", "GET /status")] == ("accepted", "prism", [], None)
    outcome, judged_by, violations, error = found[("python-enums", "PUT /reports/{reportId}")]
    assert (outcome, judged_by, violations) == ("harness-error", "none", [])
    assert error is not None and error.startswith("no request was sent, so nothing can judge it: TypeError: ")
    assert "cannot synthesize an argument for upload_report.window" in error
    # It is the class sweep's only harness-error, which its exit status reports.
    assert status == 3
    assert [record["golden"] for record in records_of(output) if record["outcome"] == "harness-error"] == [
        "rv-unsendable"
    ]
