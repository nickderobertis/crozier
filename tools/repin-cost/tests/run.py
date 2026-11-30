"""Run this suite as `python3 -m unittest discover` does, with every case's seconds.

unittest reports per-case durations from Python 3.12 (tools/ci-profile reads them);
an older interpreter runs the same cases and says it printed none.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

if __name__ == "__main__":
    # Arguments pass through to unittest (`-k pattern` selects cases).
    argv = [
        "python3 -m unittest",
        "discover",
        "-s",
        str(Path(__file__).resolve().parent),
        "-p",
        "*_test.py",
        *sys.argv[1:],
    ]
    if sys.version_info >= (3, 12):
        argv += ["--verbose", "--durations", "0"]
    else:
        print(
            f"unittest: per-case durations need Python 3.12 or later; this is {sys.version.split()[0]}", file=sys.stderr
        )
    unittest.main(module=None, argv=argv)
