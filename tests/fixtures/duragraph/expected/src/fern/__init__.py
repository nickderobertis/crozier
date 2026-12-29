



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AssistantResponse,
        AssistantSchemaResponse,
        AssistantVersionResponse,
        Command,
        CopyThreadResponse,
        CountResponse,
        CreateRunRequest,
        CreateRunRequestStreamModeItem,
        CreateRunResponse,
        CreateRunResponseStatus,
        CreateThreadResponse,
        ErrorResponse,
        GetRunResponse,
        GetRunResponseStatus,
        InterruptResponse,
        InterruptResponseInterruptType,
        ListAssistantsResponse,
        ListThreadsResponse,
        MessageResponse,
        SendMessage,
        ServerInfo,
        StreamEvent,
        StreamEventEvent,
        SubmitToolOutputsRequest,
        ThreadHistoryEntry,
        ThreadResponse,
        ThreadStateResponse,
        ToolOutput,
    )
    from .errors import BadRequestError, ConflictError, NotFoundError
    from . import assistants, runs, state, streaming, system, threads
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .runs import CancelRunResponse, CancelStatelessRunsResponseItem, ResumeRunResponse
    from .state import CreateCheckpointResponse
    from .system import HealthCheckResponse, OkResponse
    from .threads import AddMessageRequestRole
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AddMessageRequestRole": ".threads",
    "AssistantResponse": ".types",
    "AssistantSchemaResponse": ".types",
    "AssistantVersionResponse": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "CancelRunResponse": ".runs",
    "CancelStatelessRunsResponseItem": ".runs",
    "Command": ".types",
    "ConflictError": ".errors",
    "CopyThreadResponse": ".types",
    "CountResponse": ".types",
    "CreateCheckpointResponse": ".state",
    "CreateRunRequest": ".types",
    "CreateRunRequestStreamModeItem": ".types",
    "CreateRunResponse": ".types",
    "CreateRunResponseStatus": ".types",
    "CreateThreadResponse": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "ErrorResponse": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetRunResponse": ".types",
    "GetRunResponseStatus": ".types",
    "HealthCheckResponse": ".system",
    "InterruptResponse": ".types",
    "InterruptResponseInterruptType": ".types",
    "ListAssistantsResponse": ".types",
    "ListThreadsResponse": ".types",
    "MessageResponse": ".types",
    "NotFoundError": ".errors",
    "OkResponse": ".system",
    "ResumeRunResponse": ".runs",
    "SendMessage": ".types",
    "ServerInfo": ".types",
    "StreamEvent": ".types",
    "StreamEventEvent": ".types",
    "SubmitToolOutputsRequest": ".types",
    "ThreadHistoryEntry": ".types",
    "ThreadResponse": ".types",
    "ThreadStateResponse": ".types",
    "ToolOutput": ".types",
    "__version__": ".version",
    "assistants": ".assistants",
    "runs": ".runs",
    "state": ".state",
    "streaming": ".streaming",
    "system": ".system",
    "threads": ".threads",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AddMessageRequestRole",
    "AssistantResponse",
    "AssistantSchemaResponse",
    "AssistantVersionResponse",
    "AsyncFernApi",
    "BadRequestError",
    "CancelRunResponse",
    "CancelStatelessRunsResponseItem",
    "Command",
    "ConflictError",
    "CopyThreadResponse",
    "CountResponse",
    "CreateCheckpointResponse",
    "CreateRunRequest",
    "CreateRunRequestStreamModeItem",
    "CreateRunResponse",
    "CreateRunResponseStatus",
    "CreateThreadResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "ErrorResponse",
    "FernApi",
    "FernApiEnvironment",
    "GetRunResponse",
    "GetRunResponseStatus",
    "HealthCheckResponse",
    "InterruptResponse",
    "InterruptResponseInterruptType",
    "ListAssistantsResponse",
    "ListThreadsResponse",
    "MessageResponse",
    "NotFoundError",
    "OkResponse",
    "ResumeRunResponse",
    "SendMessage",
    "ServerInfo",
    "StreamEvent",
    "StreamEventEvent",
    "SubmitToolOutputsRequest",
    "ThreadHistoryEntry",
    "ThreadResponse",
    "ThreadStateResponse",
    "ToolOutput",
    "__version__",
    "assistants",
    "runs",
    "state",
    "streaming",
    "system",
    "threads",
]
