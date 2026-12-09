"""Make every documented call of one generated SDK and report what the mock said.

`sweep.py` runs this in a child interpreter, one generated SDK per process (every
golden's package may carry the same name). It is the sweep's half of the driving
`tests/live_e2e/_driver.py` already does: that module's snippet repointing,
placeholder resolution and argument synthesis are reused as they are. What differs
is what is observed. The live suite validates the returned value's type; this
records each HTTP exchange instead, so the parent can read the mock's request
violations, which the SDK's own error types do not carry.

Two things the live driver's discovery does not do are done here, because a
skipped call is the defect this sweep exists to close: a call on a nested
sub-client (`client.a.b.method(...)`) is driven on the object it names, and a
group whose name is not `\\w+` is still a call.

Arguments: the SDK's `src/`, the JSON file of calls `sweep.py` discovered, the
mock's base URL, and the file to append one JSON observation per call to, flushed
call by call so a driver that dies keeps what it had measured.
"""

from __future__ import annotations

import functools
import importlib.util
import inspect
import json
import sys
from pathlib import Path
from types import ModuleType
from typing import IO, Any
from unittest import mock

import httpx

LIVE_DRIVER = Path(__file__).resolve().parents[2] / "tests" / "live_e2e" / "_driver.py"


def _load_live_driver() -> ModuleType:
    spec = importlib.util.spec_from_file_location("live_e2e_driver", LIVE_DRIVER)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load the live suite's driver at {LIVE_DRIVER}; restore it with git checkout")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_driver = _load_live_driver()

# The exchanges of the call being made. One call may send several requests: a
# retry, or a page after the first.
_exchanges: list[dict[str, object]] = []
_original_send = httpx.Client.send


# `Any`: httpx's own keyword arguments (`stream`, `auth`, `follow_redirects`),
# passed through untouched to the method this wraps.
def _recording_send(self: httpx.Client, request: httpx.Request, **kwargs: Any) -> httpx.Response:
    # llmlint: ignore[async_typed_clients_at_boundaries] This wraps the synchronous client the generated SDK's documented snippets construct; the SDK owns the HTTP boundary and an async client would drive a different method.
    response = _original_send(self, request, **kwargs)
    problem = None
    if "application/problem+json" in response.headers.get("content-type", ""):
        # The SDK reads an error body itself, and a read response stays readable.
        response.read()
        problem = response.text
    _exchanges.append(
        {
            "method": request.method,
            "path": request.url.path,
            "status": response.status_code,
            "sl_violations": response.headers.get("sl-violations"),
            "problem": problem,
        }
    )
    return response


def _describe(error: BaseException) -> str:
    return f"{type(error).__name__}: {error}"


def _make_call(call: dict, preamble: str | None, base_url: str) -> dict[str, object]:
    """One call's observation: its exchanges, and what raised and on whose side."""
    _exchanges.clear()
    path: list[str] = call["path"]
    try:
        if call["worked"]:
            source = _driver._repoint(call["source"], base_url)
            arguments = None
        else:
            if preamble is None:
                raise RuntimeError("placeholder snippet, and the reference has no worked example to take a client from")
            source = _driver._repoint(preamble, base_url)
            arguments = True
    except Exception as error:
        return {"exchanges": [], "raised": _describe(error), "side": "harness"}
    try:
        code = compile(source, f"<call {call['call']}>", "exec")
    except SyntaxError as error:
        # A documented snippet that is not Python is the SDK's documentation failing.
        return {"exchanges": [], "raised": _describe(error), "side": "sdk"}
    namespace: dict[str, object] = {}
    try:
        # The SDK's own documented snippet (or, for a placeholder, its documented
        # client construction), pointed at the local mock: running it is the
        # measurement.
        exec(code, namespace)  # noqa: S102
        result = namespace.get("__result__")
        if arguments is not None:
            owner = functools.reduce(getattr, path[:-1], namespace["client"])
            try:
                # `None` for the group: `owner` already is the object the method is on.
                args, kwargs = _driver._synthesized_arguments(owner, None, path[-1])
            except Exception as error:
                return {"exchanges": [], "raised": _describe(error), "side": "harness"}
            result = getattr(owner, path[-1])(*args, **kwargs)
        if inspect.isgenerator(result):
            # A streaming method sends its request on the first item asked for.
            next(result, None)
    except httpx.TransportError as error:
        # No answer from the mock is the mock's failure, not the SDK's.
        return {"exchanges": list(_exchanges), "raised": _describe(error), "side": "harness"}
    except Exception as error:
        return {"exchanges": list(_exchanges), "raised": _describe(error), "side": "sdk"}
    return {"exchanges": list(_exchanges), "raised": None, "side": None}


def drive(sdk_src: str, calls: list[dict], base_url: str, out: IO[str]) -> None:
    sys.path.insert(0, sdk_src)
    preamble = next(
        (
            "\n".join(call["source"].splitlines()[: call["call_line"]])
            for call in calls
            if call["worked"] and call["call_line"]
        ),
        None,
    )
    # A retry's backoff only delays the same request; the mock answers at once.
    with mock.patch.object(httpx.Client, "send", _recording_send), mock.patch("time.sleep", lambda _seconds: None):
        for call in calls:
            observation = _make_call(call, preamble, base_url)
            out.write(json.dumps({"call": call["call"], **observation}) + "\n")
            out.flush()


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print("usage: _drive.py SDK_SRC CALLS_JSON BASE_URL OBSERVATIONS_JSONL", file=sys.stderr)
        return 2
    sdk_src, calls_path, base_url, out_path = argv
    try:
        calls = json.loads(Path(calls_path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"_drive: cannot read the calls file {calls_path}: {error}; run it through sweep.py", file=sys.stderr)
        return 2
    with open(out_path, "a", encoding="utf-8") as out:
        drive(sdk_src, calls, base_url, out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
