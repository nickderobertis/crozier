"""Give every pytest invocation in this repository a temporary root of its own.

pytest's default base is `<tmp>/pytest-of-<user>/`, one pool for every
invocation of that user on the host. Each invocation prunes that pool's older
`pytest-N` and `garbage-*` directories, so two worktrees testing at once delete
each other's leftovers and report whatever they could not remove. Here an
invocation's pool is a fresh directory only it knows, removed when it ends; an
explicit `--basetemp` is the caller's choice and is left alone, which is also
how to keep a failed run's directories.
"""

from __future__ import annotations

import os
import shutil
import tempfile

import pytest

# pytest reads its pool's parent from this variable when the first test asks for
# a temporary directory, so setting it at configure time is early enough.
TEMPROOT_ENV = "PYTEST_DEBUG_TEMPROOT"
OWNED_ROOT = pytest.StashKey[str]()
PREVIOUS_ROOT = pytest.StashKey[str | None]()


def pytest_configure(config: pytest.Config) -> None:
    if config.option.basetemp is not None:
        return
    previous = os.environ.get(TEMPROOT_ENV)
    owned = tempfile.mkdtemp(prefix="crozier-pytest-", dir=previous)
    config.stash[OWNED_ROOT] = owned
    config.stash[PREVIOUS_ROOT] = previous
    os.environ[TEMPROOT_ENV] = owned


def pytest_unconfigure(config: pytest.Config) -> None:
    owned = config.stash.get(OWNED_ROOT, None)
    if owned is None:
        return
    previous = config.stash[PREVIOUS_ROOT]
    if previous is None:
        os.environ.pop(TEMPROOT_ENV, None)
    else:
        os.environ[TEMPROOT_ENV] = previous
    # A test may leave a read-only tree behind; what cannot be removed stays in
    # this invocation's own root, where no other invocation looks.
    shutil.rmtree(owned, ignore_errors=True)
