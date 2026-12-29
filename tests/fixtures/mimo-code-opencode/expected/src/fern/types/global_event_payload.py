

import typing

from .event_actor_registered import EventActorRegistered
from .event_actor_stalled import EventActorStalled
from .event_actor_status import EventActorStatus
from .event_actor_stuck import EventActorStuck
from .event_bash_interactive_asked import EventBashInteractiveAsked
from .event_bash_interactive_replied import EventBashInteractiveReplied
from .event_command_executed import EventCommandExecuted
from .event_file_edited import EventFileEdited
from .event_file_watcher_updated import EventFileWatcherUpdated
from .event_global_disposed import EventGlobalDisposed
from .event_hook_executed import EventHookExecuted
from .event_hook_react_max_reached import EventHookReactMaxReached
from .event_hook_react_reentered import EventHookReactReentered
from .event_inbox_arrived import EventInboxArrived
from .event_installation_update_available import EventInstallationUpdateAvailable
from .event_installation_updated import EventInstallationUpdated
from .event_lsp_client_diagnostics import EventLspClientDiagnostics
from .event_lsp_updated import EventLspUpdated
from .event_mcp_browser_open_failed import EventMcpBrowserOpenFailed
from .event_mcp_tools_changed import EventMcpToolsChanged
from .event_message_part_delta import EventMessagePartDelta
from .event_message_part_removed import EventMessagePartRemoved
from .event_message_part_updated import EventMessagePartUpdated
from .event_message_removed import EventMessageRemoved
from .event_message_updated import EventMessageUpdated
from .event_metrics_agent_request import EventMetricsAgentRequest
from .event_metrics_model_call import EventMetricsModelCall
from .event_metrics_tool_call import EventMetricsToolCall
from .event_metrics_try_best_detected import EventMetricsTryBestDetected
from .event_permission_asked import EventPermissionAsked
from .event_permission_replied import EventPermissionReplied
from .event_project_updated import EventProjectUpdated
from .event_pty_created import EventPtyCreated
from .event_pty_deleted import EventPtyDeleted
from .event_pty_exited import EventPtyExited
from .event_pty_updated import EventPtyUpdated
from .event_question_asked import EventQuestionAsked
from .event_question_rejected import EventQuestionRejected
from .event_question_replied import EventQuestionReplied
from .event_server_connected import EventServerConnected
from .event_server_instance_disposed import EventServerInstanceDisposed
from .event_session_compacted import EventSessionCompacted
from .event_session_created import EventSessionCreated
from .event_session_cwd import EventSessionCwd
from .event_session_deleted import EventSessionDeleted
from .event_session_diff import EventSessionDiff
from .event_session_error import EventSessionError
from .event_session_goal import EventSessionGoal
from .event_session_idle import EventSessionIdle
from .event_session_retry_attempt import EventSessionRetryAttempt
from .event_session_status import EventSessionStatus
from .event_session_try_best_detected import EventSessionTryBestDetected
from .event_session_updated import EventSessionUpdated
from .event_task_created import EventTaskCreated
from .event_task_updated import EventTaskUpdated
from .event_team_created import EventTeamCreated
from .event_team_member_joined import EventTeamMemberJoined
from .event_todo_updated import EventTodoUpdated
from .event_tui_command_execute import EventTuiCommandExecute
from .event_tui_instructions_loaded import EventTuiInstructionsLoaded
from .event_tui_prompt_append import EventTuiPromptAppend
from .event_tui_session_select import EventTuiSessionSelect
from .event_tui_toast_show import EventTuiToastShow
from .event_vcs_branch_updated import EventVcsBranchUpdated
from .event_workflow_agent_failed import EventWorkflowAgentFailed
from .event_workflow_child_failed import EventWorkflowChildFailed
from .event_workflow_finished import EventWorkflowFinished
from .event_workflow_log import EventWorkflowLog
from .event_workflow_phase import EventWorkflowPhase
from .event_workflow_started import EventWorkflowStarted
from .event_workspace_failed import EventWorkspaceFailed
from .event_workspace_ready import EventWorkspaceReady
from .event_workspace_restore import EventWorkspaceRestore
from .event_workspace_status import EventWorkspaceStatus
from .event_worktree_failed import EventWorktreeFailed
from .event_worktree_ready import EventWorktreeReady
from .event_writer_cache_perf import EventWriterCachePerf
from .sync_event_message_part_removed import SyncEventMessagePartRemoved
from .sync_event_message_part_updated import SyncEventMessagePartUpdated
from .sync_event_message_removed import SyncEventMessageRemoved
from .sync_event_message_updated import SyncEventMessageUpdated
from .sync_event_session_created import SyncEventSessionCreated
from .sync_event_session_deleted import SyncEventSessionDeleted
from .sync_event_session_updated import SyncEventSessionUpdated

GlobalEventPayload = typing.Union[
    EventServerConnected,
    EventGlobalDisposed,
    EventActorRegistered,
    EventActorStatus,
    EventActorStuck,
    EventActorStalled,
    EventWriterCachePerf,
    EventInboxArrived,
    EventTaskCreated,
    EventTaskUpdated,
    EventTuiPromptAppend,
    EventTuiCommandExecute,
    EventTuiToastShow,
    EventTuiSessionSelect,
    EventTuiInstructionsLoaded,
    EventMetricsModelCall,
    EventMetricsToolCall,
    EventMetricsAgentRequest,
    EventMetricsTryBestDetected,
    EventTeamCreated,
    EventTeamMemberJoined,
    EventWorkflowPhase,
    EventWorkflowLog,
    EventWorkflowStarted,
    EventWorkflowFinished,
    EventWorkflowAgentFailed,
    EventWorkflowChildFailed,
    EventProjectUpdated,
    EventServerInstanceDisposed,
    EventFileEdited,
    EventFileWatcherUpdated,
    EventLspClientDiagnostics,
    EventLspUpdated,
    EventInstallationUpdated,
    EventInstallationUpdateAvailable,
    EventMessagePartDelta,
    EventPermissionAsked,
    EventPermissionReplied,
    EventSessionDiff,
    EventSessionError,
    EventSessionRetryAttempt,
    EventSessionTryBestDetected,
    EventHookExecuted,
    EventHookReactReentered,
    EventHookReactMaxReached,
    EventQuestionAsked,
    EventQuestionReplied,
    EventQuestionRejected,
    EventSessionCwd,
    EventBashInteractiveAsked,
    EventBashInteractiveReplied,
    EventSessionStatus,
    EventSessionIdle,
    EventVcsBranchUpdated,
    EventMcpToolsChanged,
    EventMcpBrowserOpenFailed,
    EventCommandExecuted,
    EventWorktreeReady,
    EventWorktreeFailed,
    EventTodoUpdated,
    EventSessionGoal,
    EventSessionCompacted,
    EventPtyCreated,
    EventPtyUpdated,
    EventPtyExited,
    EventPtyDeleted,
    EventWorkspaceReady,
    EventWorkspaceFailed,
    EventWorkspaceRestore,
    EventWorkspaceStatus,
    EventMessageUpdated,
    EventMessageRemoved,
    EventMessagePartUpdated,
    EventMessagePartRemoved,
    EventSessionUpdated,
    EventSessionCreated,
    EventSessionDeleted,
    SyncEventMessageUpdated,
    SyncEventMessageRemoved,
    SyncEventMessagePartUpdated,
    SyncEventMessagePartRemoved,
    SyncEventSessionCreated,
    SyncEventSessionUpdated,
    SyncEventSessionDeleted,
]
