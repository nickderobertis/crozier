#!/usr/bin/env python3
"""Verify, against GitHub, each candidate the population screen could not fetch at its recorded commit.

A raw fetch answering HTTP 404 at a recorded commit does not say why: the
repository may be deleted or private, or only that commit gone from it. For every
`unfetchable:` row of the named keys that a fetch refused, `verify` asks the
repository API for the repository, and where it exists, for its default branch's
head commit; it then asks the paced raw lane for the document at the recorded
commit again and at that head. Each distinct document gets a line of
`verifications.jsonl`, naming every answer and the `Reach` they give:

* `repository-not-found`: the repository API answers 404;
* `document-gone`: the repository exists, and neither commit holds the document;
* `recovered`: one of the two commits answered its bytes, which are kept in the
  host store under their SHA-256 and pinned at the commit they were read at.

Any other answer (a server error, a refusal) decides nothing: the document is left
unverified, and a later run asks again. The run is resumable: a document with a
line is not asked twice, and one a later run names another key for gets a further
line, giving that key the answers already recorded. Every REST call goes through `rate_limit_guard.py`, and
the answers are read live rather than from the shared response cache, whose stored
answer may predate a deletion.

Exit status: 0 when every document asked for has its line; 1 when some answer
decided nothing or an input is malformed; 2 on a usage error.
"""

from __future__ import annotations

import argparse
import http.client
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
from typing import Any, NamedTuple, Protocol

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


class Acquirer(Protocol):
    """The guarded lanes `verify` asks: `witness-search-github.py`'s `Acquirer`, loaded by path."""

    raw_github_url: str

    def github_json(self, bucket: str, path: str) -> tuple[int, object, http.client.HTTPMessage]: ...

    def raw_github_get(self, url: str, key: str, subject: str) -> tuple[int, bytes]: ...


class Repository(NamedTuple):
    """A repository as GitHub answers it now; every name is `-` where it answers not found."""

    status: int
    full_name: str
    default_branch: str
    head: str  # the default branch's head commit, or `-` where it names none


class Answers(NamedTuple):
    """`Verification`'s answer fields, as `verify` reads them."""

    repository_status: int
    full_name: str
    default_branch: str
    head_commit: str
    recorded_commit_status: int | None
    head_status: int | None
    result: Reach
    read_at: str
    sha256: str


class Candidate(NamedTuple):
    """What the inventory lists: a document of one population, at the URL it recorded."""

    population: str
    document: str
    source: str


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

    def candidate(self) -> Candidate:
        return Candidate(self.population, self.document, self.source)

    def answers(self) -> Answers:
        return Answers(*(getattr(self, name) for name in Answers._fields))


def pinned(source: str) -> tuple[str, str, str]:
    """The repository, commit and path a commit-pinned raw URL names."""
    if failure := SCREEN.pinned_raw_failure(source):
        raise SCREEN.ScreenError(failure)
    segments = urllib.parse.urlsplit(source).path.split("/")[1:]
    return "/".join(segments[:2]), segments[2], urllib.parse.unquote("/".join(segments[3:]))


def answers_failure(row: Verification) -> str | None:
    """Why a line's answers do not give its result, or None: each status is one `verify` admits, each commit was
    asked exactly when `verify` asks it, and the bytes are pinned at the commit that answered them."""
    texts = (row.at, row.population, row.document, row.full_name, row.default_branch, row.head_commit)
    if not all(isinstance(text, str) and text for text in (*texts, row.read_at, row.sha256)):
        return "a field that must be text is not"
    if not row.keys or not set(row.keys) <= set(SCREEN.KEYS):
        return "its keys are not combination keys"
    if len(set(row.keys)) != len(row.keys):
        return "it names a key twice"
    statuses = (row.recorded_commit_status, row.head_status)
    if type(row.repository_status) is not int or not all(type(status) in (int, type(None)) for status in statuses):
        return "a status is no whole number"
    if row.repository_status == 404:
        given = (*statuses, row.head_commit, row.read_at, row.sha256, row.result)
        consistent = given == (None, None, "-", "-", "-", Reach.REPOSITORY_NOT_FOUND)
        return None if consistent else "a repository not found has no commit to ask"
    if row.repository_status != 200:
        return f"repository status {row.repository_status!r} decides nothing"
    if row.head_commit != "-" and not SCREEN.COMMIT.fullmatch(row.head_commit):
        return "its head is no commit"
    _repository, recorded, _path = pinned(row.source)
    match statuses:
        case (200, None):
            read_at = recorded
        case (404, 200) if row.head_commit != "-":
            read_at = row.head_commit
        case (404, 404) if row.head_commit != "-":
            read_at = "-"
        case (404, None) if row.head_commit == "-":
            read_at = "-"
        case _:
            return f"no run answers {statuses} for its two commits"
    if row.read_at != read_at or bool(SCREEN.SHA.fullmatch(row.sha256)) != (read_at != "-"):
        return "its bytes are not pinned at the commit that answered them"
    expected = Reach.DOCUMENT_GONE if read_at == "-" else Reach.RECOVERED
    return None if row.result is expected else f"they give {expected.value!r}"


def read_verifications(path: Path) -> list[Verification]:
    """Each verified candidate, a later line's keys joined to its first; refuses a line that names no candidate or
    no known key, whose answers disagree, or that repeats a key or changes the answers of an earlier line."""
    if not path.is_file():
        return []
    out: dict[Candidate, Verification] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        row = json.loads(line)
        if not isinstance(row, dict) or set(row) != set(Verification._fields):
            raise SCREEN.ScreenError(f"{path}:{number} is no record carrying {', '.join(Verification._fields)}")
        if not isinstance(row["source"], str) or not isinstance(row["keys"], list):
            raise SCREEN.ScreenError(f"{path}:{number}: its source is no text or its keys no list")
        if not all(isinstance(key, str) for key in row["keys"]):
            raise SCREEN.ScreenError(f"{path}:{number}: a key is no text")
        if not isinstance(row["result"], str) or row["result"] not in {reach.value for reach in Reach}:
            raise SCREEN.ScreenError(f"{path}:{number}: result {row['result']!r} is none of {', '.join(Reach)}")
        fields: dict[str, Any] = {**row, "keys": tuple(row["keys"]), "result": Reach(row["result"])}
        found = Verification(**fields)
        pinned(found.source)
        if failure := answers_failure(found):
            raise SCREEN.ScreenError(f"{path}:{number}: its answers do not give {found.result.value!r}: {failure}")
        first = out.setdefault(found.candidate(), found)
        if first is found:
            continue
        if set(first.keys) & set(found.keys):
            raise SCREEN.ScreenError(f"{path}:{number} verifies {found.document} a second time")
        if first._replace(at=found.at, keys=found.keys) != found:
            raise SCREEN.ScreenError(f"{path}:{number} gives {found.document} other answers than its first line")
        out[found.candidate()] = first._replace(keys=tuple(sorted({*first.keys, *found.keys})))
    return list(out.values())


def refused_candidates(table: Path, keys: list[str]) -> dict[Candidate, list[str]]:
    """Each candidate a fetch refused, with the asked keys whose inventory lists it."""
    found: dict[Candidate, list[str]] = {}
    for row in SCREEN.read_screen(table):
        if row.key in keys and row.status.startswith("unfetchable:") and REFUSED.search(row.status):
            found.setdefault(Candidate(row.population, row.document, row.source), []).append(row.key)
    return found


def decided(status: int, what: str, *admitted: int) -> int:
    if status not in admitted:
        raise Undecided(f"{what} answered HTTP {status}, which says nothing about whether it is there")
    return status


def named(payload: object, field: str, what: str) -> str:
    """A text field of one GitHub answer; an answer without it decides nothing."""
    value = payload.get(field) if isinstance(payload, dict) else None
    if not isinstance(value, str) or not value:
        raise Undecided(f"{what} answered no {field}")
    return value


def repository_state(acquirer: Acquirer, repository: str) -> Repository:
    """What GitHub answers now for one repository, and for its default branch's head where it exists."""
    quoted = urllib.parse.quote(repository, safe="/")
    # llmlint: ignore[async_typed_clients_at_boundaries] AGENTS.md keeps the witness tooling stdlib-only and synchronous so it runs installless; the quota guard paces these one request at a time, so an async client would not verify the plan any faster.
    status, payload, _headers = acquirer.github_json("core", f"/repos/{quoted}")
    if decided(status, f"repository {repository}", 200, 404) == 404:
        return Repository(404, "-", "-", "-")
    full_name, branch = named(payload, "full_name", repository), named(payload, "default_branch", repository)
    # llmlint: ignore[async_typed_clients_at_boundaries] AGENTS.md keeps the witness tooling stdlib-only and synchronous so it runs installless; this read needs the default branch the one before it answered, so nothing here could run concurrently.
    asked, answer, _headers = acquirer.github_json(
        "core", f"/repos/{quoted}/commits/{urllib.parse.quote(branch, safe='')}"
    )
    # 409 is an empty repository and 422 or 404 a default branch naming no commit: no head to read.
    if decided(asked, f"{repository}'s head", 200, 404, 409, 422) != 200:
        return Repository(200, full_name, branch, "-")
    head = named(answer, "sha", f"{repository}'s head")
    if not SCREEN.COMMIT.fullmatch(head):
        raise Undecided(f"{repository}'s head answered {head!r}, which is no commit")
    return Repository(200, full_name, branch, head)


def verify(acquirer: Acquirer, repositories: dict[str, Repository], source: str) -> Answers:
    """Every answer for one document; `repositories` keeps each repository's, since many share one."""
    name, commit, path = pinned(source)
    if name not in repositories:
        repositories[name] = repository_state(acquirer, name)
    repository = repositories[name]
    if repository.status == 404:
        return Answers(*repository, None, None, Reach.REPOSITORY_NOT_FOUND, "-", "-")
    answers: list[int | None] = []
    kept, read_at = "-", "-"
    for at in (commit, repository.head):
        if at == "-" or read_at != "-":
            answers.append(None)
            continue
        url = f"{acquirer.raw_github_url}/{name}/{at}/{urllib.parse.quote(path)}"
        # llmlint: ignore[async_typed_clients_at_boundaries] AGENTS.md keeps the witness tooling stdlib-only and synchronous so it runs installless; the raw lane is paced one request at a time, so an async client would not verify the plan any faster.
        code, data = acquirer.raw_github_get(url, "witness-populations-reachability", f"{name}:{path}")
        answers.append(decided(code, url, 200, 404))
        if code == 200:
            kept, read_at = SCREEN.store(data).name, at
    result = Reach.RECOVERED if read_at != "-" else Reach.DOCUMENT_GONE
    return Answers(*repository, answers[0], answers[1], result, read_at, kept)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--table", type=Path, default=SCREEN.TABLE, help="the screen whose refused rows are verified")
    parser.add_argument("--evidence", type=Path, default=RECORD)
    parser.add_argument("--key", action="append", required=True, choices=SCREEN.KEYS, help="repeatable")
    args = parser.parse_args(argv)
    github = _load("witness_populations_github", Path(__file__).with_name("witness-search-github.py"))
    ledger = args.evidence / VERIFICATIONS
    try:
        done = {row.candidate(): row for row in read_verifications(ledger)}
        listed = refused_candidates(args.table, args.key)
        settled = {name: set(done[name].keys) if name in done else set() for name in listed}
        owed = {
            name: left for name, keys in listed.items() if (left := [key for key in keys if key not in settled[name]])
        }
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
        repositories: dict[str, Repository] = {}
        for number, (candidate, keys) in enumerate(sorted(owed.items()), 1):
            try:
                known = done.get(candidate)
                answers = known.answers() if known else verify(acquirer, repositories, candidate.source)
            except (Undecided, OSError, github.SearchStopped, github.SecondaryLimit) as error:
                undecided.append(f"{candidate.document}: {error}")
                continue
            acquirer.write(VERIFICATIONS, {**candidate._asdict(), "keys": keys, **answers._asdict()})
            tally[answers.result] += 1
            if number % 50 == 0:
                print(f"witness-populations-reachability: {number}/{len(owed)} {dict(tally)}", flush=True)
    print(f"witness-populations-reachability: {len(done)} already verified, {len(owed)} settled: {dict(tally)}")
    for line in undecided:
        print(f"witness-populations-reachability: undecided: {line}; run again to ask it again", file=sys.stderr)
    return 1 if undecided else 0


if __name__ == "__main__":
    sys.exit(main())
