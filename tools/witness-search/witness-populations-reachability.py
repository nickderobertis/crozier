#!/usr/bin/env python3
"""Verify, against GitHub, each candidate the population screen could not fetch at its recorded commit.

A raw fetch answering HTTP 404 at a recorded commit does not say why: the
repository may be deleted or private, or only that commit gone from it. For every
`unfetchable:` row of the named keys that a fetch refused, `verify` asks the
repository API for the repository, and where it exists, for its default branch's
head commit; it then asks the paced raw lane for the document at the recorded
commit again and at that head. Each distinct document gets one line of
`verifications.jsonl`, naming every answer and the `Reach` they give:

* `repository-not-found`: the repository API answers 404;
* `document-gone`: the repository exists, and neither commit holds the document;
* `recovered`: one of the two commits answered its bytes, which are kept in the
  host store under their SHA-256 and pinned at the commit they were read at.

Any other answer (a server error, a refusal) decides nothing: the document is left
unverified, and a later run asks again. The run is resumable: a document with a
line is not asked twice. Every REST call goes through `rate_limit_guard.py`, and
the answers are read live rather than from the shared response cache, whose stored
answer may predate a deletion.

Exit status: 0 when every document asked for has its line; 1 when some answer
decided nothing or an input is malformed; 2 on a usage error.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
import tempfile
import urllib.parse
from collections import Counter
from enum import StrEnum
from pathlib import Path
from types import ModuleType
from typing import Any, NamedTuple

REPO = Path(__file__).resolve().parents[2]


def _load(name: str, path: Path) -> ModuleType:
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"witness-populations-reachability: cannot load {path}; restore it from git")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


SCREEN = _load("witness_populations_population_screen", Path(__file__).with_name("population_screen.py"))
GUARD = _load("rate_limit_guard", Path(__file__).with_name("rate_limit_guard.py"))
RECORD = SCREEN.RECORD / "reachability"
VERIFICATIONS = "verifications.jsonl"
# The `unfetchable:` rows a fetch refused; bytes that were had but do not parse are not in question.
REFUSED = re.compile(r"\bHTTP 404\b")


class Reach(StrEnum):
    """What the answers say of one candidate's document."""

    REPOSITORY_NOT_FOUND = "repository-not-found"
    DOCUMENT_GONE = "document-gone"
    RECOVERED = "recovered"


class Undecided(RuntimeError):
    """An answer that says nothing either way about the document."""


class Verification(NamedTuple):
    """One line of `verifications.jsonl`: a candidate, every answer read for it, and what they give."""

    at: str
    population: str  # the candidate's `population` cell, `authored` included
    document: str
    source: str  # the commit-pinned raw URL the inventory recorded
    keys: tuple[str, ...]  # the keys whose inventory listed it unfetchable
    repository_status: int
    full_name: str  # the repository's name now (GitHub follows a rename), or `-` where it answers not found
    default_branch: str
    head_commit: str
    recorded_commit_status: int | None  # None where the repository is gone and no commit was asked
    head_status: int | None
    result: Reach
    read_at: str  # the commit the recovered bytes were read at, or `-`
    sha256: str  # those bytes' digest, or `-`


def pinned(source: str) -> tuple[str, str, str]:
    """The repository, commit and path a commit-pinned raw URL names."""
    if failure := SCREEN.pinned_raw_failure(source):
        raise SCREEN.ScreenError(failure)
    segments = urllib.parse.urlsplit(source).path.split("/")[1:]
    return "/".join(segments[:2]), segments[2], urllib.parse.unquote("/".join(segments[3:]))


def read_verifications(path: Path) -> list[Verification]:
    """The ledger's lines, refusing one that names no candidate, no known key or answers that disagree."""
    if not path.is_file():
        return []
    out: list[Verification] = []
    seen: set[tuple[str, str, str]] = set()
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        row = json.loads(line)
        if not isinstance(row, dict) or set(row) != set(Verification._fields):
            raise SCREEN.ScreenError(f"{path}:{number} is no record carrying {', '.join(Verification._fields)}")
        if row["result"] not in {reach.value for reach in Reach}:
            raise SCREEN.ScreenError(f"{path}:{number}: result {row['result']!r} is none of {', '.join(Reach)}")
        fields: dict[str, Any] = {**row, "keys": tuple(row["keys"]), "result": Reach(row["result"])}
        found = Verification(**fields)
        pinned(found.source)
        gone = found.repository_status == 404
        read = 200 in (found.recorded_commit_status, found.head_status)
        expected = Reach.REPOSITORY_NOT_FOUND if gone else Reach.RECOVERED if read else Reach.DOCUMENT_GONE
        if (
            found.result is not expected
            or not found.keys
            or not set(found.keys) <= set(SCREEN.KEYS)
            or read != bool(SCREEN.SHA.fullmatch(found.sha256))
            or read != bool(SCREEN.COMMIT.fullmatch(found.read_at))
        ):
            raise SCREEN.ScreenError(f"{path}:{number}: its answers do not give {found.result.value!r} for its keys")
        candidate = (found.population, found.document, found.source)
        if candidate in seen:
            raise SCREEN.ScreenError(f"{path}:{number} verifies {found.document} a second time")
        seen.add(candidate)
        out.append(found)
    return out


def refused_candidates(table: Path, keys: list[str]) -> dict[tuple[str, str, str], list[str]]:
    """Each `(population, document, source)` a fetch refused, with the asked keys whose inventory lists it."""
    found: dict[tuple[str, str, str], list[str]] = {}
    for row in SCREEN.read_screen(table):
        if row.key in keys and row.status.startswith("unfetchable:") and REFUSED.search(row.status):
            found.setdefault((row.population, row.document, row.source), []).append(row.key)
    return found


def decided(status: int, what: str, *admitted: int) -> int:
    if status not in admitted:
        raise Undecided(f"{what} answered HTTP {status}, which says nothing about whether it is there")
    return status


def verify(acquirer: Any, repositories: dict[str, tuple[int, Any]], source: str) -> dict[str, Any]:
    """Every answer for one document; `repositories` keeps each repository's, since many share one."""
    repository, commit, path = pinned(source)
    quoted = urllib.parse.quote(repository, safe="/")
    if repository not in repositories:
        # llmlint: ignore[async_typed_clients_at_boundaries] AGENTS.md keeps the witness tooling stdlib-only and synchronous so it runs installless; the quota guard paces these one request at a time, so an async client would not verify the plan any faster.
        status, payload, _headers = acquirer.github_json("core", f"/repos/{quoted}")
        decided(status, f"repository {repository}", 200, 404)
        head = ""
        if status == 200:
            branch = payload["default_branch"]
            # llmlint: ignore[async_typed_clients_at_boundaries] AGENTS.md keeps the witness tooling stdlib-only and synchronous so it runs installless; this read needs the default branch the one before it answered, so nothing here could run concurrently.
            asked, answer, _headers = acquirer.github_json(
                "core", f"/repos/{quoted}/commits/{urllib.parse.quote(branch, safe='')}"
            )
            # 409 is an empty repository and 422 or 404 a default branch naming no commit: no head to read.
            head = answer["sha"] if decided(asked, f"{repository}'s head", 200, 404, 409, 422) == 200 else "-"
        repositories[repository] = (status, {**payload, "head": head} if status == 200 else None)
    status, payload = repositories[repository]
    if status == 404:
        return {
            "repository_status": 404,
            "full_name": "-",
            "default_branch": "-",
            "head_commit": "-",
            "recorded_commit_status": None,
            "head_status": None,
            "result": Reach.REPOSITORY_NOT_FOUND,
            "read_at": "-",
            "sha256": "-",
        }
    answers: list[int | None] = []
    kept, read_at = "-", "-"
    for at in (commit, payload["head"]):
        if at == "-" or read_at != "-":
            answers.append(None)
            continue
        url = f"{acquirer.raw_github_url}/{repository}/{at}/{urllib.parse.quote(path)}"
        # llmlint: ignore[async_typed_clients_at_boundaries] AGENTS.md keeps the witness tooling stdlib-only and synchronous so it runs installless; the raw lane is paced one request at a time, so an async client would not verify the plan any faster.
        code, data = acquirer.raw_github_get(url, "witness-populations-reachability", f"{repository}:{path}")
        answers.append(decided(code, url, 200, 404))
        if code == 200:
            kept, read_at = SCREEN.store(data).name, at
    return {
        "repository_status": status,
        "full_name": payload["full_name"],
        "default_branch": payload["default_branch"],
        "head_commit": payload["head"],
        "recorded_commit_status": answers[0],
        "head_status": answers[1],
        "result": Reach.RECOVERED if read_at != "-" else Reach.DOCUMENT_GONE,
        "read_at": read_at,
        "sha256": kept,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--table", type=Path, default=SCREEN.TABLE, help="the screen whose refused rows are verified")
    parser.add_argument("--evidence", type=Path, default=RECORD)
    parser.add_argument("--key", action="append", required=True, choices=SCREEN.KEYS, help="repeatable")
    args = parser.parse_args(argv)
    github = _load("witness_populations_github", Path(__file__).with_name("witness-search-github.py"))
    ledger = args.evidence / VERIFICATIONS
    try:
        done = {(row.population, row.document, row.source) for row in read_verifications(ledger)}
        owed = {name: keys for name, keys in refused_candidates(args.table, args.key).items() if name not in done}
    except (SCREEN.ScreenError, ValueError, TypeError) as error:
        print(f"witness-populations-reachability: {error}", file=sys.stderr)
        return 1
    tally: Counter[str] = Counter()
    undecided: list[str] = []
    with tempfile.TemporaryDirectory(prefix="witness-reachability-") as live:
        # An empty response cache for this run: each answer is GitHub's now, not one stored before a deletion.
        os.environ[GUARD.CACHE_DIR_ENV] = live
        raw = github.checked_service_url(
            os.environ.get("CROZIER_RAW_GITHUB_URL", github.RAW_GITHUB_URL),
            "CROZIER_RAW_GITHUB_URL",
            "raw.githubusercontent.com",
        )
        acquirer = github.Acquirer(args.evidence, cache=Path(live) / "acquirer", raw_github_url=raw)
        repositories: dict[str, tuple[int, Any]] = {}
        for number, ((population, document, source), keys) in enumerate(sorted(owed.items()), 1):
            try:
                answers = verify(acquirer, repositories, source)
            except (Undecided, OSError, github.SearchStopped, github.SecondaryLimit) as error:
                undecided.append(f"{document}: {error}")
                continue
            acquirer.write(
                VERIFICATIONS,
                {"population": population, "document": document, "source": source, "keys": keys, **answers},
            )
            tally[answers["result"]] += 1
            if number % 50 == 0:
                print(f"witness-populations-reachability: {number}/{len(owed)} {dict(tally)}", flush=True)
    print(f"witness-populations-reachability: {len(done)} already verified, {len(owed)} asked: {dict(tally)}")
    for line in undecided:
        print(f"witness-populations-reachability: undecided: {line}; run again to ask it again", file=sys.stderr)
    return 1 if undecided else 0


if __name__ == "__main__":
    sys.exit(main())
