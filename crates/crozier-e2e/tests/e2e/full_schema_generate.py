"""Run crozier as a journey runs it and validate every worked call of each
SDK that run generates.

Usage: full_schema_generate.py RECORDS CHECKOUT CROZIER [CROZIER-ARG]...

A full-schema twin (`full_schema.rs`) puts this in place of the crozier binary.
It runs CROZIER with the arguments unchanged, on the same standard streams,
and exits with its exit code, so the journey observes exactly what it would
without the twin. It then runs `worked_calls_validate.py` over every tree the
run generated and writes one JSON record per tree under RECORDS, which the
twin reads once the journey returns:

* a successful `generate` naming `--spec` and `--output`: that tree;
* a successful `generate` taking either from a config file (`--config`, or the
  one crozier finds in the working directory): the tree at each selected
  generator's `output`;
* a `compare`, whatever it exits with: crozier generates its side into a
  temporary directory it removes, so each generator of each config the
  command checks is generated again, from the same config and as `compare`
  reads it (no `CROZIER_*` setting), into a scratch directory.

    accepted          no worked call sends a request its schema rejects
    rejected          a worked call sends a request its schema rejects; the
                      record lists each rejection, for the twin to hold to
                      the ones it pins
    no-worked-call    the tree documents no call that sends a request
    golden-replay     the document is a registered golden's source (a file
                      under CHECKOUT's `tests/fixtures/`, or a staged copy
                      `CROZIER_FULL_SCHEMA_GOLDEN_REPLAY` names). Any other
                      document of CHECKOUT (a measurement, a probe) is
                      validated like one the journey wrote
    validator-error   the validator stopped on an error of its own
    flat-layout       a bare module tree, which no documented call can import
    unlocated         no `spec` and `output` could be read for the run
    ungenerated       `compare` checked a generator crozier does not generate

Each record also lists, under `results`, every other result the validator
reported (its `--results`: `{"kind", "line"}`, a kind of its `RESULT_KINDS`).

`CROZIER_FULL_SCHEMA_UNSATISFIABLE` holds, one per line, the operations
(`METHOD /path`) whose schema admits no value; each is passed to the validator
for the documents that declare it.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import traceback
import uuid
from pathlib import Path

import yaml

VALIDATOR = Path(__file__).resolve().parents[4] / "tests" / "support" / "worked_calls_validate.py"
STATUS = {0: "accepted", 1: "rejected", 2: "no-worked-call"}


def option(arguments: list[str], name: str) -> str | None:
    """The value `arguments` give the option `name`, as `name VALUE` or `name=VALUE`."""
    for at, argument in enumerate(arguments):
        if argument == name and at + 1 < len(arguments):
            return arguments[at + 1]
        if argument.startswith(f"{name}="):
            return argument[len(name) + 1 :]
    return None


def declared(spec: Path, labels: list[str]) -> list[str]:
    """The `labels` naming an operation `spec` declares."""
    try:
        document = yaml.safe_load(spec.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return []
    paths = document.get("paths") if isinstance(document, dict) else None
    if not isinstance(paths, dict):
        return []
    kept = []
    for label in labels:
        method, _, path = label.partition(" ")
        item = paths.get(path)
        if isinstance(item, dict) and method.lower() in item:
            kept.append(label)
    return kept


CONFIG_NAMES = ("crozier.yml", "crozier.yaml", ".crozier.yml", ".crozier.yaml")
# Global options and the options of `generate` and `compare` that take a value,
# so the words after them are not read as a command, generator or path.
VALUED = frozenset(
    {
        "--config",
        "--spec",
        "--output",
        "--package-name",
        "--project-name",
        "--client-class-name",
        "--audience",
        "--layout",
        "--extra-fields",
        "--enum-type",
        "--default-max-retries",
        "--reference-command",
        "--json",
        "--diff-dir",
    }
)


def words(arguments: list[str]) -> list[str]:
    """The arguments that are neither an option nor an option's value."""
    kept, skip = [], False
    for argument in arguments:
        if skip:
            skip = False
        elif argument in VALUED:
            skip = True
        elif not argument.startswith("-"):
            kept.append(argument)
    return kept


def validate_tree(checkout: Path, spec: Path, output: Path, flat: bool) -> dict[str, object]:
    """The record of the tree `output` generated from `spec`."""
    record: dict[str, object] = {"spec": str(spec), "output": str(output)}
    replayed = os.environ.get("CROZIER_FULL_SCHEMA_GOLDEN_REPLAY")
    if replayed or spec.resolve().is_relative_to((checkout / "tests" / "fixtures").resolve()):
        return record | {"status": "golden-replay"}
    if flat:
        return record | {"status": "flat-layout"}
    labels = os.environ.get("CROZIER_FULL_SCHEMA_UNSATISFIABLE", "").splitlines()
    with tempfile.TemporaryDirectory() as scratch:
        listed = Path(scratch) / "rejections.json"
        reported = Path(scratch) / "results.json"
        command = [sys.executable, str(VALIDATOR), str(output), str(spec), "--rejections", str(listed)]
        command += ["--results", str(reported)]
        for label in declared(spec, labels):
            command += ["--unsatisfiable", label]
        environment = {key: value for key, value in os.environ.items() if key != "PYTHONPATH"}
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        # The validator writes UTF-8 whatever the platform's code page.
        run = subprocess.run(
            command, capture_output=True, encoding="utf-8", errors="replace", env=environment, check=False
        )
        # The validator lists its rejections before it exits; without the
        # list it stopped on an error of its own, whatever its exit code.
        finished = listed.is_file()
        rejections = json.loads(listed.read_text(encoding="utf-8")) if finished else []
        results = json.loads(reported.read_text(encoding="utf-8")) if reported.is_file() else []
    status = STATUS.get(run.returncode, "validator-error") if finished else "validator-error"
    return record | {
        "status": status,
        "stdout": run.stdout,
        "stderr": run.stderr,
        "rejections": rejections,
        "results": results,
    }


def read_config(path: Path) -> dict[str, object] | None:
    try:
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return None
    if document is None:
        return {}
    return document if isinstance(document, dict) else None


def generators(config: dict[str, object]) -> dict[str, dict[str, object]]:
    """Each generator a config declares (the built-in `python` when it
    declares none) with its settings laid over the shared top-level ones."""
    shared = {key: value for key, value in config.items() if key != "generators"}
    declared_ones = config.get("generators")
    if not isinstance(declared_ones, dict) or not declared_ones:
        return {"python": shared}
    return {
        str(name): shared | (settings if isinstance(settings, dict) else {}) for name, settings in declared_ones.items()
    }


def discovered(directory: Path) -> Path | None:
    """The config crozier reads in `directory`: the first of its names present."""
    return next((directory / name for name in CONFIG_NAMES if (directory / name).is_file()), None)


def configured_generate(checkout: Path, arguments: list[str], rest: list[str]) -> list[dict[str, object]]:
    """The trees a successful `generate` wrote where a config file or the
    environment, not the command line alone, names the document or the output."""
    named = option(arguments, "--config") or os.environ.get("CROZIER_CONFIG")
    config_path = Path(named).resolve() if named else discovered(Path.cwd())
    config = read_config(config_path) if config_path and "--no-config" not in arguments else None
    selected = words(rest)[:1]
    records = []
    for name, settings in generators(config or {}).items():
        if selected and name not in selected:
            continue
        # A command-line or environment path is the working directory's; a
        # config's is its own directory's.
        located: dict[str, Path] = {}
        for field in ("spec", "output"):
            direct = option(arguments, f"--{field}") or os.environ.get(f"CROZIER_{field.upper()}")
            if direct:
                located[field] = Path.cwd() / direct
            elif config_path is not None and isinstance(settings.get(field), str):
                located[field] = config_path.parent / str(settings[field])
        record: dict[str, object] = {"generator": name, "config": str(config_path)}
        if len(located) < 2:
            records.append(record | {"status": "unlocated"})
            continue
        layout = option(arguments, "--layout") or os.environ.get("CROZIER_LAYOUT") or settings.get("layout")
        records.append(validate_tree(checkout, located["spec"], located["output"], layout == "flat") | record)
    return records or [{"status": "unlocated"}]


def repository_root() -> Path:
    """Where `compare` searches when given no path: the working directory's
    git top-level, or the working directory outside a repository."""
    try:
        found = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False)
    except OSError:
        return Path.cwd()
    return Path(found.stdout.strip()) if found.returncode == 0 and found.stdout.strip() else Path.cwd()


def compared_configs(paths: list[str]) -> list[Path]:
    """The configs `compare` checks for `paths` (the working directory's tree with none)."""
    found: list[Path] = []
    for path in [Path(path) for path in paths] or [repository_root()]:
        if path.is_file():
            found.append(path.resolve())
        elif path.is_dir():
            for directory, names, _ in os.walk(path):
                names[:] = sorted(name for name in names if name != ".git")
                config = discovered(Path(directory))
                if config is not None:
                    found.append(config.resolve())
    return found


def compared(checkout: Path, crozier: str, rest: list[str], scratch: Path) -> list[dict[str, object]]:
    """Generate again, and validate, each tree `compare` generated and removed."""
    # `compare` reads generation settings from the config alone.
    environment = {key: value for key, value in os.environ.items() if not key.startswith("CROZIER_")}
    records: list[dict[str, object]] = []
    for config_path in compared_configs(words(rest)):
        config = read_config(config_path)
        if config is None:
            continue
        for name, settings in generators(config).items():
            record: dict[str, object] = {"generator": name, "config": str(config_path)}
            spec = settings.get("spec")
            if not isinstance(spec, str):
                records.append(record | {"status": "unlocated"})
                continue
            output = scratch / uuid.uuid4().hex
            run = subprocess.run(
                [crozier, "--config", config_path.name, "generate", name, "--output", str(output)],
                cwd=config_path.parent,
                env=environment,
                capture_output=True,
                text=True,
                check=False,
            )
            if run.returncode != 0:
                records.append(record | {"status": "ungenerated", "stderr": run.stderr})
                continue
            flat = settings.get("layout") == "flat"
            records.append(validate_tree(checkout, config_path.parent / spec, output, flat) | record)
    return records or [{"status": "unlocated"}]


def command_of(arguments: list[str]) -> tuple[str, list[str]]:
    """The command `arguments` run (`generate` when they name none, as crozier
    reads them) and the arguments after it."""
    found = words(arguments)
    if not found:
        return "generate", []
    return found[0], arguments[arguments.index(found[0]) + 1 :]


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    records, checkout, crozier, arguments = Path(argv[0]), Path(argv[1]), argv[2], argv[3:]
    if not records.is_dir():
        print(f"full_schema_generate.py: {records} is no directory to record into", file=sys.stderr)
        return 2
    code = subprocess.run([crozier, *arguments], check=False).returncode
    command, rest = command_of(arguments)
    found: list[dict[str, object]] = []
    # Whatever validation meets, the journey sees crozier's own exit code: a
    # failure here is recorded, for the twin to report, and never raised.
    try:
        if command == "generate" and code == 0:
            spec, output = option(arguments, "--spec"), option(arguments, "--output")
            if spec is not None and output is not None:
                found = [validate_tree(checkout, Path(spec), Path(output), option(arguments, "--layout") == "flat")]
            else:
                found = configured_generate(checkout, arguments, rest)
        elif command == "compare":
            with tempfile.TemporaryDirectory() as scratch:
                found = compared(checkout, crozier, rest, Path(scratch))
    except Exception:
        found = [{"status": "validator-error", "stderr": traceback.format_exc()}]
    for record in found:
        record |= {"arguments": arguments, "command": command}
        (records / f"{uuid.uuid4().hex}.json").write_text(json.dumps(record), encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
