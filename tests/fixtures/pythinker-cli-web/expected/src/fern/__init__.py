



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ConfigModel,
        ConfigToml,
        CreateSessionRequest,
        GenerateTitleRequest,
        GenerateTitleResponse,
        GitDiffStats,
        GitFileDiff,
        GitFileDiffStatus,
        GlobalConfig,
        HttpValidationError,
        ModelCapability,
        OpenInResponse,
        ProviderType,
        Session,
        SessionStatus,
        SessionStatusState,
        UpdateConfigTomlResponse,
        UpdateGlobalConfigResponse,
        UploadSessionFileResponse,
        ValidationError,
        ValidationErrorLocItem,
    )
    from .errors import UnprocessableEntityError
    from . import config, open_in, sessions, work_dirs
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .open_in import OpenInRequestApp
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "ConfigModel": ".types",
    "ConfigToml": ".types",
    "CreateSessionRequest": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "GenerateTitleRequest": ".types",
    "GenerateTitleResponse": ".types",
    "GitDiffStats": ".types",
    "GitFileDiff": ".types",
    "GitFileDiffStatus": ".types",
    "GlobalConfig": ".types",
    "HttpValidationError": ".types",
    "ModelCapability": ".types",
    "OpenInRequestApp": ".open_in",
    "OpenInResponse": ".types",
    "ProviderType": ".types",
    "Session": ".types",
    "SessionStatus": ".types",
    "SessionStatusState": ".types",
    "UnprocessableEntityError": ".errors",
    "UpdateConfigTomlResponse": ".types",
    "UpdateGlobalConfigResponse": ".types",
    "UploadSessionFileResponse": ".types",
    "ValidationError": ".types",
    "ValidationErrorLocItem": ".types",
    "__version__": ".version",
    "config": ".config",
    "open_in": ".open_in",
    "sessions": ".sessions",
    "work_dirs": ".work_dirs",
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
    "ConfigModel",
    "ConfigToml",
    "CreateSessionRequest",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "GenerateTitleRequest",
    "GenerateTitleResponse",
    "GitDiffStats",
    "GitFileDiff",
    "GitFileDiffStatus",
    "GlobalConfig",
    "HttpValidationError",
    "ModelCapability",
    "OpenInRequestApp",
    "OpenInResponse",
    "ProviderType",
    "Session",
    "SessionStatus",
    "SessionStatusState",
    "UnprocessableEntityError",
    "UpdateConfigTomlResponse",
    "UpdateGlobalConfigResponse",
    "UploadSessionFileResponse",
    "ValidationError",
    "ValidationErrorLocItem",
    "__version__",
    "config",
    "open_in",
    "sessions",
    "work_dirs",
]
