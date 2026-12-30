#!/usr/bin/env python3
"""`just recorded-comparisons`: re-run every recorded comparison a stored Fern tree backs.

    recorded-comparisons.py [SHA256...] [--root DIR] [--documents DIR] [--trees DIR]
                            [--fetched DIR] [--crozier BINARY] [--workers N]

Each row of `docs/byte-match-ledger-measurements/comparisons.tsv` whose `pair_tree` is
the certified-tree store is compared again with `crozier compare`, in the row's enum
mode, against the stored tree; a SHA256 (or a prefix of one) keeps only that document's
rows. The result must be the recorded one: outcome, exit, files compared, files
differing and departures applied. Of a refusal, only the message's first line is recorded
and compared: a parser's excerpt of the document follows on lines a table cannot hold. It
runs no Fern and rewrites no record.

A document is read from the host's document store. One that is not there and whose
recorded name pins a GitHub commit is fetched once and kept under `--fetched`, as are
the files `comparison-siblings.tsv` puts beside a document; every byte read must hash
to what the record names.

crozier is built in release unless `--crozier` names a binary.

Exit status: 0 when every row has its recorded result; 1 when one differs or cannot be
compared (each named on stderr with what to do), or the record cannot be read; 2 on a
usage error.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path, PurePosixPath, PureWindowsPath
from types import ModuleType
from typing import NamedTuple, NoReturn

REPOSITORY = Path(__file__).resolve().parents[2]
RECORD = Path("docs/byte-match-ledger-measurements")
STORED = "certified-tree store"
PINNED = re.compile(r"([\w.-]+/[\w.-]+):(.+)@([0-9a-f]{40})")
SHA = re.compile(r"[0-9a-f]{64}")
COMPARE_SECONDS = 600
FETCH_SECONDS = 60
OUTCOMES = {0: "match", 3: "differs"}
REFUSES = "crozier-refuses"
# How `crozier compare` reports that crozier refused the document, and not some other failure.
REFUSAL = re.compile(r"crozier could not (?:generate|read the generator's settings): [^:]*OpenAPI document")


class Unusable(Exception):
    """Why one row could not be compared, and what to do about it."""


class Recorded(NamedTuple):
    """What a row of `comparisons.tsv` says of its comparison."""

    outcome: str
    compare_exit: str
    files_compared: str
    files_differing: str
    departures_applied: str
    # The first line of `crozier generate`'s refusal, its document written `<spec>`; empty for a comparison that ran.
    refusal: str


class Comparison(NamedTuple):
    sha256: str
    document: str
    mode: str
    recorded: Recorded

    def __str__(self) -> str:
        return f"{self.sha256[:12]} {self.mode} ({self.document})"


class Sibling(NamedTuple):
    """A file a document's relative `$ref`s name, which its comparison was taken beside."""

    sha256: str
    path: str
    url: str
    sibling_sha256: str


class Host(NamedTuple):
    """Where this host keeps what a comparison reads."""

    documents: Path
    fetched: Path
    trees: Path
    pair: tuple[str, str]
    crozier: Path


def fail(message: str) -> NoReturn:
    raise SystemExit(f"recorded-comparisons: {message}")


def load_store() -> ModuleType:
    """The certified-tree store's one reader, which another project keeps beside its writers."""
    path = REPOSITORY / "tools" / "fern-goldens" / "certified_tree.py"
    spec = importlib.util.spec_from_file_location("certified_tree", path)
    if spec is None or spec.loader is None:
        fail(f"cannot load {path}; restore it with git checkout -- {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


certified_tree = load_store()


def table(path: Path, columns: tuple[str, ...]) -> list[dict[str, str]]:
    try:
        header, *lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, ValueError) as error:
        fail(f"cannot read {path} ({error}); restore it with git checkout -- {path}")
    names = header.split("\t")
    if missing := set(columns) - set(names):
        fail(f"{path} has no column {', '.join(sorted(missing))}; restore it with git checkout -- {path}")
    if len(set(names)) != len(names):
        fail(f"{path} names a column twice in its header; restore it with git checkout -- {path}")
    rows = [line.split("\t") for line in lines]
    for number, cells in enumerate(rows, 2):
        if len(cells) != len(names):
            fail(f"{path}:{number} has {len(cells)} cells, not {len(names)}; restore it with git checkout -- {path}")
    return [dict(zip(names, cells, strict=True)) for cells in rows]


def comparisons(root: Path) -> list[Comparison]:
    path, found = root / RECORD / "comparisons.tsv", []
    measured = ("outcome", "compare_exit", "files_compared", "files_differing", "departures_applied")
    for row in table(path, ("sha256", "document", "mode", "pair_tree", "detail", *measured)):
        if row["pair_tree"] != STORED:
            continue
        if not SHA.fullmatch(row["sha256"]) or row["mode"] not in {*certified_tree.EnumMode}:
            fail(f"{path} holds a row with no SHA-256 or no enum mode: {row['sha256']} {row['mode']}")
        refusal = row["detail"].partition("; siblings:")[0] if row["outcome"] == REFUSES else ""
        recorded = Recorded(*(row[name] for name in measured), refusal=refusal)
        found.append(Comparison(row["sha256"], row["document"], row["mode"], recorded))
    return found


def siblings(root: Path) -> list[Sibling]:
    path = root / RECORD / "comparison-siblings.tsv"
    found = [Sibling(*(row[name] for name in Sibling._fields)) for row in table(path, Sibling._fields)]
    for sibling in found:
        # Read as Windows reads it too: there a drive or a backslash also leaves the directory.
        posix, windows = PurePosixPath(sibling.path), PureWindowsPath(sibling.path)
        outside = not posix.parts or posix.is_absolute() or windows.anchor or ".." in windows.parts
        if outside or not SHA.fullmatch(sibling.sibling_sha256):
            fail(f"{path}: {sibling.path} needs a path under its document's directory and a SHA-256")
    return found


def stored_bytes(digest: str, url: str | None, host: Host) -> bytes:
    """The bytes hashing to `digest`: from a store, or fetched from `url` and kept."""
    for path in (host.documents / digest, host.fetched / digest):
        if path.is_file():
            body = path.read_bytes()
            if hashlib.sha256(body).hexdigest() != digest:
                raise Unusable(f"{path} does not hold the document it is named for; move it aside and re-run")
            return body
    if url is None:
        raise Unusable(f"its document is not at {host.documents / digest} and its record pins no commit to fetch")
    try:
        # llmlint: ignore[async_typed_clients_at_boundaries] AGENTS.md keeps this tooling stdlib-only and synchronous so it runs installless; this is one plain read of a pinned file, checked by its SHA-256.
        with urllib.request.urlopen(url, timeout=FETCH_SECONDS) as response:
            body = response.read()
    except (OSError, urllib.error.URLError) as error:
        raise Unusable(f"cannot fetch {url} ({error}); restore access to it and re-run") from error
    if hashlib.sha256(body).hexdigest() != digest:
        raise Unusable(f"{url} no longer serves the recorded {digest}; put those bytes at {host.documents / digest}")
    host.fetched.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=host.fetched, delete=False) as part:
        part.write(body)
    Path(part.name).replace(host.fetched / digest)
    return body


def pinned_url(document: str) -> str | None:
    pinned = PINNED.fullmatch(document)
    if not pinned:
        return None
    repository, path, commit = pinned.groups()
    return f"https://raw.githubusercontent.com/{repository}/{commit}/{urllib.parse.quote(path)}"


def compare(row: Comparison, beside: list[Sibling], host: Host) -> Recorded:
    """The row's comparison, taken outside any checkout so no repository setting reaches it."""
    with tempfile.TemporaryDirectory(prefix="crozier-recorded-comparisons-") as directory:
        scratch = Path(directory)
        document = scratch / ("openapi.json" if ".json" in PurePosixPath(row.document).name else "openapi.yaml")
        document.write_bytes(stored_bytes(row.sha256, pinned_url(row.document), host))
        mode = certified_tree.EnumMode(row.mode)
        try:
            entry = certified_tree.find(document, *host.pair, mode, host.trees)
        except certified_tree.RefusedTree as error:
            raise Unusable(f"its stored Fern tree is refused: {error}") from error
        if entry is None:
            key = certified_tree.Key(*host.pair, row.sha256, mode).entry(host.trees)
            raise Unusable(f"no stored Fern tree at {key}; restore that entry of the certified-tree store")
        for sibling in beside:
            path = scratch / sibling.path
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(stored_bytes(sibling.sibling_sha256, sibling.url, host))
        # A stored tree a runtime check imported holds bytecode Fern never wrote.
        shutil.copytree(entry / "tree", scratch / "fern", ignore=shutil.ignore_patterns("__pycache__"))
        config = {
            "spec": document.name,
            "package-name": "fern",
            "project-name": "default_package_name",
            "generators": {"python": {"enum-type": row.mode}},
            "reference": {"command": 'cp -R fern/. "$CROZIER_REFERENCE_OUTPUT"'},
        }
        # JSON is YAML, so no path or name needs a second quoting rule.
        (scratch / "crozier.yml").write_text(json.dumps(config), encoding="utf-8")
        environment = {name: value for name, value in os.environ.items() if not name.startswith("CROZIER_")}

        def crozier(*arguments: str) -> subprocess.CompletedProcess[str]:
            return subprocess.run(
                [str(host.crozier), *arguments],
                cwd=scratch,
                env=environment,
                capture_output=True,
                text=True,
                timeout=COMPARE_SECONDS,
            )

        try:
            run = crozier("compare", "crozier.yml", "--json", "report.json")
            taken = result(run.returncode, json.loads((scratch / "report.json").read_text(encoding="utf-8")))
            if taken.outcome != REFUSES:
                return taken
            # The record holds the line `generate` prints; `compare` may stop at an earlier fault of the document.
            refused = crozier("generate", "--output", "sdk").stderr.strip().partition("\n")[0].rstrip()
        except subprocess.TimeoutExpired as error:
            raise Unusable(f"crozier did not finish in {COMPARE_SECONDS} s") from error
        except (OSError, ValueError) as error:
            raise Unusable(f"crozier compare wrote no report ({error})") from error
        return taken._replace(refusal=refused.replace(document.name, "<spec>"))


def result(status: int, report: object) -> Recorded:
    """A comparison in the record's own terms."""
    match report:
        case {"results": [{"comparison": None, "reason": str(reason)}]}:
            if not REFUSAL.match(reason):
                raise Unusable(f"crozier compare could not check it: {reason}")
            return Recorded(REFUSES, str(status), "", "0", "0", "")
        case {
            "results": [
                {
                    "comparison": {
                        "files_compared": int(files),
                        "differing": [*differing],
                        "only_in_reference": [*missing],
                        "only_in_crozier": [*extra],
                        "departures": [*departures],
                    }
                }
            ]
        }:
            counts = files, len(differing) + len(missing) + len(extra), len(departures)
            return Recorded(OUTCOMES.get(status, f"exit {status}"), str(status), *map(str, counts), refusal="")
    raise Unusable("crozier compare's report is not the shape docs/compare.md describes; fix `result` to read it")


def release_build() -> Path:
    built = subprocess.run(
        ["cargo", "build", "--release", "--locked", "-p", "crozier", "--bin", "crozier"], cwd=REPOSITORY, text=True
    )
    if built.returncode != 0:
        fail("crozier did not build (above); fix the build, then re-run just recorded-comparisons")
    return REPOSITORY / "target" / "release" / "crozier"


def main(argv: list[str] | None = None) -> int:
    cache = certified_tree.store_root().parent
    parser = argparse.ArgumentParser(prog="recorded-comparisons.py", description=(__doc__ or "").split("\n", 1)[0])
    parser.add_argument("documents_named", nargs="*", metavar="SHA256", help="compare only these documents")
    parser.add_argument("--root", type=Path, default=REPOSITORY, help="the tree whose record is read")
    parser.add_argument("--documents", type=Path, default=cache / "witness-populations", help="documents by SHA-256")
    parser.add_argument("--fetched", type=Path, default=cache / "spec-pool" / "documents", help="where fetches go")
    parser.add_argument("--trees", type=Path, default=certified_tree.store_root(), help="the certified-tree store")
    parser.add_argument("--crozier", type=Path, help="the binary to compare with (default: a release build)")
    parser.add_argument("--workers", type=int, default=8, help="comparisons run at once (default 8)")
    args = parser.parse_args(argv)
    if args.workers < 1:
        parser.error("--workers is at least 1")
    rows, beside = comparisons(args.root), siblings(args.root)
    for name in args.documents_named:
        if not name or not any(row.sha256.startswith(name) for row in rows):
            parser.error(f"no recorded comparison backed by a stored tree has a document {name!r}")
    if args.documents_named:
        rows = [row for row in rows if row.sha256.startswith(tuple(args.documents_named))]
    pair = certified_tree.certified_pair(REPOSITORY)
    crozier = args.crozier.resolve() if args.crozier else release_build()
    host = Host(args.documents, args.fetched, args.trees, pair, crozier)
    started = time.monotonic()

    def recheck(row: Comparison) -> str:
        """What is wrong with the row now, or nothing."""
        try:
            taken = compare(row, [sibling for sibling in beside if sibling.sha256 == row.sha256], host)
        except Unusable as error:
            return f"{row}: {error}"
        changed = [
            f"{name} {now or 'none'}, recorded {was or 'none'}"
            for name, now, was in zip(Recorded._fields, taken, row.recorded, strict=True)
            if now != was
        ]
        return f"{row}: {'; '.join(changed)}" if changed else ""

    with ThreadPoolExecutor(args.workers) as threads:
        wrong = [message for message in threads.map(recheck, rows) if message]
    seconds = time.monotonic() - started
    if wrong:
        print("\n".join(f"recorded-comparisons: {message}" for message in wrong), file=sys.stderr)
        print(
            f"recorded-comparisons: {len(wrong)} of {len(rows)} rows do not have their recorded result; fix the "
            "generator, or re-take the row as docs/byte-match-ledger-measurements/README.md describes",
            file=sys.stderr,
        )
        return 1
    outcomes = {name: sum(row.recorded.outcome == name for row in rows) for name in ("match", REFUSES)}
    said = ", ".join(f"{count} {name}" for name, count in outcomes.items())
    print(f"recorded-comparisons: all {len(rows)} rows have their recorded result ({said}) in {seconds:.0f} s")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
