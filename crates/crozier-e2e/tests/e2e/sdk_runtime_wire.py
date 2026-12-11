"""Drive a generated SDK's public client over real HTTP and check the request it sends.

Usage: sdk_runtime_wire.py JOURNEY SDK_SRC

JOURNEY is one of `type-shadowing` (#1080), `multipart-datetime` (#1082),
`object-path` (#1083) or `wildcard-binary` (#1086); SDK_SRC is the `src/`
directory of the SDK crozier generated from the journey's own document
(`sdk_runtime_*.yml` beside this script), packaged as `fern`. Each call goes to
a server this script runs on a free local port, which records the raw request.

Exit status: 0 when the journey holds; 1 with the failing check's message;
2 on a usage error.
"""

from __future__ import annotations

import datetime as dt
import email.parser
import http.server
import importlib
import json
import sys
import threading
from collections.abc import Callable
from pathlib import Path
from typing import Any, NamedTuple

MAX_BODY = 1 << 20
"""The largest request body the server reads; a journey's request is far smaller."""


class Received(NamedTuple):
    """One request the server received: its method, raw target, lower-cased headers and body bytes."""

    method: str
    target: str
    headers: dict[str, str]
    body: bytes


class Server:
    """A real HTTP server on a free local port, answering each request with the
    JSON body configured for its path's first segment (204 where none is
    configured) and recording every request whole."""

    def __init__(self, answers: dict[str, object]) -> None:
        self.received: list[Received] = []
        server = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                self._handle("GET")

            def do_POST(self) -> None:
                self._handle("POST")

            def _handle(self, method: str) -> None:
                declared = self.headers.get("Content-Length") or "0"
                if not (declared.isascii() and declared.isdecimal()) or int(declared) > MAX_BODY:
                    self.send_error(400, f"Content-Length must be 0..{MAX_BODY}, not {declared!r}")
                    return
                body = self.rfile.read(int(declared))
                headers = {key.lower(): value for key, value in self.headers.items()}
                server.received.append(Received(method, self.path, headers, body))
                answer = answers.get("/" + self.path.split("?", 1)[0].split("/")[1])
                if answer is None:
                    self.send_response(204)
                    self.end_headers()
                    return
                payload = json.dumps(answer).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def log_message(self, *_: object) -> None:
                pass

        self._httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self._httpd.server_address[1]}"
        threading.Thread(target=self._httpd.serve_forever, daemon=True).start()

    def close(self) -> None:
        self._httpd.shutdown()
        self._httpd.server_close()


class JourneyFailed(Exception):
    """A check of the journey did not hold."""


def check(condition: bool, message: str) -> None:
    if not condition:
        raise JourneyFailed(message)


def client(server: Server) -> Any:
    """The generated package's sync client, aimed at `server`."""
    return importlib.import_module("fern").FernApi(base_url=server.url)


def only(server: Server) -> Received:
    check(len(server.received) == 1, f"expected one request, got {server.received!r}")
    return server.received.pop()


def type_shadowing(server: Server) -> None:
    """#1080: `Reading` declares fields named `str` and `int`, beside a `str`
    field; the model imports and builds under this Pydantic, and a call sends
    and parses the original wire keys."""
    reading_type = importlib.import_module("fern.types.reading").Reading
    reading = reading_type(label="probe", str_="1+2j", int_=3)
    stored = client(server).readings.record_reading(reading=reading)
    sent = only(server)
    body = json.loads(sent.body)
    check(
        body == {"reading": {"label": "probe", "str": "1+2j", "int": 3}},
        f"the body keeps the wire keys `str` and `int`: {body!r}",
    )
    check(
        (stored.label, stored.str_, stored.int_) == ("probe", "(0+1j)", 7),
        f"the response parses its `str` and `int` keys: {stored!r}",
    )


def multipart_parts(received: Received) -> dict[str, email.message.Message]:
    message = email.parser.BytesParser().parsebytes(
        b"Content-Type: " + received.headers["content-type"].encode() + b"\r\n\r\n" + received.body
    )
    parts = message.get_payload()
    check(isinstance(parts, list), f"a multipart body: {received.body!r}")
    return {str(part.get_param("name", header="content-disposition")): part for part in parts}


def instant(text: str) -> dt.datetime:
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def multipart_datetime(server: Server) -> None:
    """#1082: a date-time part goes as its date-time text, unquoted; a part
    whose encoding declares JSON, and an object part, stay JSON."""
    taken = dt.datetime(2024, 1, 2, 3, 4, 5, tzinfo=dt.UTC)
    edited = dt.datetime(2024, 2, 3, 4, 5, 6, tzinfo=dt.UTC)
    stamped = dt.datetime(2024, 3, 4, 5, 6, 7, tzinfo=dt.UTC)
    details = importlib.import_module("fern.assets").UploadAssetRequestDetails(camera="pinhole")
    client(server).assets.upload_asset(
        asset_data=b"\x89PNG", taken_at=taken, edited_at=edited, stamped_at=stamped, details=details
    )
    parts = multipart_parts(only(server))
    for name, sent in (("takenAt", taken), ("editedAt", edited)):
        text = parts[name].get_payload(decode=True).decode()
        check(not text.startswith('"'), f"{name} is unquoted date-time text: {text!r}")
        check(instant(text) == sent, f"{name} carries {sent.isoformat()}: {text!r}")
    stamped_part = parts["stampedAt"]
    check(stamped_part.get_content_type() == "application/json", f"stampedAt declares JSON: {stamped_part}")
    stamped_text = json.loads(stamped_part.get_payload(decode=True))
    check(instant(stamped_text) == stamped, f"stampedAt is the JSON string of its instant: {stamped_text!r}")
    camera = json.loads(parts["details"].get_payload(decode=True))
    check(camera == {"camera": "pinhole"}, f"the object part is JSON: {camera!r}")


def object_path(server: Server) -> None:
    """#1083: an object path parameter reaches the URL in the `simple` style,
    as `name,value` pairs or, exploded, as `name=value` pairs; an object with
    no property keeps a non-empty segment, so the path stays on its route."""
    probe_param = importlib.import_module("fern.types.probe_param").ProbeParam
    probes = client(server).probes
    for call, value, expected in (
        (probes.probe, probe_param(role="admin", level=5, active=True), "/probes/role,admin,level,5,active,true"),
        (probes.probe, probe_param(role="viewer"), "/probes/role,viewer"),
        (
            probes.probe_exploded,
            probe_param(role="admin", level=5, active=False),
            "/exploded/role=admin,level=5,active=false",
        ),
        (probes.probe_exploded, probe_param(role="viewer"), "/exploded/role=viewer"),
        (probes.probe, {}, "/probes/%7B%7D"),
    ):
        result = call(probe_param=value)
        target = only(server).target
        check(target == expected, f"the segment is {expected!r}, not {target!r}")
        check(result.ok is True, f"the response parses: {result!r}")


def wildcard_binary(server: Server) -> None:
    """#1086: bytes for the `*/*` binary alternative leave as those bytes, under
    that media type, not as a JSON string under the JSON alternative's."""
    payload = b"\x89PNG\r\n\x00raw"
    client(server).widgets.create_widget(request=payload)
    sent = only(server)
    check(sent.body == payload, f"the body is the raw bytes: {sent.body!r}")
    check(sent.headers.get("content-type") == "*/*", f"the media type is `*/*`: {sent.headers!r}")


JOURNEYS: dict[str, tuple[Callable[[Server], None], dict[str, object]]] = {
    "type-shadowing": (type_shadowing, {"/readings": {"label": "probe", "str": "(0+1j)", "int": 7}}),
    "multipart-datetime": (multipart_datetime, {"/assets": {"id": "a1"}}),
    "object-path": (
        object_path,
        {"/probes": {"ok": True}, "/exploded": {"ok": True}},
    ),
    "wildcard-binary": (wildcard_binary, {}),
}


def main(argv: list[str]) -> int:
    if len(argv) != 3 or argv[1] not in JOURNEYS:
        print(f"usage: {Path(argv[0]).name} {{{'|'.join(JOURNEYS)}}} SDK_SRC", file=sys.stderr)
        return 2
    journey, answers = JOURNEYS[argv[1]]
    sys.path.insert(0, argv[2])
    server = Server(answers)
    try:
        journey(server)
    except JourneyFailed as failure:
        print(f"{argv[1]}: {failure}", file=sys.stderr)
        return 1
    finally:
        server.close()
    print(f"{argv[1]}: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
