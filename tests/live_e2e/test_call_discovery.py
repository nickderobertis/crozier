"""The driver finds every documented call by its whole client call path.

A reference snippet names its endpoint by the call it makes on the client: a
call through nested sub-clients (`client.harbour.berths.list()`) is that whole
path, and a method whose name is a non-ASCII identifier Python accepts
(`col·lecció`, whose middle dot no `\\w` matches) is that name. A snippet no
callable can be read from (the certified pair writes `client.⚠️_not_supported_yet.
login()` for an emoji tag, which is no Python) is reported under its place in the
reference with the reason, never skipped.

crozier writes no non-ASCII identifier and no emoji group into a small document's
SDK, so the journey generates one with the real binary and then gives one method
a Catalan name (its sync client and its reference snippet alike) and one snippet
the emoji group, as a real reference carries them. The real `_driver.py` drives
the result against a stdlib HTTP server that records what arrives, so each
discovered call is shown reaching its own endpoint.
"""

from __future__ import annotations

import http.server
import json
import sys
import threading
from collections.abc import Iterator
from pathlib import Path
from typing import ClassVar

import pytest
from _driver import usage_snippets

from conftest import Fixture, _crozier_bin, _drive, _generate_sdk, _require

SPEC = """\
openapi: 3.0.3
info: {title: Harbour, version: "1"}
paths:
  /berths:
    get:
      operationId: listBerths
      x-fern-sdk-group-name: [harbour, berths]
      x-fern-sdk-method-name: list
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {ok: {type: boolean}}}
  /collections:
    get:
      operationId: listCollections
      x-fern-sdk-group-name: [registres]
      x-fern-sdk-method-name: collection
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {ok: {type: boolean}}}
  /login:
    post:
      operationId: login
      tags: [auth]
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {ok: {type: boolean}}}
"""

CATALAN = "col·lecció"


class _Recorder(http.server.BaseHTTPRequestHandler):
    """Answers every request `{"ok": true}` and keeps its method and path."""

    received: ClassVar[list[tuple[str, str]]] = []

    def _answer(self) -> None:
        self.received.append((self.command, self.path))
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
def server() -> Iterator[tuple[str, list[tuple[str, str]]]]:
    received: list[tuple[str, str]] = []
    handler = type("Handler", (_Recorder,), {"received": received})
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{httpd.server_address[1]}", received
    finally:
        httpd.shutdown()
        httpd.server_close()


def _rename(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{old!r} is not in {path}"
    path.write_text(text.replace(old, new), encoding="utf-8")


def test_nested_and_non_ascii_calls_reach_their_endpoints_and_an_unreadable_snippet_is_reported(
    tmp_path: Path, server
) -> None:
    base_url, received = server
    crozier = _require("the crozier binary (set CROZIER_BIN or build it)", _crozier_bin())
    spec = tmp_path / "openapi.yml"
    spec.write_text(SPEC, encoding="utf-8")
    sdk = tmp_path / "sdk"
    _generate_sdk(crozier, Fixture(name="call-discovery"), spec, sdk)
    reference = sdk / "reference.md"
    _rename(sdk / "src" / "fern" / "registres" / "client.py", "def collection(", f"def {CATALAN}(")
    _rename(reference, "client.registres.collection(", f"client.registres.{CATALAN}(")
    _rename(reference, "client.auth.login(", "client.⚠️_not_supported_yet.login(")
    with reference.open("a", encoding="utf-8") as stream:
        stream.write("\n```python\nprint('a fenced block that calls no client')\n```\n")

    snippets = list(usage_snippets(reference.read_text(encoding="utf-8")))
    assert [snippet.path for snippet in snippets] == [
        ("registres", CATALAN),
        None,
        ("harbour", "berths", "list"),
        None,
    ], snippets
    unreadable, clientless = snippets[1].key, snippets[3].key

    recording = _drive(sys.executable, sdk / "src", reference, base_url)

    assert set(recording) == {f"registres.{CATALAN}", unreadable, "harbour.berths.list", clientless}, recording
    for key in ("harbour.berths.list", f"registres.{CATALAN}"):
        assert recording[key].get("ok"), f"{key} did not round-trip: {recording[key]}"
    assert received == [("GET", "/collections"), ("GET", "/berths")], received
    assert recording[unreadable]["undiscovered"] and not recording[unreadable]["ok"]
    assert "the snippet is not Python" in recording[unreadable]["error"], recording[unreadable]
    assert recording[clientless]["undiscovered"] and not recording[clientless]["ok"]
    assert "calls no method on `client`" in recording[clientless]["error"], recording[clientless]
