#!/usr/bin/env python3
"""Acquire GitHub and Sourcegraph witness-search results through Contract C.

The search index supplies document identities. Only the surface census over the
fetched document supplies a declaration verdict. Evidence is append-only JSONL
so an interrupted search retains every answered query and outstanding result.

Exit 0 means the requested stage completed, 1 means acquisition or evidence needs
repair or resumption, and 2 means the command arguments are invalid.
"""

from __future__ import annotations

import argparse
import base64
import binascii
import csv
import datetime
import email.utils
import functools
import gzip
import hashlib
import http.client
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any, Literal

# The guard sits beside this module; callers in other projects load this file by
# path, so its directory is not otherwise on sys.path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rate_limit_guard import (
    CACHE_HITS_FILE,
    CALLS_FILE,
    REFUSAL_STATUSES,
    WAITS_FILE,
    RateLimitGuard,
    SecondaryLimit,
    cache_lookup,
    cache_store,
    checked_service_url,
    github_api_url,
)

REPO = Path(__file__).resolve().parents[2]
SOURCEGRAPH_URL = "https://sourcegraph.com"
RAW_GITHUB_URL = "https://raw.githubusercontent.com"
RAW_SPACING_S = 2.0
RAW_BACKOFF_BASE_S = 10.0
RAW_TRANSFER_ATTEMPT_BUDGET = 3
CODE_SEARCH_SPACING_S = 30.0
CODE_SEARCH_REFUSAL_COOLDOWN_S = 300.0
# GitHub code search serves a query's first 1,000 results, 10 pages of 100, and
# answers a later page 422; a window short of its reported count at the last
# page is truncated there as surely as one an empty page ends.
CODE_SEARCH_PAGE_CAP = 10
SOURCEGRAPH_SPACING_S = 10.0
SOURCEGRAPH_REFUSAL_COOLDOWN_S = 3600.0
# Every `acquisition_route` a ledger row records, named once: the writers here
# and in `witness-search-recensus.py` stamp these, and `Acquirer.reacquire`
# requests a row's document again by the same name.
ROUTE_PINNED_RAW_GITHUB = "pinned-raw-github"
ROUTE_SOURCEGRAPH_PACED = "sourcegraph-paced"
ROUTE_SOURCEGRAPH_MIRROR = "sourcegraph-mirror"
# The suffixes `document_name` gives a cached document, by its syntax.
DOCUMENT_SUFFIXES = (".json", ".yaml")
OPENAPI_VERSION = re.compile(r"3\.\d+\.\d+(?:[-+].*)?")
FIELD = re.compile(r"(?:schema|securityScheme|components)\.([A-Za-z$][A-Za-z0-9$]*)")
# Every `outcome` a queries.jsonl row carries, split by what it says of the
# source: it answered, up to whatever limit its index sets, or it gave no answer
# this time. `witness-search-github-index.py` reads the split from here, and a
# test holds every outcome this module writes to one side of it.
ANSWER_OUTCOMES = (
    "answered",
    "partitioned",
    "outstanding-index-truncation",
    "outstanding-index-cap",
    "outstanding-incomplete-results",
    "outstanding-index-truncation-floor",
)
NON_ANSWER_OUTCOMES = (
    "refused",
    "secondary-limiter",
    "acquisition-failure",
    "outstanding-malformed-response",
    "incomplete-stream",
)
# The index limits a code-search window can end at, and the integer fields each
# row carries: the index reads its reasons from these, and a test holds the rows
# this module writes to them.
TRUNCATION = "outstanding-index-truncation"
TRUNCATION_FLOOR = "outstanding-index-truncation-floor"
INDEX_CAP = "outstanding-index-cap"
INCOMPLETE_RESULTS = "outstanding-incomplete-results"
INDEX_LIMIT_FIELDS = {
    TRUNCATION: ("reported", "retrieved", "page"),
    TRUNCATION_FLOOR: ("reported", "retrieved", "lower", "upper", "floor"),
    INDEX_CAP: ("reported",),
    INCOMPLETE_RESULTS: (),
}
# The ledgers each call and each wait is written to, beside the guard's own.
INDEX_PACING_WAITS = "index-pacing-waits.jsonl"
RAW_CALLS = "raw-github-calls.jsonl"
RAW_WAITS = "raw-github-waits.jsonl"
CALL_LEDGERS = (CALLS_FILE, RAW_CALLS)
WAIT_LEDGERS = (WAITS_FILE, INDEX_PACING_WAITS, RAW_WAITS)
# Every call and wait log an acquisition writes into its evidence directory.
GUARD_LOGS = (*CALL_LEDGERS, *WAIT_LEDGERS)
# Fetched documents are disposable, content-addressed bytes, so by default they
# live in this gitignored cache rather than beside the tracked evidence ledgers.
# A ledger row pins its document by SHA-256 and its source by repository, path
# and commit; `Acquirer.resolve` reacquires bytes the cache lacks from there.
DEFAULT_CACHE = REPO / ".local" / "witness-search-cache"
DOCUMENT_NAMES = (
    "openapi.yaml",
    "openapi.yml",
    "openapi.json",
    "swagger.yaml",
    "swagger.json",
)


class SearchStopped(RuntimeError):
    """A refusal leaves the affected key outstanding and stops this source run."""


class MissingScope(ValueError):
    """A named publisher subtree is absent at the pinned commit."""


class EvidenceError(ValueError):
    """A recorded acquisition cannot be resumed until its ledger is repaired."""


class DigestRefused(EvidenceError):
    """Bytes offered for a ledger row do not hash to the SHA-256 the row pins."""


def document_name(data: bytes) -> str:
    """A fetched document's cache file name: its SHA-256 and a suffix for its syntax."""
    digest = hashlib.sha256(data).hexdigest()
    json_suffix, yaml_suffix = DOCUMENT_SUFFIXES
    if data.decode("utf-8-sig", "replace").lstrip().startswith(("{", "[")):
        return digest + json_suffix
    return digest + yaml_suffix


def load(name: str, path: Path) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


CENSUS = load("witness_github_census", REPO / "tools/surface-census/openapi-surface-census.py")
INDEX = load("witness_github_index", REPO / "tools/witness-search/witness-search-github-index.py")
REGION_KEYS = load("witness_github_region_keys", REPO / "tools/surface-census/witness-search-region-keys.py")
REGION_ROWS = REGION_KEYS.region_rows


def derive_keys(regions: Path) -> dict[str, dict[str, str]]:
    """Read the dispatch key set from the authoritative eight-cell rows."""
    keys = {}
    paths = sorted(regions.glob("*.md"))
    if not paths:
        raise ValueError(f"no region files under {regions}")
    # A `handwritten` row still has no real-specification witness, so it stays
    # a search target, with the selector its failed search ran on.
    tracked = REGION_KEYS.tracked_selectors(regions)
    for path in paths:
        region = path.stem
        for row in REGION_ROWS(path.read_text(encoding="utf-8")):
            key = row[0].strip("`")
            if row[3].strip("`") == "handwritten":
                if key not in tracked:
                    raise ValueError(
                        f"{region}/{key}: handwritten, and no selector in witness-search-keys.tsv; "
                        "restore that file from git, or regenerate it with "
                        "`tools/surface-census/witness-search-region-keys.py`"
                    )
                selector = tracked[key]
            elif row[3].strip("`") != "gap" or not re.search(r"\bFIXTURE\b", row[7]):
                continue
            else:
                match = re.search(r"census `([^`]+)`", " ".join(row))
                if match is None:
                    match = re.search(r"Shape read `([^`]+)`", " ".join(row))
                if match is None:
                    raise ValueError(f"{region}/{key}: no selector in its own row")
                selector = match.group(1)
            keys[key] = {
                "region": region,
                "selector": selector,
                "selector_status": ("available" if CENSUS.selector_error(selector) is None else "unavailable"),
            }
    return dict(sorted(keys.items()))


def ingredients(selector: str) -> list[str]:
    """The required field spellings visible in a selector."""
    fields = list(dict.fromkeys(FIELD.findall(selector)))
    if selector == "operation.requestBody:plain-string-map":
        fields.extend(("requestBody", "additionalProperties"))
    if selector == "securityScheme:$ref":
        fields.extend(("securitySchemes", "$ref"))
    media = re.fullmatch(r"mediaType\.([A-Za-z]+):([a-z-]+)", selector)
    if media is not None:
        # The census reads these Media Type shapes off request bodies only.
        fields.extend(("requestBody", media[1]))
        fields.extend({"allof-parent-body": ("allOf",), "deprecated-property": ("deprecated",)}.get(media[2], ()))
    for composition in ("oneOf", "anyOf"):
        if f"pointer-walk-reaches={composition}" in selector:
            fields.append(composition)
    return fields


def distinguishing_phrase(selector: str, language: str, variant: int) -> str | None:
    """A selector value makes a query specific to its branch, beyond field names."""
    yaml = language == "YAML"
    if "unnamed-segment" in selector:
        return '"/definitions/"' if variant else '"/$defs/"'
    if "undeclared-component-head" in selector:
        return '"#/components/schemas/Unknown"' if variant else '"#/components/schemas/undefined"'
    if selector == "securityScheme:$ref":
        return '"securitySchemes/"' if variant else '"#/components/securitySchemes/"'
    if "primary=array" in selector:
        return '"type: array"' if yaml else '"array"'
    if "additionalProperties=false" in selector:
        return '"additionalProperties: false"' if yaml else '"false"'
    if "!schema.properties:non-empty" in selector:
        return '"properties: {}"' if yaml else '"{}"'
    if "annotated-ref" in selector:
        term = "title" if variant else "description"
        return f'"{term}:"' if yaml else f'"\\"{term}\\""'
    if selector == "mediaType.example:nested-null-member":
        return '": null"' if yaml else '"null"'
    if "flows.password" in selector:
        return '"password:"' if yaml else '"password"'
    return None


def query_plan(selector: str) -> dict[str, list[str]]:
    """Both serializations, and every named document location, for one shape."""
    terms = ingredients(selector)
    if not terms:
        raise ValueError(f"no queryable ingredient in {selector}")
    github = []
    for index, name in enumerate(DOCUMENT_NAMES):
        language = "YAML" if name.endswith((".yaml", ".yml")) else "JSON"
        spelling = [f'"{term}:"' if language == "YAML" else f'"\\"{term}\\""' for term in terms]
        extra = distinguishing_phrase(selector, language, index % 2)
        github.append(" ".join((*spelling, *([extra] if extra else []), f"filename:{name}")))
    for index, language in enumerate(("YAML", "JSON")):
        spelling = [f'"{term}:"' if language == "YAML" else f'"\\"{term}\\""' for term in terms]
        extra = distinguishing_phrase(selector, language, index)
        github.append(
            " ".join(
                (
                    *spelling,
                    *([extra] if extra else []),
                    "path:openapi",
                    f"language:{language}",
                )
            )
        )
    sourcegraph = []
    for index, extension in enumerate((r"(yaml|yml)", "json")):
        language = "JSON" if extension == "json" else "YAML"
        spelling = [f'content:"{term}:"' if language == "YAML" else f'content:"\\"{term}\\""' for term in terms]
        extra = distinguishing_phrase(selector, language, index)
        sourcegraph.append(
            " ".join(
                (
                    rf"file:(openapi|swagger).*\.{extension}$",
                    *spelling,
                    *([f"content:{extra}"] if extra else []),
                    "count:all",
                    "type:file",
                )
            )
        )
    return {"github-code-search": github, "sourcegraph": sourcegraph}


def publisher_set(root: Path = REPO) -> list[dict[str, Any]]:
    """Prior trees, registered publishers, and publisher-owned declarer repositories."""
    wide = root / "docs/openapi-surface/witness-scrape-wide/trees.json.gz"
    with gzip.open(wide, "rt", encoding="utf-8") as stream:
        trees = json.load(stream)["trees"]
    if not isinstance(trees, list):
        raise ValueError(f"{wide}: trees must be a list")
    selected = []
    for item in trees:
        if not isinstance(item, dict):
            raise ValueError(f"{wide}: tree must be an object")
        publisher = {
            "repository": item.get("repo"),
            "commit": item.get("ref"),
            "scope": item.get("scope"),
            "derivation": "witness-scrape-wide publisher tree",
        }
        validate_publisher(publisher)
        if publisher["repository"] != "APIs-guru/openapi-directory":
            selected.append(publisher)
    corpus = root / "tests/fixtures/CORPUS.md"
    for line in corpus.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\| \d+ \|", line):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 8 or cells[2] != "github-raw" or cells[6] != "link-ok":
            continue
        url = urllib.parse.urlsplit(cells[3])
        if url.hostname != "raw.githubusercontent.com":
            continue
        parts = url.path.strip("/").split("/")
        if len(parts) != 4 or not parts[-1].startswith(("openapi.", "swagger.")):
            continue
        repository = "/".join(parts[:2])
        if "example" in repository.lower() or repository in {item["repository"] for item in selected}:
            continue
        selected.append(
            {
                "repository": repository,
                "commit": parts[2],
                "scope": "",
                "derivation": f"CORPUS.md row {cells[0]} root-level {parts[-1]}",
            }
        )
    declarers = root / "docs/openapi-surface/witness-search-github-publisher-trees/publisher-declarers.tsv"
    with declarers.open(encoding="utf-8", newline="") as stream:
        for item in csv.DictReader(stream, delimiter="\t"):
            repository = item["repository"]
            if repository in {row["repository"] for row in selected}:
                continue
            selected.append(
                {
                    "repository": repository,
                    "commit": item["commit"],
                    "scope": "",
                    "derivation": f"{item['source']} declarer: {item['ownership_evidence']}",
                }
            )
    for publisher in selected:
        validate_publisher(publisher)
    return selected


def validate_publisher(publisher: dict[str, Any]) -> None:
    """Require an API publisher and a pinned revision before any tree or raw read."""
    repository = publisher.get("repository")
    commit = publisher.get("commit")
    scope = publisher.get("scope")
    if not isinstance(repository, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise ValueError(f"invalid publisher repository: {repository!r}")
    if INDEX.excluded_repository(repository):
        raise ValueError(
            f"{repository}: excluded by the repository rule; crozier does not register "
            "specifications from this repository; use the specification publisher's repository"
        )
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-fA-F]{40}", commit):
        raise ValueError(f"{repository}: publisher commit must be a 40-hex SHA")
    if not isinstance(scope, (str, list)) or (
        isinstance(scope, list) and any(not isinstance(item, str) for item in scope)
    ):
        raise ValueError(f"{repository}: publisher scope must be a path or path list")


def publisher_file_rows(path: Path) -> list[dict[str, Any]]:
    try:
        publishers = json.loads(path.read_text(encoding="utf-8"))["publishers"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise ValueError(f"--publisher-file cannot be read: {error}") from error
    if not isinstance(publishers, list) or any(not isinstance(row, dict) for row in publishers):
        raise ValueError("--publisher-file must contain publisher objects")
    for publisher in publishers:
        validate_publisher(publisher)
    return publishers


class Acquirer:
    """One process's guarded calls and durable, credential-free evidence."""

    def __init__(
        self,
        evidence: Path,
        *,
        cache: Path | None = None,
        github_url: str | None = None,
        sourcegraph_url: str = SOURCEGRAPH_URL,
        raw_github_url: str = RAW_GITHUB_URL,
        code_search_spacing_s: float = CODE_SEARCH_SPACING_S,
        code_search_refusal_cooldown_s: float = CODE_SEARCH_REFUSAL_COOLDOWN_S,
        sourcegraph_spacing_s: float = SOURCEGRAPH_SPACING_S,
        sourcegraph_refusal_cooldown_s: float = SOURCEGRAPH_REFUSAL_COOLDOWN_S,
        first_page_only: bool = False,
        split_truncated_floor: int | None = None,
        split_budget: int = 0,
    ) -> None:
        self.evidence = evidence
        self.invocation_id = uuid.uuid4().hex
        self.excluded_identities: dict[tuple[str, str], str] = {}
        # Breadth before depth: every planned query answers its first page, and so
        # records its count, before any one query's partitions and later pages are
        # read. A deferred window stays in the ledger and a later run resumes it.
        self.first_page_only = first_page_only
        # A window GitHub truncates (an empty page before its reported count) is
        # split by size, since a narrower window can serve results a wide one
        # withheld. It stops at a window no wider than the floor, recorded as
        # such, and after `split_budget` splits in one run, leaving the rest as
        # recorded truncations for a later run.
        self.split_truncated_floor = split_truncated_floor
        self.split_budget = split_budget
        evidence.mkdir(parents=True, exist_ok=True)
        self.cache = cache or DEFAULT_CACHE
        self.cache.mkdir(parents=True, exist_ok=True)
        self.github_url = checked_service_url(
            github_url or github_api_url(), "CROZIER_GITHUB_API_URL", "api.github.com"
        ).rstrip("/")
        self.sourcegraph_url = sourcegraph_url.rstrip("/")
        self.raw_github_url = raw_github_url.rstrip("/")
        self.raw_last_request: float | None = None
        self.extra_pacing = {
            ("github", "code_search"): (
                code_search_spacing_s,
                code_search_refusal_cooldown_s,
            ),
            ("sourcegraph", "sourcegraph"): (
                sourcegraph_spacing_s,
                sourcegraph_refusal_cooldown_s,
            ),
        }
        self.guards = {host: RateLimitGuard(host, evidence_dir=evidence) for host in ("github", "sourcegraph")}
        # One parse and one census per distinct byte string, whichever keys ask.
        self.verdicts: dict[str, tuple[str, dict[str, int] | str | None]] = {}

    def assigned_identity(self, kind: str, value: str) -> str:
        identity = (kind, value)
        if identity not in self.excluded_identities:
            self.excluded_identities[identity] = INDEX.make_opaque_identity(
                self.invocation_id, len(self.excluded_identities) + 1
            )
        return self.excluded_identities[identity]

    def opaque_record(self, value: Any) -> Any:
        """Apply the README's identity contract without changing measured outcomes."""
        if isinstance(value, list):
            return [self.opaque_record(item) for item in value]
        if not isinstance(value, dict):
            return value
        result = {field: self.opaque_record(item) for field, item in value.items()}
        repository = value.get("repository")
        if isinstance(repository, dict):
            repository = repository.get("full_name")
        path = value.get("path")
        if not isinstance(repository, str) or not isinstance(path, str):
            return result
        if INDEX.opaque_identity(path):
            INDEX.validate_opaque_values(value)
            return result
        if not INDEX.excluded_repository(repository):
            return result
        result["repository"] = INDEX.normalize_repo(repository)
        for field in ("path", *INDEX.OPAQUE_LOCATORS, "supersedes"):
            if field not in result:
                continue
            if result[field] is None:
                result.pop(field)
                continue
            kind = (
                "revision"
                if field in ("commit", "revision", "supersedes")
                else ("blob" if field in ("sha", "blob") else field)
            )
            locator = f"{INDEX.normalize_repo(repository)}:{value[field]}" if field == "path" else str(value[field])
            result[field] = self.assigned_identity(kind, locator)
        for field in ("content", "preview", "lineMatches", "textMatches", "excerpt"):
            result.pop(field, None)
        return result

    def record_excluded_candidate(
        self, source: str, key: str, selector: str, item: dict[str, Any]
    ) -> dict[str, Any] | None:
        redacted = self.opaque_record(item)
        if not INDEX.opaque_identity(redacted.get("path")):
            return None
        record = {
            "source": source,
            "key": key,
            "selector": selector,
            "repository": redacted["repository"],
            "path": redacted["path"],
            "disposition": INDEX.RAW_EXCLUDED,
        }
        for field in ("commit", "sha", "blob"):
            if field in redacted:
                record[field] = redacted[field]
        self.write("candidates.jsonl", record)
        return record

    def write(self, filename: str, record: dict[str, Any]) -> None:
        INDEX.validate_opaque_values(record)
        record = self.opaque_record(record)
        INDEX.validate_opaque_values(record)
        if filename in ("candidates.jsonl", "documents.jsonl"):
            status = record.get("disposition") or record.get("status")
            if status not in INDEX.RAW_STATUSES:
                raise ValueError(f"unknown acquisition status: {status}")
        record = {
            "at": datetime.datetime.now(datetime.UTC).isoformat(timespec="milliseconds"),
            **record,
        }
        INDEX.append_ledger(self.evidence / filename, json.dumps(record, sort_keys=True) + "\n")

    def request(
        self, host: str, bucket: str, url: str, *, accept: str | None = None
    ) -> tuple[int, bytes, http.client.HTTPMessage]:
        """Bracket one HTTP request, including a refused HTTP response."""
        guard = self.guards[host]
        headers = {"User-Agent": "crozier-witness-search"}
        if host == "github":
            headers["Accept"] = accept or "application/vnd.github+json"
            token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
            if token:
                headers["Authorization"] = f"Bearer {token}"
        else:
            headers["Accept"] = "text/event-stream"
        request = urllib.request.Request(url, headers=headers)
        if host == "github":
            # The shared response cache answers before any pacing or admission:
            # a hit makes no call and spends no quota (rate_limit_guard.py).
            cached = cache_lookup("GET", url, headers)
            if cached is not None:
                self.write(CACHE_HITS_FILE, {"host": host, "bucket": bucket, **cached.ledger()})
                return cached.status, cached.body(), cached.message()
        self.wait_for_index_pacing(host, bucket)
        guard.acquire(bucket, cost=1)
        try:
            try:
                response = urllib.request.urlopen(request, timeout=90)
            except urllib.error.HTTPError as error:
                response = error
            body = response.read()
        except BaseException as error:
            guard.record(error)
            raise
        guard.record(response)
        if host == "github":
            cache_store("GET", url, headers, response.status, response.headers, body)
        # typeshed types HTTPError.status as int | None and its headers as Message; urllib's HTTPError always
        # carries the int code and the response's http.client.HTTPMessage, as a successful response does.
        return response.status, body, response.headers  # ty: ignore[invalid-return-type]

    def wait_for_index_pacing(self, host: str, bucket: str) -> None:
        """Space index calls across process restarts and cool after refusals."""
        if (host, bucket) not in self.extra_pacing:
            return
        spacing, cooldown = self.extra_pacing[(host, bucket)]
        calls = [
            row
            for row in jsonl(self.evidence / CALLS_FILE)
            if row.get("host") == host and (row.get("bucket") or row.get("lane")) == bucket
        ]
        if not calls:
            return
        last = calls[-1]
        last_time = datetime.datetime.fromisoformat(last["at"]).timestamp()
        refusal = next(
            (
                row
                for row in reversed(calls)
                if row.get("status") in (REFUSAL_STATUSES | {403} if host == "github" else REFUSAL_STATUSES)
            ),
            None,
        )
        spacing_until = last_time + spacing
        refusal_until = datetime.datetime.fromisoformat(refusal["at"]).timestamp() + cooldown if refusal else 0.0
        deadline = max(spacing_until, refusal_until)
        duration = max(0.0, deadline - time.time())
        if duration:
            cause = "refusal-cooldown" if refusal_until >= spacing_until else "spacing"
            started = datetime.datetime.now(datetime.UTC).isoformat()
            time.sleep(duration)
            self.write(
                INDEX_PACING_WAITS,
                {
                    "host": host,
                    "bucket": bucket,
                    "cause": cause,
                    "duration_s": duration,
                    "started_at": started,
                    "last_status": last.get("status"),
                },
            )

    def github_json(self, bucket: str, path: str) -> tuple[int, Any, http.client.HTTPMessage]:
        status, body, headers = self.request("github", bucket, self.github_url + path)
        try:
            return status, json.loads(body), headers
        except json.JSONDecodeError:
            return status, {"diagnostic": body.decode("utf-8", "replace")}, headers

    def github_contents(self, path: str) -> tuple[int, bytes | None, Any]:
        """Read a contents path, including large files through its raw media type."""
        status, payload, _ = self.github_json("core", path)
        if status != 200:
            return status, None, payload
        if not isinstance(payload, dict):
            return status, None, {"diagnostic": "GitHub contents response is not an object"}
        if payload.get("encoding") == "base64":
            content = payload.get("content")
            if not isinstance(content, str):
                return status, None, {"diagnostic": "GitHub contents response lacks base64 content"}
            try:
                return status, base64.b64decode("".join(content.split()), validate=True), payload
            except binascii.Error as error:
                return status, None, {"diagnostic": f"invalid GitHub base64 content: {error}"}
        if payload.get("encoding") == "none":
            status, data, _ = self.request(
                "github",
                "core",
                self.github_url + path,
                accept="application/vnd.github.raw+json",
            )
            if status == 200:
                try:
                    maybe_metadata = json.loads(data)
                except (json.JSONDecodeError, UnicodeDecodeError):
                    maybe_metadata = None
                if not (
                    isinstance(maybe_metadata, dict)
                    and maybe_metadata.get("encoding") == "none"
                    and "download_url" in maybe_metadata
                ):
                    return (
                        status,
                        data,
                        {"raw_media_type": "application/vnd.github.raw+json"},
                    )
            return (
                status,
                None,
                {"raw_media_type_response": data.decode("utf-8", "replace")[:1000]},
            )
        return status, None, payload

    def git_tree(self, repository: str, sha: str, *, recursive: bool = False) -> dict[str, Any]:
        path = (
            "/repos/"
            + urllib.parse.quote(repository, safe="/")
            + "/git/trees/"
            + urllib.parse.quote(sha, safe="")
            + ("?recursive=1" if recursive else "")
        )
        status, payload, _ = self.github_json("core", path)
        if status != 200:
            raise SearchStopped(f"GitHub git tree {repository}@{sha}: HTTP {status}; publisher walk outstanding")
        if (
            not isinstance(payload, dict)
            or not isinstance(payload.get("tree"), list)
            or any(
                not isinstance(item, dict)
                or any(not isinstance(item.get(field), str) for field in ("path", "type", "sha"))
                for item in payload["tree"]
            )
        ):
            raise SearchStopped(
                f"GitHub git tree {repository}@{sha} returned malformed entries; publisher walk outstanding"
            )
        return payload

    def scope_sha(self, repository: str, commit: str, scope: str) -> str:
        sha = commit
        for segment in scope.split("/") if scope else ():
            entries = self.git_tree(repository, sha)["tree"]
            child = next(
                (item for item in entries if item["path"] == segment and item["type"] == "tree"),
                None,
            )
            if child is None:
                raise MissingScope(f"publisher scope {repository}@{commit}/{scope} missing {segment}")
            sha = child["sha"]
        return sha

    def scope_files(self, repository: str, commit: str, scope: str) -> list[dict[str, str]]:
        sha = self.scope_sha(repository, commit, scope)
        payload = self.git_tree(repository, sha, recursive=True)
        if not payload.get("truncated"):
            return [
                {
                    "path": "/".join(filter(None, (scope, item["path"]))),
                    "blob": item["sha"],
                }
                for item in payload["tree"]
                if item["type"] == "blob"
            ]

        def descend(tree_sha: str, prefix: str) -> list[dict[str, str]]:
            entries = self.git_tree(repository, tree_sha)["tree"]
            files = []
            for item in entries:
                path = "/".join(filter(None, (prefix, item["path"])))
                if item["type"] == "tree":
                    files.extend(descend(item["sha"], path))
                elif item["type"] == "blob":
                    files.append({"path": path, "blob": item["sha"]})
            return files

        return descend(sha, scope)

    def publisher_walk(self, publisher: dict[str, Any], keys: dict[str, dict[str, str]]) -> None:
        validate_publisher(publisher)
        repository = publisher["repository"]
        commit = publisher["commit"]
        prior = next(
            (
                row
                for row in jsonl(self.evidence / "trees.jsonl")
                if row.get("repository") == repository and row.get("commit") == commit and "paths" in row
            ),
            None,
        )
        if prior:
            paths = {item["path"]: item for item in prior["paths"]}
        else:
            scopes = publisher["scope"] if isinstance(publisher["scope"], list) else [publisher["scope"]]
            paths = {}
            missing_scopes = []
            for scope in scopes:
                try:
                    files = self.scope_files(repository, commit, scope)
                except MissingScope as error:
                    missing_scopes.append(str(error))
                    continue
                for item in files:
                    if item["path"].lower().endswith((".yaml", ".yml", ".json")):
                        paths[item["path"]] = item
            self.write(
                "trees.jsonl",
                {
                    **publisher,
                    "candidate_document_count": len(paths),
                    "missing_scopes": missing_scopes,
                    "paths": sorted(paths.values(), key=lambda x: x["path"]),
                },
            )
        recorded: dict[tuple[str, str, str], dict[str, Any]] = {}
        for row in jsonl(self.evidence / "documents.jsonl"):
            if row.get("status") not in ("acquisition-failure",):
                recorded[(row["repository"], row["path"], row["commit"])] = row
        for path, item in sorted(paths.items()):
            if (repository, path, commit) in recorded:
                self.recount_tree_document(recorded[(repository, path, commit)], keys)
                continue
            url = (
                self.raw_github_url
                + "/"
                + urllib.parse.quote(repository, safe="/")
                + "/"
                + commit
                + "/"
                + urllib.parse.quote(path, safe="/")
            )
            identity = {
                "source": "github-publisher-trees",
                "repository": repository,
                "path": path,
                "commit": commit,
                "blob": item["blob"],
                "url": url,
                "acquisition_route": ROUTE_PINNED_RAW_GITHUB,
            }
            try:
                status, data = self.raw_github_get(url, "publisher-trees", f"{repository}/{path}@{commit}")
            except OSError as error:
                self.write(
                    "documents.jsonl",
                    {
                        **identity,
                        "status": "acquisition-failure",
                        "diagnostic": f"{type(error).__name__}: {error}",
                    },
                )
                continue
            if status != 200:
                self.write(
                    "documents.jsonl",
                    {
                        **identity,
                        "status": "acquisition-failure",
                        "http_status": status,
                        "diagnostic": data.decode("utf-8", "replace")[:1000],
                    },
                )
                if status in (403, 429):
                    raise SearchStopped(f"GitHub refused publisher contents {repository}/{path}: HTTP {status}")
                continue
            result = self.census_tree_document(data, keys)
            self.write("documents.jsonl", {**identity, **result})

    def recount_tree_document(self, row: dict[str, Any], keys: dict[str, dict[str, str]]) -> None:
        """Count, over a walked document's cached bytes, the keys its census never counted.

        A key joins the search after the trees were walked; the walk read each
        document once, for the keys it had then. A readable document whose row
        lacks a key is read again at its recorded digest, through `resolve`, and
        a row carrying every key's count is appended, the recorded counts kept
        as they were. Where its source no longer serves it, or the census no
        longer reads it, nothing is written, and the index reads the uncounted
        key as outstanding for that document.
        """
        counts = row.get("selector_counts")
        if row.get("status") != "readable" or not isinstance(counts, dict):
            return
        missing = {key: value for key, value in keys.items() if key not in counts}
        digest = row.get("sha256")
        if not missing or not isinstance(digest, str):
            return
        data = self.resolve(row, "publisher-trees")
        if data is None:
            return
        result = self.census_tree_document(data, missing)
        if result.get("status") != "readable":
            return
        self.write(
            "documents.jsonl",
            {
                **{
                    field: row[field]
                    for field in ("source", "repository", "path", "commit", "blob", "url", "acquisition_route")
                    if field in row
                },
                "sha256": digest,
                "status": "readable",
                "selector_counts": {**result["selector_counts"], **counts},
                "recounted_keys": sorted(missing),
            },
        )

    def census_tree_document(self, data: bytes, keys: dict[str, dict[str, str]]) -> dict[str, Any]:
        digest = hashlib.sha256(data).hexdigest()
        path = self.cache / "documents" / document_name(data)
        path.parent.mkdir(exist_ok=True)
        if not path.exists():
            path.write_bytes(data)
        try:
            parsed = CENSUS.load_document(path)
            if not isinstance(parsed, dict) or not OPENAPI_VERSION.fullmatch(str(parsed.get("openapi", ""))):
                return {"sha256": digest, "status": "excluded-non-openapi-3"}
            counts = CENSUS.census_document(parsed)
            selected = {key: counts.get(value["selector"], 0) for key, value in keys.items()}
            return {"sha256": digest, "status": "readable", "selector_counts": selected}
        except (CENSUS.DocumentError, ValueError, UnicodeError) as error:
            return {
                "sha256": digest,
                "status": "parse-failure",
                "diagnostic": str(error),
            }

    def github_search(self, key: str, query: str) -> list[dict[str, Any]] | None:
        """Partition a large query by file size, then page every window."""
        return self._github_window(key, query, 0, None)

    def _github_window(self, key: str, query: str, lower: int, upper: int | None) -> list[dict[str, Any]] | None:
        previous = [
            row
            for row in jsonl(self.evidence / "queries.jsonl")
            if row.get("source") == "github-code-search" and row.get("key") == key and row.get("query") == query
        ]
        partition = next((row for row in previous if row.get("outcome") == "partitioned"), None)
        if partition:
            if self.first_page_only:
                return None
            found = []
            complete = True
            for child in partition["windows"]:
                part = self._github_window(key, child["query"], child["lower"], child["upper"])
                if part is None:
                    complete = False
                else:
                    found.extend(part)
            return found if complete else None
        answered = [row for row in previous if row.get("outcome") == "answered"]
        if any(
            not isinstance(row.get("result_count"), int) or not isinstance(row.get("retrieved_total"), int)
            for row in answered
        ):
            raise EvidenceError(
                f"{self.evidence / 'queries.jsonl'}: answered GitHub query {query!r} lacks integer result counts"
            )
        if answered and self.first_page_only:
            return None
        if answered and answered[0].get("result_count", 0) > 1000:
            return self._partition_window(key, query, lower, upper, answered[0]["result_count"])
        if answered and answered[-1]["retrieved_total"] >= answered[-1]["result_count"]:
            return [item for row in answered for item in row["results"]]
        if answered and (answered[-1].get("page_count") == 0 or len(answered) >= CODE_SEARCH_PAGE_CAP):
            split = self._split_truncated(
                key,
                query,
                lower,
                upper,
                answered[0]["result_count"],
                answered[-1]["retrieved_total"],
            )
            if split is not False:
                return split
            if not any(row.get("outcome") == "outstanding-index-truncation" for row in previous):
                self.write(
                    "queries.jsonl",
                    {
                        "source": "github-code-search",
                        "key": key,
                        "query": query,
                        "outcome": "outstanding-index-truncation",
                        "reported": answered[-1]["result_count"],
                        "retrieved": answered[-1]["retrieved_total"],
                        "page": answered[-1]["page"],
                    },
                )
            return None
        found = [item for row in answered for item in row["results"]]
        page = len(answered) + 1
        while True:
            path = "/search/code?" + urllib.parse.urlencode({"q": query, "per_page": 100, "page": page})
            try:
                status, payload, _ = self.github_json("code_search", path)
            except OSError as error:
                self.write(
                    "queries.jsonl",
                    {
                        "source": "github-code-search",
                        "key": key,
                        "query": query,
                        "page": page,
                        "outcome": "acquisition-failure",
                        "diagnostic": f"{type(error).__name__}: {error}",
                    },
                )
                raise SearchStopped(
                    f"GitHub code search transport failed for {query!r} page {page}: {error}"
                ) from error
            except SecondaryLimit as error:
                self.write(
                    "queries.jsonl",
                    {
                        "source": "github-code-search",
                        "key": key,
                        "query": query,
                        "page": page,
                        "outcome": "secondary-limiter",
                        "diagnostic": str(error),
                    },
                )
                raise SearchStopped(str(error)) from error
            if status != 200:
                self.write(
                    "queries.jsonl",
                    {
                        "source": "github-code-search",
                        "key": key,
                        "query": query,
                        "page": page,
                        "outcome": "refused",
                        "status": status,
                        "diagnostic": payload,
                    },
                )
                raise SearchStopped(f"GitHub refused {query!r} page {page}: HTTP {status}; key {key} outstanding")
            if (
                not isinstance(payload, dict)
                or not isinstance(payload.get("total_count"), int)
                or not isinstance(payload.get("items"), list)
                or any(
                    not isinstance(item, dict)
                    or not isinstance(item.get("repository"), dict)
                    or not isinstance(item["repository"].get("full_name"), str)
                    or any(not isinstance(item.get(field), str) for field in ("path", "sha", "url"))
                    for item in payload["items"]
                )
            ):
                self.write(
                    "queries.jsonl",
                    {
                        "source": "github-code-search",
                        "key": key,
                        "query": query,
                        "page": page,
                        "outcome": "outstanding-malformed-response",
                        "diagnostic": "GitHub search response lacks a valid total_count or item identity",
                    },
                )
                raise SearchStopped(f"GitHub search returned malformed results for {query!r} page {page}")
            items = payload.get("items", [])
            total = payload.get("total_count", 0)
            if page == 1 and total > 1000:
                return self._partition_window(key, query, lower, upper, total)
            found.extend(items)
            self.write(
                "queries.jsonl",
                {
                    "source": "github-code-search",
                    "key": key,
                    "query": query,
                    "page": page,
                    "outcome": "answered",
                    "result_count": total,
                    "page_count": len(items),
                    "retrieved_total": len(found),
                    "incomplete_results": payload.get("incomplete_results", False),
                    "results": [
                        {
                            "repository": x["repository"]["full_name"],
                            "path": x["path"],
                            "sha": x["sha"],
                            "url": x["url"],
                            "commit": urllib.parse.parse_qs(urllib.parse.urlsplit(x["url"]).query).get("ref", [None])[
                                0
                            ],
                        }
                        for x in items
                    ],
                },
            )
            if payload.get("incomplete_results"):
                self.write(
                    "queries.jsonl",
                    {
                        "source": "github-code-search",
                        "key": key,
                        "query": query,
                        "outcome": "outstanding-incomplete-results",
                    },
                )
                return None
            if len(found) >= total:
                return found
            if self.first_page_only:
                return None
            if not items or page >= CODE_SEARCH_PAGE_CAP:
                self.write(
                    "queries.jsonl",
                    {
                        "source": "github-code-search",
                        "key": key,
                        "query": query,
                        "outcome": "outstanding-index-truncation",
                        "reported": total,
                        "retrieved": len(found),
                        "page": page,
                    },
                )
                split = self._split_truncated(key, query, lower, upper, total, len(found))
                return None if split is False else split
            page += 1

    def _split_truncated(
        self,
        key: str,
        query: str,
        lower: int,
        upper: int | None,
        reported: int,
        retrieved: int,
    ) -> list[dict[str, Any]] | None | Literal[False]:
        """Split a truncated window by size, or say it cannot be split now.

        Returns False when splitting is off or this run's budget is spent, so the
        caller keeps the window's recorded truncation; otherwise the split's result.
        """
        if self.split_truncated_floor is None:
            return False
        if upper is not None and upper - lower + 1 <= self.split_truncated_floor:
            if not any(
                row.get("outcome") == "outstanding-index-truncation-floor"
                for row in jsonl(self.evidence / "queries.jsonl")
                if row.get("key") == key and row.get("query") == query
            ):
                self.write(
                    "queries.jsonl",
                    {
                        "source": "github-code-search",
                        "key": key,
                        "query": query,
                        "outcome": "outstanding-index-truncation-floor",
                        "reported": reported,
                        "retrieved": retrieved,
                        "lower": lower,
                        "upper": upper,
                        "floor": self.split_truncated_floor,
                    },
                )
            return None
        if self.split_budget <= 0:
            return False
        self.split_budget -= 1
        return self._partition_window(key, query, lower, upper, reported)

    def _partition_window(
        self, key: str, query: str, lower: int, upper: int | None, total: int
    ) -> list[dict[str, Any]] | None:
        if upper is not None and lower >= upper:
            self.write(
                "queries.jsonl",
                {
                    "source": "github-code-search",
                    "key": key,
                    "query": query,
                    "outcome": "outstanding-index-cap",
                    "reported": total,
                    "size": lower,
                },
            )
            return None
        midpoint = (lower + upper) // 2 if upper is not None else max(lower + 100000, lower * 2)
        base = re.sub(r" size:[^ ]+", "", query)
        windows = [
            {
                "query": base + f" size:{lower}..{midpoint - 1}",
                "lower": lower,
                "upper": midpoint - 1,
            },
            {
                "query": base + (f" size:{midpoint}..{upper}" if upper is not None else f" size:>={midpoint}"),
                "lower": midpoint,
                "upper": upper,
            },
        ]
        self.write(
            "queries.jsonl",
            {
                "source": "github-code-search",
                "key": key,
                "query": query,
                "outcome": "partitioned",
                "reported": total,
                "windows": windows,
            },
        )
        if self.first_page_only:
            return None
        return self._github_window(key, query, lower, upper)

    def sourcegraph_raw_url(self, repository: str, path: str, commit: str) -> str:
        """Sourcegraph's raw URL for a file of a repository it indexes, at one commit."""
        return (
            self.sourcegraph_url
            + "/"
            + urllib.parse.quote(repository, safe="/")
            + "/-/raw/"
            + urllib.parse.quote(path, safe="/")
            + "?"
            + urllib.parse.urlencode({"rev": commit})
        )

    def sourcegraph_search(self, key: str, query: str) -> list[dict[str, Any]] | None:
        url = self.sourcegraph_url + "/.api/search/stream?" + urllib.parse.urlencode({"v": "V3", "q": query})
        try:
            status, data = self.sourcegraph_get(url, key, query)
        except OSError as error:
            self.write(
                "queries.jsonl",
                {
                    "source": "sourcegraph",
                    "key": key,
                    "query": query,
                    "outcome": "acquisition-failure",
                    "diagnostic": f"{type(error).__name__}: {error}",
                },
            )
            raise SearchStopped(f"Sourcegraph search transport failed for {query!r}: {error}") from error
        except SecondaryLimit as error:
            self.write(
                "queries.jsonl",
                {
                    "source": "sourcegraph",
                    "key": key,
                    "query": query,
                    "outcome": "secondary-limiter",
                    "diagnostic": str(error),
                },
            )
            raise SearchStopped(str(error)) from error
        if status != 200:
            self.write(
                "queries.jsonl",
                {
                    "source": "sourcegraph",
                    "key": key,
                    "query": query,
                    "outcome": "refused",
                    "status": status,
                    "diagnostic": data.decode("utf-8", "replace")[:1000],
                },
            )
            raise SearchStopped(f"Sourcegraph refused search {query!r}: HTTP {status}; key {key} outstanding")
        events = []
        try:
            for block in data.decode("utf-8", "replace").split("\n\n"):
                event = re.search(r"^event: (.+)$", block, re.M)
                body = re.search(r"^data: (.+)$", block, re.M)
                if event and body:
                    events.append((event.group(1), json.loads(body.group(1))))
            matches = [item for name, body in events if name == "matches" for item in body]
            progress = [body for name, body in events if name == "progress"]
            if any(
                not isinstance(item, dict)
                or any(
                    not isinstance(item.get(field), str) or not item[field]
                    for field in ("repository", "path", "commit")
                )
                for item in matches
            ) or any(not isinstance(item, dict) for item in progress):
                raise ValueError("match identity or progress is malformed")
        except (ValueError, TypeError, KeyError) as error:
            self.write(
                "queries.jsonl",
                {
                    "source": "sourcegraph",
                    "key": key,
                    "query": query,
                    "outcome": "outstanding-malformed-response",
                    "diagnostic": f"{type(error).__name__}: {error}",
                },
            )
            raise SearchStopped(f"Sourcegraph returned malformed results for {query!r}: {error}") from error
        done = progress[-1] if progress else {}
        record = {
            "source": "sourcegraph",
            "key": key,
            "query": query,
            "outcome": "answered" if done.get("done") else "incomplete-stream",
            "result_count": len(matches),
            "progress": done,
            "results": [
                {
                    "repository": x.get("repository"),
                    "path": x.get("path"),
                    "commit": x.get("commit"),
                }
                for x in matches
            ],
        }
        self.write("queries.jsonl", record)
        return matches if done.get("done") else None

    def sourcegraph_get(self, url: str, key: str, subject: str) -> tuple[int, bytes]:
        """A refusal opens guard backoff; the next attempt waits for it."""
        while True:
            status, data, _ = self.request("sourcegraph", "sourcegraph", url)
            if status not in REFUSAL_STATUSES:
                return status, data
            self.write(
                "refusals.jsonl",
                {
                    "source": "sourcegraph",
                    "key": key,
                    "subject": subject,
                    "status": status,
                    "outcome": "waiting-on-guard",
                },
            )

    def sourcegraph_document(self, key: str, selector: str, item: dict[str, Any]) -> dict[str, Any]:
        excluded = self.record_excluded_candidate("sourcegraph", key, selector, item)
        if excluded is not None:
            return excluded
        repo = item.get("repository")
        path = item.get("path")
        commit = item.get("commit")
        identity = {
            "source": "sourcegraph",
            "key": key,
            "selector": selector,
            "repository": repo,
            "path": path,
            "commit": commit,
        }
        if not (
            isinstance(repo, str) and repo and isinstance(path, str) and path and isinstance(commit, str) and commit
        ):
            record = {
                **identity,
                "disposition": "acquisition-failure",
                "diagnostic": "Sourcegraph result lacks a repository, path or commit",
            }
            self.write("candidates.jsonl", record)
            return record
        github_repo = repo.removeprefix("github.com/") if repo.startswith("github.com/") else None
        raw = bool(github_repo and re.fullmatch(r"[0-9a-f]{40}", commit))
        if raw:
            url = (
                self.raw_github_url
                + "/"
                + urllib.parse.quote(github_repo, safe="/")
                + "/"
                + commit
                + "/"
                + urllib.parse.quote(path, safe="/")
            )
            identity["acquisition_route"] = ROUTE_PINNED_RAW_GITHUB
        else:
            url = self.sourcegraph_raw_url(repo, path, commit)
            identity["acquisition_route"] = ROUTE_SOURCEGRAPH_PACED
        identity["url"] = url
        try:
            if raw:
                status, data = self.raw_github_get(url, key, f"{repo}/{path}@{commit}")
            else:
                status, data = self.sourcegraph_get(url, key, f"{repo}/{path}@{commit}")
        except OSError as error:
            record = {
                **identity,
                "disposition": "acquisition-failure",
                "diagnostic": f"{type(error).__name__}: {error}",
            }
            self.write("candidates.jsonl", record)
            return record
        except SecondaryLimit as error:
            record = {
                **identity,
                "disposition": "acquisition-failure",
                "diagnostic": str(error),
            }
            self.write("candidates.jsonl", record)
            raise SearchStopped(str(error)) from error
        if status != 200:
            record = {
                **identity,
                "disposition": "acquisition-failure",
                "status": status,
                "diagnostic": data.decode("utf-8", "replace")[:1000],
            }
            self.write("candidates.jsonl", record)
            return record
        return self.classify_and_record(identity, data)

    def raw_github_get(self, url: str, key: str, subject: str) -> tuple[int, bytes]:
        """The manager-authorized exact-commit raw route has its own paced lane."""
        user_agent = {"User-Agent": "crozier-witness-search"}
        cached = cache_lookup("GET", url, user_agent)
        if cached is not None:
            # Answered by the shared response cache: no pacing and no call.
            self.write(CACHE_HITS_FILE, {"lane": "raw", "key": key, "subject": subject, "url": url, **cached.ledger()})
            return cached.status, cached.body()
        refusals = 0
        incomplete_reads = 0
        while True:
            if self.raw_last_request is not None:
                duration = self.raw_last_request + RAW_SPACING_S - time.monotonic()
                if duration > 0:
                    self._raw_wait(duration, "spacing", key, subject)
            request = urllib.request.Request(url, headers=user_agent)
            try:
                # llmlint: ignore[async_typed_clients_at_boundaries] AGENTS.md keeps the witness tooling stdlib-only and synchronous so it runs installless; the raw lane is paced one request at a time, which an async client would not speed up.
                response = urllib.request.urlopen(request, timeout=90)
            except urllib.error.HTTPError as error:
                response = error
            status = response.status
            self.raw_last_request = time.monotonic()
            try:
                data = response.read()
            except http.client.IncompleteRead as error:
                incomplete_reads += 1
                self.write(
                    RAW_CALLS,
                    {
                        "key": key,
                        "subject": subject,
                        "status": "IncompleteRead",
                        "attempt": incomplete_reads,
                        "url": url,
                        "received_bytes": len(error.partial),
                        "missing_bytes": error.expected,
                    },
                )
                if incomplete_reads >= RAW_TRANSFER_ATTEMPT_BUDGET:
                    raise OSError(
                        f"IncompleteRead after {incomplete_reads} attempts: "
                        f"received {len(error.partial)} bytes, missing {error.expected}"
                    ) from error
                self._raw_wait(
                    RAW_BACKOFF_BASE_S * 2 ** (incomplete_reads - 1),
                    "IncompleteRead backoff",
                    key,
                    subject,
                )
                continue
            # Outside the REST guard by ruling, so each download names the exact
            # commit it read and the digest of what came back.
            commit = re.search(r"/([0-9a-f]{40})/", url)
            self.write(
                RAW_CALLS,
                {
                    "key": key,
                    "subject": subject,
                    "status": status,
                    "url": url,
                    "commit": commit.group(1) if commit else None,
                    "sha256": hashlib.sha256(data).hexdigest(),
                    "bytes": len(data),
                },
            )
            if status not in (429, 503):
                cache_store("GET", url, user_agent, status, response.headers, data)
                # typeshed types HTTPError.status as int | None; urllib's HTTPError always carries the int code.
                return status, data  # ty: ignore[invalid-return-type]
            refusals += 1
            if refusals >= 5:
                raise SearchStopped(f"raw GitHub refused {subject} five times (HTTP {status})")
            retry = response.headers.get("Retry-After")
            try:
                retry_seconds = float(retry) if retry is not None else 0.0
            except ValueError:
                try:
                    stamp = email.utils.parsedate_to_datetime(retry)
                    retry_seconds = max(
                        (stamp - datetime.datetime.now(datetime.UTC)).total_seconds(),
                        0,
                    )
                except (TypeError, ValueError, OverflowError):
                    retry_seconds = 0.0
            self._raw_wait(
                max(retry_seconds, RAW_BACKOFF_BASE_S * 2 ** (refusals - 1)),
                f"HTTP {status} backoff",
                key,
                subject,
            )

    def _raw_wait(self, duration: float, cause: str, key: str, subject: str) -> None:
        started = time.monotonic()
        time.sleep(duration)
        self.write(
            RAW_WAITS,
            {
                "key": key,
                "subject": subject,
                "cause": cause,
                "duration_s": round(time.monotonic() - started, 3),
            },
        )

    def github_document(self, key: str, item: dict[str, Any], *, route: str = "contents") -> dict[str, Any]:
        """Fetch exact result content at its indexed commit, then run the census.

        `route` `contents` reads the REST contents API on the guarded `core`
        bucket; `raw` downloads the same path at the same commit SHA from
        raw.githubusercontent.com on its own paced lane, which spends no REST
        bucket and waits out a 429 or `Retry-After` rather than skipping.
        """
        excluded = self.record_excluded_candidate("github-code-search", key, item["selector"], item)
        if excluded is not None:
            return excluded
        identity = {
            "source": "github-code-search",
            "key": key,
            "selector": item["selector"],
            "repository": item["repository"]["full_name"]
            if isinstance(item["repository"], dict)
            else item["repository"],
            "path": item["path"],
            "blob": item["sha"],
            "commit": item.get("commit")
            or urllib.parse.parse_qs(urllib.parse.urlsplit(item["url"]).query).get("ref", [None])[0],
            "url": item["url"],
        }
        if route == "raw":
            commit = identity["commit"]
            if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
                record = {
                    **identity,
                    "disposition": "acquisition-failure",
                    "diagnostic": "search result names no commit SHA for an exact-commit download",
                }
                self.write("candidates.jsonl", record)
                return record
            raw_url = (
                self.raw_github_url
                + "/"
                + urllib.parse.quote(identity["repository"], safe="/")
                + "/"
                + commit
                + "/"
                + urllib.parse.quote(identity["path"], safe="/")
            )
            identity["acquisition_route"] = ROUTE_PINNED_RAW_GITHUB
            identity["raw_url"] = raw_url
            subject = f"{identity['repository']}/{identity['path']}@{commit}"
            try:
                status, data = self.raw_github_get(raw_url, key, subject)
            except OSError as error:
                record = {
                    **identity,
                    "disposition": "acquisition-failure",
                    "diagnostic": f"{type(error).__name__}: {error}",
                }
                self.write("candidates.jsonl", record)
                return record
            if status != 200:
                record = {
                    **identity,
                    "disposition": "acquisition-failure",
                    "status": status,
                    "diagnostic": data.decode("utf-8", "replace")[:1000],
                }
                self.write("candidates.jsonl", record)
                return record
            return self.classify_and_record(identity, data)
        url = item["url"]
        if not url.startswith(self.github_url + "/"):
            record = {
                **identity,
                "disposition": "acquisition-failure",
                "diagnostic": f"untrusted GitHub content URL: {url}",
            }
            self.write("candidates.jsonl", record)
            return record
        # A search result's contents URL can carry its path unescaped (a space in
        # a directory name), which urllib refuses; escape it, keeping escapes.
        path, mark, query = url[len(self.github_url) :].partition("?")
        try:
            status, data, diagnostic = self.github_contents(urllib.parse.quote(path, safe="/%") + mark + query)
        except OSError as error:
            record = {
                **identity,
                "disposition": "acquisition-failure",
                "diagnostic": f"{type(error).__name__}: {error}",
            }
            self.write("candidates.jsonl", record)
            return record
        except SecondaryLimit as error:
            record = {
                **identity,
                "disposition": "acquisition-failure",
                "diagnostic": str(error),
            }
            self.write("candidates.jsonl", record)
            raise SearchStopped(str(error)) from error
        if status != 200 or data is None:
            record = {
                **identity,
                "disposition": "acquisition-failure",
                "status": status,
                "diagnostic": diagnostic,
            }
            self.write("candidates.jsonl", record)
            if status in (403, 429):
                raise SearchStopped(
                    f"GitHub refused contents read for {identity['repository']}/{identity['path']}: HTTP {status}"
                )
            return record
        return self.classify_and_record(identity, data)

    def classify_and_record(self, identity: dict[str, Any], data: bytes) -> dict[str, Any]:
        """Cache bytes and record the selector engine's declaration verdict."""
        digest = hashlib.sha256(data).hexdigest()
        cache = self.cache / "documents"
        cache.mkdir(exist_ok=True)
        path = cache / document_name(data)
        if not path.exists():
            path.write_bytes(data)
        record = {
            **identity,
            "sha256": digest,
            "document": path.name,
        }
        verdict = self.verdicts.get(digest)
        if verdict is None:
            try:
                parsed = CENSUS.load_document(path)
                if not isinstance(parsed, dict) or not OPENAPI_VERSION.fullmatch(str(parsed.get("openapi", ""))):
                    verdict = ("excluded", None)
                else:
                    verdict = ("counts", CENSUS.census_document(parsed))
            except (CENSUS.DocumentError, ValueError, UnicodeError) as error:
                verdict = ("error", str(error))
            self.verdicts[digest] = verdict
        kind, value = verdict
        selector = identity["selector"]
        if kind == "excluded":
            record.update(disposition="excluded-non-openapi-3", selector_count=0)
        elif kind == "error":
            record.update(disposition="parse-failure", diagnostic=value)
        elif CENSUS.selector_error(selector) is not None:
            record.update(
                disposition="selector-unavailable",
                diagnostic=f"census engine does not accept {selector}",
            )
        else:
            if not isinstance(value, dict):
                raise EvidenceError(f"census verdict for sha256 {digest} carries no selector counts")
            count = value.get(selector, 0)
            record.update(
                disposition="declares" if count else "does-not-declare",
                selector_count=count,
            )
        self.write("candidates.jsonl", record)
        return record

    def resolve(self, row: dict[str, Any], key: str) -> bytes | None:
        """The bytes a ledger row pins: from the cache, or reacquired at its recorded source.

        A cached copy is used only if it hashes to the row's `sha256`. Without
        one, or over one holding other bytes, the document is requested again at
        the row's commit through the route that first read it, and its bytes are
        cached and used only if they hash to that digest too; served bytes that
        do not are refused with `DigestRefused`, never recorded under a new
        digest. None means the source answered something other than the
        document, as an acquisition records that as a failure, not a reading.
        """
        if INDEX.opaque_identity(row.get("path")):
            INDEX.candidate_name(row)
            return None
        digest = row.get("sha256")
        subject = f"{row.get('repository')}/{row.get('path')}@{row.get('commit')}"
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise EvidenceError(f"the ledger row for {subject} pins no sha256")
        documents = self.cache / "documents"
        for name in (digest + suffix for suffix in DOCUMENT_SUFFIXES):
            if (path := documents / name).is_file():
                data = path.read_bytes()
                if hashlib.sha256(data).hexdigest() == digest:
                    return data
        data = self.reacquire(row, key)
        if data is None:
            return None
        served = hashlib.sha256(data).hexdigest()
        if served != digest:
            raise DigestRefused(
                f"{subject} served sha256 {served}, not the {digest} the ledger pins; "
                "the recorded source no longer holds the recorded document; pass with --cache a cache "
                "that still holds the pinned bytes, or acquire the document again so a new row pins what is served"
            )
        documents.mkdir(parents=True, exist_ok=True)
        (documents / document_name(data)).write_bytes(data)
        return data

    def reacquire(self, row: dict[str, Any], key: str) -> bytes | None:
        """Request a ledger row's document again at the commit it records, by its route."""
        if INDEX.opaque_identity(row.get("path")):
            INDEX.candidate_name(row)
            return None
        repository = row.get("served_by") or row.get("repository")
        path = row.get("path")
        commit = row.get("commit")
        if (
            not isinstance(repository, str)
            or not isinstance(path, str)
            or not isinstance(commit, str)
            or not re.fullmatch(r"[0-9a-f]{40}", commit)
        ):
            raise EvidenceError(
                f"the ledger row for {repository}/{path}@{commit} records no repository, path "
                "and commit SHA to reacquire its document at"
            )
        subject = f"{repository}/{path}@{commit}"
        try:
            status, data = self._reacquire(
                row.get("acquisition_route"), row.get("source"), repository, path, commit, key, subject
            )
        except SecondaryLimit as error:
            raise SearchStopped(f"reacquiring {subject}: {error}") from error
        if status in (403, 429):
            raise SearchStopped(f"reacquiring {subject} was refused: HTTP {status}")
        return data if status == 200 else None

    def _reacquire(
        self, route: Any, source: Any, repository: str, path: str, commit: str, key: str, subject: str
    ) -> tuple[int, bytes | None]:
        """One request for a recorded document at its commit, by the route that first read it."""
        if route == ROUTE_PINNED_RAW_GITHUB:
            url = (
                self.raw_github_url
                + "/"
                + urllib.parse.quote(repository.removeprefix("github.com/"), safe="/")
                + "/"
                + commit
                + "/"
                + urllib.parse.quote(path, safe="/")
            )
            return self.raw_github_get(url, key, subject)
        if route == ROUTE_SOURCEGRAPH_PACED:
            return self.sourcegraph_get(self.sourcegraph_raw_url(repository, path, commit), key, subject)
        if route == ROUTE_SOURCEGRAPH_MIRROR:
            # A GitHub row read from Sourcegraph's mirror, which names it under its host.
            url = self.sourcegraph_raw_url("github.com/" + repository.removeprefix("github.com/"), path, commit)
            return self.sourcegraph_get(url, key, subject)
        if route is None and source == "github-code-search":
            status, data, _ = self.github_contents(
                f"/repos/{urllib.parse.quote(repository, safe='/')}/contents/"
                f"{urllib.parse.quote(path, safe='/')}?ref={commit}"
            )
            return status, data
        raise EvidenceError(f"the ledger row for {subject} records no acquisition route to reacquire its document by")

    def reuse(self, fetched: dict[str, Any], key: str, selector: str) -> dict[str, Any]:
        """Classify one more key over a document another key's result fetched.

        Deduplication by repository, path and revision is the one reduction the
        record admits: the bytes are read once and the census runs once, and each
        key reaching that document still carries its own selector output, or the
        same acquisition failure with the key it was recorded under.
        """
        if INDEX.opaque_identity(fetched.get("path")):
            excluded = self.record_excluded_candidate(fetched["source"], key, selector, fetched)
            # An opaque path survives opaque_record, so the candidate is always recorded as excluded.
            if excluded is not None:
                return excluded
        identity = {
            **{
                field: fetched[field]
                for field in (
                    "source",
                    "repository",
                    "path",
                    "commit",
                    "blob",
                    "url",
                    "acquisition_route",
                    "raw_url",
                )
                if field in fetched
            },
            "key": key,
            "selector": selector,
            "shared_with_key": fetched["key"],
        }
        document = fetched.get("document")
        if document is None:
            record = {
                **identity,
                **{field: fetched[field] for field in ("disposition", "status", "diagnostic") if field in fetched},
            }
            self.write("candidates.jsonl", record)
            return record
        return self.classify_and_record(identity, (self.cache / "documents" / document).read_bytes())


def _main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument(
        "--cache",
        type=Path,
        help=f"where fetched documents are kept as documents/<sha256>.<suffix>; defaults to the gitignored {DEFAULT_CACHE.relative_to(REPO)}",
    )
    parser.add_argument("--regions", type=Path, default=REPO / "docs/openapi-surface")
    parser.add_argument("--derive-only", action="store_true")
    parser.add_argument("--publisher-file", type=Path)
    parser.add_argument("--publisher-root", type=Path, default=REPO)
    parser.add_argument(
        "--source",
        choices=INDEX.SOURCES,
    )
    parser.add_argument("--key", action="append", default=[])
    parser.add_argument("--stage", choices=("search", "evaluate", "walk"))
    parser.add_argument(
        "--route",
        choices=("contents", "raw"),
        default="contents",
        help="GitHub code search evaluate: read documents through the guarded contents API or download them at their commit SHA from raw.githubusercontent.com",
    )
    parser.add_argument(
        "--shard",
        default="0/1",
        help="evaluate only documents whose identity hashes to shard I of N, so two routes can split one ledger",
    )
    parser.add_argument(
        "--split-truncated-floor",
        type=int,
        help="GitHub code search: split a truncated size window in two until it is no wider than this many bytes",
    )
    parser.add_argument(
        "--split-budget",
        type=int,
        default=0,
        help="the most truncated windows one run may split",
    )
    parser.add_argument(
        "--first-page-only",
        action="store_true",
        help="GitHub code search: answer page 1 of every planned query that has none, deferring partitions and later pages",
    )
    parser.add_argument(
        "--source-commit",
        help="branch-point commit recorded in keys.json; defaults to git merge-base origin/main HEAD",
    )
    args = parser.parse_args()
    if args.split_truncated_floor is not None and args.split_truncated_floor < 1:
        parser.error("--split-truncated-floor must be a positive number of bytes")
    if args.split_budget < 0:
        parser.error("--split-budget must not be negative")
    supplied_publishers = None
    if (
        args.publisher_file
        and args.source == "github-publisher-trees"
        and args.stage == "walk"
        and not args.derive_only
    ):
        try:
            supplied_publishers = publisher_file_rows(args.publisher_file)
        except ValueError as error:
            parser.error(str(error))
    try:
        keys = derive_keys(args.regions)
    except (OSError, ValueError) as error:
        print(
            f"witness-search-github: cannot derive keys from {args.regions}: {error}; repair the region file and rerun",
            file=sys.stderr,
        )
        return 1
    if args.source_commit is not None:
        if not re.fullmatch(r"[0-9a-f]{40}", args.source_commit):
            parser.error("--source-commit must be a full 40-character lowercase commit hash")
        source_commit = args.source_commit
    else:
        try:
            source_commit = subprocess.check_output(
                ["git", "merge-base", "origin/main", "HEAD"], cwd=REPO, text=True, encoding="utf-8"
            ).strip()
        except (OSError, subprocess.CalledProcessError) as error:
            print(
                f"witness-search-github: cannot derive source commit: {error}; "
                "fetch origin/main or pass --source-commit and rerun",
                file=sys.stderr,
            )
            return 1
    args.evidence.mkdir(parents=True, exist_ok=True)
    recorded = args.evidence / "keys.json"
    if recorded.is_file() and not args.derive_only:
        # A search keeps the key set it was derived with: registering a witness
        # later removes its key from the region files' gap rows, and that must
        # not drop the key's evidence from this directory's inventory.
        try:
            keys = json.loads(recorded.read_text(encoding="utf-8"))["keys"]
            if not isinstance(keys, dict) or any(
                not isinstance(value, dict) or not isinstance(value.get("selector"), str) for value in keys.values()
            ):
                raise ValueError("every key must map to an object carrying its selector")
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(
                f"witness-search-github: cannot read {recorded}: {error}; "
                "rerun with --derive-only to record the key set again",
                file=sys.stderr,
            )
            return 1
    else:
        recorded.write_text(
            json.dumps(
                {
                    "source_commit": source_commit,
                    "derivation": "RankedBacklogTests.region_rows over six region files: category gap and settlement FIXTURE",
                    "keys": keys,
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
            newline="\n",
        )
    if args.derive_only:
        print(f"derived {len(keys)} FIXTURE gap keys and handwritten keys")
        return 0
    if not args.source or not args.stage:
        parser.error("--source and --stage are required except for --derive-only")
    if (args.source == "github-publisher-trees") != (args.stage == "walk"):
        parser.error("publisher trees require --source github-publisher-trees --stage walk")
    unknown = set(args.key) - set(keys)
    if unknown:
        parser.error(f"unknown key(s): {', '.join(sorted(unknown))}")
    selected = args.key or list(keys)
    if args.source.startswith("github-") and not (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")):
        try:
            os.environ["GH_TOKEN"] = subprocess.check_output(
                ["gh", "auth", "token"], text=True, stderr=subprocess.DEVNULL, encoding="utf-8"
            ).strip()
        except (OSError, subprocess.CalledProcessError) as error:
            print(
                f"witness-search-github: GitHub credential unavailable: {error}; set GITHUB_TOKEN or run gh auth login",
                file=sys.stderr,
            )
            return 1
    try:
        github_url = checked_service_url(github_api_url(), "CROZIER_GITHUB_API_URL", "api.github.com")
        sourcegraph_url = checked_service_url(
            os.environ.get("CROZIER_SOURCEGRAPH_URL", SOURCEGRAPH_URL),
            "CROZIER_SOURCEGRAPH_URL",
            "sourcegraph.com",
        )
        raw_github_url = checked_service_url(
            os.environ.get("CROZIER_RAW_GITHUB_URL", RAW_GITHUB_URL),
            "CROZIER_RAW_GITHUB_URL",
            "raw.githubusercontent.com",
        )
    except ValueError as error:
        parser.error(str(error))
    try:
        spacing = code_search_spacing(github_url)
    except ValueError as error:
        parser.error(str(error))
    acquirer = Acquirer(
        args.evidence,
        cache=args.cache,
        code_search_spacing_s=spacing,
        github_url=github_url,
        sourcegraph_url=sourcegraph_url,
        raw_github_url=raw_github_url,
        first_page_only=args.first_page_only,
        split_truncated_floor=args.split_truncated_floor,
        split_budget=args.split_budget,
    )
    if args.stage == "walk":
        if supplied_publishers is not None:
            publishers = supplied_publishers
        else:
            try:
                publishers = publisher_set(args.publisher_root)
            except (OSError, ValueError, KeyError) as error:
                print(
                    f"witness-search-github: cannot derive publisher set: {error}; repair the publisher manifests and rerun --stage walk",
                    file=sys.stderr,
                )
                return 1
        (args.evidence / "publisher-set.json").write_text(
            json.dumps(
                {
                    "derivation": "five wide-scrape publisher trees; link-ok corpus github-raw publisher repositories with root-level openapi.* or swagger.*; publisher-owned declarer repositories recorded in publisher-declarers.tsv",
                    "declarer_exclusions": "Third-party transcriptions and test fixtures are not publisher trees: api-evangelist, JithendraNara/nvidia-nim-unified-skill, APIs-guru/openapi-directory, CommunityToolkit/Datasync, openapi-ts/openapi-typescript. Publishers surfaced only by the sibling registry search await final reconciliation.",
                    "publishers": publishers,
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
            newline="\n",
        )
        for publisher in publishers:
            try:
                acquirer.publisher_walk(publisher, keys)
            except (SearchStopped, SecondaryLimit, OSError) as error:
                acquirer.write(
                    "trees.jsonl",
                    {**publisher, "status": "outstanding", "diagnostic": str(error)},
                )
                print(
                    f"witness-search-github: {error}; publisher walk outstanding; rerun --source github-publisher-trees --stage walk to resume",
                    file=sys.stderr,
                )
                return 1
        return 0
    if args.stage == "search":
        completed = {
            (row["key"], row["query"])
            for row in jsonl(args.evidence / "queries.jsonl")
            if row.get("source") == args.source
            and (
                (
                    row.get("outcome") == "answered"
                    and not row.get("incomplete_results")
                    and (
                        args.source == "sourcegraph"
                        # Untyped ledger JSON: a row missing a count must still fail as main's TypeError, unchanged.
                        or row.get("retrieved_total") >= row.get("result_count")  # ty: ignore[unsupported-operator]
                    )
                )
                or (args.first_page_only and row.get("outcome") in ("answered", "partitioned"))
            )
        }
        for key in selected:
            for query in query_plan(keys[key]["selector"])[args.source]:
                if (key, query) in completed:
                    continue
                if args.source == "github-code-search":
                    try:
                        acquirer.github_search(key, query)
                    except SearchStopped as error:
                        print(
                            f"witness-search-github: {error}; wait for the guard's backoff before resuming",
                            file=sys.stderr,
                        )
                        return 1
                else:
                    try:
                        acquirer.sourcegraph_search(key, query)
                    except SearchStopped as error:
                        print(
                            f"witness-search-github: {error}; wait for the guard's backoff, then rerun --source sourcegraph --stage search",
                            file=sys.stderr,
                        )
                        return 1
    else:
        queries = [
            row
            for row in jsonl(args.evidence / "queries.jsonl")
            if row.get("source") == args.source and row.get("key") in selected and row.get("outcome") == "answered"
        ]
        complete = {
            (
                row["key"],
                row["repository"],
                row["path"],
                row.get("commit") or row.get("blob"),
            )
            for row in jsonl(args.evidence / "candidates.jsonl")
            if row.get("disposition") != "acquisition-failure"
        }
        candidates = {}
        for query in queries:
            for item in query["results"]:
                identity = (
                    query["key"],
                    item["repository"],
                    item["path"],
                    item.get("commit")
                    or urllib.parse.parse_qs(urllib.parse.urlsplit(item.get("url", "")).query).get("ref", [None])[0]
                    or item.get("sha"),
                )
                candidates[identity] = item
        match = re.fullmatch(r"(\d+)/(\d+)", args.shard)
        if not match or int(match.group(1)) >= int(match.group(2)):
            parser.error("--shard must be I/N with 0 <= I < N")
        shard, shards = int(match.group(1)), int(match.group(2))
        documents: dict[tuple[str, ...], list[tuple[str, dict[str, Any]]]] = {}
        for identity, item in sorted(candidates.items(), key=candidate_priority):
            if identity in complete:
                continue
            digest = hashlib.sha256("\0".join(map(str, identity[1:])).encode("utf-8")).digest()
            if digest[0] % shards != shard:
                continue
            documents.setdefault(identity[1:], []).append((identity[0], item))
        # A document an earlier run read for another key is the same repository,
        # path and revision: the bytes that run pinned are classified again,
        # through `resolve`, which reacquires them at that revision when the cache
        # lacks them and refuses any that no longer hash to the pinned digest.
        earlier = {
            (row["repository"], row["path"], row.get("commit") or row.get("blob")): row
            for row in jsonl(args.evidence / "candidates.jsonl")
            if row.get("document") and row.get("disposition") != "acquisition-failure"
        }
        for document, members in documents.items():
            key, item = members[0]
            selector = keys[key]["selector"]
            try:
                read = earlier.get(document)
                if read is not None and acquirer.resolve(read, read["key"]) is not None:
                    for other, _ in members:
                        acquirer.reuse(read, other, keys[other]["selector"])
                    continue
                if args.source == "sourcegraph":
                    fetched = acquirer.sourcegraph_document(key, selector, item)
                else:
                    fetched = acquirer.github_document(key, {**item, "selector": selector}, route=args.route)
                for other, _ in members[1:]:
                    acquirer.reuse(fetched, other, keys[other]["selector"])
            except SearchStopped as error:
                print(
                    f"witness-search-github: {error}; wait for the guard's backoff, then rerun --source {args.source} --stage evaluate",
                    file=sys.stderr,
                )
                return 1
    return 0


def code_search_spacing(github_url: str) -> float:
    """Seconds between code searches. The offline tier drives the CLIs against a loopback server;
    only there may the spacing be shortened, so production pacing cannot be."""
    loopback = urllib.parse.urlsplit(github_url).hostname in {"localhost", "127.0.0.1", "::1"}
    override = os.environ.get("CROZIER_TEST_CODE_SEARCH_SPACING_S")
    if not loopback or not override:
        return CODE_SEARCH_SPACING_S
    try:
        spacing = float(override)
    except ValueError:
        spacing = -1.0
    if not math.isfinite(spacing) or spacing < 0:
        raise ValueError("CROZIER_TEST_CODE_SEARCH_SPACING_S must be a non-negative number of seconds")
    return spacing


def main() -> int:
    try:
        return _main()
    except OSError as error:
        print(
            f"witness-search-github: filesystem error: {error}; make --evidence and --cache writable, then rerun",
            file=sys.stderr,
        )
        return 1
    except DigestRefused as error:
        print(f"witness-search-github: refused: {error}", file=sys.stderr)
        return 1
    except (EvidenceError, KeyError, TypeError, AttributeError, ValueError) as error:
        print(
            f"witness-search-github: invalid acquisition ledger: {error}; repair the named evidence file and rerun",
            file=sys.stderr,
        )
        return 1


def jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    try:
        lines = INDEX.read_ledger(path).splitlines()
    except OSError as error:
        raise EvidenceError(f"{path}: {error}") from error
    records = []
    for number, line in enumerate(lines, 1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError as error:
            raise EvidenceError(f"{path}:{number}: {error}") from error
        if not isinstance(row, dict):
            raise EvidenceError(f"{path}:{number}: expected a JSON object")
        required = INDEX.LEDGER_REQUIRED_FIELDS.get(path.name, ())
        for field in required:
            if not isinstance(row.get(field), str) or not row[field]:
                raise EvidenceError(f"{path}:{number}: missing or invalid {field}")
        if path.name == "queries.jsonl" and row["outcome"] == "answered":
            items = row.get("results")
            if not isinstance(items, list) or any(
                not isinstance(item, dict)
                or not isinstance(item.get("repository"), str)
                or not isinstance(item.get("path"), str)
                for item in items
            ):
                raise EvidenceError(f"{path}:{number}: answered query lacks result identities")
        if path.name == "queries.jsonl" and "windows" in row:
            windows = row["windows"]
            if not isinstance(windows, list) or any(
                not isinstance(window, dict)
                or not isinstance(window.get("query"), str)
                or not isinstance(window.get("lower"), int)
                or (window.get("upper") is not None and not isinstance(window["upper"], int))
                for window in windows
            ):
                raise EvidenceError(f"{path}:{number}: invalid partition windows")
        if path.name == "trees.jsonl" and "paths" in row:
            paths = row["paths"]
            if not isinstance(paths, list) or any(
                not isinstance(item, dict)
                or not isinstance(item.get("path"), str)
                or not isinstance(item.get("blob"), str)
                for item in paths
            ):
                raise EvidenceError(f"{path}:{number}: invalid tree paths")
        if path.name == "documents.jsonl" and any(
            not isinstance(row.get(field), str) or not row[field] for field in ("repository", "path", "commit")
        ):
            raise EvidenceError(f"{path}:{number}: invalid document identity")
        if path.name == CALLS_FILE:
            stamp = row.get("at")
            if not isinstance(stamp, str):
                raise EvidenceError(f"{path}:{number}: missing call timestamp")
            try:
                datetime.datetime.fromisoformat(stamp)
            except ValueError as error:
                raise EvidenceError(f"{path}:{number}: invalid call timestamp: {error}") from error
        try:
            INDEX.validate_opaque_values(row)
        except ValueError as error:
            raise EvidenceError(f"{path}:{number}: {error}") from error
        records.append(row)
    return records


def candidate_priority(
    item: tuple[tuple[str, str, str, str], dict[str, Any]],
) -> tuple[int, str]:
    """Real publisher descriptions before tooling fixtures; no candidate is dropped."""
    identity, _ = item
    repository = identity[1].removeprefix("github.com/").lower()
    path = identity[2].lower()
    penalty = 0
    if repository in registered_github_repos():
        penalty -= 10
    if repository in {"apis-guru/openapi-directory", "jentic/jentic-public-apis"}:
        penalty += 20
    if any(part in path for part in ("/test/", "/tests/", "/fixture/", "/fixtures/")):
        penalty += 10
    if any(part in path for part in ("/example/", "/examples/", "/sample/", "/samples/")):
        penalty += 5
    if path.count("/") > 3:
        penalty += 1
    return penalty, "/".join(identity)


@functools.lru_cache(maxsize=1)
def registered_github_repos() -> frozenset[str]:
    """Corpus publisher roots provide a reproducible candidate priority."""
    found = set()
    for line in (REPO / "tests/fixtures/CORPUS.md").read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\| \d+ \|", line):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 8 or cells[2] != "github-raw":
            continue
        url = urllib.parse.urlsplit(cells[3])
        if url.hostname == "raw.githubusercontent.com":
            found.add("/".join(url.path.strip("/").split("/")[:2]).lower())
    return frozenset(found)


if __name__ == "__main__":
    raise SystemExit(main())
