



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .array_projection import ArrayProjection, ArrayProjection_Categorical, ArrayProjection_Numeric
    from .array_projection_categorical import ArrayProjectionCategorical
    from .array_projection_categorical_dtype import ArrayProjectionCategoricalDtype
    from .array_projection_numeric import ArrayProjectionNumeric
    from .array_projection_numeric_data_item import ArrayProjectionNumericDataItem
    from .artifact import Artifact
    from .artifact_capability import ArtifactCapability
    from .artifact_confidence_encoding import ArtifactConfidenceEncoding
    from .artifact_preview import ArtifactPreview
    from .artifact_role import ArtifactRole
    from .current_user import CurrentUser
    from .error import Error
    from .gpu_allocation_review import GpuAllocationReview
    from .gpu_allocation_review_status import GpuAllocationReviewStatus
    from .gpu_credit_ledger_entry import GpuCreditLedgerEntry
    from .gpu_credit_ledger_entry_kind import GpuCreditLedgerEntryKind
    from .gpu_credit_reconciliation import GpuCreditReconciliation
    from .gpu_credit_reconciliation_result import GpuCreditReconciliationResult
    from .gpu_credit_reset import GpuCreditReset
    from .gpu_credit_reset_all_result import GpuCreditResetAllResult
    from .gpu_credit_reset_result import GpuCreditResetResult
    from .gpu_credit_summary import GpuCreditSummary
    from .infrastructure_component import InfrastructureComponent
    from .infrastructure_component_capacity import InfrastructureComponentCapacity
    from .infrastructure_component_component import InfrastructureComponentComponent
    from .infrastructure_component_status import InfrastructureComponentStatus
    from .infrastructure_readiness import InfrastructureReadiness
    from .infrastructure_readiness_status import InfrastructureReadinessStatus
    from .infrastructure_summary import InfrastructureSummary
    from .infrastructure_summary_capacity import InfrastructureSummaryCapacity
    from .infrastructure_summary_status import InfrastructureSummaryStatus
    from .input_workspace import InputWorkspace
    from .input_workspace_steps_item import InputWorkspaceStepsItem
    from .logical_result_file import LogicalResultFile
    from .logical_result_file_capability import LogicalResultFileCapability
    from .logical_result_file_cardinality import LogicalResultFileCardinality
    from .logical_result_file_confidence_encoding import LogicalResultFileConfidenceEncoding
    from .logical_result_file_role import LogicalResultFileRole
    from .login_response import LoginResponse
    from .output_check import OutputCheck
    from .output_check_checks_item import OutputCheckChecksItem
    from .output_check_checks_item_status import OutputCheckChecksItemStatus
    from .output_check_state import OutputCheckState
    from .preflight_admission import PreflightAdmission
    from .preflight_admission_gpu_capacity import PreflightAdmissionGpuCapacity
    from .preflight_admission_infrastructure_status import PreflightAdmissionInfrastructureStatus
    from .preflight_admission_scheduler_capacity import PreflightAdmissionSchedulerCapacity
    from .preflight_finding import PreflightFinding
    from .result_manifest import ResultManifest
    from .result_manifest_archive import ResultManifestArchive
    from .result_manifest_result import ResultManifestResult
    from .result_manifest_status import ResultManifestStatus
    from .result_run import ResultRun
    from .result_run_citations_item import ResultRunCitationsItem
    from .result_run_inputs_item import ResultRunInputsItem
    from .result_run_method import ResultRunMethod
    from .result_run_parameters_item import ResultRunParametersItem
    from .result_run_walltime_seconds import ResultRunWalltimeSeconds
    from .result_view import ResultView
    from .result_view_plugin import ResultViewPlugin
    from .result_view_role import ResultViewRole
    from .runner_access import RunnerAccess
    from .runner_access_request_status import RunnerAccessRequestStatus
    from .session_token import SessionToken
    from .storyboard import Storyboard
    from .table_page import TablePage
    from .task_catalog import TaskCatalog
    from .task_catalog_access import TaskCatalogAccess
    from .task_catalog_access_request_status import TaskCatalogAccessRequestStatus
    from .task_catalog_categories_item import TaskCatalogCategoriesItem
    from .task_id import TaskId
    from .task_input_role import TaskInputRole
    from .task_input_role_cardinality import TaskInputRoleCardinality
    from .task_parameter_schema import TaskParameterSchema
    from .task_parameter_schema_schema import TaskParameterSchemaSchema
    from .task_parameter_schema_type import TaskParameterSchemaType
    from .task_preflight import TaskPreflight
    from .task_preflight_contract import TaskPreflightContract
    from .task_preflight_contract_status import TaskPreflightContractStatus
    from .task_preflight_inputs_item import TaskPreflightInputsItem
    from .task_preflight_security import TaskPreflightSecurity
    from .task_preflight_security_status import TaskPreflightSecurityStatus
    from .task_status import TaskStatus
    from .task_submission_form import TaskSubmissionForm
    from .task_type_detail import TaskTypeDetail
    from .task_type_summary import TaskTypeSummary
    from .tool_call_id import ToolCallId
    from .tool_call_status import ToolCallStatus
    from .tool_call_status_error_class import ToolCallStatusErrorClass
    from .tool_call_status_status import ToolCallStatusStatus
    from .tool_file_role import ToolFileRole
    from .tool_file_role_cardinality import ToolFileRoleCardinality
    from .tool_result_manifest import ToolResultManifest
    from .tool_type import ToolType
    from .user_metrics import UserMetrics
    from .user_metrics_activity_item import UserMetricsActivityItem
    from .user_metrics_distribution_item import UserMetricsDistributionItem
_dynamic_imports: typing.Dict[str, str] = {
    "ArrayProjection": ".array_projection",
    "ArrayProjectionCategorical": ".array_projection_categorical",
    "ArrayProjectionCategoricalDtype": ".array_projection_categorical_dtype",
    "ArrayProjectionNumeric": ".array_projection_numeric",
    "ArrayProjectionNumericDataItem": ".array_projection_numeric_data_item",
    "ArrayProjection_Categorical": ".array_projection",
    "ArrayProjection_Numeric": ".array_projection",
    "Artifact": ".artifact",
    "ArtifactCapability": ".artifact_capability",
    "ArtifactConfidenceEncoding": ".artifact_confidence_encoding",
    "ArtifactPreview": ".artifact_preview",
    "ArtifactRole": ".artifact_role",
    "CurrentUser": ".current_user",
    "Error": ".error",
    "GpuAllocationReview": ".gpu_allocation_review",
    "GpuAllocationReviewStatus": ".gpu_allocation_review_status",
    "GpuCreditLedgerEntry": ".gpu_credit_ledger_entry",
    "GpuCreditLedgerEntryKind": ".gpu_credit_ledger_entry_kind",
    "GpuCreditReconciliation": ".gpu_credit_reconciliation",
    "GpuCreditReconciliationResult": ".gpu_credit_reconciliation_result",
    "GpuCreditReset": ".gpu_credit_reset",
    "GpuCreditResetAllResult": ".gpu_credit_reset_all_result",
    "GpuCreditResetResult": ".gpu_credit_reset_result",
    "GpuCreditSummary": ".gpu_credit_summary",
    "InfrastructureComponent": ".infrastructure_component",
    "InfrastructureComponentCapacity": ".infrastructure_component_capacity",
    "InfrastructureComponentComponent": ".infrastructure_component_component",
    "InfrastructureComponentStatus": ".infrastructure_component_status",
    "InfrastructureReadiness": ".infrastructure_readiness",
    "InfrastructureReadinessStatus": ".infrastructure_readiness_status",
    "InfrastructureSummary": ".infrastructure_summary",
    "InfrastructureSummaryCapacity": ".infrastructure_summary_capacity",
    "InfrastructureSummaryStatus": ".infrastructure_summary_status",
    "InputWorkspace": ".input_workspace",
    "InputWorkspaceStepsItem": ".input_workspace_steps_item",
    "LogicalResultFile": ".logical_result_file",
    "LogicalResultFileCapability": ".logical_result_file_capability",
    "LogicalResultFileCardinality": ".logical_result_file_cardinality",
    "LogicalResultFileConfidenceEncoding": ".logical_result_file_confidence_encoding",
    "LogicalResultFileRole": ".logical_result_file_role",
    "LoginResponse": ".login_response",
    "OutputCheck": ".output_check",
    "OutputCheckChecksItem": ".output_check_checks_item",
    "OutputCheckChecksItemStatus": ".output_check_checks_item_status",
    "OutputCheckState": ".output_check_state",
    "PreflightAdmission": ".preflight_admission",
    "PreflightAdmissionGpuCapacity": ".preflight_admission_gpu_capacity",
    "PreflightAdmissionInfrastructureStatus": ".preflight_admission_infrastructure_status",
    "PreflightAdmissionSchedulerCapacity": ".preflight_admission_scheduler_capacity",
    "PreflightFinding": ".preflight_finding",
    "ResultManifest": ".result_manifest",
    "ResultManifestArchive": ".result_manifest_archive",
    "ResultManifestResult": ".result_manifest_result",
    "ResultManifestStatus": ".result_manifest_status",
    "ResultRun": ".result_run",
    "ResultRunCitationsItem": ".result_run_citations_item",
    "ResultRunInputsItem": ".result_run_inputs_item",
    "ResultRunMethod": ".result_run_method",
    "ResultRunParametersItem": ".result_run_parameters_item",
    "ResultRunWalltimeSeconds": ".result_run_walltime_seconds",
    "ResultView": ".result_view",
    "ResultViewPlugin": ".result_view_plugin",
    "ResultViewRole": ".result_view_role",
    "RunnerAccess": ".runner_access",
    "RunnerAccessRequestStatus": ".runner_access_request_status",
    "SessionToken": ".session_token",
    "Storyboard": ".storyboard",
    "TablePage": ".table_page",
    "TaskCatalog": ".task_catalog",
    "TaskCatalogAccess": ".task_catalog_access",
    "TaskCatalogAccessRequestStatus": ".task_catalog_access_request_status",
    "TaskCatalogCategoriesItem": ".task_catalog_categories_item",
    "TaskId": ".task_id",
    "TaskInputRole": ".task_input_role",
    "TaskInputRoleCardinality": ".task_input_role_cardinality",
    "TaskParameterSchema": ".task_parameter_schema",
    "TaskParameterSchemaSchema": ".task_parameter_schema_schema",
    "TaskParameterSchemaType": ".task_parameter_schema_type",
    "TaskPreflight": ".task_preflight",
    "TaskPreflightContract": ".task_preflight_contract",
    "TaskPreflightContractStatus": ".task_preflight_contract_status",
    "TaskPreflightInputsItem": ".task_preflight_inputs_item",
    "TaskPreflightSecurity": ".task_preflight_security",
    "TaskPreflightSecurityStatus": ".task_preflight_security_status",
    "TaskStatus": ".task_status",
    "TaskSubmissionForm": ".task_submission_form",
    "TaskTypeDetail": ".task_type_detail",
    "TaskTypeSummary": ".task_type_summary",
    "ToolCallId": ".tool_call_id",
    "ToolCallStatus": ".tool_call_status",
    "ToolCallStatusErrorClass": ".tool_call_status_error_class",
    "ToolCallStatusStatus": ".tool_call_status_status",
    "ToolFileRole": ".tool_file_role",
    "ToolFileRoleCardinality": ".tool_file_role_cardinality",
    "ToolResultManifest": ".tool_result_manifest",
    "ToolType": ".tool_type",
    "UserMetrics": ".user_metrics",
    "UserMetricsActivityItem": ".user_metrics_activity_item",
    "UserMetricsDistributionItem": ".user_metrics_distribution_item",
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
    "ArrayProjection",
    "ArrayProjectionCategorical",
    "ArrayProjectionCategoricalDtype",
    "ArrayProjectionNumeric",
    "ArrayProjectionNumericDataItem",
    "ArrayProjection_Categorical",
    "ArrayProjection_Numeric",
    "Artifact",
    "ArtifactCapability",
    "ArtifactConfidenceEncoding",
    "ArtifactPreview",
    "ArtifactRole",
    "CurrentUser",
    "Error",
    "GpuAllocationReview",
    "GpuAllocationReviewStatus",
    "GpuCreditLedgerEntry",
    "GpuCreditLedgerEntryKind",
    "GpuCreditReconciliation",
    "GpuCreditReconciliationResult",
    "GpuCreditReset",
    "GpuCreditResetAllResult",
    "GpuCreditResetResult",
    "GpuCreditSummary",
    "InfrastructureComponent",
    "InfrastructureComponentCapacity",
    "InfrastructureComponentComponent",
    "InfrastructureComponentStatus",
    "InfrastructureReadiness",
    "InfrastructureReadinessStatus",
    "InfrastructureSummary",
    "InfrastructureSummaryCapacity",
    "InfrastructureSummaryStatus",
    "InputWorkspace",
    "InputWorkspaceStepsItem",
    "LogicalResultFile",
    "LogicalResultFileCapability",
    "LogicalResultFileCardinality",
    "LogicalResultFileConfidenceEncoding",
    "LogicalResultFileRole",
    "LoginResponse",
    "OutputCheck",
    "OutputCheckChecksItem",
    "OutputCheckChecksItemStatus",
    "OutputCheckState",
    "PreflightAdmission",
    "PreflightAdmissionGpuCapacity",
    "PreflightAdmissionInfrastructureStatus",
    "PreflightAdmissionSchedulerCapacity",
    "PreflightFinding",
    "ResultManifest",
    "ResultManifestArchive",
    "ResultManifestResult",
    "ResultManifestStatus",
    "ResultRun",
    "ResultRunCitationsItem",
    "ResultRunInputsItem",
    "ResultRunMethod",
    "ResultRunParametersItem",
    "ResultRunWalltimeSeconds",
    "ResultView",
    "ResultViewPlugin",
    "ResultViewRole",
    "RunnerAccess",
    "RunnerAccessRequestStatus",
    "SessionToken",
    "Storyboard",
    "TablePage",
    "TaskCatalog",
    "TaskCatalogAccess",
    "TaskCatalogAccessRequestStatus",
    "TaskCatalogCategoriesItem",
    "TaskId",
    "TaskInputRole",
    "TaskInputRoleCardinality",
    "TaskParameterSchema",
    "TaskParameterSchemaSchema",
    "TaskParameterSchemaType",
    "TaskPreflight",
    "TaskPreflightContract",
    "TaskPreflightContractStatus",
    "TaskPreflightInputsItem",
    "TaskPreflightSecurity",
    "TaskPreflightSecurityStatus",
    "TaskStatus",
    "TaskSubmissionForm",
    "TaskTypeDetail",
    "TaskTypeSummary",
    "ToolCallId",
    "ToolCallStatus",
    "ToolCallStatusErrorClass",
    "ToolCallStatusStatus",
    "ToolFileRole",
    "ToolFileRoleCardinality",
    "ToolResultManifest",
    "ToolType",
    "UserMetrics",
    "UserMetricsActivityItem",
    "UserMetricsDistributionItem",
]
