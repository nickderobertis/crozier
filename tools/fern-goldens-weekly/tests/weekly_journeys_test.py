"""The weekly Fern goldens run, phase by phase, as the workflow's jobs run it:
each job a fresh clone of a bare local repository standing in for crozier's
remote, the real `tools/fern-goldens/weekly.py` and the real per-family recipe
behind it. Only Fern (`fern`, and the `docker` it would need) and the GitHub
API client (`gh`) are stood in; crozier's comparison engine runs for real as
the `crozier` binary `crozier:build` leaves in `target/debug/`, and so does its
refusal path.

The synthetic tree carries one reference of each kind the decision reads: a
vendored corpus fixture (`alpha`), a CORPUS.md row fetched over a stood-in
`curl` (`beta`), a hand-written fixture (`lantern`) and a refusal class
(`default-not-enum-value`, copied from the real registry). Its committed
references are what the recipe wrote at an older stand-in pair; each run checks
the pair the real `metadata.json` declares, so crozier's own version stamps are
the candidate's, as they are once the decision job builds crozier from the tree.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import re
import runpy
import shutil
import signal
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
import unittest.mock
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, NamedTuple, TypedDict

os.environ["PYTHONUTF8"] = "1"

REPO = Path(__file__).resolve().parents[3]
RECORD = json.loads((REPO / "assets/scaffolding/metadata.json").read_text(encoding="utf-8"))


class Versions(NamedTuple):
    """A Fern pair as these journeys spell it."""

    cli: str
    generator: str


CANDIDATE = Versions(RECORD["cliVersion"], RECORD["generatorVersion"])


def older(version: str) -> str:
    """A version the candidate is not: its minor lowered (or its major, at minor 0)."""
    major, minor, _patch = (int(part) for part in version.split("."))
    return f"{major}.{minor - 1}.0" if minor else f"{major - 1}.0.0"


OLD = Versions(older(CANDIDATE.cli), older(CANDIDATE.generator))
CROZIER = Path(os.environ.get("CROZIER_WEEKLY_TEST_BIN") or REPO / "target" / "debug" / "crozier")
REFUSAL_CLASS = "default-not-enum-value"
KNOWN_FAILURE = REPO / "tests/fixtures/calorieninjas.com/known-fern-failure.json"
TIMINGS = "tools/fern-goldens/generation-seconds.tsv"
# The departures ledger the seed commits: one row, of the corpus fixture alpha.
LEDGER_HEADER = "golden\tfile\tline\tdeparture"
LEDGER_ROW = "tests/fixtures/alpha/expected\tsrc/fern/core/client_wrapper.py\t{line}\tsdk-name-version-headers"
# A comparison that never ends, touching $HANG_SENTINEL as it starts, and the
# free disk and memory every progress line of `decide` states.
HANG = "sh -c 'touch \"$HANG_SENTINEL\"; exec sleep 600'"
RESOURCE = r"disk free [0-9.]+ GiB on \S+, memory available ([0-9.]+ GiB|unknown \(no /proc/meminfo\))"
DECLARED_LIMIT = re.search(
    r"(?m)^BODY_LIMIT = (\d+)$", (REPO / "tools/fern-goldens/weekly.py").read_text(encoding="utf-8")
)
assert DECLARED_LIMIT is not None, "tools/fern-goldens/weekly.py no longer declares BODY_LIMIT"
BODY_LIMIT = int(DECLARED_LIMIT[1])
# Every reference family `fern-references.py` registers, for a stand-in gate
# that decides them all at once.
ALL_FAMILIES = ",".join(runpy.run_path(str(REPO / "tools/fern-goldens/fern-references.py"))["FAMILY"])
# Stand-ins for crozier-e2e's suite and the corpus reporter, so a decision over
# thousands of items costs one process, or one per corpus item: `bulk.sh`
# fails every `bulk-<family>-<n>` item its arguments count; `drift.sh` reports
# its corpus's departure ledger row as stale, which the real reporter states
# before it compares that corpus's files.
BULK_GATE = """\
#!/bin/sh
count=$1
shift
for family in "$@"; do
  for n in $(seq 0 $((count - 1))); do echo "bulk-$family-$n: differs"; done
done
exit 3
"""
DRIFT_GATE = """\
#!/bin/sh
printf '  Comparison processing failed: tests/fixtures/departures-ledger.tsv: `%s` is stale: committed\\n\\n' "$1"
echo "0 differing file(s) across the reported corpora."
echo "0 comparison generation failure(s) across the reported corpora."
echo "1 comparison processing failure(s) across the reported corpora."
"""


class RuffDiagnostic(TypedDict):
    path: str
    line: int
    column: int
    message: str
    source: str


class RuffFingerprint(TypedDict):
    """A registration's fingerprint of Fern's Ruff pass rejecting the SDK."""

    failed_command: str
    diagnostics: list[RuffDiagnostic]
    ruff_summary: str


class ShardItem(TypedDict):
    """One item of a shard's `result.json`, as `weekly.py shard` writes it."""

    family: str
    item: str
    status: str
    detail: str
    seconds: float
    changed: list[str]
    log: str


class Registration(TypedDict):
    """A `known-fern-failure.json`, as `fern-goldens` validates it."""

    schema_version: int
    generator: str
    generator_version: str
    corpus_spec_name: str
    corpus_spec_ref: str
    corpus_spec_url: str
    exit_code: int
    fingerprint: RuffFingerprint


MIRRORED = (
    "tools/fern-goldens/weekly.py",
    "tools/fern-goldens/fern-references.py",
    "tools/fern-goldens/fern-goldens",
    "tools/fern-goldens/generate-fern-fixture.sh",
    "tools/fern-goldens/golden_overlay.py",
    "tools/fern-goldens/certified_pair.py",
    # Loaded by fern-references.py to keep each untouched generation reusable.
    "tools/fern-goldens/certified_tree.py",
    # Loaded by every Fern-running tool: the host's Fern generation lock.
    "tools/fern-goldens/fern_generation_lock.py",
    "tools/fern-refusals/fern-refusals.py",
    # Read by fern-refusals.py at import: the unsettled-record contract.
    "docs/fern-refusals/unsettled-contract.json",
    "tools/corpus/corpus-lib.sh",
    "tools/corpus/corpus_remote_ref_pins.py",
    "tools/corpus/corpus_sources.py",
    "tools/corpus/fetch-corpus.sh",
    "tools/surface-census/openapi-surface-census.py",
    "scripts/lib.sh",
    "tests/fixtures/corpus-aliases.tsv",
    "tests/fixtures/corpus-remote-ref-pins.tsv",
)

DOCUMENT = """\
openapi: 3.0.3
info:
  title: {title}
  version: 1.0.0
paths:
  /lanterns/{{lanternId}}:
    get:
      operationId: getLantern
      parameters:
        - name: lanternId
          in: path
          required: true
          schema:
            type: string
      responses:
        "200":
          description: A lantern
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Lantern"
components:
  schemas:
    Lantern:
      type: object
      properties:
        name:
          type: string
        lit:
          type: boolean
"""

# Every gate here is one the decision reads from the tree's own table; each is
# the real crozier: `crozier compare` (the parity engine and the departure
# catalog) for an SDK tree, and crozier's refusal of a class's probe for a
# refusal class (what tests/refusal_registry.rs asserts, a refusal exiting 1).
GATES = """\
family\tscope\tverdict\tcommand
corpus\titem\texit:0/3\t{root}/target/release/crozier compare {root}/tests/fixtures/{item}/crozier.yml
handwritten\titem\texit:0/3\t{root}/target/release/crozier compare {root}/docs/openapi-surface/handwritten/{item}/crozier.yml
refusals\titem\texit:1/0\t{root}/target/release/crozier --no-config generate --spec {root}/docs/fern-refusals/{item}/probe.yml --output {scratch}/out
measurements\titem\texit:0/3\t{root}/target/release/crozier compare {root}/docs/fern-measurements/{item}/crozier.yml
probes\titem\texit:0/3\t{root}/target/release/crozier compare {root}/docs/openapi-surface/probes/{item}.crozier.yml
authored-probes\titem\texit:0/3\t{root}/target/release/crozier compare {root}/docs/openapi-surface/authored-probes/{item}/crozier.yml
departure-evidence\titem\texit:0/3\t{root}/target/release/crozier compare {root}/docs/departures/evidence/{item}/crozier.yml
"""
# The items of the families beyond the corpus, hand-written and refusal ones
# every journey regenerates: each a document of its own, its Fern tree where
# that family's recipe writes it, and the crozier.yml its gate compares.
MEASUREMENT = "lantern-measure/plain"
PROBE = "lantern-probe"
AUTHORED = "lantern-authored"
DEPARTURE = "lantern-departure"
OTHER_FAMILIES = {
    ("measurements", MEASUREMENT),
    ("probes", PROBE),
    ("authored-probes", AUTHORED),
    ("departure-evidence", DEPARTURE),
}


@dataclass(frozen=True)
class StageAnswer:
    """What a stood-in Fern stage exits with and prints."""

    exit: int
    printed: str


@dataclass(frozen=True)
class StoodInProbe:
    """How the stood-in Fern answers one probe: its check stage, the stage that hangs past its
    bound, and how long the check takes to answer (a runner too slow for the bound)."""

    check: StageAnswer
    hang: str | None = None
    check_delay: float = 0

    def rule(self) -> dict[str, object]:
        """The stand-in's JSON rule for this probe."""
        rule: dict[str, object] = {"check": [self.check.exit, self.check.printed], "check_delay": self.check_delay}
        if self.hang is not None:
            rule["hang"] = self.hang
        return rule


# A stand-in for Fern: it answers `fern check` and `fern generate` in the
# workspace the recipe scaffolds, from rules keyed by the document's title, and
# writes the tree the test prepared for that title, stamped with the CLI and
# generator versions the workspace names, as Fern stamps its own.
FERN = r"""
#!/usr/bin/env python3
import json, os, pathlib, re, shutil, sys

args = sys.argv[1:]
workspace = pathlib.Path.cwd()
text = (workspace / "openapi" / "openapi.yml").read_text(encoding="utf-8")
title = re.search(r"(?m)^  title: (.+)$", text).group(1).strip()
config = json.loads(pathlib.Path(os.environ["STAND_IN_FERN"]).read_text(encoding="utf-8"))
# A rule for a document holding a phrase, before one for its title: probes share the title `probe`.
rule = next(
    (rule for phrase, rule in config.get("phrases", {}).items() if phrase in text),
    config.get("rules", {}).get(title, {}),
)
# What started this stage: the heap it was given, and its parent's command line and
# environment (Fern's caller starts it directly, so the parent is that caller).
# Where there is no `/proc` (macOS), the command line comes from `ps`, split on
# whitespace (the paths it names hold none), and the environment is this
# stage's own, which its caller passes on whole with only its own additions.
parent = pathlib.Path(os.environ.get("STAND_IN_PROC", "/proc")) / str(os.getppid())
if parent.is_dir():
    command = (parent / "cmdline").read_bytes().decode().split("\0")[:-1]
    environment = [entry.split("=", 1)[0] for entry in (parent / "environ").read_bytes().decode(errors="replace").split("\0") if entry]
else:
    import subprocess
    listed = subprocess.run(["ps", "-o", "args=", "-p", str(os.getppid())], capture_output=True, text=True, check=True)
    command = listed.stdout.split()
    environment = list(os.environ)
started = {"node_options": os.environ.get("NODE_OPTIONS"), "parent": command, "parent_env": sorted(environment)}
with open(config["calls"], "a", encoding="utf-8") as calls:
    calls.write(json.dumps({"command": args[0], "title": title, "started": started}) + "\n")
if rule.get("hang") in (True, args[0]):
    # A run past its caller's time bound, which ends it: every stage, or the one named.
    import time
    time.sleep(600)
if args[0] == "check":
    # A runner too slow for the check stage's bound, as a slow CI runner can be.
    __import__("time").sleep(rule.get("check_delay", 0))
    code, message = rule.get("check", [0, ""])
    print(f"issue: {message}" if message else "All checks passed", flush=True)
    # The check stage's own event: it answered, before its caller moves on to generation.
    with open(config["calls"], "a", encoding="utf-8") as calls:
        calls.write(json.dumps({"command": "check", "title": title, "answered": True}) + "\n")
    sys.exit(code)
code, message = rule.get("generate", [0, ""])
if code:
    print(message if rule.get("raw") else f"[api]: python-sdk [error] {message}")
    sys.exit(code)
cli = json.loads((workspace / "fern.config.json").read_text(encoding="utf-8"))["version"]
generator = re.search(r"(?m)^\s+version: (\S+)$", (workspace / "generators.yml").read_text(encoding="utf-8")).group(1)
if "--preview" in args:
    out = pathlib.Path(args[args.index("--output") + 1]) / "fern-python-sdk"
else:
    out = workspace.parent / "generated" / "python"
shutil.copytree(pathlib.Path(config["trees"]) / title, out, dirs_exist_ok=True)
metadata = out / ".fern" / "metadata.json"
record = json.loads(metadata.read_text(encoding="utf-8"))
record["cliVersion"], record["generatorVersion"] = cli, generator
record["generatorConfig"].update(config.get("generator_config", {}))
metadata.write_text(json.dumps(record, indent=2), encoding="utf-8")
wrapper = next(out.rglob("core/client_wrapper.py"))
source = wrapper.read_text(encoding="utf-8")
if config.get("sdk_headers"):
    package = wrapper.parent.parent.name
    source = re.sub(
        r'(?m)^(\s+)("X-Fern-Platform": .*\n)',
        lambda m: f'{m.group(1)}{m.group(2)}{m.group(1)}"X-Fern-SDK-Name": "{package}",\n'
        f'{m.group(1)}"X-Fern-SDK-Version": "{generator}",\n',
        source,
    )
wrapper.write_text(source, encoding="utf-8")
for relative, link in config.get("links", {}).get(title, []):
    # A generation step that leaves a link in the checkout itself.
    (pathlib.Path(os.environ["CROZIER_FERN_WEEKLY_ROOT"]) / relative).symlink_to(link)
for suffix, old, new in config.get("tweaks", {}).get(title, []):
    target = next(path for path in out.rglob("*") if path.as_posix().endswith(suffix))
    if old is None:
        target.unlink()  # Fern no longer writes this file
    else:
        target.write_text(target.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
"""

GH = r"""
#!/usr/bin/env python3
import json, os, pathlib, sys

state_path = pathlib.Path(os.environ["GH_STATE"])
state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {"labels": [], "pulls": []}
args = sys.argv[1:]
args = args[: args.index("--repo")] + args[args.index("--repo") + 2 :]
command = " ".join(args[:2])


def option(name):
    return args[args.index(name) + 1] if name in args else None


def save():
    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")


def done(output=""):
    save()
    if command in os.environ.get("GH_LOSE", "").split(","):
        print(f"gh: {command}: connection reset after the request was sent", file=sys.stderr)
        sys.exit(1)
    sys.stdout.write(output)
    sys.exit(0)


if not os.environ.get("GH_TOKEN"):
    print("gh: not authenticated", file=sys.stderr)
    sys.exit(4)
state.setdefault("calls", []).append(args)
if command in os.environ.get("GH_FAIL", "").split(","):
    save()
    print(f"gh: {command}: refused by the stand-in", file=sys.stderr)
    sys.exit(1)
pulls = state["pulls"]


def pull():
    return next(p for p in pulls if str(p["number"]) == args[2])


match command:
    case "label list":
        done(json.dumps([{"name": name} for name in state["labels"]]) if state["labels"] else "")
    case "label create":
        state["labels"].append(args[2])
        done()
    case "pr list":
        done(json.dumps([p for p in pulls if p["head"] == option("--head") and p["state"] == option("--state")]))
    case "pr create" if command in os.environ.get("GH_DROP", "").split(","):
        print("https://example.test/pull/0")
        sys.exit(0)
    case "pr create":
        if option("--label") not in state["labels"]:
            print("gh: label not found", file=sys.stderr)
            sys.exit(1)
        number = len(pulls) + 1
        pulls.append({
            "number": number, "url": f"https://example.test/pull/{number}", "head": option("--head"),
            "base": option("--base"), "title": option("--title"),
            "body": pathlib.Path(option("--body-file")).read_text(encoding="utf-8"),
            "labels": [{"name": option("--label")}], "autoMergeRequest": None, "state": "open",
        })
        done(f"https://example.test/pull/{number}\n")
    case "pr edit":
        edited = pull()
        edited["title"] = option("--title")
        edited["body"] = pathlib.Path(option("--body-file")).read_text(encoding="utf-8")
        if {"name": option("--add-label")} not in edited["labels"]:
            edited["labels"].append({"name": option("--add-label")})
        done()
    case "pr merge":
        pull()["autoMergeRequest"] = None if "--disable-auto" in args else {"mergeMethod": "SQUASH"}
        done()
print(f"gh stand-in: unsupported {args}", file=sys.stderr)
sys.exit(2)
"""

JUST = r"""
#!/usr/bin/env python3
import json, os, pathlib, subprocess, sys

args = sys.argv[1:]
root = pathlib.Path(os.environ["CROZIER_FERN_WEEKLY_ROOT"])
# crozier-e2e's ledger recipe, which needs the whole fixture tree and its
# build: by default every row as committed; LEDGER_ROWS the rows it finds and
# LEDGER_INVENTORY the example-value inventory's; LEDGER_REFUSE a comparison
# failing while it records, after part of the files are written.
if args == ["departures-ledger"]:
    inventory = root / "docs/departures/evidence/invalid-example-values/inventory.tsv"
    if os.environ.get("LEDGER_REFUSE"):
        # Part of what it records reaches the files before a comparison fails.
        (root / "tests/fixtures/departures-ledger.tsv").write_text("golden\tfile\tline\tdeparture\npartial\n")
        inventory.parent.mkdir(parents=True, exist_ok=True)
        inventory.write_text("partial\n")
        print("departures-ledger: a comparison failed while recording (above)", file=sys.stderr)
        print("departures-ledger: fix it, then rerun just departures-ledger", file=sys.stderr)
        sys.exit(1)
    ledger = root / "tests/fixtures/departures-ledger.tsv"
    header, *rows = ledger.read_text(encoding="utf-8").splitlines()
    rows = json.loads(os.environ["LEDGER_ROWS"]) if os.environ.get("LEDGER_ROWS") else rows
    ledger.write_text("\n".join([header, *rows]) + "\n", encoding="utf-8")
    if os.environ.get("LEDGER_INVENTORY"):
        inventory.parent.mkdir(parents=True, exist_ok=True)
        inventory.write_text("\n".join(["golden\tfile\tvalue", *json.loads(os.environ["LEDGER_INVENTORY"])]) + "\n")
    print(f"departures-ledger: wrote tests/fixtures/departures-ledger.tsv ({len(rows)} rows)")
    sys.exit(0)
if "fetch-corpus" not in args:
    print(f"just stand-in: only fetch-corpus and departures-ledger, not {args}", file=sys.stderr)
    sys.exit(2)
result = subprocess.run(
    [root / "tools" / "corpus" / "fetch-corpus.sh", *args[args.index("fetch-corpus") + 1 :]],
    cwd=root, text=True, capture_output=True, check=False,
)
sys.stdout.write(result.stdout)
sys.stderr.write(result.stderr)
sys.exit(result.returncode)
"""

CURL = r"""
#!/usr/bin/env python3
import json, os, pathlib, sys

args = sys.argv[1:]
served = json.loads(os.environ.get("SERVED_DOCUMENTS", "{}"))
url = next((arg for arg in args if arg.startswith("https://")), "")
if any(name and name in url for name in os.environ.get("FAIL_FETCH", "").split(",")):
    print("curl: (22) The requested URL returned error: 404", file=sys.stderr)
    sys.exit(22)
body = next((body for fragment, body in served.items() if fragment in url), None)
if body is None:
    print(f"curl stand-in: nothing served at {url}", file=sys.stderr)
    sys.exit(6)
# Every body is written as exactly its UTF-8 bytes, as curl writes what it
# received: no newline translation on Windows.
if "--output" in args:
    pathlib.Path(args[args.index("--output") + 1]).write_text(body, encoding="utf-8", newline="")
    pathlib.Path(args[args.index("--dump-header") + 1]).write_text("HTTP/1.1 200 OK\n", encoding="utf-8")
    sys.stdout.write("200")
elif "-o" in args:
    pathlib.Path(args[args.index("-o") + 1]).write_text(body, encoding="utf-8", newline="")
else:
    sys.stdout.buffer.write(body.encode("utf-8"))
"""


Completed = subprocess.CompletedProcess[str]


@dataclass
class Journey:
    """One workflow run as the journeys drive it: each phase's process, in the
    order the jobs run, and the artifacts they leave."""

    artifacts: Path
    resolve: Completed | None = None
    plan: Completed | None = None
    shards: list[Completed] = field(default_factory=list)
    isolated: list[Completed] = field(default_factory=list)
    assemble: Completed | None = None
    apply: Completed | None = None
    decide: Completed | None = None
    decision: dict[str, object] | None = None
    publish: Completed | None = None
    conclude: Completed | None = None
    # A shard or isolated job whose runner died before uploading anything.
    lost: int | None = None

    def ran(self, phase: str) -> Completed:
        result = getattr(self, phase)
        if not isinstance(result, subprocess.CompletedProcess):
            raise AssertionError(f"the {phase} phase did not run")
        return result

    def recorded(self) -> dict[str, object]:
        if self.decision is None:
            raise AssertionError("the decision phase recorded no decision")
        return self.decision

    def outcome(self) -> object:
        return self.recorded()["outcome"]

    def failing(self) -> dict[str, list[str]]:
        failing = self.recorded()["failing"]
        assert isinstance(failing, dict)
        return {family: [entry["item"] for entry in entries] for family, entries in failing.items()}

    def unfetchable(self) -> list[str]:
        entries = self.recorded()["unfetchable"]
        assert isinstance(entries, list)
        return [entry["item"] for entry in entries]

    def gate_commands(self) -> list[object]:
        runs = self.recorded()["gates"]
        assert isinstance(runs, list)
        return [entry["command"] for entry in runs]

    def gated(self) -> set[tuple[str, str]]:
        """Every (family, item) a per-item comparison ran for in the decision."""
        runs = self.recorded()["gates"]
        assert isinstance(runs, list)
        return {(entry["family"], entry["item"]) for entry in runs if entry["item"] is not None}

    def gated_families(self) -> set[str]:
        """Every family a once-per-family comparison ran over."""
        runs = self.recorded()["gates"]
        assert isinstance(runs, list)
        return {family for entry in runs if entry["item"] is None for family in entry["family"].split(",")}

    def unchecked(self) -> list[dict[str, str]]:
        entries = self.recorded().get("unchecked", [])
        assert isinstance(entries, list)
        return entries

    def status(self) -> str:
        """How the workflow concludes: a failed job (a phase exiting non-zero,
        or a shard whose job died) fails the run."""
        ran = [
            self.resolve,
            self.plan,
            *self.shards,
            *self.isolated,
            self.assemble,
            self.decide,
            self.publish,
            self.conclude,
        ]
        failed = self.lost is not None or any(phase is not None and phase.returncode != 0 for phase in ran)
        return "failure" if failed else "success"


LIFECYCLE = re.compile(
    r"fern-goldens-weekly: (comparison [0-9]+/[0-9]+ \(.*?\)(?: \(again, alone\))?) (started|ended): "
)


def lifecycle_events(lines: list[str]) -> list[tuple[str, str]]:
    """Each comparison's `started` and `ended` line as `(label, moment)`, in
    log order. Ordering is asserted over these alone: a heartbeat or a stop is
    progress a slow runner may print between any two of them."""
    return [(found[1], found[2]) for found in map(LIFECYCLE.search, lines) if found]


def planned_jobs(path: Path) -> dict[str, Any]:
    """The plan at `path`, its `shards` list split into the shards and the
    isolated jobs recorded after them, each marked `isolated`."""
    # A JSON object whose fields the plan phase wrote: `Any` is json's own value type.
    record: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    jobs = record["shards"]
    record["shards"] = [job for job in jobs if not job.get("isolated")]
    record["isolated"] = [job for job in jobs if job.get("isolated")]
    return record


def write_executable(path: Path, source: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(source).lstrip(), encoding="utf-8", newline="\n")
    path.chmod(0o755)


@unittest.skipIf(os.name == "nt", "the weekly workflow runs its scripts on Linux")
@unittest.skipUnless(
    CROZIER.is_file(), f"build crozier first: {CROZIER} (crozier:build, which this suite's test target depends on)"
)
class WeeklyRunTests(unittest.TestCase):
    # The seed tree and the stand-in's Fern trees, built once for the class:
    # every case starts from a copy of the same committed references.
    pristine: tempfile.TemporaryDirectory[str] | None = None

    @classmethod
    def tearDownClass(cls) -> None:
        if cls.pristine is not None:
            cls.pristine.cleanup()
            cls.pristine = None

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.scratch = Path(self.temporary.name)
        git_config = self.scratch / "gitconfig"
        git_config.write_text(
            "[maintenance]\n\tauto = false\n[receive]\n\tautoGc = false\n"
            "[user]\n\tname = Weekly Test\n\temail = weekly@example.test\n[init]\n\tdefaultBranch = main\n",
            encoding="utf-8",
        )
        patched = unittest.mock.patch.dict(os.environ, {"GIT_CONFIG_GLOBAL": str(git_config)})
        patched.start()
        self.addCleanup(patched.stop)
        self.bin = self.scratch / "bin"
        write_executable(self.bin / "fern", FERN)
        write_executable(self.bin / "gh", GH)
        write_executable(self.bin / "just", JUST)
        write_executable(self.bin / "curl", CURL)
        write_executable(self.bin / "docker", "#!/bin/sh\nexit 0\n")
        self.fern = self.scratch / "fern.json"
        self.gh_state = self.scratch / "gh.json"
        self.remote = self.scratch / "remote.git"
        self.clones = 0
        # A CORPUS.md row's document is what it fetches; the copy beside it is crozier's input.
        self.served = {"example.test/beta/": DOCUMENT.format(title="Beta Lanterns")}
        self.refusal_rule = {"check": [1, "Default value '-createdAt' is not a valid enum value"], "generate": [1, ""]}
        cls = type(self)
        if cls.pristine is None:
            cls.pristine = tempfile.TemporaryDirectory()
            self.trees = Path(cls.pristine.name) / "fern-trees"
            self.stand_in({"rules": {"probe": self.refusal_rule}})
            self.build_seed(Path(cls.pristine.name) / "seed")
        self.trees = Path(cls.pristine.name) / "fern-trees"
        self.seed = self.scratch / "seed"
        shutil.copytree(Path(cls.pristine.name) / "seed", self.seed, symlinks=True)
        self.stand_in({"rules": {"probe": self.refusal_rule}})

    def stand_in(self, config: dict[str, object]) -> None:
        """The stood-in Fern's behaviour for the next generation."""
        self.fern.write_text(
            json.dumps({"trees": str(self.trees), "calls": str(self.scratch / "fern-calls.jsonl"), **config}),
            encoding="utf-8",
        )

    def fern_tree(self, title: str, spec: Path) -> None:
        """Fern's tree for one document, as the stand-in writes it: crozier's own
        output in Fern's spelling (its header comment, `X-Fern-*` identity
        headers and no published SDK name or version)."""
        out = self.trees / title
        subprocess.run(
            [str(CROZIER), "--no-config", "generate", "--spec", str(spec), "--output", str(out)],
            check=True,
            capture_output=True,
        )
        for path in out.rglob("*.py"):
            text = path.read_text(encoding="utf-8").replace(
                "auto-generated by crozier from an OpenAPI document", "auto-generated by Fern from our API Definition"
            )
            if path.name == "client_wrapper.py":
                text = re.sub(r'(?m)^\s+"X-Crozier-SDK-(Name|Version)": .*\n', "", text).replace(
                    "X-Crozier-", "X-Fern-"
                )
            path.write_text(text, encoding="utf-8")

    def build_seed(self, root: Path) -> None:
        for path in MIRRORED:
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(REPO / path, root / path)
        (root / "assets/scaffolding").mkdir(parents=True)
        (root / "assets/scaffolding/metadata.json").write_text(
            json.dumps({**RECORD, "cliVersion": OLD.cli, "generatorVersion": OLD.generator}, indent=2) + "\n",
            encoding="utf-8",
        )
        # As the repository's own: a mirrored tool's imported sibling leaves
        # bytecode beside it, which no shard reports as written.
        (root / ".gitignore").write_text("/.local\n/target\n__pycache__/\n", encoding="utf-8")
        (root / "justfile").write_text("default:\n    @true\n", encoding="utf-8")
        fixtures = root / "tests/fixtures"
        (fixtures / "CORPUS.md").write_text(
            "# Corpus\n\n| # | name | method | source | pinned ref | license | decision | shapes |\n"
            "|---:|---|---|---|---|---|---|---|\n"
            "| 1 | `beta` | test | https://example.test/beta/openapi.yaml | `1` | MIT | link-ok | beta |\n",
            encoding="utf-8",
        )
        (fixtures / "flat-goldens.txt").write_text("# fixture|spec\n", encoding="utf-8")
        (fixtures / "fern-generator-config.txt").write_text("# fixture|audiences|…\n", encoding="utf-8")
        (fixtures / "departures-ledger.tsv").write_text(
            f"{LEDGER_HEADER}\n{LEDGER_ROW.format(line=3)}\n", encoding="utf-8"
        )
        (fixtures / "fern-pair-checks.tsv").write_text(
            "fern_cli_version\tfern_python_sdk_version\tchecked_on\toutcome\n", encoding="utf-8"
        )
        compare = 'spec: ./openapi.yml\nreference:\n  command: cp -R {tree}/. "$CROZIER_REFERENCE_OUTPUT"\n'
        for fixture, title in (("alpha", "Alpha Lanterns"), ("beta", "Beta Lanterns")):
            # An empty golden directory is what lists the fixture in the corpus family.
            (fixtures / fixture / "expected").mkdir(parents=True)
            (fixtures / fixture / "openapi.yml").write_text(DOCUMENT.format(title=title), encoding="utf-8")
            (fixtures / fixture / "crozier.yml").write_text(compare.format(tree="expected"), encoding="utf-8")
            self.fern_tree(title, fixtures / fixture / "openapi.yml")
        handwritten = root / "docs/openapi-surface/handwritten/lantern"
        handwritten.mkdir(parents=True)
        (handwritten / "openapi.yml").write_text(DOCUMENT.format(title="Harbour Lanterns"), encoding="utf-8")
        (handwritten / "crozier.yml").write_text(compare.format(tree="fern-expected"), encoding="utf-8")
        # Placeholder provenance the recipe restates when it generates the tree.
        placeholder = 'fern_cli_version = "0.0.0"\nfern_python_sdk_version = "0.0.0"\n'  # certified-pair: stand-in
        (handwritten / "evidence.toml").write_text(placeholder + 'digest = "' + "0" * 64 + '"\n', encoding="utf-8")
        self.fern_tree("Harbour Lanterns", handwritten / "openapi.yml")
        measured = root / "docs/fern-measurements" / MEASUREMENT
        measured.mkdir(parents=True)
        (measured / "openapi.yml").write_text(DOCUMENT.format(title="Measured Lanterns"), encoding="utf-8")
        (measured / "crozier.yml").write_text(compare.format(tree="fern-expected"), encoding="utf-8")
        (root / "docs/fern-measurements/cases.tsv").write_text(
            "case\tdocument\tenum_type\tlayout\toverlay\n"
            f"{MEASUREMENT}\tdocs/fern-measurements/{MEASUREMENT}/openapi.yml\tpython-enums\tpackaged\t-\n",
            encoding="utf-8",
        )
        self.fern_tree("Measured Lanterns", measured / "openapi.yml")
        probes = root / "docs/openapi-surface/probes"
        probes.mkdir(parents=True)
        (probes / f"{PROBE}.yml").write_text(DOCUMENT.format(title="Probe Lanterns"), encoding="utf-8")
        (probes / f"{PROBE}.crozier.yml").write_text(
            f'spec: ./{PROBE}.yml\nreference:\n  command: cp -R ../probe-expected/{PROBE}/. "$CROZIER_REFERENCE_OUTPUT"\n',
            encoding="utf-8",
        )
        (root / "docs/openapi-surface/probe-expected").mkdir(parents=True)
        (root / "docs/openapi-surface/probe-expected/MANIFEST.tsv").write_text(
            "key\tform\tverdict\tartifact\tcontrol\tdigest\n"
            f"{PROBE}\ttree\tmatch\tdocs/openapi-surface/probe-expected/{PROBE}\t—\t0\n",
            encoding="utf-8",
        )
        self.fern_tree("Probe Lanterns", probes / f"{PROBE}.yml")
        authored = root / "docs/openapi-surface/authored-probes" / AUTHORED
        authored.mkdir(parents=True)
        (authored / "openapi.yml").write_text(DOCUMENT.format(title="Authored Lanterns"), encoding="utf-8")
        (authored / "crozier.yml").write_text(compare.format(tree="fern-expected"), encoding="utf-8")
        self.fern_tree("Authored Lanterns", authored / "openapi.yml")
        departure = root / "docs/departures/evidence" / DEPARTURE
        departure.mkdir(parents=True)
        (departure / "openapi.yml").write_text(DOCUMENT.format(title="Departed Lanterns"), encoding="utf-8")
        (departure / "fern-reference.json").write_text("{}\n", encoding="utf-8")
        (departure / "crozier.yml").write_text(compare.format(tree="fern-reference"), encoding="utf-8")
        self.fern_tree("Departed Lanterns", departure / "openapi.yml")
        registry = root / "docs/fern-refusals"
        (registry / REFUSAL_CLASS).mkdir(parents=True)
        real = REPO / "docs/fern-refusals"
        classes = (real / "classes.tsv").read_text(encoding="utf-8").splitlines()
        row = next(line for line in classes if line.startswith(f"{REFUSAL_CLASS}\t"))
        (registry / "classes.tsv").write_text(f"{classes[0]}\n{row}\n", encoding="utf-8")
        findings = (real / "findings.tsv").read_text(encoding="utf-8").splitlines()[0]
        (registry / "findings.tsv").write_text(f"{findings}\n", encoding="utf-8")
        shutil.copy2(real / REFUSAL_CLASS / "probe.yml", registry / REFUSAL_CLASS / "probe.yml")
        (root / "tools/fern-goldens/decision-gates.tsv").write_text(GATES, encoding="utf-8")
        # The committed references: what the recipe writes at the older pair.
        target = root / "target/release"
        target.mkdir(parents=True)
        (target / "crozier").symlink_to(CROZIER)
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        environment = self.environment(root)
        for family in (
            "corpus",
            "handwritten",
            "measurements",
            "probes",
            "authored-probes",
            "departure-evidence",
            "refusals",
        ):
            generated = subprocess.run(
                [sys.executable, str(root / "tools/fern-goldens/fern-references.py"), "generate", family],
                cwd=root,
                env=environment,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(0, generated.returncode, generated.stdout + generated.stderr)
        shutil.rmtree(root / ".local", ignore_errors=True)

    def add_refused_class(self) -> None:
        """A refusal class whose probe crozier generates from, its record what
        the recipe writes when the stand-in Fern refuses that probe."""
        registry = self.seed / "docs/fern-refusals"
        classes = (registry / "classes.tsv").read_text(encoding="utf-8").splitlines()
        cells = classes[1].split("\t")
        header = classes[0].split("\t")
        cells[header.index("class")] = "lantern-refused"
        cells[header.index("diagnostic")] = "Lantern <…> cannot be lit"
        cells[header.index("fern_stage")], cells[header.index("fern_exit")] = "generate", "1"
        (registry / "classes.tsv").write_text("\n".join([*classes, "\t".join(cells)]) + "\n", encoding="utf-8")
        (registry / "lantern-refused").mkdir()
        (registry / "lantern-refused/probe.yml").write_text(DOCUMENT.format(title="Refused Lanterns"), encoding="utf-8")
        refused = {"generate": [1, "Lantern 'harbour' cannot be lit"]}
        self.stand_in({"rules": {"probe": self.refusal_rule, "Refused Lanterns": refused}})
        generated = subprocess.run(
            [
                sys.executable,
                str(self.seed / "tools/fern-goldens/fern-references.py"),
                "generate",
                "refusals",
                "lantern-refused",
            ],
            cwd=self.seed,
            env=self.environment(self.seed),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, generated.returncode, generated.stderr)
        shutil.rmtree(self.seed / ".local", ignore_errors=True)

    def publish_seed(self, root: Path | None = None) -> None:
        root = root or self.seed
        self.git(root, "add", "-A")
        self.git(root, "commit", "-qm", "seed")
        subprocess.run(["git", "init", "-q", "--bare", str(self.remote)], check=True)
        self.git(root, "push", "-q", str(self.remote), "HEAD:refs/heads/main")

    def clone(self) -> Path:
        """A job's checkout: a fresh clone of the remote's `main`, with the
        release crozier the job would build beside it."""
        self.clones += 1
        root = self.scratch / f"job-{self.clones}"
        subprocess.run(["git", "clone", "-q", str(self.remote), str(root)], check=True)
        (root / "target/release").mkdir(parents=True)
        (root / "target/release/crozier").symlink_to(CROZIER)
        return root

    def environment(self, root: Path, **updates: str) -> dict[str, str]:
        env = {
            **os.environ,
            "PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}",
            "CROZIER_FERN_WEEKLY_ROOT": str(root),
            "CROZIER_FERN_GOLDENS_ROOT": str(root),
            "CROZIER_FERN_NO_DOCKER_SHIM": "1",
            "STAND_IN_FERN": str(self.fern),
            "GH_STATE": str(self.gh_state),
            "GH_TOKEN": "stand-in-token",
            "SERVED_DOCUMENTS": json.dumps(getattr(self, "served", {})),
            # The certified-tree store a generation publishes to stays in scratch,
            # never the host's own cache.
            "XDG_CACHE_HOME": str(self.scratch / "cache"),
        }
        env.pop("GITHUB_RUN_ID", None)
        env.update(updates)
        return {key: value for key, value in env.items() if value != "<unset>"}

    @staticmethod
    def git(root: Path, *args: str) -> str:
        return subprocess.run(
            ["git", "-C", str(root), *args], check=True, capture_output=True, text=True, encoding="utf-8"
        ).stdout.strip()

    def phase(self, root: Path, *args: str, **env: str) -> subprocess.CompletedProcess[str]:
        summary = self.scratch / "summary.md"
        return subprocess.run(
            [sys.executable, str(root / "tools/fern-goldens/weekly.py"), *args, "--summary", str(summary)],
            cwd=root,
            env=self.environment(root, **env),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def summary(self) -> str:
        path = self.scratch / "summary.md"
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def run_workflow(
        self, items: str = "", *, stop_after: str = "", lose: str = "", decide_jobs: str = "", **env: str
    ) -> Journey:
        """The workflow's jobs in order, each in its own checkout, stopping
        where a job's failure stops the workflow as its `needs` and `if` do: a
        red assembly or decision skips every phase after it, and the conclusion
        runs after any decision. `lose` names an item, `family:item`, whose
        shard's or isolated job's runner dies before uploading anything, so its
        artifact never reaches the assembly. Each isolated job runs beside the
        shards as the workflow's `isolated` job does, through the same phase."""
        artifacts = self.scratch / f"artifacts-{self.clones}"
        outputs = artifacts / "outputs"
        artifacts.mkdir()
        state = Journey(artifacts)
        planner = self.clone()
        resolved = self.phase(
            planner,
            "resolve",
            "--ref",
            "refs/heads/main",
            "--cli-version",
            CANDIDATE.cli,
            "--generator-version",
            CANDIDATE.generator,
            "--items",
            items,
            "--github-output",
            str(outputs),
            *(() if env.pop("NO_TOKEN", "") else ("--token-present",)),
            **env,
        )
        state.resolve = resolved
        values = (
            dict(line.split("=", 1) for line in outputs.read_text(encoding="utf-8").splitlines())
            if outputs.exists()
            else {}
        )
        if resolved.returncode != 0 or values.get("run") != "true" or stop_after == "resolve":
            return state
        plan = artifacts / "plan.json"
        planned = self.phase(
            planner,
            "plan",
            "--items",
            items,
            "--cli",
            values["cli"],
            "--generator",
            values["generator"],
            "--base",
            self.git(planner, "rev-parse", "HEAD"),
            "--output",
            str(plan),
            "--github-output",
            str(scheduled := artifacts / "plan-outputs"),
            **env,
        )
        state.plan = planned
        if planned.returncode != 0:
            return state
        # The jobs start as the workflow starts them: from the plan step's
        # outputs, each job's `if:` reading its count and its matrix the list.
        given = dict(line.split("=", 1) for line in scheduled.read_text(encoding="utf-8").splitlines())
        planned = planned_jobs(plan)
        by_index = {job["index"]: job for job in (*planned["shards"], *planned["isolated"])}
        shard_indices = json.loads(given["matrix"])["shard"] if given["shards"] != "0" else []
        isolated_include = json.loads(given["isolated_matrix"])["include"] if given["isolated"] != "0" else []
        self.assertEqual(
            ([job["index"] for job in planned["shards"]], len(planned["shards"])),
            (shard_indices, int(given["shards"])),
        )
        self.assertEqual(
            [
                {"index": job["index"], "item": f"{e['family']}:{e['item']}"}
                for job in planned["isolated"]
                for e in job["items"]
            ],
            isolated_include,
        )
        self.assertEqual(len(isolated_include), int(given["isolated"]))
        jobs = [("shard", by_index[index]) for index in shard_indices]
        jobs += [("isolated", by_index[entry["index"]]) for entry in isolated_include]
        for kind, shard in jobs:
            job = self.clone()
            uploaded = artifacts / f"fern-goldens-{kind}-{shard['index']}"
            result = self.phase(
                job, "shard", "--plan", str(plan), "--index", str(shard["index"]), "--output", str(uploaded), **env
            )
            (state.shards if kind == "shard" else state.isolated).append(result)
            if lose in {f"{entry['family']}:{entry['item']}" for entry in shard["items"]}:
                state.lost = shard["index"]
                shutil.rmtree(uploaded)
        if stop_after == "shards":
            return state
        bundle = artifacts / "bundle"
        assembled = self.phase(
            self.clone(), "assemble", "--plan", str(plan), "--shards", str(artifacts), "--output", str(bundle), **env
        )
        state.assemble = assembled
        if assembled.returncode != 0 or stop_after == "assemble":
            return state
        decider = self.clone()
        applied = self.phase(decider, "apply", "--bundle", str(bundle), **env)
        state.apply = applied
        self.assertEqual(0, applied.returncode, applied.stderr)
        decision = artifacts / "decision"
        jobs = ("--jobs", decide_jobs) if decide_jobs else ()
        decided = self.phase(decider, "decide", "--bundle", str(bundle), "--output", str(decision), *jobs, **env)
        state.decide = decided
        state.decision = (
            json.loads((decision / "decision.json").read_text(encoding="utf-8"))
            if (decision / "decision.json").exists()
            else None
        )
        if decided.returncode != 0 or stop_after == "decide":
            return state
        if values.get("complete") == "true":
            state.publish = self.publish(bundle, decision, **env)
        state.conclude = self.phase(self.clone(), "conclude", "--decision", str(decision), **env)
        return state

    def publish(self, bundle: Path, decision: Path, **env: str) -> subprocess.CompletedProcess[str]:
        return self.phase(
            self.clone(),
            "publish",
            "--bundle",
            str(bundle),
            "--decision",
            str(decision),
            "--repo",
            "owner/crozier",
            "--checked-on",
            "2026-10-19",
            **env,
        )

    def pulls(self) -> list[dict[str, Any]]:
        """The stood-in GitHub's pull requests, as the JSON gh returns them (so
        `Any`: each field's type is gh's)."""
        return json.loads(self.gh_state.read_text(encoding="utf-8"))["pulls"] if self.gh_state.exists() else []

    def remote_branches(self) -> list[str]:
        listed = self.git(self.remote, "for-each-ref", "--format=%(refname:short)", "refs/heads")
        return sorted(listed.splitlines())

    def remote_file(self, ref: str, path: str) -> str:
        return self.git(self.remote, "show", f"{ref}:{path}")

    def assert_untouched(self) -> None:
        self.assertEqual(["main"], self.remote_branches())
        self.assertEqual([], self.pulls())
        self.assertEqual(1, int(self.git(self.remote, "rev-list", "--count", "main")))

    def test_no_diff_adopts_the_pair_through_one_pull_request_with_auto_merge_enabled(self) -> None:
        """References that differ from the committed ones only where crozier's
        engine finds no difference — provenance, `generatorConfig`, the SDK
        identity headers — plus a byte difference crozier matches, across two
        shards, adopt the pair in one change set Fern and crozier both agree on."""
        timings = self.seed / "tools/fern-goldens/generation-seconds.tsv"
        timings.write_text(
            "family\titem\tseconds\ncorpus\talpha\t4000.0\ncorpus\tbeta\t10.0\nhandwritten\tlantern\t4000.0\n"
            f"refusals\t{REFUSAL_CLASS}\t10.0\n"
            + "".join(f"{family}\t{item}\t10.0\n" for family, item in sorted(OTHER_FAMILIES)),
            encoding="utf-8",
        )
        self.publish_seed()
        self.stand_in(
            {"rules": {"probe": self.refusal_rule}, "sdk_headers": True, "generator_config": {"stand_in_revision": 2}}
        )
        state = self.run_workflow()
        self.assertEqual(2, len(state.shards), "two 4,000-second items cannot share one shard")
        self.assertEqual("match", state.outcome(), state.ran("decide").stdout + self.summary())
        published = state.ran("publish")
        self.assertEqual(0, published.returncode, published.stderr + self.summary())

        self.assertEqual(["fern-goldens/update", "main"], self.remote_branches())
        self.assertEqual(1, int(self.git(self.remote, "rev-list", "--count", "main")), "nothing is pushed to main")
        (pull,) = self.pulls()
        title = f"test(fern-goldens): regenerate at Fern CLI {CANDIDATE.cli} / fern-python-sdk {CANDIDATE.generator}"
        self.assertEqual((title, "fern-goldens/update", "main"), (pull["title"], pull["head"], pull["base"]))
        self.assertEqual([{"name": "fern-goldens"}], pull["labels"])
        self.assertEqual({"mergeMethod": "SQUASH"}, pull["autoMergeRequest"])
        self.assertIn("**No diff**", pull["body"])

        branch = "fern-goldens/update"
        self.assertEqual(1, int(self.git(self.remote, "rev-list", "--count", f"main..{branch}")))
        changed = self.git(self.remote, "diff", "--name-only", f"main...{branch}").splitlines()
        metadata = json.loads(self.remote_file(branch, "assets/scaffolding/metadata.json"))
        self.assertEqual(CANDIDATE, (metadata["cliVersion"], metadata["generatorVersion"]))
        checks = self.remote_file(branch, "tests/fixtures/fern-pair-checks.tsv").splitlines()
        self.assertEqual(f"{CANDIDATE.cli}\t{CANDIDATE.generator}\t2026-10-19\tmatch", checks[-1])
        for regenerated in (
            "tests/fixtures/alpha/expected/.fern/metadata.json",
            "tests/fixtures/alpha/expected/.crozier-fern-golden.json",
            "tests/fixtures/beta/expected/.crozier-fern-golden.json",
            "docs/openapi-surface/handwritten/lantern/fern-expected/.fern/metadata.json",
            "docs/openapi-surface/handwritten/lantern/evidence.toml",
            f"docs/fern-refusals/{REFUSAL_CLASS}/fern-refusal.txt",
            "tools/fern-goldens/generation-seconds.tsv",
            f"docs/fern-measurements/{MEASUREMENT}/fern-expected/.fern/metadata.json",
            f"docs/openapi-surface/probe-expected/{PROBE}/.fern/metadata.json",
            "docs/openapi-surface/probe-expected/MANIFEST.tsv",
            f"docs/openapi-surface/authored-probes/{AUTHORED}/fern-expected/.fern/metadata.json",
            f"docs/openapi-surface/authored-probes/{AUTHORED}/fern.log",
            f"docs/departures/evidence/{DEPARTURE}/fern-reference/.fern/metadata.json",
        ):
            self.assertIn(regenerated, changed)
        wrapper = next(
            path for path in changed if path.startswith("tests/fixtures/alpha/") and path.endswith("client_wrapper.py")
        )
        self.assertIn(f'"X-Fern-SDK-Version": "{CANDIDATE.generator}"', self.remote_file(branch, wrapper))
        # Its bytes differ from the committed tree's, which published no SDK name
        # or version; crozier's output still matches it.
        self.assertNotIn("X-Fern-SDK-Version", self.remote_file("main", wrapper))
        self.assertIn(
            f"fern_cli_version: {CANDIDATE.cli}",
            self.remote_file(branch, f"docs/fern-refusals/{REFUSAL_CLASS}/fern-refusal.txt"),
        )
        measured = self.remote_file(branch, "tools/fern-goldens/generation-seconds.tsv")
        self.assertRegex(measured, r"(?m)^corpus\talpha\t\d+\.\d$")
        self.assertNotIn("4000.0", measured)

        # The pair's drift check holds over that change set, as crozier's own does.
        merged = self.scratch / "merged"
        subprocess.run(["git", "clone", "-q", "-b", branch, str(self.remote), str(merged)], check=True)
        drift = subprocess.run(
            [sys.executable, str(merged / "tools/fern-goldens/certified_pair.py"), "check", str(merged)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual((0, ""), (drift.returncode, drift.stderr))

        # Once it merges, the pair is the certified one: the next run checks nothing.
        self.git(self.remote, "update-ref", "refs/heads/main", f"refs/heads/{branch}")
        again = self.run_workflow()
        self.assertEqual(0, again.ran("resolve").returncode)
        self.assertIsNone(again.plan)
        self.assertIn("is the certified pair already", again.ran("resolve").stdout)

    def synthetic_decision(
        self, gates: str, items: list[dict[str, Any]], *, files: Mapping[str, str] | None = None, **env: str
    ) -> tuple[Journey, Path, subprocess.CompletedProcess[str]]:
        """The workflow through its assembly, the assembled bundle then
        carrying `items` as its shards would have reported them, and the real
        `apply` and `decide` over it under `gates` (with the stand-in gate
        scripts at `gates/` in the tree)."""
        (self.seed / "gates").mkdir()
        write_executable(self.seed / "gates/bulk.sh", BULK_GATE)
        write_executable(self.seed / "gates/drift.sh", DRIFT_GATE)
        for path, text in (files or {}).items():
            (self.seed / path).write_text(text, encoding="utf-8")
        (self.seed / "tools/fern-goldens/decision-gates.tsv").write_text(gates, encoding="utf-8")
        self.publish_seed()
        state = self.run_workflow(stop_after="assemble")
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr)
        bundle = state.artifacts / "bundle"
        manifest = bundle / "bundle.json"
        record = json.loads(manifest.read_text(encoding="utf-8"))
        record["items"] += items
        manifest.write_text(json.dumps(record), encoding="utf-8")
        decider = self.clone()
        applied = self.phase(decider, "apply", "--bundle", str(bundle), **env)
        self.assertEqual(0, applied.returncode, applied.stderr)
        decision = state.artifacts / "decision"
        decided = self.phase(decider, "decide", "--bundle", str(bundle), "--output", str(decision), **env)
        state.decide = decided
        if (decision / "decision.json").is_file():
            state.decision = json.loads((decision / "decision.json").read_text(encoding="utf-8"))
        return state, decision, decided

    @staticmethod
    def item(family: str, name: str, status: str = "ok", detail: str = "", shard: int = 0) -> dict[str, Any]:
        """One item as a shard reports it (gh's and the tool's JSON, so `Any`)."""
        return {
            "family": family,
            "item": name,
            "status": status,
            "detail": detail,
            "seconds": 0.0,
            "changed": [],
            "log": f"logs/{family}/{name}.log" if status == "failed" else "",
            "shard": shard,
        }

    def test_thousands_of_failing_and_unchecked_items_publish_a_bounded_body_and_keep_every_one(self) -> None:
        """A week Fern changes every SDK: 3,200 failing items across four
        families and 1,000 unchecked, which run 42566793545's body could not
        hold, so no pull request opened. `decide` writes a body within the
        limit stating every family's total and the not-compared count, publish
        opens the pull request with it, and the decision keeps every item."""
        families = ("corpus", "handwritten", "measurements", "probes")
        count = 800
        gates = (
            "family\tscope\tverdict\tcommand\n"
            f"{ALL_FAMILIES}\tfamily\texit:0/3\tsh {{root}}/gates/bulk.sh {count} {' '.join(families)}\n"
        )
        failing = {family: [f"bulk-{family}-{n}" for n in range(count)] for family in families}
        lost = [self.item("corpus", f"lost-{n}", "not-generated", "shard 9 uploaded no result", 9) for n in range(900)]
        broken = [self.item("measurements", f"broken-{n}", "failed", f"missing document {n}") for n in range(100)]
        items = [self.item(family, name) for family, names in failing.items() for name in names] + lost + broken
        run = {"GITHUB_RUN_ID": "77", "GITHUB_REPOSITORY": "owner/crozier"}
        state, decision, decided = self.synthetic_decision(
            gates, items, GITHUB_RUN_ID=run["GITHUB_RUN_ID"], GITHUB_REPOSITORY=run["GITHUB_REPOSITORY"]
        )
        self.assertEqual(0, decided.returncode, decided.stderr)
        self.assertEqual("diff", state.outcome())
        self.assertEqual(failing, state.failing())
        self.assertEqual(
            sorted(entry["item"] for entry in lost + broken), sorted(entry["item"] for entry in state.unchecked())
        )
        body = (decision / "body.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(body), BODY_LIMIT)
        published = self.publish(state.artifacts / "bundle", decision, **run)
        self.assertEqual(0, published.returncode, published.stderr + self.summary())
        (pull,) = self.pulls()
        self.assertEqual(body, pull["body"])
        self.assertIsNone(pull["autoMergeRequest"])
        self.assertIn("Failing items: 3200.", body)
        for family in families:
            self.assertIn(f"- {family}: {count}\n", body)
            self.assertIn(f"- {family} ({count}): `bulk-{family}-0`", body)
        self.assertIn("- not compared: 1000 (1000 not checked, 0 corpus reference(s)", body)
        self.assertIn("1000 item(s) were not checked", body)
        self.assertIn("- **shard 9 uploaded no result** (its job failed or was cancelled before uploading): ", body)
        self.assertIn("900 reference(s) not compared (corpus 900)", body)
        self.assertIn(f"{3200 - 4 * 12} of 3200 failing item(s) left out of this body", body)
        self.assertRegex(body, r"\d+ of 1000 item\(s\) not checked left out of this body")
        self.assertIn("the run's `fern-goldens-decision` artifact (`decision.json`) lists every one", body)
        self.assertIn("[the workflow run](https://github.com/owner/crozier/actions/runs/77#artifacts)", body)
        self.assertIn("## Inventory", body)

    def test_a_bounded_overview_still_past_the_limit_is_trimmed_and_decide_still_writes_it(self) -> None:
        """Names so long that even the bounded samples overrun BODY_LIMIT:
        `decide` still exits 0, its body is cut at a line, says where the rest
        is and closes with the inventory, and the decision keeps every item."""
        families = ALL_FAMILIES.split(",")
        names = {family: [f"long-{family}-{n}-" + "n" * 700 for n in range(12)] for family in families}
        report = "".join(f"{name}: differs\n" for listed in names.values() for name in listed)
        gates = f"family\tscope\tverdict\tcommand\n{ALL_FAMILIES}\tfamily\texit:0/3\tsh {{root}}/gates/names.sh\n"
        items = [self.item(family, name) for family, listed in names.items() for name in listed]
        script = 'cat "$(dirname "$0")/names.txt"\nexit 3\n'
        state, decision, decided = self.synthetic_decision(
            gates, items, files={"gates/names.txt": report, "gates/names.sh": script}
        )
        self.assertEqual(0, decided.returncode, decided.stderr)
        self.assertEqual(names, state.failing())
        body = (decision / "body.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(body), BODY_LIMIT)
        trimmed = "… (trimmed to the pull request body limit; the run's `fern-goldens-decision` artifact"
        self.assertIn(trimmed, body)
        self.assertIn("## Inventory", body.split(trimmed, 1)[1])

    def assert_sections_bounded(self, count: int) -> tuple[str, dict[str, Any]]:
        """`decide` over `count` items of each section the body bounds: corpus
        references whose files were not compared, unchecked items, shards that
        uploaded nothing (one item each), reproduced and changed known
        failures, unfetchable references and refusal changes, each with a long
        name or reason."""
        pad = "x" * 160
        gates = (
            "family\tscope\tverdict\tcommand\n"
            "corpus\titem\tfixtures-report\tsh {root}/gates/drift.sh {item}\n"
            f"{ALL_FAMILIES}\tfamily\texit:0/3\tsh -c 'exit 0'\n"
        )
        reason = "y" * 400
        items = [
            *(self.item("corpus", f"drift-{pad}-{n}") for n in range(count)),
            *(self.item("handwritten", f"broken-{pad}-{n}", "failed", f"{reason} {n}") for n in range(count)),
            *(self.item("corpus", f"known-{pad}-{n}", "known-upstream-failure", "reproduced") for n in range(count)),
            *(
                self.item("corpus", f"changed-{pad}-{n}", "known-upstream-failure-changed", f"generates: {reason}")
                for n in range(count)
            ),
            *(
                self.item("probes", f"lost-{n}", "not-generated", f"shard {1000 + n} uploaded no result", 1000 + n)
                for n in range(count)
            ),
            *(self.item("corpus", f"gone-{pad}-{n}", "spec-unfetchable", f"404 {reason}") for n in range(count)),
            *(
                self.item("refusals", f"moved-{pad}-{n}", "refusal-changed", f"generates: {reason}")
                for n in range(count)
            ),
        ]
        _state, decision, decided = self.synthetic_decision(gates, items)
        self.assertEqual(0, decided.returncode, decided.stderr)
        recorded = json.loads((decision / "decision.json").read_text(encoding="utf-8"))
        drifted = [entry["item"] for entry in recorded["failing"]["corpus"] if entry.get("files_compared") is False]
        self.assertEqual(
            sorted(f"drift-{pad}-{n}" for n in range(count)), sorted(name for name in drifted if "drift-" in name)
        )
        self.assertEqual(2 * count, len(recorded["unchecked"]))
        self.assertEqual(count, len(recorded["known_changed"]))
        self.assertEqual(count, len([e for e in recorded["known_reproduced"] if e["item"].startswith("known-")]))
        self.assertEqual(count, len(recorded["unfetchable"]))
        self.assertEqual(count, len(recorded["refusals_changed"]))
        body = (decision / "body.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(body), BODY_LIMIT)
        return body, recorded

    def test_sections_each_past_the_body_limit_are_bounded_and_say_how_many_they_left_out(self) -> None:
        count = 400
        body, recorded = self.assert_sections_bounded(count)
        sections = {
            "reference(s) not compared": [e for e in recorded["failing"]["corpus"] if e.get("files_compared") is False],
            "item(s) not checked": recorded["unchecked"],
            "reproduced known failure(s)": recorded["known_reproduced"],
            "unfetchable reference(s)": recorded["unfetchable"],
            "refusal change(s)": recorded["refusals_changed"],
            "changed known failure(s)": recorded["known_changed"],
        }
        for what, entries in sections.items():
            with self.subTest(section=what):
                # Listed whole, this section alone would overrun the body.
                self.assertGreater(
                    sum(len(entry["item"]) + len(entry.get("detail", "")) for entry in entries), BODY_LIMIT
                )
                total = len(entries) + (what == "reproduced known failure(s)") * (
                    len(recorded["known_reproduced"]) - count
                )
                left = re.search(rf"(\d+) of {total} {re.escape(what)} left out of this body", body)
                self.assertIsNotNone(left, body)
                assert left is not None
                self.assertGreater(int(left[1]), 0)
        self.assertIn("## References not compared", body)
        self.assertIn(f"{count - 20} of {count} lost shard(s) left out of this body", body)
        for shard in range(1000, 1020):
            self.assertIn(f"- **shard {shard} uploaded no result** (its job failed or was cancelled", body)
        self.assertNotIn("**shard 1020 uploaded no result**", body)
        drifted = len(sections["reference(s) not compared"])
        unchecked = 2 * count
        self.assertIn(f"- not compared: {unchecked + drifted} ({unchecked} not checked, {drifted} corpus", body)

    def test_an_ordinary_small_decision_lists_every_item_in_full(self) -> None:
        body, recorded = self.assert_sections_bounded(3)
        self.assertNotIn("left out of this body", body)
        listed = [
            *(entry["item"] for entries in recorded["failing"].values() for entry in entries),
            *(entry["item"] for entry in recorded["unchecked"]),
            *(entry["item"] for entry in recorded["known_reproduced"]),
            *(entry["item"] for entry in recorded["unfetchable"]),
            *(entry["item"] for entry in recorded["refusals_changed"]),
            *(entry["item"] for entry in recorded["known_changed"]),
        ]
        for name in listed:
            self.assertIn(f"`{name}`", body)
        for entry in recorded["unchecked"]:
            self.assertIn(f"- {entry['family']} `{entry['item']}`: {entry['status']}: {entry['detail']}", body)
        for shard in range(1000, 1003):
            self.assertIn(f"- **shard {shard} uploaded no result** (its job failed or was cancelled", body)

    def test_large_diff_publication_accounts_for_every_kind_before_reports(self) -> None:
        self.publish_seed()
        state = self.run_workflow(stop_after="decide")
        decision_dir = state.artifacts / "decision"
        path = decision_dir / "decision.json"
        decision = json.loads(path.read_text(encoding="utf-8"))
        decision["outcome"] = "diff"
        decision["ledger"] = {
            "schema_version": decision["schema_version"],
            "outcome": "refused",
            "detail": "ledger recipe refused oversized test",
            "changes": [],
        }
        decision["failing"] = {
            "corpus": [{"item": f"large-{n}", "report": "mismatch " * 1000} for n in range(898)],
            "handwritten": [{"item": "broken-comparison", "report": "mismatch"}],
        }
        decision["failing"]["corpus"][0] = {
            "item": "uncompared-corpus",
            "report": "ledger drift",
            "ledger_drift": ["stale row"],
            "files_compared": False,
        }
        decision["refusals_changed"] = [{"item": "heap-exhausted", "detail": "unsettled"}]
        decision["unfetchable"] = [{"item": "subsloth", "detail": "unavailable"}]
        decision["unchecked"] = [
            {
                "family": "measurements",
                "item": "broken-input",
                "status": "failed",
                "detail": "missing document",
                "log": "missing.log",
            }
        ]
        decision["known_changed"] = [
            {"item": f"changed-upstream-{n}", "detail": "generates", "report": "new output" * 2000} for n in range(12)
        ]
        path.write_text(json.dumps(decision), encoding="utf-8")
        # Compose the artifact with the production composer, then hand it to
        # publish exactly as the workflow's decision job does.
        module = runpy.run_path(str(REPO / "tools/fern-goldens/weekly.py"))
        pair = module["Pair"](*CANDIDATE)
        composed = module["Decision"](pair, True, decision["bundle"])
        composed.failing = {
            family: [module["FailingItem"](**entry) for entry in entries]
            for family, entries in decision["failing"].items()
        }
        composed.refusals_changed = [module["RefusalChange"](**entry) for entry in decision["refusals_changed"]]
        composed.unfetchable = [module["Unfetchable"](**entry) for entry in decision["unfetchable"]]
        composed.unchecked = [module["Unchecked"].from_json(entry, "test") for entry in decision["unchecked"]]
        composed.known_changed = [module["KnownFailureChange"](**entry) for entry in decision["known_changed"]]
        composed.ledger = module["LedgerChange"].from_json(decision["ledger"], "test")
        bundle = module["read_bundle"](state.artifacts / "bundle")
        with unittest.mock.patch.dict(os.environ, {"GITHUB_RUN_ID": "77", "GITHUB_REPOSITORY": "owner/crozier"}):
            (decision_dir / "body.md").write_text(
                module["body"](composed, bundle, module["Pair"](*OLD)), encoding="utf-8"
            )
        published = self.publish(
            state.artifacts / "bundle", decision_dir, GITHUB_RUN_ID="77", GITHUB_REPOSITORY="owner/crozier"
        )
        self.assertEqual(0, published.returncode, published.stderr)
        (pull,) = self.pulls()
        body = pull["body"]
        self.assertLessEqual(len(body), 60000)
        overview = body.split("## Failing items", 1)[0]
        for name in (
            "heap-exhausted",
            "subsloth",
            "broken-input",
            "changed-upstream",
            "broken-comparison",
            "uncompared-corpus",
            "ledger recipe refused oversized test",
        ):
            self.assertIn(name, overview)
        for n in range(12):
            self.assertIn(f"changed-upstream-{n}", overview)
        self.assertIn("changed known failures: 12", overview)
        optional_omitted = re.search(r"(\d+) ledger or known-failure report\(s\) omitted", overview)
        self.assertIsNotNone(optional_omitted)
        assert optional_omitted is not None
        retained_optional = body.count(": what this carries</summary>")
        self.assertGreater(int(optional_omitted[1]), 0)
        self.assertGreater(retained_optional, 0)
        self.assertEqual(12, int(optional_omitted[1]) + retained_optional)
        self.assertIn("new output", body)

        self.assertIn("Failing items: 899", overview)
        self.assertIn("corpus: 898", overview)
        self.assertIn("handwritten: 1", overview)
        self.assertIn("fern-goldens-decision", overview)
        self.assertIn("https://github.com/owner/crozier/actions/runs/77#artifacts", overview)
        omitted = re.search(r"(\d+) failing item\(s\) omitted", overview)
        self.assertIsNotNone(omitted)
        assert omitted is not None
        self.assertEqual(899, int(omitted[1]) + body.count("<details><summary>report</summary>"))
        self.assertIsNone(pull["autoMergeRequest"])
        self.assertIn("label fern-goldens: created", published.stdout)

    def test_a_small_engine_difference_opens_a_diff_pull_request_naming_the_item(self) -> None:
        self.publish_seed()
        self.stand_in(
            {
                "rules": {"probe": self.refusal_rule},
                "tweaks": {
                    "Alpha Lanterns": [
                        ["types/lantern.py", "lit:", "lit_state:"],
                        ["core/force_multipart.py", None, None],
                    ]
                },
            }
        )
        state = self.run_workflow(GITHUB_RUN_ID="77", GITHUB_REPOSITORY="owner/crozier")
        self.assertEqual("diff", state.outcome())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr + self.summary())
        (pull,) = self.pulls()
        self.assertIn("Run: https://github.com/owner/crozier/actions/runs/77", pull["body"])
        self.assertIsNone(pull["autoMergeRequest"], "a diff is never auto-merged")
        self.assertEqual("fern-goldens/update", pull["head"])
        self.assertEqual([{"name": "fern-goldens"}], pull["labels"])
        self.assertIn(CANDIDATE.cli, pull["title"])
        self.assertIn(CANDIDATE.generator, pull["title"])
        failing = pull["body"].split("## Failing items", 1)[1].split("## Inventory", 1)[0]
        self.assertIn("### corpus (1)", failing)
        self.assertIn("- `alpha`", failing)
        self.assertIn("mismatched", failing, "the engine's own report is quoted")
        self.assertIn("types/lantern.py", failing)
        self.assertNotIn("handwritten", failing)
        branch = "fern-goldens/update"
        metadata = json.loads(self.remote_file(branch, "assets/scaffolding/metadata.json"))
        self.assertEqual(CANDIDATE, (metadata["cliVersion"], metadata["generatorVersion"]))
        lantern = next(
            path
            for path in self.git(self.remote, "ls-tree", "-r", "--name-only", branch).splitlines()
            if path.startswith("tests/fixtures/alpha/expected/") and path.endswith("types/lantern.py")
        )
        self.assertIn("lit_state:", self.remote_file(branch, lantern))
        # A file Fern no longer writes is deleted from the tree the pull request carries.
        removed = lantern.replace("types/lantern.py", "core/force_multipart.py")
        self.assertTrue(self.remote_file("main", removed))
        tree = self.git(self.remote, "ls-tree", "-r", "--name-only", branch).splitlines()
        self.assertNotIn(removed, tree)
        self.assertIn("core/force_multipart.py", failing, "crozier still emits it, which the engine reports")
        self.assertEqual(
            "fern_cli_version\tfern_python_sdk_version\tchecked_on\toutcome",
            self.remote_file(branch, "tests/fixtures/fern-pair-checks.tsv"),
            "a diff records no checked pair",
        )

    def test_a_departures_ledger_regenerated_with_changed_rows_is_a_diff_carrying_it(self) -> None:
        """`apply` regenerates the departures ledger over the laid-down
        references with the repository's recipe; rows it changes from main's
        make the run a diff, never a match, and the pull request carries the
        regenerated ledger and names each changed row."""
        self.publish_seed()
        moved = LEDGER_ROW.format(line=4)
        inventory = "docs/departures/evidence/invalid-example-values/inventory.tsv"
        value = "tests/fixtures/alpha/expected\tsrc/fern/types/lantern.py\tnot-a-date"
        state = self.run_workflow(LEDGER_ROWS=json.dumps([moved]), LEDGER_INVENTORY=json.dumps([value]))
        self.assertRegex(
            state.ran("apply").stdout,
            r"departures ledger: `just departures-ledger` started; .*\n.*departures ledger: regenerated in [0-9.]+s; "
            r".*\n.*applied 8 item\(s\) at .*; departures ledger regenerated\n$",
        )
        self.assertEqual("diff", state.outcome(), self.summary())
        self.assertEqual({}, state.failing(), "every comparison passes: only the ledger differs")
        ledger = state.recorded()["ledger"]
        assert isinstance(ledger, dict)
        self.assertEqual("regenerated", ledger["outcome"])
        self.assertNotIn("text_diffs_omitted", state.recorded(), "no comparison here ran summary-only")
        self.assertEqual(
            [
                {
                    "path": "tests/fixtures/departures-ledger.tsv",
                    "added": [moved],
                    "removed": [LEDGER_ROW.format(line=3)],
                },
                {"path": inventory, "added": [value], "removed": []},
            ],
            ledger["changes"],
        )
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr + self.summary())
        (pull,) = self.pulls()
        self.assertIsNone(pull["autoMergeRequest"], "a changed ledger is never auto-merged")
        self.assertIn("the departures ledger regenerated with 3 row(s) changed", pull["body"])
        section = pull["body"].split("## Departures ledger", 1)[1].split("## Inventory", 1)[0]
        self.assertIn("tests/fixtures/departures-ledger.tsv: 1 row(s) added, 1 removed", section)
        self.assertIn(f"+ {moved}", section)
        self.assertIn(f"- {LEDGER_ROW.format(line=3)}", section)
        self.assertEqual(
            f"{LEDGER_HEADER}\n{moved}",
            self.remote_file("fern-goldens/update", "tests/fixtures/departures-ledger.tsv"),
            "the pull request carries the regenerated ledger",
        )
        self.assertEqual(f"golden\tfile\tvalue\n{value}", self.remote_file("fern-goldens/update", inventory))
        self.assertIn(f"{inventory}: 1 row(s) added, 0 removed", section)
        self.assertIn("- departures ledger: regenerated with 3 row(s) changed", self.summary())
        self.assertEqual("success", state.status())
        # The artifact reached through a link, as macOS's temporary directories
        # are (`/var` is one), still carries its own regular file.
        alias = self.scratch / "decision-alias"
        alias.symlink_to(state.artifacts / "decision", target_is_directory=True)
        again = self.publish(state.artifacts / "bundle", alias)
        self.assertEqual(0, again.returncode, again.stderr)
        # The publication lays only the decision artifact's own regular file.
        carried = state.artifacts / "decision/ledger/tests/fixtures/departures-ledger.tsv"
        linked = state.artifacts / "decision/ledger/tests"
        # A link to a directory inside the artifact: still a link, so refused.
        moved_tests = state.artifacts / "decision/ledger/moved-tests"
        linked.rename(moved_tests)
        linked.symlink_to(moved_tests, target_is_directory=True)
        refused = self.publish(state.artifacts / "bundle", state.artifacts / "decision")
        self.assertEqual(1, refused.returncode, refused.stdout)
        self.assertIn(
            "the decision carries no regular file ledger/tests/fixtures/departures-ledger.tsv", refused.stderr
        )
        linked.unlink()
        moved_tests.rename(linked)
        outside = self.scratch / "elsewhere.tsv"
        outside.write_text("anything on the runner\n", encoding="utf-8")
        carried.unlink()
        carried.symlink_to(outside)
        for case in ("a link", "missing"):
            with self.subTest(case):
                refused = self.publish(state.artifacts / "bundle", state.artifacts / "decision")
                self.assertEqual(1, refused.returncode, refused.stdout)
                self.assertIn(
                    "the decision carries no regular file ledger/tests/fixtures/departures-ledger.tsv", refused.stderr
                )
                carried.unlink(missing_ok=True)

    def test_a_ledger_change_past_the_body_limit_lists_the_first_rows_and_keeps_every_row(self) -> None:
        """The pull request body lists the first changed rows of a ledger
        output and how many more; the decision artifact keeps every one."""
        self.publish_seed()
        rows = [LEDGER_ROW.format(line=line) for line in range(10, 80)]
        state = self.run_workflow(LEDGER_ROWS=json.dumps(rows))
        self.assertEqual("diff", state.outcome(), self.summary())
        ledger = state.recorded()["ledger"]
        assert isinstance(ledger, dict)
        (change,) = ledger["changes"]
        self.assertEqual((rows, [LEDGER_ROW.format(line=3)]), (change["added"], change["removed"]))
        (pull,) = self.pulls()
        section = pull["body"].split("## Departures ledger", 1)[1].split("## Inventory", 1)[0]
        self.assertIn(f"+ {rows[59]}", section)
        self.assertNotIn(f"+ {rows[60]}", section)
        self.assertIn("… 11 more (the decision artifact lists them all)", section)

    def test_a_decision_naming_a_ledger_change_the_recipe_cannot_write_publishes_nothing(self) -> None:
        """publish reads the decision's ledger changes: one naming a path outside
        the repository or a file the ledger recipe never writes, or rows that are
        not strings, is refused before anything reaches the remote."""
        self.publish_seed()
        state = self.run_workflow(stop_after="decide", LEDGER_ROWS=json.dumps([LEDGER_ROW.format(line=4)]))
        self.assertEqual("diff", state.outcome(), self.summary())
        record = state.artifacts / "decision/decision.json"
        written = json.loads(record.read_text(encoding="utf-8"))
        (change,) = written["ledger"]["changes"]
        for case, altered, message in (
            ("outside the repository", {"path": "../escape.tsv"}, "'../escape.tsv' is no path inside the repository"),
            ("no recipe output", {"path": "README.md"}, "README.md is no file the ledger recipe writes"),
            ("rows that are not strings", {"added": [1]}, "`added` must be a list of strings"),
        ):
            with self.subTest(case):
                ledger = {**written["ledger"], "changes": [{**change, **altered}]}
                record.write_text(json.dumps({**written, "ledger": ledger}), encoding="utf-8")
                refused = self.publish(state.artifacts / "bundle", state.artifacts / "decision")
                self.assertEqual(1, refused.returncode, refused.stdout)
                self.assertIn(message, refused.stderr)
                self.assert_untouched()

    def test_a_decision_without_applys_ledger_record_is_refused_and_publishes_nothing(self) -> None:
        """decide reads the ledger recipe's outcome `apply` recorded: missing,
        unreadable or of another schema, it refuses to decide."""
        self.publish_seed()
        state = self.run_workflow(stop_after="assemble")
        decider = self.clone()
        bundle = state.artifacts / "bundle"
        self.assertEqual(0, self.phase(decider, "apply", "--bundle", str(bundle)).returncode)
        record = decider / ".local/fern-goldens-weekly/ledger.json"
        written = json.loads(record.read_text(encoding="utf-8"))
        for case, mutate, message in (
            ("missing", record.unlink, "is missing; run `apply` before `decide`"),
            ("unreadable", lambda: record.write_text("{", encoding="utf-8"), "ledger record"),
            (
                "another schema",
                lambda: record.write_text(json.dumps({**written, "schema_version": 4}), encoding="utf-8"),
                "is no ledger record of this tool's schema; re-run `apply`",
            ),
            (
                "an unknown outcome",
                lambda: record.write_text(json.dumps({**written, "outcome": "skipped"}), encoding="utf-8"),
                "outcome 'skipped' is none of regenerated, refused",
            ),
        ):
            with self.subTest(case):
                record.write_text(json.dumps(written), encoding="utf-8")
                mutate()
                output = self.scratch / f"decision-{case.replace(' ', '-')}"
                decided = self.phase(decider, "decide", "--bundle", str(bundle), "--output", str(output))
                self.assertEqual(1, decided.returncode, decided.stdout)
                self.assertIn(message, decided.stderr)
                self.assertFalse((output / "decision.json").exists(), "nothing a publication could read")
        self.assert_untouched()

    def test_a_refused_ledger_recipe_keeps_mains_ledger_and_drift_is_a_diff_naming_corpora_not_compared(
        self,
    ) -> None:
        """The recipe refuses while any comparison fails, so main's ledger is
        kept and the refusal recorded; the corpus reporter then names that
        ledger's drifted rows, which stop it before it compares the corpus's
        files: a difference naming the rows and that the files were not
        compared, never a comparison that could not run."""
        reporter = self.seed / "stand-in-fixtures-report"
        write_executable(
            reporter,
            r"""
            #!/usr/bin/env python3
            import sys

            import os

            # The weekly gate compares summary-only, as its row asks.
            assert os.environ.get("CROZIER_DIFF_SUMMARY_ONLY") == "1", "the corpus gate runs summary-only"
            corpus = sys.argv[1]
            drift = corpus == "alpha"
            row = "tests/fixtures/alpha/expected\tsrc/fern/core/client_wrapper.py\t{}\tsdk-name-version-headers"
            print(f"=== {corpus} ===")
            if drift:
                print(
                    "  Comparison processing failed: tests/fixtures/departures-ledger.tsv: "
                    f"`{row.format(3)}` is stale: the comparison no longer applies that departure there"
                )
                print(
                    f"tests/fixtures/departures-ledger.tsv: `{row.format(4)}` is unrecorded: the comparison applies "
                    "that departure, but the ledger has no such row"
                )
                print()
            else:
                print("  no differences.")
            print("0 comparison generation failure(s) across the reported corpora.")
            print(f"{int(drift)} comparison processing failure(s) across the reported corpora.")
            print("\n0 differing file(s) across the reported corpora.")
            """,
        )
        gates = self.seed / "tools/fern-goldens/decision-gates.tsv"
        gates.write_text(
            "\n".join(
                "corpus\titem\tfixtures-report\tenv CROZIER_DIFF_SUMMARY_ONLY=1 {root}/stand-in-fixtures-report {item}"
                if line.startswith("corpus\t")
                else line
                for line in gates.read_text(encoding="utf-8").splitlines()
            )
            + "\n",
            encoding="utf-8",
        )
        self.publish_seed()
        state = self.run_workflow(LEDGER_REFUSE="1")
        self.assertIn("departures ledger refused (the recipe refused; main's is kept)", state.ran("apply").stdout)
        decided = state.ran("decide")
        self.assertEqual(0, decided.returncode, decided.stderr)
        self.assertEqual("diff", state.outcome(), self.summary())
        self.assertEqual({"corpus": ["alpha"]}, state.failing())
        failing = state.recorded()["failing"]
        assert isinstance(failing, dict)
        (alpha,) = failing["corpus"]
        self.assertFalse(alpha["files_compared"])
        self.assertEqual(
            [f"stale: {LEDGER_ROW.format(line=3)}", f"unrecorded: {LEDGER_ROW.format(line=4)}"], alpha["ledger_drift"]
        )
        ledger = state.recorded()["ledger"]
        assert isinstance(ledger, dict)
        self.assertEqual(("refused", []), (ledger["outcome"], ledger["changes"]))
        self.assertIn("a comparison failed while recording", ledger["detail"])
        self.assertIn("- differs: corpus `alpha`: ledger drift: 2 row(s); files not compared", self.summary())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr + self.summary())
        (pull,) = self.pulls()
        self.assertIsNone(pull["autoMergeRequest"])
        self.assertIn("- `alpha`: ledger drift: 2 row(s); files not compared", pull["body"])
        self.assertIn("recipe refused, so main's ledger is kept", pull["body"])
        # Its reports carry no text diffs, and the decision and the body say so
        # with the command that prints them.
        omitted = state.recorded()["text_diffs_omitted"]
        assert isinstance(omitted, str)
        self.assertIn("`just fixtures-diff <corpus>` prints them", omitted)
        failing_section = pull["body"].split("## Failing items", 1)[1]
        self.assertIn("compares each corpus summary-only (`CROZIER_DIFF_SUMMARY_ONLY=1`)", failing_section)
        self.assertIn("`just fixtures-diff <corpus>` prints them", self.summary())
        self.assertIn("`just departures-ledger` refused: departures-ledger: fix it, then rerun", pull["body"])
        self.assertEqual(
            self.remote_file("main", "tests/fixtures/departures-ledger.tsv"),
            self.remote_file("fern-goldens/update", "tests/fixtures/departures-ledger.tsv"),
            "main's ledger is what the pull request keeps, whatever the refusing recipe wrote",
        )
        self.assertNotIn(
            "docs/departures/evidence/invalid-example-values/inventory.tsv",
            self.published_tree(),
            "an output main has none of stays absent",
        )
        self.assertEqual("success", state.status())

    def test_a_refusal_class_crozier_does_not_refuse_is_a_diff(self) -> None:
        """A regenerated refusal record says Fern refuses a document crozier
        generates from, so crozier's refusal path rejects it."""
        self.add_refused_class()
        self.publish_seed()
        state = self.run_workflow()
        self.assertEqual("diff", state.outcome(), self.summary())
        (pull,) = self.pulls()
        failing = pull["body"].split("## Failing items", 1)[1]
        self.assertIn("### refusals (1)", failing)
        self.assertIn("- `lantern-refused`", failing)
        self.assertNotIn(REFUSAL_CLASS, failing)
        record = self.remote_file("fern-goldens/update", "docs/fern-refusals/lantern-refused/fern-refusal.txt")
        self.assertIn("diagnostic: Lantern 'harbour' cannot be lit", record)

    def refusal_journey(self, rule: Mapping[str, object], **env: str) -> tuple[Journey, ShardItem]:
        """A full run whose stood-in Fern answers the refusal class's probe by
        `rule`, and the class's item as its shard recorded it."""
        self.publish_seed()
        trees = self.scratch / "fern-trees"
        shutil.copytree(self.trees, trees)
        # The tree Fern writes where it generates from the probe.
        shutil.copytree(self.trees / "Alpha Lanterns", trees / "probe")
        self.stand_in({"trees": str(trees), "rules": {"probe": rule}})
        # The stood-in Fern's events from here on are this run's alone, not the seed's.
        (self.scratch / "fern-calls.jsonl").unlink(missing_ok=True)
        state = self.run_workflow(**env)
        shard = next(state.artifacts.glob("fern-goldens-shard-*/result.json"))
        items: list[ShardItem] = json.loads(shard.read_text(encoding="utf-8"))["items"]
        return state, next(entry for entry in items if (entry["family"], entry["item"]) == ("refusals", REFUSAL_CLASS))

    def assert_refusal_reported(self, state: Journey, item: ShardItem, outcome: str, now: str) -> None:
        """The changed refusal is no generation failure: assembled, decided a diff
        and listed in the pull request beside the rest, its record kept."""
        recorded = (
            "the check stage exits 1 and the generation 1, with `Default value '-createdAt' is not a valid enum "
            f"value`, at Fern CLI {OLD.cli} / fern-python-sdk {OLD.generator}"
        )
        detail = f"{outcome}: recorded: {recorded}; now: {now}"
        self.assertEqual(("refusal-changed", detail), (item["status"], item["detail"]))
        self.assertEqual([0], [shard.returncode for shard in state.shards], state.shards[0].stderr)
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr)
        timings = (state.artifacts / "bundle/files" / TIMINGS).read_text(encoding="utf-8")
        self.assertIn(f"refusals\t{REFUSAL_CLASS}\t{item['seconds']:.1f}\n", timings, "its run is a measurement")
        self.assertEqual("diff", state.outcome(), state.ran("decide").stderr + self.summary())
        self.assertEqual({}, state.failing(), "crozier still refuses the probe its record says Fern refuses")
        self.assertEqual([{"item": REFUSAL_CLASS, "detail": detail}], state.recorded()["refusals_changed"])
        self.assertIn(f"- refusal changed: `{REFUSAL_CLASS}`: {detail}", self.summary())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr + self.summary())
        (pull,) = self.pulls()
        self.assertIsNone(pull["autoMergeRequest"], "a changed refusal is never auto-merged")
        self.assertIn("and Fern no longer refuses 1 refusal class probe(s) as recorded", pull["body"])
        section = pull["body"].split("## Refusal classes whose Fern outcome changed", 1)[1].split("## Inventory")[0]
        self.assertIn(f"- refusals `{REFUSAL_CLASS}`: {detail}", section)
        record = f"docs/fern-refusals/{REFUSAL_CLASS}/fern-refusal.txt"
        self.assertEqual(self.remote_file("main", record), self.remote_file("fern-goldens/update", record))

    def test_a_refusal_fern_still_refuses_as_recorded_is_rewritten_at_the_pair(self) -> None:
        state, item = self.refusal_journey(self.refusal_rule)
        self.assertEqual(("ok", ""), (item["status"], item["detail"]))
        self.assertEqual("match", state.outcome(), state.ran("decide").stderr + self.summary())
        self.assertNotIn("refusals_changed", state.recorded())
        (pull,) = self.pulls()
        self.assertNotIn("## Refusal classes whose Fern outcome changed", pull["body"])

    def test_a_refusal_fern_now_generates_from_is_a_reported_change(self) -> None:
        state, item = self.refusal_journey({})
        files = sum(1 for path in (self.trees / "Alpha Lanterns").rglob("*") if path.is_file())
        now = f"Fern generates from the probe (check exit 0, generate exit 0, writing {files} files)"
        self.assert_refusal_reported(state, item, "generates", now)

    def test_a_refusal_fern_now_refuses_with_another_diagnostic_is_a_reported_change(self) -> None:
        state, item = self.refusal_journey({"check": [1, "Lanterns are unlit"], "generate": [1, "Lanterns are unlit"]})
        now = "Fern refuses the probe otherwise (check exit 1, generate exit 1), printing `Lanterns are unlit`"
        self.assert_refusal_reported(state, item, "refuses-otherwise", now)

    def test_a_refusal_probe_past_its_time_bound_is_a_reported_unsettled_change(self) -> None:
        state, item = self.refusal_journey({"hang": True}, CROZIER_FERN_REFUSALS_PROBE_TIMEOUT="2")
        now = (
            "unsettled: `fern check` and `fern generate` ran past the probe's 2-second bound (check exit timeout, "
            "generate exit timeout), printing no diagnostic matching the template; a run cut short says nothing "
            "about whether Fern refuses given more time or memory"
        )
        self.assert_refusal_reported(state, item, "unsettled", now)

    def test_heap_exhausted_running_past_its_bound_in_both_stages_is_a_refusal_change_not_a_failed_item(
        self,
    ) -> None:
        """Run 40274666613 (Fern CLI 5.172.0 / fern-python-sdk 5.41.8): both of
        Fern's stages over the committed `heap-exhausted` probe ran past their
        bound, printing nothing. That outcome is a refusal change in the diff,
        naming the class and what Fern did, never a failed item."""
        registry = self.seed / "docs/fern-refusals"
        real = REPO / "docs/fern-refusals"
        header, *rows = (real / "classes.tsv").read_text(encoding="utf-8").splitlines()
        heap = next(row for row in rows if row.startswith("heap-exhausted\t"))
        (registry / "classes.tsv").write_text(f"{header}\n{heap}\n", encoding="utf-8")
        shutil.rmtree(registry / REFUSAL_CLASS)
        (registry / "heap-exhausted").mkdir()
        shutil.copy2(real / "heap-exhausted/probe.yml", registry / "heap-exhausted/probe.yml")
        # The record at the older pair: Fern's check exhausting its heap, as committed.
        message = (
            "FATAL ERROR: Ineffective mark-compacts near heap limit Allocation failed - JavaScript heap out of memory"
        )
        self.stand_in({"rules": {"probe": {"check": [1, message], "generate": [1, ""]}}})
        recorded = subprocess.run(
            [sys.executable, str(self.seed / "tools/fern-goldens/fern-references.py"), "generate", "refusals"],
            cwd=self.seed,
            env=self.environment(self.seed),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, recorded.returncode, recorded.stderr)
        shutil.rmtree(self.seed / ".local", ignore_errors=True)
        self.publish_seed()
        self.stand_in({"rules": {"probe": {"hang": True}}})
        state = self.run_workflow(CROZIER_FERN_REFUSALS_PROBE_TIMEOUT="2")
        # The probe ran in its own job, beside the shards.
        (job,) = state.artifacts.glob("fern-goldens-isolated-*/result.json")
        (item,) = json.loads(job.read_text(encoding="utf-8"))["items"]
        self.assertEqual(("refusals", "heap-exhausted"), (item["family"], item["item"]))
        now = (
            "unsettled: `fern check` and `fern generate` ran past the probe's 2-second bound (check exit timeout, "
            "generate exit timeout), printing no diagnostic matching the template; a run cut short says nothing "
            "about whether Fern refuses given more time or memory"
        )
        detail = (
            f"unsettled: recorded: the check stage exits 1 and the generation 1, with `{message}`, at Fern CLI "
            f"{OLD.cli} / fern-python-sdk {OLD.generator}; now: {now}"
        )
        self.assertEqual(("refusal-changed", detail), (item["status"], item["detail"]))
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr)
        self.assertEqual("diff", state.outcome(), state.ran("decide").stderr + self.summary())
        self.assertEqual([], state.unchecked(), "a refusal change is never a failed item")
        self.assertEqual([{"item": "heap-exhausted", "detail": detail}], state.recorded()["refusals_changed"])
        self.assertIn(("refusals", "heap-exhausted"), state.gated())
        self.assertIn(f"- refusal changed: `heap-exhausted`: {detail}", self.summary())
        (pull,) = self.pulls()
        section = pull["body"].split("## Refusal classes whose Fern outcome changed", 1)[1].split("## Inventory")[0]
        self.assertIn(f"- refusals `heap-exhausted`: {detail}", section)
        self.assertNotIn("## Items not checked", pull["body"])
        self.assertEqual(0, state.ran("conclude").returncode, state.ran("conclude").stderr)
        self.assertEqual("success", state.status(), "a diff with every item checked concludes green")

    HEAP_MESSAGE = (
        "FATAL ERROR: Ineffective mark-compacts near heap limit Allocation failed - JavaScript heap out of memory"
    )
    REFUSAL_TABLES = ("docs/fern-refusals/classes.tsv", "docs/fern-refusals/findings.tsv")

    def seed_heap_exhausted_beside_other_classes(self) -> None:
        """The seed's registry holding `heap-exhausted` beside two other refusal
        classes, `heap-exhausted` and `default-not-enum-value` each still without
        a record, so the run's probe of each rewrites its own `classes.tsv` row:
        one in the shard, one in the isolated job."""
        self.add_refused_class()
        registry = self.seed / "docs/fern-refusals"
        real = REPO / "docs/fern-refusals"
        (registry / "heap-exhausted").mkdir()
        shutil.copy2(real / "heap-exhausted/probe.yml", registry / "heap-exhausted/probe.yml")
        header, *rows = (registry / "classes.tsv").read_text(encoding="utf-8").splitlines()
        heap = next(
            row
            for row in (real / "classes.tsv").read_text(encoding="utf-8").splitlines()
            if row.startswith("heap-exhausted\t")
        )
        columns = header.split("\t")

        def unrecorded(row: str) -> str:
            # A class not yet probed: the stage and exit its first record will write, unknown.
            cells = row.split("\t")
            cells[columns.index("fern_stage")], cells[columns.index("fern_exit")] = "generate", "0"
            return "\t".join(cells)

        rows = [unrecorded(row) if row.startswith(f"{REFUSAL_CLASS}\t") else row for row in rows]
        (registry / "classes.tsv").write_text(
            "\n".join([header, *sorted([*rows, unrecorded(heap)])]) + "\n", encoding="utf-8"
        )
        (registry / REFUSAL_CLASS / "fern-refusal.txt").unlink()
        # Fern's check exhausting its heap over the probe, as `heap-exhausted` records it.
        self.stand_in(
            {
                "rules": {
                    "probe": self.refusal_rule,
                    "Refused Lanterns": {"generate": [1, "Lantern 'harbour' cannot be lit"]},
                },
                "phrases": {"composition:": {"check": [1, self.HEAP_MESSAGE], "generate": [1, ""]}},
            }
        )
        self.publish_seed()

    def one_shard_tables(self, state: Journey) -> dict[str, str]:
        """The refusal tables as the run before isolation wrote them: this plan
        with `heap-exhausted` back in the shard holding every other refusal
        item, in inventory order, generated by the same shard phase."""
        planned = planned_jobs(state.artifacts / "plan.json")
        (job,) = planned.pop("isolated")
        shard = next(s for s in planned["shards"] if any(e["family"] == "refusals" for e in s["items"]))
        refusals = [entry for entry in shard["items"] if entry["family"] == "refusals"]
        at = shard["items"].index(refusals[0])
        inventory = sorted([*refusals, *job["items"]], key=lambda entry: entry["item"])
        shard["items"][at : at + len(refusals)] = inventory
        together = self.scratch / "one-shard-plan.json"
        together.write_text(json.dumps(planned), encoding="utf-8")
        output = self.scratch / "one-shard"
        ran = self.phase(
            self.clone(), "shard", "--plan", str(together), "--index", str(shard["index"]), "--output", str(output)
        )
        self.assertEqual(0, ran.returncode, ran.stderr)
        return {
            path: ((output / "files" / path) if (output / "files" / path).is_file() else self.seed / path).read_text(
                encoding="utf-8"
            )
            for path in self.REFUSAL_TABLES
        }

    def test_heap_exhausted_runs_in_a_job_of_its_own_and_its_rows_merge_as_one_shard_writes_them(self) -> None:
        """The plan puts `heap-exhausted` in a job of its own and in no shard;
        its job's result is recorded with its outcome, and the refusal tables it
        shares with the shard's refusal classes are what one shard running every
        refusal item writes."""
        self.seed_heap_exhausted_beside_other_classes()
        state = self.run_workflow()
        planned = planned_jobs(state.artifacts / "plan.json")
        sharded = {(entry["family"], entry["item"]) for shard in planned["shards"] for entry in shard["items"]}
        self.assertNotIn(("refusals", "heap-exhausted"), sharded)
        self.assertLessEqual({("refusals", REFUSAL_CLASS), ("refusals", "lantern-refused")}, sharded)
        (job,) = planned["isolated"]
        # Recorded after the shards in the plan's own `shards` list, so a reader
        # counting that list's items (the weekly budget's) still finds every item.
        recorded = json.loads((state.artifacts / "plan.json").read_text(encoding="utf-8"))
        self.assertEqual([*planned["shards"], job], recorded["shards"])
        self.assertNotIn("isolated", recorded)
        self.assertIs(True, job["isolated"])
        self.assertEqual(len(planned["shards"]), job["index"])
        self.assertEqual([("refusals", "heap-exhausted")], [(e["family"], e["item"]) for e in job["items"]])
        self.assertEqual([0], [run.returncode for run in state.isolated], state.isolated[0].stderr)
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr)
        bundle = json.loads((state.artifacts / "bundle/bundle.json").read_text(encoding="utf-8"))
        items = {(entry["family"], entry["item"]): entry for entry in bundle["items"]}
        heap = items[("refusals", "heap-exhausted")]
        self.assertEqual(("ok", ""), (heap["status"], heap["detail"]), "Fern refused the probe as the record will say")
        self.assertNotIn("shard", heap, "an isolated job is no shard")
        record = (state.artifacts / "bundle/files/docs/fern-refusals/heap-exhausted/fern-refusal.txt").read_text(
            encoding="utf-8"
        )
        self.assertIn(f"diagnostic: {self.HEAP_MESSAGE}\n", record)
        self.assertIn(f"fern_cli_version: {CANDIDATE.cli}\n", record)
        # Both rows changed, one in each job, and the bundle holds both changes.
        classes = (state.artifacts / "bundle/files/docs/fern-refusals/classes.tsv").read_text(encoding="utf-8")
        for name in (REFUSAL_CLASS, "heap-exhausted"):
            self.assertRegex(classes, rf"(?m)^{name}\t[^\t]+\tcheck\t1\t")
        self.assertEqual(
            self.one_shard_tables(state),
            {
                path: (
                    (state.artifacts / "bundle/files" / path)
                    if (state.artifacts / "bundle/files" / path).is_file()
                    else self.seed / path
                ).read_text(encoding="utf-8")
                for path in self.REFUSAL_TABLES
            },
        )
        self.assertEqual(0, state.ran("decide").returncode, state.ran("decide").stderr + self.summary())
        self.assertEqual([], state.unchecked())
        self.assertIn(("refusals", "heap-exhausted"), state.gated())
        self.assertEqual("success", state.status(), state.ran("conclude").stderr)

    def test_a_lost_heap_exhausted_job_leaves_it_alone_not_compared_and_every_shard_decided(self) -> None:
        """Run 43809697471 lost a runner carrying `heap-exhausted` and, with it,
        385 references. Now the probe's job alone is lost: every shard's items
        are generated and compared, and `decide` names `heap-exhausted` alone as
        not compared, with why."""
        self.seed_heap_exhausted_beside_other_classes()
        state = self.run_workflow(lose="refusals:heap-exhausted")
        planned = planned_jobs(state.artifacts / "plan.json")
        self.assertEqual(planned["isolated"][0]["index"], state.lost)
        self.assertEqual([0] * len(planned["shards"]), [run.returncode for run in state.shards])
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr)
        self.assertEqual(0, state.ran("decide").returncode, state.ran("decide").stderr + self.summary())
        reason = (
            f"the isolated job for refusals `heap-exhausted` (job {state.lost}) uploaded no result; its runner was "
            "lost, or its job failed or was cancelled, before uploading"
        )
        self.assertEqual(
            [{"family": "refusals", "item": "heap-exhausted", "status": "not-generated", "detail": reason, "log": ""}],
            state.unchecked(),
        )
        sharded = {(entry["family"], entry["item"]) for shard in planned["shards"] for entry in shard["items"]}
        bundle = json.loads((state.artifacts / "bundle/bundle.json").read_text(encoding="utf-8"))
        statuses = {(entry["family"], entry["item"]): entry["status"] for entry in bundle["items"]}
        self.assertEqual({"ok"}, {statuses[key] for key in sharded}, "every shard's item generated")
        self.assertLessEqual(sharded, state.gated(), "and compared")
        self.assertNotIn(("refusals", "heap-exhausted"), state.gated())
        # The shard's own row change is carried, with nothing of the lost job's.
        classes = (state.artifacts / "bundle/files/docs/fern-refusals/classes.tsv").read_text(encoding="utf-8")
        self.assertRegex(classes, rf"(?m)^{REFUSAL_CLASS}\t[^\t]+\tcheck\t1\t")
        self.assertRegex(classes, r"(?m)^heap-exhausted\t[^\t]+\tgenerate\t0\t")
        published = self.git(self.remote, "ls-tree", "-r", "--name-only", "fern-goldens/update").splitlines()
        self.assertNotIn("docs/fern-refusals/heap-exhausted/fern-refusal.txt", published)
        (pull,) = self.pulls()
        section = pull["body"].split("## Items not checked", 1)[1]
        self.assertIn(f"refusals `heap-exhausted`: not-generated: {reason}", section)
        self.assertNotIn("uploaded no result** (its job failed", pull["body"], "no shard was lost")
        self.assertEqual("failure", state.status(), "a run with an item not compared concludes red")
        self.assertNotEqual(0, state.ran("conclude").returncode)

    def test_the_isolated_job_probes_heap_exhausted_with_its_16_gib_heap_and_900_second_bound(self) -> None:
        """The isolated job's own invocation of `fern-refusals.py probe` for
        `heap-exhausted`: each Fern stage starts with Node's 16 GiB heap, under
        the probe's own 900-second bound (no override), and a run past that
        bound in both stages reports what `docs/fern-refusals/heap-exhausted/`
        records for it, `unsettled` with both stages at `timeout`."""
        self.assert_isolated_heap_probe()

    def test_on_a_platform_without_proc_the_isolated_heap_probe_is_read_through_ps(self) -> None:
        """macOS has no `/proc`: the stood-in Fern reads what started each
        stage through `ps`, and the isolated job's invocation holds all the same."""
        self.assert_isolated_heap_probe(STAND_IN_PROC=str(self.scratch / "no-proc"))

    def assert_isolated_heap_probe(self, **env: str) -> None:
        """The isolated `heap-exhausted` job's Fern stages, as the two tests above name them."""
        registry = self.seed / "docs/fern-refusals"
        real = REPO / "docs/fern-refusals"
        header, *rows = (registry / "classes.tsv").read_text(encoding="utf-8").splitlines()
        heap = next(
            row
            for row in (real / "classes.tsv").read_text(encoding="utf-8").splitlines()
            if row.startswith("heap-exhausted\t")
        )
        (registry / "classes.tsv").write_text("\n".join([header, *sorted([*rows, heap])]) + "\n", encoding="utf-8")
        (registry / "heap-exhausted").mkdir()
        for name in ("probe.yml", "fern-refusal.txt"):
            shutil.copy2(real / "heap-exhausted" / name, registry / "heap-exhausted" / name)
        self.publish_seed()
        heap_rule = {"phrases": {"composition:": {"check": [1, self.HEAP_MESSAGE], "generate": [1, ""]}}}
        self.stand_in({"rules": {"probe": self.refusal_rule}, **heap_rule})
        (self.scratch / "fern-calls.jsonl").unlink(missing_ok=True)
        state = self.run_workflow("refusals:heap-exhausted", stop_after="assemble", **env)
        planned = planned_jobs(state.artifacts / "plan.json")
        self.assertEqual(([], [0]), (planned["shards"], [job["index"] for job in planned["isolated"]]))
        self.assertEqual([0], [run.returncode for run in state.isolated], state.isolated[0].stderr)
        calls = [
            json.loads(line) for line in (self.scratch / "fern-calls.jsonl").read_text(encoding="utf-8").splitlines()
        ]
        stages = [call for call in calls if "started" in call]
        self.assertEqual(["check", "generate"], [call["command"] for call in stages])
        probe: list[str] = []
        for call in stages:
            started = call["started"]
            self.assertEqual("--max-old-space-size=16384", started["node_options"], "Node's 16 GiB heap, unchanged")
            probe = started["parent"]
            self.assertTrue(probe[1].endswith("/tools/fern-refusals/fern-refusals.py"), probe)
            self.assertEqual(["probe", "--jobs", "1", "--changes"], probe[2:6])
            self.assertTrue(probe[6].endswith("/.local/fern-references/refusals/probe.heap-exhausted.changes.jsonl"))
            self.assertEqual(["heap-exhausted"], probe[7:], "no --timeout: the probe's own bound")
            self.assertNotIn("CROZIER_FERN_REFUSALS_PROBE_TIMEOUT", started["parent_env"], "and no override of it")

        # That invocation over a Fern that never answers either stage: each wait
        # is recorded at the bound it was given, then ended early, as the bound
        # would end it 900 seconds in.
        checkout = self.clone()
        changes = self.scratch / "unsettled.changes.jsonl"
        self.stand_in({"rules": {"probe": self.refusal_rule}, "phrases": {"composition:": {"hang": True}}})
        bounds: list[float] = []
        waited = subprocess.Popen.communicate

        def bounded(
            process: subprocess.Popen[str], input: str | None = None, timeout: float | None = None
        ) -> tuple[str, str]:
            if timeout is not None:
                bounds.append(timeout)
                timeout = min(timeout, 2)
            return waited(process, input, timeout)

        environment = self.environment(checkout, **env)
        with (
            unittest.mock.patch.dict(os.environ, environment, clear=True),
            unittest.mock.patch.object(subprocess.Popen, "communicate", bounded),
        ):
            loaded = runpy.run_path(str(checkout / "tools/fern-refusals/fern-refusals.py"), run_name="fern_refusals")
            code = loaded["main"]([*probe[2:6], str(changes), *probe[7:]])
        self.assertEqual(loaded["CHANGED_EXIT"], code)
        self.assertEqual([900, 900], bounds, "`fern check` and `fern generate` each bounded at 900 seconds")
        recorded = dict(
            line.split(": ", 1)
            for line in (real / "heap-exhausted/unsettled.txt").read_text(encoding="utf-8").splitlines()
        )
        (change,) = [json.loads(line) for line in changes.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(("heap-exhausted", "unsettled"), (change["class"], change["outcome"]))
        self.assertIn(
            f"ran past the probe's {recorded['bound_seconds']}-second bound (check exit {recorded['check_exit']}, "
            f"generate exit {recorded['generate_exit']})",
            change["now"],
        )
        self.assertEqual(
            ("timeout", "timeout", "900"),
            (recorded["check_exit"], recorded["generate_exit"], recorded["bound_seconds"]),
        )

    def test_a_refusal_whose_phrase_fern_prints_with_other_exits_is_a_reported_change(self) -> None:
        said = "Default value '-createdAt' is not a valid enum value"
        state, item = self.refusal_journey({"check": [2, said], "generate": [2, ""]})
        now = (
            f"Fern refuses the probe otherwise (check exit 2, generate exit 2), printing `{said}`; the check stage "
            "still prints the class's phrase"
        )
        self.assert_refusal_reported(state, item, "refuses-otherwise", now)

    def check_answered(self, title: str) -> bool:
        """Whether the stood-in `fern check` for `title` answered, by its own recorded event."""
        calls = (self.scratch / "fern-calls.jsonl").read_text(encoding="utf-8").splitlines()
        return any(json.loads(call) == {"command": "check", "title": title, "answered": True} for call in calls)

    def overrun_report(self, check_answered: bool) -> str:
        """What the probe reports when generation overruns, given whether the check stage answered first."""
        if check_answered:
            return (
                "unsettled: `fern generate` ran past the probe's 2-second bound (check exit 1, generate exit "
                "timeout); the check stage still prints the class's phrase; a run cut short says nothing about "
                "whether Fern refuses given more time or memory"
            )
        return (
            "unsettled: `fern check` and `fern generate` ran past the probe's 2-second bound (check exit timeout, "
            "generate exit timeout), printing no diagnostic matching the template; a run cut short says nothing "
            "about whether Fern refuses given more time or memory"
        )

    PHRASE = "Default value '-createdAt' is not a valid enum value"

    def test_a_refusal_probe_whose_generation_overruns_reports_the_stages_that_overran(self) -> None:
        # Which stages overran is read from the check stage's own event, never from how fast this
        # runner starts a process: a check slower than the bound is the case below, not a failure here.
        probe = StoodInProbe(check=StageAnswer(exit=1, printed=self.PHRASE), hang="generate")
        state, item = self.refusal_journey(probe.rule(), CROZIER_FERN_REFUSALS_PROBE_TIMEOUT="2")
        now = self.overrun_report(self.check_answered("probe"))
        self.assert_refusal_reported(state, item, "unsettled", now)

    def test_a_check_stage_a_slow_runner_also_overruns_is_reported_as_both_overrunning(self) -> None:
        probe = StoodInProbe(check=StageAnswer(exit=1, printed=self.PHRASE), hang="generate", check_delay=30)
        state, item = self.refusal_journey(probe.rule(), CROZIER_FERN_REFUSALS_PROBE_TIMEOUT="2")
        self.assertFalse(self.check_answered("probe"), "the bound ended the check stage before it answered")
        self.assert_refusal_reported(state, item, "unsettled", self.overrun_report(False))

    def test_a_changed_refusal_report_naming_no_outcome_fails_its_item_and_the_assembly(self) -> None:
        """A report the probe's delegate wrote that names the class but no
        outcome `weekly.py` knows is no change: the item fails and nothing is
        published. The delegate is stood in, as only it can write such a report."""
        write_executable(
            self.seed / "tools/fern-refusals/fern-refusals.py",
            r"""
            #!/usr/bin/env python3
            import json, pathlib, sys

            args = sys.argv[1:]
            report = {"class": args[-1], "outcome": "vanished", "recorded": "r", "now": "n"}
            pathlib.Path(args[args.index("--changes") + 1]).write_text(json.dumps(report) + "\n", encoding="utf-8")
            sys.exit(3)
            """,
        )
        state, item = self.refusal_journey(self.refusal_rule)
        self.assertEqual("failed", item["status"])
        self.assertIn("a change is one of generates, refuses-otherwise, unsettled", item["detail"])
        self.assert_failed_item_reported(state, "refusals", REFUSAL_CLASS)

    def test_a_refusal_probe_that_could_not_run_fails_its_item_and_is_named_while_the_rest_publish(self) -> None:
        (self.seed / "docs/fern-refusals" / REFUSAL_CLASS / "probe.yml").unlink()
        state, item = self.refusal_journey(self.refusal_rule)
        self.assertEqual("failed", item["status"])
        log = next(state.artifacts.glob(f"fern-goldens-shard-*/logs/refusals/{REFUSAL_CLASS}.log"))
        self.assertIn(f"docs/fern-refusals/{REFUSAL_CLASS}/probe.yml", log.read_text("utf-8"))
        self.assert_failed_item_reported(state, "refusals", REFUSAL_CLASS)

    def assert_failed_item_reported(
        self, state: Journey, family: str, item: str, *, reason: str = "", lost: int | None = None
    ) -> dict[str, str]:
        """A complete run past one unchecked item: every shard and the assembly
        green, the item named by family, item, reason and log in the decision,
        the summary and the pull request; every other planned item compared;
        the pull request open for a person with no pair recorded; and the
        workflow red only after its publication finished."""
        status = "not-generated" if lost is not None else "failed"
        self.assertEqual([0] * len(state.shards), [shard.returncode for shard in state.shards], state.shards)
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr + self.summary())
        self.assertEqual(0, state.ran("decide").returncode, state.ran("decide").stderr + self.summary())
        self.assertEqual("diff", state.outcome(), "an unchecked item is never a match")
        named = [entry for entry in state.unchecked() if (entry["family"], entry["item"]) == (family, item)]
        self.assertEqual(1, len(named), state.unchecked())
        entry = named[0]
        self.assertEqual(status, entry["status"])
        self.assertIn(reason, entry["detail"])
        if lost is None:
            self.assertEqual(f"logs/{family}/{item.replace('/', '__')}.log", entry["log"])
            self.assertTrue((state.artifacts / "bundle" / entry["log"]).is_file(), "the log is in the bundle")
            where = f"log `{entry['log']}`"
        else:
            self.assertIn(f"shard {lost} uploaded no result", entry["detail"])
            where = "no log"
        line = f"{family} `{item}`: {status}: {entry['detail']} ({where})"
        self.assertIn(f"- **not checked**: {line}", self.summary())
        plan = json.loads((state.artifacts / "plan.json").read_text(encoding="utf-8"))
        planned = {(planned["family"], planned["item"]) for shard in plan["shards"] for planned in shard["items"]}
        unchecked = {(entry["family"], entry["item"]) for entry in state.unchecked()}
        families = state.gated_families()
        decided = state.gated() | {key for key in planned if key[0] in families}
        self.assertEqual(planned - unchecked, decided - unchecked, "every other item went through the decision")
        self.assertEqual(set(), state.gated() & unchecked, "no comparison ran for an unchecked item")
        published = state.ran("publish")
        self.assertEqual(0, published.returncode, published.stderr + self.summary())
        (pull,) = self.pulls()
        self.assertEqual([{"name": "fern-goldens"}], pull["labels"])
        self.assertIsNone(pull["autoMergeRequest"], "a run with an unchecked item is never auto-merged")
        section = pull["body"].split("## Items not checked", 1)[1].split("## Inventory", 1)[0]
        self.assertIn(f"- {line}", section)
        self.assertEqual(
            "fern_cli_version\tfern_python_sdk_version\tchecked_on\toutcome",
            self.remote_file("fern-goldens/update", "tests/fixtures/fern-pair-checks.tsv"),
            "a run with an unchecked item records no pair",
        )
        concluded = state.ran("conclude")
        self.assertEqual(1, concluded.returncode, concluded.stdout)
        self.assertIn(line, concluded.stderr)
        self.assertEqual("failure", state.status())
        return entry

    def test_measurements_over_a_hand_written_tree_regenerate_after_it_in_its_shard(self) -> None:
        """A parameter-literals case and an overlay case both read the
        hand-written tree that same run regenerates. Each is too long to share a
        shard by time alone, so only the planner's grouping keeps them with it:
        a shard of their own would read the committed base, fail the literals
        claim and leave the overlay carrying files the new base already has."""
        literals = self.seed / "docs/fern-measurements/parameter-literals"
        literals.mkdir(parents=True)
        (literals / "certified-trees.json").write_text(json.dumps({"lantern": "0" * 64}) + "\n", encoding="utf-8")
        (literals / "lantern").mkdir()
        (literals / "lantern/crozier.yml").write_text(
            "spec: ../../../openapi-surface/handwritten/lantern/openapi.yml\nreference:\n"
            '  command: cp -R ../../../openapi-surface/handwritten/lantern/fern-expected/. "$CROZIER_REFERENCE_OUTPUT"\n',
            encoding="utf-8",
        )
        overlay = "lantern-literals"
        cases = self.seed / "docs/fern-measurements/cases.tsv"
        base = "docs/openapi-surface/handwritten/lantern"
        cases.write_text(
            cases.read_text(encoding="utf-8")
            + f"{overlay}\t{base}/openapi.yml\tliterals\tpackaged\texpected:{base}/fern-expected\n",
            encoding="utf-8",
        )
        (self.seed / "docs/fern-measurements" / overlay).mkdir()
        (self.seed / "docs/fern-measurements" / overlay / "crozier.yml").write_text(
            f"spec: ../../../{base}/openapi.yml\nreference:\n"
            f'  command: cp -R ../../../{base}/fern-expected/. "$CROZIER_REFERENCE_OUTPUT" && '
            'cp -R fern-expected/. "$CROZIER_REFERENCE_OUTPUT" && rm "$CROZIER_REFERENCE_OUTPUT/.crozier-overlay.json"\n',
            encoding="utf-8",
        )
        for item in ("parameter-literals/lantern", overlay):
            generated = subprocess.run(
                [
                    sys.executable,
                    str(self.seed / "tools/fern-goldens/fern-references.py"),
                    "generate",
                    "measurements",
                    item,
                ],
                cwd=self.seed,
                env=self.environment(self.seed),
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(0, generated.returncode, generated.stderr)
        shutil.rmtree(self.seed / ".local", ignore_errors=True)
        (self.seed / "tools/fern-goldens/generation-seconds.tsv").write_text(
            "family\titem\tseconds\ncorpus\talpha\t10.0\ncorpus\tbeta\t10.0\nhandwritten\tlantern\t4000.0\n"
            f"measurements\tparameter-literals/lantern\t4000.0\nmeasurements\t{overlay}\t4000.0\n"
            f"refusals\t{REFUSAL_CLASS}\t10.0\n"
            + "".join(f"{family}\t{item}\t10.0\n" for family, item in sorted(OTHER_FAMILIES)),
            encoding="utf-8",
        )
        self.publish_seed()
        # Fern now names the SDK in its identity headers: the hand-written tree's
        # client wrapper changes, in bytes crozier's output still matches.
        self.stand_in({"rules": {"probe": self.refusal_rule}, "sdk_headers": True})
        state = self.run_workflow()
        self.assertEqual(
            [0] * len(state.shards), [shard.returncode for shard in state.shards], [s.stderr for s in state.shards]
        )
        self.assertEqual("match", state.outcome(), state.ran("decide").stdout + self.summary())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr + self.summary())
        branch = "fern-goldens/update"
        tree = self.git(self.remote, "ls-tree", "-r", "--name-only", branch).splitlines()
        wrapper = next(
            path for path in tree if path.startswith(f"{base}/fern-expected/") and path.endswith("client_wrapper.py")
        )
        self.assertIn('"X-Fern-SDK-Version"', self.remote_file(branch, wrapper))
        self.assertNotIn('"X-Fern-SDK-Version"', self.remote_file("main", wrapper))
        # The overlay was reduced against the regenerated base, so it no longer
        # carries the client wrapper, which the committed base did not have.
        held = f"docs/fern-measurements/{overlay}/fern-expected/"
        self.assertTrue(any(path.startswith(held) for path in tree), tree)
        self.assertFalse(any(path.startswith(held) and path.endswith("client_wrapper.py") for path in tree), tree)
        # The literals claim held against the regenerated base and records its tree.
        certified = "docs/fern-measurements/parameter-literals/certified-trees.json"
        before, after = (json.loads(self.remote_file(ref, certified))["lantern"] for ref in ("main", branch))
        self.assertNotEqual(before, after, "the literals claim was re-measured over the new tree")

    def test_an_unfetchable_specification_is_named_and_the_rest_still_regenerate(self) -> None:
        self.publish_seed()
        self.stand_in({"rules": {"probe": self.refusal_rule}, "generator_config": {"stand_in_revision": 2}})
        state = self.run_workflow(FAIL_FETCH="beta")
        self.assertEqual([0], [shard.returncode for shard in state.shards], state.shards[0].stderr)
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr)
        self.assertEqual("diff", state.outcome())
        self.assertEqual({}, state.failing())
        self.assertEqual(["beta"], state.unfetchable())
        self.assertIn("not regenerated: corpus `beta`", self.summary())
        (pull,) = self.pulls()
        self.assertIsNone(pull["autoMergeRequest"])
        section = pull["body"].split("## Not regenerated: upstream specification unavailable", 1)[1]
        self.assertIn("corpus `beta`: spec fetch failed", section)
        changed = self.git(self.remote, "diff", "--name-only", "main...fern-goldens/update").splitlines()
        self.assertIn("tests/fixtures/alpha/expected/.fern/metadata.json", changed)
        self.assertFalse(any(path.startswith("tests/fixtures/beta/") for path in changed))

    def test_a_subset_run_publishes_nothing_and_the_next_full_run_checks_everything(self) -> None:
        self.publish_seed()
        self.stand_in(
            {
                "rules": {"probe": self.refusal_rule},
                "tweaks": {"Harbour Lanterns": [["types/lantern.py", "lit:", "lamp:"]]},
            }
        )
        subset = self.run_workflow("handwritten,corpus:alpha", NO_TOKEN="1")
        self.assertEqual(0, subset.ran("resolve").returncode, subset.ran("resolve").stderr)
        plan = json.loads((subset.artifacts / "plan.json").read_text(encoding="utf-8"))
        self.assertFalse(plan["complete"])
        planned = [(entry["family"], entry["item"]) for shard in plan["shards"] for entry in shard["items"]]
        self.assertEqual([("corpus", "alpha"), ("handwritten", "lantern")], planned)
        self.assertEqual("diff", subset.outcome())
        self.assertIn("lantern", self.summary())
        self.assertIsNone(subset.publish)
        refused = self.publish(subset.artifacts / "bundle", subset.artifacts / "decision")
        self.assertEqual(1, refused.returncode)
        self.assertIn("a diagnostic subset run never publishes", refused.stderr)
        self.assert_untouched()

        self.stand_in({"rules": {"probe": self.refusal_rule}})
        full = self.run_workflow()
        plan = json.loads((full.artifacts / "plan.json").read_text(encoding="utf-8"))
        self.assertTrue(plan["complete"])
        planned = {(entry["family"], entry["item"]) for shard in plan["shards"] for entry in shard["items"]}
        self.assertEqual(
            {("corpus", "alpha"), ("corpus", "beta"), ("handwritten", "lantern"), ("refusals", REFUSAL_CLASS)}
            | OTHER_FAMILIES,
            planned,
        )
        self.assertEqual("match", full.outcome())
        self.assertEqual(0, full.ran("publish").returncode, full.ran("publish").stderr)

    def test_a_checked_or_certified_pair_ends_green_and_changes_nothing(self) -> None:
        checks = self.seed / "tests/fixtures/fern-pair-checks.tsv"
        checks.write_text(
            checks.read_text(encoding="utf-8") + f"{CANDIDATE.cli}\t{CANDIDATE.generator}\t2026-10-12\tmatch\n",
            encoding="utf-8",
        )
        self.publish_seed()
        state = self.run_workflow()
        self.assertEqual(0, state.ran("resolve").returncode, state.ran("resolve").stderr)
        self.assertIn("was checked on 2026-10-12", state.ran("resolve").stdout)
        self.assertIn("was checked on 2026-10-12", self.summary())
        self.assertIsNone(state.plan)
        self.assert_untouched()

    def test_a_failed_item_generation_is_named_while_every_other_item_is_decided_and_published(self) -> None:
        self.publish_seed()
        self.stand_in(
            {"rules": {"probe": self.refusal_rule, "Harbour Lanterns": {"generate": [2, "container exited 137"]}}}
        )
        state = self.run_workflow()
        self.assert_failed_item_reported(state, "handwritten", "lantern", reason="container exited 137")

    def test_a_missing_measurement_input_is_named_while_every_other_item_is_decided_and_published(self) -> None:
        """A parameter-literals claim naming a hand-written document that is
        gone — the broken input that hid every result of the 2026-11-02 run —
        fails that item alone: the rest generate, are compared and published,
        and the run concludes red naming it."""
        literals = self.seed / "docs/fern-measurements/parameter-literals"
        literals.mkdir(parents=True)
        (literals / "certified-trees.json").write_text(json.dumps({"gone": "0" * 64}) + "\n", encoding="utf-8")
        self.publish_seed()
        state = self.run_workflow(GITHUB_RUN_ID="78", GITHUB_REPOSITORY="owner/crozier")
        entry = self.assert_failed_item_reported(
            state,
            "measurements",
            "parameter-literals/gone",
            reason="docs/openapi-surface/handwritten/gone/openapi.yml",
        )
        log = (state.artifacts / "bundle" / entry["log"]).read_text(encoding="utf-8")
        self.assertIn("fern-references.py generate measurements parameter-literals/gone", log)
        (pull,) = self.pulls()
        self.assertIn("Run: https://github.com/owner/crozier/actions/runs/78", pull["body"])
        metadata = json.loads(self.remote_file("fern-goldens/update", "assets/scaffolding/metadata.json"))
        self.assertEqual(CANDIDATE, (metadata["cliVersion"], metadata["generatorVersion"]))

    def test_a_shard_that_uploaded_nothing_names_its_items_while_the_other_shards_publish(self) -> None:
        """A shard whose job died uploads no result: its planned items are named
        as not generated, never hiding the other shard's, which are compared
        and reported in the pull request."""
        (self.seed / "tools/fern-goldens/generation-seconds.tsv").write_text(
            "family\titem\tseconds\ncorpus\talpha\t4000.0\ncorpus\tbeta\t10.0\nhandwritten\tlantern\t4000.0\n"
            f"refusals\t{REFUSAL_CLASS}\t10.0\n"
            + "".join(f"{family}\t{item}\t10.0\n" for family, item in sorted(OTHER_FAMILIES)),
            encoding="utf-8",
        )
        self.publish_seed()
        self.stand_in(
            {
                "rules": {"probe": self.refusal_rule},
                "tweaks": {"Alpha Lanterns": [["types/lantern.py", "lit:", "lit_x:"]]},
            }
        )
        state = self.run_workflow(lose="handwritten:lantern")
        self.assertEqual(2, len(state.shards), "two 4,000-second items cannot share one shard")
        self.assertIsNotNone(state.lost)
        plan = json.loads((state.artifacts / "plan.json").read_text(encoding="utf-8"))
        lost = [(entry["family"], entry["item"]) for entry in plan["shards"][state.lost]["items"]]
        self.assertNotIn(("corpus", "alpha"), lost, "the other shard holds alpha")
        for family, item in lost:
            self.assert_failed_item_reported(state, family, item, lost=state.lost)
        self.assertEqual(sorted(lost), sorted((entry["family"], entry["item"]) for entry in state.unchecked()))
        # The other shard's items were decided, and the pull request reports them.
        self.assertEqual({"corpus": ["alpha"]}, state.failing())
        (pull,) = self.pulls()
        self.assertIn("### corpus (1)", pull["body"])
        self.assertIn("- `alpha`", pull["body"].split("## Failing items", 1)[1])
        self.assertIn(f"{len(lost)} item(s) were not checked", pull["body"])
        # The body names the lost shard, how many references it left
        # uncompared and why, so a reader needs no artifact to see it.
        counts: dict[str, int] = {}
        for family, _item in lost:
            counts[family] = counts.get(family, 0) + 1
        self.assertIn(
            f"- **shard {state.lost} uploaded no result** (its job failed or was cancelled before uploading): "
            f"{len(lost)} reference(s) not compared ({', '.join(f'{f} {n}' for f, n in counts.items())})",
            pull["body"],
        )
        self.assertIn(
            f"(shard {state.lost} uploaded no result, so {len(lost)} reference(s) were never generated)", pull["body"]
        )
        self.assertIn(f"- not compared: {len(lost)} ({len(lost)} not checked, ", pull["body"])
        tree = self.git(self.remote, "ls-tree", "-r", "--name-only", "fern-goldens/update").splitlines()
        alpha = next(p for p in tree if p.startswith("tests/fixtures/alpha/expected/") and p.endswith("lantern.py"))
        self.assertIn("lit_x:", self.remote_file("fern-goldens/update", alpha))
        timings = self.remote_file("fern-goldens/update", TIMINGS)
        self.assertIn("handwritten\tlantern\t4000.0", timings, "an item nothing generated keeps its timing")

    def test_a_corpus_row_under_a_later_tables_own_heading_regenerates_in_its_shard(self) -> None:
        """seldon-wrapper is CORPUS.md row 5371, in a table headed `| # | API |
        … |` rather than the manifest's own header. Run 42566793545's shard
        failed it as `fixture 'seldon-wrapper' is not a numbered CORPUS.md row`
        although the fetch and the corpus listing both read that row; over the
        real CORPUS.md, the shard regenerates it."""
        source = REPO / "tests/fixtures/corpus-sources/seldon-wrapper/openapi.yaml"
        fixtures = self.seed / "tests/fixtures"
        shutil.copy2(REPO / "tests/fixtures/CORPUS.md", fixtures / "CORPUS.md")
        # An empty golden directory lists the fixture in the corpus family.
        (fixtures / "seldon-wrapper/expected").mkdir(parents=True)
        (fixtures / "seldon-wrapper/expected/.gitkeep").write_text("", encoding="utf-8")
        sources = (REPO / "tests/fixtures/corpus-sources.tsv").read_text(encoding="utf-8").splitlines()
        recorded = [line for line in sources if line.startswith(("#", "seldon-wrapper\t"))]
        (fixtures / "corpus-sources.tsv").write_text("\n".join(recorded) + "\n", encoding="utf-8")
        (fixtures / "corpus-sources/seldon-wrapper").mkdir(parents=True)
        shutil.copy2(source, fixtures / "corpus-sources/seldon-wrapper/openapi.yaml")
        self.publish_seed()
        # The row's pinned URL, served by the stood-in curl with exactly the
        # bytes its recorded digest pins: read as bytes, so no newline is
        # translated, and written back by the stand-in as those same bytes.
        served = source.read_bytes()
        pinned = next(line.split("\t")[3] for line in recorded if line.startswith("seldon-wrapper\t"))
        self.assertEqual(pinned, hashlib.sha256(served).hexdigest())
        self.served = {"APIs/seldon.local/wrapper/0.1/openapi.yaml": served.decode("utf-8")}
        self.fern_tree("Seldon External API", source)
        state = self.run_workflow("corpus:seldon-wrapper", stop_after="shards")
        (shard,) = state.shards
        self.assertEqual(0, shard.returncode, shard.stderr)
        (result,) = state.artifacts.glob("fern-goldens-shard-*/result.json")
        record = json.loads(result.read_text(encoding="utf-8"))
        (item,) = record["items"]
        log = (result.parent / item["log"]).read_text(encoding="utf-8")
        self.assertNotIn("not a numbered CORPUS.md row", log)
        self.assertEqual(("corpus", "seldon-wrapper", "ok"), (item["family"], item["item"], item["status"]), log)
        written = [path for path in record["written"] if path.startswith("tests/fixtures/seldon-wrapper/expected/")]
        self.assertIn(
            "tests/fixtures/seldon-wrapper/expected/src/seldon_external_api/core/client_wrapper.py", written, log
        )
        for path in written:
            self.assertTrue((result.parent / "files" / path).is_file(), path)

    def test_an_incomplete_shard_is_red_before_anything_is_published(self) -> None:
        self.publish_seed()
        state = self.run_workflow(stop_after="shards")
        artifacts = state.artifacts
        plan = artifacts / "plan.json"
        result = artifacts / "fern-goldens-shard-0" / "result.json"
        record = json.loads(result.read_text(encoding="utf-8"))
        record["items"] = record["items"][1:]
        result.write_text(json.dumps(record), encoding="utf-8")
        incomplete = self.phase(
            self.clone(), "assemble", "--plan", str(plan), "--shards", str(artifacts), "--output", str(artifacts / "b1")
        )
        self.assertEqual(1, incomplete.returncode)
        self.assertIn("shard 0 does not account for its planned items: missing corpus alpha", incomplete.stderr)
        self.assertIn("**failure**: shard 0 does not account for its planned items", self.summary())
        # A failed assembly can neither be decided nor published.
        refused = self.phase(self.clone(), "apply", "--bundle", str(artifacts / "b1"))
        self.assertEqual(1, refused.returncode)
        self.assertIn("is a failed assembly", refused.stderr)
        self.assert_untouched()

    def test_a_symbolic_link_left_in_the_checkout_is_red_and_its_target_never_carried(self) -> None:
        self.publish_seed()
        outside = self.scratch / "outside.txt"
        outside.write_text("not a reference\n", encoding="utf-8")
        link = "tests/fixtures/alpha/stray.txt"
        self.stand_in({"rules": {"probe": self.refusal_rule}, "links": {"Alpha Lanterns": [[link, str(outside)]]}})
        state = self.run_workflow()
        (shard,) = state.shards
        self.assertEqual(1, shard.returncode)
        self.assertIn(f"corpus alpha generated {link} as a symbolic link", shard.stderr)
        # The shard's result names the fault, so the assembly refuses the bundle
        # rather than taking the shard for one that uploaded nothing.
        self.assertEqual(1, state.ran("assemble").returncode)
        self.assertIn(f"corpus alpha generated {link} as a symbolic link", state.ran("assemble").stderr)
        self.assertIsNone(state.decision)
        carried = [path for path in state.artifacts.rglob("*") if path.is_file() and not path.is_symlink()]
        self.assertFalse(any("not a reference" in path.read_text("utf-8", "replace") for path in carried), carried)
        self.assert_untouched()

    def test_a_comparison_that_cannot_run_is_red_never_a_pass(self) -> None:
        gates = self.seed / "tools/fern-goldens/decision-gates.tsv"
        gates.write_text(
            gates.read_text(encoding="utf-8").replace(
                "crozier compare {root}/tests", "crozier compare --no-such-flag {root}/tests"
            ),
            encoding="utf-8",
        )
        self.publish_seed()
        state = self.run_workflow()
        self.assertEqual(1, state.ran("decide").returncode)
        self.assertEqual("failure", state.outcome())
        self.assertIn("could not run (exit 2)", state.ran("decide").stderr)
        self.assertIn("**cannot run**", self.summary())
        self.assertIsNone(state.publish)
        self.assert_untouched()

    def hanging_decision(self) -> tuple[Path, Path, Journey, Path]:
        """A decision job's checkout with the bundle applied, its hand-written
        item's comparison (3 of 8) one that never ends: the checkout, the
        bundle, the run so far and the file that comparison touches as it starts."""
        gates = self.seed / "tools/fern-goldens/decision-gates.tsv"
        gates.write_text(
            "".join(
                line.split("\t", 3)[0] + "\titem\texit:0/3\t" + HANG + "\n"
                if line.startswith("handwritten\t")
                else line + "\n"
                for line in GATES.splitlines()
            ),
            encoding="utf-8",
        )
        self.publish_seed()
        state = self.run_workflow(stop_after="assemble")
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr)
        decider = self.clone()
        bundle = state.artifacts / "bundle"
        before = self.phase(decider, "resources", "--before", "apply")
        self.assertEqual(0, before.returncode, before.stderr)
        self.assertRegex(before.stdout, rf"^fern-goldens-weekly: before apply: {RESOURCE}\n$")
        self.assertEqual(0, self.phase(decider, "apply", "--bundle", str(bundle)).returncode)
        return decider, bundle, state, self.scratch / "hanging-comparison-started"

    def test_a_cgroup_memory_limit_holds_comparisons_back_until_memory_is_released(self) -> None:
        """Inside a container held to a runner's size, `/proc/meminfo` shows the
        host; the cgroup's limit is what is left. Its memory, not the host's, is
        what decide reports and what it starts another comparison against, and
        comparisons held back start once the group has room again."""
        decider, bundle, state, sentinel = self.hanging_decision()
        cgroup = self.scratch / "cgroup/job"
        cgroup.mkdir(parents=True)

        def limit(gib: float) -> None:
            (cgroup / "memory.max").write_text(f"{int(gib * 2**30)}\n", encoding="utf-8")
            (cgroup / "memory.current").write_text(f"{int(1.75 * 2**30)}\n", encoding="utf-8")
            (cgroup / "memory.stat").write_text(f"anon {2**30}\ninactive_file {2**29}\n", encoding="utf-8")

        limit(2.0)
        seen = self.phase(decider, "resources", "--before", "build", CROZIER_FERN_WEEKLY_CGROUP=str(cgroup))
        self.assertRegex(seen.stdout, r"memory available 0\.8 GiB\n$", "the limit less what the group cannot reclaim")
        # A malformed statistic counts nothing reclaimable: 2 - 1.75.
        (cgroup / "memory.stat").write_text("anon 1\ninactive_file lots\n", encoding="utf-8")
        seen = self.phase(decider, "resources", "--before", "build", CROZIER_FERN_WEEKLY_CGROUP=str(cgroup))
        self.assertRegex(seen.stdout, r"memory available 0\.2 GiB\n$", seen.stderr)
        limit(2.0)
        # A tighter enclosing group is what is left.
        for name, amount in (("memory.max", 2**30), ("memory.current", 2**30 - 2**27), ("memory.stat", "anon 1")):
            (cgroup.parent / name).write_text(f"{amount}\n", encoding="utf-8")
        seen = self.phase(decider, "resources", "--before", "build", CROZIER_FERN_WEEKLY_CGROUP=str(cgroup))
        self.assertRegex(seen.stdout, r"memory available 0\.1 GiB\n$", "the enclosing group's limit is tighter")
        # An enclosing group setting no limit (`max`), or with a malformed limit
        # or usage, limits nothing: the job's own group is what is left.
        for name, amount in (("memory.max", "max"), ("memory.max", "1G"), ("memory.current", "lots")):
            with self.subTest(enclosing=f"{name} {amount}"):
                (cgroup.parent / "memory.max").write_text(f"{2**30}\n", encoding="utf-8")
                (cgroup.parent / "memory.current").write_text(f"{2**30 - 2**27}\n", encoding="utf-8")
                (cgroup.parent / name).write_text(f"{amount}\n", encoding="utf-8")
                seen = self.phase(decider, "resources", "--before", "build", CROZIER_FERN_WEEKLY_CGROUP=str(cgroup))
                self.assertRegex(seen.stdout, r"memory available 0\.8 GiB\n$", seen.stderr)
        for name in ("memory.max", "memory.current", "memory.stat"):
            (cgroup.parent / name).unlink()
        # Nothing left at all: held back, never read as memory nothing reports.
        limit(1.25)
        text = self.killed_decision(
            decider,
            bundle,
            state.artifacts / "decision",
            sentinel,
            (2, "1"),
            2,
            env={"CROZIER_FERN_WEEKLY_CGROUP": str(cgroup)},
            release=(lambda: limit(64.0), 7),
        )
        lines = text.splitlines()
        hanging = next(index for index, line in enumerate(lines) if "comparison 3/8" in line and " started: " in line)
        self.assertIn("memory available 0.0 GiB", lines[hanging])
        self.assertEqual(
            ["1 started", "1 ended", "2 started", "2 ended", "3 started"],
            [
                " ".join(re.findall(r"comparison ([0-9])/8 .*\) (started|ended)", line)[0])
                for line in lines[1 : hanging + 1]
            ],
            "held to one at a time while the group had less than the reserve",
        )
        after = [re.findall(r"comparison ([0-9])/8 .*\) (started|ended)", line)[0] for line in lines[hanging + 1 :]]
        self.assertEqual({"4", "5", "6", "7", "8"}, {number for number, moment in after if moment == "ended"}, text)
        self.assertNotIn(("3", "ended"), after, "the rest started beside the running one once the group had room")
        # What is reported is the tighter of the machine's and the group's, so
        # the machine running this test bounds it too; decide guarantees only
        # that each comparison it started beside the running one had at least
        # the reserve (1 GiB) available, and never more than the group leaves
        # (64 - (1.75 - 0.5) = 62.75 GiB).
        released = [
            float(re.findall(r"memory available ([0-9.]+) GiB", line)[-1])
            for line in lines[hanging + 1 :]
            if " started: " in line
        ]
        self.assertEqual(5, len(released), text)
        self.assertTrue(all(1.0 <= amount <= 62.8 for amount in released), text)

    def test_memory_under_the_floor_mid_comparison_stops_the_newest_which_reruns_alone(self) -> None:
        self.assert_guarded_decision()

    def test_rerun_ordering_reads_lifecycle_events_and_ignores_progress_between_them(self) -> None:
        def line(text: str) -> str:
            return f"fern-goldens-weekly: {text}"

        first = "comparison 1/2 (corpus `alpha`)"
        rerun = "comparison 2/2 (corpus `beta`) (again, alone)"
        serial = [(first, "ended"), (rerun, "started"), (rerun, "ended")]
        adjacent = [
            line(f"{first} ended: pass in 0.1s; disk free 9.0 GiB"),
            line(f"{rerun} started: `sh gate.sh beta`; disk free 9.0 GiB"),
            line(f"{rerun} ended: pass in 0.1s; disk free 9.0 GiB"),
        ]
        heartbeat = line(f"decide: running {rerun}; memory available 32.0 GiB")
        stop = line("comparison 2/2 (corpus `beta`) stopped: memory available 0.5 GiB is under the 1.0 GiB floor")
        self.assertEqual(serial, lifecycle_events(adjacent))
        self.assertEqual(serial, lifecycle_events([stop, adjacent[0], adjacent[1], heartbeat, heartbeat, adjacent[2]]))
        # An end before its start, or a rerun started before the rest ended, still differs.
        self.assertNotEqual(serial, lifecycle_events([adjacent[0], adjacent[2], heartbeat, adjacent[1]]))
        self.assertNotEqual(serial, lifecycle_events([adjacent[1], heartbeat, adjacent[0], adjacent[2]]))

    def test_a_platform_without_proc_finds_a_stopped_comparisons_processes_through_ps(self) -> None:
        """macOS has no `/proc`: the processes a stopped comparison started are
        found through `ps`, and end with it all the same."""
        self.assert_guarded_decision(CROZIER_FERN_WEEKLY_PROC=str(self.scratch / "no-proc"))

    def test_with_no_process_listing_a_stop_ends_the_comparison_and_says_what_it_could_not(self) -> None:
        """No `/proc` and a `ps` that fails: the guard still stops the newest
        comparisons and reruns them alone, and says that what each started
        was not ended, which then runs on until it finishes by itself."""
        failing = self.scratch / "failing-ps"
        write_executable(failing / "ps", "#!/bin/sh\nexit 1\n")
        self.assert_guarded_decision(
            listed=False,
            CROZIER_FERN_WEEKLY_PROC=str(self.scratch / "no-proc"),
            PATH=f"{failing}{os.pathsep}{self.bin}{os.pathsep}{os.environ['PATH']}",
        )

    def assert_guarded_decision(self, *, listed: bool = True, **env: str) -> None:
        """The reserve is read only as a comparison starts; one that grows
        after it has started can starve the runner (run 42566793545's second
        decision job died with the runner out of contact). While three run and
        the memory left stays under the floor, decide stops the newest, then
        the next newest, each with everything it started, until one is left;
        says so; starts nothing more until there is room; runs each stopped one
        again alone once the rest are done; and records each rerun's verdict
        once. A heartbeat names what is running and the memory left meanwhile."""
        if sys.platform == "win32":
            raise unittest.SkipTest("the stand-in comparisons are POSIX shell scripts")
        block = self.scratch / "block"
        block.mkdir()
        (self.seed / "gates").mkdir()
        # alpha's, beta's and lantern's comparisons each hold a child and a
        # grandchild until `go`, each writing its pid, so a stop is seen to end all.
        write_executable(
            self.seed / "gates/block.sh",
            '#!/bin/sh\necho "$1" >> "$BLOCK_DIR/started"\n'
            'case "$1" in alpha|beta|lantern) sh "$(dirname "$0")/hold.sh" "$1" child ;; esac\n'
            # A rerun stays open until a heartbeat has named it (bounded, so a missing
            # one fails the ordering check below instead of hanging), which puts a
            # progress line between its start and its end on every host.
            'if [ "$(grep -cx "$1" "$BLOCK_DIR/started")" -ge 2 ]; then\n'
            "  polls=0\n"
            '  until grep -q "decide: running comparison [0-9]/8 (.*\\`$1\\`) (again, alone)" "$BLOCK_LOG"; do\n'
            '    polls=$((polls + 1)); [ "$polls" -lt 600 ] || break; sleep 0.1\n'
            "  done\n"
            "fi\n"
            "exit 0\n",
        )
        write_executable(
            self.seed / "gates/hold.sh",
            '#!/bin/sh\necho $$ >> "$BLOCK_DIR/$1.pids"\n'
            'if [ "$2" = child ]; then sh "$(dirname "$0")/hold.sh" "$1" grandchild; exit $?; fi\n'
            'while [ ! -f "$BLOCK_DIR/go" ]; do sleep 0.1; done\n',
        )
        header, *rows = GATES.splitlines()
        blocking = [row.split("\t", 1)[0] + "\titem\texit:0/3\tsh {root}/gates/block.sh {item}" for row in rows]
        (self.seed / "tools/fern-goldens/decision-gates.tsv").write_text(
            "\n".join([header, *blocking]) + "\n", encoding="utf-8"
        )
        self.publish_seed()
        state = self.run_workflow(stop_after="assemble")
        self.assertEqual(0, state.ran("assemble").returncode, state.ran("assemble").stderr)
        decider = self.clone()
        bundle = state.artifacts / "bundle"
        self.assertEqual(0, self.phase(decider, "apply", "--bundle", str(bundle)).returncode)
        cgroup = self.scratch / "cgroup/job"
        cgroup.mkdir(parents=True)

        def available(gib: float) -> None:
            (cgroup / "memory.max").write_text(f"{64 * 2**30}\n", encoding="utf-8")
            (cgroup / "memory.current").write_text(f"{int((64 - gib) * 2**30)}\n", encoding="utf-8")
            (cgroup / "memory.stat").write_text("inactive_file 0\n", encoding="utf-8")

        available(32.0)
        log = self.scratch / "guarded-decide.log"
        started = block / "started"
        with log.open("w", encoding="utf-8") as written:
            decide = subprocess.Popen(
                [
                    sys.executable,
                    str(decider / "tools/fern-goldens/weekly.py"),
                    *("decide", "--bundle", str(bundle), "--output", str(state.artifacts / "decision")),
                    *("--jobs", "3", "--reserve-gib", "1", "--floor-gib", "1", "--heartbeat-seconds", "1"),
                ],
                cwd=decider,
                env=self.environment(
                    decider,
                    BLOCK_DIR=str(block),
                    BLOCK_LOG=str(log),
                    CROZIER_FERN_WEEKLY_CGROUP=str(cgroup),
                    **env,
                ),
                stdout=written,
                stderr=subprocess.STDOUT,
                start_new_session=True,
            )

            def end_group() -> None:
                # A failing case leaves its blocked comparisons running.
                with contextlib.suppress(ProcessLookupError):
                    os.killpg(decide.pid, signal.SIGKILL)

            self.addCleanup(end_group)

            def wait_for(condition: Callable[[], bool], what: str) -> None:
                for _ in range(300):
                    if condition() or decide.poll() is not None:
                        break
                    time.sleep(0.1)
                self.assertTrue(condition(), f"{what}:\n{log.read_text(encoding='utf-8')}")

            def pids(item: str) -> list[int]:
                path = block / f"{item}.pids"
                return [int(pid) for pid in path.read_text(encoding="utf-8").split()] if path.exists() else []

            def alive(pid: int) -> bool:
                try:
                    os.kill(pid, 0)
                except ProcessLookupError:
                    return False
                # A process killed but not yet reaped by its parent is a zombie.
                state = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True)
                return not state.stdout.strip().startswith("Z")

            three = ["alpha", "beta", "lantern"]
            wait_for(
                lambda: started.exists()
                and sorted(started.read_text(encoding="utf-8").split()) == three
                and all(len(pids(item)) == 2 for item in three),
                "all three run, each with its child and grandchild",
            )
            available(0.5)
            wait_for(lambda: log.read_text(encoding="utf-8").count(" stopped: ") == 2, "the two newer ones stopped")
            # Their children and grandchildren ended with them where a listing
            # named them; with none, they run on until released. alpha's still run.
            for item in ("beta", "lantern"):
                self.assertEqual(2, len(pids(item)))
                if listed:
                    wait_for(lambda item=item: not any(map(alive, pids(item))), f"every process {item}'s ended")
                else:
                    self.assertTrue(all(map(alive, pids(item))), f"no listing named what {item}'s started")
            self.assertTrue(all(map(alive, pids("alpha"))), "the oldest comparison's processes are untouched")
            time.sleep(2)
            held = log.read_text(encoding="utf-8")
            self.assertEqual(2, held.count(" stopped: "), "one left running is never stopped")
            self.assertNotIn("comparison 4/8", held, "nothing more starts while memory is short")
            self.assertRegex(held, r"decide: running comparison 1/8 \(corpus `alpha`\); memory available 0\.5 GiB")
            available(32.0)
            (block / "go").write_text("", encoding="utf-8")
            self.assertEqual(0, decide.wait(timeout=120), log.read_text(encoding="utf-8"))
        lines = log.read_text(encoding="utf-8").splitlines()
        stopped = [line.split("fern-goldens-weekly: ", 1)[1] for line in lines if " stopped: " in line]
        floor = "stopped: memory available 0.5 GiB is under the 1.0 GiB floor with"
        unlisted = "" if listed else " (no process listing answered, so only it, not what it started, was ended)"
        self.assertEqual(
            [
                f"comparison 3/8 (handwritten `lantern`) {floor} 3 comparison(s) running; it runs again alone{unlisted}",
                f"comparison 2/8 (corpus `beta`) {floor} 2 comparison(s) running; it runs again alone{unlisted}",
            ],
            stopped,
        )
        # A heartbeat can fall between a rerun's start and its end on a slow
        # runner (run 48226406678's macOS lane); it records no comparison
        # event, so adjacency is read over the event lines alone.
        lines = [line for line in lines if "decide: running " not in line]
        ended = [i for i, line in enumerate(lines) if re.search(r"comparison [0-9]/8 .*\) ended: ", line)]
        self.assertEqual(8, len(ended), "each comparison ends once: a stopped one only on its rerun")
        reruns = [
            f"comparison {label} (again, alone)" for label in ("2/8 (corpus `beta`)", "3/8 (handwritten `lantern`)")
        ]
        self.assertEqual(
            [(rerun, moment) for rerun in reruns for moment in ("started", "ended")],
            lifecycle_events(lines)[-4:],
            "each reruns alone, after every other ended",
        )
        for rerun in reruns:
            start = next(i for i, line in enumerate(lines) if f"{rerun} started: " in line)
            end = next(i for i, line in enumerate(lines) if f"{rerun} ended: pass" in line)
            self.assertTrue(
                any(f"decide: running {rerun}; " in line for line in lines[start + 1 : end]),
                f"a heartbeat names {rerun} between its start and its end:\n" + "\n".join(lines[start : end + 1]),
            )
        for item in ("beta", "lantern"):
            self.assertEqual(2, started.read_text(encoding="utf-8").split().count(item))
        recorded = json.loads((state.artifacts / "decision/decision.json").read_text(encoding="utf-8"))
        for item in ("beta", "lantern"):
            runs = [run["verdict"] for run in recorded["gates"] if run["item"] == item]
            self.assertEqual(["pass"], runs, f"{item}'s rerun verdict, recorded once")
        self.assertEqual({"pass"}, {run["verdict"] for run in recorded["gates"]})

    def test_a_decision_killed_mid_comparison_leaves_a_log_naming_it_and_the_resources_left(self) -> None:
        """A runner that dies mid-step leaves only what the step already wrote:
        the decision writes each comparison's start and end (its elapsed time and
        verdict) and the free disk and available memory at every boundary as it
        runs, so the log of a decision killed inside a comparison names it."""
        decider, bundle, state, sentinel = self.hanging_decision()
        resource = RESOURCE
        # The decision job's line before each setup step: the step it is about to run and what is left.
        before = self.phase(decider, "resources", "--before", "apply")
        self.assertEqual(0, before.returncode, before.stderr)
        self.assertRegex(before.stdout, rf"^fern-goldens-weekly: before apply: {resource}\n$")
        refused = self.phase(
            decider, "decide", "--bundle", str(bundle), "--output", str(self.scratch / "d"), "--jobs", "-1"
        )
        self.assertEqual(1, refused.returncode)
        self.assertIn("--jobs -1: name how many comparisons run at once", refused.stderr)
        refused = self.phase(
            decider, "decide", "--bundle", str(bundle), "--output", str(self.scratch / "d"), "--reserve-gib", "-1"
        )
        self.assertEqual(1, refused.returncode)
        self.assertIn("--reserve-gib -1.0: name the GiB to keep available, 0 or more", refused.stderr)
        for option, value, message in (
            ("--floor-gib", "-1", "--floor-gib -1.0: name the GiB below which comparisons are stopped, a finite"),
            ("--floor-gib", "inf", "--floor-gib inf: name the GiB below which comparisons are stopped, a finite"),
            ("--heartbeat-seconds", "0", "--heartbeat-seconds 0.0: name a finite positive interval"),
            ("--heartbeat-seconds", "inf", "--heartbeat-seconds inf: name a finite positive interval"),
        ):
            with self.subTest(option=option, value=value):
                refused = self.phase(
                    decider, "decide", "--bundle", str(bundle), "--output", str(self.scratch / "d"), option, value
                )
                self.assertEqual(1, refused.returncode, refused.stdout)
                self.assertIn(message, refused.stderr)
        hanging = rf"comparison 3/8 \(handwritten `lantern`\) started: `{re.escape(HANG)}`; {resource}"
        # One at a time, the runner dies with the hanging comparison the log's
        # last line; several at once, it dies once every other one has ended.
        # A reserve no machine has keeps several allowed comparisons to one at a time.
        # By default one per CPU decide may use: pinned to one, one at a time.
        for jobs, reserve, others in ((1, "6", 2), (2, "6", 7), (4, "1048576", 2), (0, "6", 2)):
            with self.subTest(jobs=jobs, reserve=reserve):
                if sys.platform != "linux" and (not jobs or reserve == "1048576"):
                    # Off Linux decide reads no CPU affinity to pin and no memory to reserve.
                    self.skipTest("the CPU affinity and available memory decide admits by are Linux's")
                sentinel.unlink(missing_ok=True)
                text = self.killed_decision(
                    decider, bundle, state.artifacts / "decision", sentinel, (jobs, reserve), others
                )
                jobs = jobs or 1
                lines = text.splitlines()
                self.assertTrue(lines, "the killed decision's log is empty: its progress never reached the step log")
                self.assertRegex(
                    lines[0],
                    rf"^fern-goldens-weekly: decide: 8 comparison\(s\) to run, up to {jobs} item comparison\(s\) "
                    rf"at once; {resource}$",
                )
                ended = [line for line in lines if " ended: " in line]
                self.assertEqual(others, len(ended), text)
                for line in ended:
                    self.assertRegex(
                        line, rf"^fern-goldens-weekly: comparison [0-9]/8 \(.*\) ended: pass in [0-9.]+s; {resource}$"
                    )
                self.assertNotIn("comparison 3/8 (handwritten `lantern`) ended", text)
                self.assertEqual(
                    1, sum(bool(re.fullmatch(rf"fern-goldens-weekly: {hanging}", line)) for line in lines), text
                )
                # Started in the planned order, never more at once than allowed:
                # two at once when two may run, else one at a time.
                events = [
                    re.match(r"fern-goldens-weekly: comparison ([0-9])/8 .*\) (started|ended): ", line)
                    for line in lines
                ]
                starts = [int(event.group(1)) for event in events if event and event.group(2) == "started"]
                self.assertEqual(sorted(starts), starts, text)
                flight, widest = set(), 0
                for event in filter(None, events):
                    (flight.add if event.group(2) == "started" else flight.discard)(event.group(1))
                    widest = max(widest, len(flight))
                self.assertEqual(1 if others == 2 else jobs, widest, text)
                if others == 2:
                    self.assertRegex(
                        lines[-1], rf"^fern-goldens-weekly: {hanging}$", "the last line names where it died"
                    )
                self.assertFalse((state.artifacts / "decision/decision.json").exists(), "a killed decision writes none")

    def test_comparisons_finishing_out_of_order_are_recorded_in_the_planned_order(self) -> None:
        """Comparisons run side by side finish in any order; the decision and its
        reports list them in the planned order."""
        slow = 'sh -c \'sleep 3; exec "$0" "$@"\' '
        gates = self.seed / "tools/fern-goldens/decision-gates.tsv"
        gates.write_text(
            gates.read_text(encoding="utf-8").replace(
                "exit:0/3\t{root}/target/release/crozier compare {root}/tests/fixtures/",
                "exit:0/3\t" + slow + "{root}/target/release/crozier compare {root}/tests/fixtures/",
            ),
            encoding="utf-8",
        )
        self.publish_seed()
        state = self.run_workflow(decide_jobs="4")
        decided = state.ran("decide")
        self.assertEqual(0, decided.returncode, decided.stderr)
        self.assertEqual("match", state.outcome(), self.summary())
        ended = re.findall(r"comparison ([0-9])/8 \(.*\) ended: pass", decided.stdout)
        self.assertEqual(["1", "2"], sorted(ended[-2:]), "the slowed corpus comparisons finish last")
        runs = state.recorded()["gates"]
        assert isinstance(runs, list)
        self.assertEqual(
            [("corpus", "alpha"), ("corpus", "beta"), ("handwritten", "lantern")],
            [(run["family"], run["item"]) for run in runs[:3]],
        )
        self.assertEqual(
            ["0000-corpus-alpha.log", "0001-corpus-beta.log", "0002-handwritten-lantern.log"],
            [run["report"] for run in runs[:3]],
        )
        self.assertEqual("success", state.status())

    def killed_decision(
        self,
        root: Path,
        bundle: Path,
        output: Path,
        sentinel: Path,
        limits: tuple[int, str],
        others: int,
        *,
        env: Mapping[str, str] | None = None,
        release: tuple[Callable[[], None], int] | None = None,
    ) -> str:
        """A decision terminated as the runner's shutdown terminates its step
        (SIGTERM, exit 143) once its hanging comparison has started and the
        `others` it can finish have ended (after `release`'s action, its count
        too); what its step log then holds."""
        if sys.platform == "win32":
            raise unittest.SkipTest("terminating a decision mid-comparison needs POSIX process groups")
        jobs, reserve = limits
        pin: Callable[[], None] | None = None
        if not jobs:
            if sys.platform != "linux":
                raise unittest.SkipTest("the default job count is read from the CPU affinity Linux reports")

            def pin() -> None:
                # The default sizes itself to the CPUs it may use: pinned to one here.
                os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})

        log = self.scratch / f"decide-{jobs}-{reserve}.log"
        with log.open("w", encoding="utf-8") as written:
            decide = subprocess.Popen(
                [
                    sys.executable,
                    str(root / "tools/fern-goldens/weekly.py"),
                    *("decide", "--bundle", str(bundle), "--output", str(output)),
                    *("--jobs", str(jobs), "--reserve-gib", reserve),
                ],
                cwd=root,
                env=self.environment(root, HANG_SENTINEL=str(sentinel), **(env or {})),
                stdout=written,
                stderr=subprocess.STDOUT,
                start_new_session=True,
                preexec_fn=pin,
            )
            self.addCleanup(lambda: decide.poll() is None and os.killpg(decide.pid, signal.SIGKILL))
            stages = [(None, others)] if release is None else [(None, others), release]
            for action, count in stages:
                if action is not None:
                    # Settled before the release: nothing more starts while held.
                    time.sleep(3)
                    self.assertEqual(others, log.read_text(encoding="utf-8").count(" ended: "))
                    action()
                for _ in range(1200):
                    ended = log.read_text(encoding="utf-8").count(" ended: ")
                    if (sentinel.exists() and ended >= count) or decide.poll() is not None:
                        break
                    time.sleep(0.1)
                self.assertTrue(sentinel.exists(), log.read_text(encoding="utf-8"))
            decide.terminate()
            self.assertEqual(-signal.SIGTERM, decide.wait(timeout=30))
            os.killpg(decide.pid, signal.SIGKILL)
        return log.read_text(encoding="utf-8")

    def test_a_corpus_comparison_that_could_not_be_processed_is_red_and_publishes_nothing(self) -> None:
        """The corpus gate reads `report_fixture_diffs`' report; one that says it
        could not process an item's comparison is no decision. The report comes
        from a stand-in for that reporter, which needs the full fixture tree and
        crozier-e2e's build; everything after it is the real decision."""
        reporter = self.seed / "stand-in-fixtures-report"
        write_executable(
            reporter,
            r"""
            #!/usr/bin/env python3
            import sys

            corpus = sys.argv[1]
            failed = corpus == "alpha"
            print(f"=== {corpus} ===")
            print("  Comparison processing failed: ledger rows disagree" if failed else "  no differences.")
            print("0 comparison generation failure(s) across the reported corpora.")
            print(f"{int(failed)} comparison processing failure(s) across the reported corpora.")
            print("\n0 differing file(s) across the reported corpora.")
            """,
        )
        gates = self.seed / "tools/fern-goldens/decision-gates.tsv"
        gates.write_text(
            "\n".join(
                "corpus\titem\tfixtures-report\t{root}/stand-in-fixtures-report {item}"
                if line.startswith("corpus\t")
                else line
                for line in gates.read_text(encoding="utf-8").splitlines()
            )
            + "\n",
            encoding="utf-8",
        )
        self.publish_seed()
        state = self.run_workflow()
        decided = state.ran("decide")
        self.assertEqual(1, decided.returncode)
        self.assertEqual("failure", state.outcome())
        self.assertIn("for corpus `alpha` could not run", decided.stderr)
        self.assertNotIn("for corpus `beta`", decided.stderr)
        self.assertIn("- **cannot run**: `{root}/stand-in-fixtures-report {item}` for corpus `alpha`", self.summary())
        self.assertIsNone(state.publish, "the workflow publishes nothing after a red decision")
        # Nor does the publication phase, run over that decision anyway.
        refused = self.publish(state.artifacts / "bundle", state.artifacts / "decision")
        self.assertEqual(1, refused.returncode)
        self.assertIn("the decision is 'failure'; only a match or a diff is published", refused.stderr)
        self.assert_untouched()
        self.assertEqual(
            "fern_cli_version\tfern_python_sdk_version\tchecked_on\toutcome",
            self.remote_file("main", "tests/fixtures/fern-pair-checks.tsv"),
            "no checked pair is recorded",
        )

    def test_a_bundle_is_applied_only_over_the_commit_it_was_planned_on(self) -> None:
        self.publish_seed()
        state = self.run_workflow(stop_after="decide")
        self.assertEqual("match", state.outcome())
        moved = self.clone()
        (moved / "README.md").write_text("main moved on after the plan\n", encoding="utf-8")
        self.git(moved, "add", "README.md")
        self.git(moved, "commit", "-qm", "move main")
        self.git(moved, "push", "-q", "origin", "HEAD:main")
        refused = self.publish(state.artifacts / "bundle", state.artifacts / "decision")
        self.assertEqual(1, refused.returncode)
        self.assertIn("the bundle was generated over", refused.stderr)
        self.assertIn("but this checkout is at", refused.stderr)
        self.assertEqual(["main"], self.remote_branches())
        self.assertEqual([], self.pulls())

    def test_a_shard_or_decision_over_the_wrong_tree_is_refused(self) -> None:
        self.publish_seed()
        state = self.run_workflow(stop_after="decide")
        plan, bundle = state.artifacts / "plan.json", state.artifacts / "bundle"
        unapplied = self.phase(self.clone(), "decide", "--bundle", str(bundle), "--output", str(state.artifacts / "d2"))
        self.assertEqual(1, unapplied.returncode)
        self.assertIn("run `apply` before `decide`", unapplied.stderr)
        moved = self.clone()
        (moved / "README.md").write_text("main moved on after the plan\n", encoding="utf-8")
        self.git(moved, "add", "README.md")
        self.git(moved, "commit", "-qm", "move main")
        self.git(moved, "push", "-q", "origin", "HEAD:main")
        elsewhere = self.phase(
            self.clone(), "shard", "--plan", str(plan), "--index", "0", "--output", str(state.artifacts / "s2")
        )
        self.assertEqual(1, elsewhere.returncode)
        self.assertIn("the plan was made over", elsewhere.stderr)
        self.assertIn("check out the plan's commit", elsewhere.stderr)

    def test_a_decision_over_a_checkout_that_drifted_after_apply_is_refused(self) -> None:
        """Each of `decide`'s own guards, past the one a bundle's carried files
        trip: a file the bundle deletes is back, or the pair the checkout
        declares is not the bundle's."""
        self.publish_seed()
        self.stand_in(
            {
                "rules": {"probe": self.refusal_rule},
                "tweaks": {"Alpha Lanterns": [["core/force_multipart.py", None, None]]},
            }
        )
        state = self.run_workflow(stop_after="decide")
        self.assertEqual("diff", state.outcome(), self.summary())
        bundle = state.artifacts / "bundle"
        record = json.loads((bundle / "bundle.json").read_text(encoding="utf-8"))
        (removed,) = record["deleted"]
        self.assertTrue(removed.endswith("core/force_multipart.py"), removed)

        restored = self.clone()
        self.assertEqual(0, self.phase(restored, "apply", "--bundle", str(bundle)).returncode)
        self.git(restored, "checkout", "HEAD", "--", removed)
        refused = self.phase(restored, "decide", "--bundle", str(bundle), "--output", str(state.artifacts / "d2"))
        self.assertEqual(1, refused.returncode)
        self.assertIn(f"this checkout still has {removed}, which the bundle deletes", refused.stderr)

        # The carried files all match; only the pair the bundle records moved.
        other = state.artifacts / "other-pair"
        shutil.copytree(bundle, other)
        (other / "bundle.json").write_text(
            json.dumps({**record, "pair": {"cli": OLD.cli, "generator": OLD.generator}}), encoding="utf-8"
        )
        applied = self.clone()
        self.assertEqual(0, self.phase(applied, "apply", "--bundle", str(bundle)).returncode)
        refused = self.phase(applied, "decide", "--bundle", str(other), "--output", str(state.artifacts / "d3"))
        self.assertEqual(1, refused.returncode)
        self.assertIn(f"this checkout declares Fern CLI {CANDIDATE.cli}", refused.stderr)
        self.assertIn(f"not the bundle's Fern CLI {OLD.cli}", refused.stderr)
        self.assertFalse(
            (state.artifacts / "d2/decision.json").exists() or (state.artifacts / "d3/decision.json").exists()
        )

    def test_a_missing_token_is_red_before_any_work_or_remote_step(self) -> None:
        self.publish_seed()
        state = self.run_workflow(NO_TOKEN="1")
        self.assertEqual(1, state.ran("resolve").returncode)
        self.assertIn("RELEASE_PLZ_TOKEN is not set", state.ran("resolve").stderr)
        self.assertIsNone(state.plan)
        decided = self.run_workflow(stop_after="decide")
        artifacts = decided.artifacts
        unauthenticated = self.publish(artifacts / "bundle", artifacts / "decision", GH_TOKEN="<unset>")
        self.assertEqual(1, unauthenticated.returncode)
        self.assertIn("GH_TOKEN (the workflow's RELEASE_PLZ_TOKEN) is not set", unauthenticated.stderr)
        self.assertIn("Steps completed before it:\n- none", self.summary())
        self.assert_untouched()

    def test_a_refused_auto_merge_is_red_and_the_next_run_finishes_it(self) -> None:
        self.publish_seed()
        state = self.run_workflow(stop_after="decide")
        bundle, decision = state.artifacts / "bundle", state.artifacts / "decision"
        refused = self.publish(bundle, decision, GH_FAIL="pr merge")
        self.assertEqual(1, refused.returncode)
        summary = self.summary().split("## Fern goldens: publication failed", 1)[1]
        self.assertIn("enabling auto-merge on #1 failed", summary)
        self.assertIn("- push fern-goldens/update: pushed", summary)
        self.assertIn("- pull request: opened #1", summary)
        self.assertNotIn("auto-merge: enabled", summary)
        self.assertIsNone(self.pulls()[0]["autoMergeRequest"])

        finished = self.publish(bundle, decision)
        self.assertEqual(0, finished.returncode, finished.stderr)
        self.assertIn("already on the remote", finished.stdout)
        self.assertIn("pull request: updated #1", finished.stdout)
        (pull,) = self.pulls()
        self.assertEqual({"mergeMethod": "SQUASH"}, pull["autoMergeRequest"])

    def test_a_lost_response_is_red_and_the_next_run_reuses_what_the_remote_applied(self) -> None:
        self.publish_seed()
        state = self.run_workflow(stop_after="decide")
        bundle, decision = state.artifacts / "bundle", state.artifacts / "decision"
        lost = self.publish(bundle, decision, GH_LOSE="pr create")
        self.assertEqual(1, lost.returncode)
        self.assertIn("opening the pull request failed", self.summary())
        self.assertEqual(1, len(self.pulls()), "the remote applied the create")

        lost_merge = self.publish(bundle, decision, GH_LOSE="pr merge")
        self.assertEqual(1, lost_merge.returncode)
        self.assertIn("pull request: updated #1", lost_merge.stdout)

        finished = self.publish(bundle, decision)
        self.assertEqual(0, finished.returncode, finished.stderr)
        self.assertIn("auto-merge: already enabled", finished.stdout)
        (pull,) = self.pulls()
        self.assertEqual({"mergeMethod": "SQUASH"}, pull["autoMergeRequest"])
        self.assertEqual(["fern-goldens/update", "main"], self.remote_branches())
        merges = [
            call
            for call in json.loads(self.gh_state.read_text(encoding="utf-8"))["calls"]
            if call[:2] == ["pr", "merge"]
        ]
        self.assertEqual(1, len(merges), "an enabled auto-merge is not requested again")

    def test_a_rejected_push_or_label_is_red_and_says_what_completed(self) -> None:
        self.publish_seed()
        state = self.run_workflow(stop_after="decide")
        bundle, decision = state.artifacts / "bundle", state.artifacts / "decision"
        hook = self.remote / "hooks" / "pre-receive"
        write_executable(hook, "#!/bin/sh\necho 'protected by the stand-in remote' >&2\nexit 1\n")
        rejected = self.publish(bundle, decision)
        self.assertEqual(1, rejected.returncode)
        summary = self.summary().split("## Fern goldens: publication failed", 1)[1]
        self.assertIn("pushing fern-goldens/update failed", summary)
        self.assertIn("protected by the stand-in remote", summary)
        self.assertIn("- commit:", summary)
        self.assertNotIn("- push", summary)
        self.assert_untouched()
        hook.unlink()

        unlabelled = self.publish(bundle, decision, GH_FAIL="label create")
        self.assertEqual(1, unlabelled.returncode)
        self.assertIn("could not create the fern-goldens label", unlabelled.stderr)
        self.assertEqual([], self.pulls())
        self.assertEqual(["fern-goldens/update", "main"], self.remote_branches())
        finished = self.publish(bundle, decision)
        self.assertEqual(0, finished.returncode, finished.stderr)
        self.assertIn("label fern-goldens: created", finished.stdout)
        self.assertIn("already on the remote", finished.stdout)
        self.assertEqual(1, len(self.pulls()))

    def test_family_gates_run_a_shared_command_once_and_attribute_its_report(self) -> None:
        """A gate that decides whole families runs once however many rows name
        it; a rejection lists each item its report names, and a report naming
        none is listed whole under its family. An item's name inside a longer
        one (`lantern` in `types/lantern.py` or `alpha_lanterns`) names no item."""
        if sys.platform != "linux":
            raise unittest.SkipTest("the default job count is read from the CPU affinity Linux reports")
        compare_all = "{root}/target/release/crozier compare {root}/tests/fixtures/alpha/crozier.yml"
        refuse = "{root}/target/release/crozier --no-config generate --spec {root}/docs/fern-refusals/lantern-refused/probe.yml --output {scratch}/out"
        (self.seed / "tools/fern-goldens/decision-gates.tsv").write_text(
            "family\tscope\tverdict\tcommand\n"
            f"corpus\tfamily\texit:0/3\t{compare_all}\n"
            f"handwritten\tfamily\texit:0/3\t{compare_all}\n"
            f"refusals\tfamily\texit:1/0\t{refuse}\n" + "".join(line + "\n" for line in GATES.splitlines()[4:]),
            encoding="utf-8",
        )
        self.add_refused_class()
        self.publish_seed()
        self.stand_in(
            {
                "rules": {
                    "probe": self.refusal_rule,
                    "Refused Lanterns": {"generate": [1, "Lantern 'harbour' cannot be lit"]},
                },
                "tweaks": {"Alpha Lanterns": [["types/lantern.py", "lit:", "lit_state:"]]},
            }
        )
        state = self.run_workflow()
        self.assertEqual("diff", state.outcome(), self.summary())
        self.assertEqual(1, state.gate_commands().count(compare_all), "the shared command ran once")
        # By default as many item comparisons at once as the CPUs decide may
        # use; each family's runs alone, after every item comparison.
        progress = state.ran("decide").stdout.splitlines()
        self.assertIn(f"up to {len(os.sched_getaffinity(0))} item comparison(s) at once", progress[0])
        events = [
            (match.group(1), match.group(2) is not None, match.group(3))
            for match in (
                re.match(r"fern-goldens-weekly: comparison ([0-9]+)/[0-9]+ \(.*?( `.*`)?\) (started|ended): ", line)
                for line in progress
            )
            if match
        ]
        families = [index for index, (_, per_item, moment) in enumerate(events) if not per_item and moment == "started"]
        self.assertEqual(2, len(families), progress)
        self.assertTrue(all(per_item for _, per_item, _ in events[: families[0]]), progress)
        for index in families:
            self.assertEqual((events[index][0], False, "ended"), events[index + 1], "a family's comparison runs alone")
        self.assertEqual({"corpus": ["alpha"], "refusals": ["(the gate's report names no item)"]}, state.failing())
        runs = state.recorded()["gates"]
        assert isinstance(runs, list)
        (shared,) = (run["report"] for run in runs if run["command"] == compare_all)
        report = (state.artifacts / "decision/reports" / shared).read_text(encoding="utf-8")
        self.assertIn("types/lantern.py", report, "the shared report spells `lantern` only inside longer names")
        self.assertIn("alpha_lanterns", report)
        (pull,) = self.pulls()
        failing = pull["body"].split("## Failing items", 1)[1].split("## Inventory", 1)[0]
        self.assertIn("tests/fixtures/alpha/crozier.yml", failing)
        self.assertIn("### refusals (1)", failing)
        self.assertIn("generated", failing, "a report naming no item is quoted whole")

    def test_a_concurrent_push_to_the_branch_fails_the_lease_and_the_next_run_reconciles(self) -> None:
        self.publish_seed()
        first = self.run_workflow()
        self.assertEqual(0, first.ran("publish").returncode, first.ran("publish").stderr)
        published = self.git(self.remote, "rev-parse", "refs/heads/fern-goldens/update")
        self.stand_in({"rules": {"probe": self.refusal_rule}, "generator_config": {"stand_in_revision": 3}})
        state = self.run_workflow(stop_after="decide")
        # Another writer lands on the branch between the run's read and its push.
        real_git = shutil.which("git")
        assert real_git is not None
        concurrent = self.git(self.remote, "commit-tree", f"{published}^{{tree}}", "-p", published, "-m", "concurrent")
        racing = self.scratch / "racing-bin"
        write_executable(
            racing / "git",
            f"""#!/bin/sh
            if [ "$3" = push ]; then
              {real_git} --git-dir={self.remote} update-ref refs/heads/fern-goldens/update {concurrent}
            fi
            exec {real_git} "$@"
            """,
        )
        bundle, decision = state.artifacts / "bundle", state.artifacts / "decision"
        raced = self.publish(bundle, decision, PATH=f"{racing}{os.pathsep}{self.bin}{os.pathsep}{os.environ['PATH']}")
        self.assertEqual(1, raced.returncode)
        self.assertIn("pushing fern-goldens/update failed", raced.stderr)
        self.assertIn("stale info", raced.stderr)
        self.assertEqual(concurrent, self.git(self.remote, "rev-parse", "refs/heads/fern-goldens/update"))

        finished = self.publish(bundle, decision)
        self.assertEqual(0, finished.returncode, finished.stderr)
        self.assertIn("push fern-goldens/update: pushed", finished.stdout)
        self.assertIn("pull request: updated #1", finished.stdout)
        self.assertEqual(1, len(self.pulls()))

    def test_a_refused_or_lost_pull_request_update_is_red_and_the_next_run_updates_it(self) -> None:
        self.publish_seed()
        first = self.run_workflow()
        self.assertEqual(0, first.ran("publish").returncode, first.ran("publish").stderr)
        self.stand_in({"rules": {"probe": self.refusal_rule}, "generator_config": {"stand_in_revision": 3}})
        state = self.run_workflow(stop_after="decide")
        bundle, decision = state.artifacts / "bundle", state.artifacts / "decision"
        refused = self.publish(bundle, decision, GH_FAIL="pr edit")
        self.assertEqual(1, refused.returncode)
        summary = self.summary().rsplit("## Fern goldens: publication failed", 1)[1]
        self.assertIn("updating pull request #1 failed", summary)
        self.assertIn("- push fern-goldens/update: pushed", summary)
        self.assertIn("- label fern-goldens: present", summary)
        lost = self.publish(bundle, decision, GH_LOSE="pr edit")
        self.assertEqual(1, lost.returncode)
        finished = self.publish(bundle, decision)
        self.assertEqual(0, finished.returncode, finished.stderr)
        self.assertIn("pull request: updated #1", finished.stdout)
        self.assertIn("auto-merge: already enabled", finished.stdout)
        self.assertEqual(1, len(self.pulls()))

    def register_known_failure(self, version: str) -> Registration:
        """A CORPUS.md row, `gamma`, whose golden is a known upstream Fern
        failure registered at `version`, published with the seed; the corpus
        gate compares only the rows with goldens, as crozier-e2e's does."""
        manifest: Registration = json.loads(KNOWN_FAILURE.read_text(encoding="utf-8"))
        manifest.update(
            {
                "generator_version": version,
                "corpus_spec_name": "gamma",
                "corpus_spec_ref": "1",
                "corpus_spec_url": "https://example.test/gamma/openapi.yaml",
            }
        )
        fixtures = self.seed / "tests/fixtures"
        (fixtures / "gamma").mkdir()
        (fixtures / "gamma/known-fern-failure.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        corpus = fixtures / "CORPUS.md"
        corpus.write_text(
            corpus.read_text(encoding="utf-8")
            + "| 2 | `gamma` | test | https://example.test/gamma/openapi.yaml | `1` | MIT | link-ok | gamma |\n",
            encoding="utf-8",
        )
        self.served["example.test/gamma/"] = DOCUMENT.format(title="Gamma Lanterns")
        compare_corpus = (
            "{root}/target/release/crozier compare {root}/tests/fixtures/alpha/crozier.yml "
            "{root}/tests/fixtures/beta/crozier.yml"
        )
        gates = self.seed / "tools/fern-goldens/decision-gates.tsv"
        gates.write_text(
            "\n".join(
                f"corpus\tfamily\texit:0/3\t{compare_corpus}" if line.startswith("corpus\t") else line
                for line in gates.read_text(encoding="utf-8").splitlines()
            )
            + "\n",
            encoding="utf-8",
        )
        self.publish_seed()
        return manifest

    @staticmethod
    def fern_failure(fingerprint: RuffFingerprint) -> str:
        """Fern's log of its own Ruff pass rejecting the SDK, as it prints it."""
        blocks = [
            f"fern/output/{entry['path']}:{entry['line']}:{entry['column']}: {entry['message']}\n"
            f"{entry['line']} | {entry['source']}"
            for entry in fingerprint["diagnostics"]
        ]
        payload = "\n\n".join([*blocks, fingerprint["ruff_summary"]]) + "\n"
        return f"Failed to run command: {fingerprint['failed_command']}\n{payload.encode('utf-8')!r}"

    def failing_gamma(self, exit_code: int, fingerprint: RuffFingerprint) -> None:
        self.stand_in(
            {
                "rules": {
                    "probe": self.refusal_rule,
                    "Gamma Lanterns": {"generate": [exit_code, self.fern_failure(fingerprint)], "raw": True},
                }
            }
        )

    def statuses(self, state: Journey) -> dict[str, str]:
        bundle = json.loads((state.artifacts / "bundle/bundle.json").read_text(encoding="utf-8"))
        return {entry["item"]: entry["status"] for entry in bundle["items"]}

    def published_tree(self) -> list[str]:
        return self.git(self.remote, "ls-tree", "-r", "--name-only", "fern-goldens/update").splitlines()

    def test_an_exact_known_upstream_failure_is_carried_through_to_an_adopting_pull_request(self) -> None:
        """A corpus row whose generation reproduces its registered upstream Fern
        failure exactly, at the candidate version, is no failure: the run
        decides and publishes the rest, and the row keeps no golden."""
        manifest = self.register_known_failure(CANDIDATE.generator)
        self.failing_gamma(manifest["exit_code"], manifest["fingerprint"])
        # The corpus reporter, as `report_fixture_diffs` behaves: a corpus with
        # no golden matches no corpus, and it panics.
        reporter = self.seed / "stand-in-fixtures-report"
        write_executable(
            reporter,
            r"""
            #!/usr/bin/env python3
            import pathlib, sys

            root, corpus = sys.argv[1:]
            if not (pathlib.Path(root) / "tests/fixtures" / corpus / "expected").is_dir():
                print(f"CROZIER_DIFF_CORPUS={corpus!r} matched no corpus (or its spec is unfetched)", file=sys.stderr)
                sys.exit(101)
            print(f"=== {corpus} ===\n  no differences.")
            print("0 comparison generation failure(s) across the reported corpora.")
            print("0 comparison processing failure(s) across the reported corpora.")
            print("\n0 differing file(s) across the reported corpora.")
            """,
        )
        gates = self.seed / "tools/fern-goldens/decision-gates.tsv"
        gates.write_text(
            "\n".join(
                "corpus\titem\tfixtures-report\t{root}/stand-in-fixtures-report {root} {item}"
                if line.startswith("corpus\t")
                else line
                for line in gates.read_text(encoding="utf-8").splitlines()
            )
            + "\n",
            encoding="utf-8",
        )
        self.git(self.seed, "add", "-A")
        self.git(self.seed, "commit", "-qm", "the corpus reporter")
        self.git(self.seed, "push", "-q", str(self.remote), "HEAD:refs/heads/main")
        state = self.run_workflow()
        self.assertEqual([0], [shard.returncode for shard in state.shards], state.shards[0].stderr)
        self.assertEqual("known-upstream-failure", self.statuses(state)["gamma"])
        self.assertIn("corpus `gamma`: known-upstream-failure", self.summary())
        self.assertEqual("match", state.outcome(), self.summary())
        self.assertNotIn(("corpus", "gamma"), state.gated(), "a reproduced known failure has no golden to compare")
        self.assertIn(("corpus", "alpha"), state.gated())
        self.assertEqual([{"family": "corpus", "item": "gamma"}], state.recorded()["known_reproduced"])
        self.assertIn("- corpus `gamma`: known Fern failure reproduced", self.summary())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr)
        (pull,) = self.pulls()
        self.assertEqual({"mergeMethod": "SQUASH"}, pull["autoMergeRequest"])
        self.assertIn("| corpus | 3 |", pull["body"])
        self.assertIn("- corpus `gamma`: known Fern failure reproduced", pull["body"])
        self.assertFalse(any(path.startswith("tests/fixtures/gamma/expected") for path in self.published_tree()))

    def test_a_known_failure_reproduced_at_a_candidate_version_is_carried_to_it_and_adopted(self) -> None:
        """A registration bound to the certified version, which Fern fails
        exactly the same way at the candidate: no difference, and the adopting
        pull request carries the registration restated at the candidate."""
        manifest = self.register_known_failure(OLD.generator)
        self.failing_gamma(manifest["exit_code"], manifest["fingerprint"])
        state = self.run_workflow()
        self.assertEqual([0], [shard.returncode for shard in state.shards], state.shards[0].stderr)
        self.assertEqual("known-upstream-failure", self.statuses(state)["gamma"])
        self.assertEqual("match", state.outcome(), self.summary())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr)
        (pull,) = self.pulls()
        self.assertEqual({"mergeMethod": "SQUASH"}, pull["autoMergeRequest"])
        self.assertNotIn("Known upstream Fern failures that changed", pull["body"])
        carried = json.loads(self.remote_file("fern-goldens/update", "tests/fixtures/gamma/known-fern-failure.json"))
        self.assertEqual({**manifest, "generator_version": CANDIDATE.generator}, carried)
        self.assertRegex(self.remote_file("fern-goldens/update", TIMINGS), r"(?m)^corpus\tgamma\t[0-9.]+$")
        self.assertFalse(any(path.startswith("tests/fixtures/gamma/expected") for path in self.published_tree()))

    def test_a_known_failure_fern_fails_differently_at_a_candidate_is_a_diff_carrying_its_new_registration(
        self,
    ) -> None:
        """A changed exit status and Ruff summary at the candidate is no crash:
        the run publishes a diff whose pull request carries the registration
        rewritten at the candidate with the failure Fern now gives."""
        manifest = self.register_known_failure(OLD.generator)
        changed: RuffFingerprint = {
            **manifest["fingerprint"],
            "ruff_summary": "Found 12 errors (5 fixed, 7 remaining).",
        }
        self.failing_gamma(2, changed)
        state = self.run_workflow()
        self.assertEqual([0], [shard.returncode for shard in state.shards], state.shards[0].stderr)
        self.assertEqual("known-upstream-failure-changed", self.statuses(state)["gamma"])
        self.assertEqual("diff", state.outcome(), self.summary())
        self.assertEqual({}, state.failing(), "crozier's own comparison still matches every reference")
        self.assertIn("known failure changed: corpus `gamma`: Fern fails it differently", self.summary())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr)
        (pull,) = self.pulls()
        self.assertIsNone(pull["autoMergeRequest"])
        self.assertIn("Fern decided 1 registered known failure(s) otherwise", pull["body"])
        section = pull["body"].split("## Known upstream Fern failures that changed", 1)[1].split("## Inventory")[0]
        self.assertIn(f"exit 1 -> 2, fingerprint changed); its registration is rewritten from {OLD.generator}", section)
        self.assertIn("Found 12 errors (5 fixed, 7 remaining).", section)
        rewritten = json.loads(self.remote_file("fern-goldens/update", "tests/fixtures/gamma/known-fern-failure.json"))
        self.assertEqual(
            {**manifest, "generator_version": CANDIDATE.generator, "exit_code": 2, "fingerprint": changed}, rewritten
        )
        self.assertRegex(self.remote_file("fern-goldens/update", TIMINGS), r"(?m)^corpus\tgamma\t[0-9.]+$")

    def test_a_known_failure_fern_generates_at_a_candidate_is_a_diff_whose_golden_replaces_it(self) -> None:
        """Fern now generates the registered row: the pull request is a diff
        carrying the new golden in place of the registration, never both."""
        self.register_known_failure(OLD.generator)
        self.fern_tree("Gamma Lanterns", self.seed / "tests/fixtures/alpha/openapi.yml")
        state = self.run_workflow()
        self.assertEqual([0], [shard.returncode for shard in state.shards], state.shards[0].stderr)
        self.assertEqual("known-upstream-failure-changed", self.statuses(state)["gamma"])
        self.assertEqual("diff", state.outcome(), self.summary())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr)
        (pull,) = self.pulls()
        self.assertIsNone(pull["autoMergeRequest"])
        section = pull["body"].split("## Known upstream Fern failures that changed", 1)[1].split("## Inventory")[0]
        self.assertIn(f"Fern generates it at fernapi/fern-python-sdk:{CANDIDATE.generator}", section)
        self.assertIn("tests/fixtures/gamma/known-fern-failure.json removed", section)
        self.assertIn("tests/fixtures/gamma/expected/.crozier-fern-golden.json", section)
        tree = self.published_tree()
        self.assertNotIn("tests/fixtures/gamma/known-fern-failure.json", tree)
        self.assertIn("tests/fixtures/gamma/expected/.crozier-fern-golden.json", tree)
        golden = json.loads(
            self.remote_file("fern-goldens/update", "tests/fixtures/gamma/expected/.crozier-fern-golden.json")
        )
        self.assertEqual(CANDIDATE.generator, golden["fern_python_sdk_version"])

    def test_a_different_fern_generator_error_at_a_candidate_is_a_diff_carrying_its_new_registration(self) -> None:
        """Fern's generator now rejects the registered row with an error of its
        own, not the Ruff rejection the registration fingerprints: a genuine
        changed failure, so the run publishes a diff whose pull request carries
        the registration rewritten at the candidate with Fern's own errors."""
        manifest = self.register_known_failure(OLD.generator)
        error = "Failed to generate python-sdk: KeyError: 'operationId'"
        self.stand_in({"rules": {"probe": self.refusal_rule, "Gamma Lanterns": {"generate": [1, error]}}})
        state = self.run_workflow()
        self.assertEqual([0], [shard.returncode for shard in state.shards], state.shards[0].stderr)
        self.assertEqual("known-upstream-failure-changed", self.statuses(state)["gamma"])
        self.assertEqual("diff", state.outcome(), self.summary())
        self.assertEqual(0, state.ran("publish").returncode, state.ran("publish").stderr)
        (pull,) = self.pulls()
        self.assertIsNone(pull["autoMergeRequest"])
        section = pull["body"].split("## Known upstream Fern failures that changed", 1)[1].split("## Inventory")[0]
        self.assertIn("exit 1 -> 1, fingerprint changed", section)
        self.assertIn(error, section)
        rewritten = json.loads(self.remote_file("fern-goldens/update", "tests/fixtures/gamma/known-fern-failure.json"))
        self.assertEqual(
            {**manifest, "generator_version": CANDIDATE.generator, "fingerprint": {"fern_errors": [error]}}, rewritten
        )

    def test_an_infrastructure_failure_at_a_candidate_is_red_and_keeps_the_registration(self) -> None:
        """A failure of the machine Fern runs on, not of Fern (here, no Docker
        daemon), rewrites nothing: the item is named as failed while the rest
        are decided and published, the registration is carried unchanged, the
        run concludes red, and a run once Docker is back carries the
        registration at the candidate."""
        manifest = self.register_known_failure(OLD.generator)
        daemon = "Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?"
        self.stand_in({"rules": {"probe": self.refusal_rule, "Gamma Lanterns": {"generate": [1, daemon]}}})
        broken = self.run_workflow()
        self.assertIn("corpus `gamma`: failed", self.summary())
        shard = broken.artifacts / "fern-goldens-shard-0"
        log = (shard / "logs/corpus/gamma.log").read_text(encoding="utf-8")
        self.assertIn("without a failure a known-failure registration can record", log)
        result = json.loads((shard / "result.json").read_text(encoding="utf-8"))
        registration = "tests/fixtures/gamma/known-fern-failure.json"
        self.assertNotIn(registration, result["written"] + result["deleted"])
        self.assert_failed_item_reported(broken, "corpus", "gamma")
        self.assertEqual(self.remote_file("main", registration), self.remote_file("fern-goldens/update", registration))
        self.failing_gamma(manifest["exit_code"], manifest["fingerprint"])
        recovered = self.run_workflow()
        self.assertEqual("match", recovered.outcome(), self.summary())
        carried = json.loads(self.remote_file("fern-goldens/update", "tests/fixtures/gamma/known-fern-failure.json"))
        self.assertEqual(CANDIDATE.generator, carried["generator_version"])

    def test_a_failed_listing_or_a_vanished_pull_request_is_red_and_the_next_run_opens_it(self) -> None:
        self.publish_seed()
        state = self.run_workflow(stop_after="decide")
        bundle, decision = state.artifacts / "bundle", state.artifacts / "decision"
        for failing, message in (
            ("label list", "could not list labels"),
            ("pr list", "could not list pull requests"),
        ):
            with self.subTest(failing):
                failed = self.publish(bundle, decision, GH_FAIL=failing)
                self.assertEqual(1, failed.returncode)
                self.assertIn(message, failed.stderr)
                self.assertEqual([], self.pulls())
        vanished = self.publish(bundle, decision, GH_DROP="pr create")
        self.assertEqual(1, vanished.returncode)
        self.assertIn("the pull request gh reported opened is not listed open", vanished.stderr)
        self.assertEqual([], self.pulls())
        finished = self.publish(bundle, decision)
        self.assertEqual(0, finished.returncode, finished.stderr)
        self.assertIn("pull request: opened #1", finished.stdout)
        self.assertEqual(1, len(self.pulls()))

    def test_a_diff_after_an_adopting_run_turns_auto_merge_off(self) -> None:
        self.publish_seed()
        matched = self.run_workflow()
        self.assertEqual({"mergeMethod": "SQUASH"}, self.pulls()[0]["autoMergeRequest"], matched.ran("publish").stderr)
        self.stand_in(
            {
                "rules": {"probe": self.refusal_rule},
                "tweaks": {"Alpha Lanterns": [["types/lantern.py", "lit:", "lit_state:"]]},
            }
        )
        # The remote turns auto-merge off, but the response is lost: red, and the
        # next run finds it off and leaves it so.
        differing = self.run_workflow(GH_LOSE="pr merge")
        self.assertEqual(1, differing.ran("publish").returncode)
        self.assertIn("turning off auto-merge on #1 failed", self.summary())
        bundle, decision = differing.artifacts / "bundle", differing.artifacts / "decision"
        finished = self.publish(bundle, decision)
        self.assertEqual(0, finished.returncode, finished.stderr)
        self.assertIn("auto-merge: off: a diff waits for a person", finished.stdout)
        (pull,) = self.pulls()
        self.assertIsNone(pull["autoMergeRequest"])
        self.assertIn("**Diff**", pull["body"])


if __name__ == "__main__":
    unittest.main()
