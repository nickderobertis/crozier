#!/usr/bin/env python3
"""Report the `unchanged-comparison-reruns` budget (tools/surface-census/budgets.yaml).

Reads the telemetry `reach_store_test.py`'s registration-change cases record
(`surface-census:test-census` writes `.telemetry/reach-carry.json`) and measures
nothing itself. The figure is the previously measured comparisons, summed over
the scenarios of `SCENARIOS`, that a refresh selected although the scenario
neither added, modified nor removed them. It is written, with the
per-scenario breakdown as its detail, to the file `ONEBUDGETSPEC_RESULT` names:
onebudgetspec's reporter contract.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
from pathlib import Path
from typing import Any, NoReturn

# Three edits of the golden registration list, and one of the `sdk_env_full_schema!` list.
SCENARIOS = ("append", "modify", "remove", "sdk-env-entry")
# The workload the budget states: the saved population the November 2026 refresh carried.
SAVED = {"tests": 319, "fixtures": 54}
RECORDER = "surface-census:test-census"


def refuse(message: str) -> NoReturn:
    raise SystemExit(f"reach-carry-budget: {message}; run `just nx run {RECORDER}` to record it")


def _names(scenario: dict[str, Any], field: str, where: str) -> list[str]:
    value = scenario.get(field)
    if not isinstance(value, list) or not all(isinstance(name, str) and name for name in value):
        refuse(f"{where} has no `{field}` list of comparison names")
    return value


def measure(telemetry: Any, where: str) -> tuple[int, dict[str, Any]]:
    """The unchanged comparisons re-measured over every scenario, and the detail per scenario."""
    if not isinstance(telemetry, dict) or telemetry.get("schema") != 1:
        refuse(f"{where} is not schema-1 reach-carry telemetry")
    scenarios = telemetry.get("scenarios")
    if not isinstance(scenarios, dict) or sorted(scenarios) != sorted(SCENARIOS):
        recorded = sorted(scenarios) if isinstance(scenarios, dict) else []
        refuse(f"{where} records the scenarios {recorded}, not all of {list(SCENARIOS)} (incomplete telemetry)")
    total, detail = 0, {}
    for name in SCENARIOS:
        scenario = scenarios[name]
        at = f"{where}'s `{name}` scenario"
        if not isinstance(scenario, dict) or scenario.get("saved") != SAVED:
            refuse(
                f"{at} was not recorded over the saved base of {SAVED['tests']} tests and {SAVED['fixtures']} fixtures"
            )
        selected = _names(scenario, "selected", at)
        changed = {n for field in ("added", "modified", "removed") for n in _names(scenario, field, at)}
        if not changed:
            refuse(f"{at} names no added, modified or removed registration")
        unchanged = sorted(set(selected) - changed)
        total += len(unchanged)
        detail[name] = {
            "saved": SAVED,
            "selected": len(selected),
            "unchanged_selected": unchanged,
            **{field: scenario[field] for field in ("added", "modified", "removed")},
        }
    return total, detail


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--telemetry", type=Path, required=True, help="the reach-carry telemetry JSON")
    args = parser.parse_args(argv)
    try:
        telemetry = json.loads(args.telemetry.read_text(encoding="utf-8"))
    except FileNotFoundError:
        refuse(f"{args.telemetry} is missing")
    except (OSError, ValueError) as error:
        refuse(f"{args.telemetry} is unreadable ({error})")
    value, detail = measure(telemetry, str(args.telemetry))
    result = os.environ.get("ONEBUDGETSPEC_RESULT")
    if result:
        Path(result).write_text(json.dumps({"value": value, "detail": json.dumps(detail, sort_keys=True)}), "utf-8")
    print(f"unchanged-comparison-reruns: {value}")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
