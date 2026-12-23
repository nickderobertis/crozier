"""Make every documented call of one generated SDK and report what the mock said.

`sweep.py` runs this in a child interpreter, one generated SDK per process (every
golden's package may carry the same name). It is the sweep's half of the driving
`tests/live_e2e/_driver.py` already does: that module's snippet repointing,
placeholder resolution and argument synthesis are reused as they are. What differs
is what is observed. The live suite validates the returned value's type; this
records each HTTP exchange instead, so the parent can read the mock's request
violations, which the SDK's own error types do not carry, and, where the mock
gave none, judge the request it recorded with the offline validator.

Things the live driver does not do are done here, because a call left unsent is
the defect this sweep exists to close:

- a call on a nested sub-client (`client.a.b.method(...)`) is driven on the
  object it names, and a group whose name is not `\\w+` is still a call;
- the client's own `base_url` keyword is repointed as parsed, where the live
  driver's regex would also rewrite an argument such as `product_api_base_url=`;
- a client whose constructor takes no `base_url` (an environment of several
  URLs) is pointed at the mock through `environment=<its Environment class>(…)`,
  every URL the mock's;
- a placeholder's enum or `Literal` argument is its first member;
- a redirect the mock answers is not followed: the documented call is the
  request the mock judged, and a `Location` names a host that is not the mock.

Each exchange records the whole request (method, URL, headers, body) before it
is sent, then what answered it, or why nothing did. With `--offline` nothing is
sent: each request is recorded and answered `200 {}` locally, for a golden whose
mock cannot be served. Without it, the driver stops after the first call a
request of which the mock did not answer, so the parent can restart the mock
before the calls after it.

Arguments: the SDK's `src/`, the JSON file of calls `sweep.py` discovered, the
mock's base URL, the file to append one JSON observation per call to (flushed
call by call so a driver that dies keeps what it had measured), and `--offline`.
"""

from __future__ import annotations

import ast
import base64
import contextlib
import enum
import functools
import importlib.util
import inspect
import json
import sys
import typing
from pathlib import Path
from types import ModuleType
from typing import IO, Any, Literal, NotRequired, TypedDict
from unittest import mock

import httpx

LIVE_DRIVER = Path(__file__).resolve().parents[2] / "tests" / "live_e2e" / "_driver.py"
# What a constructed environment is bound to in the snippet's namespace.
ENVIRONMENT = "__mock_environment__"


def _load_live_driver() -> ModuleType:
    spec = importlib.util.spec_from_file_location("live_e2e_driver", LIVE_DRIVER)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load the live suite's driver at {LIVE_DRIVER}; restore it with git checkout")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_driver = _load_live_driver()


class Exchange(TypedDict):
    """One request a call sent, as it went on the wire, and the mock's answer to
    it; one line of an observation's `exchanges`, which the sweep reads back."""

    method: str
    path: str
    url: str
    headers: list[list[str]]
    body: str
    answered: bool
    status: int | None
    sl_violations: str | None
    problem: str | None
    failure: str | None
    # False for a request addressed to a host other than the mock, never sent.
    to_mock: NotRequired[bool]
    # Whether the mock refused the connection (it is gone), not just the request.
    refused: NotRequired[bool]


class Observation(TypedDict):
    """One call as the driver saw it: its exchanges, what raised and on whose
    side, and the parameters of the method it called."""

    exchanges: list[Exchange]
    raised: str | None
    side: Literal["harness", "sdk"] | None
    signature: list[str] | None


# The exchanges of the call being made. One call may send several requests: a
# retry, or a page after the first.
_exchanges: list[Exchange] = []
_original_send = httpx.Client.send
# The mock's base URL, as `drive` was given it.
_mock: list[str] = [""]


def _sent(request: httpx.Request) -> Exchange:
    """The request as it goes on the wire, for the offline validator to read back."""
    request.read()
    return {
        "method": request.method,
        "path": request.url.path,
        "url": str(request.url),
        "headers": [[name, value] for name, value in request.headers.multi_items()],
        "body": base64.b64encode(request.content).decode("ascii"),
        "answered": False,
        "status": None,
        "sl_violations": None,
        "problem": None,
        "failure": None,
    }


def _addressed_to_mock(url: httpx.URL) -> bool:
    """Whether `url` has the mock's origin (scheme, host and port) and lies
    under its base path; a textual prefix would also admit another port or a
    host the mock's name is a prefix of."""
    mock_url = httpx.URL(_mock[0])
    if (url.scheme, url.host, url.port) != (mock_url.scheme, mock_url.host, mock_url.port):
        return False
    base = mock_url.path.rstrip("/")
    return url.path == base or url.path.startswith(f"{base}/")


# `Any`: httpx's own keyword arguments (`stream`, `auth`, `follow_redirects`),
# passed through to the method this wraps.
def _recording_send(self: httpx.Client, request: httpx.Request, **kwargs: Any) -> httpx.Response:
    exchange = _sent(request)
    _exchanges.append(exchange)
    if not _addressed_to_mock(request.url):
        # Not addressed to the mock (the client kept a URL of its own): it is
        # not sent anywhere, and no mock judges it.
        failure = f"the request is addressed to {request.url.host!r}, not the mock"
        exchange["to_mock"] = False
        exchange["failure"] = failure
        raise httpx.ConnectError(failure, request=request)
    # The mock's redirect is its answer to the documented request; following it
    # would send a request the document does not describe, to a host not the mock.
    kwargs["follow_redirects"] = False
    try:
        # llmlint: ignore[async_typed_clients_at_boundaries] This wraps the synchronous client the generated SDK's documented snippets construct; the SDK owns the HTTP boundary and an async client would drive a different method.
        response = _original_send(self, request, **kwargs)
    except httpx.TransportError as error:
        exchange["failure"] = _describe(error)
        exchange["refused"] = isinstance(error, httpx.ConnectError)
        raise
    problem = None
    if "application/problem+json" in response.headers.get("content-type", ""):
        # The SDK reads an error body itself, and a read response stays readable.
        try:
            response.read()
        except httpx.TransportError as error:
            exchange["failure"] = _describe(error)
            raise
        problem = response.text
    exchange.update(
        answered=True,
        status=response.status_code,
        sl_violations=response.headers.get("sl-violations"),
        problem=problem,
    )
    return response


# `Any`: httpx's own keyword arguments, which nothing is sent with.
def _offline_send(self: httpx.Client, request: httpx.Request, **_kwargs: Any) -> httpx.Response:
    """Record the request and answer it locally: there is no mock to send it to."""
    _exchanges.append(_sent(request))
    return httpx.Response(200, json={}, request=request)


def _describe(error: BaseException) -> str:
    return f"{type(error).__name__}: {error}"


def _environment_of(client_class: type, base_url: str) -> object | None:
    """An instance of the environment class a client that takes no `base_url`
    is constructed with, every URL of it `base_url`; None for a client that
    takes no such environment."""
    parameters = inspect.signature(client_class).parameters
    if "environment" not in parameters:
        return None
    hint = typing.get_type_hints(client_class.__init__).get("environment")
    if not isinstance(hint, type) or issubclass(hint, enum.Enum):
        return None
    names = [name for name in inspect.signature(hint).parameters if name not in ("self", "args", "kwargs")]
    return hint(**dict.fromkeys(names, base_url))


def _repoint(source: str, base_url: str, namespace: dict[str, object]) -> str:
    """The snippet pointed at the mock, its client call's result bound to
    `__result__`.

    The client's construction is rewritten as parsed, so that only its own
    keyword is replaced: its `base_url=` is the mock's, or, for a client whose
    constructor takes no `base_url` (an environment of several URLs), its
    `environment=` is one whose every URL is the mock's, bound in `namespace`.
    A snippet constructing no client, or whose client cannot be read before it
    runs (it is no Python, or its imports fail), is left to the live driver's
    repointing, so running it fails as the SDK's documentation failing.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return _driver._repoint(source, base_url)
    construction = next(
        (
            statement
            for statement in tree.body
            if isinstance(statement, ast.Assign)
            and [ast.unparse(target) for target in statement.targets] == ["client"]
            and isinstance(statement.value, ast.Call)
        ),
        None,
    )
    if construction is None:
        return _driver._repoint(source, base_url)
    prologue = ast.Module(body=tree.body[: tree.body.index(construction)], type_ignores=[])
    scratch: dict[str, object] = {}
    # `cast`: `construction` was chosen as an assignment whose value is a call.
    call = typing.cast("ast.Call", construction.value)
    try:
        # The snippet's own imports, run to read the client class it constructs.
        exec(compile(prologue, "<prologue>", "exec"), scratch)  # noqa: S102
        client_class = eval(compile(ast.Expression(call.func), "<client class>", "eval"), scratch)  # noqa: S307 - the snippet's own class name
        inspect.signature(client_class)
    except Exception:
        return _driver._repoint(source, base_url)
    takes_base_url = "base_url" in inspect.signature(client_class).parameters
    environment = None if takes_base_url else _environment_of(client_class, base_url)
    if takes_base_url:
        keyword, value = "base_url", ast.Constant(base_url)
    elif environment is not None:
        namespace[ENVIRONMENT] = environment
        keyword, value = "environment", ast.Name(ENVIRONMENT, ast.Load())
    else:
        raise TypeError(f"{ast.unparse(call.func)} takes neither a base_url nor an environment of URLs")
    call.keywords = [*(item for item in call.keywords if item.arg != keyword), ast.keyword(arg=keyword, value=value)]
    for index, statement in enumerate(tree.body):
        if isinstance(statement, ast.Expr) and ast.unparse(statement.value).startswith("client."):
            tree.body[index] = ast.Assign(targets=[ast.Name("__result__", ast.Store())], value=statement.value)
            break
    return ast.unparse(ast.fix_missing_locations(tree))


_live_example_value = _driver._example_value


def _example(hint: object, where: str) -> object:
    """The live driver's example value, or an enum's or `Literal`'s first member
    (of a union, the first member that has one)."""
    try:
        return _live_example_value(hint, where)
    except TypeError:
        if isinstance(hint, type) and issubclass(hint, enum.Enum):
            return next(iter(hint))
        if typing.get_origin(hint) is typing.Literal:
            return typing.get_args(hint)[0]
        for member in typing.get_args(hint):
            with contextlib.suppress(TypeError):
                return _example(member, where)
        raise


def _synthesized_arguments(owner: object, method: str) -> tuple[list[object], dict[str, object]]:
    """The live driver's synthesis of a placeholder's required arguments, each
    filled by `_example`."""
    with mock.patch.object(_driver, "_example_value", _example):
        return _driver._synthesized_arguments(owner, (method,))


def _signature(namespace: dict[str, object], path: list[str]) -> list[str] | None:
    """The parameters of the method the call names, where the snippet got as far
    as constructing its client."""
    try:
        owner = functools.reduce(getattr, path[:-1], namespace["client"])
        return list(inspect.signature(getattr(owner, path[-1])).parameters)
    except Exception:
        return None


def _make_call(call: dict, preamble: str | None, base_url: str) -> Observation:
    """One call's observation: its exchanges, what raised and on whose side, and
    the parameters of the method it called."""
    _exchanges.clear()
    path: list[str] = call["path"]
    namespace: dict[str, object] = {}
    try:
        if call["worked"]:
            source = _repoint(call["source"], base_url, namespace)
            arguments = None
        else:
            if preamble is None:
                raise RuntimeError("placeholder snippet, and the reference has no worked example to take a client from")
            source = _repoint(preamble, base_url, namespace)
            arguments = True
    except Exception as error:
        return {"exchanges": [], "raised": _describe(error), "side": "harness", "signature": None}
    try:
        code = compile(source, f"<call {call['call']}>", "exec")
    except SyntaxError as error:
        # A documented snippet that is not Python is the SDK's documentation failing.
        return {"exchanges": [], "raised": _describe(error), "side": "sdk", "signature": None}
    try:
        # The SDK's own documented snippet (or, for a placeholder, its documented
        # client construction), pointed at the local mock: running it is the
        # measurement.
        exec(code, namespace)  # noqa: S102
        result = namespace.get("__result__")
        if arguments is not None:
            owner = functools.reduce(getattr, path[:-1], namespace["client"])
            try:
                args, kwargs = _synthesized_arguments(owner, path[-1])
            except Exception as error:
                return {
                    "exchanges": [],
                    "raised": _describe(error),
                    "side": "harness",
                    "signature": _signature(namespace, path),
                }
            result = getattr(owner, path[-1])(*args, **kwargs)
        if inspect.isgenerator(result):
            # A streaming method sends its request on the first item asked for.
            next(result, None)
    except httpx.TransportError as error:
        # No answer from the mock is the mock's failure, not the SDK's.
        raised: str | None = _describe(error)
        side: Literal["harness", "sdk"] | None = "harness"
    except Exception as error:
        raised, side = _describe(error), "sdk"
    else:
        raised, side = None, None
    return {"exchanges": list(_exchanges), "raised": raised, "side": side, "signature": _signature(namespace, path)}


def unanswered(observation: Observation) -> bool:
    """Whether a request the call sent the mock got no answer from it."""
    return any(not exchange["answered"] and exchange.get("to_mock", True) for exchange in observation["exchanges"])


def drive(sdk_src: str, calls: list[dict], base_url: str, out: IO[str], offline: bool) -> None:
    sys.path.insert(0, sdk_src)
    preamble = next(
        (
            "\n".join(call["source"].splitlines()[: call["call_line"]])
            for call in calls
            if call["worked"] and call["call_line"]
        ),
        None,
    )
    send = _offline_send if offline else _recording_send
    _mock[0] = base_url
    # A retry's backoff only delays the same request; the mock answers at once.
    with mock.patch.object(httpx.Client, "send", send), mock.patch("time.sleep", lambda _seconds: None):
        for call in calls:
            observation = _make_call(call, preamble, base_url)
            out.write(json.dumps({"call": call["call"], **observation}) + "\n")
            out.flush()
            if not offline and unanswered(observation):
                # The mock may be gone; the parent restarts it for the rest.
                break


def main(argv: list[str]) -> int:
    offline = "--offline" in argv
    argv = [argument for argument in argv if argument != "--offline"]
    if len(argv) != 4:
        print("usage: _drive.py SDK_SRC CALLS_JSON BASE_URL OBSERVATIONS_JSONL [--offline]", file=sys.stderr)
        return 2
    sdk_src, calls_path, base_url, out_path = argv
    try:
        calls = json.loads(Path(calls_path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"_drive: cannot read the calls file {calls_path}: {error}; run it through sweep.py", file=sys.stderr)
        return 2
    with open(out_path, "a", encoding="utf-8") as out:
        drive(sdk_src, calls, base_url, out, offline)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
