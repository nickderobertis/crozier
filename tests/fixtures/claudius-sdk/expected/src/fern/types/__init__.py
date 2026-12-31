



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .agent_config import AgentConfig
    from .agent_config_mode import AgentConfigMode
    from .agent_part import AgentPart
    from .agent_part_source import AgentPartSource
    from .api_auth import ApiAuth
    from .api_error import ApiError
    from .api_error_data import ApiErrorData
    from .api_error_name import ApiErrorName
    from .app_log_request_level import AppLogRequestLevel
    from .app_permission_modes_response_item import AppPermissionModesResponseItem
    from .assistant_message import AssistantMessage
    from .assistant_message_error import (
        AssistantMessageError,
        AssistantMessageError_ApiError,
        AssistantMessageError_MessageAbortedError,
        AssistantMessageError_MessageOutputLengthError,
        AssistantMessageError_ProviderAuthError,
        AssistantMessageError_UnknownError,
    )
    from .assistant_message_path import AssistantMessagePath
    from .assistant_message_permission_mode import AssistantMessagePermissionMode
    from .assistant_message_role import AssistantMessageRole
    from .assistant_message_sdk import AssistantMessageSdk
    from .assistant_message_time import AssistantMessageTime
    from .assistant_message_tokens import AssistantMessageTokens
    from .assistant_message_tokens_cache import AssistantMessageTokensCache
    from .auth import Auth, Auth_Api, Auth_Oauth, Auth_Wellknown
    from .bad_request_error_body import BadRequestErrorBody
    from .command import Command
    from .compaction_part import CompactionPart
    from .completion_item import CompletionItem
    from .completion_item_documentation import CompletionItemDocumentation
    from .completion_item_documentation_kind import CompletionItemDocumentationKind
    from .completion_item_text_edit import CompletionItemTextEdit
    from .completion_list import CompletionList
    from .config import Config
    from .config_agent import ConfigAgent
    from .config_autoupdate import ConfigAutoupdate
    from .config_autoupdate_one import ConfigAutoupdateOne
    from .config_command_value import ConfigCommandValue
    from .config_compaction import ConfigCompaction
    from .config_enterprise import ConfigEnterprise
    from .config_experimental import ConfigExperimental
    from .config_experimental_hook import ConfigExperimentalHook
    from .config_experimental_hook_file_edited_value_item import ConfigExperimentalHookFileEditedValueItem
    from .config_experimental_hook_session_completed_item import ConfigExperimentalHookSessionCompletedItem
    from .config_formatter import ConfigFormatter
    from .config_formatter_one_value import ConfigFormatterOneValue
    from .config_lsp import ConfigLsp
    from .config_lsp_one_value import ConfigLspOneValue
    from .config_lsp_one_value_command import ConfigLspOneValueCommand
    from .config_lsp_one_value_zero import ConfigLspOneValueZero
    from .config_mcp_value import ConfigMcpValue
    from .config_mcp_value_enabled import ConfigMcpValueEnabled
    from .config_mcp_value_zero import ConfigMcpValueZero, ConfigMcpValueZero_Local, ConfigMcpValueZero_Remote
    from .config_mode import ConfigMode
    from .config_models_response import ConfigModelsResponse
    from .config_providers_response import ConfigProvidersResponse
    from .config_providers_response_providers_item import ConfigProvidersResponseProvidersItem
    from .config_providers_response_providers_item_models_value import ConfigProvidersResponseProvidersItemModelsValue
    from .config_providers_response_providers_item_models_value_capabilities import (
        ConfigProvidersResponseProvidersItemModelsValueCapabilities,
    )
    from .config_providers_response_providers_item_models_value_capabilities_input import (
        ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInput,
    )
    from .config_providers_response_providers_item_models_value_capabilities_interleaved import (
        ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleaved,
    )
    from .config_providers_response_providers_item_models_value_capabilities_interleaved_field import (
        ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedField,
    )
    from .config_providers_response_providers_item_models_value_capabilities_interleaved_field_field import (
        ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedFieldField,
    )
    from .config_providers_response_providers_item_models_value_capabilities_output import (
        ConfigProvidersResponseProvidersItemModelsValueCapabilitiesOutput,
    )
    from .config_providers_response_providers_item_models_value_cost import (
        ConfigProvidersResponseProvidersItemModelsValueCost,
    )
    from .config_providers_response_providers_item_models_value_cost_cache import (
        ConfigProvidersResponseProvidersItemModelsValueCostCache,
    )
    from .config_providers_response_providers_item_models_value_limit import (
        ConfigProvidersResponseProvidersItemModelsValueLimit,
    )
    from .config_providers_response_providers_item_models_value_status import (
        ConfigProvidersResponseProvidersItemModelsValueStatus,
    )
    from .config_providers_response_providers_item_source import ConfigProvidersResponseProvidersItemSource
    from .config_share import ConfigShare
    from .config_tui import ConfigTui
    from .config_tui_diff_style import ConfigTuiDiffStyle
    from .config_tui_scroll_acceleration import ConfigTuiScrollAcceleration
    from .config_watcher import ConfigWatcher
    from .event import (
        Event,
        Event_CommandExecuted,
        Event_FileEdited,
        Event_FileWatcherUpdated,
        Event_GitStatusUpdated,
        Event_GlobalDisposed,
        Event_InstallationUpdateAvailable,
        Event_InstallationUpdated,
        Event_LspClientDiagnostics,
        Event_LspUpdated,
        Event_McpToolsChanged,
        Event_MessagePartRemoved,
        Event_MessagePartUpdated,
        Event_MessageRemoved,
        Event_MessageUpdated,
        Event_ModelsUpdated,
        Event_PermissionAsked,
        Event_PermissionReplied,
        Event_PlanAsked,
        Event_PlanRejected,
        Event_PlanReplied,
        Event_ProjectUpdated,
        Event_PtyCreated,
        Event_PtyDeleted,
        Event_PtyExited,
        Event_PtyUpdated,
        Event_QuestionAsked,
        Event_QuestionRejected,
        Event_QuestionReplied,
        Event_SdkCompleted,
        Event_SdkError,
        Event_SdkStarted,
        Event_ServerConnected,
        Event_ServerInstanceDisposed,
        Event_SessionCreated,
        Event_SessionDeleted,
        Event_SessionDiff,
        Event_SessionError,
        Event_SessionIdle,
        Event_SessionStatus,
        Event_SessionUpdated,
        Event_ToastShow,
        Event_TodoUpdated,
        Event_VcsBranchUpdated,
    )
    from .event_command_executed import EventCommandExecuted
    from .event_command_executed_properties import EventCommandExecutedProperties
    from .event_file_edited import EventFileEdited
    from .event_file_edited_properties import EventFileEditedProperties
    from .event_file_watcher_updated import EventFileWatcherUpdated
    from .event_file_watcher_updated_properties import EventFileWatcherUpdatedProperties
    from .event_file_watcher_updated_properties_event import EventFileWatcherUpdatedPropertiesEvent
    from .event_file_watcher_updated_properties_event_one import EventFileWatcherUpdatedPropertiesEventOne
    from .event_file_watcher_updated_properties_event_two import EventFileWatcherUpdatedPropertiesEventTwo
    from .event_file_watcher_updated_properties_event_zero import EventFileWatcherUpdatedPropertiesEventZero
    from .event_git_status_updated import EventGitStatusUpdated
    from .event_global_disposed import EventGlobalDisposed
    from .event_global_disposed_properties import EventGlobalDisposedProperties
    from .event_installation_update_available import EventInstallationUpdateAvailable
    from .event_installation_update_available_properties import EventInstallationUpdateAvailableProperties
    from .event_installation_updated import EventInstallationUpdated
    from .event_installation_updated_properties import EventInstallationUpdatedProperties
    from .event_lsp_client_diagnostics import EventLspClientDiagnostics
    from .event_lsp_client_diagnostics_properties import EventLspClientDiagnosticsProperties
    from .event_lsp_updated import EventLspUpdated
    from .event_lsp_updated_properties import EventLspUpdatedProperties
    from .event_mcp_tools_changed import EventMcpToolsChanged
    from .event_mcp_tools_changed_properties import EventMcpToolsChangedProperties
    from .event_message_part_removed import EventMessagePartRemoved
    from .event_message_part_removed_properties import EventMessagePartRemovedProperties
    from .event_message_part_updated import EventMessagePartUpdated
    from .event_message_part_updated_properties import EventMessagePartUpdatedProperties
    from .event_message_removed import EventMessageRemoved
    from .event_message_removed_properties import EventMessageRemovedProperties
    from .event_message_updated import EventMessageUpdated
    from .event_message_updated_properties import EventMessageUpdatedProperties
    from .event_models_updated import EventModelsUpdated
    from .event_models_updated_properties import EventModelsUpdatedProperties
    from .event_permission_asked import EventPermissionAsked
    from .event_permission_replied import EventPermissionReplied
    from .event_permission_replied_properties import EventPermissionRepliedProperties
    from .event_permission_replied_properties_reply import EventPermissionRepliedPropertiesReply
    from .event_plan_asked import EventPlanAsked
    from .event_plan_rejected import EventPlanRejected
    from .event_plan_rejected_properties import EventPlanRejectedProperties
    from .event_plan_replied import EventPlanReplied
    from .event_plan_replied_properties import EventPlanRepliedProperties
    from .event_plan_replied_properties_permission_mode import EventPlanRepliedPropertiesPermissionMode
    from .event_project_updated import EventProjectUpdated
    from .event_pty_created import EventPtyCreated
    from .event_pty_created_properties import EventPtyCreatedProperties
    from .event_pty_deleted import EventPtyDeleted
    from .event_pty_deleted_properties import EventPtyDeletedProperties
    from .event_pty_exited import EventPtyExited
    from .event_pty_exited_properties import EventPtyExitedProperties
    from .event_pty_updated import EventPtyUpdated
    from .event_pty_updated_properties import EventPtyUpdatedProperties
    from .event_question_asked import EventQuestionAsked
    from .event_question_rejected import EventQuestionRejected
    from .event_question_rejected_properties import EventQuestionRejectedProperties
    from .event_question_replied import EventQuestionReplied
    from .event_question_replied_properties import EventQuestionRepliedProperties
    from .event_sdk_completed import EventSdkCompleted
    from .event_sdk_completed_properties import EventSdkCompletedProperties
    from .event_sdk_error import EventSdkError
    from .event_sdk_error_properties import EventSdkErrorProperties
    from .event_sdk_started import EventSdkStarted
    from .event_sdk_started_properties import EventSdkStartedProperties
    from .event_server_connected import EventServerConnected
    from .event_server_connected_properties import EventServerConnectedProperties
    from .event_server_instance_disposed import EventServerInstanceDisposed
    from .event_server_instance_disposed_properties import EventServerInstanceDisposedProperties
    from .event_session_created import EventSessionCreated
    from .event_session_created_properties import EventSessionCreatedProperties
    from .event_session_deleted import EventSessionDeleted
    from .event_session_deleted_properties import EventSessionDeletedProperties
    from .event_session_diff import EventSessionDiff
    from .event_session_diff_properties import EventSessionDiffProperties
    from .event_session_error import EventSessionError
    from .event_session_error_properties import EventSessionErrorProperties
    from .event_session_error_properties_error import (
        EventSessionErrorPropertiesError,
        EventSessionErrorPropertiesError_ApiError,
        EventSessionErrorPropertiesError_MessageAbortedError,
        EventSessionErrorPropertiesError_MessageOutputLengthError,
        EventSessionErrorPropertiesError_ProviderAuthError,
        EventSessionErrorPropertiesError_UnknownError,
    )
    from .event_session_idle import EventSessionIdle
    from .event_session_idle_properties import EventSessionIdleProperties
    from .event_session_status import EventSessionStatus
    from .event_session_status_properties import EventSessionStatusProperties
    from .event_session_updated import EventSessionUpdated
    from .event_session_updated_properties import EventSessionUpdatedProperties
    from .event_toast_show import EventToastShow
    from .event_toast_show_properties import EventToastShowProperties
    from .event_toast_show_properties_variant import EventToastShowPropertiesVariant
    from .event_todo_updated import EventTodoUpdated
    from .event_todo_updated_properties import EventTodoUpdatedProperties
    from .event_vcs_branch_updated import EventVcsBranchUpdated
    from .event_vcs_branch_updated_properties import EventVcsBranchUpdatedProperties
    from .file import File
    from .file_content import FileContent
    from .file_content_encoding import FileContentEncoding
    from .file_content_patch import FileContentPatch
    from .file_content_patch_hunks_item import FileContentPatchHunksItem
    from .file_content_type import FileContentType
    from .file_diff import FileDiff
    from .file_node import FileNode
    from .file_node_type import FileNodeType
    from .file_part import FilePart
    from .file_part_source import FilePartSource, FilePartSource_File, FilePartSource_Resource, FilePartSource_Symbol
    from .file_part_source_text import FilePartSourceText
    from .file_part_type import FilePartType
    from .file_source import FileSource
    from .file_status import FileStatus
    from .file_write_response import FileWriteResponse
    from .find_files_request_dirs import FindFilesRequestDirs
    from .find_files_request_type import FindFilesRequestType
    from .find_text_response_item import FindTextResponseItem
    from .find_text_response_item_lines import FindTextResponseItemLines
    from .find_text_response_item_path import FindTextResponseItemPath
    from .find_text_response_item_submatches_item import FindTextResponseItemSubmatchesItem
    from .find_text_response_item_submatches_item_match import FindTextResponseItemSubmatchesItemMatch
    from .formatter_status import FormatterStatus
    from .git_commit import GitCommit
    from .git_commit_result import GitCommitResult
    from .git_delete_untracked_response import GitDeleteUntrackedResponse
    from .git_diff_response import GitDiffResponse
    from .git_discard_response import GitDiscardResponse
    from .git_file_status import GitFileStatus
    from .git_file_status_status import GitFileStatusStatus
    from .git_show_response import GitShowResponse
    from .git_stage_all_response import GitStageAllResponse
    from .git_stage_response import GitStageResponse
    from .git_status import GitStatus
    from .git_unstage_all_response import GitUnstageAllResponse
    from .git_unstage_response import GitUnstageResponse
    from .global_event import GlobalEvent
    from .global_health_response import GlobalHealthResponse
    from .keybinds_config import KeybindsConfig
    from .layout_config import LayoutConfig
    from .log_level import LogLevel
    from .lsp_document_change_response import LspDocumentChangeResponse
    from .lsp_document_close_response import LspDocumentCloseResponse
    from .lsp_document_open_response import LspDocumentOpenResponse
    from .lsp_document_save_response import LspDocumentSaveResponse
    from .lsp_status import LspStatus
    from .lsp_status_status import LspStatusStatus
    from .lsp_status_status_one import LspStatusStatusOne
    from .lsp_status_status_zero import LspStatusStatusZero
    from .mcp_add_request_config import McpAddRequestConfig, McpAddRequestConfig_Local, McpAddRequestConfig_Remote
    from .mcp_auth_remove_response import McpAuthRemoveResponse
    from .mcp_auth_start_response import McpAuthStartResponse
    from .mcp_local_config import McpLocalConfig
    from .mcp_o_auth_config import McpOAuthConfig
    from .mcp_remote_config import McpRemoteConfig
    from .mcp_remote_config_oauth import McpRemoteConfigOauth
    from .mcp_remote_config_transport import McpRemoteConfigTransport
    from .mcp_resource import McpResource
    from .mcp_status import (
        McpStatus,
        McpStatus_Connected,
        McpStatus_Disabled,
        McpStatus_Failed,
        McpStatus_NeedsAuth,
        McpStatus_NeedsClientRegistration,
    )
    from .mcp_status_connected import McpStatusConnected
    from .mcp_status_disabled import McpStatusDisabled
    from .mcp_status_failed import McpStatusFailed
    from .mcp_status_needs_auth import McpStatusNeedsAuth
    from .mcp_status_needs_client_registration import McpStatusNeedsClientRegistration
    from .message import Message, Message_Assistant, Message_User
    from .message_aborted_error import MessageAbortedError
    from .message_aborted_error_data import MessageAbortedErrorData
    from .message_output_length_error import MessageOutputLengthError
    from .message_output_length_error_data import MessageOutputLengthErrorData
    from .model import Model
    from .model_cost import ModelCost
    from .model_cost_cache import ModelCostCache
    from .not_found_error_body import NotFoundErrorBody
    from .not_found_error_body_data import NotFoundErrorBodyData
    from .not_found_error_body_name import NotFoundErrorBodyName
    from .o_auth import OAuth
    from .part import (
        Part,
        Part_Agent,
        Part_Compaction,
        Part_File,
        Part_Patch,
        Part_Reasoning,
        Part_RedactedReasoning,
        Part_Retry,
        Part_Snapshot,
        Part_StepFinish,
        Part_StepStart,
        Part_Subtask,
        Part_Text,
        Part_Tool,
    )
    from .part_subtask import PartSubtask
    from .patch_part import PatchPart
    from .path import Path
    from .permission_action import PermissionAction
    from .permission_action_config import PermissionActionConfig
    from .permission_config import PermissionConfig
    from .permission_config_original_keys import PermissionConfigOriginalKeys
    from .permission_object_config import PermissionObjectConfig
    from .permission_reply_request_reply import PermissionReplyRequestReply
    from .permission_request import PermissionRequest
    from .permission_request_tool import PermissionRequestTool
    from .permission_respond_request_response import PermissionRespondRequestResponse
    from .permission_rule import PermissionRule
    from .permission_rule_config import PermissionRuleConfig
    from .permission_ruleset import PermissionRuleset
    from .plan_approve_request_permission_mode import PlanApproveRequestPermissionMode
    from .plan_request import PlanRequest
    from .project import Project
    from .project_icon import ProjectIcon
    from .project_time import ProjectTime
    from .project_update_request_icon import ProjectUpdateRequestIcon
    from .project_vcs import ProjectVcs
    from .provider_auth_error import ProviderAuthError
    from .provider_auth_error_data import ProviderAuthErrorData
    from .provider_auth_response_value_item import ProviderAuthResponseValueItem
    from .provider_auth_response_value_item_type import ProviderAuthResponseValueItemType
    from .provider_config import ProviderConfig
    from .provider_list_response import ProviderListResponse
    from .provider_list_response_all_item import ProviderListResponseAllItem
    from .provider_list_response_all_item_models_value import ProviderListResponseAllItemModelsValue
    from .provider_list_response_all_item_models_value_cost import ProviderListResponseAllItemModelsValueCost
    from .provider_list_response_all_item_models_value_limit import ProviderListResponseAllItemModelsValueLimit
    from .provider_list_response_all_item_models_value_status import ProviderListResponseAllItemModelsValueStatus
    from .pty import Pty
    from .pty_status import PtyStatus
    from .pty_update_request_size import PtyUpdateRequestSize
    from .question_answer import QuestionAnswer
    from .question_info import QuestionInfo
    from .question_option import QuestionOption
    from .question_request import QuestionRequest
    from .question_request_tool import QuestionRequestTool
    from .range import Range
    from .range_end import RangeEnd
    from .range_start import RangeStart
    from .reasoning_part import ReasoningPart
    from .reasoning_part_time import ReasoningPartTime
    from .redacted_reasoning_part import RedactedReasoningPart
    from .redacted_reasoning_part_time import RedactedReasoningPartTime
    from .resource_source import ResourceSource
    from .retry_part import RetryPart
    from .retry_part_time import RetryPartTime
    from .server_config import ServerConfig
    from .session import Session
    from .session_command_request_permission_mode import SessionCommandRequestPermissionMode
    from .session_command_response import SessionCommandResponse
    from .session_fork import SessionFork
    from .session_message_response import SessionMessageResponse
    from .session_messages_response_item import SessionMessagesResponseItem
    from .session_permission_mode import SessionPermissionMode
    from .session_prompt_async_request_model import SessionPromptAsyncRequestModel
    from .session_prompt_async_request_parts_item import (
        SessionPromptAsyncRequestPartsItem,
        SessionPromptAsyncRequestPartsItem_Agent,
        SessionPromptAsyncRequestPartsItem_File,
        SessionPromptAsyncRequestPartsItem_Subtask,
        SessionPromptAsyncRequestPartsItem_Text,
    )
    from .session_prompt_async_request_parts_item_agent import SessionPromptAsyncRequestPartsItemAgent
    from .session_prompt_async_request_parts_item_file import SessionPromptAsyncRequestPartsItemFile
    from .session_prompt_async_request_parts_item_subtask import SessionPromptAsyncRequestPartsItemSubtask
    from .session_prompt_async_request_parts_item_text import SessionPromptAsyncRequestPartsItemText
    from .session_prompt_async_request_permission_mode import SessionPromptAsyncRequestPermissionMode
    from .session_prompt_request_model import SessionPromptRequestModel
    from .session_prompt_request_parts_item import (
        SessionPromptRequestPartsItem,
        SessionPromptRequestPartsItem_Agent,
        SessionPromptRequestPartsItem_File,
        SessionPromptRequestPartsItem_Subtask,
        SessionPromptRequestPartsItem_Text,
    )
    from .session_prompt_request_parts_item_agent import SessionPromptRequestPartsItemAgent
    from .session_prompt_request_parts_item_file import SessionPromptRequestPartsItemFile
    from .session_prompt_request_parts_item_subtask import SessionPromptRequestPartsItemSubtask
    from .session_prompt_request_parts_item_text import SessionPromptRequestPartsItemText
    from .session_prompt_request_permission_mode import SessionPromptRequestPermissionMode
    from .session_prompt_response import SessionPromptResponse
    from .session_revert import SessionRevert
    from .session_sdk import SessionSdk
    from .session_sdk_compaction_events_item import SessionSdkCompactionEventsItem
    from .session_sdk_compaction_events_item_trigger import SessionSdkCompactionEventsItemTrigger
    from .session_sdk_model_usage_value import SessionSdkModelUsageValue
    from .session_sdk_permission_denials_item import SessionSdkPermissionDenialsItem
    from .session_share import SessionShare
    from .session_shell_request_model import SessionShellRequestModel
    from .session_shell_request_permission_mode import SessionShellRequestPermissionMode
    from .session_status import SessionStatus, SessionStatus_Busy, SessionStatus_Idle, SessionStatus_Retry
    from .session_status_busy import SessionStatusBusy
    from .session_status_idle import SessionStatusIdle
    from .session_status_retry import SessionStatusRetry
    from .session_summary import SessionSummary
    from .session_time import SessionTime
    from .session_update_request_time import SessionUpdateRequestTime
    from .snapshot_part import SnapshotPart
    from .step_finish_part import StepFinishPart
    from .step_finish_part_tokens import StepFinishPartTokens
    from .step_finish_part_tokens_cache import StepFinishPartTokensCache
    from .step_start_part import StepStartPart
    from .symbol import Symbol
    from .symbol_location import SymbolLocation
    from .symbol_source import SymbolSource
    from .text_part import TextPart
    from .text_part_time import TextPartTime
    from .todo import Todo
    from .tool_part import ToolPart
    from .tool_state import ToolState, ToolState_Completed, ToolState_Error, ToolState_Pending, ToolState_Running
    from .tool_state_completed import ToolStateCompleted
    from .tool_state_completed_time import ToolStateCompletedTime
    from .tool_state_error import ToolStateError
    from .tool_state_error_time import ToolStateErrorTime
    from .tool_state_pending import ToolStatePending
    from .tool_state_running import ToolStateRunning
    from .tool_state_running_time import ToolStateRunningTime
    from .unknown_error import UnknownError
    from .unknown_error_data import UnknownErrorData
    from .user_message import UserMessage
    from .user_message_model import UserMessageModel
    from .user_message_permission_mode import UserMessagePermissionMode
    from .user_message_sdk import UserMessageSdk
    from .user_message_summary import UserMessageSummary
    from .user_message_time import UserMessageTime
    from .vcs_info import VcsInfo
    from .well_known_auth import WellKnownAuth
    from .worktree import Worktree
_dynamic_imports: typing.Dict[str, str] = {
    "AgentConfig": ".agent_config",
    "AgentConfigMode": ".agent_config_mode",
    "AgentPart": ".agent_part",
    "AgentPartSource": ".agent_part_source",
    "ApiAuth": ".api_auth",
    "ApiError": ".api_error",
    "ApiErrorData": ".api_error_data",
    "ApiErrorName": ".api_error_name",
    "AppLogRequestLevel": ".app_log_request_level",
    "AppPermissionModesResponseItem": ".app_permission_modes_response_item",
    "AssistantMessage": ".assistant_message",
    "AssistantMessageError": ".assistant_message_error",
    "AssistantMessageError_ApiError": ".assistant_message_error",
    "AssistantMessageError_MessageAbortedError": ".assistant_message_error",
    "AssistantMessageError_MessageOutputLengthError": ".assistant_message_error",
    "AssistantMessageError_ProviderAuthError": ".assistant_message_error",
    "AssistantMessageError_UnknownError": ".assistant_message_error",
    "AssistantMessagePath": ".assistant_message_path",
    "AssistantMessagePermissionMode": ".assistant_message_permission_mode",
    "AssistantMessageRole": ".assistant_message_role",
    "AssistantMessageSdk": ".assistant_message_sdk",
    "AssistantMessageTime": ".assistant_message_time",
    "AssistantMessageTokens": ".assistant_message_tokens",
    "AssistantMessageTokensCache": ".assistant_message_tokens_cache",
    "Auth": ".auth",
    "Auth_Api": ".auth",
    "Auth_Oauth": ".auth",
    "Auth_Wellknown": ".auth",
    "BadRequestErrorBody": ".bad_request_error_body",
    "Command": ".command",
    "CompactionPart": ".compaction_part",
    "CompletionItem": ".completion_item",
    "CompletionItemDocumentation": ".completion_item_documentation",
    "CompletionItemDocumentationKind": ".completion_item_documentation_kind",
    "CompletionItemTextEdit": ".completion_item_text_edit",
    "CompletionList": ".completion_list",
    "Config": ".config",
    "ConfigAgent": ".config_agent",
    "ConfigAutoupdate": ".config_autoupdate",
    "ConfigAutoupdateOne": ".config_autoupdate_one",
    "ConfigCommandValue": ".config_command_value",
    "ConfigCompaction": ".config_compaction",
    "ConfigEnterprise": ".config_enterprise",
    "ConfigExperimental": ".config_experimental",
    "ConfigExperimentalHook": ".config_experimental_hook",
    "ConfigExperimentalHookFileEditedValueItem": ".config_experimental_hook_file_edited_value_item",
    "ConfigExperimentalHookSessionCompletedItem": ".config_experimental_hook_session_completed_item",
    "ConfigFormatter": ".config_formatter",
    "ConfigFormatterOneValue": ".config_formatter_one_value",
    "ConfigLsp": ".config_lsp",
    "ConfigLspOneValue": ".config_lsp_one_value",
    "ConfigLspOneValueCommand": ".config_lsp_one_value_command",
    "ConfigLspOneValueZero": ".config_lsp_one_value_zero",
    "ConfigMcpValue": ".config_mcp_value",
    "ConfigMcpValueEnabled": ".config_mcp_value_enabled",
    "ConfigMcpValueZero": ".config_mcp_value_zero",
    "ConfigMcpValueZero_Local": ".config_mcp_value_zero",
    "ConfigMcpValueZero_Remote": ".config_mcp_value_zero",
    "ConfigMode": ".config_mode",
    "ConfigModelsResponse": ".config_models_response",
    "ConfigProvidersResponse": ".config_providers_response",
    "ConfigProvidersResponseProvidersItem": ".config_providers_response_providers_item",
    "ConfigProvidersResponseProvidersItemModelsValue": ".config_providers_response_providers_item_models_value",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilities": ".config_providers_response_providers_item_models_value_capabilities",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInput": ".config_providers_response_providers_item_models_value_capabilities_input",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleaved": ".config_providers_response_providers_item_models_value_capabilities_interleaved",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedField": ".config_providers_response_providers_item_models_value_capabilities_interleaved_field",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedFieldField": ".config_providers_response_providers_item_models_value_capabilities_interleaved_field_field",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesOutput": ".config_providers_response_providers_item_models_value_capabilities_output",
    "ConfigProvidersResponseProvidersItemModelsValueCost": ".config_providers_response_providers_item_models_value_cost",
    "ConfigProvidersResponseProvidersItemModelsValueCostCache": ".config_providers_response_providers_item_models_value_cost_cache",
    "ConfigProvidersResponseProvidersItemModelsValueLimit": ".config_providers_response_providers_item_models_value_limit",
    "ConfigProvidersResponseProvidersItemModelsValueStatus": ".config_providers_response_providers_item_models_value_status",
    "ConfigProvidersResponseProvidersItemSource": ".config_providers_response_providers_item_source",
    "ConfigShare": ".config_share",
    "ConfigTui": ".config_tui",
    "ConfigTuiDiffStyle": ".config_tui_diff_style",
    "ConfigTuiScrollAcceleration": ".config_tui_scroll_acceleration",
    "ConfigWatcher": ".config_watcher",
    "Event": ".event",
    "EventCommandExecuted": ".event_command_executed",
    "EventCommandExecutedProperties": ".event_command_executed_properties",
    "EventFileEdited": ".event_file_edited",
    "EventFileEditedProperties": ".event_file_edited_properties",
    "EventFileWatcherUpdated": ".event_file_watcher_updated",
    "EventFileWatcherUpdatedProperties": ".event_file_watcher_updated_properties",
    "EventFileWatcherUpdatedPropertiesEvent": ".event_file_watcher_updated_properties_event",
    "EventFileWatcherUpdatedPropertiesEventOne": ".event_file_watcher_updated_properties_event_one",
    "EventFileWatcherUpdatedPropertiesEventTwo": ".event_file_watcher_updated_properties_event_two",
    "EventFileWatcherUpdatedPropertiesEventZero": ".event_file_watcher_updated_properties_event_zero",
    "EventGitStatusUpdated": ".event_git_status_updated",
    "EventGlobalDisposed": ".event_global_disposed",
    "EventGlobalDisposedProperties": ".event_global_disposed_properties",
    "EventInstallationUpdateAvailable": ".event_installation_update_available",
    "EventInstallationUpdateAvailableProperties": ".event_installation_update_available_properties",
    "EventInstallationUpdated": ".event_installation_updated",
    "EventInstallationUpdatedProperties": ".event_installation_updated_properties",
    "EventLspClientDiagnostics": ".event_lsp_client_diagnostics",
    "EventLspClientDiagnosticsProperties": ".event_lsp_client_diagnostics_properties",
    "EventLspUpdated": ".event_lsp_updated",
    "EventLspUpdatedProperties": ".event_lsp_updated_properties",
    "EventMcpToolsChanged": ".event_mcp_tools_changed",
    "EventMcpToolsChangedProperties": ".event_mcp_tools_changed_properties",
    "EventMessagePartRemoved": ".event_message_part_removed",
    "EventMessagePartRemovedProperties": ".event_message_part_removed_properties",
    "EventMessagePartUpdated": ".event_message_part_updated",
    "EventMessagePartUpdatedProperties": ".event_message_part_updated_properties",
    "EventMessageRemoved": ".event_message_removed",
    "EventMessageRemovedProperties": ".event_message_removed_properties",
    "EventMessageUpdated": ".event_message_updated",
    "EventMessageUpdatedProperties": ".event_message_updated_properties",
    "EventModelsUpdated": ".event_models_updated",
    "EventModelsUpdatedProperties": ".event_models_updated_properties",
    "EventPermissionAsked": ".event_permission_asked",
    "EventPermissionReplied": ".event_permission_replied",
    "EventPermissionRepliedProperties": ".event_permission_replied_properties",
    "EventPermissionRepliedPropertiesReply": ".event_permission_replied_properties_reply",
    "EventPlanAsked": ".event_plan_asked",
    "EventPlanRejected": ".event_plan_rejected",
    "EventPlanRejectedProperties": ".event_plan_rejected_properties",
    "EventPlanReplied": ".event_plan_replied",
    "EventPlanRepliedProperties": ".event_plan_replied_properties",
    "EventPlanRepliedPropertiesPermissionMode": ".event_plan_replied_properties_permission_mode",
    "EventProjectUpdated": ".event_project_updated",
    "EventPtyCreated": ".event_pty_created",
    "EventPtyCreatedProperties": ".event_pty_created_properties",
    "EventPtyDeleted": ".event_pty_deleted",
    "EventPtyDeletedProperties": ".event_pty_deleted_properties",
    "EventPtyExited": ".event_pty_exited",
    "EventPtyExitedProperties": ".event_pty_exited_properties",
    "EventPtyUpdated": ".event_pty_updated",
    "EventPtyUpdatedProperties": ".event_pty_updated_properties",
    "EventQuestionAsked": ".event_question_asked",
    "EventQuestionRejected": ".event_question_rejected",
    "EventQuestionRejectedProperties": ".event_question_rejected_properties",
    "EventQuestionReplied": ".event_question_replied",
    "EventQuestionRepliedProperties": ".event_question_replied_properties",
    "EventSdkCompleted": ".event_sdk_completed",
    "EventSdkCompletedProperties": ".event_sdk_completed_properties",
    "EventSdkError": ".event_sdk_error",
    "EventSdkErrorProperties": ".event_sdk_error_properties",
    "EventSdkStarted": ".event_sdk_started",
    "EventSdkStartedProperties": ".event_sdk_started_properties",
    "EventServerConnected": ".event_server_connected",
    "EventServerConnectedProperties": ".event_server_connected_properties",
    "EventServerInstanceDisposed": ".event_server_instance_disposed",
    "EventServerInstanceDisposedProperties": ".event_server_instance_disposed_properties",
    "EventSessionCreated": ".event_session_created",
    "EventSessionCreatedProperties": ".event_session_created_properties",
    "EventSessionDeleted": ".event_session_deleted",
    "EventSessionDeletedProperties": ".event_session_deleted_properties",
    "EventSessionDiff": ".event_session_diff",
    "EventSessionDiffProperties": ".event_session_diff_properties",
    "EventSessionError": ".event_session_error",
    "EventSessionErrorProperties": ".event_session_error_properties",
    "EventSessionErrorPropertiesError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_ApiError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_MessageAbortedError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_MessageOutputLengthError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_ProviderAuthError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_UnknownError": ".event_session_error_properties_error",
    "EventSessionIdle": ".event_session_idle",
    "EventSessionIdleProperties": ".event_session_idle_properties",
    "EventSessionStatus": ".event_session_status",
    "EventSessionStatusProperties": ".event_session_status_properties",
    "EventSessionUpdated": ".event_session_updated",
    "EventSessionUpdatedProperties": ".event_session_updated_properties",
    "EventToastShow": ".event_toast_show",
    "EventToastShowProperties": ".event_toast_show_properties",
    "EventToastShowPropertiesVariant": ".event_toast_show_properties_variant",
    "EventTodoUpdated": ".event_todo_updated",
    "EventTodoUpdatedProperties": ".event_todo_updated_properties",
    "EventVcsBranchUpdated": ".event_vcs_branch_updated",
    "EventVcsBranchUpdatedProperties": ".event_vcs_branch_updated_properties",
    "Event_CommandExecuted": ".event",
    "Event_FileEdited": ".event",
    "Event_FileWatcherUpdated": ".event",
    "Event_GitStatusUpdated": ".event",
    "Event_GlobalDisposed": ".event",
    "Event_InstallationUpdateAvailable": ".event",
    "Event_InstallationUpdated": ".event",
    "Event_LspClientDiagnostics": ".event",
    "Event_LspUpdated": ".event",
    "Event_McpToolsChanged": ".event",
    "Event_MessagePartRemoved": ".event",
    "Event_MessagePartUpdated": ".event",
    "Event_MessageRemoved": ".event",
    "Event_MessageUpdated": ".event",
    "Event_ModelsUpdated": ".event",
    "Event_PermissionAsked": ".event",
    "Event_PermissionReplied": ".event",
    "Event_PlanAsked": ".event",
    "Event_PlanRejected": ".event",
    "Event_PlanReplied": ".event",
    "Event_ProjectUpdated": ".event",
    "Event_PtyCreated": ".event",
    "Event_PtyDeleted": ".event",
    "Event_PtyExited": ".event",
    "Event_PtyUpdated": ".event",
    "Event_QuestionAsked": ".event",
    "Event_QuestionRejected": ".event",
    "Event_QuestionReplied": ".event",
    "Event_SdkCompleted": ".event",
    "Event_SdkError": ".event",
    "Event_SdkStarted": ".event",
    "Event_ServerConnected": ".event",
    "Event_ServerInstanceDisposed": ".event",
    "Event_SessionCreated": ".event",
    "Event_SessionDeleted": ".event",
    "Event_SessionDiff": ".event",
    "Event_SessionError": ".event",
    "Event_SessionIdle": ".event",
    "Event_SessionStatus": ".event",
    "Event_SessionUpdated": ".event",
    "Event_ToastShow": ".event",
    "Event_TodoUpdated": ".event",
    "Event_VcsBranchUpdated": ".event",
    "File": ".file",
    "FileContent": ".file_content",
    "FileContentEncoding": ".file_content_encoding",
    "FileContentPatch": ".file_content_patch",
    "FileContentPatchHunksItem": ".file_content_patch_hunks_item",
    "FileContentType": ".file_content_type",
    "FileDiff": ".file_diff",
    "FileNode": ".file_node",
    "FileNodeType": ".file_node_type",
    "FilePart": ".file_part",
    "FilePartSource": ".file_part_source",
    "FilePartSourceText": ".file_part_source_text",
    "FilePartSource_File": ".file_part_source",
    "FilePartSource_Resource": ".file_part_source",
    "FilePartSource_Symbol": ".file_part_source",
    "FilePartType": ".file_part_type",
    "FileSource": ".file_source",
    "FileStatus": ".file_status",
    "FileWriteResponse": ".file_write_response",
    "FindFilesRequestDirs": ".find_files_request_dirs",
    "FindFilesRequestType": ".find_files_request_type",
    "FindTextResponseItem": ".find_text_response_item",
    "FindTextResponseItemLines": ".find_text_response_item_lines",
    "FindTextResponseItemPath": ".find_text_response_item_path",
    "FindTextResponseItemSubmatchesItem": ".find_text_response_item_submatches_item",
    "FindTextResponseItemSubmatchesItemMatch": ".find_text_response_item_submatches_item_match",
    "FormatterStatus": ".formatter_status",
    "GitCommit": ".git_commit",
    "GitCommitResult": ".git_commit_result",
    "GitDeleteUntrackedResponse": ".git_delete_untracked_response",
    "GitDiffResponse": ".git_diff_response",
    "GitDiscardResponse": ".git_discard_response",
    "GitFileStatus": ".git_file_status",
    "GitFileStatusStatus": ".git_file_status_status",
    "GitShowResponse": ".git_show_response",
    "GitStageAllResponse": ".git_stage_all_response",
    "GitStageResponse": ".git_stage_response",
    "GitStatus": ".git_status",
    "GitUnstageAllResponse": ".git_unstage_all_response",
    "GitUnstageResponse": ".git_unstage_response",
    "GlobalEvent": ".global_event",
    "GlobalHealthResponse": ".global_health_response",
    "KeybindsConfig": ".keybinds_config",
    "LayoutConfig": ".layout_config",
    "LogLevel": ".log_level",
    "LspDocumentChangeResponse": ".lsp_document_change_response",
    "LspDocumentCloseResponse": ".lsp_document_close_response",
    "LspDocumentOpenResponse": ".lsp_document_open_response",
    "LspDocumentSaveResponse": ".lsp_document_save_response",
    "LspStatus": ".lsp_status",
    "LspStatusStatus": ".lsp_status_status",
    "LspStatusStatusOne": ".lsp_status_status_one",
    "LspStatusStatusZero": ".lsp_status_status_zero",
    "McpAddRequestConfig": ".mcp_add_request_config",
    "McpAddRequestConfig_Local": ".mcp_add_request_config",
    "McpAddRequestConfig_Remote": ".mcp_add_request_config",
    "McpAuthRemoveResponse": ".mcp_auth_remove_response",
    "McpAuthStartResponse": ".mcp_auth_start_response",
    "McpLocalConfig": ".mcp_local_config",
    "McpOAuthConfig": ".mcp_o_auth_config",
    "McpRemoteConfig": ".mcp_remote_config",
    "McpRemoteConfigOauth": ".mcp_remote_config_oauth",
    "McpRemoteConfigTransport": ".mcp_remote_config_transport",
    "McpResource": ".mcp_resource",
    "McpStatus": ".mcp_status",
    "McpStatusConnected": ".mcp_status_connected",
    "McpStatusDisabled": ".mcp_status_disabled",
    "McpStatusFailed": ".mcp_status_failed",
    "McpStatusNeedsAuth": ".mcp_status_needs_auth",
    "McpStatusNeedsClientRegistration": ".mcp_status_needs_client_registration",
    "McpStatus_Connected": ".mcp_status",
    "McpStatus_Disabled": ".mcp_status",
    "McpStatus_Failed": ".mcp_status",
    "McpStatus_NeedsAuth": ".mcp_status",
    "McpStatus_NeedsClientRegistration": ".mcp_status",
    "Message": ".message",
    "MessageAbortedError": ".message_aborted_error",
    "MessageAbortedErrorData": ".message_aborted_error_data",
    "MessageOutputLengthError": ".message_output_length_error",
    "MessageOutputLengthErrorData": ".message_output_length_error_data",
    "Message_Assistant": ".message",
    "Message_User": ".message",
    "Model": ".model",
    "ModelCost": ".model_cost",
    "ModelCostCache": ".model_cost_cache",
    "NotFoundErrorBody": ".not_found_error_body",
    "NotFoundErrorBodyData": ".not_found_error_body_data",
    "NotFoundErrorBodyName": ".not_found_error_body_name",
    "OAuth": ".o_auth",
    "Part": ".part",
    "PartSubtask": ".part_subtask",
    "Part_Agent": ".part",
    "Part_Compaction": ".part",
    "Part_File": ".part",
    "Part_Patch": ".part",
    "Part_Reasoning": ".part",
    "Part_RedactedReasoning": ".part",
    "Part_Retry": ".part",
    "Part_Snapshot": ".part",
    "Part_StepFinish": ".part",
    "Part_StepStart": ".part",
    "Part_Subtask": ".part",
    "Part_Text": ".part",
    "Part_Tool": ".part",
    "PatchPart": ".patch_part",
    "Path": ".path",
    "PermissionAction": ".permission_action",
    "PermissionActionConfig": ".permission_action_config",
    "PermissionConfig": ".permission_config",
    "PermissionConfigOriginalKeys": ".permission_config_original_keys",
    "PermissionObjectConfig": ".permission_object_config",
    "PermissionReplyRequestReply": ".permission_reply_request_reply",
    "PermissionRequest": ".permission_request",
    "PermissionRequestTool": ".permission_request_tool",
    "PermissionRespondRequestResponse": ".permission_respond_request_response",
    "PermissionRule": ".permission_rule",
    "PermissionRuleConfig": ".permission_rule_config",
    "PermissionRuleset": ".permission_ruleset",
    "PlanApproveRequestPermissionMode": ".plan_approve_request_permission_mode",
    "PlanRequest": ".plan_request",
    "Project": ".project",
    "ProjectIcon": ".project_icon",
    "ProjectTime": ".project_time",
    "ProjectUpdateRequestIcon": ".project_update_request_icon",
    "ProjectVcs": ".project_vcs",
    "ProviderAuthError": ".provider_auth_error",
    "ProviderAuthErrorData": ".provider_auth_error_data",
    "ProviderAuthResponseValueItem": ".provider_auth_response_value_item",
    "ProviderAuthResponseValueItemType": ".provider_auth_response_value_item_type",
    "ProviderConfig": ".provider_config",
    "ProviderListResponse": ".provider_list_response",
    "ProviderListResponseAllItem": ".provider_list_response_all_item",
    "ProviderListResponseAllItemModelsValue": ".provider_list_response_all_item_models_value",
    "ProviderListResponseAllItemModelsValueCost": ".provider_list_response_all_item_models_value_cost",
    "ProviderListResponseAllItemModelsValueLimit": ".provider_list_response_all_item_models_value_limit",
    "ProviderListResponseAllItemModelsValueStatus": ".provider_list_response_all_item_models_value_status",
    "Pty": ".pty",
    "PtyStatus": ".pty_status",
    "PtyUpdateRequestSize": ".pty_update_request_size",
    "QuestionAnswer": ".question_answer",
    "QuestionInfo": ".question_info",
    "QuestionOption": ".question_option",
    "QuestionRequest": ".question_request",
    "QuestionRequestTool": ".question_request_tool",
    "Range": ".range",
    "RangeEnd": ".range_end",
    "RangeStart": ".range_start",
    "ReasoningPart": ".reasoning_part",
    "ReasoningPartTime": ".reasoning_part_time",
    "RedactedReasoningPart": ".redacted_reasoning_part",
    "RedactedReasoningPartTime": ".redacted_reasoning_part_time",
    "ResourceSource": ".resource_source",
    "RetryPart": ".retry_part",
    "RetryPartTime": ".retry_part_time",
    "ServerConfig": ".server_config",
    "Session": ".session",
    "SessionCommandRequestPermissionMode": ".session_command_request_permission_mode",
    "SessionCommandResponse": ".session_command_response",
    "SessionFork": ".session_fork",
    "SessionMessageResponse": ".session_message_response",
    "SessionMessagesResponseItem": ".session_messages_response_item",
    "SessionPermissionMode": ".session_permission_mode",
    "SessionPromptAsyncRequestModel": ".session_prompt_async_request_model",
    "SessionPromptAsyncRequestPartsItem": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPartsItemAgent": ".session_prompt_async_request_parts_item_agent",
    "SessionPromptAsyncRequestPartsItemFile": ".session_prompt_async_request_parts_item_file",
    "SessionPromptAsyncRequestPartsItemSubtask": ".session_prompt_async_request_parts_item_subtask",
    "SessionPromptAsyncRequestPartsItemText": ".session_prompt_async_request_parts_item_text",
    "SessionPromptAsyncRequestPartsItem_Agent": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPartsItem_File": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPartsItem_Subtask": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPartsItem_Text": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPermissionMode": ".session_prompt_async_request_permission_mode",
    "SessionPromptRequestModel": ".session_prompt_request_model",
    "SessionPromptRequestPartsItem": ".session_prompt_request_parts_item",
    "SessionPromptRequestPartsItemAgent": ".session_prompt_request_parts_item_agent",
    "SessionPromptRequestPartsItemFile": ".session_prompt_request_parts_item_file",
    "SessionPromptRequestPartsItemSubtask": ".session_prompt_request_parts_item_subtask",
    "SessionPromptRequestPartsItemText": ".session_prompt_request_parts_item_text",
    "SessionPromptRequestPartsItem_Agent": ".session_prompt_request_parts_item",
    "SessionPromptRequestPartsItem_File": ".session_prompt_request_parts_item",
    "SessionPromptRequestPartsItem_Subtask": ".session_prompt_request_parts_item",
    "SessionPromptRequestPartsItem_Text": ".session_prompt_request_parts_item",
    "SessionPromptRequestPermissionMode": ".session_prompt_request_permission_mode",
    "SessionPromptResponse": ".session_prompt_response",
    "SessionRevert": ".session_revert",
    "SessionSdk": ".session_sdk",
    "SessionSdkCompactionEventsItem": ".session_sdk_compaction_events_item",
    "SessionSdkCompactionEventsItemTrigger": ".session_sdk_compaction_events_item_trigger",
    "SessionSdkModelUsageValue": ".session_sdk_model_usage_value",
    "SessionSdkPermissionDenialsItem": ".session_sdk_permission_denials_item",
    "SessionShare": ".session_share",
    "SessionShellRequestModel": ".session_shell_request_model",
    "SessionShellRequestPermissionMode": ".session_shell_request_permission_mode",
    "SessionStatus": ".session_status",
    "SessionStatusBusy": ".session_status_busy",
    "SessionStatusIdle": ".session_status_idle",
    "SessionStatusRetry": ".session_status_retry",
    "SessionStatus_Busy": ".session_status",
    "SessionStatus_Idle": ".session_status",
    "SessionStatus_Retry": ".session_status",
    "SessionSummary": ".session_summary",
    "SessionTime": ".session_time",
    "SessionUpdateRequestTime": ".session_update_request_time",
    "SnapshotPart": ".snapshot_part",
    "StepFinishPart": ".step_finish_part",
    "StepFinishPartTokens": ".step_finish_part_tokens",
    "StepFinishPartTokensCache": ".step_finish_part_tokens_cache",
    "StepStartPart": ".step_start_part",
    "Symbol": ".symbol",
    "SymbolLocation": ".symbol_location",
    "SymbolSource": ".symbol_source",
    "TextPart": ".text_part",
    "TextPartTime": ".text_part_time",
    "Todo": ".todo",
    "ToolPart": ".tool_part",
    "ToolState": ".tool_state",
    "ToolStateCompleted": ".tool_state_completed",
    "ToolStateCompletedTime": ".tool_state_completed_time",
    "ToolStateError": ".tool_state_error",
    "ToolStateErrorTime": ".tool_state_error_time",
    "ToolStatePending": ".tool_state_pending",
    "ToolStateRunning": ".tool_state_running",
    "ToolStateRunningTime": ".tool_state_running_time",
    "ToolState_Completed": ".tool_state",
    "ToolState_Error": ".tool_state",
    "ToolState_Pending": ".tool_state",
    "ToolState_Running": ".tool_state",
    "UnknownError": ".unknown_error",
    "UnknownErrorData": ".unknown_error_data",
    "UserMessage": ".user_message",
    "UserMessageModel": ".user_message_model",
    "UserMessagePermissionMode": ".user_message_permission_mode",
    "UserMessageSdk": ".user_message_sdk",
    "UserMessageSummary": ".user_message_summary",
    "UserMessageTime": ".user_message_time",
    "VcsInfo": ".vcs_info",
    "WellKnownAuth": ".well_known_auth",
    "Worktree": ".worktree",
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
    "AgentConfig",
    "AgentConfigMode",
    "AgentPart",
    "AgentPartSource",
    "ApiAuth",
    "ApiError",
    "ApiErrorData",
    "ApiErrorName",
    "AppLogRequestLevel",
    "AppPermissionModesResponseItem",
    "AssistantMessage",
    "AssistantMessageError",
    "AssistantMessageError_ApiError",
    "AssistantMessageError_MessageAbortedError",
    "AssistantMessageError_MessageOutputLengthError",
    "AssistantMessageError_ProviderAuthError",
    "AssistantMessageError_UnknownError",
    "AssistantMessagePath",
    "AssistantMessagePermissionMode",
    "AssistantMessageRole",
    "AssistantMessageSdk",
    "AssistantMessageTime",
    "AssistantMessageTokens",
    "AssistantMessageTokensCache",
    "Auth",
    "Auth_Api",
    "Auth_Oauth",
    "Auth_Wellknown",
    "BadRequestErrorBody",
    "Command",
    "CompactionPart",
    "CompletionItem",
    "CompletionItemDocumentation",
    "CompletionItemDocumentationKind",
    "CompletionItemTextEdit",
    "CompletionList",
    "Config",
    "ConfigAgent",
    "ConfigAutoupdate",
    "ConfigAutoupdateOne",
    "ConfigCommandValue",
    "ConfigCompaction",
    "ConfigEnterprise",
    "ConfigExperimental",
    "ConfigExperimentalHook",
    "ConfigExperimentalHookFileEditedValueItem",
    "ConfigExperimentalHookSessionCompletedItem",
    "ConfigFormatter",
    "ConfigFormatterOneValue",
    "ConfigLsp",
    "ConfigLspOneValue",
    "ConfigLspOneValueCommand",
    "ConfigLspOneValueZero",
    "ConfigMcpValue",
    "ConfigMcpValueEnabled",
    "ConfigMcpValueZero",
    "ConfigMcpValueZero_Local",
    "ConfigMcpValueZero_Remote",
    "ConfigMode",
    "ConfigModelsResponse",
    "ConfigProvidersResponse",
    "ConfigProvidersResponseProvidersItem",
    "ConfigProvidersResponseProvidersItemModelsValue",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilities",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInput",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleaved",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedField",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesInterleavedFieldField",
    "ConfigProvidersResponseProvidersItemModelsValueCapabilitiesOutput",
    "ConfigProvidersResponseProvidersItemModelsValueCost",
    "ConfigProvidersResponseProvidersItemModelsValueCostCache",
    "ConfigProvidersResponseProvidersItemModelsValueLimit",
    "ConfigProvidersResponseProvidersItemModelsValueStatus",
    "ConfigProvidersResponseProvidersItemSource",
    "ConfigShare",
    "ConfigTui",
    "ConfigTuiDiffStyle",
    "ConfigTuiScrollAcceleration",
    "ConfigWatcher",
    "Event",
    "EventCommandExecuted",
    "EventCommandExecutedProperties",
    "EventFileEdited",
    "EventFileEditedProperties",
    "EventFileWatcherUpdated",
    "EventFileWatcherUpdatedProperties",
    "EventFileWatcherUpdatedPropertiesEvent",
    "EventFileWatcherUpdatedPropertiesEventOne",
    "EventFileWatcherUpdatedPropertiesEventTwo",
    "EventFileWatcherUpdatedPropertiesEventZero",
    "EventGitStatusUpdated",
    "EventGlobalDisposed",
    "EventGlobalDisposedProperties",
    "EventInstallationUpdateAvailable",
    "EventInstallationUpdateAvailableProperties",
    "EventInstallationUpdated",
    "EventInstallationUpdatedProperties",
    "EventLspClientDiagnostics",
    "EventLspClientDiagnosticsProperties",
    "EventLspUpdated",
    "EventLspUpdatedProperties",
    "EventMcpToolsChanged",
    "EventMcpToolsChangedProperties",
    "EventMessagePartRemoved",
    "EventMessagePartRemovedProperties",
    "EventMessagePartUpdated",
    "EventMessagePartUpdatedProperties",
    "EventMessageRemoved",
    "EventMessageRemovedProperties",
    "EventMessageUpdated",
    "EventMessageUpdatedProperties",
    "EventModelsUpdated",
    "EventModelsUpdatedProperties",
    "EventPermissionAsked",
    "EventPermissionReplied",
    "EventPermissionRepliedProperties",
    "EventPermissionRepliedPropertiesReply",
    "EventPlanAsked",
    "EventPlanRejected",
    "EventPlanRejectedProperties",
    "EventPlanReplied",
    "EventPlanRepliedProperties",
    "EventPlanRepliedPropertiesPermissionMode",
    "EventProjectUpdated",
    "EventPtyCreated",
    "EventPtyCreatedProperties",
    "EventPtyDeleted",
    "EventPtyDeletedProperties",
    "EventPtyExited",
    "EventPtyExitedProperties",
    "EventPtyUpdated",
    "EventPtyUpdatedProperties",
    "EventQuestionAsked",
    "EventQuestionRejected",
    "EventQuestionRejectedProperties",
    "EventQuestionReplied",
    "EventQuestionRepliedProperties",
    "EventSdkCompleted",
    "EventSdkCompletedProperties",
    "EventSdkError",
    "EventSdkErrorProperties",
    "EventSdkStarted",
    "EventSdkStartedProperties",
    "EventServerConnected",
    "EventServerConnectedProperties",
    "EventServerInstanceDisposed",
    "EventServerInstanceDisposedProperties",
    "EventSessionCreated",
    "EventSessionCreatedProperties",
    "EventSessionDeleted",
    "EventSessionDeletedProperties",
    "EventSessionDiff",
    "EventSessionDiffProperties",
    "EventSessionError",
    "EventSessionErrorProperties",
    "EventSessionErrorPropertiesError",
    "EventSessionErrorPropertiesError_ApiError",
    "EventSessionErrorPropertiesError_MessageAbortedError",
    "EventSessionErrorPropertiesError_MessageOutputLengthError",
    "EventSessionErrorPropertiesError_ProviderAuthError",
    "EventSessionErrorPropertiesError_UnknownError",
    "EventSessionIdle",
    "EventSessionIdleProperties",
    "EventSessionStatus",
    "EventSessionStatusProperties",
    "EventSessionUpdated",
    "EventSessionUpdatedProperties",
    "EventToastShow",
    "EventToastShowProperties",
    "EventToastShowPropertiesVariant",
    "EventTodoUpdated",
    "EventTodoUpdatedProperties",
    "EventVcsBranchUpdated",
    "EventVcsBranchUpdatedProperties",
    "Event_CommandExecuted",
    "Event_FileEdited",
    "Event_FileWatcherUpdated",
    "Event_GitStatusUpdated",
    "Event_GlobalDisposed",
    "Event_InstallationUpdateAvailable",
    "Event_InstallationUpdated",
    "Event_LspClientDiagnostics",
    "Event_LspUpdated",
    "Event_McpToolsChanged",
    "Event_MessagePartRemoved",
    "Event_MessagePartUpdated",
    "Event_MessageRemoved",
    "Event_MessageUpdated",
    "Event_ModelsUpdated",
    "Event_PermissionAsked",
    "Event_PermissionReplied",
    "Event_PlanAsked",
    "Event_PlanRejected",
    "Event_PlanReplied",
    "Event_ProjectUpdated",
    "Event_PtyCreated",
    "Event_PtyDeleted",
    "Event_PtyExited",
    "Event_PtyUpdated",
    "Event_QuestionAsked",
    "Event_QuestionRejected",
    "Event_QuestionReplied",
    "Event_SdkCompleted",
    "Event_SdkError",
    "Event_SdkStarted",
    "Event_ServerConnected",
    "Event_ServerInstanceDisposed",
    "Event_SessionCreated",
    "Event_SessionDeleted",
    "Event_SessionDiff",
    "Event_SessionError",
    "Event_SessionIdle",
    "Event_SessionStatus",
    "Event_SessionUpdated",
    "Event_ToastShow",
    "Event_TodoUpdated",
    "Event_VcsBranchUpdated",
    "File",
    "FileContent",
    "FileContentEncoding",
    "FileContentPatch",
    "FileContentPatchHunksItem",
    "FileContentType",
    "FileDiff",
    "FileNode",
    "FileNodeType",
    "FilePart",
    "FilePartSource",
    "FilePartSourceText",
    "FilePartSource_File",
    "FilePartSource_Resource",
    "FilePartSource_Symbol",
    "FilePartType",
    "FileSource",
    "FileStatus",
    "FileWriteResponse",
    "FindFilesRequestDirs",
    "FindFilesRequestType",
    "FindTextResponseItem",
    "FindTextResponseItemLines",
    "FindTextResponseItemPath",
    "FindTextResponseItemSubmatchesItem",
    "FindTextResponseItemSubmatchesItemMatch",
    "FormatterStatus",
    "GitCommit",
    "GitCommitResult",
    "GitDeleteUntrackedResponse",
    "GitDiffResponse",
    "GitDiscardResponse",
    "GitFileStatus",
    "GitFileStatusStatus",
    "GitShowResponse",
    "GitStageAllResponse",
    "GitStageResponse",
    "GitStatus",
    "GitUnstageAllResponse",
    "GitUnstageResponse",
    "GlobalEvent",
    "GlobalHealthResponse",
    "KeybindsConfig",
    "LayoutConfig",
    "LogLevel",
    "LspDocumentChangeResponse",
    "LspDocumentCloseResponse",
    "LspDocumentOpenResponse",
    "LspDocumentSaveResponse",
    "LspStatus",
    "LspStatusStatus",
    "LspStatusStatusOne",
    "LspStatusStatusZero",
    "McpAddRequestConfig",
    "McpAddRequestConfig_Local",
    "McpAddRequestConfig_Remote",
    "McpAuthRemoveResponse",
    "McpAuthStartResponse",
    "McpLocalConfig",
    "McpOAuthConfig",
    "McpRemoteConfig",
    "McpRemoteConfigOauth",
    "McpRemoteConfigTransport",
    "McpResource",
    "McpStatus",
    "McpStatusConnected",
    "McpStatusDisabled",
    "McpStatusFailed",
    "McpStatusNeedsAuth",
    "McpStatusNeedsClientRegistration",
    "McpStatus_Connected",
    "McpStatus_Disabled",
    "McpStatus_Failed",
    "McpStatus_NeedsAuth",
    "McpStatus_NeedsClientRegistration",
    "Message",
    "MessageAbortedError",
    "MessageAbortedErrorData",
    "MessageOutputLengthError",
    "MessageOutputLengthErrorData",
    "Message_Assistant",
    "Message_User",
    "Model",
    "ModelCost",
    "ModelCostCache",
    "NotFoundErrorBody",
    "NotFoundErrorBodyData",
    "NotFoundErrorBodyName",
    "OAuth",
    "Part",
    "PartSubtask",
    "Part_Agent",
    "Part_Compaction",
    "Part_File",
    "Part_Patch",
    "Part_Reasoning",
    "Part_RedactedReasoning",
    "Part_Retry",
    "Part_Snapshot",
    "Part_StepFinish",
    "Part_StepStart",
    "Part_Subtask",
    "Part_Text",
    "Part_Tool",
    "PatchPart",
    "Path",
    "PermissionAction",
    "PermissionActionConfig",
    "PermissionConfig",
    "PermissionConfigOriginalKeys",
    "PermissionObjectConfig",
    "PermissionReplyRequestReply",
    "PermissionRequest",
    "PermissionRequestTool",
    "PermissionRespondRequestResponse",
    "PermissionRule",
    "PermissionRuleConfig",
    "PermissionRuleset",
    "PlanApproveRequestPermissionMode",
    "PlanRequest",
    "Project",
    "ProjectIcon",
    "ProjectTime",
    "ProjectUpdateRequestIcon",
    "ProjectVcs",
    "ProviderAuthError",
    "ProviderAuthErrorData",
    "ProviderAuthResponseValueItem",
    "ProviderAuthResponseValueItemType",
    "ProviderConfig",
    "ProviderListResponse",
    "ProviderListResponseAllItem",
    "ProviderListResponseAllItemModelsValue",
    "ProviderListResponseAllItemModelsValueCost",
    "ProviderListResponseAllItemModelsValueLimit",
    "ProviderListResponseAllItemModelsValueStatus",
    "Pty",
    "PtyStatus",
    "PtyUpdateRequestSize",
    "QuestionAnswer",
    "QuestionInfo",
    "QuestionOption",
    "QuestionRequest",
    "QuestionRequestTool",
    "Range",
    "RangeEnd",
    "RangeStart",
    "ReasoningPart",
    "ReasoningPartTime",
    "RedactedReasoningPart",
    "RedactedReasoningPartTime",
    "ResourceSource",
    "RetryPart",
    "RetryPartTime",
    "ServerConfig",
    "Session",
    "SessionCommandRequestPermissionMode",
    "SessionCommandResponse",
    "SessionFork",
    "SessionMessageResponse",
    "SessionMessagesResponseItem",
    "SessionPermissionMode",
    "SessionPromptAsyncRequestModel",
    "SessionPromptAsyncRequestPartsItem",
    "SessionPromptAsyncRequestPartsItemAgent",
    "SessionPromptAsyncRequestPartsItemFile",
    "SessionPromptAsyncRequestPartsItemSubtask",
    "SessionPromptAsyncRequestPartsItemText",
    "SessionPromptAsyncRequestPartsItem_Agent",
    "SessionPromptAsyncRequestPartsItem_File",
    "SessionPromptAsyncRequestPartsItem_Subtask",
    "SessionPromptAsyncRequestPartsItem_Text",
    "SessionPromptAsyncRequestPermissionMode",
    "SessionPromptRequestModel",
    "SessionPromptRequestPartsItem",
    "SessionPromptRequestPartsItemAgent",
    "SessionPromptRequestPartsItemFile",
    "SessionPromptRequestPartsItemSubtask",
    "SessionPromptRequestPartsItemText",
    "SessionPromptRequestPartsItem_Agent",
    "SessionPromptRequestPartsItem_File",
    "SessionPromptRequestPartsItem_Subtask",
    "SessionPromptRequestPartsItem_Text",
    "SessionPromptRequestPermissionMode",
    "SessionPromptResponse",
    "SessionRevert",
    "SessionSdk",
    "SessionSdkCompactionEventsItem",
    "SessionSdkCompactionEventsItemTrigger",
    "SessionSdkModelUsageValue",
    "SessionSdkPermissionDenialsItem",
    "SessionShare",
    "SessionShellRequestModel",
    "SessionShellRequestPermissionMode",
    "SessionStatus",
    "SessionStatusBusy",
    "SessionStatusIdle",
    "SessionStatusRetry",
    "SessionStatus_Busy",
    "SessionStatus_Idle",
    "SessionStatus_Retry",
    "SessionSummary",
    "SessionTime",
    "SessionUpdateRequestTime",
    "SnapshotPart",
    "StepFinishPart",
    "StepFinishPartTokens",
    "StepFinishPartTokensCache",
    "StepStartPart",
    "Symbol",
    "SymbolLocation",
    "SymbolSource",
    "TextPart",
    "TextPartTime",
    "Todo",
    "ToolPart",
    "ToolState",
    "ToolStateCompleted",
    "ToolStateCompletedTime",
    "ToolStateError",
    "ToolStateErrorTime",
    "ToolStatePending",
    "ToolStateRunning",
    "ToolStateRunningTime",
    "ToolState_Completed",
    "ToolState_Error",
    "ToolState_Pending",
    "ToolState_Running",
    "UnknownError",
    "UnknownErrorData",
    "UserMessage",
    "UserMessageModel",
    "UserMessagePermissionMode",
    "UserMessageSdk",
    "UserMessageSummary",
    "UserMessageTime",
    "VcsInfo",
    "WellKnownAuth",
    "Worktree",
]
