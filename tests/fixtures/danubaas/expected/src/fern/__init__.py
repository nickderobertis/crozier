



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Alert,
        AlertKind,
        AlertRule,
        AlertSeverity,
        Coordinates,
        Error,
        ErrorError,
        Id,
        LocationId,
        PostValuesRequest,
        Record,
        Value,
        ValueMetadata,
        WriteResult,
    )
    from .errors import (
        BadRequestError,
        ConflictError,
        ContentTooLargeError,
        ForbiddenError,
        NotFoundError,
        ServiceUnavailableError,
        UnauthorizedError,
        UnprocessableEntityError,
        UnsupportedMediaTypeError,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "Alert": ".types",
    "AlertKind": ".types",
    "AlertRule": ".types",
    "AlertSeverity": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ConflictError": ".errors",
    "ContentTooLargeError": ".errors",
    "Coordinates": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Error": ".types",
    "ErrorError": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "Id": ".types",
    "LocationId": ".types",
    "NotFoundError": ".errors",
    "PostValuesRequest": ".types",
    "Record": ".types",
    "ServiceUnavailableError": ".errors",
    "UnauthorizedError": ".errors",
    "UnprocessableEntityError": ".errors",
    "UnsupportedMediaTypeError": ".errors",
    "Value": ".types",
    "ValueMetadata": ".types",
    "WriteResult": ".types",
    "__version__": ".version",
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
    "Alert",
    "AlertKind",
    "AlertRule",
    "AlertSeverity",
    "AsyncFernApi",
    "BadRequestError",
    "ConflictError",
    "ContentTooLargeError",
    "Coordinates",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Error",
    "ErrorError",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "Id",
    "LocationId",
    "NotFoundError",
    "PostValuesRequest",
    "Record",
    "ServiceUnavailableError",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "UnsupportedMediaTypeError",
    "Value",
    "ValueMetadata",
    "WriteResult",
    "__version__",
]
