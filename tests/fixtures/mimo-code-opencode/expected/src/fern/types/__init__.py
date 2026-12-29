



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .agent import Agent
    from .agent_config import AgentConfig
    from .agent_config_color import AgentConfigColor
    from .agent_config_color_one import AgentConfigColorOne
    from .agent_config_mode import AgentConfigMode
    from .agent_mode import AgentMode
    from .agent_model import AgentModel
    from .agent_part import AgentPart
    from .agent_part_input import AgentPartInput
    from .agent_part_input_source import AgentPartInputSource
    from .agent_part_source import AgentPartSource
    from .api_auth import ApiAuth
    from .api_error import ApiError
    from .api_error_data import ApiErrorData
    from .api_error_name import ApiErrorName
    from .app_log_request_level import AppLogRequestLevel
    from .app_skills_response_item import AppSkillsResponseItem
    from .assistant_message import AssistantMessage
    from .assistant_message_actor_result import AssistantMessageActorResult
    from .assistant_message_actor_result_reported_status import AssistantMessageActorResultReportedStatus
    from .assistant_message_error import (
        AssistantMessageError,
        AssistantMessageError_ApiError,
        AssistantMessageError_ContentFilterError,
        AssistantMessageError_ContextOverflowError,
        AssistantMessageError_InvalidOutputError,
        AssistantMessageError_MessageAbortedError,
        AssistantMessageError_MessageOutputLengthError,
        AssistantMessageError_ModelError,
        AssistantMessageError_ProviderAuthError,
        AssistantMessageError_StructuredOutputError,
        AssistantMessageError_TextToolCallError,
        AssistantMessageError_UnknownError,
    )
    from .assistant_message_path import AssistantMessagePath
    from .assistant_message_role import AssistantMessageRole
    from .assistant_message_time import AssistantMessageTime
    from .assistant_message_tokens import AssistantMessageTokens
    from .assistant_message_tokens_cache import AssistantMessageTokensCache
    from .auth import Auth, Auth_Api, Auth_Oauth, Auth_Wellknown
    from .bad_request_error_body import BadRequestErrorBody
    from .bash_interactive_list_response_item import BashInteractiveListResponseItem
    from .checkpoint_part import CheckpointPart
    from .command import Command
    from .command_source import CommandSource
    from .compaction_part import CompactionPart
    from .compaction_part_projection import CompactionPartProjection
    from .compaction_part_projection_compacted_tool_calls_item import CompactionPartProjectionCompactedToolCallsItem
    from .compaction_part_projection_trigger import CompactionPartProjectionTrigger
    from .config import Config
    from .config_agent import ConfigAgent
    from .config_autoupdate import ConfigAutoupdate
    from .config_autoupdate_one import ConfigAutoupdateOne
    from .config_checkpoint import ConfigCheckpoint
    from .config_checkpoint_push_caps import ConfigCheckpointPushCaps
    from .config_command_value import ConfigCommandValue
    from .config_compaction import ConfigCompaction
    from .config_compaction_max_context import ConfigCompactionMaxContext
    from .config_compaction_max_context_one_value import ConfigCompactionMaxContextOneValue
    from .config_compaction_max_context_zero import ConfigCompactionMaxContextZero
    from .config_compose import ConfigCompose
    from .config_distill import ConfigDistill
    from .config_dream import ConfigDream
    from .config_enterprise import ConfigEnterprise
    from .config_experimental import ConfigExperimental
    from .config_experimental_loop_streak_recovery import ConfigExperimentalLoopStreakRecovery
    from .config_experimental_max_mode import ConfigExperimentalMaxMode
    from .config_experimental_try_best import ConfigExperimentalTryBest
    from .config_experimental_uncommitted_hint import ConfigExperimentalUncommittedHint
    from .config_formatter import ConfigFormatter
    from .config_formatter_one_value import ConfigFormatterOneValue
    from .config_lsp import ConfigLsp
    from .config_lsp_one_value import ConfigLspOneValue
    from .config_lsp_one_value_command import ConfigLspOneValueCommand
    from .config_lsp_one_value_zero import ConfigLspOneValueZero
    from .config_mcp_value import ConfigMcpValue
    from .config_mcp_value_enabled import ConfigMcpValueEnabled
    from .config_mcp_value_zero import ConfigMcpValueZero, ConfigMcpValueZero_Local, ConfigMcpValueZero_Remote
    from .config_memory import ConfigMemory
    from .config_mode import ConfigMode
    from .config_model_groups_value import ConfigModelGroupsValue
    from .config_model_groups_value_default import ConfigModelGroupsValueDefault
    from .config_plugin_item import ConfigPluginItem
    from .config_providers_response import ConfigProvidersResponse
    from .config_retry import ConfigRetry
    from .config_retry_max_candidate import ConfigRetryMaxCandidate
    from .config_retry_max_candidate_mode import ConfigRetryMaxCandidateMode
    from .config_retry_max_judge import ConfigRetryMaxJudge
    from .config_retry_max_judge_mode import ConfigRetryMaxJudgeMode
    from .config_retry_network import ConfigRetryNetwork
    from .config_retry_network_mode import ConfigRetryNetworkMode
    from .config_retry_rate_limit import ConfigRetryRateLimit
    from .config_retry_rate_limit_mode import ConfigRetryRateLimitMode
    from .config_retry_request import ConfigRetryRequest
    from .config_retry_request_mode import ConfigRetryRequestMode
    from .config_retry_server import ConfigRetryServer
    from .config_retry_server_mode import ConfigRetryServerMode
    from .config_retry_stream import ConfigRetryStream
    from .config_retry_stream_mode import ConfigRetryStreamMode
    from .config_retry_unknown import ConfigRetryUnknown
    from .config_retry_unknown_mode import ConfigRetryUnknownMode
    from .config_share import ConfigShare
    from .config_skills import ConfigSkills
    from .config_voice import ConfigVoice
    from .config_watcher import ConfigWatcher
    from .config_workflow import ConfigWorkflow
    from .conflict_error_body import ConflictErrorBody
    from .conflict_error_body_data import ConflictErrorBodyData
    from .conflict_error_body_name import ConflictErrorBodyName
    from .console_state import ConsoleState
    from .content_filter_error import ContentFilterError
    from .content_filter_error_data import ContentFilterErrorData
    from .context_overflow_error import ContextOverflowError
    from .context_overflow_error_data import ContextOverflowErrorData
    from .event import (
        Event,
        Event_ActorRegistered,
        Event_ActorStalled,
        Event_ActorStatus,
        Event_ActorStuck,
        Event_BashInteractiveAsked,
        Event_BashInteractiveReplied,
        Event_CommandExecuted,
        Event_FileEdited,
        Event_FileWatcherUpdated,
        Event_GlobalDisposed,
        Event_HookExecuted,
        Event_HookReactMaxReached,
        Event_HookReactReentered,
        Event_InboxArrived,
        Event_InstallationUpdateAvailable,
        Event_InstallationUpdated,
        Event_LspClientDiagnostics,
        Event_LspUpdated,
        Event_McpBrowserOpenFailed,
        Event_McpToolsChanged,
        Event_MessagePartDelta,
        Event_MessagePartRemoved,
        Event_MessagePartUpdated,
        Event_MessageRemoved,
        Event_MessageUpdated,
        Event_MetricsAgentRequest,
        Event_MetricsModelCall,
        Event_MetricsToolCall,
        Event_MetricsTryBestDetected,
        Event_PermissionAsked,
        Event_PermissionReplied,
        Event_ProjectUpdated,
        Event_PtyCreated,
        Event_PtyDeleted,
        Event_PtyExited,
        Event_PtyUpdated,
        Event_QuestionAsked,
        Event_QuestionRejected,
        Event_QuestionReplied,
        Event_ServerConnected,
        Event_ServerInstanceDisposed,
        Event_SessionCompacted,
        Event_SessionCreated,
        Event_SessionCwd,
        Event_SessionDeleted,
        Event_SessionDiff,
        Event_SessionError,
        Event_SessionGoal,
        Event_SessionIdle,
        Event_SessionRetryAttempt,
        Event_SessionStatus,
        Event_SessionTryBestDetected,
        Event_SessionUpdated,
        Event_TaskCreated,
        Event_TaskUpdated,
        Event_TeamCreated,
        Event_TeamMemberJoined,
        Event_TodoUpdated,
        Event_TuiCommandExecute,
        Event_TuiInstructionsLoaded,
        Event_TuiPromptAppend,
        Event_TuiSessionSelect,
        Event_TuiToastShow,
        Event_VcsBranchUpdated,
        Event_WorkflowAgentFailed,
        Event_WorkflowChildFailed,
        Event_WorkflowFinished,
        Event_WorkflowLog,
        Event_WorkflowPhase,
        Event_WorkflowStarted,
        Event_WorkspaceFailed,
        Event_WorkspaceReady,
        Event_WorkspaceRestore,
        Event_WorkspaceStatus,
        Event_WorktreeFailed,
        Event_WorktreeReady,
        Event_WriterCachePerf,
    )
    from .event_actor_registered import EventActorRegistered
    from .event_actor_registered_properties import EventActorRegisteredProperties
    from .event_actor_registered_properties_mode import EventActorRegisteredPropertiesMode
    from .event_actor_registered_type import EventActorRegisteredType
    from .event_actor_stalled import EventActorStalled
    from .event_actor_stalled_properties import EventActorStalledProperties
    from .event_actor_stalled_type import EventActorStalledType
    from .event_actor_status import EventActorStatus
    from .event_actor_status_properties import EventActorStatusProperties
    from .event_actor_status_properties_last_outcome import EventActorStatusPropertiesLastOutcome
    from .event_actor_status_properties_status import EventActorStatusPropertiesStatus
    from .event_actor_status_type import EventActorStatusType
    from .event_actor_stuck import EventActorStuck
    from .event_actor_stuck_properties import EventActorStuckProperties
    from .event_actor_stuck_type import EventActorStuckType
    from .event_bash_interactive_asked import EventBashInteractiveAsked
    from .event_bash_interactive_asked_properties import EventBashInteractiveAskedProperties
    from .event_bash_interactive_asked_type import EventBashInteractiveAskedType
    from .event_bash_interactive_replied import EventBashInteractiveReplied
    from .event_bash_interactive_replied_properties import EventBashInteractiveRepliedProperties
    from .event_bash_interactive_replied_type import EventBashInteractiveRepliedType
    from .event_command_executed import EventCommandExecuted
    from .event_command_executed_properties import EventCommandExecutedProperties
    from .event_command_executed_type import EventCommandExecutedType
    from .event_file_edited import EventFileEdited
    from .event_file_edited_properties import EventFileEditedProperties
    from .event_file_edited_type import EventFileEditedType
    from .event_file_watcher_updated import EventFileWatcherUpdated
    from .event_file_watcher_updated_properties import EventFileWatcherUpdatedProperties
    from .event_file_watcher_updated_properties_event import EventFileWatcherUpdatedPropertiesEvent
    from .event_file_watcher_updated_properties_event_one import EventFileWatcherUpdatedPropertiesEventOne
    from .event_file_watcher_updated_properties_event_two import EventFileWatcherUpdatedPropertiesEventTwo
    from .event_file_watcher_updated_properties_event_zero import EventFileWatcherUpdatedPropertiesEventZero
    from .event_file_watcher_updated_type import EventFileWatcherUpdatedType
    from .event_global_disposed import EventGlobalDisposed
    from .event_global_disposed_properties import EventGlobalDisposedProperties
    from .event_global_disposed_type import EventGlobalDisposedType
    from .event_hook_executed import EventHookExecuted
    from .event_hook_executed_properties import EventHookExecutedProperties
    from .event_hook_executed_properties_event import EventHookExecutedPropertiesEvent
    from .event_hook_executed_properties_outcome import EventHookExecutedPropertiesOutcome
    from .event_hook_executed_type import EventHookExecutedType
    from .event_hook_react_max_reached import EventHookReactMaxReached
    from .event_hook_react_max_reached_properties import EventHookReactMaxReachedProperties
    from .event_hook_react_max_reached_properties_phase import EventHookReactMaxReachedPropertiesPhase
    from .event_hook_react_max_reached_type import EventHookReactMaxReachedType
    from .event_hook_react_reentered import EventHookReactReentered
    from .event_hook_react_reentered_properties import EventHookReactReenteredProperties
    from .event_hook_react_reentered_properties_phase import EventHookReactReenteredPropertiesPhase
    from .event_hook_react_reentered_type import EventHookReactReenteredType
    from .event_inbox_arrived import EventInboxArrived
    from .event_inbox_arrived_properties import EventInboxArrivedProperties
    from .event_inbox_arrived_type import EventInboxArrivedType
    from .event_installation_update_available import EventInstallationUpdateAvailable
    from .event_installation_update_available_properties import EventInstallationUpdateAvailableProperties
    from .event_installation_update_available_type import EventInstallationUpdateAvailableType
    from .event_installation_updated import EventInstallationUpdated
    from .event_installation_updated_properties import EventInstallationUpdatedProperties
    from .event_installation_updated_type import EventInstallationUpdatedType
    from .event_lsp_client_diagnostics import EventLspClientDiagnostics
    from .event_lsp_client_diagnostics_properties import EventLspClientDiagnosticsProperties
    from .event_lsp_client_diagnostics_type import EventLspClientDiagnosticsType
    from .event_lsp_updated import EventLspUpdated
    from .event_lsp_updated_properties import EventLspUpdatedProperties
    from .event_lsp_updated_type import EventLspUpdatedType
    from .event_mcp_browser_open_failed import EventMcpBrowserOpenFailed
    from .event_mcp_browser_open_failed_properties import EventMcpBrowserOpenFailedProperties
    from .event_mcp_browser_open_failed_type import EventMcpBrowserOpenFailedType
    from .event_mcp_tools_changed import EventMcpToolsChanged
    from .event_mcp_tools_changed_properties import EventMcpToolsChangedProperties
    from .event_mcp_tools_changed_type import EventMcpToolsChangedType
    from .event_message_part_delta import EventMessagePartDelta
    from .event_message_part_delta_properties import EventMessagePartDeltaProperties
    from .event_message_part_delta_type import EventMessagePartDeltaType
    from .event_message_part_removed import EventMessagePartRemoved
    from .event_message_part_removed_properties import EventMessagePartRemovedProperties
    from .event_message_part_removed_type import EventMessagePartRemovedType
    from .event_message_part_updated import EventMessagePartUpdated
    from .event_message_part_updated_properties import EventMessagePartUpdatedProperties
    from .event_message_part_updated_type import EventMessagePartUpdatedType
    from .event_message_removed import EventMessageRemoved
    from .event_message_removed_properties import EventMessageRemovedProperties
    from .event_message_removed_type import EventMessageRemovedType
    from .event_message_updated import EventMessageUpdated
    from .event_message_updated_properties import EventMessageUpdatedProperties
    from .event_message_updated_type import EventMessageUpdatedType
    from .event_metrics_agent_request import EventMetricsAgentRequest
    from .event_metrics_agent_request_properties import EventMetricsAgentRequestProperties
    from .event_metrics_agent_request_type import EventMetricsAgentRequestType
    from .event_metrics_model_call import EventMetricsModelCall
    from .event_metrics_model_call_properties import EventMetricsModelCallProperties
    from .event_metrics_model_call_type import EventMetricsModelCallType
    from .event_metrics_tool_call import EventMetricsToolCall
    from .event_metrics_tool_call_properties import EventMetricsToolCallProperties
    from .event_metrics_tool_call_properties_tool_call_status import EventMetricsToolCallPropertiesToolCallStatus
    from .event_metrics_tool_call_type import EventMetricsToolCallType
    from .event_metrics_try_best_detected import EventMetricsTryBestDetected
    from .event_metrics_try_best_detected_properties import EventMetricsTryBestDetectedProperties
    from .event_metrics_try_best_detected_properties_action import EventMetricsTryBestDetectedPropertiesAction
    from .event_metrics_try_best_detected_properties_reason import EventMetricsTryBestDetectedPropertiesReason
    from .event_metrics_try_best_detected_type import EventMetricsTryBestDetectedType
    from .event_permission_asked import EventPermissionAsked
    from .event_permission_asked_type import EventPermissionAskedType
    from .event_permission_replied import EventPermissionReplied
    from .event_permission_replied_properties import EventPermissionRepliedProperties
    from .event_permission_replied_properties_reply import EventPermissionRepliedPropertiesReply
    from .event_permission_replied_type import EventPermissionRepliedType
    from .event_project_updated import EventProjectUpdated
    from .event_project_updated_type import EventProjectUpdatedType
    from .event_pty_created import EventPtyCreated
    from .event_pty_created_properties import EventPtyCreatedProperties
    from .event_pty_created_type import EventPtyCreatedType
    from .event_pty_deleted import EventPtyDeleted
    from .event_pty_deleted_properties import EventPtyDeletedProperties
    from .event_pty_deleted_type import EventPtyDeletedType
    from .event_pty_exited import EventPtyExited
    from .event_pty_exited_properties import EventPtyExitedProperties
    from .event_pty_exited_type import EventPtyExitedType
    from .event_pty_updated import EventPtyUpdated
    from .event_pty_updated_properties import EventPtyUpdatedProperties
    from .event_pty_updated_type import EventPtyUpdatedType
    from .event_question_asked import EventQuestionAsked
    from .event_question_asked_type import EventQuestionAskedType
    from .event_question_rejected import EventQuestionRejected
    from .event_question_rejected_type import EventQuestionRejectedType
    from .event_question_replied import EventQuestionReplied
    from .event_question_replied_type import EventQuestionRepliedType
    from .event_server_connected import EventServerConnected
    from .event_server_connected_properties import EventServerConnectedProperties
    from .event_server_connected_type import EventServerConnectedType
    from .event_server_instance_disposed import EventServerInstanceDisposed
    from .event_server_instance_disposed_properties import EventServerInstanceDisposedProperties
    from .event_server_instance_disposed_type import EventServerInstanceDisposedType
    from .event_session_compacted import EventSessionCompacted
    from .event_session_compacted_properties import EventSessionCompactedProperties
    from .event_session_compacted_type import EventSessionCompactedType
    from .event_session_created import EventSessionCreated
    from .event_session_created_properties import EventSessionCreatedProperties
    from .event_session_created_type import EventSessionCreatedType
    from .event_session_cwd import EventSessionCwd
    from .event_session_cwd_properties import EventSessionCwdProperties
    from .event_session_cwd_type import EventSessionCwdType
    from .event_session_deleted import EventSessionDeleted
    from .event_session_deleted_properties import EventSessionDeletedProperties
    from .event_session_deleted_type import EventSessionDeletedType
    from .event_session_diff import EventSessionDiff
    from .event_session_diff_properties import EventSessionDiffProperties
    from .event_session_diff_type import EventSessionDiffType
    from .event_session_error import EventSessionError
    from .event_session_error_properties import EventSessionErrorProperties
    from .event_session_error_properties_error import (
        EventSessionErrorPropertiesError,
        EventSessionErrorPropertiesError_ApiError,
        EventSessionErrorPropertiesError_ContentFilterError,
        EventSessionErrorPropertiesError_ContextOverflowError,
        EventSessionErrorPropertiesError_InvalidOutputError,
        EventSessionErrorPropertiesError_MessageAbortedError,
        EventSessionErrorPropertiesError_MessageOutputLengthError,
        EventSessionErrorPropertiesError_ModelError,
        EventSessionErrorPropertiesError_ProviderAuthError,
        EventSessionErrorPropertiesError_StructuredOutputError,
        EventSessionErrorPropertiesError_TextToolCallError,
        EventSessionErrorPropertiesError_UnknownError,
    )
    from .event_session_error_type import EventSessionErrorType
    from .event_session_goal import EventSessionGoal
    from .event_session_goal_properties import EventSessionGoalProperties
    from .event_session_goal_properties_goal import EventSessionGoalPropertiesGoal
    from .event_session_goal_properties_last_verdict import EventSessionGoalPropertiesLastVerdict
    from .event_session_goal_type import EventSessionGoalType
    from .event_session_idle import EventSessionIdle
    from .event_session_idle_properties import EventSessionIdleProperties
    from .event_session_idle_type import EventSessionIdleType
    from .event_session_retry_attempt import EventSessionRetryAttempt
    from .event_session_retry_attempt_properties import EventSessionRetryAttemptProperties
    from .event_session_retry_attempt_properties_kind import EventSessionRetryAttemptPropertiesKind
    from .event_session_retry_attempt_properties_phase import EventSessionRetryAttemptPropertiesPhase
    from .event_session_retry_attempt_properties_scope import EventSessionRetryAttemptPropertiesScope
    from .event_session_retry_attempt_type import EventSessionRetryAttemptType
    from .event_session_status import EventSessionStatus
    from .event_session_status_properties import EventSessionStatusProperties
    from .event_session_status_type import EventSessionStatusType
    from .event_session_try_best_detected import EventSessionTryBestDetected
    from .event_session_try_best_detected_properties import EventSessionTryBestDetectedProperties
    from .event_session_try_best_detected_properties_evidence import EventSessionTryBestDetectedPropertiesEvidence
    from .event_session_try_best_detected_properties_evidence_action import (
        EventSessionTryBestDetectedPropertiesEvidenceAction,
    )
    from .event_session_try_best_detected_properties_reason import EventSessionTryBestDetectedPropertiesReason
    from .event_session_try_best_detected_type import EventSessionTryBestDetectedType
    from .event_session_updated import EventSessionUpdated
    from .event_session_updated_properties import EventSessionUpdatedProperties
    from .event_session_updated_type import EventSessionUpdatedType
    from .event_task_created import EventTaskCreated
    from .event_task_created_properties import EventTaskCreatedProperties
    from .event_task_created_properties_task import EventTaskCreatedPropertiesTask
    from .event_task_created_properties_task_status import EventTaskCreatedPropertiesTaskStatus
    from .event_task_created_type import EventTaskCreatedType
    from .event_task_updated import EventTaskUpdated
    from .event_task_updated_properties import EventTaskUpdatedProperties
    from .event_task_updated_properties_kind import EventTaskUpdatedPropertiesKind
    from .event_task_updated_properties_task import EventTaskUpdatedPropertiesTask
    from .event_task_updated_properties_task_status import EventTaskUpdatedPropertiesTaskStatus
    from .event_task_updated_type import EventTaskUpdatedType
    from .event_team_created import EventTeamCreated
    from .event_team_created_properties import EventTeamCreatedProperties
    from .event_team_created_type import EventTeamCreatedType
    from .event_team_member_joined import EventTeamMemberJoined
    from .event_team_member_joined_properties import EventTeamMemberJoinedProperties
    from .event_team_member_joined_type import EventTeamMemberJoinedType
    from .event_todo_updated import EventTodoUpdated
    from .event_todo_updated_properties import EventTodoUpdatedProperties
    from .event_todo_updated_type import EventTodoUpdatedType
    from .event_tui_command_execute import EventTuiCommandExecute
    from .event_tui_command_execute_properties import EventTuiCommandExecuteProperties
    from .event_tui_command_execute_properties_command import EventTuiCommandExecutePropertiesCommand
    from .event_tui_command_execute_properties_command_zero import EventTuiCommandExecutePropertiesCommandZero
    from .event_tui_command_execute_type import EventTuiCommandExecuteType
    from .event_tui_instructions_loaded import EventTuiInstructionsLoaded
    from .event_tui_instructions_loaded_properties import EventTuiInstructionsLoadedProperties
    from .event_tui_instructions_loaded_type import EventTuiInstructionsLoadedType
    from .event_tui_prompt_append import EventTuiPromptAppend
    from .event_tui_prompt_append_properties import EventTuiPromptAppendProperties
    from .event_tui_prompt_append_type import EventTuiPromptAppendType
    from .event_tui_session_select import EventTuiSessionSelect
    from .event_tui_session_select_properties import EventTuiSessionSelectProperties
    from .event_tui_session_select_type import EventTuiSessionSelectType
    from .event_tui_toast_show import EventTuiToastShow
    from .event_tui_toast_show_properties import EventTuiToastShowProperties
    from .event_tui_toast_show_properties_variant import EventTuiToastShowPropertiesVariant
    from .event_tui_toast_show_type import EventTuiToastShowType
    from .event_vcs_branch_updated import EventVcsBranchUpdated
    from .event_vcs_branch_updated_properties import EventVcsBranchUpdatedProperties
    from .event_vcs_branch_updated_type import EventVcsBranchUpdatedType
    from .event_workflow_agent_failed import EventWorkflowAgentFailed
    from .event_workflow_agent_failed_properties import EventWorkflowAgentFailedProperties
    from .event_workflow_agent_failed_properties_reason import EventWorkflowAgentFailedPropertiesReason
    from .event_workflow_agent_failed_type import EventWorkflowAgentFailedType
    from .event_workflow_child_failed import EventWorkflowChildFailed
    from .event_workflow_child_failed_properties import EventWorkflowChildFailedProperties
    from .event_workflow_child_failed_properties_status import EventWorkflowChildFailedPropertiesStatus
    from .event_workflow_child_failed_type import EventWorkflowChildFailedType
    from .event_workflow_finished import EventWorkflowFinished
    from .event_workflow_finished_properties import EventWorkflowFinishedProperties
    from .event_workflow_finished_properties_status import EventWorkflowFinishedPropertiesStatus
    from .event_workflow_finished_type import EventWorkflowFinishedType
    from .event_workflow_log import EventWorkflowLog
    from .event_workflow_log_properties import EventWorkflowLogProperties
    from .event_workflow_log_type import EventWorkflowLogType
    from .event_workflow_phase import EventWorkflowPhase
    from .event_workflow_phase_properties import EventWorkflowPhaseProperties
    from .event_workflow_phase_type import EventWorkflowPhaseType
    from .event_workflow_started import EventWorkflowStarted
    from .event_workflow_started_properties import EventWorkflowStartedProperties
    from .event_workflow_started_type import EventWorkflowStartedType
    from .event_workspace_failed import EventWorkspaceFailed
    from .event_workspace_failed_properties import EventWorkspaceFailedProperties
    from .event_workspace_failed_type import EventWorkspaceFailedType
    from .event_workspace_ready import EventWorkspaceReady
    from .event_workspace_ready_properties import EventWorkspaceReadyProperties
    from .event_workspace_ready_type import EventWorkspaceReadyType
    from .event_workspace_restore import EventWorkspaceRestore
    from .event_workspace_restore_properties import EventWorkspaceRestoreProperties
    from .event_workspace_restore_type import EventWorkspaceRestoreType
    from .event_workspace_status import EventWorkspaceStatus
    from .event_workspace_status_properties import EventWorkspaceStatusProperties
    from .event_workspace_status_properties_status import EventWorkspaceStatusPropertiesStatus
    from .event_workspace_status_type import EventWorkspaceStatusType
    from .event_worktree_failed import EventWorktreeFailed
    from .event_worktree_failed_properties import EventWorktreeFailedProperties
    from .event_worktree_failed_type import EventWorktreeFailedType
    from .event_worktree_ready import EventWorktreeReady
    from .event_worktree_ready_properties import EventWorktreeReadyProperties
    from .event_worktree_ready_type import EventWorktreeReadyType
    from .event_writer_cache_perf import EventWriterCachePerf
    from .event_writer_cache_perf_properties import EventWriterCachePerfProperties
    from .event_writer_cache_perf_properties_status import EventWriterCachePerfPropertiesStatus
    from .event_writer_cache_perf_type import EventWriterCachePerfType
    from .experimental_console_list_orgs_response import ExperimentalConsoleListOrgsResponse
    from .experimental_console_list_orgs_response_orgs_item import ExperimentalConsoleListOrgsResponseOrgsItem
    from .experimental_title_generate_request_model import ExperimentalTitleGenerateRequestModel
    from .experimental_title_generate_request_parts_item import (
        ExperimentalTitleGenerateRequestPartsItem,
        ExperimentalTitleGenerateRequestPartsItem_Image,
        ExperimentalTitleGenerateRequestPartsItem_Text,
    )
    from .experimental_title_generate_request_parts_item_image import ExperimentalTitleGenerateRequestPartsItemImage
    from .experimental_title_generate_request_parts_item_image_mime import (
        ExperimentalTitleGenerateRequestPartsItemImageMime,
    )
    from .experimental_title_generate_request_parts_item_text import ExperimentalTitleGenerateRequestPartsItemText
    from .experimental_title_generate_response import ExperimentalTitleGenerateResponse
    from .experimental_title_generate_response_status import ExperimentalTitleGenerateResponseStatus
    from .experimental_workspace_adaptor_list_response_item import ExperimentalWorkspaceAdaptorListResponseItem
    from .experimental_workspace_session_restore_response import ExperimentalWorkspaceSessionRestoreResponse
    from .experimental_workspace_status_response_item import ExperimentalWorkspaceStatusResponseItem
    from .experimental_workspace_status_response_item_status import ExperimentalWorkspaceStatusResponseItemStatus
    from .file import File
    from .file_content import FileContent
    from .file_content_encoding import FileContentEncoding
    from .file_content_patch import FileContentPatch
    from .file_content_patch_hunks_item import FileContentPatchHunksItem
    from .file_content_type import FileContentType
    from .file_node import FileNode
    from .file_node_type import FileNodeType
    from .file_part import FilePart
    from .file_part_input import FilePartInput
    from .file_part_source import FilePartSource, FilePartSource_File, FilePartSource_Resource, FilePartSource_Symbol
    from .file_part_source_text import FilePartSourceText
    from .file_part_type import FilePartType
    from .file_source import FileSource
    from .file_status import FileStatus
    from .find_files_request_dirs import FindFilesRequestDirs
    from .find_files_request_type import FindFilesRequestType
    from .find_text_response_item import FindTextResponseItem
    from .find_text_response_item_lines import FindTextResponseItemLines
    from .find_text_response_item_path import FindTextResponseItemPath
    from .find_text_response_item_submatches_item import FindTextResponseItemSubmatchesItem
    from .find_text_response_item_submatches_item_match import FindTextResponseItemSubmatchesItemMatch
    from .formatter_status import FormatterStatus
    from .global_event import GlobalEvent
    from .global_event_payload import GlobalEventPayload
    from .global_health_response import GlobalHealthResponse
    from .global_import_run_request_sources_item import GlobalImportRunRequestSourcesItem
    from .global_import_run_response_value import GlobalImportRunResponseValue
    from .global_import_scan_response_value import GlobalImportScanResponseValue
    from .global_session import GlobalSession
    from .global_session_prompt import GlobalSessionPrompt
    from .global_session_prompt_harness import GlobalSessionPromptHarness
    from .global_session_prompt_system_mode import GlobalSessionPromptSystemMode
    from .global_session_revert import GlobalSessionRevert
    from .global_session_share import GlobalSessionShare
    from .global_session_summary import GlobalSessionSummary
    from .global_session_time import GlobalSessionTime
    from .global_session_title_source import GlobalSessionTitleSource
    from .global_upgrade_response import GlobalUpgradeResponse
    from .global_upgrade_response_error import GlobalUpgradeResponseError
    from .global_upgrade_response_version import GlobalUpgradeResponseVersion
    from .hook_provenance import HookProvenance
    from .hook_provenance_hook_phase import HookProvenanceHookPhase
    from .invalid_output_error import InvalidOutputError
    from .invalid_output_error_data import InvalidOutputErrorData
    from .json_schema import JsonSchema
    from .layout_config import LayoutConfig
    from .llm_server_config import LlmServerConfig
    from .log_level import LogLevel
    from .lsp_status import LspStatus
    from .lsp_status_status import LspStatusStatus
    from .lsp_status_status_one import LspStatusStatusOne
    from .lsp_status_status_zero import LspStatusStatusZero
    from .machine_provenance import MachineProvenance
    from .mcp_add_request_config import McpAddRequestConfig, McpAddRequestConfig_Local, McpAddRequestConfig_Remote
    from .mcp_auth_remove_response import McpAuthRemoveResponse
    from .mcp_auth_start_response import McpAuthStartResponse
    from .mcp_local_config import McpLocalConfig
    from .mcp_o_auth_config import McpOAuthConfig
    from .mcp_remote_config import McpRemoteConfig
    from .mcp_remote_config_oauth import McpRemoteConfigOauth
    from .mcp_resource import McpResource
    from .mcp_sampling_policy import McpSamplingPolicy
    from .mcp_status import (
        McpStatus,
        McpStatus_Connected,
        McpStatus_Disabled,
        McpStatus_Failed,
        McpStatus_NeedsAuth,
        McpStatus_NeedsClientRegistration,
        McpStatus_Pending,
    )
    from .mcp_status_connected import McpStatusConnected
    from .mcp_status_disabled import McpStatusDisabled
    from .mcp_status_failed import McpStatusFailed
    from .mcp_status_needs_auth import McpStatusNeedsAuth
    from .mcp_status_needs_client_registration import McpStatusNeedsClientRegistration
    from .mcp_status_pending import McpStatusPending
    from .message import Message, Message_Assistant, Message_User
    from .message_aborted_error import MessageAbortedError
    from .message_aborted_error_data import MessageAbortedErrorData
    from .message_output_length_error import MessageOutputLengthError
    from .message_output_length_error_data import MessageOutputLengthErrorData
    from .model import Model
    from .model_api import ModelApi
    from .model_cache_prompt_ttl import ModelCachePromptTtl
    from .model_capabilities import ModelCapabilities
    from .model_capabilities_input import ModelCapabilitiesInput
    from .model_capabilities_interleaved import ModelCapabilitiesInterleaved
    from .model_capabilities_interleaved_field import ModelCapabilitiesInterleavedField
    from .model_capabilities_interleaved_field_field import ModelCapabilitiesInterleavedFieldField
    from .model_capabilities_output import ModelCapabilitiesOutput
    from .model_cost import ModelCost
    from .model_cost_cache import ModelCostCache
    from .model_cost_experimental_over200k import ModelCostExperimentalOver200K
    from .model_cost_experimental_over200k_cache import ModelCostExperimentalOver200KCache
    from .model_error import ModelError
    from .model_error_data import ModelErrorData
    from .model_limit import ModelLimit
    from .model_status import ModelStatus
    from .not_found_error_body import NotFoundErrorBody
    from .not_found_error_body_data import NotFoundErrorBodyData
    from .not_found_error_body_name import NotFoundErrorBodyName
    from .o_auth import OAuth
    from .output_format import OutputFormat, OutputFormat_JsonSchema, OutputFormat_Text
    from .output_format_json_schema import OutputFormatJsonSchema
    from .output_format_text import OutputFormatText
    from .part import (
        Part,
        Part_Agent,
        Part_Checkpoint,
        Part_Compaction,
        Part_File,
        Part_Patch,
        Part_Reasoning,
        Part_Retry,
        Part_Snapshot,
        Part_StepFinish,
        Part_StepStart,
        Part_Subtask,
        Part_Text,
        Part_Tool,
    )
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
    from .project import Project
    from .project_commands import ProjectCommands
    from .project_icon import ProjectIcon
    from .project_summary import ProjectSummary
    from .project_time import ProjectTime
    from .project_update_request_commands import ProjectUpdateRequestCommands
    from .project_update_request_icon import ProjectUpdateRequestIcon
    from .project_vcs import ProjectVcs
    from .provenance import Provenance
    from .provider import Provider
    from .provider_auth_authorization import ProviderAuthAuthorization
    from .provider_auth_authorization_method import ProviderAuthAuthorizationMethod
    from .provider_auth_error import ProviderAuthError
    from .provider_auth_error_data import ProviderAuthErrorData
    from .provider_auth_method import ProviderAuthMethod
    from .provider_auth_method_prompts_item import (
        ProviderAuthMethodPromptsItem,
        ProviderAuthMethodPromptsItem_Select,
        ProviderAuthMethodPromptsItem_Text,
    )
    from .provider_auth_method_prompts_item_select import ProviderAuthMethodPromptsItemSelect
    from .provider_auth_method_prompts_item_select_options_item import ProviderAuthMethodPromptsItemSelectOptionsItem
    from .provider_auth_method_prompts_item_select_when import ProviderAuthMethodPromptsItemSelectWhen
    from .provider_auth_method_prompts_item_select_when_op import ProviderAuthMethodPromptsItemSelectWhenOp
    from .provider_auth_method_prompts_item_text import ProviderAuthMethodPromptsItemText
    from .provider_auth_method_prompts_item_text_when import ProviderAuthMethodPromptsItemTextWhen
    from .provider_auth_method_prompts_item_text_when_op import ProviderAuthMethodPromptsItemTextWhenOp
    from .provider_auth_method_type import ProviderAuthMethodType
    from .provider_config import ProviderConfig
    from .provider_config_models_value import ProviderConfigModelsValue
    from .provider_config_models_value_cache_prompt_ttl import ProviderConfigModelsValueCachePromptTtl
    from .provider_config_models_value_cost import ProviderConfigModelsValueCost
    from .provider_config_models_value_cost_context_over200k import ProviderConfigModelsValueCostContextOver200K
    from .provider_config_models_value_interleaved import ProviderConfigModelsValueInterleaved
    from .provider_config_models_value_interleaved_field import ProviderConfigModelsValueInterleavedField
    from .provider_config_models_value_interleaved_field_field import ProviderConfigModelsValueInterleavedFieldField
    from .provider_config_models_value_limit import ProviderConfigModelsValueLimit
    from .provider_config_models_value_modalities import ProviderConfigModelsValueModalities
    from .provider_config_models_value_modalities_input_item import ProviderConfigModelsValueModalitiesInputItem
    from .provider_config_models_value_modalities_output_item import ProviderConfigModelsValueModalitiesOutputItem
    from .provider_config_models_value_provider import ProviderConfigModelsValueProvider
    from .provider_config_models_value_status import ProviderConfigModelsValueStatus
    from .provider_config_models_value_variants_value import ProviderConfigModelsValueVariantsValue
    from .provider_config_options import ProviderConfigOptions
    from .provider_config_options_header_timeout import ProviderConfigOptionsHeaderTimeout
    from .provider_config_options_timeout import ProviderConfigOptionsTimeout
    from .provider_config_retry import ProviderConfigRetry
    from .provider_config_retry_max_candidate import ProviderConfigRetryMaxCandidate
    from .provider_config_retry_max_candidate_mode import ProviderConfigRetryMaxCandidateMode
    from .provider_config_retry_max_judge import ProviderConfigRetryMaxJudge
    from .provider_config_retry_max_judge_mode import ProviderConfigRetryMaxJudgeMode
    from .provider_config_retry_network import ProviderConfigRetryNetwork
    from .provider_config_retry_network_mode import ProviderConfigRetryNetworkMode
    from .provider_config_retry_rate_limit import ProviderConfigRetryRateLimit
    from .provider_config_retry_rate_limit_mode import ProviderConfigRetryRateLimitMode
    from .provider_config_retry_request import ProviderConfigRetryRequest
    from .provider_config_retry_request_mode import ProviderConfigRetryRequestMode
    from .provider_config_retry_server import ProviderConfigRetryServer
    from .provider_config_retry_server_mode import ProviderConfigRetryServerMode
    from .provider_config_retry_stream import ProviderConfigRetryStream
    from .provider_config_retry_stream_mode import ProviderConfigRetryStreamMode
    from .provider_config_retry_unknown import ProviderConfigRetryUnknown
    from .provider_config_retry_unknown_mode import ProviderConfigRetryUnknownMode
    from .provider_list_response import ProviderListResponse
    from .provider_source import ProviderSource
    from .pty import Pty
    from .pty_connect_token_response import PtyConnectTokenResponse
    from .pty_status import PtyStatus
    from .pty_update_request_size import PtyUpdateRequestSize
    from .question_answer import QuestionAnswer
    from .question_info import QuestionInfo
    from .question_option import QuestionOption
    from .question_rejected import QuestionRejected
    from .question_replied import QuestionReplied
    from .question_request import QuestionRequest
    from .question_tool import QuestionTool
    from .range import Range
    from .range_end import RangeEnd
    from .range_start import RangeStart
    from .reasoning_part import ReasoningPart
    from .reasoning_part_time import ReasoningPartTime
    from .resource_source import ResourceSource
    from .retry_part import RetryPart
    from .retry_part_time import RetryPartTime
    from .server_config import ServerConfig
    from .session import Session
    from .session_ask_response import SessionAskResponse
    from .session_command_request_harness import SessionCommandRequestHarness
    from .session_command_request_parts_item import (
        SessionCommandRequestPartsItem,
        SessionCommandRequestPartsItem_File,
        SessionCommandRequestPartsItem_Text,
    )
    from .session_command_request_parts_item_file import SessionCommandRequestPartsItemFile
    from .session_command_request_parts_item_text import SessionCommandRequestPartsItemText
    from .session_command_request_parts_item_text_time import SessionCommandRequestPartsItemTextTime
    from .session_command_request_source import SessionCommandRequestSource
    from .session_command_request_system_mode import SessionCommandRequestSystemMode
    from .session_command_response import SessionCommandResponse
    from .session_message_response import SessionMessageResponse
    from .session_messages_response_item import SessionMessagesResponseItem
    from .session_predict_response import SessionPredictResponse
    from .session_prompt import SessionPrompt
    from .session_prompt_async_request_harness import SessionPromptAsyncRequestHarness
    from .session_prompt_async_request_model import SessionPromptAsyncRequestModel
    from .session_prompt_async_request_parts_item import (
        SessionPromptAsyncRequestPartsItem,
        SessionPromptAsyncRequestPartsItem_Agent,
        SessionPromptAsyncRequestPartsItem_File,
        SessionPromptAsyncRequestPartsItem_Subtask,
        SessionPromptAsyncRequestPartsItem_Text,
    )
    from .session_prompt_async_request_source import SessionPromptAsyncRequestSource
    from .session_prompt_async_request_system_mode import SessionPromptAsyncRequestSystemMode
    from .session_prompt_harness import SessionPromptHarness
    from .session_prompt_request_harness import SessionPromptRequestHarness
    from .session_prompt_request_model import SessionPromptRequestModel
    from .session_prompt_request_parts_item import (
        SessionPromptRequestPartsItem,
        SessionPromptRequestPartsItem_Agent,
        SessionPromptRequestPartsItem_File,
        SessionPromptRequestPartsItem_Subtask,
        SessionPromptRequestPartsItem_Text,
    )
    from .session_prompt_request_source import SessionPromptRequestSource
    from .session_prompt_request_system_mode import SessionPromptRequestSystemMode
    from .session_prompt_response import SessionPromptResponse
    from .session_prompt_system_mode import SessionPromptSystemMode
    from .session_recovery_response_item import (
        SessionRecoveryResponseItem,
        SessionRecoveryResponseItem_Assistant,
        SessionRecoveryResponseItem_ParentUser,
    )
    from .session_recovery_response_item_assistant import SessionRecoveryResponseItemAssistant
    from .session_recovery_response_item_parent_user import SessionRecoveryResponseItemParentUser
    from .session_revert import SessionRevert
    from .session_share import SessionShare
    from .session_shell_request_model import SessionShellRequestModel
    from .session_shell_response import SessionShellResponse
    from .session_status import (
        SessionStatus,
        SessionStatus_Busy,
        SessionStatus_Idle,
        SessionStatus_Notice,
        SessionStatus_Retry,
    )
    from .session_status_busy import SessionStatusBusy
    from .session_status_idle import SessionStatusIdle
    from .session_status_notice import SessionStatusNotice
    from .session_status_retry import SessionStatusRetry
    from .session_status_retry_phase import SessionStatusRetryPhase
    from .session_status_retry_scope import SessionStatusRetryScope
    from .session_summary import SessionSummary
    from .session_task_response_item import SessionTaskResponseItem
    from .session_task_response_item_status import SessionTaskResponseItemStatus
    from .session_time import SessionTime
    from .session_title_source import SessionTitleSource
    from .session_update_request_time import SessionUpdateRequestTime
    from .snapshot_file_diff import SnapshotFileDiff
    from .snapshot_file_diff_status import SnapshotFileDiffStatus
    from .snapshot_part import SnapshotPart
    from .step_finish_part import StepFinishPart
    from .step_finish_part_tokens import StepFinishPartTokens
    from .step_finish_part_tokens_cache import StepFinishPartTokensCache
    from .step_start_part import StepStartPart
    from .structured_output_error import StructuredOutputError
    from .structured_output_error_data import StructuredOutputErrorData
    from .subtask_part import SubtaskPart
    from .subtask_part_input import SubtaskPartInput
    from .subtask_part_input_model import SubtaskPartInputModel
    from .subtask_part_model import SubtaskPartModel
    from .symbol import Symbol
    from .symbol_location import SymbolLocation
    from .symbol_source import SymbolSource
    from .sync_event_message_part_removed import SyncEventMessagePartRemoved
    from .sync_event_message_part_removed_aggregate_id import SyncEventMessagePartRemovedAggregateId
    from .sync_event_message_part_removed_data import SyncEventMessagePartRemovedData
    from .sync_event_message_part_removed_name import SyncEventMessagePartRemovedName
    from .sync_event_message_part_removed_type import SyncEventMessagePartRemovedType
    from .sync_event_message_part_updated import SyncEventMessagePartUpdated
    from .sync_event_message_part_updated_aggregate_id import SyncEventMessagePartUpdatedAggregateId
    from .sync_event_message_part_updated_data import SyncEventMessagePartUpdatedData
    from .sync_event_message_part_updated_name import SyncEventMessagePartUpdatedName
    from .sync_event_message_part_updated_type import SyncEventMessagePartUpdatedType
    from .sync_event_message_removed import SyncEventMessageRemoved
    from .sync_event_message_removed_aggregate_id import SyncEventMessageRemovedAggregateId
    from .sync_event_message_removed_data import SyncEventMessageRemovedData
    from .sync_event_message_removed_name import SyncEventMessageRemovedName
    from .sync_event_message_removed_type import SyncEventMessageRemovedType
    from .sync_event_message_updated import SyncEventMessageUpdated
    from .sync_event_message_updated_aggregate_id import SyncEventMessageUpdatedAggregateId
    from .sync_event_message_updated_data import SyncEventMessageUpdatedData
    from .sync_event_message_updated_name import SyncEventMessageUpdatedName
    from .sync_event_message_updated_type import SyncEventMessageUpdatedType
    from .sync_event_session_created import SyncEventSessionCreated
    from .sync_event_session_created_aggregate_id import SyncEventSessionCreatedAggregateId
    from .sync_event_session_created_data import SyncEventSessionCreatedData
    from .sync_event_session_created_name import SyncEventSessionCreatedName
    from .sync_event_session_created_type import SyncEventSessionCreatedType
    from .sync_event_session_deleted import SyncEventSessionDeleted
    from .sync_event_session_deleted_aggregate_id import SyncEventSessionDeletedAggregateId
    from .sync_event_session_deleted_data import SyncEventSessionDeletedData
    from .sync_event_session_deleted_name import SyncEventSessionDeletedName
    from .sync_event_session_deleted_type import SyncEventSessionDeletedType
    from .sync_event_session_updated import SyncEventSessionUpdated
    from .sync_event_session_updated_aggregate_id import SyncEventSessionUpdatedAggregateId
    from .sync_event_session_updated_data import SyncEventSessionUpdatedData
    from .sync_event_session_updated_data_info import SyncEventSessionUpdatedDataInfo
    from .sync_event_session_updated_data_info_prompt import SyncEventSessionUpdatedDataInfoPrompt
    from .sync_event_session_updated_data_info_prompt_harness import SyncEventSessionUpdatedDataInfoPromptHarness
    from .sync_event_session_updated_data_info_prompt_system_mode import SyncEventSessionUpdatedDataInfoPromptSystemMode
    from .sync_event_session_updated_data_info_revert import SyncEventSessionUpdatedDataInfoRevert
    from .sync_event_session_updated_data_info_share import SyncEventSessionUpdatedDataInfoShare
    from .sync_event_session_updated_data_info_summary import SyncEventSessionUpdatedDataInfoSummary
    from .sync_event_session_updated_data_info_time import SyncEventSessionUpdatedDataInfoTime
    from .sync_event_session_updated_data_info_title_source import SyncEventSessionUpdatedDataInfoTitleSource
    from .sync_event_session_updated_name import SyncEventSessionUpdatedName
    from .sync_event_session_updated_type import SyncEventSessionUpdatedType
    from .sync_history_list_response_item import SyncHistoryListResponseItem
    from .sync_replay_request_events_item import SyncReplayRequestEventsItem
    from .sync_replay_response import SyncReplayResponse
    from .text_part import TextPart
    from .text_part_input import TextPartInput
    from .text_part_input_time import TextPartInputTime
    from .text_part_time import TextPartTime
    from .text_tool_call_error import TextToolCallError
    from .text_tool_call_error_data import TextToolCallErrorData
    from .title_snapshot import TitleSnapshot
    from .title_snapshot_title_source import TitleSnapshotTitleSource
    from .todo import Todo
    from .tool_i_ds import ToolIDs
    from .tool_list import ToolList
    from .tool_list_item import ToolListItem
    from .tool_part import ToolPart
    from .tool_state import ToolState, ToolState_Completed, ToolState_Error, ToolState_Pending, ToolState_Running
    from .tool_state_completed import ToolStateCompleted
    from .tool_state_completed_time import ToolStateCompletedTime
    from .tool_state_error import ToolStateError
    from .tool_state_error_time import ToolStateErrorTime
    from .tool_state_pending import ToolStatePending
    from .tool_state_running import ToolStateRunning
    from .tool_state_running_time import ToolStateRunningTime
    from .tui_control_next_response import TuiControlNextResponse
    from .tui_publish_request_body import (
        TuiPublishRequestBody,
        TuiPublishRequestBody_TuiCommandExecute,
        TuiPublishRequestBody_TuiInstructionsLoaded,
        TuiPublishRequestBody_TuiPromptAppend,
        TuiPublishRequestBody_TuiSessionSelect,
        TuiPublishRequestBody_TuiToastShow,
    )
    from .tui_show_toast_request_variant import TuiShowToastRequestVariant
    from .unknown_error import UnknownError
    from .unknown_error_data import UnknownErrorData
    from .user_message import UserMessage
    from .user_message_harness import UserMessageHarness
    from .user_message_model import UserMessageModel
    from .user_message_summary import UserMessageSummary
    from .user_message_system_mode import UserMessageSystemMode
    from .user_message_time import UserMessageTime
    from .vcs_diff_request_mode import VcsDiffRequestMode
    from .vcs_file_diff import VcsFileDiff
    from .vcs_file_diff_status import VcsFileDiffStatus
    from .vcs_info import VcsInfo
    from .well_known_auth import WellKnownAuth
    from .workflow_resume_response import WorkflowResumeResponse
    from .workflow_structure_response import WorkflowStructureResponse
    from .workflow_transcript_response import WorkflowTranscriptResponse
    from .workflow_transcript_response_transcript_item import WorkflowTranscriptResponseTranscriptItem
    from .workflow_transcript_response_transcript_item_kind import WorkflowTranscriptResponseTranscriptItemKind
    from .workspace import Workspace
    from .worktree import Worktree
_dynamic_imports: typing.Dict[str, str] = {
    "Agent": ".agent",
    "AgentConfig": ".agent_config",
    "AgentConfigColor": ".agent_config_color",
    "AgentConfigColorOne": ".agent_config_color_one",
    "AgentConfigMode": ".agent_config_mode",
    "AgentMode": ".agent_mode",
    "AgentModel": ".agent_model",
    "AgentPart": ".agent_part",
    "AgentPartInput": ".agent_part_input",
    "AgentPartInputSource": ".agent_part_input_source",
    "AgentPartSource": ".agent_part_source",
    "ApiAuth": ".api_auth",
    "ApiError": ".api_error",
    "ApiErrorData": ".api_error_data",
    "ApiErrorName": ".api_error_name",
    "AppLogRequestLevel": ".app_log_request_level",
    "AppSkillsResponseItem": ".app_skills_response_item",
    "AssistantMessage": ".assistant_message",
    "AssistantMessageActorResult": ".assistant_message_actor_result",
    "AssistantMessageActorResultReportedStatus": ".assistant_message_actor_result_reported_status",
    "AssistantMessageError": ".assistant_message_error",
    "AssistantMessageError_ApiError": ".assistant_message_error",
    "AssistantMessageError_ContentFilterError": ".assistant_message_error",
    "AssistantMessageError_ContextOverflowError": ".assistant_message_error",
    "AssistantMessageError_InvalidOutputError": ".assistant_message_error",
    "AssistantMessageError_MessageAbortedError": ".assistant_message_error",
    "AssistantMessageError_MessageOutputLengthError": ".assistant_message_error",
    "AssistantMessageError_ModelError": ".assistant_message_error",
    "AssistantMessageError_ProviderAuthError": ".assistant_message_error",
    "AssistantMessageError_StructuredOutputError": ".assistant_message_error",
    "AssistantMessageError_TextToolCallError": ".assistant_message_error",
    "AssistantMessageError_UnknownError": ".assistant_message_error",
    "AssistantMessagePath": ".assistant_message_path",
    "AssistantMessageRole": ".assistant_message_role",
    "AssistantMessageTime": ".assistant_message_time",
    "AssistantMessageTokens": ".assistant_message_tokens",
    "AssistantMessageTokensCache": ".assistant_message_tokens_cache",
    "Auth": ".auth",
    "Auth_Api": ".auth",
    "Auth_Oauth": ".auth",
    "Auth_Wellknown": ".auth",
    "BadRequestErrorBody": ".bad_request_error_body",
    "BashInteractiveListResponseItem": ".bash_interactive_list_response_item",
    "CheckpointPart": ".checkpoint_part",
    "Command": ".command",
    "CommandSource": ".command_source",
    "CompactionPart": ".compaction_part",
    "CompactionPartProjection": ".compaction_part_projection",
    "CompactionPartProjectionCompactedToolCallsItem": ".compaction_part_projection_compacted_tool_calls_item",
    "CompactionPartProjectionTrigger": ".compaction_part_projection_trigger",
    "Config": ".config",
    "ConfigAgent": ".config_agent",
    "ConfigAutoupdate": ".config_autoupdate",
    "ConfigAutoupdateOne": ".config_autoupdate_one",
    "ConfigCheckpoint": ".config_checkpoint",
    "ConfigCheckpointPushCaps": ".config_checkpoint_push_caps",
    "ConfigCommandValue": ".config_command_value",
    "ConfigCompaction": ".config_compaction",
    "ConfigCompactionMaxContext": ".config_compaction_max_context",
    "ConfigCompactionMaxContextOneValue": ".config_compaction_max_context_one_value",
    "ConfigCompactionMaxContextZero": ".config_compaction_max_context_zero",
    "ConfigCompose": ".config_compose",
    "ConfigDistill": ".config_distill",
    "ConfigDream": ".config_dream",
    "ConfigEnterprise": ".config_enterprise",
    "ConfigExperimental": ".config_experimental",
    "ConfigExperimentalLoopStreakRecovery": ".config_experimental_loop_streak_recovery",
    "ConfigExperimentalMaxMode": ".config_experimental_max_mode",
    "ConfigExperimentalTryBest": ".config_experimental_try_best",
    "ConfigExperimentalUncommittedHint": ".config_experimental_uncommitted_hint",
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
    "ConfigMemory": ".config_memory",
    "ConfigMode": ".config_mode",
    "ConfigModelGroupsValue": ".config_model_groups_value",
    "ConfigModelGroupsValueDefault": ".config_model_groups_value_default",
    "ConfigPluginItem": ".config_plugin_item",
    "ConfigProvidersResponse": ".config_providers_response",
    "ConfigRetry": ".config_retry",
    "ConfigRetryMaxCandidate": ".config_retry_max_candidate",
    "ConfigRetryMaxCandidateMode": ".config_retry_max_candidate_mode",
    "ConfigRetryMaxJudge": ".config_retry_max_judge",
    "ConfigRetryMaxJudgeMode": ".config_retry_max_judge_mode",
    "ConfigRetryNetwork": ".config_retry_network",
    "ConfigRetryNetworkMode": ".config_retry_network_mode",
    "ConfigRetryRateLimit": ".config_retry_rate_limit",
    "ConfigRetryRateLimitMode": ".config_retry_rate_limit_mode",
    "ConfigRetryRequest": ".config_retry_request",
    "ConfigRetryRequestMode": ".config_retry_request_mode",
    "ConfigRetryServer": ".config_retry_server",
    "ConfigRetryServerMode": ".config_retry_server_mode",
    "ConfigRetryStream": ".config_retry_stream",
    "ConfigRetryStreamMode": ".config_retry_stream_mode",
    "ConfigRetryUnknown": ".config_retry_unknown",
    "ConfigRetryUnknownMode": ".config_retry_unknown_mode",
    "ConfigShare": ".config_share",
    "ConfigSkills": ".config_skills",
    "ConfigVoice": ".config_voice",
    "ConfigWatcher": ".config_watcher",
    "ConfigWorkflow": ".config_workflow",
    "ConflictErrorBody": ".conflict_error_body",
    "ConflictErrorBodyData": ".conflict_error_body_data",
    "ConflictErrorBodyName": ".conflict_error_body_name",
    "ConsoleState": ".console_state",
    "ContentFilterError": ".content_filter_error",
    "ContentFilterErrorData": ".content_filter_error_data",
    "ContextOverflowError": ".context_overflow_error",
    "ContextOverflowErrorData": ".context_overflow_error_data",
    "Event": ".event",
    "EventActorRegistered": ".event_actor_registered",
    "EventActorRegisteredProperties": ".event_actor_registered_properties",
    "EventActorRegisteredPropertiesMode": ".event_actor_registered_properties_mode",
    "EventActorRegisteredType": ".event_actor_registered_type",
    "EventActorStalled": ".event_actor_stalled",
    "EventActorStalledProperties": ".event_actor_stalled_properties",
    "EventActorStalledType": ".event_actor_stalled_type",
    "EventActorStatus": ".event_actor_status",
    "EventActorStatusProperties": ".event_actor_status_properties",
    "EventActorStatusPropertiesLastOutcome": ".event_actor_status_properties_last_outcome",
    "EventActorStatusPropertiesStatus": ".event_actor_status_properties_status",
    "EventActorStatusType": ".event_actor_status_type",
    "EventActorStuck": ".event_actor_stuck",
    "EventActorStuckProperties": ".event_actor_stuck_properties",
    "EventActorStuckType": ".event_actor_stuck_type",
    "EventBashInteractiveAsked": ".event_bash_interactive_asked",
    "EventBashInteractiveAskedProperties": ".event_bash_interactive_asked_properties",
    "EventBashInteractiveAskedType": ".event_bash_interactive_asked_type",
    "EventBashInteractiveReplied": ".event_bash_interactive_replied",
    "EventBashInteractiveRepliedProperties": ".event_bash_interactive_replied_properties",
    "EventBashInteractiveRepliedType": ".event_bash_interactive_replied_type",
    "EventCommandExecuted": ".event_command_executed",
    "EventCommandExecutedProperties": ".event_command_executed_properties",
    "EventCommandExecutedType": ".event_command_executed_type",
    "EventFileEdited": ".event_file_edited",
    "EventFileEditedProperties": ".event_file_edited_properties",
    "EventFileEditedType": ".event_file_edited_type",
    "EventFileWatcherUpdated": ".event_file_watcher_updated",
    "EventFileWatcherUpdatedProperties": ".event_file_watcher_updated_properties",
    "EventFileWatcherUpdatedPropertiesEvent": ".event_file_watcher_updated_properties_event",
    "EventFileWatcherUpdatedPropertiesEventOne": ".event_file_watcher_updated_properties_event_one",
    "EventFileWatcherUpdatedPropertiesEventTwo": ".event_file_watcher_updated_properties_event_two",
    "EventFileWatcherUpdatedPropertiesEventZero": ".event_file_watcher_updated_properties_event_zero",
    "EventFileWatcherUpdatedType": ".event_file_watcher_updated_type",
    "EventGlobalDisposed": ".event_global_disposed",
    "EventGlobalDisposedProperties": ".event_global_disposed_properties",
    "EventGlobalDisposedType": ".event_global_disposed_type",
    "EventHookExecuted": ".event_hook_executed",
    "EventHookExecutedProperties": ".event_hook_executed_properties",
    "EventHookExecutedPropertiesEvent": ".event_hook_executed_properties_event",
    "EventHookExecutedPropertiesOutcome": ".event_hook_executed_properties_outcome",
    "EventHookExecutedType": ".event_hook_executed_type",
    "EventHookReactMaxReached": ".event_hook_react_max_reached",
    "EventHookReactMaxReachedProperties": ".event_hook_react_max_reached_properties",
    "EventHookReactMaxReachedPropertiesPhase": ".event_hook_react_max_reached_properties_phase",
    "EventHookReactMaxReachedType": ".event_hook_react_max_reached_type",
    "EventHookReactReentered": ".event_hook_react_reentered",
    "EventHookReactReenteredProperties": ".event_hook_react_reentered_properties",
    "EventHookReactReenteredPropertiesPhase": ".event_hook_react_reentered_properties_phase",
    "EventHookReactReenteredType": ".event_hook_react_reentered_type",
    "EventInboxArrived": ".event_inbox_arrived",
    "EventInboxArrivedProperties": ".event_inbox_arrived_properties",
    "EventInboxArrivedType": ".event_inbox_arrived_type",
    "EventInstallationUpdateAvailable": ".event_installation_update_available",
    "EventInstallationUpdateAvailableProperties": ".event_installation_update_available_properties",
    "EventInstallationUpdateAvailableType": ".event_installation_update_available_type",
    "EventInstallationUpdated": ".event_installation_updated",
    "EventInstallationUpdatedProperties": ".event_installation_updated_properties",
    "EventInstallationUpdatedType": ".event_installation_updated_type",
    "EventLspClientDiagnostics": ".event_lsp_client_diagnostics",
    "EventLspClientDiagnosticsProperties": ".event_lsp_client_diagnostics_properties",
    "EventLspClientDiagnosticsType": ".event_lsp_client_diagnostics_type",
    "EventLspUpdated": ".event_lsp_updated",
    "EventLspUpdatedProperties": ".event_lsp_updated_properties",
    "EventLspUpdatedType": ".event_lsp_updated_type",
    "EventMcpBrowserOpenFailed": ".event_mcp_browser_open_failed",
    "EventMcpBrowserOpenFailedProperties": ".event_mcp_browser_open_failed_properties",
    "EventMcpBrowserOpenFailedType": ".event_mcp_browser_open_failed_type",
    "EventMcpToolsChanged": ".event_mcp_tools_changed",
    "EventMcpToolsChangedProperties": ".event_mcp_tools_changed_properties",
    "EventMcpToolsChangedType": ".event_mcp_tools_changed_type",
    "EventMessagePartDelta": ".event_message_part_delta",
    "EventMessagePartDeltaProperties": ".event_message_part_delta_properties",
    "EventMessagePartDeltaType": ".event_message_part_delta_type",
    "EventMessagePartRemoved": ".event_message_part_removed",
    "EventMessagePartRemovedProperties": ".event_message_part_removed_properties",
    "EventMessagePartRemovedType": ".event_message_part_removed_type",
    "EventMessagePartUpdated": ".event_message_part_updated",
    "EventMessagePartUpdatedProperties": ".event_message_part_updated_properties",
    "EventMessagePartUpdatedType": ".event_message_part_updated_type",
    "EventMessageRemoved": ".event_message_removed",
    "EventMessageRemovedProperties": ".event_message_removed_properties",
    "EventMessageRemovedType": ".event_message_removed_type",
    "EventMessageUpdated": ".event_message_updated",
    "EventMessageUpdatedProperties": ".event_message_updated_properties",
    "EventMessageUpdatedType": ".event_message_updated_type",
    "EventMetricsAgentRequest": ".event_metrics_agent_request",
    "EventMetricsAgentRequestProperties": ".event_metrics_agent_request_properties",
    "EventMetricsAgentRequestType": ".event_metrics_agent_request_type",
    "EventMetricsModelCall": ".event_metrics_model_call",
    "EventMetricsModelCallProperties": ".event_metrics_model_call_properties",
    "EventMetricsModelCallType": ".event_metrics_model_call_type",
    "EventMetricsToolCall": ".event_metrics_tool_call",
    "EventMetricsToolCallProperties": ".event_metrics_tool_call_properties",
    "EventMetricsToolCallPropertiesToolCallStatus": ".event_metrics_tool_call_properties_tool_call_status",
    "EventMetricsToolCallType": ".event_metrics_tool_call_type",
    "EventMetricsTryBestDetected": ".event_metrics_try_best_detected",
    "EventMetricsTryBestDetectedProperties": ".event_metrics_try_best_detected_properties",
    "EventMetricsTryBestDetectedPropertiesAction": ".event_metrics_try_best_detected_properties_action",
    "EventMetricsTryBestDetectedPropertiesReason": ".event_metrics_try_best_detected_properties_reason",
    "EventMetricsTryBestDetectedType": ".event_metrics_try_best_detected_type",
    "EventPermissionAsked": ".event_permission_asked",
    "EventPermissionAskedType": ".event_permission_asked_type",
    "EventPermissionReplied": ".event_permission_replied",
    "EventPermissionRepliedProperties": ".event_permission_replied_properties",
    "EventPermissionRepliedPropertiesReply": ".event_permission_replied_properties_reply",
    "EventPermissionRepliedType": ".event_permission_replied_type",
    "EventProjectUpdated": ".event_project_updated",
    "EventProjectUpdatedType": ".event_project_updated_type",
    "EventPtyCreated": ".event_pty_created",
    "EventPtyCreatedProperties": ".event_pty_created_properties",
    "EventPtyCreatedType": ".event_pty_created_type",
    "EventPtyDeleted": ".event_pty_deleted",
    "EventPtyDeletedProperties": ".event_pty_deleted_properties",
    "EventPtyDeletedType": ".event_pty_deleted_type",
    "EventPtyExited": ".event_pty_exited",
    "EventPtyExitedProperties": ".event_pty_exited_properties",
    "EventPtyExitedType": ".event_pty_exited_type",
    "EventPtyUpdated": ".event_pty_updated",
    "EventPtyUpdatedProperties": ".event_pty_updated_properties",
    "EventPtyUpdatedType": ".event_pty_updated_type",
    "EventQuestionAsked": ".event_question_asked",
    "EventQuestionAskedType": ".event_question_asked_type",
    "EventQuestionRejected": ".event_question_rejected",
    "EventQuestionRejectedType": ".event_question_rejected_type",
    "EventQuestionReplied": ".event_question_replied",
    "EventQuestionRepliedType": ".event_question_replied_type",
    "EventServerConnected": ".event_server_connected",
    "EventServerConnectedProperties": ".event_server_connected_properties",
    "EventServerConnectedType": ".event_server_connected_type",
    "EventServerInstanceDisposed": ".event_server_instance_disposed",
    "EventServerInstanceDisposedProperties": ".event_server_instance_disposed_properties",
    "EventServerInstanceDisposedType": ".event_server_instance_disposed_type",
    "EventSessionCompacted": ".event_session_compacted",
    "EventSessionCompactedProperties": ".event_session_compacted_properties",
    "EventSessionCompactedType": ".event_session_compacted_type",
    "EventSessionCreated": ".event_session_created",
    "EventSessionCreatedProperties": ".event_session_created_properties",
    "EventSessionCreatedType": ".event_session_created_type",
    "EventSessionCwd": ".event_session_cwd",
    "EventSessionCwdProperties": ".event_session_cwd_properties",
    "EventSessionCwdType": ".event_session_cwd_type",
    "EventSessionDeleted": ".event_session_deleted",
    "EventSessionDeletedProperties": ".event_session_deleted_properties",
    "EventSessionDeletedType": ".event_session_deleted_type",
    "EventSessionDiff": ".event_session_diff",
    "EventSessionDiffProperties": ".event_session_diff_properties",
    "EventSessionDiffType": ".event_session_diff_type",
    "EventSessionError": ".event_session_error",
    "EventSessionErrorProperties": ".event_session_error_properties",
    "EventSessionErrorPropertiesError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_ApiError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_ContentFilterError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_ContextOverflowError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_InvalidOutputError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_MessageAbortedError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_MessageOutputLengthError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_ModelError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_ProviderAuthError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_StructuredOutputError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_TextToolCallError": ".event_session_error_properties_error",
    "EventSessionErrorPropertiesError_UnknownError": ".event_session_error_properties_error",
    "EventSessionErrorType": ".event_session_error_type",
    "EventSessionGoal": ".event_session_goal",
    "EventSessionGoalProperties": ".event_session_goal_properties",
    "EventSessionGoalPropertiesGoal": ".event_session_goal_properties_goal",
    "EventSessionGoalPropertiesLastVerdict": ".event_session_goal_properties_last_verdict",
    "EventSessionGoalType": ".event_session_goal_type",
    "EventSessionIdle": ".event_session_idle",
    "EventSessionIdleProperties": ".event_session_idle_properties",
    "EventSessionIdleType": ".event_session_idle_type",
    "EventSessionRetryAttempt": ".event_session_retry_attempt",
    "EventSessionRetryAttemptProperties": ".event_session_retry_attempt_properties",
    "EventSessionRetryAttemptPropertiesKind": ".event_session_retry_attempt_properties_kind",
    "EventSessionRetryAttemptPropertiesPhase": ".event_session_retry_attempt_properties_phase",
    "EventSessionRetryAttemptPropertiesScope": ".event_session_retry_attempt_properties_scope",
    "EventSessionRetryAttemptType": ".event_session_retry_attempt_type",
    "EventSessionStatus": ".event_session_status",
    "EventSessionStatusProperties": ".event_session_status_properties",
    "EventSessionStatusType": ".event_session_status_type",
    "EventSessionTryBestDetected": ".event_session_try_best_detected",
    "EventSessionTryBestDetectedProperties": ".event_session_try_best_detected_properties",
    "EventSessionTryBestDetectedPropertiesEvidence": ".event_session_try_best_detected_properties_evidence",
    "EventSessionTryBestDetectedPropertiesEvidenceAction": ".event_session_try_best_detected_properties_evidence_action",
    "EventSessionTryBestDetectedPropertiesReason": ".event_session_try_best_detected_properties_reason",
    "EventSessionTryBestDetectedType": ".event_session_try_best_detected_type",
    "EventSessionUpdated": ".event_session_updated",
    "EventSessionUpdatedProperties": ".event_session_updated_properties",
    "EventSessionUpdatedType": ".event_session_updated_type",
    "EventTaskCreated": ".event_task_created",
    "EventTaskCreatedProperties": ".event_task_created_properties",
    "EventTaskCreatedPropertiesTask": ".event_task_created_properties_task",
    "EventTaskCreatedPropertiesTaskStatus": ".event_task_created_properties_task_status",
    "EventTaskCreatedType": ".event_task_created_type",
    "EventTaskUpdated": ".event_task_updated",
    "EventTaskUpdatedProperties": ".event_task_updated_properties",
    "EventTaskUpdatedPropertiesKind": ".event_task_updated_properties_kind",
    "EventTaskUpdatedPropertiesTask": ".event_task_updated_properties_task",
    "EventTaskUpdatedPropertiesTaskStatus": ".event_task_updated_properties_task_status",
    "EventTaskUpdatedType": ".event_task_updated_type",
    "EventTeamCreated": ".event_team_created",
    "EventTeamCreatedProperties": ".event_team_created_properties",
    "EventTeamCreatedType": ".event_team_created_type",
    "EventTeamMemberJoined": ".event_team_member_joined",
    "EventTeamMemberJoinedProperties": ".event_team_member_joined_properties",
    "EventTeamMemberJoinedType": ".event_team_member_joined_type",
    "EventTodoUpdated": ".event_todo_updated",
    "EventTodoUpdatedProperties": ".event_todo_updated_properties",
    "EventTodoUpdatedType": ".event_todo_updated_type",
    "EventTuiCommandExecute": ".event_tui_command_execute",
    "EventTuiCommandExecuteProperties": ".event_tui_command_execute_properties",
    "EventTuiCommandExecutePropertiesCommand": ".event_tui_command_execute_properties_command",
    "EventTuiCommandExecutePropertiesCommandZero": ".event_tui_command_execute_properties_command_zero",
    "EventTuiCommandExecuteType": ".event_tui_command_execute_type",
    "EventTuiInstructionsLoaded": ".event_tui_instructions_loaded",
    "EventTuiInstructionsLoadedProperties": ".event_tui_instructions_loaded_properties",
    "EventTuiInstructionsLoadedType": ".event_tui_instructions_loaded_type",
    "EventTuiPromptAppend": ".event_tui_prompt_append",
    "EventTuiPromptAppendProperties": ".event_tui_prompt_append_properties",
    "EventTuiPromptAppendType": ".event_tui_prompt_append_type",
    "EventTuiSessionSelect": ".event_tui_session_select",
    "EventTuiSessionSelectProperties": ".event_tui_session_select_properties",
    "EventTuiSessionSelectType": ".event_tui_session_select_type",
    "EventTuiToastShow": ".event_tui_toast_show",
    "EventTuiToastShowProperties": ".event_tui_toast_show_properties",
    "EventTuiToastShowPropertiesVariant": ".event_tui_toast_show_properties_variant",
    "EventTuiToastShowType": ".event_tui_toast_show_type",
    "EventVcsBranchUpdated": ".event_vcs_branch_updated",
    "EventVcsBranchUpdatedProperties": ".event_vcs_branch_updated_properties",
    "EventVcsBranchUpdatedType": ".event_vcs_branch_updated_type",
    "EventWorkflowAgentFailed": ".event_workflow_agent_failed",
    "EventWorkflowAgentFailedProperties": ".event_workflow_agent_failed_properties",
    "EventWorkflowAgentFailedPropertiesReason": ".event_workflow_agent_failed_properties_reason",
    "EventWorkflowAgentFailedType": ".event_workflow_agent_failed_type",
    "EventWorkflowChildFailed": ".event_workflow_child_failed",
    "EventWorkflowChildFailedProperties": ".event_workflow_child_failed_properties",
    "EventWorkflowChildFailedPropertiesStatus": ".event_workflow_child_failed_properties_status",
    "EventWorkflowChildFailedType": ".event_workflow_child_failed_type",
    "EventWorkflowFinished": ".event_workflow_finished",
    "EventWorkflowFinishedProperties": ".event_workflow_finished_properties",
    "EventWorkflowFinishedPropertiesStatus": ".event_workflow_finished_properties_status",
    "EventWorkflowFinishedType": ".event_workflow_finished_type",
    "EventWorkflowLog": ".event_workflow_log",
    "EventWorkflowLogProperties": ".event_workflow_log_properties",
    "EventWorkflowLogType": ".event_workflow_log_type",
    "EventWorkflowPhase": ".event_workflow_phase",
    "EventWorkflowPhaseProperties": ".event_workflow_phase_properties",
    "EventWorkflowPhaseType": ".event_workflow_phase_type",
    "EventWorkflowStarted": ".event_workflow_started",
    "EventWorkflowStartedProperties": ".event_workflow_started_properties",
    "EventWorkflowStartedType": ".event_workflow_started_type",
    "EventWorkspaceFailed": ".event_workspace_failed",
    "EventWorkspaceFailedProperties": ".event_workspace_failed_properties",
    "EventWorkspaceFailedType": ".event_workspace_failed_type",
    "EventWorkspaceReady": ".event_workspace_ready",
    "EventWorkspaceReadyProperties": ".event_workspace_ready_properties",
    "EventWorkspaceReadyType": ".event_workspace_ready_type",
    "EventWorkspaceRestore": ".event_workspace_restore",
    "EventWorkspaceRestoreProperties": ".event_workspace_restore_properties",
    "EventWorkspaceRestoreType": ".event_workspace_restore_type",
    "EventWorkspaceStatus": ".event_workspace_status",
    "EventWorkspaceStatusProperties": ".event_workspace_status_properties",
    "EventWorkspaceStatusPropertiesStatus": ".event_workspace_status_properties_status",
    "EventWorkspaceStatusType": ".event_workspace_status_type",
    "EventWorktreeFailed": ".event_worktree_failed",
    "EventWorktreeFailedProperties": ".event_worktree_failed_properties",
    "EventWorktreeFailedType": ".event_worktree_failed_type",
    "EventWorktreeReady": ".event_worktree_ready",
    "EventWorktreeReadyProperties": ".event_worktree_ready_properties",
    "EventWorktreeReadyType": ".event_worktree_ready_type",
    "EventWriterCachePerf": ".event_writer_cache_perf",
    "EventWriterCachePerfProperties": ".event_writer_cache_perf_properties",
    "EventWriterCachePerfPropertiesStatus": ".event_writer_cache_perf_properties_status",
    "EventWriterCachePerfType": ".event_writer_cache_perf_type",
    "Event_ActorRegistered": ".event",
    "Event_ActorStalled": ".event",
    "Event_ActorStatus": ".event",
    "Event_ActorStuck": ".event",
    "Event_BashInteractiveAsked": ".event",
    "Event_BashInteractiveReplied": ".event",
    "Event_CommandExecuted": ".event",
    "Event_FileEdited": ".event",
    "Event_FileWatcherUpdated": ".event",
    "Event_GlobalDisposed": ".event",
    "Event_HookExecuted": ".event",
    "Event_HookReactMaxReached": ".event",
    "Event_HookReactReentered": ".event",
    "Event_InboxArrived": ".event",
    "Event_InstallationUpdateAvailable": ".event",
    "Event_InstallationUpdated": ".event",
    "Event_LspClientDiagnostics": ".event",
    "Event_LspUpdated": ".event",
    "Event_McpBrowserOpenFailed": ".event",
    "Event_McpToolsChanged": ".event",
    "Event_MessagePartDelta": ".event",
    "Event_MessagePartRemoved": ".event",
    "Event_MessagePartUpdated": ".event",
    "Event_MessageRemoved": ".event",
    "Event_MessageUpdated": ".event",
    "Event_MetricsAgentRequest": ".event",
    "Event_MetricsModelCall": ".event",
    "Event_MetricsToolCall": ".event",
    "Event_MetricsTryBestDetected": ".event",
    "Event_PermissionAsked": ".event",
    "Event_PermissionReplied": ".event",
    "Event_ProjectUpdated": ".event",
    "Event_PtyCreated": ".event",
    "Event_PtyDeleted": ".event",
    "Event_PtyExited": ".event",
    "Event_PtyUpdated": ".event",
    "Event_QuestionAsked": ".event",
    "Event_QuestionRejected": ".event",
    "Event_QuestionReplied": ".event",
    "Event_ServerConnected": ".event",
    "Event_ServerInstanceDisposed": ".event",
    "Event_SessionCompacted": ".event",
    "Event_SessionCreated": ".event",
    "Event_SessionCwd": ".event",
    "Event_SessionDeleted": ".event",
    "Event_SessionDiff": ".event",
    "Event_SessionError": ".event",
    "Event_SessionGoal": ".event",
    "Event_SessionIdle": ".event",
    "Event_SessionRetryAttempt": ".event",
    "Event_SessionStatus": ".event",
    "Event_SessionTryBestDetected": ".event",
    "Event_SessionUpdated": ".event",
    "Event_TaskCreated": ".event",
    "Event_TaskUpdated": ".event",
    "Event_TeamCreated": ".event",
    "Event_TeamMemberJoined": ".event",
    "Event_TodoUpdated": ".event",
    "Event_TuiCommandExecute": ".event",
    "Event_TuiInstructionsLoaded": ".event",
    "Event_TuiPromptAppend": ".event",
    "Event_TuiSessionSelect": ".event",
    "Event_TuiToastShow": ".event",
    "Event_VcsBranchUpdated": ".event",
    "Event_WorkflowAgentFailed": ".event",
    "Event_WorkflowChildFailed": ".event",
    "Event_WorkflowFinished": ".event",
    "Event_WorkflowLog": ".event",
    "Event_WorkflowPhase": ".event",
    "Event_WorkflowStarted": ".event",
    "Event_WorkspaceFailed": ".event",
    "Event_WorkspaceReady": ".event",
    "Event_WorkspaceRestore": ".event",
    "Event_WorkspaceStatus": ".event",
    "Event_WorktreeFailed": ".event",
    "Event_WorktreeReady": ".event",
    "Event_WriterCachePerf": ".event",
    "ExperimentalConsoleListOrgsResponse": ".experimental_console_list_orgs_response",
    "ExperimentalConsoleListOrgsResponseOrgsItem": ".experimental_console_list_orgs_response_orgs_item",
    "ExperimentalTitleGenerateRequestModel": ".experimental_title_generate_request_model",
    "ExperimentalTitleGenerateRequestPartsItem": ".experimental_title_generate_request_parts_item",
    "ExperimentalTitleGenerateRequestPartsItemImage": ".experimental_title_generate_request_parts_item_image",
    "ExperimentalTitleGenerateRequestPartsItemImageMime": ".experimental_title_generate_request_parts_item_image_mime",
    "ExperimentalTitleGenerateRequestPartsItemText": ".experimental_title_generate_request_parts_item_text",
    "ExperimentalTitleGenerateRequestPartsItem_Image": ".experimental_title_generate_request_parts_item",
    "ExperimentalTitleGenerateRequestPartsItem_Text": ".experimental_title_generate_request_parts_item",
    "ExperimentalTitleGenerateResponse": ".experimental_title_generate_response",
    "ExperimentalTitleGenerateResponseStatus": ".experimental_title_generate_response_status",
    "ExperimentalWorkspaceAdaptorListResponseItem": ".experimental_workspace_adaptor_list_response_item",
    "ExperimentalWorkspaceSessionRestoreResponse": ".experimental_workspace_session_restore_response",
    "ExperimentalWorkspaceStatusResponseItem": ".experimental_workspace_status_response_item",
    "ExperimentalWorkspaceStatusResponseItemStatus": ".experimental_workspace_status_response_item_status",
    "File": ".file",
    "FileContent": ".file_content",
    "FileContentEncoding": ".file_content_encoding",
    "FileContentPatch": ".file_content_patch",
    "FileContentPatchHunksItem": ".file_content_patch_hunks_item",
    "FileContentType": ".file_content_type",
    "FileNode": ".file_node",
    "FileNodeType": ".file_node_type",
    "FilePart": ".file_part",
    "FilePartInput": ".file_part_input",
    "FilePartSource": ".file_part_source",
    "FilePartSourceText": ".file_part_source_text",
    "FilePartSource_File": ".file_part_source",
    "FilePartSource_Resource": ".file_part_source",
    "FilePartSource_Symbol": ".file_part_source",
    "FilePartType": ".file_part_type",
    "FileSource": ".file_source",
    "FileStatus": ".file_status",
    "FindFilesRequestDirs": ".find_files_request_dirs",
    "FindFilesRequestType": ".find_files_request_type",
    "FindTextResponseItem": ".find_text_response_item",
    "FindTextResponseItemLines": ".find_text_response_item_lines",
    "FindTextResponseItemPath": ".find_text_response_item_path",
    "FindTextResponseItemSubmatchesItem": ".find_text_response_item_submatches_item",
    "FindTextResponseItemSubmatchesItemMatch": ".find_text_response_item_submatches_item_match",
    "FormatterStatus": ".formatter_status",
    "GlobalEvent": ".global_event",
    "GlobalEventPayload": ".global_event_payload",
    "GlobalHealthResponse": ".global_health_response",
    "GlobalImportRunRequestSourcesItem": ".global_import_run_request_sources_item",
    "GlobalImportRunResponseValue": ".global_import_run_response_value",
    "GlobalImportScanResponseValue": ".global_import_scan_response_value",
    "GlobalSession": ".global_session",
    "GlobalSessionPrompt": ".global_session_prompt",
    "GlobalSessionPromptHarness": ".global_session_prompt_harness",
    "GlobalSessionPromptSystemMode": ".global_session_prompt_system_mode",
    "GlobalSessionRevert": ".global_session_revert",
    "GlobalSessionShare": ".global_session_share",
    "GlobalSessionSummary": ".global_session_summary",
    "GlobalSessionTime": ".global_session_time",
    "GlobalSessionTitleSource": ".global_session_title_source",
    "GlobalUpgradeResponse": ".global_upgrade_response",
    "GlobalUpgradeResponseError": ".global_upgrade_response_error",
    "GlobalUpgradeResponseVersion": ".global_upgrade_response_version",
    "HookProvenance": ".hook_provenance",
    "HookProvenanceHookPhase": ".hook_provenance_hook_phase",
    "InvalidOutputError": ".invalid_output_error",
    "InvalidOutputErrorData": ".invalid_output_error_data",
    "JsonSchema": ".json_schema",
    "LayoutConfig": ".layout_config",
    "LlmServerConfig": ".llm_server_config",
    "LogLevel": ".log_level",
    "LspStatus": ".lsp_status",
    "LspStatusStatus": ".lsp_status_status",
    "LspStatusStatusOne": ".lsp_status_status_one",
    "LspStatusStatusZero": ".lsp_status_status_zero",
    "MachineProvenance": ".machine_provenance",
    "McpAddRequestConfig": ".mcp_add_request_config",
    "McpAddRequestConfig_Local": ".mcp_add_request_config",
    "McpAddRequestConfig_Remote": ".mcp_add_request_config",
    "McpAuthRemoveResponse": ".mcp_auth_remove_response",
    "McpAuthStartResponse": ".mcp_auth_start_response",
    "McpLocalConfig": ".mcp_local_config",
    "McpOAuthConfig": ".mcp_o_auth_config",
    "McpRemoteConfig": ".mcp_remote_config",
    "McpRemoteConfigOauth": ".mcp_remote_config_oauth",
    "McpResource": ".mcp_resource",
    "McpSamplingPolicy": ".mcp_sampling_policy",
    "McpStatus": ".mcp_status",
    "McpStatusConnected": ".mcp_status_connected",
    "McpStatusDisabled": ".mcp_status_disabled",
    "McpStatusFailed": ".mcp_status_failed",
    "McpStatusNeedsAuth": ".mcp_status_needs_auth",
    "McpStatusNeedsClientRegistration": ".mcp_status_needs_client_registration",
    "McpStatusPending": ".mcp_status_pending",
    "McpStatus_Connected": ".mcp_status",
    "McpStatus_Disabled": ".mcp_status",
    "McpStatus_Failed": ".mcp_status",
    "McpStatus_NeedsAuth": ".mcp_status",
    "McpStatus_NeedsClientRegistration": ".mcp_status",
    "McpStatus_Pending": ".mcp_status",
    "Message": ".message",
    "MessageAbortedError": ".message_aborted_error",
    "MessageAbortedErrorData": ".message_aborted_error_data",
    "MessageOutputLengthError": ".message_output_length_error",
    "MessageOutputLengthErrorData": ".message_output_length_error_data",
    "Message_Assistant": ".message",
    "Message_User": ".message",
    "Model": ".model",
    "ModelApi": ".model_api",
    "ModelCachePromptTtl": ".model_cache_prompt_ttl",
    "ModelCapabilities": ".model_capabilities",
    "ModelCapabilitiesInput": ".model_capabilities_input",
    "ModelCapabilitiesInterleaved": ".model_capabilities_interleaved",
    "ModelCapabilitiesInterleavedField": ".model_capabilities_interleaved_field",
    "ModelCapabilitiesInterleavedFieldField": ".model_capabilities_interleaved_field_field",
    "ModelCapabilitiesOutput": ".model_capabilities_output",
    "ModelCost": ".model_cost",
    "ModelCostCache": ".model_cost_cache",
    "ModelCostExperimentalOver200K": ".model_cost_experimental_over200k",
    "ModelCostExperimentalOver200KCache": ".model_cost_experimental_over200k_cache",
    "ModelError": ".model_error",
    "ModelErrorData": ".model_error_data",
    "ModelLimit": ".model_limit",
    "ModelStatus": ".model_status",
    "NotFoundErrorBody": ".not_found_error_body",
    "NotFoundErrorBodyData": ".not_found_error_body_data",
    "NotFoundErrorBodyName": ".not_found_error_body_name",
    "OAuth": ".o_auth",
    "OutputFormat": ".output_format",
    "OutputFormatJsonSchema": ".output_format_json_schema",
    "OutputFormatText": ".output_format_text",
    "OutputFormat_JsonSchema": ".output_format",
    "OutputFormat_Text": ".output_format",
    "Part": ".part",
    "Part_Agent": ".part",
    "Part_Checkpoint": ".part",
    "Part_Compaction": ".part",
    "Part_File": ".part",
    "Part_Patch": ".part",
    "Part_Reasoning": ".part",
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
    "Project": ".project",
    "ProjectCommands": ".project_commands",
    "ProjectIcon": ".project_icon",
    "ProjectSummary": ".project_summary",
    "ProjectTime": ".project_time",
    "ProjectUpdateRequestCommands": ".project_update_request_commands",
    "ProjectUpdateRequestIcon": ".project_update_request_icon",
    "ProjectVcs": ".project_vcs",
    "Provenance": ".provenance",
    "Provider": ".provider",
    "ProviderAuthAuthorization": ".provider_auth_authorization",
    "ProviderAuthAuthorizationMethod": ".provider_auth_authorization_method",
    "ProviderAuthError": ".provider_auth_error",
    "ProviderAuthErrorData": ".provider_auth_error_data",
    "ProviderAuthMethod": ".provider_auth_method",
    "ProviderAuthMethodPromptsItem": ".provider_auth_method_prompts_item",
    "ProviderAuthMethodPromptsItemSelect": ".provider_auth_method_prompts_item_select",
    "ProviderAuthMethodPromptsItemSelectOptionsItem": ".provider_auth_method_prompts_item_select_options_item",
    "ProviderAuthMethodPromptsItemSelectWhen": ".provider_auth_method_prompts_item_select_when",
    "ProviderAuthMethodPromptsItemSelectWhenOp": ".provider_auth_method_prompts_item_select_when_op",
    "ProviderAuthMethodPromptsItemText": ".provider_auth_method_prompts_item_text",
    "ProviderAuthMethodPromptsItemTextWhen": ".provider_auth_method_prompts_item_text_when",
    "ProviderAuthMethodPromptsItemTextWhenOp": ".provider_auth_method_prompts_item_text_when_op",
    "ProviderAuthMethodPromptsItem_Select": ".provider_auth_method_prompts_item",
    "ProviderAuthMethodPromptsItem_Text": ".provider_auth_method_prompts_item",
    "ProviderAuthMethodType": ".provider_auth_method_type",
    "ProviderConfig": ".provider_config",
    "ProviderConfigModelsValue": ".provider_config_models_value",
    "ProviderConfigModelsValueCachePromptTtl": ".provider_config_models_value_cache_prompt_ttl",
    "ProviderConfigModelsValueCost": ".provider_config_models_value_cost",
    "ProviderConfigModelsValueCostContextOver200K": ".provider_config_models_value_cost_context_over200k",
    "ProviderConfigModelsValueInterleaved": ".provider_config_models_value_interleaved",
    "ProviderConfigModelsValueInterleavedField": ".provider_config_models_value_interleaved_field",
    "ProviderConfigModelsValueInterleavedFieldField": ".provider_config_models_value_interleaved_field_field",
    "ProviderConfigModelsValueLimit": ".provider_config_models_value_limit",
    "ProviderConfigModelsValueModalities": ".provider_config_models_value_modalities",
    "ProviderConfigModelsValueModalitiesInputItem": ".provider_config_models_value_modalities_input_item",
    "ProviderConfigModelsValueModalitiesOutputItem": ".provider_config_models_value_modalities_output_item",
    "ProviderConfigModelsValueProvider": ".provider_config_models_value_provider",
    "ProviderConfigModelsValueStatus": ".provider_config_models_value_status",
    "ProviderConfigModelsValueVariantsValue": ".provider_config_models_value_variants_value",
    "ProviderConfigOptions": ".provider_config_options",
    "ProviderConfigOptionsHeaderTimeout": ".provider_config_options_header_timeout",
    "ProviderConfigOptionsTimeout": ".provider_config_options_timeout",
    "ProviderConfigRetry": ".provider_config_retry",
    "ProviderConfigRetryMaxCandidate": ".provider_config_retry_max_candidate",
    "ProviderConfigRetryMaxCandidateMode": ".provider_config_retry_max_candidate_mode",
    "ProviderConfigRetryMaxJudge": ".provider_config_retry_max_judge",
    "ProviderConfigRetryMaxJudgeMode": ".provider_config_retry_max_judge_mode",
    "ProviderConfigRetryNetwork": ".provider_config_retry_network",
    "ProviderConfigRetryNetworkMode": ".provider_config_retry_network_mode",
    "ProviderConfigRetryRateLimit": ".provider_config_retry_rate_limit",
    "ProviderConfigRetryRateLimitMode": ".provider_config_retry_rate_limit_mode",
    "ProviderConfigRetryRequest": ".provider_config_retry_request",
    "ProviderConfigRetryRequestMode": ".provider_config_retry_request_mode",
    "ProviderConfigRetryServer": ".provider_config_retry_server",
    "ProviderConfigRetryServerMode": ".provider_config_retry_server_mode",
    "ProviderConfigRetryStream": ".provider_config_retry_stream",
    "ProviderConfigRetryStreamMode": ".provider_config_retry_stream_mode",
    "ProviderConfigRetryUnknown": ".provider_config_retry_unknown",
    "ProviderConfigRetryUnknownMode": ".provider_config_retry_unknown_mode",
    "ProviderListResponse": ".provider_list_response",
    "ProviderSource": ".provider_source",
    "Pty": ".pty",
    "PtyConnectTokenResponse": ".pty_connect_token_response",
    "PtyStatus": ".pty_status",
    "PtyUpdateRequestSize": ".pty_update_request_size",
    "QuestionAnswer": ".question_answer",
    "QuestionInfo": ".question_info",
    "QuestionOption": ".question_option",
    "QuestionRejected": ".question_rejected",
    "QuestionReplied": ".question_replied",
    "QuestionRequest": ".question_request",
    "QuestionTool": ".question_tool",
    "Range": ".range",
    "RangeEnd": ".range_end",
    "RangeStart": ".range_start",
    "ReasoningPart": ".reasoning_part",
    "ReasoningPartTime": ".reasoning_part_time",
    "ResourceSource": ".resource_source",
    "RetryPart": ".retry_part",
    "RetryPartTime": ".retry_part_time",
    "ServerConfig": ".server_config",
    "Session": ".session",
    "SessionAskResponse": ".session_ask_response",
    "SessionCommandRequestHarness": ".session_command_request_harness",
    "SessionCommandRequestPartsItem": ".session_command_request_parts_item",
    "SessionCommandRequestPartsItemFile": ".session_command_request_parts_item_file",
    "SessionCommandRequestPartsItemText": ".session_command_request_parts_item_text",
    "SessionCommandRequestPartsItemTextTime": ".session_command_request_parts_item_text_time",
    "SessionCommandRequestPartsItem_File": ".session_command_request_parts_item",
    "SessionCommandRequestPartsItem_Text": ".session_command_request_parts_item",
    "SessionCommandRequestSource": ".session_command_request_source",
    "SessionCommandRequestSystemMode": ".session_command_request_system_mode",
    "SessionCommandResponse": ".session_command_response",
    "SessionMessageResponse": ".session_message_response",
    "SessionMessagesResponseItem": ".session_messages_response_item",
    "SessionPredictResponse": ".session_predict_response",
    "SessionPrompt": ".session_prompt",
    "SessionPromptAsyncRequestHarness": ".session_prompt_async_request_harness",
    "SessionPromptAsyncRequestModel": ".session_prompt_async_request_model",
    "SessionPromptAsyncRequestPartsItem": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPartsItem_Agent": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPartsItem_File": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPartsItem_Subtask": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestPartsItem_Text": ".session_prompt_async_request_parts_item",
    "SessionPromptAsyncRequestSource": ".session_prompt_async_request_source",
    "SessionPromptAsyncRequestSystemMode": ".session_prompt_async_request_system_mode",
    "SessionPromptHarness": ".session_prompt_harness",
    "SessionPromptRequestHarness": ".session_prompt_request_harness",
    "SessionPromptRequestModel": ".session_prompt_request_model",
    "SessionPromptRequestPartsItem": ".session_prompt_request_parts_item",
    "SessionPromptRequestPartsItem_Agent": ".session_prompt_request_parts_item",
    "SessionPromptRequestPartsItem_File": ".session_prompt_request_parts_item",
    "SessionPromptRequestPartsItem_Subtask": ".session_prompt_request_parts_item",
    "SessionPromptRequestPartsItem_Text": ".session_prompt_request_parts_item",
    "SessionPromptRequestSource": ".session_prompt_request_source",
    "SessionPromptRequestSystemMode": ".session_prompt_request_system_mode",
    "SessionPromptResponse": ".session_prompt_response",
    "SessionPromptSystemMode": ".session_prompt_system_mode",
    "SessionRecoveryResponseItem": ".session_recovery_response_item",
    "SessionRecoveryResponseItemAssistant": ".session_recovery_response_item_assistant",
    "SessionRecoveryResponseItemParentUser": ".session_recovery_response_item_parent_user",
    "SessionRecoveryResponseItem_Assistant": ".session_recovery_response_item",
    "SessionRecoveryResponseItem_ParentUser": ".session_recovery_response_item",
    "SessionRevert": ".session_revert",
    "SessionShare": ".session_share",
    "SessionShellRequestModel": ".session_shell_request_model",
    "SessionShellResponse": ".session_shell_response",
    "SessionStatus": ".session_status",
    "SessionStatusBusy": ".session_status_busy",
    "SessionStatusIdle": ".session_status_idle",
    "SessionStatusNotice": ".session_status_notice",
    "SessionStatusRetry": ".session_status_retry",
    "SessionStatusRetryPhase": ".session_status_retry_phase",
    "SessionStatusRetryScope": ".session_status_retry_scope",
    "SessionStatus_Busy": ".session_status",
    "SessionStatus_Idle": ".session_status",
    "SessionStatus_Notice": ".session_status",
    "SessionStatus_Retry": ".session_status",
    "SessionSummary": ".session_summary",
    "SessionTaskResponseItem": ".session_task_response_item",
    "SessionTaskResponseItemStatus": ".session_task_response_item_status",
    "SessionTime": ".session_time",
    "SessionTitleSource": ".session_title_source",
    "SessionUpdateRequestTime": ".session_update_request_time",
    "SnapshotFileDiff": ".snapshot_file_diff",
    "SnapshotFileDiffStatus": ".snapshot_file_diff_status",
    "SnapshotPart": ".snapshot_part",
    "StepFinishPart": ".step_finish_part",
    "StepFinishPartTokens": ".step_finish_part_tokens",
    "StepFinishPartTokensCache": ".step_finish_part_tokens_cache",
    "StepStartPart": ".step_start_part",
    "StructuredOutputError": ".structured_output_error",
    "StructuredOutputErrorData": ".structured_output_error_data",
    "SubtaskPart": ".subtask_part",
    "SubtaskPartInput": ".subtask_part_input",
    "SubtaskPartInputModel": ".subtask_part_input_model",
    "SubtaskPartModel": ".subtask_part_model",
    "Symbol": ".symbol",
    "SymbolLocation": ".symbol_location",
    "SymbolSource": ".symbol_source",
    "SyncEventMessagePartRemoved": ".sync_event_message_part_removed",
    "SyncEventMessagePartRemovedAggregateId": ".sync_event_message_part_removed_aggregate_id",
    "SyncEventMessagePartRemovedData": ".sync_event_message_part_removed_data",
    "SyncEventMessagePartRemovedName": ".sync_event_message_part_removed_name",
    "SyncEventMessagePartRemovedType": ".sync_event_message_part_removed_type",
    "SyncEventMessagePartUpdated": ".sync_event_message_part_updated",
    "SyncEventMessagePartUpdatedAggregateId": ".sync_event_message_part_updated_aggregate_id",
    "SyncEventMessagePartUpdatedData": ".sync_event_message_part_updated_data",
    "SyncEventMessagePartUpdatedName": ".sync_event_message_part_updated_name",
    "SyncEventMessagePartUpdatedType": ".sync_event_message_part_updated_type",
    "SyncEventMessageRemoved": ".sync_event_message_removed",
    "SyncEventMessageRemovedAggregateId": ".sync_event_message_removed_aggregate_id",
    "SyncEventMessageRemovedData": ".sync_event_message_removed_data",
    "SyncEventMessageRemovedName": ".sync_event_message_removed_name",
    "SyncEventMessageRemovedType": ".sync_event_message_removed_type",
    "SyncEventMessageUpdated": ".sync_event_message_updated",
    "SyncEventMessageUpdatedAggregateId": ".sync_event_message_updated_aggregate_id",
    "SyncEventMessageUpdatedData": ".sync_event_message_updated_data",
    "SyncEventMessageUpdatedName": ".sync_event_message_updated_name",
    "SyncEventMessageUpdatedType": ".sync_event_message_updated_type",
    "SyncEventSessionCreated": ".sync_event_session_created",
    "SyncEventSessionCreatedAggregateId": ".sync_event_session_created_aggregate_id",
    "SyncEventSessionCreatedData": ".sync_event_session_created_data",
    "SyncEventSessionCreatedName": ".sync_event_session_created_name",
    "SyncEventSessionCreatedType": ".sync_event_session_created_type",
    "SyncEventSessionDeleted": ".sync_event_session_deleted",
    "SyncEventSessionDeletedAggregateId": ".sync_event_session_deleted_aggregate_id",
    "SyncEventSessionDeletedData": ".sync_event_session_deleted_data",
    "SyncEventSessionDeletedName": ".sync_event_session_deleted_name",
    "SyncEventSessionDeletedType": ".sync_event_session_deleted_type",
    "SyncEventSessionUpdated": ".sync_event_session_updated",
    "SyncEventSessionUpdatedAggregateId": ".sync_event_session_updated_aggregate_id",
    "SyncEventSessionUpdatedData": ".sync_event_session_updated_data",
    "SyncEventSessionUpdatedDataInfo": ".sync_event_session_updated_data_info",
    "SyncEventSessionUpdatedDataInfoPrompt": ".sync_event_session_updated_data_info_prompt",
    "SyncEventSessionUpdatedDataInfoPromptHarness": ".sync_event_session_updated_data_info_prompt_harness",
    "SyncEventSessionUpdatedDataInfoPromptSystemMode": ".sync_event_session_updated_data_info_prompt_system_mode",
    "SyncEventSessionUpdatedDataInfoRevert": ".sync_event_session_updated_data_info_revert",
    "SyncEventSessionUpdatedDataInfoShare": ".sync_event_session_updated_data_info_share",
    "SyncEventSessionUpdatedDataInfoSummary": ".sync_event_session_updated_data_info_summary",
    "SyncEventSessionUpdatedDataInfoTime": ".sync_event_session_updated_data_info_time",
    "SyncEventSessionUpdatedDataInfoTitleSource": ".sync_event_session_updated_data_info_title_source",
    "SyncEventSessionUpdatedName": ".sync_event_session_updated_name",
    "SyncEventSessionUpdatedType": ".sync_event_session_updated_type",
    "SyncHistoryListResponseItem": ".sync_history_list_response_item",
    "SyncReplayRequestEventsItem": ".sync_replay_request_events_item",
    "SyncReplayResponse": ".sync_replay_response",
    "TextPart": ".text_part",
    "TextPartInput": ".text_part_input",
    "TextPartInputTime": ".text_part_input_time",
    "TextPartTime": ".text_part_time",
    "TextToolCallError": ".text_tool_call_error",
    "TextToolCallErrorData": ".text_tool_call_error_data",
    "TitleSnapshot": ".title_snapshot",
    "TitleSnapshotTitleSource": ".title_snapshot_title_source",
    "Todo": ".todo",
    "ToolIDs": ".tool_i_ds",
    "ToolList": ".tool_list",
    "ToolListItem": ".tool_list_item",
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
    "TuiControlNextResponse": ".tui_control_next_response",
    "TuiPublishRequestBody": ".tui_publish_request_body",
    "TuiPublishRequestBody_TuiCommandExecute": ".tui_publish_request_body",
    "TuiPublishRequestBody_TuiInstructionsLoaded": ".tui_publish_request_body",
    "TuiPublishRequestBody_TuiPromptAppend": ".tui_publish_request_body",
    "TuiPublishRequestBody_TuiSessionSelect": ".tui_publish_request_body",
    "TuiPublishRequestBody_TuiToastShow": ".tui_publish_request_body",
    "TuiShowToastRequestVariant": ".tui_show_toast_request_variant",
    "UnknownError": ".unknown_error",
    "UnknownErrorData": ".unknown_error_data",
    "UserMessage": ".user_message",
    "UserMessageHarness": ".user_message_harness",
    "UserMessageModel": ".user_message_model",
    "UserMessageSummary": ".user_message_summary",
    "UserMessageSystemMode": ".user_message_system_mode",
    "UserMessageTime": ".user_message_time",
    "VcsDiffRequestMode": ".vcs_diff_request_mode",
    "VcsFileDiff": ".vcs_file_diff",
    "VcsFileDiffStatus": ".vcs_file_diff_status",
    "VcsInfo": ".vcs_info",
    "WellKnownAuth": ".well_known_auth",
    "WorkflowResumeResponse": ".workflow_resume_response",
    "WorkflowStructureResponse": ".workflow_structure_response",
    "WorkflowTranscriptResponse": ".workflow_transcript_response",
    "WorkflowTranscriptResponseTranscriptItem": ".workflow_transcript_response_transcript_item",
    "WorkflowTranscriptResponseTranscriptItemKind": ".workflow_transcript_response_transcript_item_kind",
    "Workspace": ".workspace",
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
    "Agent",
    "AgentConfig",
    "AgentConfigColor",
    "AgentConfigColorOne",
    "AgentConfigMode",
    "AgentMode",
    "AgentModel",
    "AgentPart",
    "AgentPartInput",
    "AgentPartInputSource",
    "AgentPartSource",
    "ApiAuth",
    "ApiError",
    "ApiErrorData",
    "ApiErrorName",
    "AppLogRequestLevel",
    "AppSkillsResponseItem",
    "AssistantMessage",
    "AssistantMessageActorResult",
    "AssistantMessageActorResultReportedStatus",
    "AssistantMessageError",
    "AssistantMessageError_ApiError",
    "AssistantMessageError_ContentFilterError",
    "AssistantMessageError_ContextOverflowError",
    "AssistantMessageError_InvalidOutputError",
    "AssistantMessageError_MessageAbortedError",
    "AssistantMessageError_MessageOutputLengthError",
    "AssistantMessageError_ModelError",
    "AssistantMessageError_ProviderAuthError",
    "AssistantMessageError_StructuredOutputError",
    "AssistantMessageError_TextToolCallError",
    "AssistantMessageError_UnknownError",
    "AssistantMessagePath",
    "AssistantMessageRole",
    "AssistantMessageTime",
    "AssistantMessageTokens",
    "AssistantMessageTokensCache",
    "Auth",
    "Auth_Api",
    "Auth_Oauth",
    "Auth_Wellknown",
    "BadRequestErrorBody",
    "BashInteractiveListResponseItem",
    "CheckpointPart",
    "Command",
    "CommandSource",
    "CompactionPart",
    "CompactionPartProjection",
    "CompactionPartProjectionCompactedToolCallsItem",
    "CompactionPartProjectionTrigger",
    "Config",
    "ConfigAgent",
    "ConfigAutoupdate",
    "ConfigAutoupdateOne",
    "ConfigCheckpoint",
    "ConfigCheckpointPushCaps",
    "ConfigCommandValue",
    "ConfigCompaction",
    "ConfigCompactionMaxContext",
    "ConfigCompactionMaxContextOneValue",
    "ConfigCompactionMaxContextZero",
    "ConfigCompose",
    "ConfigDistill",
    "ConfigDream",
    "ConfigEnterprise",
    "ConfigExperimental",
    "ConfigExperimentalLoopStreakRecovery",
    "ConfigExperimentalMaxMode",
    "ConfigExperimentalTryBest",
    "ConfigExperimentalUncommittedHint",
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
    "ConfigMemory",
    "ConfigMode",
    "ConfigModelGroupsValue",
    "ConfigModelGroupsValueDefault",
    "ConfigPluginItem",
    "ConfigProvidersResponse",
    "ConfigRetry",
    "ConfigRetryMaxCandidate",
    "ConfigRetryMaxCandidateMode",
    "ConfigRetryMaxJudge",
    "ConfigRetryMaxJudgeMode",
    "ConfigRetryNetwork",
    "ConfigRetryNetworkMode",
    "ConfigRetryRateLimit",
    "ConfigRetryRateLimitMode",
    "ConfigRetryRequest",
    "ConfigRetryRequestMode",
    "ConfigRetryServer",
    "ConfigRetryServerMode",
    "ConfigRetryStream",
    "ConfigRetryStreamMode",
    "ConfigRetryUnknown",
    "ConfigRetryUnknownMode",
    "ConfigShare",
    "ConfigSkills",
    "ConfigVoice",
    "ConfigWatcher",
    "ConfigWorkflow",
    "ConflictErrorBody",
    "ConflictErrorBodyData",
    "ConflictErrorBodyName",
    "ConsoleState",
    "ContentFilterError",
    "ContentFilterErrorData",
    "ContextOverflowError",
    "ContextOverflowErrorData",
    "Event",
    "EventActorRegistered",
    "EventActorRegisteredProperties",
    "EventActorRegisteredPropertiesMode",
    "EventActorRegisteredType",
    "EventActorStalled",
    "EventActorStalledProperties",
    "EventActorStalledType",
    "EventActorStatus",
    "EventActorStatusProperties",
    "EventActorStatusPropertiesLastOutcome",
    "EventActorStatusPropertiesStatus",
    "EventActorStatusType",
    "EventActorStuck",
    "EventActorStuckProperties",
    "EventActorStuckType",
    "EventBashInteractiveAsked",
    "EventBashInteractiveAskedProperties",
    "EventBashInteractiveAskedType",
    "EventBashInteractiveReplied",
    "EventBashInteractiveRepliedProperties",
    "EventBashInteractiveRepliedType",
    "EventCommandExecuted",
    "EventCommandExecutedProperties",
    "EventCommandExecutedType",
    "EventFileEdited",
    "EventFileEditedProperties",
    "EventFileEditedType",
    "EventFileWatcherUpdated",
    "EventFileWatcherUpdatedProperties",
    "EventFileWatcherUpdatedPropertiesEvent",
    "EventFileWatcherUpdatedPropertiesEventOne",
    "EventFileWatcherUpdatedPropertiesEventTwo",
    "EventFileWatcherUpdatedPropertiesEventZero",
    "EventFileWatcherUpdatedType",
    "EventGlobalDisposed",
    "EventGlobalDisposedProperties",
    "EventGlobalDisposedType",
    "EventHookExecuted",
    "EventHookExecutedProperties",
    "EventHookExecutedPropertiesEvent",
    "EventHookExecutedPropertiesOutcome",
    "EventHookExecutedType",
    "EventHookReactMaxReached",
    "EventHookReactMaxReachedProperties",
    "EventHookReactMaxReachedPropertiesPhase",
    "EventHookReactMaxReachedType",
    "EventHookReactReentered",
    "EventHookReactReenteredProperties",
    "EventHookReactReenteredPropertiesPhase",
    "EventHookReactReenteredType",
    "EventInboxArrived",
    "EventInboxArrivedProperties",
    "EventInboxArrivedType",
    "EventInstallationUpdateAvailable",
    "EventInstallationUpdateAvailableProperties",
    "EventInstallationUpdateAvailableType",
    "EventInstallationUpdated",
    "EventInstallationUpdatedProperties",
    "EventInstallationUpdatedType",
    "EventLspClientDiagnostics",
    "EventLspClientDiagnosticsProperties",
    "EventLspClientDiagnosticsType",
    "EventLspUpdated",
    "EventLspUpdatedProperties",
    "EventLspUpdatedType",
    "EventMcpBrowserOpenFailed",
    "EventMcpBrowserOpenFailedProperties",
    "EventMcpBrowserOpenFailedType",
    "EventMcpToolsChanged",
    "EventMcpToolsChangedProperties",
    "EventMcpToolsChangedType",
    "EventMessagePartDelta",
    "EventMessagePartDeltaProperties",
    "EventMessagePartDeltaType",
    "EventMessagePartRemoved",
    "EventMessagePartRemovedProperties",
    "EventMessagePartRemovedType",
    "EventMessagePartUpdated",
    "EventMessagePartUpdatedProperties",
    "EventMessagePartUpdatedType",
    "EventMessageRemoved",
    "EventMessageRemovedProperties",
    "EventMessageRemovedType",
    "EventMessageUpdated",
    "EventMessageUpdatedProperties",
    "EventMessageUpdatedType",
    "EventMetricsAgentRequest",
    "EventMetricsAgentRequestProperties",
    "EventMetricsAgentRequestType",
    "EventMetricsModelCall",
    "EventMetricsModelCallProperties",
    "EventMetricsModelCallType",
    "EventMetricsToolCall",
    "EventMetricsToolCallProperties",
    "EventMetricsToolCallPropertiesToolCallStatus",
    "EventMetricsToolCallType",
    "EventMetricsTryBestDetected",
    "EventMetricsTryBestDetectedProperties",
    "EventMetricsTryBestDetectedPropertiesAction",
    "EventMetricsTryBestDetectedPropertiesReason",
    "EventMetricsTryBestDetectedType",
    "EventPermissionAsked",
    "EventPermissionAskedType",
    "EventPermissionReplied",
    "EventPermissionRepliedProperties",
    "EventPermissionRepliedPropertiesReply",
    "EventPermissionRepliedType",
    "EventProjectUpdated",
    "EventProjectUpdatedType",
    "EventPtyCreated",
    "EventPtyCreatedProperties",
    "EventPtyCreatedType",
    "EventPtyDeleted",
    "EventPtyDeletedProperties",
    "EventPtyDeletedType",
    "EventPtyExited",
    "EventPtyExitedProperties",
    "EventPtyExitedType",
    "EventPtyUpdated",
    "EventPtyUpdatedProperties",
    "EventPtyUpdatedType",
    "EventQuestionAsked",
    "EventQuestionAskedType",
    "EventQuestionRejected",
    "EventQuestionRejectedType",
    "EventQuestionReplied",
    "EventQuestionRepliedType",
    "EventServerConnected",
    "EventServerConnectedProperties",
    "EventServerConnectedType",
    "EventServerInstanceDisposed",
    "EventServerInstanceDisposedProperties",
    "EventServerInstanceDisposedType",
    "EventSessionCompacted",
    "EventSessionCompactedProperties",
    "EventSessionCompactedType",
    "EventSessionCreated",
    "EventSessionCreatedProperties",
    "EventSessionCreatedType",
    "EventSessionCwd",
    "EventSessionCwdProperties",
    "EventSessionCwdType",
    "EventSessionDeleted",
    "EventSessionDeletedProperties",
    "EventSessionDeletedType",
    "EventSessionDiff",
    "EventSessionDiffProperties",
    "EventSessionDiffType",
    "EventSessionError",
    "EventSessionErrorProperties",
    "EventSessionErrorPropertiesError",
    "EventSessionErrorPropertiesError_ApiError",
    "EventSessionErrorPropertiesError_ContentFilterError",
    "EventSessionErrorPropertiesError_ContextOverflowError",
    "EventSessionErrorPropertiesError_InvalidOutputError",
    "EventSessionErrorPropertiesError_MessageAbortedError",
    "EventSessionErrorPropertiesError_MessageOutputLengthError",
    "EventSessionErrorPropertiesError_ModelError",
    "EventSessionErrorPropertiesError_ProviderAuthError",
    "EventSessionErrorPropertiesError_StructuredOutputError",
    "EventSessionErrorPropertiesError_TextToolCallError",
    "EventSessionErrorPropertiesError_UnknownError",
    "EventSessionErrorType",
    "EventSessionGoal",
    "EventSessionGoalProperties",
    "EventSessionGoalPropertiesGoal",
    "EventSessionGoalPropertiesLastVerdict",
    "EventSessionGoalType",
    "EventSessionIdle",
    "EventSessionIdleProperties",
    "EventSessionIdleType",
    "EventSessionRetryAttempt",
    "EventSessionRetryAttemptProperties",
    "EventSessionRetryAttemptPropertiesKind",
    "EventSessionRetryAttemptPropertiesPhase",
    "EventSessionRetryAttemptPropertiesScope",
    "EventSessionRetryAttemptType",
    "EventSessionStatus",
    "EventSessionStatusProperties",
    "EventSessionStatusType",
    "EventSessionTryBestDetected",
    "EventSessionTryBestDetectedProperties",
    "EventSessionTryBestDetectedPropertiesEvidence",
    "EventSessionTryBestDetectedPropertiesEvidenceAction",
    "EventSessionTryBestDetectedPropertiesReason",
    "EventSessionTryBestDetectedType",
    "EventSessionUpdated",
    "EventSessionUpdatedProperties",
    "EventSessionUpdatedType",
    "EventTaskCreated",
    "EventTaskCreatedProperties",
    "EventTaskCreatedPropertiesTask",
    "EventTaskCreatedPropertiesTaskStatus",
    "EventTaskCreatedType",
    "EventTaskUpdated",
    "EventTaskUpdatedProperties",
    "EventTaskUpdatedPropertiesKind",
    "EventTaskUpdatedPropertiesTask",
    "EventTaskUpdatedPropertiesTaskStatus",
    "EventTaskUpdatedType",
    "EventTeamCreated",
    "EventTeamCreatedProperties",
    "EventTeamCreatedType",
    "EventTeamMemberJoined",
    "EventTeamMemberJoinedProperties",
    "EventTeamMemberJoinedType",
    "EventTodoUpdated",
    "EventTodoUpdatedProperties",
    "EventTodoUpdatedType",
    "EventTuiCommandExecute",
    "EventTuiCommandExecuteProperties",
    "EventTuiCommandExecutePropertiesCommand",
    "EventTuiCommandExecutePropertiesCommandZero",
    "EventTuiCommandExecuteType",
    "EventTuiInstructionsLoaded",
    "EventTuiInstructionsLoadedProperties",
    "EventTuiInstructionsLoadedType",
    "EventTuiPromptAppend",
    "EventTuiPromptAppendProperties",
    "EventTuiPromptAppendType",
    "EventTuiSessionSelect",
    "EventTuiSessionSelectProperties",
    "EventTuiSessionSelectType",
    "EventTuiToastShow",
    "EventTuiToastShowProperties",
    "EventTuiToastShowPropertiesVariant",
    "EventTuiToastShowType",
    "EventVcsBranchUpdated",
    "EventVcsBranchUpdatedProperties",
    "EventVcsBranchUpdatedType",
    "EventWorkflowAgentFailed",
    "EventWorkflowAgentFailedProperties",
    "EventWorkflowAgentFailedPropertiesReason",
    "EventWorkflowAgentFailedType",
    "EventWorkflowChildFailed",
    "EventWorkflowChildFailedProperties",
    "EventWorkflowChildFailedPropertiesStatus",
    "EventWorkflowChildFailedType",
    "EventWorkflowFinished",
    "EventWorkflowFinishedProperties",
    "EventWorkflowFinishedPropertiesStatus",
    "EventWorkflowFinishedType",
    "EventWorkflowLog",
    "EventWorkflowLogProperties",
    "EventWorkflowLogType",
    "EventWorkflowPhase",
    "EventWorkflowPhaseProperties",
    "EventWorkflowPhaseType",
    "EventWorkflowStarted",
    "EventWorkflowStartedProperties",
    "EventWorkflowStartedType",
    "EventWorkspaceFailed",
    "EventWorkspaceFailedProperties",
    "EventWorkspaceFailedType",
    "EventWorkspaceReady",
    "EventWorkspaceReadyProperties",
    "EventWorkspaceReadyType",
    "EventWorkspaceRestore",
    "EventWorkspaceRestoreProperties",
    "EventWorkspaceRestoreType",
    "EventWorkspaceStatus",
    "EventWorkspaceStatusProperties",
    "EventWorkspaceStatusPropertiesStatus",
    "EventWorkspaceStatusType",
    "EventWorktreeFailed",
    "EventWorktreeFailedProperties",
    "EventWorktreeFailedType",
    "EventWorktreeReady",
    "EventWorktreeReadyProperties",
    "EventWorktreeReadyType",
    "EventWriterCachePerf",
    "EventWriterCachePerfProperties",
    "EventWriterCachePerfPropertiesStatus",
    "EventWriterCachePerfType",
    "Event_ActorRegistered",
    "Event_ActorStalled",
    "Event_ActorStatus",
    "Event_ActorStuck",
    "Event_BashInteractiveAsked",
    "Event_BashInteractiveReplied",
    "Event_CommandExecuted",
    "Event_FileEdited",
    "Event_FileWatcherUpdated",
    "Event_GlobalDisposed",
    "Event_HookExecuted",
    "Event_HookReactMaxReached",
    "Event_HookReactReentered",
    "Event_InboxArrived",
    "Event_InstallationUpdateAvailable",
    "Event_InstallationUpdated",
    "Event_LspClientDiagnostics",
    "Event_LspUpdated",
    "Event_McpBrowserOpenFailed",
    "Event_McpToolsChanged",
    "Event_MessagePartDelta",
    "Event_MessagePartRemoved",
    "Event_MessagePartUpdated",
    "Event_MessageRemoved",
    "Event_MessageUpdated",
    "Event_MetricsAgentRequest",
    "Event_MetricsModelCall",
    "Event_MetricsToolCall",
    "Event_MetricsTryBestDetected",
    "Event_PermissionAsked",
    "Event_PermissionReplied",
    "Event_ProjectUpdated",
    "Event_PtyCreated",
    "Event_PtyDeleted",
    "Event_PtyExited",
    "Event_PtyUpdated",
    "Event_QuestionAsked",
    "Event_QuestionRejected",
    "Event_QuestionReplied",
    "Event_ServerConnected",
    "Event_ServerInstanceDisposed",
    "Event_SessionCompacted",
    "Event_SessionCreated",
    "Event_SessionCwd",
    "Event_SessionDeleted",
    "Event_SessionDiff",
    "Event_SessionError",
    "Event_SessionGoal",
    "Event_SessionIdle",
    "Event_SessionRetryAttempt",
    "Event_SessionStatus",
    "Event_SessionTryBestDetected",
    "Event_SessionUpdated",
    "Event_TaskCreated",
    "Event_TaskUpdated",
    "Event_TeamCreated",
    "Event_TeamMemberJoined",
    "Event_TodoUpdated",
    "Event_TuiCommandExecute",
    "Event_TuiInstructionsLoaded",
    "Event_TuiPromptAppend",
    "Event_TuiSessionSelect",
    "Event_TuiToastShow",
    "Event_VcsBranchUpdated",
    "Event_WorkflowAgentFailed",
    "Event_WorkflowChildFailed",
    "Event_WorkflowFinished",
    "Event_WorkflowLog",
    "Event_WorkflowPhase",
    "Event_WorkflowStarted",
    "Event_WorkspaceFailed",
    "Event_WorkspaceReady",
    "Event_WorkspaceRestore",
    "Event_WorkspaceStatus",
    "Event_WorktreeFailed",
    "Event_WorktreeReady",
    "Event_WriterCachePerf",
    "ExperimentalConsoleListOrgsResponse",
    "ExperimentalConsoleListOrgsResponseOrgsItem",
    "ExperimentalTitleGenerateRequestModel",
    "ExperimentalTitleGenerateRequestPartsItem",
    "ExperimentalTitleGenerateRequestPartsItemImage",
    "ExperimentalTitleGenerateRequestPartsItemImageMime",
    "ExperimentalTitleGenerateRequestPartsItemText",
    "ExperimentalTitleGenerateRequestPartsItem_Image",
    "ExperimentalTitleGenerateRequestPartsItem_Text",
    "ExperimentalTitleGenerateResponse",
    "ExperimentalTitleGenerateResponseStatus",
    "ExperimentalWorkspaceAdaptorListResponseItem",
    "ExperimentalWorkspaceSessionRestoreResponse",
    "ExperimentalWorkspaceStatusResponseItem",
    "ExperimentalWorkspaceStatusResponseItemStatus",
    "File",
    "FileContent",
    "FileContentEncoding",
    "FileContentPatch",
    "FileContentPatchHunksItem",
    "FileContentType",
    "FileNode",
    "FileNodeType",
    "FilePart",
    "FilePartInput",
    "FilePartSource",
    "FilePartSourceText",
    "FilePartSource_File",
    "FilePartSource_Resource",
    "FilePartSource_Symbol",
    "FilePartType",
    "FileSource",
    "FileStatus",
    "FindFilesRequestDirs",
    "FindFilesRequestType",
    "FindTextResponseItem",
    "FindTextResponseItemLines",
    "FindTextResponseItemPath",
    "FindTextResponseItemSubmatchesItem",
    "FindTextResponseItemSubmatchesItemMatch",
    "FormatterStatus",
    "GlobalEvent",
    "GlobalEventPayload",
    "GlobalHealthResponse",
    "GlobalImportRunRequestSourcesItem",
    "GlobalImportRunResponseValue",
    "GlobalImportScanResponseValue",
    "GlobalSession",
    "GlobalSessionPrompt",
    "GlobalSessionPromptHarness",
    "GlobalSessionPromptSystemMode",
    "GlobalSessionRevert",
    "GlobalSessionShare",
    "GlobalSessionSummary",
    "GlobalSessionTime",
    "GlobalSessionTitleSource",
    "GlobalUpgradeResponse",
    "GlobalUpgradeResponseError",
    "GlobalUpgradeResponseVersion",
    "HookProvenance",
    "HookProvenanceHookPhase",
    "InvalidOutputError",
    "InvalidOutputErrorData",
    "JsonSchema",
    "LayoutConfig",
    "LlmServerConfig",
    "LogLevel",
    "LspStatus",
    "LspStatusStatus",
    "LspStatusStatusOne",
    "LspStatusStatusZero",
    "MachineProvenance",
    "McpAddRequestConfig",
    "McpAddRequestConfig_Local",
    "McpAddRequestConfig_Remote",
    "McpAuthRemoveResponse",
    "McpAuthStartResponse",
    "McpLocalConfig",
    "McpOAuthConfig",
    "McpRemoteConfig",
    "McpRemoteConfigOauth",
    "McpResource",
    "McpSamplingPolicy",
    "McpStatus",
    "McpStatusConnected",
    "McpStatusDisabled",
    "McpStatusFailed",
    "McpStatusNeedsAuth",
    "McpStatusNeedsClientRegistration",
    "McpStatusPending",
    "McpStatus_Connected",
    "McpStatus_Disabled",
    "McpStatus_Failed",
    "McpStatus_NeedsAuth",
    "McpStatus_NeedsClientRegistration",
    "McpStatus_Pending",
    "Message",
    "MessageAbortedError",
    "MessageAbortedErrorData",
    "MessageOutputLengthError",
    "MessageOutputLengthErrorData",
    "Message_Assistant",
    "Message_User",
    "Model",
    "ModelApi",
    "ModelCachePromptTtl",
    "ModelCapabilities",
    "ModelCapabilitiesInput",
    "ModelCapabilitiesInterleaved",
    "ModelCapabilitiesInterleavedField",
    "ModelCapabilitiesInterleavedFieldField",
    "ModelCapabilitiesOutput",
    "ModelCost",
    "ModelCostCache",
    "ModelCostExperimentalOver200K",
    "ModelCostExperimentalOver200KCache",
    "ModelError",
    "ModelErrorData",
    "ModelLimit",
    "ModelStatus",
    "NotFoundErrorBody",
    "NotFoundErrorBodyData",
    "NotFoundErrorBodyName",
    "OAuth",
    "OutputFormat",
    "OutputFormatJsonSchema",
    "OutputFormatText",
    "OutputFormat_JsonSchema",
    "OutputFormat_Text",
    "Part",
    "Part_Agent",
    "Part_Checkpoint",
    "Part_Compaction",
    "Part_File",
    "Part_Patch",
    "Part_Reasoning",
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
    "Project",
    "ProjectCommands",
    "ProjectIcon",
    "ProjectSummary",
    "ProjectTime",
    "ProjectUpdateRequestCommands",
    "ProjectUpdateRequestIcon",
    "ProjectVcs",
    "Provenance",
    "Provider",
    "ProviderAuthAuthorization",
    "ProviderAuthAuthorizationMethod",
    "ProviderAuthError",
    "ProviderAuthErrorData",
    "ProviderAuthMethod",
    "ProviderAuthMethodPromptsItem",
    "ProviderAuthMethodPromptsItemSelect",
    "ProviderAuthMethodPromptsItemSelectOptionsItem",
    "ProviderAuthMethodPromptsItemSelectWhen",
    "ProviderAuthMethodPromptsItemSelectWhenOp",
    "ProviderAuthMethodPromptsItemText",
    "ProviderAuthMethodPromptsItemTextWhen",
    "ProviderAuthMethodPromptsItemTextWhenOp",
    "ProviderAuthMethodPromptsItem_Select",
    "ProviderAuthMethodPromptsItem_Text",
    "ProviderAuthMethodType",
    "ProviderConfig",
    "ProviderConfigModelsValue",
    "ProviderConfigModelsValueCachePromptTtl",
    "ProviderConfigModelsValueCost",
    "ProviderConfigModelsValueCostContextOver200K",
    "ProviderConfigModelsValueInterleaved",
    "ProviderConfigModelsValueInterleavedField",
    "ProviderConfigModelsValueInterleavedFieldField",
    "ProviderConfigModelsValueLimit",
    "ProviderConfigModelsValueModalities",
    "ProviderConfigModelsValueModalitiesInputItem",
    "ProviderConfigModelsValueModalitiesOutputItem",
    "ProviderConfigModelsValueProvider",
    "ProviderConfigModelsValueStatus",
    "ProviderConfigModelsValueVariantsValue",
    "ProviderConfigOptions",
    "ProviderConfigOptionsHeaderTimeout",
    "ProviderConfigOptionsTimeout",
    "ProviderConfigRetry",
    "ProviderConfigRetryMaxCandidate",
    "ProviderConfigRetryMaxCandidateMode",
    "ProviderConfigRetryMaxJudge",
    "ProviderConfigRetryMaxJudgeMode",
    "ProviderConfigRetryNetwork",
    "ProviderConfigRetryNetworkMode",
    "ProviderConfigRetryRateLimit",
    "ProviderConfigRetryRateLimitMode",
    "ProviderConfigRetryRequest",
    "ProviderConfigRetryRequestMode",
    "ProviderConfigRetryServer",
    "ProviderConfigRetryServerMode",
    "ProviderConfigRetryStream",
    "ProviderConfigRetryStreamMode",
    "ProviderConfigRetryUnknown",
    "ProviderConfigRetryUnknownMode",
    "ProviderListResponse",
    "ProviderSource",
    "Pty",
    "PtyConnectTokenResponse",
    "PtyStatus",
    "PtyUpdateRequestSize",
    "QuestionAnswer",
    "QuestionInfo",
    "QuestionOption",
    "QuestionRejected",
    "QuestionReplied",
    "QuestionRequest",
    "QuestionTool",
    "Range",
    "RangeEnd",
    "RangeStart",
    "ReasoningPart",
    "ReasoningPartTime",
    "ResourceSource",
    "RetryPart",
    "RetryPartTime",
    "ServerConfig",
    "Session",
    "SessionAskResponse",
    "SessionCommandRequestHarness",
    "SessionCommandRequestPartsItem",
    "SessionCommandRequestPartsItemFile",
    "SessionCommandRequestPartsItemText",
    "SessionCommandRequestPartsItemTextTime",
    "SessionCommandRequestPartsItem_File",
    "SessionCommandRequestPartsItem_Text",
    "SessionCommandRequestSource",
    "SessionCommandRequestSystemMode",
    "SessionCommandResponse",
    "SessionMessageResponse",
    "SessionMessagesResponseItem",
    "SessionPredictResponse",
    "SessionPrompt",
    "SessionPromptAsyncRequestHarness",
    "SessionPromptAsyncRequestModel",
    "SessionPromptAsyncRequestPartsItem",
    "SessionPromptAsyncRequestPartsItem_Agent",
    "SessionPromptAsyncRequestPartsItem_File",
    "SessionPromptAsyncRequestPartsItem_Subtask",
    "SessionPromptAsyncRequestPartsItem_Text",
    "SessionPromptAsyncRequestSource",
    "SessionPromptAsyncRequestSystemMode",
    "SessionPromptHarness",
    "SessionPromptRequestHarness",
    "SessionPromptRequestModel",
    "SessionPromptRequestPartsItem",
    "SessionPromptRequestPartsItem_Agent",
    "SessionPromptRequestPartsItem_File",
    "SessionPromptRequestPartsItem_Subtask",
    "SessionPromptRequestPartsItem_Text",
    "SessionPromptRequestSource",
    "SessionPromptRequestSystemMode",
    "SessionPromptResponse",
    "SessionPromptSystemMode",
    "SessionRecoveryResponseItem",
    "SessionRecoveryResponseItemAssistant",
    "SessionRecoveryResponseItemParentUser",
    "SessionRecoveryResponseItem_Assistant",
    "SessionRecoveryResponseItem_ParentUser",
    "SessionRevert",
    "SessionShare",
    "SessionShellRequestModel",
    "SessionShellResponse",
    "SessionStatus",
    "SessionStatusBusy",
    "SessionStatusIdle",
    "SessionStatusNotice",
    "SessionStatusRetry",
    "SessionStatusRetryPhase",
    "SessionStatusRetryScope",
    "SessionStatus_Busy",
    "SessionStatus_Idle",
    "SessionStatus_Notice",
    "SessionStatus_Retry",
    "SessionSummary",
    "SessionTaskResponseItem",
    "SessionTaskResponseItemStatus",
    "SessionTime",
    "SessionTitleSource",
    "SessionUpdateRequestTime",
    "SnapshotFileDiff",
    "SnapshotFileDiffStatus",
    "SnapshotPart",
    "StepFinishPart",
    "StepFinishPartTokens",
    "StepFinishPartTokensCache",
    "StepStartPart",
    "StructuredOutputError",
    "StructuredOutputErrorData",
    "SubtaskPart",
    "SubtaskPartInput",
    "SubtaskPartInputModel",
    "SubtaskPartModel",
    "Symbol",
    "SymbolLocation",
    "SymbolSource",
    "SyncEventMessagePartRemoved",
    "SyncEventMessagePartRemovedAggregateId",
    "SyncEventMessagePartRemovedData",
    "SyncEventMessagePartRemovedName",
    "SyncEventMessagePartRemovedType",
    "SyncEventMessagePartUpdated",
    "SyncEventMessagePartUpdatedAggregateId",
    "SyncEventMessagePartUpdatedData",
    "SyncEventMessagePartUpdatedName",
    "SyncEventMessagePartUpdatedType",
    "SyncEventMessageRemoved",
    "SyncEventMessageRemovedAggregateId",
    "SyncEventMessageRemovedData",
    "SyncEventMessageRemovedName",
    "SyncEventMessageRemovedType",
    "SyncEventMessageUpdated",
    "SyncEventMessageUpdatedAggregateId",
    "SyncEventMessageUpdatedData",
    "SyncEventMessageUpdatedName",
    "SyncEventMessageUpdatedType",
    "SyncEventSessionCreated",
    "SyncEventSessionCreatedAggregateId",
    "SyncEventSessionCreatedData",
    "SyncEventSessionCreatedName",
    "SyncEventSessionCreatedType",
    "SyncEventSessionDeleted",
    "SyncEventSessionDeletedAggregateId",
    "SyncEventSessionDeletedData",
    "SyncEventSessionDeletedName",
    "SyncEventSessionDeletedType",
    "SyncEventSessionUpdated",
    "SyncEventSessionUpdatedAggregateId",
    "SyncEventSessionUpdatedData",
    "SyncEventSessionUpdatedDataInfo",
    "SyncEventSessionUpdatedDataInfoPrompt",
    "SyncEventSessionUpdatedDataInfoPromptHarness",
    "SyncEventSessionUpdatedDataInfoPromptSystemMode",
    "SyncEventSessionUpdatedDataInfoRevert",
    "SyncEventSessionUpdatedDataInfoShare",
    "SyncEventSessionUpdatedDataInfoSummary",
    "SyncEventSessionUpdatedDataInfoTime",
    "SyncEventSessionUpdatedDataInfoTitleSource",
    "SyncEventSessionUpdatedName",
    "SyncEventSessionUpdatedType",
    "SyncHistoryListResponseItem",
    "SyncReplayRequestEventsItem",
    "SyncReplayResponse",
    "TextPart",
    "TextPartInput",
    "TextPartInputTime",
    "TextPartTime",
    "TextToolCallError",
    "TextToolCallErrorData",
    "TitleSnapshot",
    "TitleSnapshotTitleSource",
    "Todo",
    "ToolIDs",
    "ToolList",
    "ToolListItem",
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
    "TuiControlNextResponse",
    "TuiPublishRequestBody",
    "TuiPublishRequestBody_TuiCommandExecute",
    "TuiPublishRequestBody_TuiInstructionsLoaded",
    "TuiPublishRequestBody_TuiPromptAppend",
    "TuiPublishRequestBody_TuiSessionSelect",
    "TuiPublishRequestBody_TuiToastShow",
    "TuiShowToastRequestVariant",
    "UnknownError",
    "UnknownErrorData",
    "UserMessage",
    "UserMessageHarness",
    "UserMessageModel",
    "UserMessageSummary",
    "UserMessageSystemMode",
    "UserMessageTime",
    "VcsDiffRequestMode",
    "VcsFileDiff",
    "VcsFileDiffStatus",
    "VcsInfo",
    "WellKnownAuth",
    "WorkflowResumeResponse",
    "WorkflowStructureResponse",
    "WorkflowTranscriptResponse",
    "WorkflowTranscriptResponseTranscriptItem",
    "WorkflowTranscriptResponseTranscriptItemKind",
    "Workspace",
    "Worktree",
]
