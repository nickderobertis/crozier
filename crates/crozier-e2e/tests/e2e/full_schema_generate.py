"""Run crozier as a journey runs it and, where it generated an SDK from a
document the journey wrote, validate every worked call that SDK documents.

Usage: full_schema_generate.py RECORDS CHECKOUT CROZIER [CROZIER-ARG]...

A full-schema twin (`full_schema.rs`) puts this in place of the crozier binary.
It runs CROZIER with the arguments unchanged, on the same standard streams,
and exits with its exit code, so the journey observes exactly what it would
without the twin. After a successful `generate` naming `--spec` and `--output`
it runs `worked_calls_validate.py` over the tree and writes one JSON record
under RECORDS, which the twin reads once the journey returns:

    accepted          every worked call's request validates
    rejected          a worked call sends a request its schema rejects; the
                      record lists each rejection, for the twin to hold to
                      the ones it pins
    no-worked-call    the tree documents no call that sends a request
    golden-replay     the document is a committed golden's source (a file of
                      CHECKOUT, or a staged copy `CROZIER_FULL_SCHEMA_GOLDEN_REPLAY`
                      names): its worked calls are the registered goldens'
                      request validation's to measure, not a journey's
    validator-error   the validator stopped on an error of its own
    flat-layout       a bare module tree, which no documented call can import
    unlocated         the arguments name no `--spec` and `--output`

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
import uuid
from pathlib import Path

import yaml

VALIDATOR = Path(__file__).with_name("worked_calls_validate.py")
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


def validate(checkout: Path, arguments: list[str]) -> dict[str, object]:
    spec, output = option(arguments, "--spec"), option(arguments, "--output")
    if spec is None or output is None:
        return {"status": "unlocated"}
    record: dict[str, object] = {"spec": spec, "output": output}
    replayed = os.environ.get("CROZIER_FULL_SCHEMA_GOLDEN_REPLAY")
    if replayed or Path(spec).resolve().is_relative_to(checkout.resolve()):
        return record | {"status": "golden-replay"}
    if option(arguments, "--layout") == "flat":
        return record | {"status": "flat-layout"}
    labels = os.environ.get("CROZIER_FULL_SCHEMA_UNSATISFIABLE", "").splitlines()
    with tempfile.TemporaryDirectory() as scratch:
        listed = Path(scratch) / "rejections.json"
        command = [sys.executable, str(VALIDATOR), output, spec, "--rejections", str(listed)]
        for label in declared(Path(spec), labels):
            command += ["--unsatisfiable", label]
        environment = {key: value for key, value in os.environ.items() if key != "PYTHONPATH"}
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        run = subprocess.run(command, capture_output=True, text=True, env=environment, check=False)
        # The validator lists its rejections before it exits; without the
        # list it stopped on an error of its own, whatever its exit code.
        finished = listed.is_file()
        rejections = json.loads(listed.read_text(encoding="utf-8")) if finished else []
    status = STATUS.get(run.returncode, "validator-error") if finished else "validator-error"
    return record | {"status": status, "stdout": run.stdout, "stderr": run.stderr, "rejections": rejections}


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    records, checkout, crozier, arguments = Path(argv[0]), Path(argv[1]), argv[2], argv[3:]
    if not records.is_dir():
        print(f"full_schema_generate.py: {records} is no directory to record into", file=sys.stderr)
        return 2
    code = subprocess.run([crozier, *arguments], check=False).returncode
    if code == 0 and arguments[:1] == ["generate"]:
        record = validate(checkout, arguments) | {"arguments": arguments}
        (records / f"{uuid.uuid4().hex}.json").write_text(json.dumps(record), encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
