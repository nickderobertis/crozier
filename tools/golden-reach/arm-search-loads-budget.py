#!/usr/bin/env python3
"""Report the `arm-search-evidence-loads` budget (tools/golden-reach/budgets.yaml).

Reads the telemetry `golden_reach_test.py`'s #459 regression case records
(`golden-reach:test-reach` writes `.telemetry/arm-search-loads.json`) and
measures nothing itself. The figure is the most times any one source's evidence
file was read from disk in one read-only `outstanding` report over several keys,
written with the per-source, per-file breakdown as its detail to the file
`ONEBUDGETSPEC_RESULT` names: onebudgetspec's reporter contract.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any, NoReturn

# The evidence a report reads per source: its records, probes, screen states and unreadable list.
FILES = ("records.tsv", "probe.jsonl", "screens.jsonl", "census-refused.tsv")
# The workload the budget states: one report over this many keys of one source.
KEYS = 5
RECORDER = "golden-reach:test-reach"


def refuse(message: str) -> NoReturn:
    raise SystemExit(f"arm-search-loads-budget: {message}; run `just nx run {RECORDER}` to record it")


def measure(telemetry: Any, where: str) -> tuple[int, dict[str, Any]]:
    """The highest load count of any source's evidence file, and the counts per source and file."""
    if not isinstance(telemetry, dict) or telemetry.get("schema") != 1:
        refuse(f"{where} is not schema-1 arm-search load telemetry")
    if telemetry.get("keys") != KEYS:
        refuse(f"{where} was not recorded over one report of {KEYS} keys (it names {telemetry.get('keys')!r})")
    sources = telemetry.get("sources")
    if not isinstance(sources, dict) or not sources:
        refuse(f"{where} names no source's evidence loads (incomplete telemetry)")
    for source, counts in sources.items():
        if not isinstance(counts, dict) or sorted(counts) != sorted(FILES):
            recorded = sorted(counts) if isinstance(counts, dict) else []
            refuse(f"{where} counts {recorded} for {source}, not every one of {list(FILES)} (incomplete telemetry)")
        if not all(type(n) is int and n >= 0 for n in counts.values()):
            refuse(f"{where}'s counts for {source} are not whole numbers")
    value = max(n for counts in sources.values() for n in counts.values())
    return value, {"keys": KEYS, "loads": {source: dict(sorted(c.items())) for source, c in sorted(sources.items())}}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--telemetry", type=Path, required=True, help="the arm-search load telemetry JSON")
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
    print(f"arm-search-evidence-loads: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
