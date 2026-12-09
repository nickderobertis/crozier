"""The driver resolves a root-client placeholder snippet into a real call.

A spec whose operations carry no tag documents them as methods of the root
client (`client.<method>(...)`), and an `application/octet-stream` body leaves
that method's snippet an abbreviated placeholder. The registered fixtures cover
a worked root-client call (Qakka's `client.status()`) and a sub-client
placeholder (Qakka's `queues.send_message_binary`), but not the two together. So
this journey generates one small document with the real `crozier` binary, runs
the real `_driver.py` over its `reference.md`, and serves it from a stdlib HTTP
server that records what arrives. No Prism is needed, because the request itself
is the thing under test.
"""

from __future__ import annotations

import http.server
import json
import sys
import threading
from collections.abc import Iterator
from pathlib import Path
from typing import ClassVar, NamedTuple

import pytest

from conftest import Fixture, _crozier_bin, _drive, _generate_sdk, _require

SPEC = """\
openapi: 3.0.3
info: {title: Root placeholder, version: "1"}
paths:
  /status:
    get:
      operationId: status
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  ok: {type: boolean}
  /upload:
    post:
      operationId: upload
      requestBody:
        required: true
        content:
          application/octet-stream:
            schema: {type: string, format: binary}
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  ok: {type: boolean}
"""


class Received(NamedTuple):
    """One request the server saw."""

    method: str
    path: str
    body: bytes


class _Recorder(http.server.BaseHTTPRequestHandler):
    """Answers every request `{"ok": true}` and keeps what it received."""

    received: ClassVar[list[Received]] = []

    def _answer(self) -> None:
        length = int(self.headers.get("Content-Length") or 0)
        self.received.append(Received(self.command, self.path, self.rfile.read(length)))
        body = json.dumps({"ok": True}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = _answer

    def log_message(self, format: str, *args: object) -> None:
        pass


@pytest.fixture
def server() -> Iterator[tuple[str, list[Received]]]:
    received: list[Received] = []
    handler = type("Handler", (_Recorder,), {"received": received})
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{httpd.server_address[1]}", received
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_a_root_client_placeholder_is_driven_with_synthesized_arguments(tmp_path: Path, server) -> None:
    base_url, received = server
    crozier = _require("the crozier binary (set CROZIER_BIN or build it)", _crozier_bin())
    spec = tmp_path / "openapi.yml"
    spec.write_text(SPEC, encoding="utf-8")
    sdk = tmp_path / "sdk"
    _generate_sdk(crozier, Fixture(name="root-client-placeholder"), spec, sdk)
    reference = (sdk / "reference.md").read_text(encoding="utf-8")
    assert "\nclient.upload(...)\n" in reference, "the upload snippet is no longer a root-client placeholder"

    recording = _drive(sys.executable, sdk / "src", sdk / "reference.md", base_url)

    assert set(recording) == {"status", "upload"}, recording
    upload = recording["upload"]
    assert upload.get("ok"), f"upload did not round-trip: {upload.get('error')}"
    assert upload.get("synthesized"), f"upload did not go through the synthesized-argument path: {upload}"
    assert Received("POST", "/upload", b"live-e2e binary payload") in received, received
