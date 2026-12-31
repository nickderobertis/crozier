



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Branch,
        ConversationInfo,
        ConversationInfoResultSet,
        ConversationResponse,
        ConversationStatus,
        ConversationTrigger,
        CreateMicroagent,
        CustomSecretWithoutValueModel,
        EventFilter,
        ExperimentConfig,
        GetCustomSecrets,
        GetSettingsModel,
        HttpValidationError,
        McpConfig,
        McpStdioServerConfig,
        McpshttpServerConfig,
        McpsseServerConfig,
        MicroagentContentResponse,
        MicroagentResponse,
        OwnerType,
        PostUploadFilesModel,
        ProviderToken,
        ProviderType,
        Repository,
        RuntimeStatus,
        SuggestedTask,
        TaskType,
        User,
        UserSecretsInput,
        UserSecretsOutput,
        UserSecretsOutputProviderTokensValueValue,
        ValidationError,
        ValidationErrorLocItem,
    )
    from .errors import (
        GoneError,
        InternalServerError,
        NotFoundError,
        UnauthorizedError,
        UnprocessableEntityError,
        UnsupportedMediaTypeError,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "Branch": ".types",
    "ConversationInfo": ".types",
    "ConversationInfoResultSet": ".types",
    "ConversationResponse": ".types",
    "ConversationStatus": ".types",
    "ConversationTrigger": ".types",
    "CreateMicroagent": ".types",
    "CustomSecretWithoutValueModel": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EventFilter": ".types",
    "ExperimentConfig": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetCustomSecrets": ".types",
    "GetSettingsModel": ".types",
    "GoneError": ".errors",
    "HttpValidationError": ".types",
    "InternalServerError": ".errors",
    "McpConfig": ".types",
    "McpStdioServerConfig": ".types",
    "McpshttpServerConfig": ".types",
    "McpsseServerConfig": ".types",
    "MicroagentContentResponse": ".types",
    "MicroagentResponse": ".types",
    "NotFoundError": ".errors",
    "OwnerType": ".types",
    "PostUploadFilesModel": ".types",
    "ProviderToken": ".types",
    "ProviderType": ".types",
    "Repository": ".types",
    "RuntimeStatus": ".types",
    "SuggestedTask": ".types",
    "TaskType": ".types",
    "UnauthorizedError": ".errors",
    "UnprocessableEntityError": ".errors",
    "UnsupportedMediaTypeError": ".errors",
    "User": ".types",
    "UserSecretsInput": ".types",
    "UserSecretsOutput": ".types",
    "UserSecretsOutputProviderTokensValueValue": ".types",
    "ValidationError": ".types",
    "ValidationErrorLocItem": ".types",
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
    "AsyncFernApi",
    "Branch",
    "ConversationInfo",
    "ConversationInfoResultSet",
    "ConversationResponse",
    "ConversationStatus",
    "ConversationTrigger",
    "CreateMicroagent",
    "CustomSecretWithoutValueModel",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EventFilter",
    "ExperimentConfig",
    "FernApi",
    "FernApiEnvironment",
    "GetCustomSecrets",
    "GetSettingsModel",
    "GoneError",
    "HttpValidationError",
    "InternalServerError",
    "McpConfig",
    "McpStdioServerConfig",
    "McpshttpServerConfig",
    "McpsseServerConfig",
    "MicroagentContentResponse",
    "MicroagentResponse",
    "NotFoundError",
    "OwnerType",
    "PostUploadFilesModel",
    "ProviderToken",
    "ProviderType",
    "Repository",
    "RuntimeStatus",
    "SuggestedTask",
    "TaskType",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "UnsupportedMediaTypeError",
    "User",
    "UserSecretsInput",
    "UserSecretsOutput",
    "UserSecretsOutputProviderTokensValueValue",
    "ValidationError",
    "ValidationErrorLocItem",
    "__version__",
]
