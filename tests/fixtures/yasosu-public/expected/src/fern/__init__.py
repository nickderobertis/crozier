



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ContentType,
        CreatePasteResponse,
        DetailedErrorItem,
        GetPasteModel,
        GetProfileResponse,
        LimitsResponse,
        PasteUserPermission,
        PastesLimit,
        PastesListResponse,
        ProblemDetailsResponse,
        RateLimitError,
        RateLimitErrorTitle,
        SessionType,
        TextContentType,
        UserRole,
    )
    from .errors import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError
    from . import pastes, profile
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ContentType": ".types",
    "CreatePasteResponse": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DetailedErrorItem": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GetPasteModel": ".types",
    "GetProfileResponse": ".types",
    "LimitsResponse": ".types",
    "NotFoundError": ".errors",
    "PasteUserPermission": ".types",
    "PastesLimit": ".types",
    "PastesListResponse": ".types",
    "ProblemDetailsResponse": ".types",
    "RateLimitError": ".types",
    "RateLimitErrorTitle": ".types",
    "SessionType": ".types",
    "TextContentType": ".types",
    "TooManyRequestsError": ".errors",
    "UserRole": ".types",
    "__version__": ".version",
    "pastes": ".pastes",
    "profile": ".profile",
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
    "ContentType",
    "CreatePasteResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DetailedErrorItem",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GetPasteModel",
    "GetProfileResponse",
    "LimitsResponse",
    "NotFoundError",
    "PasteUserPermission",
    "PastesLimit",
    "PastesListResponse",
    "ProblemDetailsResponse",
    "RateLimitError",
    "RateLimitErrorTitle",
    "SessionType",
    "TextContentType",
    "TooManyRequestsError",
    "UserRole",
    "__version__",
    "pastes",
    "profile",
]
