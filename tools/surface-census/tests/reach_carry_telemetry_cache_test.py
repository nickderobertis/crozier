"""An Nx cache hit on `surface-census:test-census` restores the reach-carry telemetry.

The `unchanged-comparison-reruns` budget (tools/surface-census/budgets.yaml) reads
`.telemetry/reach-carry.json`, which `reach_store_test.py` writes inside
`test-census`. When Nx serves that target from its cache instead of running it, the
budget still needs the file, so it is one of the target's `outputs`. This case runs
after `test-census` has filled the cache (`test-census-cache` depends on it), never
inside it: it deletes the file, runs the real `nx run surface-census:test-census`,
and holds Nx to a cache hit that puts the same bytes back.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
TELEMETRY = REPO / "tools" / "surface-census" / ".telemetry" / "reach-carry.json"
NX = REPO / "node_modules" / ".bin" / "nx"
# Nx's default output closes with this summary; under GitHub Actions it prints
# grouped output without one, and marks the hit in the task's own header instead.
CACHE_HIT_SUMMARY = "Nx read the output from the cache instead of running the command for 1 out of 1 tasks"
CACHE_HIT_HEADER = re.compile(r"nx run surface-census:test-census\s+\[(?:local|remote) cache\]")
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def served_from_cache(output: str) -> bool:
    """Whether Nx reports the one task as a cache hit, in either output style."""
    plain = ANSI.sub("", output)
    return CACHE_HIT_SUMMARY in plain or CACHE_HIT_HEADER.search(plain) is not None


@pytest.mark.skipif(
    sys.platform != "linux", reason="test-linux owes this case; Nx's cache restore is the same on every host"
)
@pytest.mark.skipif(
    os.environ.get("NX_SKIP_NX_CACHE") == "true", reason="the sweep trusts no Nx cache, so no run is a cache hit"
)
def test_a_cached_test_census_run_restores_the_telemetry_byte_for_byte() -> None:
    assert TELEMETRY.is_file(), (
        f"{TELEMETRY.relative_to(REPO)} is missing; run `just nx run surface-census:test-census`"
    )
    assert NX.is_file(), "nx is not installed; run `just bootstrap`"
    recorded = TELEMETRY.read_bytes()
    TELEMETRY.unlink()
    env = dict(os.environ, NX_DAEMON="false", NX_NO_CLOUD="true", NX_TUI="false")
    run = subprocess.run(
        [str(NX), "run", "surface-census:test-census", "--outputStyle=static"],
        cwd=REPO,
        capture_output=True,
        text=True,
        env=env,
        timeout=600,
    )
    output = run.stdout + run.stderr
    restored = TELEMETRY.read_bytes() if TELEMETRY.is_file() else None
    if restored is None:
        # Leave the budget its telemetry even when this case fails.
        TELEMETRY.parent.mkdir(parents=True, exist_ok=True)
        TELEMETRY.write_bytes(recorded)
    assert run.returncode == 0, output[-3000:]
    assert served_from_cache(output), (
        f"Nx ran surface-census:test-census instead of serving it from cache:\n{output[-3000:]}"
    )
    assert restored is not None, "the cache hit did not restore the telemetry the budget reads"
    assert restored == recorded, "the cache hit restored telemetry other than the run recorded"
