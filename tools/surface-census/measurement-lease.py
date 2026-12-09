#!/usr/bin/env python3
"""Run one command under the host's instrumented-measurement lease.

    measurement-lease.py LABEL COMMAND [ARGUMENT...]

How a shell recipe takes the lease `reach_store.instrumented_lock` gives the
Python tools: the lease is held from before COMMAND starts until it exits, and
LABEL names the holder in the line printed while waiting.

Exit status: COMMAND's own (128 + the signal for one a signal ended); 2 for an
invocation naming no command or one that cannot be started. A lease refused
because an ancestor already holds it exits 1 with the reason.
"""

from __future__ import annotations

import io
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import reach_store


def main(argv: list[str]) -> int:
    if len(argv) < 2 or not argv[0].strip():
        print(
            "measurement-lease: expected a label and a command to run under the lease; "
            "usage: measurement-lease.py LABEL COMMAND [ARGUMENT...]",
            file=sys.stderr,
        )
        return 2
    label, command = argv[0], argv[1:]
    # Refused before the lease is taken, so a mistyped command never waits out another holder.
    if shutil.which(command[0]) is None:
        print(
            f"measurement-lease: {command[0]} is not an executable on PATH or at that path; "
            "pass a command that is, then re-run",
            file=sys.stderr,
        )
        return 2
    with reach_store.instrumented_lock(label):
        try:
            status = subprocess.run(command, check=False).returncode
        except OSError as error:
            print(
                f"measurement-lease: cannot start {command[0]} ({error}); pass a command that is on PATH or its path",
                file=sys.stderr,
            )
            return 2
    return status if status >= 0 else 128 - status


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))
