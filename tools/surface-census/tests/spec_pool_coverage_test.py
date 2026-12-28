"""The spec-pool coverage report, driven as its command over seeded readings of a small population."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "tools/surface-census/spec-pool-coverage.py"
DOCUMENT = {
    "openapi": "3.0.3",
    "info": {"title": "Pool", "version": "1"},
    "paths": {"/things": {"get": {"responses": {"200": {"description": "ok"}}}}},
}
SETTLEMENT = ("sha256", "document", "keys", "outcome", "detail")


@pytest.fixture
def pool(tmp_path: Path) -> dict[str, str]:
    """Four stored specs, settled as `population.tsv` says, and readings of every golden and spec."""
    module_spec = importlib.util.spec_from_file_location("spec_pool_coverage", SCRIPT)
    assert module_spec is not None and module_spec.loader is not None
    coverage = importlib.util.module_from_spec(module_spec)
    sys.modules[module_spec.name] = coverage
    module_spec.loader.exec_module(coverage)
    (tmp_path / "store").mkdir()
    (tmp_path / "readings").mkdir()
    keys = {}
    for name in ("wide", "narrow", "refused", "settled"):
        text = json.dumps(DOCUMENT | {"info": {"title": name, "version": "1"}})
        keys[name] = hashlib.sha256(text.encode()).hexdigest()
        (tmp_path / "store" / keys[name]).write_text(text, encoding="utf-8")
    with (tmp_path / "population.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(SETTLEMENT)
        for name, key in keys.items():
            writer.writerow(
                (key, f"{name}/openapi.json", "k", "byte-matched" if name == "settled" else "unsettled", "")
            )
    golden = [d.key for d in coverage.documents(tmp_path / "population.tsv", tmp_path / "store") if d.kind == "golden"]
    # The goldens declare everything an ordinary document does, so only the seeded extras are new.
    ordinary = coverage.read_census(
        coverage.Document("pool", keys["narrow"], tmp_path / "store" / keys["narrow"], "narrow")
    )
    ok = {"status": ["ok", "ok"]}
    refusal = "exit 1: crozier: invalid OpenAPI document /tmp/x/openapi.json: missing-info-object: info"
    census = [
        {"kind": "golden", "key": key, "bytes": 1, "sel": ["schema.enum", *ordinary["sel"]], "same": ordinary["same"]}
        for key in golden
    ]
    census += [
        {"kind": "pool", "key": keys["wide"], "bytes": 9, "same": ["schema.enum\tschema.title"]}
        | {"sel": ["schema.enum", "schema.title", "schema.x-vendor", "schema.format=custom"]},
        {"kind": "pool", "key": keys["refused"], "bytes": 5, "sel": ["schema.not"], "same": []},
    ]
    paths = [{"kind": "golden", "key": key, "hit": ["ir:1:1:2:2"]} | ok for key in golden]
    paths += [
        {"kind": "pool", "key": keys["wide"], "hit": ["ir:1:1:2:2", "ir:5:1:6:2"]} | ok,
        {"kind": "pool", "key": keys["narrow"], "hit": ["ir:5:1:6:2"]} | ok,
        {"kind": "pool", "key": keys["refused"], "status": [refusal, refusal]},
    ]
    for name, rows in (("census", census), ("paths", paths)):
        text = "".join(json.dumps(row) + "\n" for row in rows)
        (tmp_path / "readings" / f"{name}.jsonl").write_text(text, encoding="utf-8")
    (tmp_path / "readings/readings.json").write_text(json.dumps(coverage.source_identity()), encoding="utf-8")
    return keys


def run(root: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    command = [sys.executable, str(SCRIPT), "--readings", str(root / "readings"), "--store", str(root / "store")]
    command += ["--population", str(root / "population.tsv"), "--workers", "1"]
    command += extra or ("--output", str(root / "out"))
    return subprocess.run(command, capture_output=True, text=True, check=False)


def test_reports_new_items_chosen_specs_and_refusals(tmp_path: Path, pool: dict[str, str]) -> None:
    # `narrow` has no census reading, so this run also takes one through the real census.
    done = run(tmp_path)
    assert done.returncode == 0, done.stderr
    assert "reading the census of 1 documents" in done.stderr
    lines = done.stdout.splitlines()
    assert lines[0].startswith("3 stored specs beside ") and "crozier generates 2, refuses 1; 0 without" in lines[0]
    assert "1\tschema.title" in lines, "a selector no golden declares is new"
    assert not any("x-vendor" in line or "custom" in line for line in lines), "vendor values are not features"
    assert "2\tir:5:1:6:2" in lines, "a region no golden runs is new"
    assert "1\tschema.enum + schema.title" in lines
    assert "1\t1\t0\tmissing-info-object" in lines, "the refused spec's `schema.not` is what generating it would add"
    with (tmp_path / "out/chosen.tsv").open(encoding="utf-8") as handle:
        chosen = [(row["part"], row["sha256"]) for row in csv.DictReader(handle, delimiter="\t")]
    assert chosen == [("B", pool["wide"])], "the one spec holding every new item is chosen, and no refused one"


def test_refuses_readings_of_another_source(tmp_path: Path, pool: dict[str, str]) -> None:
    (tmp_path / "readings/readings.json").write_text('{"census": "0", "src": "0"}', encoding="utf-8")
    done = run(tmp_path)
    assert done.returncode == 1
    assert "holds readings of another census or src/" in done.stderr and not done.stdout


def test_names_a_spec_whose_bytes_are_missing(tmp_path: Path, pool: dict[str, str]) -> None:
    (tmp_path / "store" / pool["wide"]).unlink()
    done = run(tmp_path)
    assert done.returncode == 1
    assert pool["wide"] in done.stderr and "population_screen.py acquire" in done.stderr


def test_chooses_again_from_what_fern_accepted(tmp_path: Path, pool: dict[str, str]) -> None:
    pair, screened = "schema.enum + schema.title", tmp_path / "screened.tsv"
    only_open = ("--screened", str(screened), "--only-open")

    def outcomes(**outcome: str) -> None:
        rows = "".join(f"{pool[name]}\t{value.replace('_', '-')}\n" for name, value in outcome.items())
        screened.write_text("sha256\toutcome\n" + rows, encoding="utf-8")

    # `narrow` holds the region `wide` was chosen for beside the feature and the pair only `wide` has.
    outcomes(narrow="accepted")
    done = run(tmp_path, "--screened", str(screened), "--output", str(tmp_path / "out"))
    assert done.returncode == 0, done.stderr
    with (tmp_path / "out/chosen.tsv").open(encoding="utf-8") as handle:
        chosen = [
            (row["part"], row["sha256"], row["new_items_added"]) for row in csv.DictReader(handle, delimiter="\t")
        ]
    assert chosen == [("B", pool["wide"], "1")], "only the feature is left for part B, and `narrow` is not run again"
    assert f"1\t1\t{pair}" in done.stdout.splitlines(), "the pair is open while no accepted spec has it"
    assert (tmp_path / "out/open-pairs.tsv").read_text(encoding="utf-8") == f"specs\tnot_run\tpair\n1\t1\t{pair}\n"

    outcomes(wide="refused")
    done = run(tmp_path, *only_open)
    assert done.returncode == 0, done.stderr
    assert done.stdout.splitlines()[2:] == [f"1\t0\t{pair}"], "a refused spec leaves its pair open, with none to run"

    done = run(tmp_path, "--screened", str(screened), "--output", str(tmp_path / "again"))
    assert done.returncode == 0, done.stderr
    with (tmp_path / "again/chosen.tsv").open(encoding="utf-8") as handle:
        chosen_again = [(row["part"], row["sha256"]) for row in csv.DictReader(handle, delimiter="\t")]
    assert chosen_again == [("B", pool["narrow"])], "`narrow` stands in for the refused spec, which is not run again"

    outcomes(wide="accepted")
    done = run(tmp_path, *only_open)
    assert done.stdout.startswith("new pairs without an accepted spec: 0,"), done.stdout


def test_refuses_an_unknown_fern_outcome(tmp_path: Path, pool: dict[str, str]) -> None:
    (tmp_path / "screened.tsv").write_text(f"sha256\toutcome\n{pool['wide']}\tmaybe\n", encoding="utf-8")
    done = run(tmp_path, "--screened", str(tmp_path / "screened.tsv"))
    assert done.returncode == 1
    assert "accepted, refused, no-verdict" in done.stderr and not done.stdout


def test_the_open_list_alone_needs_what_fern_did(tmp_path: Path, pool: dict[str, str]) -> None:
    done = run(tmp_path, "--only-open")
    assert done.returncode == 2 and "--only-open needs --screened" in done.stderr
    done = run(tmp_path, "--screened", str(tmp_path / "absent.tsv"), "--only-open")
    assert done.returncode == 1 and "cannot read the screened specs" in done.stderr and not done.stdout
