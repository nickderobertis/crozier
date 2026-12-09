#!/usr/bin/env python3
"""The offline corpus journey leaves a cache it found as it found it.

`corpus_offline_test.py` moves the ignored corpus cache aside while it runs the
real recipes with sockets denied; when a recipe fails, the original cache must
come back untouched and nothing the failed recipe wrote may survive. This drives
the real journey over a synthetic root whose recipe fails after writing.

Run: `just test-corpus-offline` (the `corpus-match` project's `test-offline`).
"""

from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# Every child these tests start has its output decoded as UTF-8, so a Python
# child writes UTF-8 too, whatever the platform locale (cp1252 on Windows).
os.environ["PYTHONUTF8"] = "1"

REPO = Path(__file__).resolve().parents[2]

# `sys.executable` can be relative to the directory this process started in (a
# `.venv/bin` PATH entry), and every child here starts somewhere else. Taken at
# import, before anything changes directory; not `resolve()`, which would follow
# a venv's link out of the venv.
INTERPRETER = os.path.abspath(sys.executable)


def run_python_in(directory: Path, arguments: list[str]) -> subprocess.CompletedProcess[str]:
    """Run this interpreter over `arguments` with `directory` as its working directory."""
    return subprocess.run(
        [INTERPRETER, *arguments],
        cwd=directory,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


class OfflineCacheRecovery(unittest.TestCase):
    def test_offline_recipe_failure_restores_the_original_cache(self) -> None:
        spec = importlib.util.spec_from_file_location(
            "offline_cache_recovery", REPO / "tests/corpus_match/corpus_offline_test.py"
        )
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        if getattr(module.OfflineCorpusRecipes, "__unittest_skip__", False):
            self.skipTest(module.OfflineCorpusRecipes.__unittest_skip_why__)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cache = root / ".local/corpus"
            cache.mkdir(parents=True)
            marker = cache / "original.txt"
            marker.write_text("original cached bytes", encoding="utf-8", newline="\n")
            (root / "justfile").write_text(
                "test-corpus-match:\n    mkdir -p .local/corpus/generated\n    false\n\nsurface-census:\n    true\n",
                encoding="utf-8",
                newline="\n",
            )
            # The warm step fetches locked crates: give the root a package with
            # none, so it succeeds offline and the failing recipe is reached. The
            # root carries no census fallback, so there is no parser to warm.
            (root / "Cargo.toml").write_text(
                '[package]\nname = "synthetic"\nversion = "0.0.0"\n', encoding="utf-8", newline="\n"
            )
            (root / "src").mkdir()
            (root / "src/lib.rs").write_text("", encoding="utf-8", newline="\n")
            subprocess.run(["cargo", "generate-lockfile", "--offline"], cwd=root, check=True, capture_output=True)
            # At its real path, so the copy reads the synthetic root as its repository.
            script = root / "tests/corpus_match/corpus_offline_test.py"
            script.parent.mkdir(parents=True)
            shutil.copy2(REPO / "tests/corpus_match/corpus_offline_test.py", script)
            completed = run_python_in(
                root, [str(script), "OfflineCorpusRecipes.test_real_recipes_without_network_or_cache"]
            )
            self.assertEqual(1, completed.returncode, completed.stdout + completed.stderr)
            self.assertIn("mkdir -p .local/corpus/generated", completed.stderr)
            self.assertNotIn("Directory not empty", completed.stderr)
            self.assertEqual("original cached bytes", marker.read_text(encoding="utf-8"))
            self.assertFalse((cache / "generated").exists())


class ChildInterpreter(unittest.TestCase):
    def test_a_child_starts_from_another_directory_under_a_relative_interpreter(self) -> None:
        # Reproduce the relative entry: a parent found through a relative PATH
        # entry from the interpreter's own prefix, whose child starts somewhere else.
        executable = Path(INTERPRETER)
        relative_path = os.pathsep.join([executable.parent.name, os.environ.get("PATH", "")])
        with tempfile.TemporaryDirectory() as directory:
            elsewhere = Path(directory).resolve()
            parent = (
                "import importlib.util, os, sys\n"
                "from pathlib import Path\n"
                f"spec = importlib.util.spec_from_file_location('recovery', {str(Path(__file__).resolve())!r})\n"
                "module = importlib.util.module_from_spec(spec)\n"
                "spec.loader.exec_module(module)\n"
                f"child = module.run_python_in(Path({str(elsewhere)!r}), "
                "['-c', 'import os; print(os.path.realpath(os.getcwd()))'])\n"
                "sys.stderr.write(child.stderr)\n"
                "print(child.stdout.strip())\n"
                "raise SystemExit(child.returncode)\n"
            )
            completed = subprocess.run(
                [executable.name, "-c", parent],
                cwd=executable.parent.parent,
                env={**os.environ, "PATH": relative_path},
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
            self.assertEqual(str(elsewhere), completed.stdout.strip())


if __name__ == "__main__":
    unittest.main()
