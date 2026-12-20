#!/usr/bin/env python3
"""Report the `full-reach-rebuild-minutes` budget (tools/surface-census/budgets.yaml).

Reads the committed record of the last full rebuild, which `just census-repin`
writes whenever it re-measures everything (`census-repin.py`'s
`record_full_rebuild`), and measures nothing itself. The figure is that rebuild's
own work in minutes, the wait for the host-wide lock left out. It is written, with
the phases, the job count and the slowest golden tests as its detail, to the file
`ONEBUDGETSPEC_RESULT` names: onebudgetspec's reporter contract.
"""

from __future__ import annotations

import argparse
import io
import json
import math
import os
import re
import sys
from pathlib import Path
from typing import Any, NoReturn

PHASES = ("build", "golden_tests", "fixtures", "derivation", "other")
COUNTS = ("jobs", "cpus", "golden_tests", "fixtures")
# Each figure is rounded to a tenth of a second, so the phases sum to the total within this.
ROUNDING = 0.5


def refuse(message: str) -> NoReturn:
    raise SystemExit(
        f"full-rebuild-budget: {message}; a full `just census-repin` writes the record (restore the committed "
        "one with git if it was edited)"
    )


def _seconds(value: object) -> float | None:
    """A finite duration of zero or more, else None."""
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        return None
    return float(value)


def measure(record: Any, where: str) -> tuple[float, dict[str, Any]]:
    """The rebuild's minutes, and what they were spent on."""
    if not isinstance(record, dict) or record.get("schema") != 1:
        refuse(f"{where} is not a schema-1 full-rebuild record")
    if not isinstance(record.get("commit"), str) or not re.fullmatch(r"[0-9a-f]{40}", record["commit"]):
        refuse(f"{where} names no measured commit")
    for name in COUNTS:
        if type(record.get(name)) is not int or record[name] < 1:
            refuse(f"{where}'s `{name}` is not a whole number above zero")
    total, phases = _seconds(record.get("seconds")), record.get("phases")
    if not total:
        refuse(f"{where}'s `seconds` is not a duration above zero")
    if not isinstance(phases, dict) or set(phases) != set(PHASES):
        refuse(f"{where}'s `phases` are not exactly {list(PHASES)}")
    spent = [_seconds(phases[name]) for name in PHASES]
    if any(seconds is None for seconds in spent):
        refuse(f"{where}'s `phases` are not all durations")
    if abs(sum(seconds or 0.0 for seconds in spent) - total) > ROUNDING:
        refuse(f"{where}'s phases do not add up to its {total} seconds")
    slowest = record.get("slowest_golden_tests")
    if (
        not isinstance(slowest, list)
        or not slowest
        or not all(
            isinstance(row, dict) and isinstance(row.get("test"), str) and _seconds(row.get("seconds")) is not None
            for row in slowest
        )
    ):
        refuse(f"{where}'s `slowest_golden_tests` is not a list of tests with their seconds")
    detail = {name: record.get(name) for name in ("commit", "measured_at", *COUNTS, "lock_wait_seconds_excluded")}
    detail["phases_minutes"] = {
        name: round((seconds or 0.0) / 60, 1) for name, seconds in zip(PHASES, spent, strict=True)
    }
    detail["slowest_golden_tests"] = slowest
    return round(total / 60, 1), detail


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--record", type=Path, required=True, help="the committed full-rebuild timing JSON")
    args = parser.parse_args(argv)
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
    except FileNotFoundError:
        refuse(f"{args.record} is missing")
    except (OSError, ValueError) as error:
        refuse(f"{args.record} is unreadable ({error})")
    value, detail = measure(record, str(args.record))
    result = os.environ.get("ONEBUDGETSPEC_RESULT")
    if result:
        Path(result).write_text(json.dumps({"value": value, "detail": json.dumps(detail, sort_keys=True)}), "utf-8")
    print(f"full-reach-rebuild-minutes: {value}")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
