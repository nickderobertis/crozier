#!/usr/bin/env python3
"""Check a budgets file, letting a host-variable budget go over with a warning.

Runs `onebudgetspec check` once and judges the report it saves. A budget labelled
`host-variable` reads a figure the host's other work moves, so one over its threshold
prints a warning and passes. Any other budget over its threshold fails, and so does a
measurement that errors, whatever its label. The saved report is onebudgetspec's own,
with every over budget still recorded as over.

Exit codes: 0 when nothing fails, onebudgetspec's own code (1 over, 2 bad invocation,
3 a measurement error) when something does, 2 when its report cannot be read.
"""

from __future__ import annotations

import argparse
import io
import json
import math
import shutil
import subprocess
import sys
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import NoReturn

HOST_VARIABLE = "host-variable"
OVER = 1


class Verdict(Enum):
    WITHIN = "within"
    OVER = "over"
    ERROR = "error"


def refuse(message: str) -> NoReturn:
    print(f"check-budgets: {message}", file=sys.stderr)
    raise SystemExit(2)


@dataclass(frozen=True)
class Measured:
    """A budget's figure against its threshold."""

    actual: float
    threshold: float
    unit: str


@dataclass(frozen=True)
class Result:
    """One budget's line of the saved report; `measured` is None when its measurement errored."""

    id: str
    host_variable: bool
    verdict: Verdict
    measured: Measured | None


def _figure(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"`{name}` is not a finite number")
    return float(value)


def _result(raw: object) -> Result:
    if not isinstance(raw, dict):
        raise ValueError("a result is not a mapping")
    name, labels, unit = raw.get("id"), raw.get("labels"), raw.get("unit")
    if not isinstance(name, str) or not isinstance(unit, str) or not isinstance(labels, list):
        raise ValueError("a result needs a string id and unit, and a list of labels")
    verdict = Verdict(raw.get("verdict"))
    measured = None
    if verdict is not Verdict.ERROR:
        measured = Measured(_figure(raw.get("actual"), "actual"), _figure(raw.get("threshold"), "threshold"), unit)
    return Result(name, HOST_VARIABLE in labels, verdict, measured)


def read_results(report: Path) -> list[Result]:
    """The saved report's results, refused unless every field this check reads is well formed."""
    try:
        document = json.loads(report.read_text(encoding="utf-8"))
        results = document.get("results") if isinstance(document, dict) else None
        if not isinstance(results, list) or not results:
            raise ValueError("it holds no list of results")
        return [_result(raw) for raw in results]
    except (OSError, ValueError) as error:
        refuse(f"{report} is not a report this check can read ({error}); check the onebudgetspec package.json pins")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("budgets", type=Path, help="the budgets file to check")
    parser.add_argument("--save-results", type=Path, required=True, help="where onebudgetspec saves its JSON report")
    args = parser.parse_args(argv)
    bunx = shutil.which("bunx")
    if bunx is None:
        refuse("bunx is not on PATH; run `just bootstrap`")
    # A run that saves nothing must not be judged by the report an earlier one left.
    args.save_results.unlink(missing_ok=True)
    run = subprocess.run(
        [bunx, "onebudgetspec", "check", str(args.budgets), "--save-results", str(args.save_results)],
        capture_output=True,
        check=False,
        encoding="utf-8",
        errors="backslashreplace",
    )
    if run.returncode not in (0, OVER):
        sys.stderr.write(run.stdout + run.stderr)
        return run.returncode
    warned, failed = False, False
    for result in read_results(args.save_results):
        if result.verdict is Verdict.OVER and result.host_variable and result.measured:
            warned = True
            print(
                f"warning: host-variable budget {result.id} is over its threshold: "
                f"{result.measured.actual:g} {result.measured.unit}, threshold {result.measured.threshold:g}",
                file=sys.stderr,
            )
        elif result.verdict is not Verdict.WITHIN:
            failed = True
    # onebudgetspec's own failure stands unless a warned budget accounts for it.
    if failed or (run.returncode and not warned):
        sys.stderr.write(run.stdout + run.stderr)
        return run.returncode or OVER
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
