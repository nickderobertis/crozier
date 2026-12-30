



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .active_run_record import ActiveRunRecord
    from .active_runs_endpoint_v1runs_get_request_state import ActiveRunsEndpointV1RunsGetRequestState
    from .active_runs_endpoint_v1runs_get_response import ActiveRunsEndpointV1RunsGetResponse
    from .active_runs_response import ActiveRunsResponse
    from .active_runs_response_api_version import ActiveRunsResponseApiVersion
    from .active_runs_response_state import ActiveRunsResponseState
    from .actor_token_bundle import ActorTokenBundle
    from .admission_state import AdmissionState
    from .agent_lifecycle_state import AgentLifecycleState
    from .agent_snapshot import AgentSnapshot
    from .approval_status import ApprovalStatus
    from .artifact_snapshot import ArtifactSnapshot
    from .authentication_state import AuthenticationState
    from .authoring_capability import AuthoringCapability
    from .catalog_status import CatalogStatus
    from .clarification_kind import ClarificationKind
    from .clarification_question import ClarificationQuestion
    from .clarification_question_snapshot import ClarificationQuestionSnapshot
    from .clarification_request import ClarificationRequest
    from .clarification_request_snapshot import ClarificationRequestSnapshot
    from .clarification_request_type import ClarificationRequestType
    from .cleanup_kind import CleanupKind
    from .context_ref import ContextRef
    from .control_kind import ControlKind
    from .desktop_readiness import DesktopReadiness
    from .desktop_readiness_api_version import DesktopReadinessApiVersion
    from .document_capability import DocumentCapability
    from .execution_task_snapshot import ExecutionTaskSnapshot
    from .frozen_execution_snapshot_summary import FrozenExecutionSnapshotSummary
    from .frozen_native_control_summary import FrozenNativeControlSummary
    from .frozen_role_assignment_summary import FrozenRoleAssignmentSummary
    from .frozen_selection_provenance_summary import FrozenSelectionProvenanceSummary
    from .frozen_selection_provenance_summary_selection_source import FrozenSelectionProvenanceSummarySelectionSource
    from .frozen_team_assignment_summary import FrozenTeamAssignmentSummary
    from .gateway_readiness import GatewayReadiness
    from .health_state import HealthState
    from .http_validation_error import HttpValidationError
    from .liveness_state import LivenessState
    from .message_snapshot import MessageSnapshot
    from .permission_option_kind import PermissionOptionKind
    from .permission_option_snapshot import PermissionOptionSnapshot
    from .permission_snapshot import PermissionSnapshot
    from .plan_entry import PlanEntry
    from .preset_origin import PresetOrigin
    from .preset_summary import PresetSummary
    from .presets_list_response import PresetsListResponse
    from .presets_list_response_api_version import PresetsListResponseApiVersion
    from .provider import Provider
    from .provider_catalog_entry_response import ProviderCatalogEntryResponse
    from .provider_catalog_record_response import ProviderCatalogRecordResponse
    from .provider_catalog_response import ProviderCatalogResponse
    from .provider_catalog_response_api_version import ProviderCatalogResponseApiVersion
    from .provider_catalog_selection import ProviderCatalogSelection
    from .provider_catalog_state_response import ProviderCatalogStateResponse
    from .provider_condition import ProviderCondition
    from .provider_eligibility import ProviderEligibility
    from .provider_health_response import ProviderHealthResponse
    from .provider_lane_catalog_response import ProviderLaneCatalogResponse
    from .provider_native_control_option_response import ProviderNativeControlOptionResponse
    from .provider_native_control_response import ProviderNativeControlResponse
    from .repair_status import RepairStatus
    from .role_state import RoleState
    from .run_admission import RunAdmission
    from .run_agent_summary import RunAgentSummary
    from .run_archive_response import RunArchiveResponse
    from .run_archive_response_api_version import RunArchiveResponseApiVersion
    from .run_cancel_response import RunCancelResponse
    from .run_cancel_response_api_version import RunCancelResponseApiVersion
    from .run_clarification_respond_response import RunClarificationRespondResponse
    from .run_clarification_respond_response_api_version import RunClarificationRespondResponseApiVersion
    from .run_commit_response import RunCommitResponse
    from .run_commit_response_api_version import RunCommitResponseApiVersion
    from .run_commit_response_stage import RunCommitResponseStage
    from .run_delete_response import RunDeleteResponse
    from .run_delete_response_api_version import RunDeleteResponseApiVersion
    from .run_history_response import RunHistoryResponse
    from .run_history_response_api_version import RunHistoryResponseApiVersion
    from .run_message_response import RunMessageResponse
    from .run_message_response_api_version import RunMessageResponseApiVersion
    from .run_pending_permission import RunPendingPermission
    from .run_permission_decision import RunPermissionDecision
    from .run_permission_respond_response import RunPermissionRespondResponse
    from .run_permission_respond_response_api_version import RunPermissionRespondResponseApiVersion
    from .run_prepare_response import RunPrepareResponse
    from .run_prepare_response_api_version import RunPrepareResponseApiVersion
    from .run_prepare_response_stage import RunPrepareResponseStage
    from .run_release_response import RunReleaseResponse
    from .run_release_response_api_version import RunReleaseResponseApiVersion
    from .run_release_response_stage import RunReleaseResponseStage
    from .run_stage import RunStage
    from .run_start_endpoint_v1runs_post_response import RunStartEndpointV1RunsPostResponse
    from .run_start_response import RunStartResponse
    from .run_start_response_api_version import RunStartResponseApiVersion
    from .run_status_response import RunStatusResponse
    from .run_status_response_api_version import RunStatusResponseApiVersion
    from .run_summaries_response import RunSummariesResponse
    from .run_summaries_response_api_version import RunSummariesResponseApiVersion
    from .run_summaries_response_state import RunSummariesResponseState
    from .run_summary_record import RunSummaryRecord
    from .semantic_phase import SemanticPhase
    from .service_state_response import ServiceStateResponse
    from .service_state_response_api_version import ServiceStateResponseApiVersion
    from .team_status_v1response import TeamStatusV1Response
    from .team_status_v1response_api_version import TeamStatusV1ResponseApiVersion
    from .thread_metadata import ThreadMetadata
    from .thread_state_snapshot import ThreadStateSnapshot
    from .thread_status import ThreadStatus
    from .tool_call_content_diff import ToolCallContentDiff
    from .tool_call_content_terminal import ToolCallContentTerminal
    from .tool_call_content_text import ToolCallContentText
    from .tool_call_location import ToolCallLocation
    from .tool_call_snapshot import ToolCallSnapshot
    from .tool_call_snapshot_content_item import (
        ToolCallSnapshotContentItem,
        ToolCallSnapshotContentItem_Diff,
        ToolCallSnapshotContentItem_Terminal,
        ToolCallSnapshotContentItem_Text,
    )
    from .tool_call_status import ToolCallStatus
    from .tool_kind import ToolKind
    from .topology_position import TopologyPosition
    from .topology_type import TopologyType
    from .transcript_availability import TranscriptAvailability
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .worker_connection_status import WorkerConnectionStatus
    from .worker_lifecycle_state import WorkerLifecycleState
_dynamic_imports: typing.Dict[str, str] = {
    "ActiveRunRecord": ".active_run_record",
    "ActiveRunsEndpointV1RunsGetRequestState": ".active_runs_endpoint_v1runs_get_request_state",
    "ActiveRunsEndpointV1RunsGetResponse": ".active_runs_endpoint_v1runs_get_response",
    "ActiveRunsResponse": ".active_runs_response",
    "ActiveRunsResponseApiVersion": ".active_runs_response_api_version",
    "ActiveRunsResponseState": ".active_runs_response_state",
    "ActorTokenBundle": ".actor_token_bundle",
    "AdmissionState": ".admission_state",
    "AgentLifecycleState": ".agent_lifecycle_state",
    "AgentSnapshot": ".agent_snapshot",
    "ApprovalStatus": ".approval_status",
    "ArtifactSnapshot": ".artifact_snapshot",
    "AuthenticationState": ".authentication_state",
    "AuthoringCapability": ".authoring_capability",
    "CatalogStatus": ".catalog_status",
    "ClarificationKind": ".clarification_kind",
    "ClarificationQuestion": ".clarification_question",
    "ClarificationQuestionSnapshot": ".clarification_question_snapshot",
    "ClarificationRequest": ".clarification_request",
    "ClarificationRequestSnapshot": ".clarification_request_snapshot",
    "ClarificationRequestType": ".clarification_request_type",
    "CleanupKind": ".cleanup_kind",
    "ContextRef": ".context_ref",
    "ControlKind": ".control_kind",
    "DesktopReadiness": ".desktop_readiness",
    "DesktopReadinessApiVersion": ".desktop_readiness_api_version",
    "DocumentCapability": ".document_capability",
    "ExecutionTaskSnapshot": ".execution_task_snapshot",
    "FrozenExecutionSnapshotSummary": ".frozen_execution_snapshot_summary",
    "FrozenNativeControlSummary": ".frozen_native_control_summary",
    "FrozenRoleAssignmentSummary": ".frozen_role_assignment_summary",
    "FrozenSelectionProvenanceSummary": ".frozen_selection_provenance_summary",
    "FrozenSelectionProvenanceSummarySelectionSource": ".frozen_selection_provenance_summary_selection_source",
    "FrozenTeamAssignmentSummary": ".frozen_team_assignment_summary",
    "GatewayReadiness": ".gateway_readiness",
    "HealthState": ".health_state",
    "HttpValidationError": ".http_validation_error",
    "LivenessState": ".liveness_state",
    "MessageSnapshot": ".message_snapshot",
    "PermissionOptionKind": ".permission_option_kind",
    "PermissionOptionSnapshot": ".permission_option_snapshot",
    "PermissionSnapshot": ".permission_snapshot",
    "PlanEntry": ".plan_entry",
    "PresetOrigin": ".preset_origin",
    "PresetSummary": ".preset_summary",
    "PresetsListResponse": ".presets_list_response",
    "PresetsListResponseApiVersion": ".presets_list_response_api_version",
    "Provider": ".provider",
    "ProviderCatalogEntryResponse": ".provider_catalog_entry_response",
    "ProviderCatalogRecordResponse": ".provider_catalog_record_response",
    "ProviderCatalogResponse": ".provider_catalog_response",
    "ProviderCatalogResponseApiVersion": ".provider_catalog_response_api_version",
    "ProviderCatalogSelection": ".provider_catalog_selection",
    "ProviderCatalogStateResponse": ".provider_catalog_state_response",
    "ProviderCondition": ".provider_condition",
    "ProviderEligibility": ".provider_eligibility",
    "ProviderHealthResponse": ".provider_health_response",
    "ProviderLaneCatalogResponse": ".provider_lane_catalog_response",
    "ProviderNativeControlOptionResponse": ".provider_native_control_option_response",
    "ProviderNativeControlResponse": ".provider_native_control_response",
    "RepairStatus": ".repair_status",
    "RoleState": ".role_state",
    "RunAdmission": ".run_admission",
    "RunAgentSummary": ".run_agent_summary",
    "RunArchiveResponse": ".run_archive_response",
    "RunArchiveResponseApiVersion": ".run_archive_response_api_version",
    "RunCancelResponse": ".run_cancel_response",
    "RunCancelResponseApiVersion": ".run_cancel_response_api_version",
    "RunClarificationRespondResponse": ".run_clarification_respond_response",
    "RunClarificationRespondResponseApiVersion": ".run_clarification_respond_response_api_version",
    "RunCommitResponse": ".run_commit_response",
    "RunCommitResponseApiVersion": ".run_commit_response_api_version",
    "RunCommitResponseStage": ".run_commit_response_stage",
    "RunDeleteResponse": ".run_delete_response",
    "RunDeleteResponseApiVersion": ".run_delete_response_api_version",
    "RunHistoryResponse": ".run_history_response",
    "RunHistoryResponseApiVersion": ".run_history_response_api_version",
    "RunMessageResponse": ".run_message_response",
    "RunMessageResponseApiVersion": ".run_message_response_api_version",
    "RunPendingPermission": ".run_pending_permission",
    "RunPermissionDecision": ".run_permission_decision",
    "RunPermissionRespondResponse": ".run_permission_respond_response",
    "RunPermissionRespondResponseApiVersion": ".run_permission_respond_response_api_version",
    "RunPrepareResponse": ".run_prepare_response",
    "RunPrepareResponseApiVersion": ".run_prepare_response_api_version",
    "RunPrepareResponseStage": ".run_prepare_response_stage",
    "RunReleaseResponse": ".run_release_response",
    "RunReleaseResponseApiVersion": ".run_release_response_api_version",
    "RunReleaseResponseStage": ".run_release_response_stage",
    "RunStage": ".run_stage",
    "RunStartEndpointV1RunsPostResponse": ".run_start_endpoint_v1runs_post_response",
    "RunStartResponse": ".run_start_response",
    "RunStartResponseApiVersion": ".run_start_response_api_version",
    "RunStatusResponse": ".run_status_response",
    "RunStatusResponseApiVersion": ".run_status_response_api_version",
    "RunSummariesResponse": ".run_summaries_response",
    "RunSummariesResponseApiVersion": ".run_summaries_response_api_version",
    "RunSummariesResponseState": ".run_summaries_response_state",
    "RunSummaryRecord": ".run_summary_record",
    "SemanticPhase": ".semantic_phase",
    "ServiceStateResponse": ".service_state_response",
    "ServiceStateResponseApiVersion": ".service_state_response_api_version",
    "TeamStatusV1Response": ".team_status_v1response",
    "TeamStatusV1ResponseApiVersion": ".team_status_v1response_api_version",
    "ThreadMetadata": ".thread_metadata",
    "ThreadStateSnapshot": ".thread_state_snapshot",
    "ThreadStatus": ".thread_status",
    "ToolCallContentDiff": ".tool_call_content_diff",
    "ToolCallContentTerminal": ".tool_call_content_terminal",
    "ToolCallContentText": ".tool_call_content_text",
    "ToolCallLocation": ".tool_call_location",
    "ToolCallSnapshot": ".tool_call_snapshot",
    "ToolCallSnapshotContentItem": ".tool_call_snapshot_content_item",
    "ToolCallSnapshotContentItem_Diff": ".tool_call_snapshot_content_item",
    "ToolCallSnapshotContentItem_Terminal": ".tool_call_snapshot_content_item",
    "ToolCallSnapshotContentItem_Text": ".tool_call_snapshot_content_item",
    "ToolCallStatus": ".tool_call_status",
    "ToolKind": ".tool_kind",
    "TopologyPosition": ".topology_position",
    "TopologyType": ".topology_type",
    "TranscriptAvailability": ".transcript_availability",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "WorkerConnectionStatus": ".worker_connection_status",
    "WorkerLifecycleState": ".worker_lifecycle_state",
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
    "ActiveRunRecord",
    "ActiveRunsEndpointV1RunsGetRequestState",
    "ActiveRunsEndpointV1RunsGetResponse",
    "ActiveRunsResponse",
    "ActiveRunsResponseApiVersion",
    "ActiveRunsResponseState",
    "ActorTokenBundle",
    "AdmissionState",
    "AgentLifecycleState",
    "AgentSnapshot",
    "ApprovalStatus",
    "ArtifactSnapshot",
    "AuthenticationState",
    "AuthoringCapability",
    "CatalogStatus",
    "ClarificationKind",
    "ClarificationQuestion",
    "ClarificationQuestionSnapshot",
    "ClarificationRequest",
    "ClarificationRequestSnapshot",
    "ClarificationRequestType",
    "CleanupKind",
    "ContextRef",
    "ControlKind",
    "DesktopReadiness",
    "DesktopReadinessApiVersion",
    "DocumentCapability",
    "ExecutionTaskSnapshot",
    "FrozenExecutionSnapshotSummary",
    "FrozenNativeControlSummary",
    "FrozenRoleAssignmentSummary",
    "FrozenSelectionProvenanceSummary",
    "FrozenSelectionProvenanceSummarySelectionSource",
    "FrozenTeamAssignmentSummary",
    "GatewayReadiness",
    "HealthState",
    "HttpValidationError",
    "LivenessState",
    "MessageSnapshot",
    "PermissionOptionKind",
    "PermissionOptionSnapshot",
    "PermissionSnapshot",
    "PlanEntry",
    "PresetOrigin",
    "PresetSummary",
    "PresetsListResponse",
    "PresetsListResponseApiVersion",
    "Provider",
    "ProviderCatalogEntryResponse",
    "ProviderCatalogRecordResponse",
    "ProviderCatalogResponse",
    "ProviderCatalogResponseApiVersion",
    "ProviderCatalogSelection",
    "ProviderCatalogStateResponse",
    "ProviderCondition",
    "ProviderEligibility",
    "ProviderHealthResponse",
    "ProviderLaneCatalogResponse",
    "ProviderNativeControlOptionResponse",
    "ProviderNativeControlResponse",
    "RepairStatus",
    "RoleState",
    "RunAdmission",
    "RunAgentSummary",
    "RunArchiveResponse",
    "RunArchiveResponseApiVersion",
    "RunCancelResponse",
    "RunCancelResponseApiVersion",
    "RunClarificationRespondResponse",
    "RunClarificationRespondResponseApiVersion",
    "RunCommitResponse",
    "RunCommitResponseApiVersion",
    "RunCommitResponseStage",
    "RunDeleteResponse",
    "RunDeleteResponseApiVersion",
    "RunHistoryResponse",
    "RunHistoryResponseApiVersion",
    "RunMessageResponse",
    "RunMessageResponseApiVersion",
    "RunPendingPermission",
    "RunPermissionDecision",
    "RunPermissionRespondResponse",
    "RunPermissionRespondResponseApiVersion",
    "RunPrepareResponse",
    "RunPrepareResponseApiVersion",
    "RunPrepareResponseStage",
    "RunReleaseResponse",
    "RunReleaseResponseApiVersion",
    "RunReleaseResponseStage",
    "RunStage",
    "RunStartEndpointV1RunsPostResponse",
    "RunStartResponse",
    "RunStartResponseApiVersion",
    "RunStatusResponse",
    "RunStatusResponseApiVersion",
    "RunSummariesResponse",
    "RunSummariesResponseApiVersion",
    "RunSummariesResponseState",
    "RunSummaryRecord",
    "SemanticPhase",
    "ServiceStateResponse",
    "ServiceStateResponseApiVersion",
    "TeamStatusV1Response",
    "TeamStatusV1ResponseApiVersion",
    "ThreadMetadata",
    "ThreadStateSnapshot",
    "ThreadStatus",
    "ToolCallContentDiff",
    "ToolCallContentTerminal",
    "ToolCallContentText",
    "ToolCallLocation",
    "ToolCallSnapshot",
    "ToolCallSnapshotContentItem",
    "ToolCallSnapshotContentItem_Diff",
    "ToolCallSnapshotContentItem_Terminal",
    "ToolCallSnapshotContentItem_Text",
    "ToolCallStatus",
    "ToolKind",
    "TopologyPosition",
    "TopologyType",
    "TranscriptAvailability",
    "ValidationError",
    "ValidationErrorLocItem",
    "WorkerConnectionStatus",
    "WorkerLifecycleState",
]
