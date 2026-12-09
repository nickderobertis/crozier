"""At most one instrumented measurement runs on a host: every entry point takes the one lease.

`ENTRY_POINTS` is the inventory of everything that builds or runs an instrumented
binary, and `INSTRUMENTED_SOURCES` holds it to the tooling's own source, so a new
one cannot be added without being listed. The first case holds the host-wide lock
(`${XDG_CACHE_HOME}/crozier/instrumented-measurement.lock`, with `XDG_CACHE_HOME`
pointed at a scratch directory) and starts every entry point at once over a real
scratch clone of this repository. A `cargo` on PATH records that it was called, so
the case shows each entry point reports it is waiting and starts no instrumented
build until the lock is released, then starts one.

A journey that runs one of those commands is the other kind (`DELEGATING`): it must
hold no lease of its own, because the command under it would wait for it forever.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
import time
from collections.abc import Iterator
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
OVERLAY = ("tools", "justfile", "scripts")

pytestmark = pytest.mark.skipif(sys.platform == "win32", reason="the holder takes the lock with fcntl")


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True).stdout.strip()


def small_inputs(root: Path) -> None:
    """Keep lock coverage independent of the size of crozier's measured sources."""
    # This lock fixture replaces the measured crate with lock_target alone;
    # it carries no Python ports of that synthetic function.
    census = root / "tools/surface-census/openapi-surface-census.py"
    census.write_text(census.read_text(encoding="utf-8") + "\nPORT_PINS = ()\n", encoding="utf-8")
    shutil.rmtree(root / "src")
    (root / "src").mkdir()
    (root / "src/lib.rs").write_text("pub fn lock_target() -> u8 { 1 }\n", encoding="utf-8")
    (root / "src/main.rs").write_text("fn main() {}\n", encoding="utf-8")
    (root / "crates/crozier-e2e/tests/e2e.rs").write_text(
        "struct Corpus { api: &'static str }\n"
        'const LOCK: Corpus = Corpus {\n    api: "lock",\n};\n'
        "fn assert_committed_corpus_matches(_: &Corpus) { assert_eq!(crozier::lock_target(), 1); }\n"
        "#[test]\nfn lock_matches_fern_output() { assert_committed_corpus_matches(&LOCK); }\n",
        encoding="utf-8",
    )
    regions = root / "docs/openapi-surface"
    (regions / "golden-reach-sites.tsv").write_text(
        "key\tselectors\tsites\tnote\ntype\tschema.type\tsrc/lib.rs::lock_target\t\n", encoding="utf-8"
    )
    shutil.rmtree(regions / "handwritten")
    fixture = regions / "handwritten/lock-fixture"
    fixture.mkdir(parents=True)
    document = "openapi: 3.0.3\ninfo: {title: Lock fixture, version: '1'}\npaths: {}\n"
    (fixture / "openapi.yml").write_text(document, encoding="utf-8")
    (fixture / "evidence.toml").write_text(
        'fern_cli_version = "0.0.0"\n'  # certified-pair: stand-in; lock probe never generates an SDK
        'fern_python_sdk_version = "0.0.0"\n'  # certified-pair: stand-in; lock probe never generates an SDK
        f'digest = "{"0" * 64}"\n'
        'audiences = ["public"]\n[[covers]]\nkey = "type"\n'
        'arm = "src/lib.rs::lock_target"\nverdict = "config-gated"\n'
        'search = "docs/openapi-surface/golden-reach-witnesses/searches/type.md#configuration-gate"\n',
        encoding="utf-8",
    )
    golden = root / "tests/fixtures/lock"
    golden.mkdir()
    (golden / "openapi.yml").write_text(document, encoding="utf-8")


@pytest.fixture(scope="module")
def clone(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Path]:
    """This repository's HEAD with the working tree's tooling committed on top, and no remote."""
    root = tmp_path_factory.mktemp("lock") / "repo"
    git(REPO, "clone", "-q", "--shared", str(REPO), str(root))
    for name in OVERLAY:
        source, target = REPO / name, root / name
        if source.is_dir():
            shutil.rmtree(target)
            shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
        else:
            shutil.copy2(source, target)
    small_inputs(root)
    # A bootstrapped clone has the locked `.venv`, which scripts/census-python.sh
    # honours first. Without it the selector falls back to the host's python3
    # (Homebrew's on macOS runners, which has no yaml), and census-repin's
    # dependency preflight then refuses before it reaches the lock.
    if (REPO / ".venv").is_dir():
        (root / ".venv").symlink_to(REPO / ".venv", target_is_directory=True)
    # The six entry points share this fixture. Restate its synthetic ledger
    # before committing so repin's offline preflight leaves it clean for the others.
    subprocess.run(
        [
            sys.executable,
            "-c",
            "import runpy, sys; from pathlib import Path; "
            "sys.path.insert(0, 'tools/surface-census'); "
            "m = runpy.run_path('tools/surface-census/census-repin.py'); "
            "m['reach_document'].rewrite(Path.cwd(), m['REACH'], "
            "m['_load']('census_repin_handwritten', 'handwritten-fixtures.py'))",
        ],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "tooling")
    git(root, "remote", "remove", "origin")
    # A probe refuses a missing or stale build before it asks for the lease. Naming
    # this commit as the measured one, with no binary built, lets it reach the lease
    # and refuse past it; every building entry point rebuilds whatever this says.
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=root, check=True, capture_output=True, text=True
    ).stdout.strip()
    provenance = root / ".local/golden-reach/provenance.json"
    provenance.parent.mkdir(parents=True, exist_ok=True)
    provenance.write_text(json.dumps({"commit": head}), encoding="utf-8")
    yield root


OUTCOME_MEASUREMENT = (
    "tools/surface-reach/tests/handwritten_reach_test.py::CooccurrenceOutcomeTest"
    "::test_each_outcome_proven_cooccurrence_reaches_its_outcome_only_with_both_features"
)
BUILD_HELPER = textwrap.dedent(
    """\
    import importlib.util, sys
    from pathlib import Path

    def load(name, script):
        spec = importlib.util.spec_from_file_location(name, Path("tools/surface-census") / script)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
        return module

    reach = load("lock_golden_reach", "golden-reach.py")
    with load("lock_handwritten", "handwritten-fixtures.py").instrumented_crozier(Path.cwd(), reach) as crozier:
        print(crozier)
    """
)


def pytest_case(case: str) -> list[str]:
    """One case of this project's suites as its own process, its output unbuffered and uncaptured.

    It runs over this checkout, not the scratch clone: those suites read the committed
    tables as they are imported, which the clone replaces. `CARGO_TARGET_DIR` keeps
    what such a case plants out of this checkout's build directory.
    """
    return [sys.executable, "-m", "pytest", "-s", "-q", "-p", "no:cacheprovider", str(REPO / case)]


def _started(command: list[str], clone: Path, scratch: Path) -> tuple[Path, dict[str, str]]:
    """(where the command runs, what its environment adds): the clone, unless it is a `pytest_case`."""
    if command[:3] == [sys.executable, "-m", "pytest"]:
        return REPO, {"CARGO_TARGET_DIR": str(scratch / "target")}
    return clone, {}


ENTRY_POINTS = {
    "census-repin recipe": ["just", "census-repin"],
    "golden-reach recipe": ["just", "golden-reach"],
    "handwritten-reach recipe": ["just", "handwritten-reach"],
    "golden-reach.py measure": [sys.executable, "tools/surface-census/golden-reach.py", "measure"],
    "handwritten-fixtures.py measure": [sys.executable, "tools/surface-census/handwritten-fixtures.py", "measure"],
    "the base-publishing CI job's command": ["just", "golden-reach-base", "{package}"],
    "fixtures-coverage recipe": ["just", "fixtures-coverage", "--out", "{package}"],
    "the instrumented build helper": [sys.executable, "-c", BUILD_HELPER],
    "the raw outcome measurement": pytest_case(OUTCOME_MEASUREMENT),
    "golden-reach-search.py probe": [
        *(sys.executable, "tools/surface-census/golden-reach-search.py", "probe"),
        *("--source", "lock", "--key", "type"),
    ],
}

# These run the crozier an earlier measurement built and build none, so the clone,
# which holds no measurement, has them refuse once they are let past the lock.
RUNS_A_BUILT_BINARY = frozenset({"golden-reach-search.py probe"})

# Journeys that reach an instrumented build only through a command of `ENTRY_POINTS`.
DELEGATING = {
    "the hand-written reach recipe's journey": pytest_case(
        "tools/surface-reach/tests/handwritten_reach_test.py::HandwrittenReachRecipeTest"
        "::test_the_recipe_measures_each_fixture_alone"
    ),
    "the coverage recipe's journey": pytest_case(
        "tools/surface-reach/tests/fixtures_coverage_test.py::RecipeEndToEndTests"
        "::test_a_stale_workspace_binary_is_cleared_before_any_export"
    ),
}

# What marks a file as building or running an instrumented binary itself, and the
# inventory entries that drive each such file. `tools/` is the whole of the
# measurement tooling; the crate's own coverage gate (`crozier:test`) is no
# measurement and profiles into a directory of its own (`target/llvm-cov-gate`).
INSTRUMENTED = re.compile(
    r"LLVM_PROFILE_FILE\s*=|\binstrumented_build\(|\binstrumented_crozier\(|cargo llvm-cov --locked --no-report"
)
INSTRUMENTED_SOURCES = {
    "tools/surface-census/golden-reach.py": (
        "golden-reach recipe",
        "golden-reach.py measure",
        "the base-publishing CI job's command",
        "census-repin recipe",
    ),
    "tools/surface-census/handwritten-fixtures.py": (
        "handwritten-reach recipe",
        "handwritten-fixtures.py measure",
        "the instrumented build helper",
    ),
    "tools/surface-census/fixtures-coverage.sh": ("fixtures-coverage recipe",),
    "tools/surface-census/golden-reach-search.py": ("golden-reach-search.py probe",),
    "tools/surface-reach/tests/handwritten_reach_test.py": ("the raw outcome measurement",),
}


def _stand_in_cargo(shims: Path, marker: Path) -> None:
    """A `cargo` that answers the recipes' preflights and records, then fails, anything that would build."""
    shims.mkdir(parents=True)
    cargo = shims / "cargo"
    cargo.write_text(
        textwrap.dedent(
            f"""\
            #!/bin/sh
            case "$*" in
              *--version*) exit 0 ;;
              "nextest list"*) echo "crozier::bin/crozier a_test"; exit 0 ;;
            esac
            echo "$@" >> {marker}
            echo "cargo stand-in: no build in this test" >&2
            exit 1
            """
        ),
        encoding="utf-8",
    )
    cargo.chmod(0o755)


def _base_env(scratch: Path) -> dict[str, str]:
    """No credential and no session bus: an ambient `GITHUB_REPOSITORY`, as in CI, takes `reach_base` to the real
    `gh auth token`, so it finds an empty login to carry to no API, and a `dbus-launch` that only records a call."""
    guard = scratch / "bus-guard"
    (scratch / "empty-gh-config").mkdir(parents=True)
    guard.mkdir()
    (guard / "dbus-launch").write_text('#!/bin/sh\necho "$@" >> "$0.called"\nexit 1\n', encoding="utf-8")
    (guard / "dbus-launch").chmod(0o755)
    ambient = (
        "GITHUB_TOKEN",
        "GH_TOKEN",
        "GH_HOST",
        "GH_ENTERPRISE_TOKEN",
        "GITHUB_ENTERPRISE_TOKEN",
        "CI",
        "VIRTUAL_ENV",
    )
    return {k: v for k, v in os.environ.items() if k not in ambient} | {
        "DBUS_SESSION_BUS_ADDRESS": "disabled:",
        "GH_CONFIG_DIR": str(scratch / "empty-gh-config"),
        "PATH": f"{guard}{os.pathsep}{os.environ['PATH']}",
    }


@pytest.mark.skipif(not sys.platform.startswith("linux") or shutil.which("gh") is None, reason="no bus can start here")
def test_the_entry_points_environment_gives_gh_no_login_and_no_session_bus(tmp_path: Path) -> None:
    called = tmp_path / "bus-guard/dbus-launch.called"

    def gh_prints_a_token(env: dict[str, str]) -> bool:
        return bool(subprocess.run(["gh", "auth", "token"], env=env, capture_output=True, timeout=30).stdout.strip())

    env = _base_env(tmp_path)
    control = {key: value for key, value in env.items() if key != "DBUS_SESSION_BUS_ADDRESS"}
    login_found = gh_prints_a_token(control)
    assert not login_found, "with the entry points' environment, gh found a login to send to the real API"
    if not called.exists():
        pytest.skip("this gh asks for no session bus even without the variable, so none can leak")
    called.unlink()
    login_found = gh_prints_a_token(env)
    assert not login_found, "with the entry points' environment, gh found a login to send to the real API"
    assert not called.exists(), "with the entry points' environment, gh autolaunched a session bus"


def _wait_line(process: subprocess.Popen[str], deadline: float) -> list[str]:
    """Stderr up to the line saying the process waits for the lock (or to its exit)."""
    assert process.stderr is not None
    seen: list[str] = []
    while time.monotonic() < deadline:
        line = process.stderr.readline()
        if not line and process.poll() is not None:
            break
        seen.append(line)
        if "waiting for the instrumented-measurement lock" in line:
            break
    return seen


def test_every_entry_point_waits_for_the_lock_and_builds_only_once_it_is_released(clone: Path, tmp_path: Path) -> None:
    """All start together against one held lock, so the case costs one entry point's wait, not one each."""
    if sys.platform == "win32":
        pytest.skip("the holder takes the lock with fcntl")

    import fcntl

    xdg = tmp_path / "xdg"
    lock = xdg / "crozier" / "instrumented-measurement.lock"
    lock.parent.mkdir(parents=True)
    base_env = _base_env(tmp_path)
    processes: dict[str, tuple[subprocess.Popen[str], Path]] = {}
    with lock.open("a+") as held:
        fcntl.flock(held.fileno(), fcntl.LOCK_EX)
        for index, (entry, command) in enumerate(ENTRY_POINTS.items()):
            scratch = tmp_path / f"entry-{index}"
            marker = scratch / "cargo-called"
            _stand_in_cargo(scratch / "bin", marker)
            env = base_env | {
                "XDG_CACHE_HOME": str(xdg),
                "CROZIER_GOLDEN_REACH_BASE_CACHE": str(scratch / "bases"),
                "PATH": f"{scratch / 'bin'}{os.pathsep}{base_env['PATH']}",
            }
            argv = [part.replace("{package}", str(scratch / "package")) for part in command]
            cwd, added = _started(command, clone, scratch)
            processes[entry] = (
                subprocess.Popen(
                    argv, cwd=cwd, env=env | added, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True
                ),
                marker,
            )
        deadline = time.monotonic() + 600
        seen = {entry: _wait_line(process, deadline) for entry, (process, _marker) in processes.items()}
        time.sleep(2)
        for entry, (process, marker) in processes.items():
            said = "".join(seen[entry])
            assert "waiting for the instrumented-measurement lock" in said, f"{entry}: {said}"
            assert process.poll() is None, f"{entry} went on without the lock: {said}"
            assert not marker.exists(), f"{entry} started an instrumented build while another measurement held the lock"
        fcntl.flock(held.fileno(), fcntl.LOCK_UN)
    for entry, (process, marker) in processes.items():
        _out, err = process.communicate(timeout=600)
        assert process.returncode != 0, (
            f"{entry}: the cargo stand-in fails the build, so the entry point must report it"
        )
        if entry in RUNS_A_BUILT_BINARY:
            assert not marker.exists(), f"{entry} built, so it belongs with the entry points that do"
            continue
        assert marker.exists(), f"{entry} never started its build once the lock was free:\n{err[-2000:]}"
        assert "llvm-cov" in marker.read_text(encoding="utf-8"), entry
    assert not (tmp_path / "bus-guard/dbus-launch.called").exists(), "an entry point's gh autolaunched a session bus"


def _entry(
    tmp_path: Path, name: str, command: list[str], xdg: Path, clone: Path
) -> tuple[list[str], Path, dict[str, str], Path]:
    """(argv, directory, environment, the stand-in cargo's call record) for one command."""
    scratch = tmp_path / name
    marker = scratch / "cargo-called"
    _stand_in_cargo(scratch / "bin", marker)
    base_env = _base_env(scratch)
    env = base_env | {
        "XDG_CACHE_HOME": str(xdg),
        "CROZIER_GOLDEN_REACH_BASE_CACHE": str(scratch / "bases"),
        "PATH": f"{scratch / 'bin'}{os.pathsep}{base_env['PATH']}",
    }
    cwd, added = _started(command, clone, scratch)
    return [part.replace("{package}", str(scratch / "package")) for part in command], cwd, env | added, marker


def test_the_inventory_names_every_source_that_builds_or_runs_an_instrumented_binary() -> None:
    """Read off the tooling's source, so an instrumented build added anywhere under `tools/` fails here until
    it is listed. Structural because nothing a run could observe tells a file that was never listed."""
    found = {
        path.relative_to(REPO).as_posix()
        for path in (REPO / "tools").rglob("*")
        if path.suffix in {".py", ".sh"} and path != Path(__file__).resolve() and path.is_file()
        if INSTRUMENTED.search(path.read_text(encoding="utf-8"))
    }
    assert found == set(INSTRUMENTED_SOURCES), (
        "list each of these in INSTRUMENTED_SOURCES with the ENTRY_POINTS that drive it (and remove any it no "
        f"longer names): {sorted(found ^ set(INSTRUMENTED_SOURCES))}"
    )
    unlisted = {entry for entries in INSTRUMENTED_SOURCES.values() for entry in entries} - set(ENTRY_POINTS)
    assert not unlisted, f"INSTRUMENTED_SOURCES names entry points ENTRY_POINTS does not start: {sorted(unlisted)}"
    assert set(ENTRY_POINTS) == {entry for entries in INSTRUMENTED_SOURCES.values() for entry in entries}


def test_an_entry_point_started_under_an_outer_lease_is_refused_instead_of_waiting(clone: Path, tmp_path: Path) -> None:
    """The outer hold is the real lease, taken here as a journey would take it around a command."""
    sys.path.insert(0, str(REPO / "tools" / "surface-census"))
    try:
        import reach_store
    finally:
        sys.path.pop(0)
    xdg = tmp_path / "xdg"
    ambient = os.environ.get("XDG_CACHE_HOME")
    os.environ["XDG_CACHE_HOME"] = str(xdg)
    try:
        with reach_store.instrumented_lock("an outer journey"):
            command = ENTRY_POINTS["handwritten-fixtures.py measure"]
            argv, cwd, env, marker = _entry(tmp_path, "refused", command, xdg, clone)
            nested = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=120)
    finally:
        if ambient is None:
            del os.environ["XDG_CACHE_HOME"]
        else:
            os.environ["XDG_CACHE_HOME"] = ambient
    del env[reach_store.LEASE_ENV]
    assert nested.returncode != 0, nested.stderr
    assert f"process {os.getpid()}, which started this one, already holds" in nested.stderr, nested.stderr
    assert "drop the outer hold and re-run" in nested.stderr
    assert not marker.exists(), "the refused entry point still started a build"
    free = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=600)
    assert marker.exists(), f"with no outer lease the same command never reached its build:\n{free.stderr[-2000:]}"


def test_a_journey_that_runs_a_leased_command_holds_no_lease_of_its_own(clone: Path, tmp_path: Path) -> None:
    """With the lock free, each journey's command must reach its build: one that took the lease around the
    command would have it refused (above), and one holding the lock file some other way would never finish."""
    xdg = tmp_path / "xdg"
    for index, (journey, command) in enumerate(DELEGATING.items()):
        argv, cwd, env, marker = _entry(tmp_path, f"journey-{index}", command, xdg, clone)
        run = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=600)
        said = run.stdout + run.stderr
        assert "already holds the instrumented-measurement lock" not in said, f"{journey}:\n{said[-2000:]}"
        assert marker.exists(), f"{journey} never reached its command's build:\n{said[-2000:]}"
        assert "llvm-cov" in marker.read_text(encoding="utf-8"), journey
        assert run.returncode != 0, f"{journey}: the cargo stand-in fails the build, so the journey must fail"
