

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_actor_registered_properties import EventActorRegisteredProperties
from .event_actor_stalled_properties import EventActorStalledProperties
from .event_actor_status_properties import EventActorStatusProperties
from .event_actor_stuck_properties import EventActorStuckProperties
from .event_bash_interactive_asked_properties import EventBashInteractiveAskedProperties
from .event_bash_interactive_replied_properties import EventBashInteractiveRepliedProperties
from .event_command_executed_properties import EventCommandExecutedProperties
from .event_file_edited_properties import EventFileEditedProperties
from .event_file_watcher_updated_properties import EventFileWatcherUpdatedProperties
from .event_global_disposed_properties import EventGlobalDisposedProperties
from .event_hook_executed_properties import EventHookExecutedProperties
from .event_hook_react_max_reached_properties import EventHookReactMaxReachedProperties
from .event_hook_react_reentered_properties import EventHookReactReenteredProperties
from .event_inbox_arrived_properties import EventInboxArrivedProperties
from .event_installation_update_available_properties import EventInstallationUpdateAvailableProperties
from .event_installation_updated_properties import EventInstallationUpdatedProperties
from .event_lsp_client_diagnostics_properties import EventLspClientDiagnosticsProperties
from .event_lsp_updated_properties import EventLspUpdatedProperties
from .event_mcp_browser_open_failed_properties import EventMcpBrowserOpenFailedProperties
from .event_mcp_tools_changed_properties import EventMcpToolsChangedProperties
from .event_message_part_delta_properties import EventMessagePartDeltaProperties
from .event_message_part_removed_properties import EventMessagePartRemovedProperties
from .event_message_part_updated_properties import EventMessagePartUpdatedProperties
from .event_message_removed_properties import EventMessageRemovedProperties
from .event_message_updated_properties import EventMessageUpdatedProperties
from .event_metrics_agent_request_properties import EventMetricsAgentRequestProperties
from .event_metrics_model_call_properties import EventMetricsModelCallProperties
from .event_metrics_tool_call_properties import EventMetricsToolCallProperties
from .event_metrics_try_best_detected_properties import EventMetricsTryBestDetectedProperties
from .event_permission_replied_properties import EventPermissionRepliedProperties
from .event_pty_created_properties import EventPtyCreatedProperties
from .event_pty_deleted_properties import EventPtyDeletedProperties
from .event_pty_exited_properties import EventPtyExitedProperties
from .event_pty_updated_properties import EventPtyUpdatedProperties
from .event_server_connected_properties import EventServerConnectedProperties
from .event_server_instance_disposed_properties import EventServerInstanceDisposedProperties
from .event_session_compacted_properties import EventSessionCompactedProperties
from .event_session_created_properties import EventSessionCreatedProperties
from .event_session_cwd_properties import EventSessionCwdProperties
from .event_session_deleted_properties import EventSessionDeletedProperties
from .event_session_diff_properties import EventSessionDiffProperties
from .event_session_error_properties import EventSessionErrorProperties
from .event_session_goal_properties import EventSessionGoalProperties
from .event_session_idle_properties import EventSessionIdleProperties
from .event_session_retry_attempt_properties import EventSessionRetryAttemptProperties
from .event_session_status_properties import EventSessionStatusProperties
from .event_session_try_best_detected_properties import EventSessionTryBestDetectedProperties
from .event_session_updated_properties import EventSessionUpdatedProperties
from .event_task_created_properties import EventTaskCreatedProperties
from .event_task_updated_properties import EventTaskUpdatedProperties
from .event_team_created_properties import EventTeamCreatedProperties
from .event_team_member_joined_properties import EventTeamMemberJoinedProperties
from .event_todo_updated_properties import EventTodoUpdatedProperties
from .event_tui_command_execute_properties import EventTuiCommandExecuteProperties
from .event_tui_instructions_loaded_properties import EventTuiInstructionsLoadedProperties
from .event_tui_prompt_append_properties import EventTuiPromptAppendProperties
from .event_tui_session_select_properties import EventTuiSessionSelectProperties
from .event_tui_toast_show_properties import EventTuiToastShowProperties
from .event_vcs_branch_updated_properties import EventVcsBranchUpdatedProperties
from .event_workflow_agent_failed_properties import EventWorkflowAgentFailedProperties
from .event_workflow_child_failed_properties import EventWorkflowChildFailedProperties
from .event_workflow_finished_properties import EventWorkflowFinishedProperties
from .event_workflow_log_properties import EventWorkflowLogProperties
from .event_workflow_phase_properties import EventWorkflowPhaseProperties
from .event_workflow_started_properties import EventWorkflowStartedProperties
from .event_workspace_failed_properties import EventWorkspaceFailedProperties
from .event_workspace_ready_properties import EventWorkspaceReadyProperties
from .event_workspace_restore_properties import EventWorkspaceRestoreProperties
from .event_workspace_status_properties import EventWorkspaceStatusProperties
from .event_worktree_failed_properties import EventWorktreeFailedProperties
from .event_worktree_ready_properties import EventWorktreeReadyProperties
from .event_writer_cache_perf_properties import EventWriterCachePerfProperties
from .permission_request import PermissionRequest
from .project import Project
from .question_rejected import QuestionRejected
from .question_replied import QuestionReplied
from .question_request import QuestionRequest


class Event_ServerConnected(UniversalBaseModel):
    type: typing.Literal["server.connected"] = "server.connected"
    properties: EventServerConnectedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_GlobalDisposed(UniversalBaseModel):
    type: typing.Literal["global.disposed"] = "global.disposed"
    properties: EventGlobalDisposedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_ActorRegistered(UniversalBaseModel):
    type: typing.Literal["actor.registered"] = "actor.registered"
    properties: EventActorRegisteredProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_ActorStatus(UniversalBaseModel):
    type: typing.Literal["actor.status"] = "actor.status"
    properties: EventActorStatusProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_ActorStuck(UniversalBaseModel):
    type: typing.Literal["actor.stuck"] = "actor.stuck"
    properties: EventActorStuckProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_ActorStalled(UniversalBaseModel):
    type: typing.Literal["actor.stalled"] = "actor.stalled"
    properties: EventActorStalledProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WriterCachePerf(UniversalBaseModel):
    type: typing.Literal["writer.cache_perf"] = "writer.cache_perf"
    properties: EventWriterCachePerfProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_InboxArrived(UniversalBaseModel):
    type: typing.Literal["inbox.arrived"] = "inbox.arrived"
    properties: EventInboxArrivedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TaskCreated(UniversalBaseModel):
    type: typing.Literal["task.created"] = "task.created"
    properties: EventTaskCreatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TaskUpdated(UniversalBaseModel):
    type: typing.Literal["task.updated"] = "task.updated"
    properties: EventTaskUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TuiPromptAppend(UniversalBaseModel):
    type: typing.Literal["tui.prompt.append"] = "tui.prompt.append"
    properties: EventTuiPromptAppendProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TuiCommandExecute(UniversalBaseModel):
    type: typing.Literal["tui.command.execute"] = "tui.command.execute"
    properties: EventTuiCommandExecuteProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TuiToastShow(UniversalBaseModel):
    type: typing.Literal["tui.toast.show"] = "tui.toast.show"
    properties: EventTuiToastShowProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TuiSessionSelect(UniversalBaseModel):
    type: typing.Literal["tui.session.select"] = "tui.session.select"
    properties: EventTuiSessionSelectProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TuiInstructionsLoaded(UniversalBaseModel):
    type: typing.Literal["tui.instructions.loaded"] = "tui.instructions.loaded"
    properties: EventTuiInstructionsLoadedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MetricsModelCall(UniversalBaseModel):
    type: typing.Literal["metrics.model_call"] = "metrics.model_call"
    properties: EventMetricsModelCallProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MetricsToolCall(UniversalBaseModel):
    type: typing.Literal["metrics.tool_call"] = "metrics.tool_call"
    properties: EventMetricsToolCallProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MetricsAgentRequest(UniversalBaseModel):
    type: typing.Literal["metrics.agent_request"] = "metrics.agent_request"
    properties: EventMetricsAgentRequestProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MetricsTryBestDetected(UniversalBaseModel):
    type: typing.Literal["metrics.try_best_detected"] = "metrics.try_best_detected"
    properties: EventMetricsTryBestDetectedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TeamCreated(UniversalBaseModel):
    type: typing.Literal["team.created"] = "team.created"
    properties: EventTeamCreatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TeamMemberJoined(UniversalBaseModel):
    type: typing.Literal["team.member.joined"] = "team.member.joined"
    properties: EventTeamMemberJoinedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkflowPhase(UniversalBaseModel):
    type: typing.Literal["workflow.phase"] = "workflow.phase"
    properties: EventWorkflowPhaseProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkflowLog(UniversalBaseModel):
    type: typing.Literal["workflow.log"] = "workflow.log"
    properties: EventWorkflowLogProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkflowStarted(UniversalBaseModel):
    type: typing.Literal["workflow.started"] = "workflow.started"
    properties: EventWorkflowStartedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkflowFinished(UniversalBaseModel):
    type: typing.Literal["workflow.finished"] = "workflow.finished"
    properties: EventWorkflowFinishedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkflowAgentFailed(UniversalBaseModel):
    type: typing.Literal["workflow.agent_failed"] = "workflow.agent_failed"
    properties: EventWorkflowAgentFailedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkflowChildFailed(UniversalBaseModel):
    type: typing.Literal["workflow.child_failed"] = "workflow.child_failed"
    properties: EventWorkflowChildFailedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_ProjectUpdated(UniversalBaseModel):
    type: typing.Literal["project.updated"] = "project.updated"
    properties: Project

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_ServerInstanceDisposed(UniversalBaseModel):
    type: typing.Literal["server.instance.disposed"] = "server.instance.disposed"
    properties: EventServerInstanceDisposedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_FileEdited(UniversalBaseModel):
    type: typing.Literal["file.edited"] = "file.edited"
    properties: EventFileEditedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_FileWatcherUpdated(UniversalBaseModel):
    type: typing.Literal["file.watcher.updated"] = "file.watcher.updated"
    properties: EventFileWatcherUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_LspClientDiagnostics(UniversalBaseModel):
    type: typing.Literal["lsp.client.diagnostics"] = "lsp.client.diagnostics"
    properties: EventLspClientDiagnosticsProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_LspUpdated(UniversalBaseModel):
    type: typing.Literal["lsp.updated"] = "lsp.updated"
    properties: EventLspUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_InstallationUpdated(UniversalBaseModel):
    type: typing.Literal["installation.updated"] = "installation.updated"
    properties: EventInstallationUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_InstallationUpdateAvailable(UniversalBaseModel):
    type: typing.Literal["installation.update-available"] = "installation.update-available"
    properties: EventInstallationUpdateAvailableProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MessagePartDelta(UniversalBaseModel):
    type: typing.Literal["message.part.delta"] = "message.part.delta"
    properties: EventMessagePartDeltaProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_PermissionAsked(UniversalBaseModel):
    type: typing.Literal["permission.asked"] = "permission.asked"
    properties: PermissionRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_PermissionReplied(UniversalBaseModel):
    type: typing.Literal["permission.replied"] = "permission.replied"
    properties: EventPermissionRepliedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionDiff(UniversalBaseModel):
    type: typing.Literal["session.diff"] = "session.diff"
    properties: EventSessionDiffProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionError(UniversalBaseModel):
    type: typing.Literal["session.error"] = "session.error"
    properties: EventSessionErrorProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionRetryAttempt(UniversalBaseModel):
    type: typing.Literal["session.retry.attempt"] = "session.retry.attempt"
    properties: EventSessionRetryAttemptProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionTryBestDetected(UniversalBaseModel):
    type: typing.Literal["session.try_best.detected"] = "session.try_best.detected"
    properties: EventSessionTryBestDetectedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_HookExecuted(UniversalBaseModel):
    type: typing.Literal["hook.executed"] = "hook.executed"
    properties: EventHookExecutedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_HookReactReentered(UniversalBaseModel):
    type: typing.Literal["hook.react.reentered"] = "hook.react.reentered"
    properties: EventHookReactReenteredProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_HookReactMaxReached(UniversalBaseModel):
    type: typing.Literal["hook.react.max_reached"] = "hook.react.max_reached"
    properties: EventHookReactMaxReachedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_QuestionAsked(UniversalBaseModel):
    type: typing.Literal["question.asked"] = "question.asked"
    properties: QuestionRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_QuestionReplied(UniversalBaseModel):
    type: typing.Literal["question.replied"] = "question.replied"
    properties: QuestionReplied

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_QuestionRejected(UniversalBaseModel):
    type: typing.Literal["question.rejected"] = "question.rejected"
    properties: QuestionRejected

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionCwd(UniversalBaseModel):
    type: typing.Literal["session.cwd"] = "session.cwd"
    properties: EventSessionCwdProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_BashInteractiveAsked(UniversalBaseModel):
    type: typing.Literal["bash.interactive.asked"] = "bash.interactive.asked"
    properties: EventBashInteractiveAskedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_BashInteractiveReplied(UniversalBaseModel):
    type: typing.Literal["bash.interactive.replied"] = "bash.interactive.replied"
    properties: EventBashInteractiveRepliedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionStatus(UniversalBaseModel):
    type: typing.Literal["session.status"] = "session.status"
    properties: EventSessionStatusProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionIdle(UniversalBaseModel):
    type: typing.Literal["session.idle"] = "session.idle"
    properties: EventSessionIdleProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_VcsBranchUpdated(UniversalBaseModel):
    type: typing.Literal["vcs.branch.updated"] = "vcs.branch.updated"
    properties: EventVcsBranchUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_McpToolsChanged(UniversalBaseModel):
    type: typing.Literal["mcp.tools.changed"] = "mcp.tools.changed"
    properties: EventMcpToolsChangedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_McpBrowserOpenFailed(UniversalBaseModel):
    type: typing.Literal["mcp.browser.open.failed"] = "mcp.browser.open.failed"
    properties: EventMcpBrowserOpenFailedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_CommandExecuted(UniversalBaseModel):
    type: typing.Literal["command.executed"] = "command.executed"
    properties: EventCommandExecutedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorktreeReady(UniversalBaseModel):
    type: typing.Literal["worktree.ready"] = "worktree.ready"
    properties: EventWorktreeReadyProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorktreeFailed(UniversalBaseModel):
    type: typing.Literal["worktree.failed"] = "worktree.failed"
    properties: EventWorktreeFailedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_TodoUpdated(UniversalBaseModel):
    type: typing.Literal["todo.updated"] = "todo.updated"
    properties: EventTodoUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionGoal(UniversalBaseModel):
    type: typing.Literal["session.goal"] = "session.goal"
    properties: EventSessionGoalProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionCompacted(UniversalBaseModel):
    type: typing.Literal["session.compacted"] = "session.compacted"
    properties: EventSessionCompactedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_PtyCreated(UniversalBaseModel):
    type: typing.Literal["pty.created"] = "pty.created"
    properties: EventPtyCreatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_PtyUpdated(UniversalBaseModel):
    type: typing.Literal["pty.updated"] = "pty.updated"
    properties: EventPtyUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_PtyExited(UniversalBaseModel):
    type: typing.Literal["pty.exited"] = "pty.exited"
    properties: EventPtyExitedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_PtyDeleted(UniversalBaseModel):
    type: typing.Literal["pty.deleted"] = "pty.deleted"
    properties: EventPtyDeletedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkspaceReady(UniversalBaseModel):
    type: typing.Literal["workspace.ready"] = "workspace.ready"
    properties: EventWorkspaceReadyProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkspaceFailed(UniversalBaseModel):
    type: typing.Literal["workspace.failed"] = "workspace.failed"
    properties: EventWorkspaceFailedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkspaceRestore(UniversalBaseModel):
    type: typing.Literal["workspace.restore"] = "workspace.restore"
    properties: EventWorkspaceRestoreProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_WorkspaceStatus(UniversalBaseModel):
    type: typing.Literal["workspace.status"] = "workspace.status"
    properties: EventWorkspaceStatusProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MessageUpdated(UniversalBaseModel):
    type: typing.Literal["message.updated"] = "message.updated"
    properties: EventMessageUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MessageRemoved(UniversalBaseModel):
    type: typing.Literal["message.removed"] = "message.removed"
    properties: EventMessageRemovedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MessagePartUpdated(UniversalBaseModel):
    type: typing.Literal["message.part.updated"] = "message.part.updated"
    properties: EventMessagePartUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_MessagePartRemoved(UniversalBaseModel):
    type: typing.Literal["message.part.removed"] = "message.part.removed"
    properties: EventMessagePartRemovedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionUpdated(UniversalBaseModel):
    type: typing.Literal["session.updated"] = "session.updated"
    properties: EventSessionUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionCreated(UniversalBaseModel):
    type: typing.Literal["session.created"] = "session.created"
    properties: EventSessionCreatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Event_SessionDeleted(UniversalBaseModel):
    type: typing.Literal["session.deleted"] = "session.deleted"
    properties: EventSessionDeletedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Event = typing_extensions.Annotated[
    typing.Union[
        Event_ServerConnected,
        Event_GlobalDisposed,
        Event_ActorRegistered,
        Event_ActorStatus,
        Event_ActorStuck,
        Event_ActorStalled,
        Event_WriterCachePerf,
        Event_InboxArrived,
        Event_TaskCreated,
        Event_TaskUpdated,
        Event_TuiPromptAppend,
        Event_TuiCommandExecute,
        Event_TuiToastShow,
        Event_TuiSessionSelect,
        Event_TuiInstructionsLoaded,
        Event_MetricsModelCall,
        Event_MetricsToolCall,
        Event_MetricsAgentRequest,
        Event_MetricsTryBestDetected,
        Event_TeamCreated,
        Event_TeamMemberJoined,
        Event_WorkflowPhase,
        Event_WorkflowLog,
        Event_WorkflowStarted,
        Event_WorkflowFinished,
        Event_WorkflowAgentFailed,
        Event_WorkflowChildFailed,
        Event_ProjectUpdated,
        Event_ServerInstanceDisposed,
        Event_FileEdited,
        Event_FileWatcherUpdated,
        Event_LspClientDiagnostics,
        Event_LspUpdated,
        Event_InstallationUpdated,
        Event_InstallationUpdateAvailable,
        Event_MessagePartDelta,
        Event_PermissionAsked,
        Event_PermissionReplied,
        Event_SessionDiff,
        Event_SessionError,
        Event_SessionRetryAttempt,
        Event_SessionTryBestDetected,
        Event_HookExecuted,
        Event_HookReactReentered,
        Event_HookReactMaxReached,
        Event_QuestionAsked,
        Event_QuestionReplied,
        Event_QuestionRejected,
        Event_SessionCwd,
        Event_BashInteractiveAsked,
        Event_BashInteractiveReplied,
        Event_SessionStatus,
        Event_SessionIdle,
        Event_VcsBranchUpdated,
        Event_McpToolsChanged,
        Event_McpBrowserOpenFailed,
        Event_CommandExecuted,
        Event_WorktreeReady,
        Event_WorktreeFailed,
        Event_TodoUpdated,
        Event_SessionGoal,
        Event_SessionCompacted,
        Event_PtyCreated,
        Event_PtyUpdated,
        Event_PtyExited,
        Event_PtyDeleted,
        Event_WorkspaceReady,
        Event_WorkspaceFailed,
        Event_WorkspaceRestore,
        Event_WorkspaceStatus,
        Event_MessageUpdated,
        Event_MessageRemoved,
        Event_MessagePartUpdated,
        Event_MessagePartRemoved,
        Event_SessionUpdated,
        Event_SessionCreated,
        Event_SessionDeleted,
    ],
    pydantic.Field(discriminator="type"),
]
