#!/usr/bin/env python3
"""The measured screening stage, driven through its real CLI and the legacy index that reads it.

`tools/witness-search/witness_screen.py screen` runs as a subprocess over a temporary
evidence root, reading the candidate's bytes and licence from a loopback
server standing in for raw.githubusercontent.com (the acquirer's exact-commit
raw route, `CROZIER_RAW_GITHUB_URL`) and running a stub `fern` on PATH, since
the pinned CLI resolves its version over the network and generates in Docker.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import threading
import unittest
import unittest.mock
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, ClassVar

# Every child these tests start has its output decoded as UTF-8, so a Python
# child writes UTF-8 too, whatever the platform locale (cp1252 on Windows).
os.environ["PYTHONUTF8"] = "1"

REPO = Path(__file__).resolve().parents[3]
SCRIPT = REPO / "tools" / "witness-search" / "witness_screen.py"
COMMIT = "c" * 40
DOCUMENT = b"openapi: 3.0.3\ninfo: {title: shop, version: '1'}\npaths: {}\n"
PROPRIETARY = b"openapi: 3.0.3\ninfo: {title: shop, version: '1', license: {name: Shop EULA}}\npaths: {}\n"
DECLARED = b"openapi: 3.0.3\ninfo: {title: shop, version: '1', license: {name: Apache 2.0}}\npaths: {}\n"
# A JSON document whose generator wrote one key twice: JSON keeps the last
# value, while YAML refuses a repeated key, so only a JSON read finds its grant.
JSON_REPEATED_KEY = (
    b'{"openapi": "3.0.3", "x-generator": "a", "x-generator": "b",\n'
    b' "info": {"title": "shop", "version": "1", "license": {"name": "Apache-2.0"}}, "paths": {}}\n'
)
SECRET = "ghp_offlinesecretvalue0123456789"
FERN = """\
    import os, pathlib, sys, time
    mode = os.environ["FERN_STUB"]
    print("token in use: " + os.environ.get("GITHUB_TOKEN", ""))
    print("\\x1b[31mcoloured\\x1b[0m in " + os.getcwd() + " under " + os.path.expanduser("~"))
    if mode == "hang" or (mode == "generate-hang" and sys.argv[1] == "generate"):
        time.sleep(30)
    if mode == "refuse":
        print("Found 1 error in 0.42 seconds.")
        print("issue: the `x-fern-enum` extension is missing; add it")
        sys.exit(1)
    if sys.argv[1] == "generate":
        if mode == "generate-fail":
            print("error: the generator container exited 3")
            sys.exit(2)
        if mode == "generate-unparsed":
            print("Failed to parse the API definition; generated nothing")
            sys.exit(0)
        if mode == "generate-empty":
            sys.exit(0)
        package = pathlib.Path(sys.argv[sys.argv.index("--output") + 1]) / "fern-python-sdk"
        package.mkdir(parents=True)
        if mode == "certified":
            # Real Fern records the pair and its generator config in the tree,
            # and writes the packaged SDK: its source package under src/.
            (package / ".fern").mkdir()
            (package / ".fern" / "metadata.json").write_text(os.environ["FERN_STUB_METADATA"], encoding="utf-8")
            source = package / "src" / "sdk"
            source.mkdir(parents=True)
            (source / "client.py").write_text("class Client: ...\\n", encoding="utf-8", newline="\\n")
            (source / "core.py").write_text("# a comment Fern writes\\nCORE = 1\\n", encoding="utf-8")
        else:
            (package / "client.py").write_text("class Client: ...\\n", encoding="utf-8", newline="\\n")
    """


_CACHE: list[tuple[tempfile.TemporaryDirectory[str], str | None]] = []


def setUpModule() -> None:
    """Every Fern run these suites start, through a stand-in `fern`, holds the
    Fern generation lock under `XDG_CACHE_HOME`: this suite's own scratch, never
    the host's, so no case waits on a real Fern run on the same host."""
    cache = tempfile.TemporaryDirectory(prefix="fern-lock-cache-")
    _CACHE.append((cache, os.environ.get("XDG_CACHE_HOME")))
    os.environ["XDG_CACHE_HOME"] = cache.name


def tearDownModule() -> None:
    cache, previous = _CACHE.pop()
    if previous is None:
        os.environ.pop("XDG_CACHE_HOME", None)
    else:
        os.environ["XDG_CACHE_HOME"] = previous
    cache.cleanup()


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


SCREEN = load("witness_screen_under_test", SCRIPT)
INDEX = load(
    "witness_search_github_index_under_test", REPO / "tools" / "witness-search" / "witness-search-github-index.py"
)


class _RawServer(ThreadingHTTPServer):
    requests: list[str]


class _Raw(BaseHTTPRequestHandler):
    """raw.githubusercontent.com's exact-commit route, serving each candidate repository's file below."""

    server: _RawServer

    def log_message(self, format: str, *args: Any) -> None:
        pass

    def do_GET(self) -> None:
        self.server.requests.append(self.path)
        files = {
            f"/acme/shop/{COMMIT}/openapi.yaml": DOCUMENT,
            f"/acme/shop/{COMMIT}/LICENSE": b"MIT License\n\nCopyright (c) acme\n",
            f"/acme/eula/{COMMIT}/openapi.yaml": PROPRIETARY,
            f"/acme/eula/{COMMIT}/LICENSE": b"MIT License\n",
            # Declares an admissible grant itself, so its repository's licence file is never read.
            f"/acme/declared/{COMMIT}/openapi.yaml": DECLARED,
            f"/acme/declared/{COMMIT}/LICENSE": b"All rights reserved.\n",
            f"/acme/garbled/{COMMIT}/openapi.yaml": b"openapi: [3.0.3\ninfo: {title\n",
            # Declares a grant, but not as a License Object; the MIT file must not stand in for it.
            f"/acme/malformed/{COMMIT}/openapi.yaml": b"openapi: 3.0.3\ninfo: {title: shop, version: '1', license: MIT}\npaths: {}\n",
            f"/acme/malformed/{COMMIT}/LICENSE": b"MIT License\n",
            f"/acme/custom/{COMMIT}/openapi.yaml": DOCUMENT,
            f"/acme/custom/{COMMIT}/LICENSE": b"The Acme Community Licence\n\nUse it as Acme says.\n",
            f"/acme/bare/{COMMIT}/openapi.yaml": DOCUMENT,
            # Only the last spelling the stage tries is there.
            f"/acme/copying/{COMMIT}/openapi.yaml": DOCUMENT,
            f"/acme/copying/{COMMIT}/COPYING": b"Apache License\nVersion 2.0, January 2004\n",
            # Its own info.license decides, so its proprietary licence file must never be read.
            f"/acme/json/{COMMIT}/openapi.json": JSON_REPEATED_KEY,
            f"/acme/json/{COMMIT}/LICENSE": b"All rights reserved.\n",
            # The same JSON behind a UTF-8 BOM: it still opens as JSON, so only the JSON read admits it.
            f"/acme/bom/{COMMIT}/openapi.json": b"\xef\xbb\xbf" + JSON_REPEATED_KEY,
            # Opens as JSON but is neither JSON nor a YAML flow mapping: unreadable, never the file's MIT.
            f"/acme/torn/{COMMIT}/openapi.json": b'{"openapi": "3.0.3", "info": {"license": \n',
            f"/acme/torn/{COMMIT}/LICENSE": b"MIT License\n",
        }
        body = files.get(self.path)
        self.send_response(200 if body is not None else 404)
        body = body if body is not None else b"404: Not Found"
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


@unittest.skipIf(
    os.name == "nt", "a bare `fern` resolves only as fern.exe on Windows, which a script cannot stand in for"
)
class LegacyScreenCliTests(unittest.TestCase):
    def setUp(self) -> None:
        scratch = tempfile.TemporaryDirectory(prefix="witness-screen-")
        self.addCleanup(scratch.cleanup)
        self.scratch = Path(scratch.name)
        self.root = self.scratch / "surface"
        self.evidence = self.root / "witness-search-sourcegraph"
        self.evidence.mkdir(parents=True)
        (self.root / "witness-search-keys.tsv").write_text(
            "key\tselector\tregion\tcensus_status\nsample-shape\tschema:x\tschemas.md\tsupported\n", encoding="utf-8"
        )
        server = _RawServer(("127.0.0.1", 0), _Raw)
        server.requests = []
        self.server = server
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        fake_bin = self.scratch / "bin"
        fake_bin.mkdir()
        (fake_bin / "fern").write_text(f"#!{sys.executable}\n" + textwrap.dedent(FERN), encoding="utf-8", newline="\n")
        os.chmod(fake_bin / "fern", 0o755)
        self.env = {
            **os.environ,
            "PATH": f"{fake_bin}{os.pathsep}{os.environ['PATH']}",
            "FERN_STUB": "pass",
            "GITHUB_TOKEN": SECRET,
            "CROZIER_RAW_GITHUB_URL": f"http://127.0.0.1:{server.server_port}",
        }

    def screen(self, *args: str, repository: str = "acme/shop", **env: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "screen",
                "--source",
                "sourcegraph",
                "--key",
                "sample-shape",
                "--repository",
                repository,
                "--commit",
                COMMIT,
                "--path",
                "openapi.yaml",
                "--evidence-root",
                str(self.root),
                "--timeout",
                "60",
                *args,
            ],
            env={**self.env, **env},
            capture_output=True,
            text=True,
            cwd=REPO,
            timeout=300,
            encoding="utf-8",
        )

    # Any: each row is a parsed screens.jsonl record, whose values are whatever
    # JSON the screen wrote (strings, lists, nested objects); tests read them by key.
    def rows(self) -> list[dict[str, Any]]:
        path = self.evidence / "screens.jsonl"
        if not path.is_file():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

    def test_excluded_repositories_fail_before_fetching_or_filing(self) -> None:
        for repository in sorted(INDEX.EXCLUDED_REPOSITORIES):
            with self.subTest(repository=repository):
                rejected = self.screen(repository=repository)
                self.assertNotEqual(0, rejected.returncode)
                self.assertIn("excluded by the repository rule", rejected.stderr)
                self.assertIn("specification publisher's repository", rejected.stderr)
                self.assertEqual([], self.server.requests)
                self.assertEqual([], list(self.evidence.iterdir()))
        recovered = self.screen("--disposition", "witness-found")
        self.assertEqual(0, recovered.returncode, recovered.stderr)
        self.assertTrue(self.server.requests)
        self.assertEqual(1, len(self.rows()))

    def test_measure_refuses_opaque_history_before_its_real_fetch_boundary(self) -> None:
        load("rate_limit_guard", REPO / "tools/witness-search/rate_limit_guard.py")
        github = load("witness_screen_acquirer_for_test", REPO / "tools/witness-search/witness-search-github.py")
        acquirer = github.Acquirer(
            self.evidence, cache=self.scratch / "cache", raw_github_url=self.env["CROZIER_RAW_GITHUB_URL"]
        )
        token = INDEX.make_opaque_identity("d" * 32, 1)
        logs = self.evidence / "measurement-logs"
        with self.assertRaisesRegex(SystemExit, "opaque history cannot be measured again"):
            SCREEN.measure(
                repository="example/copied-input",
                commit=token,
                path=token,
                expected_sha256=token,
                fetch=lambda url, subject: acquirer.raw_github_get(url, "sample-shape", subject),
                raw_base=acquirer.raw_github_url,
                logs=logs,
                base=self.evidence,
            )
        self.assertEqual([], self.server.requests)
        self.assertFalse(logs.exists())
        self.assertEqual([], self.rows())

    def test_opaque_history_is_skipped_and_unknown_versions_fail_without_writes(self) -> None:
        def token(number: int) -> str:
            return INDEX.make_opaque_identity("b" * 32, number)

        arguments = ["--path", token(1), "--commit", token(2), "--sha256", token(3)]
        skipped = self.screen(*arguments, repository="example/copied-input")
        self.assertEqual(0, skipped.returncode, skipped.stderr)
        self.assertIn("screened by repository rule", skipped.stdout)
        self.assertEqual(1, len(skipped.stdout.splitlines()))
        self.assertEqual([], self.server.requests)
        self.assertEqual([], list(self.evidence.iterdir()))
        invalid = [arg.replace(":v2:", ":v3:") for arg in arguments]
        rejected = self.screen(*invalid, repository="example/copied-input")
        self.assertNotEqual(0, rejected.returncode)
        self.assertIn("unsupported opaque identity version v3", rejected.stderr)
        self.assertIn("restore valid v2 evidence", rejected.stderr)
        self.assertEqual([], self.server.requests)
        self.assertEqual([], list(self.evidence.iterdir()))
        recovered = self.screen(*arguments, repository="example/copied-input")
        self.assertEqual(0, recovered.returncode, recovered.stderr)
        self.assertEqual([], self.server.requests)
        self.assertEqual([], list(self.evidence.iterdir()))

    def test_a_passing_generation_keeps_its_untouched_tree_reusable(self) -> None:
        """Issue #813: the tree Fern wrote for a screen is published to the host's
        certified-tree store, with the screen's row beside it, before the screen's
        scratch is removed; a tree that does not record its pair is left out."""
        cli, name, version, config = SCREEN.corpus_fern_pins()
        metadata = {"cliVersion": cli, "generatorName": name, "generatorVersion": version, "generatorConfig": config}
        cache = self.scratch / "cache"
        store = cache / "crozier" / "certified-trees" / f"fern-{cli}_python-{version}"

        anonymous = self.screen("--disposition", "witness-found", XDG_CACHE_HOME=str(cache))
        self.assertEqual(0, anonymous.returncode, anonymous.stderr)
        self.assertFalse(store.exists(), "a tree recording no pair is no key's tree")

        done = self.screen(
            "--disposition",
            "witness-found",
            XDG_CACHE_HOME=str(cache),
            FERN_STUB="certified",
            FERN_STUB_METADATA=json.dumps(metadata),
        )
        self.assertEqual(0, done.returncode, done.stderr)
        digest = self.rows()[-1]["measured"]["document"]["sha256"]
        entry = store / digest / "python_enums"
        self.assertEqual(
            (entry / "tree" / "src" / "sdk" / "core.py").read_text(encoding="utf-8"),
            "# a comment Fern writes\nCORE = 1\n",
        )
        self.assertEqual(json.loads((entry / "tree" / ".fern" / "metadata.json").read_text(encoding="utf-8")), metadata)
        self.assertEqual((entry / "document.sha256").read_text(encoding="utf-8"), digest + "\n")
        self.assertEqual((entry / "exit-code").read_text(encoding="utf-8"), "0\n")
        screen = json.loads((entry / "screen.json").read_text(encoding="utf-8"))
        self.assertEqual((screen["sha256"], screen["check_exit"], screen["generate_exit"]), (digest, "0", "0"))
        self.assertNotIn(SECRET, (entry / "fern.log").read_text(encoding="utf-8"))

    def test_an_unwritable_store_leaves_the_screen_filed_and_names_the_fix(self) -> None:
        """A store write failure costs only the reuse: the screen is still measured and filed."""
        if os.name == "nt" or os.geteuid() == 0:
            self.skipTest("a read-only directory is enforced only for a non-root POSIX user")
        cli, name, version, config = SCREEN.corpus_fern_pins()
        metadata = {"cliVersion": cli, "generatorName": name, "generatorVersion": version, "generatorConfig": config}
        cache = self.scratch / "cache"
        store = cache / "crozier" / "certified-trees"
        store.mkdir(parents=True)
        store.chmod(0o500)
        try:
            done = self.screen(
                "--disposition",
                "witness-found",
                XDG_CACHE_HOME=str(cache),
                FERN_STUB="certified",
                FERN_STUB_METADATA=json.dumps(metadata),
            )
        finally:
            store.chmod(0o700)
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("witness-screen: could not keep Fern's tree in", done.stderr)
        self.assertIn("free space or fix its permissions", done.stderr)
        self.assertEqual("passed", self.rows()[-1]["fern"])
        self.assertEqual([], list(store.iterdir()))
        recovered = self.screen(
            "--disposition",
            "witness-found",
            XDG_CACHE_HOME=str(cache),
            FERN_STUB="certified",
            FERN_STUB_METADATA=json.dumps(metadata),
        )
        self.assertEqual(0, recovered.returncode, recovered.stderr)
        digest = self.rows()[-1]["measured"]["document"]["sha256"]
        self.assertTrue((store / f"fern-{cli}_python-{version}" / digest / "python_enums" / "tree").is_dir())

    def rescreen(self, *args: str) -> subprocess.CompletedProcess[str]:
        """`screen --ledger`, as a re-screen of a filed candidate runs it."""
        return subprocess.run(
            [sys.executable, str(SCRIPT), "screen", *args, "--evidence-root", str(self.root), "--timeout", "60"],
            env=self.env,
            capture_output=True,
            text=True,
            cwd=REPO,
            timeout=300,
            encoding="utf-8",
        )

    def test_a_filed_candidate_is_rescreened_in_its_own_ledger_and_key_scope(self) -> None:
        """Issue #866: a candidate filed in a search's nested ledger under that search's
        own key is re-screened by its identity there: the key is checked against the
        search's `census.tsv`, not the general set, and the row lands in that ledger."""
        search = self.root / "witness-search-fixture-only"
        (search / "acme-shop-screen").mkdir(parents=True)
        (search / "census.tsv").write_text(
            "key\tsource\tdocument\tsites\toutcome\nscoped-shape\tsourcegraph\tacme/shop:openapi.yaml\t1\tscreened\n",
            encoding="utf-8",
        )
        ledger = search / "acme-shop-screen" / "screens.jsonl"
        filed = {
            "source": "sourcegraph",
            "repository": "acme/shop",
            "commit": COMMIT,
            "path": "openapi.yaml",
            "keys": ["scoped-shape"],
            "disposition": "not-owed",
            "screened_at": "2026-10-30T16:26:45+00:00",
        }
        ledger.write_text(json.dumps(filed, sort_keys=True) + "\n", encoding="utf-8")
        identity = ("--repository", "acme/shop", "--commit", COMMIT, "--path", "openapi.yaml")

        # The general screen knows no scoped key, which is the refusal a re-screen met.
        general = self.screen("--disposition", "witness-found")
        self.assertEqual(0, general.returncode, general.stderr)
        scoped = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "screen",
                "--source",
                "sourcegraph",
                "--key",
                "scoped-shape",
                *identity,
                "--evidence-root",
                str(self.root),
                "--timeout",
                "60",
            ],
            env=self.env,
            capture_output=True,
            text=True,
            cwd=REPO,
            timeout=300,
            encoding="utf-8",
        )
        self.assertEqual(1, scoped.returncode)
        self.assertIn("'scoped-shape' is no witness-search key", scoped.stderr)

        done = self.rescreen(
            "--ledger",
            "witness-search-fixture-only/acme-shop-screen/screens.jsonl",
            *identity,
            "--disposition",
            "witness-found",
        )
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("witness-screen: sourcegraph: acme/shop:openapi.yaml — licence passed", done.stdout)
        first, again = (json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines())
        self.assertEqual(filed, first, "the filed row was rewritten")
        self.assertEqual(
            ("sourcegraph", ["scoped-shape"], "passed", "witness-found"),
            (again["source"], again["keys"], again["fern"], again["disposition"]),
        )
        self.assertEqual([], SCREEN.measured_failures(again["measured"], ledger.parent))
        self.assertTrue((ledger.parent / again["measured"]["fern"]["log"]).is_file())
        self.assertEqual(1, len(self.rows()), "the general ledger took the re-screen")

        # Only a candidate the ledger holds is re-screened, and only under its scope's keys.
        stranger = self.rescreen(
            "--ledger", str(ledger), "--repository", "acme/other", "--commit", COMMIT, "--path", "openapi.yaml"
        )
        self.assertEqual(1, stranger.returncode)
        self.assertIn("holds no candidate acme/other@", stranger.stderr)
        outside = self.rescreen("--ledger", str(ledger), *identity, "--key", "sample-shape")
        self.assertEqual(1, outside.returncode)
        self.assertIn(f"'sample-shape' is no witness-search key in {(search / 'census.tsv').resolve()}", outside.stderr)
        self.assertEqual(2, len(ledger.read_text(encoding="utf-8").splitlines()))

    def test_a_rescreen_refuses_a_ledger_or_scope_it_cannot_read_and_takes_an_explicit_key(self) -> None:
        """Issue #866's boundaries: `--ledger` names a readable `screens.jsonl` under the
        evidence root whose rows are objects, the scope's catalog has a key on every
        row, a filed candidate's keys may be replaced with `--key`, and `--source`
        still needs a key. Each refusal writes nothing."""
        search = self.root / "witness-search-fixture-only"
        (search / "acme-shop-screen").mkdir(parents=True)
        catalog = search / "census.tsv"
        good = "key\tsource\nscoped-shape\tsourcegraph\nother-shape\tsourcegraph\n"
        catalog.write_text(good, encoding="utf-8")
        ledger = search / "acme-shop-screen" / "screens.jsonl"
        filed = {
            "source": "sourcegraph",
            "repository": "acme/shop",
            "commit": COMMIT,
            "path": "openapi.yaml",
            "keys": ["scoped-shape"],
            "disposition": "not-owed",
            "screened_at": "2026-10-30T16:26:45+00:00",
        }
        ledger.write_text(json.dumps(filed) + "\n", encoding="utf-8")
        identity = ("--repository", "acme/shop", "--commit", COMMIT, "--path", "openapi.yaml")
        outside = self.scratch / "screens.jsonl"
        outside.write_text(json.dumps(filed) + "\n", encoding="utf-8")
        for label, target, message in (
            ("absent", "witness-search-fixture-only/absent/screens.jsonl", "is no screens.jsonl under"),
            ("misnamed", "witness-search-fixture-only/census.tsv", "is no screens.jsonl under"),
            ("outside the root", str(outside), "is no screens.jsonl under"),
        ):
            with self.subTest(label):
                refused = self.rescreen("--ledger", target, *identity)
                self.assertEqual(1, refused.returncode, refused.stderr)
                self.assertIn(message, refused.stderr)
        ledger.write_text(json.dumps(filed) + "\n[1]\n", encoding="utf-8")
        refused = self.rescreen("--ledger", str(ledger), *identity)
        self.assertEqual(1, refused.returncode)
        self.assertIn("acme-shop-screen/screens.jsonl:2 is no JSON object", refused.stderr)
        ledger.write_text(json.dumps({**filed, "keys": []}) + "\n", encoding="utf-8")
        refused = self.rescreen("--ledger", str(ledger), *identity)
        self.assertEqual(1, refused.returncode)
        self.assertIn("carries no list of keys; name the keys to screen with --key", refused.stderr)
        ledger.write_text(json.dumps(filed) + "\n", encoding="utf-8")
        catalog.write_text("source\nsourcegraph\n", encoding="utf-8")
        refused = self.rescreen("--ledger", str(ledger), *identity)
        self.assertEqual(1, refused.returncode)
        self.assertIn("has no `key` column, so it scopes no key", refused.stderr)
        catalog.write_text(good + "\tsourcegraph\n", encoding="utf-8")
        refused = self.rescreen("--ledger", str(ledger), *identity)
        self.assertEqual(1, refused.returncode)
        self.assertIn("census.tsv:4 is no 2-cell row with a key", refused.stderr)
        self.assertEqual(json.dumps(filed) + "\n", ledger.read_text(encoding="utf-8"), "a refusal wrote the ledger")

        catalog.write_text(good, encoding="utf-8")
        done = self.rescreen(
            "--ledger", str(ledger), *identity, "--key", "other-shape", "--disposition", "witness-found"
        )
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual(["other-shape"], json.loads(ledger.read_text(encoding="utf-8").splitlines()[-1])["keys"])

        keyless = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "screen",
                "--source",
                "sourcegraph",
                *identity,
                "--evidence-root",
                str(self.root),
            ],
            env=self.env,
            capture_output=True,
            text=True,
            cwd=REPO,
            timeout=300,
            encoding="utf-8",
        )
        self.assertEqual(1, keyless.returncode)
        self.assertIn("--source needs at least one --key", keyless.stderr)

    def filed_scope(self, catalog: str | None) -> tuple[Path, dict[str, object], tuple[str, ...]]:
        """A nested ledger holding one filed candidate, its search's catalog `catalog` (None for none)."""
        search = self.root / "witness-search-fixture-only"
        (search / "acme-shop-screen").mkdir(parents=True)
        if catalog is not None:
            (search / "census.tsv").write_text(catalog, encoding="utf-8")
        filed: dict[str, object] = {
            "source": "sourcegraph",
            "repository": "acme/shop",
            "commit": COMMIT,
            "path": "openapi.yaml",
            "keys": ["scoped-shape"],
            "disposition": "not-owed",
            "screened_at": "2026-10-30T16:26:45+00:00",
        }
        identity = ("--repository", "acme/shop", "--commit", COMMIT, "--path", "openapi.yaml")
        return search / "acme-shop-screen" / "screens.jsonl", filed, identity

    def test_a_rescreen_skips_blank_lines_and_refuses_a_line_that_is_no_json(self) -> None:
        ledger, filed, identity = self.filed_scope("key\tsource\nscoped-shape\tsourcegraph\n")
        broken = json.dumps(filed) + "\n\n{not json\n"
        ledger.write_text(broken, encoding="utf-8")
        refused = self.rescreen("--ledger", str(ledger), *identity, "--disposition", "witness-found")
        self.assertEqual(1, refused.returncode)
        self.assertIn("acme-shop-screen/screens.jsonl:3 is no JSON object; restore it from git", refused.stderr)
        self.assertEqual(broken, ledger.read_text(encoding="utf-8"), "a refusal wrote the ledger")
        spaced = json.dumps(filed) + "\n\n"
        ledger.write_text(spaced, encoding="utf-8")
        done = self.rescreen("--ledger", str(ledger), *identity, "--disposition", "witness-found")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual(2, len([line for line in ledger.read_text(encoding="utf-8").splitlines() if line]))

    def test_a_rescreen_refuses_a_filed_candidate_without_a_source_and_appends_nothing(self) -> None:
        ledger, filed, identity = self.filed_scope("key\tsource\nscoped-shape\tsourcegraph\n")
        for label, row in (
            ("missing", {key: value for key, value in filed.items() if key != "source"}),
            ("empty", {**filed, "source": ""}),
            ("not a string", {**filed, "source": 7}),
        ):
            with self.subTest(label):
                text = json.dumps(row) + "\n"
                ledger.write_text(text, encoding="utf-8")
                refused = self.rescreen("--ledger", str(ledger), *identity, "--disposition", "witness-found")
                self.assertEqual(1, refused.returncode)
                self.assertIn(f"the filed acme/shop@{COMMIT}:openapi.yaml names no source", refused.stderr)
                self.assertEqual(text, ledger.read_text(encoding="utf-8"), "a refusal appended a row")

    def test_a_rescreen_refuses_malformed_filed_keys_or_catalog_rows_and_recovers_with_an_explicit_key(self) -> None:
        good = "key\tsource\nscoped-shape\tsourcegraph\n"
        ledger, filed, identity = self.filed_scope(good)
        catalog = ledger.parent.parent / "census.tsv"
        for label, row in (
            ("missing", {key: value for key, value in filed.items() if key != "keys"}),
            ("not a list", {**filed, "keys": "scoped-shape"}),
            ("an empty key among valid ones", {**filed, "keys": ["scoped-shape", ""]}),
            ("a key that is no string", {**filed, "keys": ["scoped-shape", 7]}),
        ):
            with self.subTest(label):
                text = json.dumps(row) + "\n"
                ledger.write_text(text, encoding="utf-8")
                refused = self.rescreen("--ledger", str(ledger), *identity, "--disposition", "witness-found")
                self.assertEqual(1, refused.returncode)
                self.assertIn("carries no list of keys; name the keys to screen with --key", refused.stderr)
                self.assertEqual(text, ledger.read_text(encoding="utf-8"), "a refusal appended a row")
        text = ledger.read_text(encoding="utf-8")
        for label, extra in (("too few cells", "lonely-shape\n"), ("too many cells", "wide-shape\tsourcegraph\tx\n")):
            with self.subTest(label):
                catalog.write_text(good + extra, encoding="utf-8")
                refused = self.rescreen("--ledger", str(ledger), *identity, "--key", "scoped-shape")
                self.assertEqual(1, refused.returncode)
                self.assertIn("census.tsv:3 is no 2-cell row with a key", refused.stderr)
                self.assertEqual(text, ledger.read_text(encoding="utf-8"), "a refusal appended a row")
        catalog.write_text(good, encoding="utf-8")
        done = self.rescreen(
            "--ledger", str(ledger), *identity, "--key", "scoped-shape", "--disposition", "witness-found"
        )
        self.assertEqual(0, done.returncode, done.stderr)
        lines = ledger.read_text(encoding="utf-8").splitlines()
        self.assertEqual(2, len(lines))
        self.assertEqual(["scoped-shape"], json.loads(lines[-1])["keys"])

    def test_a_rescreen_follows_the_latest_filed_row(self) -> None:
        ledger, filed, identity = self.filed_scope("key\tsource\nscoped-shape\tsourcegraph\nother-shape\tsourcegraph\n")
        later = {**filed, "source": "sourcegraph-later", "keys": ["other-shape"]}
        ledger.write_text(json.dumps(filed) + "\n" + json.dumps(later) + "\n", encoding="utf-8")
        done = self.rescreen("--ledger", str(ledger), *identity, "--disposition", "witness-found")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("witness-screen: sourcegraph-later: acme/shop:openapi.yaml", done.stdout)
        latest = json.loads(ledger.read_text(encoding="utf-8").splitlines()[-1])
        self.assertEqual(("sourcegraph-later", ["other-shape"]), (latest["source"], latest["keys"]))

    def test_a_nested_ledger_without_its_own_catalog_is_scoped_to_the_general_keys(self) -> None:
        ledger, filed, identity = self.filed_scope(None)
        text = json.dumps(filed) + "\n"
        ledger.write_text(text, encoding="utf-8")
        refused = self.rescreen("--ledger", str(ledger), *identity, "--disposition", "witness-found")
        self.assertEqual(1, refused.returncode)
        self.assertIn(
            f"'scoped-shape' is no witness-search key in {(self.root / 'witness-search-keys.tsv').resolve()}",
            refused.stderr,
        )
        self.assertEqual(text, ledger.read_text(encoding="utf-8"))
        done = self.rescreen(
            "--ledger", str(ledger), *identity, "--key", "sample-shape", "--disposition", "witness-found"
        )
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual(["sample-shape"], json.loads(ledger.read_text(encoding="utf-8").splitlines()[-1])["keys"])

    def test_a_candidate_passing_every_screen_is_filed_with_its_measured_record(self) -> None:
        # Passing every screen owes a disposition; nothing is filed without one.
        refused = self.screen()
        self.assertEqual(1, refused.returncode)
        self.assertIn("every screen passed; say what becomes of the candidate with --disposition", refused.stderr)
        self.assertEqual([], self.rows())

        done = self.screen("--disposition", "witness-found", "--sha256", hashlib.sha256(DOCUMENT).hexdigest())
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("licence passed, ref passed, fern passed; witness-found", done.stdout)
        [row] = self.rows()
        record = row["measured"]
        self.assertEqual([], SCREEN.measured_failures(record, self.evidence))
        self.assertEqual(("passed", "passed"), (row["fern"], record["fern"]["outcome"]))
        self.assertEqual(
            "passed: no info.license, LICENSE at the pinned commit reads as MIT, which the corpus rule admits",
            row["license"],
        )
        self.assertEqual(
            ("200", "LICENSE:200", "check 0, generate 0"),
            (record["ref"]["exit"], record["licence"]["exit"], record["fern"]["exit"]),
        )
        self.assertEqual(hashlib.sha256(DOCUMENT).hexdigest(), row["sha256"])
        # Every log is committed under `screens/`, carries its recorded digest, and
        # holds no credential the run could see.
        for name in ("licence", "ref", "fern"):
            log = self.evidence / record[name]["log"]
            self.assertTrue(record[name]["log"].startswith("screens/"))
            self.assertEqual(record[name]["log_sha256"], hashlib.sha256(log.read_bytes()).hexdigest())
            self.assertNotIn(SECRET, log.read_text(encoding="utf-8"))
        self.assertIn(
            "token in use: [GITHUB_TOKEN redacted]", (self.evidence / record["fern"]["log"]).read_text(encoding="utf-8")
        )
        # The reads went through the acquirer's raw lane, which logs each call.
        calls = [
            json.loads(line)
            for line in (self.evidence / "raw-github-calls.jsonl").read_text(encoding="utf-8").splitlines()
        ]
        self.assertEqual(["openapi.yaml", "LICENSE"] * 2, [call["url"].rsplit("/", 1)[1] for call in calls])
        # The refused first run left no log behind: only the filed record's three remain.
        self.assertEqual(
            sorted(record[name]["log"] for name in ("licence", "ref", "fern")),
            sorted(path.relative_to(self.evidence).as_posix() for path in (self.evidence / "screens").iterdir()),
        )
        # The legacy index reads the row as measured, and labels it nothing else.
        self.assertEqual([], SCREEN.row_failures(row, self.evidence, INDEX.SCREEN_FIELDS))
        self.assertEqual(1, len(INDEX.jsonl(self.evidence / "screens.jsonl")))
        screened = INDEX.screens(self.evidence)
        result = INDEX.classify(
            "sourcegraph",
            "sample-shape",
            {
                "repository": "acme/shop",
                "path": "openapi.yaml",
                "commit": COMMIT,
                "sha256": row["sha256"],
                "disposition": "declares",
                "selector_count": 1,
            },
            "candidates.jsonl:1",
            screened,
        )
        self.assertEqual(
            ("pass", "witness-found", "candidates.jsonl:1"),
            (result["fern_screen"], result["disposition"], result["evidence"]),
        )

    def test_a_ref_the_read_cannot_pin_fails_and_the_later_screens_do_not_run(self) -> None:
        for args, ref in (
            (["--commit", "main"], "failed: 'main' is no full commit SHA, so the ref is mutable"),
            (["--path", "gone.yaml"], f"failed: HTTP 404 reading gone.yaml at acme/shop@{COMMIT}"),
            (
                ["--sha256", "0" * 64],
                f"failed: the bytes at acme/shop@{COMMIT} carry sha256 "
                f"{hashlib.sha256(DOCUMENT).hexdigest()}, not the pinned {'0' * 64}",
            ),
        ):
            with self.subTest(args=args):
                (self.evidence / "screens.jsonl").unlink(missing_ok=True)
                command = [
                    sys.executable,
                    str(SCRIPT),
                    "screen",
                    "--source",
                    "sourcegraph",
                    "--key",
                    "sample-shape",
                    "--repository",
                    "acme/shop",
                    "--commit",
                    COMMIT,
                    "--path",
                    "openapi.yaml",
                    "--evidence-root",
                    str(self.root),
                ]
                for flag, value in zip(args[::2], args[1::2], strict=False):
                    if flag in command:
                        command[command.index(flag) + 1] = value
                    else:
                        command += [flag, value]
                done = subprocess.run(
                    command, env=self.env, capture_output=True, text=True, cwd=REPO, timeout=300, encoding="utf-8"
                )
                self.assertEqual(0, done.returncode, done.stderr)
                [row] = self.rows()
                self.assertEqual(ref, row["ref"])
                self.assertEqual("rejected", row["disposition"])
                self.assertEqual("not-run: the ref screen failed", row["fern"])
                if args[0] == "--path":
                    self.assertEqual("not-run: the ref screen failed, so no bytes were read", row["license"])

    def test_a_fern_run_cut_off_by_its_timeout_files_nothing(self) -> None:
        refused = self.screen("--disposition", "witness-found", "--timeout", "1", FERN_STUB="hang")
        self.assertEqual(1, refused.returncode)
        self.assertIn("Fern timed out after 1s on acme/shop:openapi.yaml; nothing was filed", refused.stderr)
        self.assertEqual([], self.rows())
        self.assertEqual([], sorted((self.evidence / "screens").iterdir()), "a log outlived its unfiled screen")

    def test_fern_text_is_refused_as_a_measurement(self) -> None:
        refused = self.screen("--fern", "passed", "--disposition", "witness-found")
        self.assertEqual(1, refused.returncode)
        self.assertIn("`--fern` is no longer a measurement", refused.stderr)
        self.assertEqual([], self.rows())

    def test_a_measured_refusal_is_filed_rejected_and_a_success_claim_over_it_is_refused(self) -> None:
        claimed = self.screen("--disposition", "witness-found", FERN_STUB="refuse")
        self.assertEqual(1, claimed.returncode)
        self.assertIn("`witness-found` claims a candidate that passed every screen", claimed.stderr)
        self.assertEqual([], self.rows())
        done = self.screen(FERN_STUB="refuse")
        self.assertEqual(0, done.returncode, done.stderr)
        [row] = self.rows()
        self.assertEqual("rejected", row["disposition"])
        self.assertEqual(
            f"failed: {SCREEN.fern_label()} fern check exit 1: Found 1 error. First: the "
            "'x-fern-enum' extension is missing, add it",
            row["fern"],
        )

    def test_a_licence_the_reading_cannot_recognise_is_refused_and_fern_is_not_run(self) -> None:
        done = self.screen(repository="acme/eula")
        self.assertEqual(0, done.returncode, done.stderr)
        [row] = self.rows()
        self.assertEqual("failed: info.license 'Shop EULA' names no grant the corpus rule admits", row["license"])
        self.assertEqual("not-run: the licence screen failed", row["fern"])
        self.assertEqual("rejected", row["disposition"])

    def test_a_judgement_refuses_a_licence_the_reading_passes_and_is_recorded_beside_it(self) -> None:
        done = self.screen("--licence-refusal", "a third-party copy; the publisher grants nothing")
        self.assertEqual(0, done.returncode, done.stderr)
        [row] = self.rows()
        self.assertEqual("failed: a third-party copy, the publisher grants nothing", row["license"])
        pins = row["measured"]["licence"]["pins"]
        self.assertEqual(
            ("MIT", "a third-party copy; the publisher grants nothing"),
            (pins["licence_file_family"], pins["judgement"]),
        )

    def test_a_record_missing_its_measurement_is_refused_naming_what_is_missing(self) -> None:
        self.assertEqual(0, self.screen("--disposition", "witness-found").returncode)
        record = self.rows()[0]["measured"]
        (self.evidence / "screens.jsonl").unlink()
        for mutate, missing in (
            (lambda r: r["fern"].pop("log_sha256"), "the fern screen's redacted log and its sha256"),
            (lambda r: r["licence"].pop("exit"), "the licence screen's exit status"),
            (
                lambda r: r["fern"]["run"].update(generate_exit="1"),
                "a fern outcome its run measured: it reads 'passed'",
            ),
            (lambda r: r.pop("stage"), "the stage that measured it"),
        ):
            broken = json.loads(json.dumps(record))
            mutate(broken)
            path = self.scratch / "broken.json"
            path.write_text(json.dumps(broken), encoding="utf-8", newline="\n")
            with self.subTest(missing=missing):
                refused = self.screen("--measured", str(path), "--disposition", "witness-found")
                self.assertEqual(1, refused.returncode)
                self.assertIn("a screen is filed only with its measured record; it lacks", refused.stderr)
                self.assertIn(missing, refused.stderr)
        self.assertEqual([], self.rows())

    def test_a_measured_log_outside_the_evidence_directory_is_refused(self) -> None:
        self.assertEqual(0, self.screen("--disposition", "witness-found").returncode)
        record = self.rows()[0]["measured"]
        (self.evidence / "screens.jsonl").unlink()
        # The same bytes, so each recorded digest still matches: only where the
        # log lives is wrong.
        data = (self.evidence / record["fern"]["log"]).read_bytes()
        outside = self.scratch / "outside.log"
        outside.write_bytes(data)
        (self.root / "outside.log").write_bytes(data)
        link = self.evidence / "screens" / "linked.log"
        link.symlink_to(outside)
        for log in (
            str(outside),
            "../outside.log",
            "screens/../../outside.log",
            "screens/linked.log",
            "screens\\..\\..\\outside.log",
            "C:/outside.log",
        ):
            broken = json.loads(json.dumps(record))
            broken["fern"]["log"] = log
            path = self.scratch / "outside.json"
            path.write_text(json.dumps(broken), encoding="utf-8", newline="\n")
            with self.subTest(log=log):
                refused = self.screen("--measured", str(path), "--disposition", "witness-found")
                self.assertEqual(1, refused.returncode, refused.stderr)
                self.assertIn(
                    f"the fern screen's log {log} inside the evidence directory, not outside it", refused.stderr
                )
                self.assertEqual([], self.rows())
                self.assertFalse(SCREEN.inside(self.evidence, log))
        self.assertEqual(data, outside.read_bytes())
        # The record as measured, its logs under the evidence directory, files.
        path.write_text(json.dumps(record), encoding="utf-8")
        self.assertEqual(0, self.screen("--measured", str(path), "--disposition", "witness-found").returncode)
        self.assertEqual(1, len(self.rows()))

    def test_a_disposition_the_index_cannot_read_is_refused_before_measuring(self) -> None:
        for disposition in (
            "approved",
            "witness-found-ish",
            "pending-registration; owner Bad Node",
            "pending-registration; owner -node",
            "outstanding",
            "byte-identical to CORPUS row x, sha256 abc",
        ):
            with self.subTest(disposition=disposition):
                refused = self.screen("--disposition", disposition)
                self.assertEqual(2, refused.returncode, refused.stderr)
                self.assertIn(f"{disposition!r} is not a disposition: use rejected, witness-found", refused.stderr)
                self.assertEqual([], self.rows())
                self.assertFalse((self.evidence / "screens").exists(), "a refused argument measured something")
        # Every spelling the index reads is filed as given.
        for disposition in ("rejected", "pending-registration; owner node-7"):
            with self.subTest(disposition=disposition):
                filed = self.screen("--disposition", disposition)
                self.assertEqual(0, filed.returncode, filed.stderr)
                self.assertEqual(disposition, self.rows()[-1]["disposition"])

    def test_an_unreadable_measured_file_or_timeout_is_refused_with_its_remedy(self) -> None:
        missing = self.screen("--measured", str(self.scratch / "absent.json"))
        self.assertEqual(1, missing.returncode)
        self.assertIn("pass the JSON file a measurement wrote, or drop --measured", missing.stderr)
        garbled = self.scratch / "garbled.json"
        garbled.write_text("{not json", encoding="utf-8", newline="\n")
        refused = self.screen("--measured", str(garbled))
        self.assertEqual(1, refused.returncode)
        self.assertIn("is not JSON", refused.stderr)
        zero = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "screen",
                "--source",
                "sourcegraph",
                "--key",
                "k",
                "--repository",
                "acme/shop",
                "--commit",
                COMMIT,
                "--path",
                "openapi.yaml",
                "--timeout",
                "0",
            ],
            capture_output=True,
            text=True,
            cwd=REPO,
            encoding="utf-8",
        )
        self.assertEqual(2, zero.returncode)
        self.assertIn("0 is not a positive number of seconds", zero.stderr)
        self.assertEqual([], self.rows())

    def raw_calls(self) -> list[str]:
        path = self.evidence / "raw-github-calls.jsonl"
        if not path.is_file():
            return []
        return [json.loads(line)["url"] for line in path.read_text(encoding="utf-8").splitlines()]

    def test_the_committed_logs_and_diagnostics_hold_no_escape_scratch_path_or_home(self) -> None:
        for mode, args in (("pass", ("--disposition", "witness-found")), ("generate-empty", ())):
            with self.subTest(mode=mode):
                (self.evidence / "screens.jsonl").unlink(missing_ok=True)
                done = self.screen(*args, FERN_STUB=mode)
                self.assertEqual(0, done.returncode, done.stderr)
                record = self.rows()[-1]["measured"]
                committed = [
                    (self.evidence / record["fern"]["log"]).read_text(encoding="utf-8"),
                    json.dumps(record["fern"]["run"]),
                ]
                home = os.path.expanduser("~")
                for text in committed:
                    self.assertNotIn("\x1b[", text)
                    self.assertNotIn("\\u001b", text)
                    self.assertNotIn(tempfile.gettempdir() + os.sep + "witness-screen-", text)
                    self.assertNotIn(home + os.sep, text)
                self.assertIn("coloured in <scratch>/", committed[0])
                self.assertIn(" under ~", committed[0])

    def test_each_way_generation_can_fail_after_check_passes_is_filed_as_measured(self) -> None:
        label = SCREEN.fern_label()
        for mode, fern in (
            (
                "generate-fail",
                f"failed: {label} fern generate exit 2 after fern check exit 0: "
                "error: the generator container exited 3",
            ),
            (
                "generate-unparsed",
                f"failed: {label} fern generate exit 0 over an unparsed document, 0 Python "
                "files: Failed to parse the API definition, generated nothing",
            ),
            ("generate-empty", f"failed: {label} fern generate exit 0 over an unparsed document, 0 Python files: "),
        ):
            with self.subTest(mode=mode):
                claimed = self.screen("--disposition", "witness-found", FERN_STUB=mode)
                self.assertEqual(1, claimed.returncode, claimed.stderr)
                self.assertIn("`witness-found` claims a candidate that passed every screen", claimed.stderr)
                done = self.screen(FERN_STUB=mode)
                self.assertEqual(0, done.returncode, done.stderr)
                row = self.rows()[-1]
                self.assertTrue(row["fern"].startswith(fern), row["fern"])
                self.assertEqual("rejected", row["disposition"])
                self.assertEqual([], SCREEN.measured_failures(row["measured"], self.evidence))
        hung = self.screen("--disposition", "witness-found", "--timeout", "1", FERN_STUB="generate-hang")
        self.assertEqual(1, hung.returncode)
        self.assertIn("Fern timed out after 1s on acme/shop:openapi.yaml; nothing was filed", hung.stderr)
        self.assertEqual(3, len(self.rows()), "a generation cut off by its timeout filed a row")

    def test_each_licence_reading_is_the_one_the_rule_gives(self) -> None:
        tried = [f"{name}" for name in SCREEN.LICENCE_FILES]
        for repository, args, licence, reads in (
            (
                "acme/declared",
                ("--disposition", "witness-found"),
                "passed: info.license 'Apache 2.0' reads as Apache-2.0, which the corpus rule admits",
                ["openapi.yaml"],
            ),
            (
                "acme/garbled",
                (),
                "failed: the document could not be read for its info.license",
                ["openapi.yaml"],
            ),
            (
                "acme/malformed",
                (),
                "failed: info.license is there but is no License Object (a mapping naming "
                "the grant in a string identifier, name or url)",
                ["openapi.yaml"],
            ),
            (
                "acme/custom",
                (),
                "failed: no info.license, and LICENSE at the pinned commit names no grant the corpus rule admits",
                ["openapi.yaml", "LICENSE"],
            ),
            (
                "acme/bare",
                (),
                "failed: grants nothing — no info.license and no licence file at the pinned commit",
                ["openapi.yaml", *tried],
            ),
            (
                "acme/copying",
                ("--disposition", "witness-found"),
                "passed: no info.license, COPYING at the pinned commit reads as Apache-2.0, which the corpus rule "
                "admits",
                ["openapi.yaml", *tried],
            ),
        ):
            with self.subTest(repository=repository):
                (self.evidence / "raw-github-calls.jsonl").unlink(missing_ok=True)
                done = self.screen(*args, repository=repository)
                self.assertEqual(0, done.returncode, done.stderr)
                row = self.rows()[-1]
                self.assertEqual(licence, row["license"])
                self.assertEqual(reads, [url.rsplit("/", 1)[1] for url in self.raw_calls()])
                self.assertEqual([], SCREEN.measured_failures(row["measured"], self.evidence))
                if licence.startswith("failed: "):
                    self.assertEqual(
                        ("rejected", "not-run: the licence screen failed"), (row["disposition"], row["fern"])
                    )

    def test_a_json_document_is_read_as_json_for_its_licence(self) -> None:
        # Issue 821: the licence read relabelled every document as YAML, so a JSON
        # document took the YAML reader, which refuses this one's repeated key.
        done = self.screen("--path", "openapi.json", "--disposition", "witness-found", repository="acme/json")
        self.assertEqual(0, done.returncode, done.stderr)
        row = self.rows()[-1]
        self.assertEqual(
            "passed: info.license 'Apache-2.0' reads as Apache-2.0, which the corpus rule admits", row["license"]
        )
        self.assertEqual([], SCREEN.measured_failures(row["measured"], self.evidence))
        log = (self.evidence / row["measured"]["licence"]["log"]).read_text(encoding="utf-8")
        self.assertIn("info.license: 'Apache-2.0' -> Apache-2.0", log)

    def test_json_past_a_bom_is_read_as_json_and_json_neither_reader_parses_is_unreadable(self) -> None:
        # Issue 821's edges: a BOM before the `{` still selects the JSON read, and
        # bytes that open as JSON yet parse as neither JSON nor YAML are refused as
        # unreadable rather than screened against the repository's licence file.
        for repository, licence, disposition in (
            (
                "acme/bom",
                "passed: info.license 'Apache-2.0' reads as Apache-2.0, which the corpus rule admits",
                "witness-found",
            ),
            ("acme/torn", "failed: the document could not be read for its info.license", "rejected"),
        ):
            with self.subTest(repository=repository):
                self.server.requests.clear()
                args = ("--disposition", "witness-found") if disposition == "witness-found" else ()
                done = self.screen("--path", "openapi.json", *args, repository=repository)
                self.assertEqual(0, done.returncode, done.stderr)
                row = self.rows()[-1]
                self.assertEqual((licence, disposition), (row["license"], row["disposition"]))
                self.assertEqual([f"/{repository}/{COMMIT}/openapi.json"], self.server.requests)

    def test_a_document_declaring_its_own_licence_fetches_no_licence_path(self) -> None:
        # Issue 824: the screen fetched the repository's licence filenames before
        # reading the document's own info.license, so a search bounded to named
        # document fetches could not use it. Where the document's licence decides
        # (an admissible grant, an inadmissible one, a malformed one or an
        # unreadable document), no licence path is requested at all.
        for repository, path, licence in (
            ("acme/json", "openapi.json", "passed: info.license 'Apache-2.0' reads as Apache-2.0"),
            ("acme/declared", "openapi.yaml", "passed: info.license 'Apache 2.0' reads as Apache-2.0"),
            ("acme/eula", "openapi.yaml", "failed: info.license 'Shop EULA' names no grant"),
            ("acme/malformed", "openapi.yaml", "failed: info.license is there but is no License Object"),
            ("acme/garbled", "openapi.yaml", "failed: the document could not be read for its info.license"),
        ):
            with self.subTest(repository=repository):
                self.server.requests.clear()
                (self.evidence / "raw-github-calls.jsonl").unlink(missing_ok=True)
                args = ("--disposition", "witness-found") if licence.startswith("passed") else ()
                done = self.screen("--path", path, *args, repository=repository)
                self.assertEqual(0, done.returncode, done.stderr)
                row = self.rows()[-1]
                self.assertTrue(row["license"].startswith(licence), row["license"])
                self.assertEqual([f"/{repository}/{COMMIT}/{path}"], self.server.requests)
                self.assertEqual([path], [url.rsplit("/", 1)[1] for url in self.raw_calls()])
                self.assertEqual("none", row["measured"]["licence"]["exit"])
                self.assertEqual([], SCREEN.measured_failures(row["measured"], self.evidence))
        # A document that says nothing still falls back to the licence file.
        self.server.requests.clear()
        done = self.screen("--disposition", "witness-found")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual([f"/acme/shop/{COMMIT}/openapi.yaml", f"/acme/shop/{COMMIT}/LICENSE"], self.server.requests)

    def test_a_path_outside_the_repository_or_a_mutable_ref_is_never_fetched(self) -> None:
        for path in ("../openapi.yaml", "/openapi.yaml", "specs/./openapi.yaml", "specs\\openapi.yaml", ""):
            with self.subTest(path=path):
                refused = subprocess.run(
                    [
                        sys.executable,
                        str(SCRIPT),
                        "screen",
                        "--source",
                        "sourcegraph",
                        "--key",
                        "sample-shape",
                        "--repository",
                        "acme/shop",
                        "--commit",
                        COMMIT,
                        "--path",
                        path,
                        "--evidence-root",
                        str(self.root),
                    ],
                    env=self.env,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    cwd=REPO,
                )
                self.assertEqual(1, refused.returncode, refused.stderr)
                self.assertIn(f"{path!r} is no path inside a repository", refused.stderr)
        for repository in ("../acme", "acme/..", "./shop"):
            with self.subTest(repository=repository):
                refused = self.screen(repository=repository)
                self.assertEqual(1, refused.returncode, refused.stderr)
                self.assertIn(f"{repository!r} is no `<owner>/<name>` repository", refused.stderr)
        mutable = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "screen",
                "--source",
                "sourcegraph",
                "--key",
                "sample-shape",
                "--repository",
                "acme/shop",
                "--commit",
                "main",
                "--path",
                "openapi.yaml",
                "--evidence-root",
                str(self.root),
            ],
            env=self.env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=REPO,
        )
        self.assertEqual(0, mutable.returncode, mutable.stderr)
        self.assertEqual("failed: 'main' is no full commit SHA, so the ref is mutable", self.rows()[-1]["ref"])
        self.assertEqual("not-fetched", self.rows()[-1]["measured"]["ref"]["exit"])
        self.assertEqual([], self.raw_calls(), "a mutable ref or a refused path was fetched")
        self.assertEqual(1, len(self.rows()))

    def test_a_key_no_witness_search_names_is_refused_before_measuring(self) -> None:
        unknown = self.screen("--key", "no-such-shape", "--disposition", "witness-found")
        self.assertEqual(1, unknown.returncode, unknown.stderr)
        self.assertIn("--key 'no-such-shape' is no witness-search key in", unknown.stderr)
        empty = self.screen("--key", " ")
        self.assertEqual(2, empty.returncode, empty.stderr)
        self.assertIn("a key is a non-empty witness-search key", empty.stderr)
        self.assertEqual([], self.rows())
        self.assertEqual([], self.raw_calls())

    def test_a_whole_record_of_another_document_is_refused(self) -> None:
        self.assertEqual(0, self.screen("--disposition", "witness-found").returncode)
        record = self.rows()[0]["measured"]
        (self.evidence / "screens.jsonl").unlink()
        path = self.scratch / "measured.json"
        path.write_text(json.dumps(record), encoding="utf-8")
        refused = self.screen("--measured", str(path), "--disposition", "witness-found", repository="acme/eula")
        self.assertEqual(1, refused.returncode, refused.stderr)
        self.assertIn("the measured record names another document than --repository/--commit/--path", refused.stderr)
        self.assertEqual([], self.rows())
        pinned = self.screen("--measured", str(path), "--disposition", "witness-found", "--sha256", "0" * 64)
        self.assertEqual(1, pinned.returncode, pinned.stderr)
        self.assertIn(f"not the --sha256 {'0' * 64} the acquisition pinned", pinned.stderr)
        self.assertEqual([], self.rows())
        self.assertEqual(0, self.screen("--measured", str(path), "--disposition", "witness-found").returncode)

    def test_a_keys_file_that_is_not_the_derivation_is_refused(self) -> None:
        keys = self.root / "witness-search-keys.tsv"
        for text, message in (
            ("selector\tregion\nschema:x\ts.md\n", "has no header naming a `key` column once"),
            ("key\tkey\nsample-shape\tother\n", "has no header naming a `key` column once"),
            ("key\tselector\nsample-shape\n", "witness-search-keys.tsv:2 is not 2 cells with a key"),
            ("key\tselector\n\tschema:x\n", "witness-search-keys.tsv:2 is not 2 cells with a key"),
        ):
            with self.subTest(text=text):
                keys.write_text(text, encoding="utf-8")
                refused = self.screen("--disposition", "witness-found")
                self.assertEqual(1, refused.returncode, refused.stderr)
                self.assertIn(message, refused.stderr)
                self.assertIn("witness-search-region-keys.py", refused.stderr)
        self.assertEqual([], self.rows())
        self.assertEqual([], self.raw_calls())

    def test_a_measured_record_whose_parts_disagree_is_refused_naming_the_part(self) -> None:
        self.assertEqual(0, self.screen("--disposition", "witness-found").returncode)
        record = self.rows()[0]["measured"]
        (self.evidence / "screens.jsonl").unlink()

        def licence_pins(**pins: object):
            return lambda r: r["licence"]["pins"].update(pins)

        for mutate, missing in (
            (lambda r: r.update(screened_at="yesterday"), "when it was measured (`screened_at`"),
            (lambda r: r.update(screened_at="2026-10-05T10:00:00"), "when it was measured (`screened_at`"),
            (lambda r: r["document"].update(path=""), "the document it read (['path'] of `document`)"),
            (lambda r: r["document"].update(path="../escape.yaml"), "the document it read (['path'] of `document`)"),
            (
                lambda r: r["document"].update(repository="../acme"),
                "the document it read (['repository'] of `document`)",
            ),
            (lambda r: r["ref"].update(outcome="passed-invalid"), "a ref outcome reading `passed` or `failed: "),
            (lambda r: r["ref"].update(outcome="passed: "), "a ref outcome reading `passed` or `failed: "),
            (lambda r: r["ref"].update(outcome="passed:    "), "a ref outcome reading `passed` or `failed: "),
            (lambda r: r["fern"].update(outcome="failed: "), "the fern screen's reason: 'failed: ' says what happened"),
            (lambda r: r["ref"]["pins"].update(path="other.yaml"), "its repository, commit and path pins"),
            (lambda r: r["ref"]["pins"].update(expected_sha256="0" * 64), "the bytes its pin names"),
            (licence_pins(judgement="a third-party copy"), "a judgement can only refuse"),
            (
                licence_pins(document_licence="Apache 2.0", document_family=None),
                "the licence screen's reading of its document's info.license",
            ),
            (licence_pins(licence_file_sha256=""), "the licence screen's licence file and its sha256"),
            (licence_pins(rule="docs/elsewhere.md"), "the licence screen's rule (docs/corpus-licensing.md"),
            (lambda r: r["fern"]["run"].update(generate_python_files="3"), "`run.generate_python_files` as a count"),
            (lambda r: r["fern"]["run"].update(check_diagnostic=7), "`run.check_diagnostic` as a string"),
            (
                lambda r: r["fern"]["run"].update(generate_exit="maybe"),
                "`run.generate_exit` as an exit status or `timeout`",
            ),
            (lambda r: r["fern"]["run"].update(generate_diagnostic=["no"]), "`run.generate_diagnostic` as a string"),
            (licence_pins(admissible="MIT"), "the licence screen's admissible set as the rule it read listed it"),
            (licence_pins(admissible=["MIT", 7]), "the licence screen's admissible set as the rule it read listed it"),
            (licence_pins(document_licence=None), "a pass needs `document_licence` read"),
            (
                licence_pins(document_licence="Apache 2.0", document_family="MIT"),
                "family for info.license 'Apache 2.0' as the reading gives it ('Apache-2.0', not 'MIT')",
            ),
            (lambda r: r["fern"]["run"].update(sha256="0" * 64), "run over the document the record names"),
            (lambda r: r["fern"].update(exit="check 0"), "exit as its run records it ('check 0, generate 0'"),
            (lambda r: r["fern"]["run"].update(check_exit="maybe"), "`run.check_exit` as an exit status or `timeout`"),
            (lambda r: r["fern"]["run"].update(check_exit="1"), "a generation exactly when `fern check` exited 0"),
            (
                lambda r: r["licence"].update(outcome="failed: a third-party copy"),
                "it runs only after the ref and licence screens pass",
            ),
        ):
            broken = json.loads(json.dumps(record))
            mutate(broken)
            path = self.scratch / "broken.json"
            path.write_text(json.dumps(broken), encoding="utf-8", newline="\n")
            with self.subTest(missing=missing):
                refused = self.screen("--measured", str(path), "--disposition", "witness-found")
                self.assertEqual(1, refused.returncode, refused.stderr)
                self.assertIn("a screen is filed only with its measured record; it lacks", refused.stderr)
                self.assertIn(missing, refused.stderr)
                self.assertNotIn("Traceback", refused.stderr)
        self.assertEqual([], self.rows())


class GoldenFernPinsTests(unittest.TestCase):
    """The Fern pins a screen runs at come off the goldens' own metadata; a golden
    whose record is not one stops the stage, naming the file, before anything is
    filed. Driven through the real CLI over a synthetic root holding the stage."""

    def test_a_golden_metadata_record_that_is_no_pin_set_is_refused(self) -> None:
        good = {
            "cliVersion": "5.20.0",  # certified-pair: stand-in
            "generatorName": "fernapi/fern-python-sdk",
            "generatorVersion": "4.3.17",  # certified-pair: stand-in
            "generatorConfig": {"enum_type": "python_enums"},
        }
        for label, text, message in (
            ("not JSON", "{not json", "is not JSON"),
            ("not an object", "[]", "is not a JSON object"),
            ("no CLI version", json.dumps({**good, "cliVersion": ""}), "lacks a non-empty cliVersion"),
            (
                "config no mapping",
                json.dumps({**good, "generatorConfig": "python_enums"}),
                "carries a generatorConfig that is no mapping",
            ),
            ("no golden at all", None, "no golden records its Fern pins"),
        ):
            with self.subTest(label), tempfile.TemporaryDirectory(prefix="witness-screen-pins-") as scratch:
                root = Path(scratch)
                for relative in (
                    "tools/witness-search/witness_screen.py",
                    "tools/witness-search/witness-search-github-index.py",
                    "docs/corpus-licensing.md",
                ):
                    (root / relative).parent.mkdir(parents=True, exist_ok=True)
                    (root / relative).write_bytes((REPO / relative).read_bytes())
                if text is not None:
                    metadata = root / "tests/fixtures/alpha/expected/.fern/metadata.json"
                    metadata.parent.mkdir(parents=True)
                    metadata.write_text(text, encoding="utf-8")
                surface = root / "docs/openapi-surface"
                (surface / "witness-search-sourcegraph").mkdir(parents=True)
                (surface / "witness-search-keys.tsv").write_text(
                    "key\tselector\nsample-shape\tschema:x\n", encoding="utf-8"
                )
                # Whole enough for the stage to reach the Fern screen, which is what reads the pins.
                section = {"exit": "200", "pins": {}, "log": "screens/x.log", "log_sha256": "0" * 64}
                record = {
                    "stage": SCREEN.STAGE,
                    "screened_at": "2026-10-05T10:00:00+00:00",
                    "document": {
                        "repository": "acme/shop",
                        "commit": COMMIT,
                        "path": "openapi.yaml",
                        "sha256": "a" * 64,
                    },
                    "ref": {**section, "outcome": "failed: HTTP 404"},
                    "licence": {"outcome": "not-run: the ref screen failed"},
                    "fern": {**section, "outcome": "passed", "exit": "check 0, generate 0"},
                }
                measured = root / "record.json"
                measured.write_text(json.dumps(record), encoding="utf-8")
                refused = subprocess.run(
                    [
                        sys.executable,
                        str(root / "tools/witness-search/witness_screen.py"),
                        "screen",
                        "--source",
                        "sourcegraph",
                        "--key",
                        "sample-shape",
                        "--repository",
                        "acme/shop",
                        "--commit",
                        COMMIT,
                        "--path",
                        "openapi.yaml",
                        "--evidence-root",
                        str(surface),
                        "--measured",
                        str(measured),
                        "--disposition",
                        "witness-found",
                    ],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    timeout=120,
                )
                self.assertEqual(1, refused.returncode, refused.stderr)
                self.assertIn(message, refused.stderr)
                self.assertNotIn("Traceback", refused.stderr)
                if text is not None:
                    self.assertIn("tests/fixtures/alpha/expected/.fern/metadata.json", refused.stderr)
                self.assertFalse((surface / "witness-search-sourcegraph" / "screens.jsonl").exists())


@unittest.skipIf(
    os.name == "nt", "a bare `fern` resolves only as fern.exe on Windows, which a script cannot stand in for"
)
class HistoricalPairTests(unittest.TestCase):
    """A screen measured at the certified pair, read after the corpus moves to the next.

    The real stage screens a candidate at the corpus's own pins. The retarget is
    a copy of the stage whose goldens' `.fern/metadata.json`, its pin source,
    names a later pair: there the row is refused until `historical` labels it,
    and is then held whole at the pair it names.
    """

    LATER = ("9.0.0", "fernapi/fern-python-sdk", "9.1.0")  # certified-pair: stand-in

    def setUp(self) -> None:
        scratch = tempfile.TemporaryDirectory(prefix="witness-screen-pair-")
        self.addCleanup(scratch.cleanup)
        self.surface = Path(scratch.name) / "surface"
        self.evidence = self.surface / "witness-search-sourcegraph"
        self.evidence.mkdir(parents=True)
        (self.surface / "witness-search-keys.tsv").write_text(
            "key\tselector\tregion\tcensus_status\nsample-shape\tschema:x\tschemas.md\tsupported\n", encoding="utf-8"
        )
        # The retargeted stage: the same scripts, over goldens at the later pair.
        self.later = Path(scratch.name) / "later"
        for relative in (
            *(path.relative_to(REPO) for path in (REPO / "tools" / "witness-search").glob("*.py")),
            *(path.relative_to(REPO) for path in (REPO / "tools" / "corpus").glob("*.py")),
            Path("tools/surface-census/openapi-surface-census.py"),
            Path("tools/surface-census/witness-search-region-keys.py"),
            Path("tools/fern-goldens/fern_generation_lock.py"),
            Path("docs/corpus-licensing.md"),
        ):
            (self.later / relative).parent.mkdir(parents=True, exist_ok=True)
            (self.later / relative).write_bytes((REPO / relative).read_bytes())
        metadata = self.later / "tests/fixtures/alpha/expected/.fern/metadata.json"
        metadata.parent.mkdir(parents=True)
        cli, generator, version = self.LATER
        metadata.write_text(
            json.dumps({"cliVersion": cli, "generatorName": generator, "generatorVersion": version}), encoding="utf-8"
        )
        server = _RawServer(("127.0.0.1", 0), _Raw)
        server.requests = []
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        fake_bin = Path(scratch.name) / "bin"
        fake_bin.mkdir()
        (fake_bin / "fern").write_text(f"#!{sys.executable}\n" + textwrap.dedent(FERN), encoding="utf-8", newline="\n")
        os.chmod(fake_bin / "fern", 0o755)
        self.env = {
            **os.environ,
            "PATH": f"{fake_bin}{os.pathsep}{os.environ['PATH']}",
            "FERN_STUB": "pass",
            "CROZIER_RAW_GITHUB_URL": f"http://127.0.0.1:{server.server_port}",
        }

    def run_stage(self, root: Path, *args: str, env_stub: str = "pass") -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(root / "tools/witness-search/witness_screen.py"), *args],
            env={**self.env, "FERN_STUB": env_stub},
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=300,
        )

    def check(self, root: Path) -> subprocess.CompletedProcess[str]:
        """The legacy index's read of the ledger, as `root`'s copy of the index makes it."""
        read = (
            "import importlib.util, sys\n"
            "from pathlib import Path\n"
            "spec = importlib.util.spec_from_file_location('index', sys.argv[1])\n"
            "index = importlib.util.module_from_spec(spec)\n"
            "sys.modules['index'] = index\n"
            "spec.loader.exec_module(index)\n"
            "try:\n"
            "    index.jsonl(Path(sys.argv[2]))\n"
            "except ValueError as error:\n"
            "    sys.exit(str(error))\n"
        )
        return subprocess.run(
            [
                sys.executable,
                "-c",
                read,
                str(root / "tools/witness-search/witness-search-github-index.py"),
                str(self.screens()),
            ],
            env=self.env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=120,
        )

    def screens(self) -> Path:
        return self.evidence / "screens.jsonl"

    def test_a_screen_from_an_earlier_pair_is_refused_until_labelled_then_held_at_that_pair(self) -> None:
        filed = self.run_stage(
            REPO,
            "screen",
            "--source",
            "sourcegraph",
            "--key",
            "sample-shape",
            "--repository",
            "acme/shop",
            "--commit",
            COMMIT,
            "--path",
            "openapi.yaml",
            "--evidence-root",
            str(self.surface),
            "--timeout",
            "60",
            "--disposition",
            "witness-found",
        )
        self.assertEqual(0, filed.returncode, filed.stderr)
        before = self.screens().read_bytes()
        # Nothing to label while the row is a measurement at the corpus pins.
        self.assertEqual(0, self.run_stage(REPO, "historical", "--evidence-root", str(self.surface)).returncode)
        self.assertEqual(before, self.screens().read_bytes())
        live = self.check(REPO)
        self.assertEqual(0, live.returncode, live.stderr)

        refused = self.check(self.later)
        self.assertEqual(1, refused.returncode, refused.stderr)
        self.assertIn("the fern screen's run at the corpus pins (9.0.0, fernapi/fern-python-sdk 9.1.0)", refused.stderr)

        labelled = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(0, labelled.returncode, labelled.stderr)
        self.assertIn("labelled 1 screen(s)", labelled.stdout)
        [row] = [json.loads(line) for line in self.screens().read_text(encoding="utf-8").splitlines()]
        cli, generator, version = SCREEN.current_pins()
        self.assertEqual(
            f"measured at an earlier certified pair, Fern CLI {cli} / {generator} {version}",
            row[SCREEN.HISTORICAL_PAIR],
        )
        self.assertEqual(json.loads(before), {k: v for k, v in row.items() if k != SCREEN.HISTORICAL_PAIR})
        passing = self.check(self.later)
        self.assertEqual(0, passing.returncode, passing.stderr)
        # A second pass finds nothing left to label.
        again = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(("", 0), (again.stdout, again.returncode))

        # The label holds only as the pair its record ran at, over a record still whole.
        for label, change, message in (
            (
                "another pair named",
                lambda r: {**r, SCREEN.HISTORICAL_PAIR: r[SCREEN.HISTORICAL_PAIR].replace(cli, "0.0.1")},
                "not the pair its record ran at",
            ),
            (
                "an outcome its run did not yield",
                lambda r: {**r, "fern": "failed: stated, not measured"},
                "is not the measured fern outcome",
            ),
            (
                "no measured record",
                lambda r: {k: v for k, v in r.items() if k != "measured"},
                "label on a row with no measured record",
            ),
        ):
            with self.subTest(label):
                self.screens().write_text(json.dumps(change(row)) + "\n", encoding="utf-8", newline="\n")
                tampered = self.check(self.later)
                self.assertEqual(1, tampered.returncode, tampered.stderr)
                self.assertIn(message, tampered.stderr)

        # Read where its pair is still the corpus's, the label would hide a live measurement.
        self.screens().write_text(json.dumps(row) + "\n", encoding="utf-8", newline="\n")
        current = self.check(REPO)
        self.assertEqual(1, current.returncode, current.stderr)
        self.assertIn("a current measurement is never history", current.stderr)

    def file(self, repository: str, stub: str, *args: str) -> None:
        filed = self.run_stage(
            REPO,
            "screen",
            "--source",
            "sourcegraph",
            "--key",
            "sample-shape",
            "--repository",
            repository,
            "--commit",
            COMMIT,
            "--path",
            "openapi.yaml",
            "--evidence-root",
            str(self.surface),
            "--timeout",
            "60",
            *args,
            env_stub=stub,
        )
        self.assertEqual(0, filed.returncode, filed.stderr)

    def test_a_pair_adoption_checks_labels_and_rescreens_at_the_pair_it_names(self) -> None:
        """Issue #865: a pair adoption names the pair it adopts before the corpus
        goldens move (`CROZIER_WITNESS_SCREEN_PAIR`, which `fern-references.py
        generate witness-screens` sets). `historical --check` then refuses the
        current screen without writing, `historical` labels it, and the candidate
        is re-screened in its ledger at that pair."""
        identity = ("--repository", "acme/shop", "--commit", COMMIT, "--path", "openapi.yaml")
        filed = self.run_stage(
            REPO,
            "screen",
            "--source",
            "sourcegraph",
            "--key",
            "sample-shape",
            *identity,
            "--evidence-root",
            str(self.surface),
            "--timeout",
            "60",
            "--disposition",
            "witness-found",
        )
        self.assertEqual(0, filed.returncode, filed.stderr)
        before = self.screens().read_bytes()
        current = self.run_stage(REPO, "historical", "--check", "--evidence-root", str(self.surface))
        self.assertEqual(0, current.returncode, current.stderr)
        self.assertNotIn("holds a screen measured at an earlier pair", current.stderr)

        cli, generator, version = self.LATER
        self.env[SCREEN.PAIR_ENV] = f"{cli}/{version}"
        stale = self.run_stage(REPO, "historical", "--check", "--evidence-root", str(self.surface))
        self.assertEqual(1, stale.returncode, stale.stderr)
        self.assertIn(f"{self.screens()} holds a screen measured at an earlier pair", stale.stderr)
        self.assertEqual(before, self.screens().read_bytes(), "--check wrote the ledger")

        labelled = self.run_stage(REPO, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(0, labelled.returncode, labelled.stderr)
        self.assertIn("labelled 1 screen(s)", labelled.stdout)
        rescreened = self.run_stage(
            REPO,
            "screen",
            "--ledger",
            str(self.screens()),
            *identity,
            "--evidence-root",
            str(self.surface),
            "--timeout",
            "60",
            "--disposition",
            "witness-found",
        )
        self.assertEqual(0, rescreened.returncode, rescreened.stderr)
        old, new = (json.loads(line) for line in self.screens().read_text(encoding="utf-8").splitlines())
        self.assertIn(SCREEN.HISTORICAL_PAIR, old)
        self.assertNotIn(SCREEN.HISTORICAL_PAIR, new)
        self.assertEqual(
            {"fern_cli": cli, "generator": generator, "generator_version": version}, new["measured"]["fern"]["pins"]
        )
        done = self.run_stage(REPO, "historical", "--check", "--evidence-root", str(self.surface))
        self.assertEqual(0, done.returncode, done.stderr)

        self.env[SCREEN.PAIR_ENV] = "9.0.0"
        malformed = self.run_stage(REPO, "historical", "--check", "--evidence-root", str(self.surface))
        self.assertEqual(1, malformed.returncode)
        self.assertIn(f"{SCREEN.PAIR_ENV}='9.0.0' is no `<fern cli>/<fern-python-sdk>` pair", malformed.stderr)

    def test_a_mixed_ledger_labels_exactly_its_earlier_pair_runs_and_keeps_every_other_line(self) -> None:
        # A row filed before the stage, with no record and no date: history already.
        pre_stage = json.dumps(
            {
                "source": "sourcegraph",
                "repository": "acme/old",
                "path": "openapi.yaml",
                "commit": COMMIT,
                "keys": ["sample-shape"],
                "license": "passed",
                "ref": "passed",
                "fern": "passed",
                "disposition": "witness-found",
            }
        )
        # Written with a CRLF ending, which labelling must leave as it is.
        self.screens().write_bytes(pre_stage.encode("utf-8") + b"\r\n")
        self.file("acme/shop", "refuse")  # Fern refused it: measured, rejected
        self.file("acme/eula", "pass")  # the licence failed: Fern never ran, no pins
        self.file("acme/declared", "generate-fail")
        # A labelled row keeps its CRLF ending; the last, with none, gains a newline.
        lines = self.screens().read_bytes().splitlines(keepends=True)
        lines[1] = lines[1].rstrip(b"\n") + b"\r\n"
        lines[3] = lines[3].rstrip(b"\n")
        self.screens().write_bytes(b"".join(lines))
        before = self.screens().read_bytes().splitlines(keepends=True)
        self.assertEqual(4, len(before))
        self.assertTrue(before[0].endswith(b"\r\n"))

        labelled = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(0, labelled.returncode, labelled.stderr)
        self.assertIn("labelled 2 screen(s)", labelled.stdout)
        after = self.screens().read_bytes().splitlines(keepends=True)
        # The pre-stage row and the row whose Fern screen never ran stay byte for byte.
        self.assertEqual((before[0], before[2]), (after[0], after[2]))
        self.assertEqual((b"\r\n", b"\n"), (after[1][-2:], after[3][-1:]))
        self.assertFalse(after[3].endswith(b"\r\n"))
        for number in (1, 3):
            row = json.loads(after[number])
            self.assertIn(SCREEN.HISTORICAL_PAIR, row)
            self.assertTrue(row["fern"].startswith(f"failed: {SCREEN.fern_label()} fern "), row["fern"])
        # Each failed run is held whole at the pair it ran at, its outcome worded at that pair.
        passing = self.check(self.later)
        self.assertEqual(0, passing.returncode, passing.stderr)

        # A label on the row whose Fern screen never ran names no pair it could be held to.
        unpinned = {**json.loads(after[2]), SCREEN.HISTORICAL_PAIR: json.loads(after[1])[SCREEN.HISTORICAL_PAIR]}
        self.screens().write_text(json.dumps(unpinned) + "\n", encoding="utf-8", newline="\n")
        refused = self.check(self.later)
        self.assertEqual(1, refused.returncode, refused.stderr)
        self.assertIn("ran no Fern screen at a pair", refused.stderr)

    def test_an_arm_search_ledger_is_labelled_and_held_under_its_own_field_names(self) -> None:
        self.file("acme/shop", "pass", "--disposition", "witness-found")
        [legacy] = [json.loads(line) for line in self.screens().read_text(encoding="utf-8").splitlines()]
        # The same measurement as an arm search files it: `licence`, under its source's directory.
        arm = self.surface / "golden-reach-witnesses" / "sourcegraph"
        shutil.copytree(self.evidence / "screens", arm / "screens")
        row = {k: v for k, v in legacy.items() if k != "license"} | {
            "licence": legacy["license"],
            "key": "sample-shape",
            "candidate": "acme/shop:openapi.yaml",
        }
        (arm / "screens.jsonl").write_text(json.dumps(row, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
        labelled = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(0, labelled.returncode, labelled.stderr)
        self.assertIn("labelled 2 screen(s)", labelled.stdout)
        [after] = [json.loads(line) for line in (arm / "screens.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(row, {k: v for k, v in after.items() if k != SCREEN.HISTORICAL_PAIR})
        # Its `licence` field is the one held to the measured outcome.
        (arm / "screens.jsonl").write_text(
            json.dumps({**row, "licence": "failed: stated"}, sort_keys=True) + "\n", encoding="utf-8", newline="\n"
        )
        refused = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(1, refused.returncode, refused.stderr)
        self.assertIn("its licence 'failed: stated' is not the measured licence outcome", refused.stderr)

    def test_a_numbered_ledger_part_is_labelled_as_the_index_reads_it(self) -> None:
        self.file("acme/shop", "pass", "--disposition", "witness-found")
        filed = self.screens().read_bytes()
        # The row moves to the ledger's first numbered part; its own file holds a pre-stage row.
        part = self.evidence / "screens.001.jsonl"
        part.write_bytes(filed)
        self.screens().write_text(
            json.dumps(
                {
                    "source": "sourcegraph",
                    "repository": "acme/old",
                    "path": "openapi.yaml",
                    "commit": COMMIT,
                    "keys": ["sample-shape"],
                    "license": "passed",
                    "ref": "passed",
                    "fern": "passed",
                    "disposition": "witness-found",
                }
            )
            + "\n",
            encoding="utf-8",
            newline="\n",
        )
        refused = self.check(self.later)
        self.assertEqual(1, refused.returncode, refused.stderr)
        labelled = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(0, labelled.returncode, labelled.stderr)
        self.assertIn("labelled 1 screen(s)", labelled.stdout)
        self.assertIn(SCREEN.HISTORICAL_PAIR, json.loads(part.read_text(encoding="utf-8")))
        passing = self.check(self.later)
        self.assertEqual(0, passing.returncode, passing.stderr)

    def test_historical_refuses_a_root_or_a_line_it_cannot_read_and_writes_nothing(self) -> None:
        missing = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface / "absent"))
        self.assertEqual(1, missing.returncode)
        self.assertIn("is no directory", missing.stderr)
        self.file("acme/shop", "pass", "--disposition", "witness-found")
        # Sorted after the readable ledger, which owes a label: nothing is written before it fails.
        other = self.surface / "witness-search-vendor-portals"
        other.mkdir()
        for label, text in (("not JSON", "{oops\n"), ("no object", "[1, 2]\n")):
            with self.subTest(label):
                (other / "screens.jsonl").write_text(text, encoding="utf-8", newline="\n")
                before = self.screens().read_bytes()
                refused = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
                self.assertEqual(1, refused.returncode)
                self.assertIn("witness-search-vendor-portals/screens.jsonl:1 is no JSON object", refused.stderr)
                self.assertNotIn("Traceback", refused.stderr)
                self.assertEqual(before, self.screens().read_bytes())
        (other / "screens.jsonl").unlink()
        # A record no longer whole is not labelled history: its committed log is gone.
        [filed] = [json.loads(line) for line in self.screens().read_text(encoding="utf-8").splitlines()]
        log = self.evidence / filed["measured"]["fern"]["log"]
        kept = log.read_bytes()
        log.unlink()
        before = self.screens().read_bytes()
        broken = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(1, broken.returncode, broken.stderr)
        self.assertIn("which is not committed", broken.stderr)
        self.assertEqual(before, self.screens().read_bytes())
        log.write_bytes(kept)
        # A label already there is held as `--check` holds it, never passed over.
        [row] = [json.loads(line) for line in self.screens().read_text(encoding="utf-8").splitlines()]
        for label, labelled_row, message in (
            ("on the current pair", {**row, SCREEN.HISTORICAL_PAIR: "measured at some pair"}, None),
            (
                "with no record",
                {k: v for k, v in row.items() if k != "measured"} | {SCREEN.HISTORICAL_PAIR: "x"},
                "with no measured record",
            ),
        ):
            with self.subTest(label):
                self.screens().write_text(json.dumps(labelled_row) + "\n", encoding="utf-8", newline="\n")
                refused = self.run_stage(REPO, "historical", "--evidence-root", str(self.surface))
                self.assertEqual(1, refused.returncode, refused.stderr)
                self.assertIn(message or "a current measurement is never history", refused.stderr)
                self.assertNotIn("Traceback", refused.stderr)

    def test_the_index_reads_a_labelled_screen_as_history_of_its_pair(self) -> None:
        self.file("acme/shop", "pass", "--disposition", "witness-found")
        labelled = self.run_stage(self.later, "historical", "--evidence-root", str(self.surface))
        self.assertEqual(0, labelled.returncode, labelled.stderr)
        [row] = [json.loads(line) for line in self.screens().read_text(encoding="utf-8").splitlines()]
        # The rest of a legacy evidence root the index reads: each source's keys,
        # the publisher set, the declaring candidate, and a region citing the search.
        for source in ("github-code-search", "github-publisher-trees", "sourcegraph"):
            directory = self.surface / f"witness-search-{source}"
            directory.mkdir(exist_ok=True)
            (directory / "keys.json").write_text(
                json.dumps({"keys": {"sample-shape": {"selector": "schema.additionalProperties=false"}}}),
                encoding="utf-8",
                newline="\n",
            )
        (self.surface / "witness-search-github-publisher-trees" / "publisher-set.json").write_text(
            json.dumps({"publishers": []}), encoding="utf-8", newline="\n"
        )
        (self.evidence / "candidates.jsonl").write_text(
            json.dumps(
                {
                    "repository": "acme/shop",
                    "path": "openapi.yaml",
                    "commit": COMMIT,
                    "sha256": row["sha256"],
                    "source": "sourcegraph",
                    "key": "sample-shape",
                    "disposition": "declares",
                    "selector_count": 1,
                }
            )
            + "\n",
            encoding="utf-8",
            newline="\n",
        )
        region = self.surface / "schemas.md"
        region.write_text(
            "# Schemas\n\n### Witness search (exhaustive)\n\n| key | outcome | search | note |\n|---|---|---|---|\n"
            "| `sample-shape` | `witness-found` | sourcegraph: 9 candidates (9 witness-found, 0 rejected, "
            "0 outstanding, 0 not-owed) [records](witness-search-sourcegraph/records.tsv) witness "
            "`acme/shop:openapi.yaml` at `x` | kept |\n",
            encoding="utf-8",
            newline="\n",
        )
        indexed = subprocess.run(
            [
                sys.executable,
                str(self.later / "tools/witness-search/witness-search-github-index.py"),
                "--evidence-root",
                str(self.surface),
            ],
            env=self.env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=120,
        )
        self.assertEqual(0, indexed.returncode, indexed.stderr)
        records = (self.evidence / "records.tsv").read_text(encoding="utf-8")
        self.assertIn(f"historical screen: {row[SCREEN.HISTORICAL_PAIR]}", records)
        self.assertIn(
            "sourcegraph: 1 candidates (1 witness-found, 0 rejected, 0 outstanding, 0 not-owed, "
            "1 on historical screens)",
            region.read_text(encoding="utf-8"),
        )


class WindowsNewlineTests(unittest.TestCase):
    """A committed log carries the digest recorded for it under Windows' text-mode newlines."""

    def test_a_log_written_under_crlf_translation_still_carries_its_recorded_digest(self) -> None:
        opened = Path.open

        def windows_open(
            path: Path,
            mode: str = "r",
            buffering: int = -1,
            encoding: str | None = None,
            errors: str | None = None,
            newline: str | None = None,
        ):
            # Windows' text mode: an unset `newline` writes each `\n` as `\r\n`.
            if "b" not in mode and newline is None:
                newline = "\r\n"
            return opened(path, mode, buffering, encoding, errors, newline)

        with tempfile.TemporaryDirectory(prefix="witness-screen-") as directory:
            base = Path(directory)
            with unittest.mock.patch.object(Path, "open", windows_open):
                # A 404 fails the ref screen, so its log is written and no later screen runs.
                record = SCREEN.measure(
                    repository="acme/shop",
                    commit=COMMIT,
                    path="openapi.yaml",
                    fetch=lambda _url, _subject: (404, b""),
                    raw_base="http://127.0.0.1:9",
                    logs=base / "screens",
                    base=base,
                    timeout=30,
                )
            self.assertTrue(record["ref"]["outcome"].startswith("failed: HTTP 404"))
            self.assertIn(b"\n", (base / record["ref"]["log"]).read_bytes())
            self.assertEqual([], SCREEN.measured_failures(record, base))


class HistoricalRowTests(unittest.TestCase):
    """What the legacy index reads a screen row filed before the stage as."""

    ROW: ClassVar = {
        "source": "sourcegraph",
        "repository": "acme/shop",
        "path": "openapi.yaml",
        "commit": COMMIT,
        "keys": ["sample-shape"],
        "license": "passed",
        "ref": "passed",
        "fern": "passed",
        "disposition": "witness-found",
    }

    def write(self, row: dict[str, object]) -> Path:
        scratch = tempfile.TemporaryDirectory(prefix="witness-screen-history-")
        self.addCleanup(scratch.cleanup)
        path = Path(scratch.name) / "screens.jsonl"
        path.write_text(json.dumps(row) + "\n", encoding="utf-8", newline="\n")
        return path

    def test_a_row_predating_the_stage_is_read_and_labelled_historical(self) -> None:
        path = self.write({**self.ROW, "sha256": "a" * 64, "screened_at": "2026-09-29T12:54:27+00:00"})
        self.assertEqual(1, len(INDEX.jsonl(path)))
        result = INDEX.classify(
            "sourcegraph",
            "sample-shape",
            {
                "repository": "acme/shop",
                "path": "openapi.yaml",
                "commit": COMMIT,
                "sha256": "a" * 64,
                "disposition": "declares",
                "selector_count": 1,
            },
            "candidates.jsonl:7",
            INDEX.screens(path.parent),
        )
        self.assertEqual(f"candidates.jsonl:7; {INDEX.HISTORICAL_SCREEN}", result["evidence"])

    def test_an_unmeasured_row_stands_as_historical_only_when_its_date_predates_the_stage(self) -> None:
        for label, dates, refusal in (
            ("no date: the shape filed before the stage", {}, None),
            ("Z offset, before", {"screened_at": "2026-09-30T23:59:59Z"}, None),
            ("recorded_at, before", {"recorded_at": "2026-09-01T00:00:00+00:00"}, None),
            ("another offset, before in UTC", {"screened_at": "2026-10-02T01:00:00+02:00"}, None),
            ("exactly the cutover", {"screened_at": "2026-10-02T00:00:00Z"}, "after the measured stage landed"),
            ("after", {"recorded_at": "2026-10-05T00:00:00+00:00"}, "after the measured stage landed"),
            ("no offset", {"screened_at": "2026-09-01T00:00:00"}, "is no ISO 8601 instant with its offset"),
            ("malformed", {"screened_at": "last week"}, "is no ISO 8601 instant with its offset"),
            ("empty", {"screened_at": ""}, "is no ISO 8601 instant with its offset"),
        ):
            with self.subTest(label):
                path = self.write({**self.ROW, "sha256": "a" * 64, **dates})
                if refusal is None:
                    self.assertEqual(1, len(INDEX.jsonl(path)))
                    continue
                with self.assertRaises(ValueError) as refused:
                    INDEX.jsonl(path)
                self.assertIn("a screen is filed only with its measured record", str(refused.exception))
                self.assertIn(refusal, str(refused.exception))

    def test_a_row_filed_after_the_stage_without_its_record_is_refused(self) -> None:
        path = self.write({**self.ROW, "screened_at": "2026-10-03T09:00:00+00:00"})
        with self.assertRaises(ValueError) as refused:
            INDEX.jsonl(path)
        self.assertIn("a screen is filed only with its measured record", str(refused.exception))
        self.assertIn("after the measured stage landed", str(refused.exception))

    def test_the_index_cli_names_where_a_late_row_is_filed_today(self) -> None:
        root = Path(self.write({**self.ROW, "screened_at": "2026-10-03T09:00:00+00:00"}).parent)
        source = root / "witness-search-github-code-search"
        source.mkdir()
        (root / "screens.jsonl").rename(source / "screens.jsonl")
        refused = subprocess.run(
            [
                sys.executable,
                str(REPO / "tools" / "witness-search" / "witness-search-github-index.py"),
                "--check",
                "--evidence-root",
                str(root),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=REPO,
            timeout=60,
        )
        self.assertEqual(1, refused.returncode, refused.stderr)
        self.assertIn("file it through `tools/witness-search/witness_screen.py`", refused.stderr)
        self.assertTrue((REPO / "tools" / "witness-search" / "witness_screen.py").is_file())


class CommittedScreenTests(unittest.TestCase):
    """Every screen row the tree commits, read the way the two families read it."""

    def test_the_legacy_sources_are_the_ledgers_that_carry_screens(self) -> None:
        surface = REPO / "docs" / "openapi-surface"
        ledgers = {
            screens.parent.name.removeprefix("witness-search-")
            for screens in surface.glob("witness-search-*/screens.jsonl")
        }
        self.assertEqual(
            ledgers,
            set(SCREEN.LEGACY_SOURCES),
            "`screen --source` must offer exactly the legacy ledgers that file screens",
        )

    def test_every_committed_screen_is_measured_whole_or_historical(self) -> None:
        surface = REPO / "docs" / "openapi-surface"
        measured = []
        for screens in sorted(surface.glob("**/screens.jsonl")):
            # A key-scoped search files its legacy rows one level down, under
            # `witness-search-<key>/<source>/`, in the same row shape.
            legacy = screens.relative_to(surface).parts[0].startswith("witness-search-")
            fields = INDEX.SCREEN_FIELDS if legacy else {name: name for name in SCREEN.SCREENS}
            for number, line in enumerate(screens.read_text(encoding="utf-8").splitlines(), 1):
                row = json.loads(line)
                with self.subTest(screens=screens.relative_to(REPO).as_posix(), line=number):
                    self.assertEqual([], SCREEN.row_failures(row, screens.parent, fields))
                if not SCREEN.historical(row):
                    measured.append(row["measured"])
        # At least one real candidate's Fern outcome is one pinned Fern produced
        # when the stage ran: its run's exit statuses, at the corpus pins.
        cli, generator, version, _config = SCREEN.corpus_fern_pins()
        ran = [record for record in measured if isinstance(record["fern"].get("run"), dict)]
        self.assertTrue(ran, "no committed screen carries a pinned Fern run")
        for record in ran:
            self.assertEqual(
                (cli, generator, version),
                (
                    record["fern"]["pins"]["fern_cli"],
                    record["fern"]["pins"]["generator"],
                    record["fern"]["pins"]["generator_version"],
                ),
            )
            self.assertEqual(record["fern"]["outcome"], SCREEN.fern_verdict(record["fern"]["run"]))


class LicenceReadingTests(unittest.TestCase):
    """The licence reading against the rule's own enumeration, which it parses rather than copies."""

    def test_the_admissible_set_is_read_off_the_rule(self) -> None:
        families = SCREEN.admissible_families()
        rule = (REPO / "docs" / "corpus-licensing.md").read_text(encoding="utf-8")
        for family in families:
            self.assertIn(family, rule)
        self.assertIn("Apache-2.0", families)
        self.assertNotIn("other grants of that kind", " ".join(families))

    def test_every_family_the_rule_admits_is_one_the_reading_recognises(self) -> None:
        """The drift gate between the rule's enumeration and the spellings the reading knows."""
        self.assertEqual(set(SCREEN.admissible_families()), {family for family, _ in SCREEN.RECOGNISED})

    def test_each_reading(self) -> None:
        centred = (
            "                                 Apache License\n                           Version 2.0, January 2004"
        )
        for text, family in (
            ("Apache 2.0", "Apache-2.0"),
            ("Apache License\nVersion 2.0", "Apache-2.0"),
            (centred, "Apache-2.0"),
            ("GNU LESSER GENERAL PUBLIC LICENSE", "LGPL"),
            ("AGPL-3.0", "AGPL"),
            ("CC-BY-SA-4.0", "CC-BY-SA"),
            ("CC-BY-4.0", "CC-BY"),
            ("Attribution 4.0 International\n\n=====\n\nCreative Commons Corporation", "CC-BY"),
            ("Attribution-ShareAlike 4.0 International\n\n=====\n\nCreative Commons Corporation", "CC-BY-SA"),
            ("Attribution-NoDerivatives 4.0 International\n\n=====\n\nCreative Commons Corporation", "CC-BY-ND"),
            ("Attribution-NonCommercial 4.0 International\n\n=====\n\nCreative Commons Corporation", None),
            ("Attribution-NonCommercial-ShareAlike 4.0 International", None),
            ("NOASSERTION", None),
            ("CC-BY-NC-4.0", None),
            ("AppVeyor End User License Agreement (EULA)", None),
            ("Proprietary", None),
        ):
            with self.subTest(text=text):
                self.assertEqual(family, SCREEN.recognise(text))


if __name__ == "__main__":
    unittest.main()
