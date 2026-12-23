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
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, NoReturn

HOST_VARIABLE = "host-variable"
OVER = 1


def refuse(message: str) -> NoReturn:
    print(f"check-budgets: {message}", file=sys.stderr)
    raise SystemExit(2)


def read_results(report: Path) -> list[dict[str, Any]]:
    """The saved report's results, each with the fields this check reads."""
    try:
        results = json.loads(report.read_text(encoding="utf-8"))["results"]
        for result in results:
            if not isinstance(result["id"], str) or not isinstance(result["labels"], list):
                raise TypeError(f"malformed result {result!r}")
            if result["verdict"] not in ("within", "over", "error"):
                raise ValueError(f"unknown verdict {result['verdict']!r}")
            if result["verdict"] != "error":
                float(result["actual"]), float(result["threshold"]), str(result["unit"])
    except (OSError, ValueError, KeyError, TypeError) as error:
        refuse(f"{report} is not a onebudgetspec report ({error}); check the version package.json pins")
    if not results:
        refuse(f"{report} holds no budget")
    return results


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
    results = read_results(args.save_results)
    tolerated = [r for r in results if r["verdict"] == "over" and HOST_VARIABLE in r["labels"]]
    for result in tolerated:
        print(
            f"warning: host-variable budget {result['id']} is over its threshold: "
            f"{result['actual']:g} {result['unit']}, threshold {result['threshold']:g}",
            file=sys.stderr,
        )
    if any(r["verdict"] != "within" and r not in tolerated for r in results):
        sys.stderr.write(run.stdout + run.stderr)
        return run.returncode or OVER
    if run.returncode and not tolerated:
        refuse(f"onebudgetspec exited {run.returncode}, but {args.save_results} names no budget over its threshold")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
