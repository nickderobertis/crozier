"""Assert the requests a generated SDK sends for `wire_serialization.yml` carry each value as its schema and
declared serialization require, and that a response it receives parses.

Usage: wire_serialization_runtime.py SDK_SRC

SDK_SRC is the `src/` directory of the SDK crozier generated from `wire_serialization.yml`. Each operation is
called once through the generated sync client over real HTTP, against a server this script runs on a free local
port, and the request it receives is checked byte for byte where the serialization fixes them:

- a boolean header, on the client and on one operation, is `true`, not Python's `True`;
- an object query parameter in the `form` style puts its properties onto the URL, exploded or joined, while a
  `deepObject` one keeps its bracketed keys;
- a list path parameter is its items joined by commas (the `simple` style);
- a model with a field named `root` is sent as the whole object;
- a urlencoded field whose `encoding` declares `application/json` is JSON text, and an object field without one
  is flattened into its properties (`form`, exploded), a nested object or list among them as JSON text;
- a `multipart/related` body is sent under that media type and its boundary, with each part intact, while a
  `multipart/form-data` body stays `multipart/form-data`;
- a required `type: null` JSON body is the JSON text `null`;
- a JSON response of an XML-serialized model, whose generated `__init__` takes Python field names, parses to the
  model with its aliased field (`crateIds`) set.

Exit status: 0 when every check holds, printing one line; 1 naming each failing check; 2 on a usage error.
"""

from __future__ import annotations

import email.parser
import email.policy
import http.server
import json
import sys
import threading
import urllib.parse
from pathlib import Path
from typing import NamedTuple


class Received(NamedTuple):
    """One request the server received."""

    method: str
    path: str
    query: list[tuple[str, str]]
    headers: dict[str, str]
    body: bytes


#: The JSON body the server answers `GET /cargo/{cargoId}` with; every other request is answered `204`.
CARGO = b'{"name": "tide", "hold": {"deck": 3}, "crateIds": ["c1", "c2"]}'


class Server:
    """A real HTTP server on a free local port answering every request `204` (but [`CARGO`] for a cargo),
    recording each one."""

    def __init__(self) -> None:
        self.received: list[Received] = []
        server = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def _record(self) -> None:
                length = int(self.headers.get("content-length") or 0)
                target = urllib.parse.urlsplit(self.path)
                server.received.append(
                    Received(
                        method=self.command,
                        path=target.path,
                        query=urllib.parse.parse_qsl(target.query, keep_blank_values=True),
                        headers={key.lower(): value for key, value in self.headers.items()},
                        body=self.rfile.read(length),
                    )
                )
                if self.command == "GET" and target.path.startswith("/cargo/"):
                    self.send_response(200)
                    self.send_header("content-type", "application/json")
                    self.send_header("content-length", str(len(CARGO)))
                    self.end_headers()
                    self.wfile.write(CARGO)
                    return
                self.send_response(204)
                self.end_headers()

            do_GET = do_POST = do_PUT = _record

            def log_message(self, format: str, *args: object) -> None:
                return

        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        self.base_url = f"http://127.0.0.1:{self.httpd.server_address[1]}"

    def close(self) -> None:
        self.httpd.shutdown()
        self.httpd.server_close()

    def last(self) -> Received:
        return self.received[-1]


def form_fields(body: bytes) -> dict[str, list[str]]:
    """A urlencoded body's fields, each with every value it was sent with."""
    return urllib.parse.parse_qs(body.decode(), keep_blank_values=True)


def multipart_parts(content_type: str, body: bytes) -> dict[str, tuple[str, bytes]]:
    """A multipart body's parts by their form name, each with its content type and payload."""
    message = email.parser.BytesParser(policy=email.policy.HTTP).parsebytes(
        f"Content-Type: {content_type}\r\n\r\n".encode() + body
    )
    parts: dict[str, tuple[str, bytes]] = {}
    for part in message.iter_parts():
        parts[str(part.get_param("name", header="content-disposition"))] = (
            part.get_content_type(),
            part.get_payload(decode=True),
        )
    return parts


def journey(sdk_src: Path) -> list[str]:
    """Every failing check of one pass over the SDK's operations."""
    sys.path.insert(0, str(sdk_src))
    from fern import Cargo, Crew, CrewQuarters, FernApi, Manifest, Position, SetFlagsRequestSettings, Window

    failures: list[str] = []

    def check(name: str, holds: bool, detail: object) -> None:
        if not holds:
            failures.append(f"{name}: {detail!r}")

    server = Server()
    try:
        client = FernApi(base_url=server.base_url, harbour_request=True, max_retries=0)

        client.find_berths(
            near=Position(latitude=1.5, longitude=2.5),
            window=Window(name="ada", age=36.5, active=True),
            dry_run=False,
            range=Window(name="bo", age=7.5, active=False),
            within=Position(latitude=3.5, longitude=4.5),
        )
        sent = server.last()
        check("client boolean header", sent.headers.get("x-harbour-request") == "true", sent.headers)
        check("operation boolean header", sent.headers.get("x-dry-run") == "false", sent.headers)
        check(
            "form-style object query parameters",
            sorted(sent.query)
            == sorted(
                [
                    ("latitude", "1.5"),
                    ("longitude", "2.5"),
                    ("name", "ada"),
                    ("age", "36.5"),
                    ("active", "true"),
                    ("range", "name,bo,age,7.5,active,false"),
                    ("within[latitude]", "3.5"),
                    ("within[longitude]", "4.5"),
                ]
            ),
            sent.query,
        )

        client.get_berths([4, 8, 15])
        sent = server.last()
        check("list path parameter", sent.path == "/berths/4,8,15", sent.path)

        client.register_fleet(manifests=[Manifest(root="east", tonnage=9)])
        sent = server.last()
        check(
            "model with a root field",
            json.loads(sent.body) == {"manifests": [{"root": "east", "tonnage": 9}]},
            sent.body,
        )

        client.set_flags(messages=[4, 8, 15], op="add", settings=SetFlagsRequestSettings(mute=True))
        sent = server.last()
        fields = form_fields(sent.body)
        check(
            "JSON-encoded form fields",
            {name: values for name, values in fields.items() if name != "op"}.keys() == {"messages", "settings"}
            and json.loads(fields["messages"][0]) == [4, 8, 15]
            and json.loads(fields["settings"][0]) == {"mute": True}
            and fields["op"] == ["add"],
            fields,
        )

        client.start_campaign(
            name="spring",
            crew=Crew(captain="ada", roster=["bo", "cy"], quarters=CrewQuarters(deck=3)),
        )
        sent = server.last()
        fields = form_fields(sent.body)
        check(
            "object form field",
            fields.keys() == {"name", "captain", "roster", "quarters"}
            and fields["name"] == ["spring"]
            and fields["captain"] == ["ada"]
            and json.loads(fields["roster"][0]) == ["bo", "cy"]
            and json.loads(fields["quarters"][0]) == {"deck": 3},
            fields,
        )

        client.create_context(json_data=Position(latitude=1.5, longitude=2.5), binary_data=b"\x01\x02")
        sent = server.last()
        content_type = sent.headers.get("content-type", "")
        parts = multipart_parts(content_type, sent.body) if content_type.startswith("multipart/") else {}
        check(
            "multipart/related body",
            content_type.startswith("multipart/related; boundary=")
            and parts.get("binaryData") == ("application/octet-stream", b"\x01\x02")
            and parts.get("jsonData", ("", b""))[0] == "application/json"
            and json.loads(parts["jsonData"][1]) == {"latitude": 1.5, "longitude": 2.5},
            (content_type, parts),
        )

        client.upload_log(log=b"\x03\x04", note="tide")
        sent = server.last()
        content_type = sent.headers.get("content-type", "")
        parts = multipart_parts(content_type, sent.body) if content_type.startswith("multipart/") else {}
        check(
            "multipart/form-data body",
            content_type.startswith("multipart/form-data; boundary=")
            and parts.get("log", ("", b""))[1] == b"\x03\x04"
            and parts.get("note", ("", b""))[1] == b"tide",
            (content_type, parts),
        )

        client.cancel_signal()
        sent = server.last()
        check(
            "required null JSON body",
            sent.body == b"null" and sent.headers.get("content-type") == "application/json",
            (sent.headers.get("content-type"), sent.body),
        )

        try:
            cargo: object = client.get_cargo(7)
        except Exception as error:
            cargo = (error, error.__cause__ or error.__context__)
        check(
            "XML model JSON response",
            isinstance(cargo, Cargo)
            and server.last().path == "/cargo/7"
            and cargo.name == "tide"
            and cargo.crate_ids == ["c1", "c2"]
            and cargo.hold is not None
            and cargo.hold.deck == 3,
            cargo,
        )
    finally:
        server.close()
    return failures


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    sdk_src = Path(argv[1])
    if not (sdk_src / "fern" / "__init__.py").is_file():
        print(f"{sdk_src}: no generated `fern` package here; pass the SDK's src directory", file=sys.stderr)
        return 2
    failures = journey(sdk_src)
    for failure in failures:
        print(f"wire-serialization: {failure}", file=sys.stderr)
    if failures:
        return 1
    print("wire-serialization: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
