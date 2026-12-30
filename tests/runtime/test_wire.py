"""Differential runtime ("wire") tests for a crozier-generated Python SDK.

Byte-matching Fern proves the generated *source* is right and `compileall` proves
it compiles; neither proves the compiled client issues the right HTTP request or
parses the response. Rather than hand-author the expected behavior, this derives
it from Fern: `_recorder.record` drives an SDK through an injected
`httpx.MockTransport` and records what each journey does, and this suite runs it
against **both** the committed Fern fixture SDK and the crozier-generated SDK and
asserts — per journey — that the recordings are identical. The only allowed
difference is the deliberate SDK-identity branding (`X-Crozier-*` vs `X-Fern-*`),
which `_recorder` folds to a common prefix on both sides — the runtime analog of
the byte-diff's `sdk-identity-header-prefix` departure.

The two SDKs are both named `fern` and cannot coexist in one process, so each
recording is produced in its own subprocess (`_recorder` as `__main__`). The Rust
e2e harness (`crates/crozier-e2e/tests/e2e.rs::sdk_env_crozier_matches_fern_runtime_behavior`) generates the
crozier SDK, prepares the venv, and runs this suite with `CROZIER_SDK_SRC` /
`FERN_SDK_SRC` pointing at the two SDKs' `src/` directories.

The request-body journeys at the end call a second pair of SDKs, generated from
`docs/fern-measurements/bodies-responses/request-bodies-sent/`
(`FERN_BODIES_SDK_SRC` / `CROZIER_BODIES_SDK_SRC`), against a real loopback server
and read what arrives: crozier once generated both methods with no body argument,
so the call succeeded and the server received nothing.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

_HERE = Path(__file__).parent
sys.path.insert(0, str(_HERE))

import _recorder  # noqa: E402  (local helper; on sys.path above)

RECORDER = str(_HERE / "_recorder.py")


def _record(src_env, journeys=""):
    """Record a generated SDK's behavior in a subprocess. `src_env` names the
    environment variable holding its `src/` path (set by the Rust harness), and
    `journeys` the recorder's journey set (its default one when empty)."""
    src = os.environ.get(src_env)
    if not src:
        pytest.skip(f"{src_env} is not set")
    proc = subprocess.run(
        [sys.executable, RECORDER],
        env={**os.environ, "WIRE_SDK_SRC": src, "WIRE_JOURNEYS": journeys},
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, f"recorder failed for {src}:\n{proc.stdout}{proc.stderr}"
    return json.loads(proc.stdout)


@pytest.fixture(scope="session")
def fern_recording():
    return _record("FERN_SDK_SRC")


@pytest.fixture(scope="session")
def crozier_recording():
    return _record("CROZIER_SDK_SRC")


def test_both_sdks_record_every_journey(fern_recording, crozier_recording):
    """Guard against a trivially-empty match: both recordings must cover exactly
    the declared journeys."""
    assert set(fern_recording) == set(_recorder.JOURNEY_NAMES)
    assert set(crozier_recording) == set(_recorder.JOURNEY_NAMES)


@pytest.mark.parametrize("journey", _recorder.JOURNEY_NAMES)
def test_crozier_matches_fern(journey, fern_recording, crozier_recording):
    """crozier's client behaves identically to Fern's for this journey (request
    construction and response/error handling), beyond the normalized SDK-identity
    headers."""
    assert crozier_recording[journey] == fern_recording[journey]


@pytest.fixture(scope="session")
def fern_bodies():
    return _record("FERN_BODIES_SDK_SRC", "request-bodies-sent")


@pytest.fixture(scope="session")
def crozier_bodies():
    return _record("CROZIER_BODIES_SDK_SRC", "request-bodies-sent")


@pytest.mark.parametrize("journey", _recorder.REQUEST_BODY_JOURNEY_NAMES)
def test_the_server_receives_what_ferns_client_sends(journey, fern_bodies, crozier_bodies):
    assert crozier_bodies[journey] == fern_bodies[journey]


def test_an_open_form_map_arrives_whole(crozier_bodies):
    """`urlencoded-map-body-dropped`: the sync and the async client each send the
    caller's map as a form, a list as one pair per item."""
    form = {
        "method": "POST",
        "path": "/open-form",
        "content_type": "application/x-www-form-urlencoded",
        "body": "username=ada&wicks=2&colours=amber&colours=red+%26+gold",
    }
    assert crozier_bodies["open_form_body"] == {"arrived": [form, form], "receipt": "r-1"}


def test_a_gzip_body_arrives_byte_for_byte(crozier_bodies):
    """`gzip-request-body-dropped`: the caller's bytes, under their own media type."""
    archive = {
        "method": "PUT",
        "path": "/archives/gzip",
        "content_type": "application/gzip",
        "body": _recorder.GZIP_STATE.decode("latin-1"),
    }
    assert crozier_bodies["gzip_body"] == {"arrived": [archive, archive], "receipt": "r-2"}


def test_a_refused_form_is_sent_and_raises(crozier_bodies):
    refused = crozier_bodies["refused_open_form_body"]
    assert [request["body"] for request in refused["arrived"]] == [
        "username=ada&wicks=2&colours=amber&colours=red+%26+gold"
    ]
    assert refused["error"] == {"status": 422, "body": {"reason": "no such shelf"}}
