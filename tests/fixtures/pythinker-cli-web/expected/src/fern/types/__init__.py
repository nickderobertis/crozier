



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .config_model import ConfigModel
    from .config_toml import ConfigToml
    from .create_session_request import CreateSessionRequest
    from .generate_title_request import GenerateTitleRequest
    from .generate_title_response import GenerateTitleResponse
    from .git_diff_stats import GitDiffStats
    from .git_file_diff import GitFileDiff
    from .git_file_diff_status import GitFileDiffStatus
    from .global_config import GlobalConfig
    from .http_validation_error import HttpValidationError
    from .model_capability import ModelCapability
    from .open_in_response import OpenInResponse
    from .provider_type import ProviderType
    from .session import Session
    from .session_status import SessionStatus
    from .session_status_state import SessionStatusState
    from .update_config_toml_response import UpdateConfigTomlResponse
    from .update_global_config_response import UpdateGlobalConfigResponse
    from .upload_session_file_response import UploadSessionFileResponse
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
_dynamic_imports: typing.Dict[str, str] = {
    "ConfigModel": ".config_model",
    "ConfigToml": ".config_toml",
    "CreateSessionRequest": ".create_session_request",
    "GenerateTitleRequest": ".generate_title_request",
    "GenerateTitleResponse": ".generate_title_response",
    "GitDiffStats": ".git_diff_stats",
    "GitFileDiff": ".git_file_diff",
    "GitFileDiffStatus": ".git_file_diff_status",
    "GlobalConfig": ".global_config",
    "HttpValidationError": ".http_validation_error",
    "ModelCapability": ".model_capability",
    "OpenInResponse": ".open_in_response",
    "ProviderType": ".provider_type",
    "Session": ".session",
    "SessionStatus": ".session_status",
    "SessionStatusState": ".session_status_state",
    "UpdateConfigTomlResponse": ".update_config_toml_response",
    "UpdateGlobalConfigResponse": ".update_global_config_response",
    "UploadSessionFileResponse": ".upload_session_file_response",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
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
    "ConfigModel",
    "ConfigToml",
    "CreateSessionRequest",
    "GenerateTitleRequest",
    "GenerateTitleResponse",
    "GitDiffStats",
    "GitFileDiff",
    "GitFileDiffStatus",
    "GlobalConfig",
    "HttpValidationError",
    "ModelCapability",
    "OpenInResponse",
    "ProviderType",
    "Session",
    "SessionStatus",
    "SessionStatusState",
    "UpdateConfigTomlResponse",
    "UpdateGlobalConfigResponse",
    "UploadSessionFileResponse",
    "ValidationError",
    "ValidationErrorLocItem",
]
