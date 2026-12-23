"""`surface-census:budgets` lets only a host-variable budget go over its threshold.

Each case runs the target's real check (`check-budgets.py`) and the real onebudgetspec
over a scratch copy of the committed budgets file and its reporters, with the records
those reporters read written here.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
HERE = REPO / "tools" / "surface-census"
REBUILD, RERUNS = "full-reach-rebuild-minutes", "unchanged-comparison-reruns"
LABEL = "    labels: [host-variable]\n"


@pytest.fixture
def project(tmp_path: Path) -> Path:
    for name in ("budgets.yaml", "full-rebuild-budget.py", "reach-carry-budget.py"):
        shutil.copy(HERE / name, tmp_path / name)
    return tmp_path


def _record(project: Path, minutes: float, reruns: int = 0) -> None:
    """Both budgets' records: a rebuild of `minutes`, and `reruns` unchanged comparisons selected."""
    phases = {"build": 0.0, "golden_tests": minutes * 60, "fixtures": 0.0, "derivation": 0.0, "other": 0.0}
    rebuild = {
        "schema": 1,
        "commit": "a" * 40,
        "jobs": 4,
        "cpus": 20,
        "golden_tests": 436,
        "fixtures": 43,
        "seconds": minutes * 60,
        "phases": phases,
        "slowest_golden_tests": [{"test": "alpha_matches_fern_output", "seconds": 600.0}],
    }
    (project / "full-rebuild-timing.json").write_text(json.dumps(rebuild), "utf-8")
    scenario = {"saved": {"tests": 319, "fixtures": 54}, "added": ["new"], "modified": [], "removed": []}
    scenarios = {name: {**scenario, "selected": ["new"]} for name in ("append", "modify", "remove", "sdk-env-entry")}
    scenarios["append"]["selected"] = ["new", *(f"unchanged-{n}" for n in range(reruns))]
    (project / ".telemetry").mkdir(exist_ok=True)
    (project / ".telemetry/reach-carry.json").write_text(json.dumps({"schema": 1, "scenarios": scenarios}), "utf-8")


def _check(project: Path) -> tuple[subprocess.CompletedProcess[str], dict[str, str]]:
    """The check's run, and the verdict its saved report gives each budget."""
    report = project / "reports" / "surface-census.json"
    run = subprocess.run(
        [sys.executable, str(HERE / "check-budgets.py"), str(project / "budgets.yaml"), "--save-results", str(report)],
        capture_output=True,
        check=False,
        cwd=REPO,
        encoding="utf-8",
        timeout=120,
    )
    saved = json.loads(report.read_text("utf-8"))["results"] if report.is_file() else []
    return run, {result["id"]: result["verdict"] for result in saved}


def test_budgets_within_their_thresholds_pass_without_output(project: Path) -> None:
    _record(project, minutes=50)
    run, verdicts = _check(project)
    assert (run.returncode, run.stdout, run.stderr) == (0, "", "")
    assert verdicts == {RERUNS: "within", REBUILD: "within"}


def test_a_host_variable_budget_over_its_threshold_warns_and_passes(project: Path) -> None:
    _record(project, minutes=101.1)
    run, verdicts = _check(project)
    assert run.returncode == 0, run.stderr
    assert run.stderr == (
        f"warning: host-variable budget {REBUILD} is over its threshold: 101.1 minutes, threshold 90\n"
    )
    assert verdicts[REBUILD] == "over", "the saved report still records the breach"


def test_the_same_budget_without_the_label_fails(project: Path) -> None:
    budgets = project / "budgets.yaml"
    text = budgets.read_text("utf-8")
    assert text.count(LABEL) == 1
    budgets.write_text(text.replace(LABEL, ""), "utf-8")
    _record(project, minutes=101.1)
    run, _ = _check(project)
    assert run.returncode == 1
    assert "warning:" not in run.stderr and f"over   {REBUILD}: 101 minutes" in run.stderr, run.stderr


def test_an_unlabelled_budget_over_beside_a_host_variable_one_fails(project: Path) -> None:
    _record(project, minutes=101.1, reruns=3)
    run, verdicts = _check(project)
    assert run.returncode == 1
    assert f"warning: host-variable budget {REBUILD}" in run.stderr
    assert f"over   {RERUNS}: 3 comparisons" in run.stderr, run.stderr
    assert verdicts == {RERUNS: "over", REBUILD: "over"}


def test_a_host_variable_budget_whose_measurement_errors_fails(project: Path) -> None:
    _record(project, minutes=101.1)
    (project / "full-rebuild-timing.json").unlink()
    run, verdicts = _check(project)
    assert run.returncode == 3
    assert "full-rebuild-timing.json is missing" in run.stderr, run.stderr
    assert verdicts == {RERUNS: "within", REBUILD: "error"}


def test_a_budgets_file_that_is_missing_is_not_judged_by_an_earlier_report(project: Path) -> None:
    _record(project, minutes=50)
    assert _check(project)[0].returncode == 0
    (project / "budgets.yaml").unlink()
    run, verdicts = _check(project)
    assert run.returncode == 2 and "no such file" in run.stderr, run.stderr
    assert verdicts == {}
