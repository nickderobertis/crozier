



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .branch import Branch
    from .conversation_info import ConversationInfo
    from .conversation_info_result_set import ConversationInfoResultSet
    from .conversation_response import ConversationResponse
    from .conversation_status import ConversationStatus
    from .conversation_trigger import ConversationTrigger
    from .create_microagent import CreateMicroagent
    from .custom_secret_without_value_model import CustomSecretWithoutValueModel
    from .event_filter import EventFilter
    from .experiment_config import ExperimentConfig
    from .get_custom_secrets import GetCustomSecrets
    from .get_settings_model import GetSettingsModel
    from .http_validation_error import HttpValidationError
    from .mcp_config import McpConfig
    from .mcp_stdio_server_config import McpStdioServerConfig
    from .mcpshttp_server_config import McpshttpServerConfig
    from .mcpsse_server_config import McpsseServerConfig
    from .microagent_content_response import MicroagentContentResponse
    from .microagent_response import MicroagentResponse
    from .owner_type import OwnerType
    from .post_upload_files_model import PostUploadFilesModel
    from .provider_token import ProviderToken
    from .provider_type import ProviderType
    from .repository import Repository
    from .runtime_status import RuntimeStatus
    from .suggested_task import SuggestedTask
    from .task_type import TaskType
    from .user import User
    from .user_secrets_input import UserSecretsInput
    from .user_secrets_output import UserSecretsOutput
    from .user_secrets_output_provider_tokens_value_value import UserSecretsOutputProviderTokensValueValue
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
_dynamic_imports: typing.Dict[str, str] = {
    "Branch": ".branch",
    "ConversationInfo": ".conversation_info",
    "ConversationInfoResultSet": ".conversation_info_result_set",
    "ConversationResponse": ".conversation_response",
    "ConversationStatus": ".conversation_status",
    "ConversationTrigger": ".conversation_trigger",
    "CreateMicroagent": ".create_microagent",
    "CustomSecretWithoutValueModel": ".custom_secret_without_value_model",
    "EventFilter": ".event_filter",
    "ExperimentConfig": ".experiment_config",
    "GetCustomSecrets": ".get_custom_secrets",
    "GetSettingsModel": ".get_settings_model",
    "HttpValidationError": ".http_validation_error",
    "McpConfig": ".mcp_config",
    "McpStdioServerConfig": ".mcp_stdio_server_config",
    "McpshttpServerConfig": ".mcpshttp_server_config",
    "McpsseServerConfig": ".mcpsse_server_config",
    "MicroagentContentResponse": ".microagent_content_response",
    "MicroagentResponse": ".microagent_response",
    "OwnerType": ".owner_type",
    "PostUploadFilesModel": ".post_upload_files_model",
    "ProviderToken": ".provider_token",
    "ProviderType": ".provider_type",
    "Repository": ".repository",
    "RuntimeStatus": ".runtime_status",
    "SuggestedTask": ".suggested_task",
    "TaskType": ".task_type",
    "User": ".user",
    "UserSecretsInput": ".user_secrets_input",
    "UserSecretsOutput": ".user_secrets_output",
    "UserSecretsOutputProviderTokensValueValue": ".user_secrets_output_provider_tokens_value_value",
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
    "Branch",
    "ConversationInfo",
    "ConversationInfoResultSet",
    "ConversationResponse",
    "ConversationStatus",
    "ConversationTrigger",
    "CreateMicroagent",
    "CustomSecretWithoutValueModel",
    "EventFilter",
    "ExperimentConfig",
    "GetCustomSecrets",
    "GetSettingsModel",
    "HttpValidationError",
    "McpConfig",
    "McpStdioServerConfig",
    "McpshttpServerConfig",
    "McpsseServerConfig",
    "MicroagentContentResponse",
    "MicroagentResponse",
    "OwnerType",
    "PostUploadFilesModel",
    "ProviderToken",
    "ProviderType",
    "Repository",
    "RuntimeStatus",
    "SuggestedTask",
    "TaskType",
    "User",
    "UserSecretsInput",
    "UserSecretsOutput",
    "UserSecretsOutputProviderTokensValueValue",
    "ValidationError",
    "ValidationErrorLocItem",
]
