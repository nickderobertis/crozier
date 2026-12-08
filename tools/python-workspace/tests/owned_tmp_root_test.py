#!/usr/bin/env python3
"""Every pytest invocation here cleans a temporary root of its own.

The root `conftest.py` gives an invocation a fresh pool for pytest's temporary
directories and removes it when the invocation ends. These drive real pytest
processes over a scratch root carrying that `conftest.py`, with the host's
shared pool stood in by a directory holding another invocation's leftovers.
"""

from __future__ import annotations

import getpass
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
# Absolute: each child starts in the scratch root, where a relative path names nothing.
INTERPRETER = os.path.abspath(sys.executable)
TEMPROOT_ENV = "PYTEST_DEBUG_TEMPROOT"
OWNED_PREFIX = "crozier-pytest-"

# Each probe records its pool and its directory, then stays open until the other
# has recorded too, so both pools exist at once. The second also outlives the
# first, to see its own files survive the first's cleanup.
PROBE = """\
import os
import time
from pathlib import Path


def wait_for(path: Path) -> None:
    for _ in range(2400):
        if path.exists():
            return
        time.sleep(0.05)
    raise AssertionError(f"{path.name} never appeared")


def test_probe(tmp_path: Path) -> None:
    meet = Path(os.environ["PROBE_MEET"])
    me, other = os.environ["PROBE_NAME"], os.environ["PROBE_OTHER"]
    (tmp_path / "work.txt").write_text(me, encoding="utf-8")
    (meet / f"{me}.pool").write_text(os.environ.get("PYTEST_DEBUG_TEMPROOT", ""), encoding="utf-8")
    (meet / f"{me}.directory").write_text(str(tmp_path), encoding="utf-8")
    (meet / f"{me}.ready").write_text("", encoding="utf-8")
    wait_for(meet / f"{other}.ready")
    if me == "second":
        wait_for(meet / "first.ended")
        assert (tmp_path / "work.txt").read_text(encoding="utf-8") == me
"""


def test_this_invocation_keeps_its_temporary_directories_in_a_root_of_its_own(
    request: pytest.FixtureRequest, tmp_path: Path
) -> None:
    if request.config.option.basetemp is not None:
        pytest.skip("an explicit --basetemp is the caller's own root")
    owned = Path(os.environ[TEMPROOT_ENV])
    assert owned.name.startswith(OWNED_PREFIX), owned
    assert tmp_path.resolve().is_relative_to(owned.resolve()), (tmp_path, owned)


class ConcurrentInvocations(unittest.TestCase):
    def setUp(self) -> None:
        self.scratch = Path(tempfile.mkdtemp(prefix="owned-tmp-root-")).resolve()
        self.addCleanup(shutil.rmtree, self.scratch, ignore_errors=True)
        self.root = self.scratch / "repository"
        (self.root / "tests").mkdir(parents=True)
        shutil.copy2(REPO / "conftest.py", self.root / "conftest.py")
        (self.root / "pyproject.toml").write_text(
            '[tool.pytest.ini_options]\naddopts = ["-p", "no:cacheprovider"]\n', encoding="utf-8"
        )
        (self.root / "tests" / "probe_test.py").write_text(PROBE, encoding="utf-8")
        self.meet = self.scratch / "meet"
        self.meet.mkdir()
        # The pool every invocation of this user shares by default, holding what
        # another invocation left: pytest prunes exactly these when it uses the pool.
        self.shared = self.scratch / "tmp"
        pool = self.shared / f"pytest-of-{getpass.getuser()}"
        self.leftovers = [pool / "garbage-foreign" / "keep.txt"] + [
            pool / f"pytest-{number}" / "keep.txt" for number in range(6)
        ]
        for leftover in self.leftovers:
            leftover.parent.mkdir(parents=True)
            leftover.write_text("another invocation's", encoding="utf-8")

    def invocation(self, name: str, other: str, *arguments: str) -> subprocess.Popen[str]:
        env = {
            **os.environ,
            **dict.fromkeys(("TMPDIR", "TMP", "TEMP"), str(self.shared)),
            "PROBE_MEET": str(self.meet),
            "PROBE_NAME": name,
            "PROBE_OTHER": other,
        }
        # The suite running this is itself an invocation with a root of its own.
        env.pop(TEMPROOT_ENV, None)
        return subprocess.Popen(
            [INTERPRETER, "-m", "pytest", "-q", "tests/probe_test.py", *arguments],
            cwd=self.root,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
        )

    def recorded(self, name: str, what: str) -> Path:
        return Path((self.meet / f"{name}.{what}").read_text(encoding="utf-8"))

    def test_two_invocations_at_once_each_clean_only_their_own_root(self) -> None:
        first = self.invocation("first", "second")
        second = self.invocation("second", "first")
        first_output, _ = first.communicate(timeout=300)
        (self.meet / "first.ended").write_text("", encoding="utf-8")
        second_output, _ = second.communicate(timeout=300)
        self.assertEqual((0, 0), (first.returncode, second.returncode), first_output + second_output)
        self.assertNotIn("Warning", first_output + second_output)
        missing = [str(leftover.relative_to(self.shared)) for leftover in self.leftovers if not leftover.exists()]
        self.assertEqual([], missing, "another invocation's leftovers were removed")

        pools = [self.recorded(name, "pool") for name in ("first", "second")]
        self.assertNotEqual(pools[0], pools[1])
        for name, pool, sibling in zip(("first", "second"), pools, reversed(pools), strict=True):
            with self.subTest(invocation=name):
                self.assertEqual(self.shared, pool.parent)
                self.assertTrue(pool.name.startswith(OWNED_PREFIX), pool)
                directory = self.recorded(name, "directory").resolve()
                self.assertTrue(directory.is_relative_to(pool), (directory, pool))
                self.assertFalse(directory.is_relative_to(sibling), (directory, sibling))
                self.assertFalse(pool.exists(), "an invocation removes its own root when it ends")

    def test_an_explicit_basetemp_is_used_as_given_and_kept(self) -> None:
        chosen = self.scratch / "chosen"
        first = self.invocation("first", "first", "--basetemp", str(chosen))
        output, _ = first.communicate(timeout=300)
        self.assertEqual(0, first.returncode, output)
        self.assertTrue(self.recorded("first", "directory").resolve().is_relative_to(chosen))
        self.assertTrue(chosen.is_dir(), "pytest keeps the root its caller named")
        self.assertEqual([], [path.name for path in self.shared.iterdir() if path.name.startswith(OWNED_PREFIX)])


if __name__ == "__main__":
    unittest.main()
