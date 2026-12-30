



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        DeplioError,
        DeplioWarning,
        ErrorResponse,
        GetQMessagesResponse,
        HttpMethod,
        PostQMessagesResponse,
        QMessage,
        QRequestWithResponses,
        QResponse,
        Versions,
    )
    from .errors import (
        BadRequestError,
        ForbiddenError,
        InternalServerError,
        UnauthorizedError,
        UnprocessableEntityError,
    )
    from . import q, versions
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .q import CreateRequestMessages
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "CreateRequestMessages": ".q",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeplioError": ".types",
    "DeplioWarning": ".types",
    "ErrorResponse": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GetQMessagesResponse": ".types",
    "HttpMethod": ".types",
    "InternalServerError": ".errors",
    "PostQMessagesResponse": ".types",
    "QMessage": ".types",
    "QRequestWithResponses": ".types",
    "QResponse": ".types",
    "UnauthorizedError": ".errors",
    "UnprocessableEntityError": ".errors",
    "Versions": ".types",
    "__version__": ".version",
    "q": ".q",
    "versions": ".versions",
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
    "BadRequestError",
    "CreateRequestMessages",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeplioError",
    "DeplioWarning",
    "ErrorResponse",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GetQMessagesResponse",
    "HttpMethod",
    "InternalServerError",
    "PostQMessagesResponse",
    "QMessage",
    "QRequestWithResponses",
    "QResponse",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "Versions",
    "__version__",
    "q",
    "versions",
]
