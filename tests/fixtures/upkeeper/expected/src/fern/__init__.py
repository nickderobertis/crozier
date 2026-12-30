



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BaseDetailResponse,
        HealthCheckResponse,
        HealthCheckResponseStatus,
        HttpValidationError,
        JsonDictInput,
        JsonDictOutput,
        JsonValueInput,
        JsonValueOutput,
        LogEntryCreateRequest,
        LogEntryExtraResponse,
        LogEntryResponse,
        TagCreateRequest,
        TagResponse,
        TrackedItemCreateRequest,
        TrackedItemResponse,
        ValidationError,
        ValidationErrorLocItem,
    )
    from .errors import UnprocessableEntityError
    from . import entries, health, items, tags
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .entries import EntriesGetLogEntryResponse
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BaseDetailResponse": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EntriesGetLogEntryResponse": ".entries",
    "FernApi": ".client",
    "HealthCheckResponse": ".types",
    "HealthCheckResponseStatus": ".types",
    "HttpValidationError": ".types",
    "JsonDictInput": ".types",
    "JsonDictOutput": ".types",
    "JsonValueInput": ".types",
    "JsonValueOutput": ".types",
    "LogEntryCreateRequest": ".types",
    "LogEntryExtraResponse": ".types",
    "LogEntryResponse": ".types",
    "TagCreateRequest": ".types",
    "TagResponse": ".types",
    "TrackedItemCreateRequest": ".types",
    "TrackedItemResponse": ".types",
    "UnprocessableEntityError": ".errors",
    "ValidationError": ".types",
    "ValidationErrorLocItem": ".types",
    "__version__": ".version",
    "entries": ".entries",
    "health": ".health",
    "items": ".items",
    "tags": ".tags",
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
    "AsyncFernApi",
    "BaseDetailResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EntriesGetLogEntryResponse",
    "FernApi",
    "HealthCheckResponse",
    "HealthCheckResponseStatus",
    "HttpValidationError",
    "JsonDictInput",
    "JsonDictOutput",
    "JsonValueInput",
    "JsonValueOutput",
    "LogEntryCreateRequest",
    "LogEntryExtraResponse",
    "LogEntryResponse",
    "TagCreateRequest",
    "TagResponse",
    "TrackedItemCreateRequest",
    "TrackedItemResponse",
    "UnprocessableEntityError",
    "ValidationError",
    "ValidationErrorLocItem",
    "__version__",
    "entries",
    "health",
    "items",
    "tags",
]
