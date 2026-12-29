



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .asp_net_metrics_snapshot_model import AspNetMetricsSnapshotModel
    from .asp_net_route_metrics_model import AspNetRouteMetricsModel
    from .asp_net_route_metrics_snapshot_model import AspNetRouteMetricsSnapshotModel
    from .bdk_feature_snapshot_model import BdkFeatureSnapshotModel
    from .bdk_histogram_snapshot_model import BdkHistogramSnapshotModel
    from .bdk_metric_descriptor_model import BdkMetricDescriptorModel
    from .composite_specification import CompositeSpecification
    from .customer_address_model import CustomerAddressModel
    from .customer_model import CustomerModel
    from .debug_info_response import DebugInfoResponse
    from .dev_client_debug_info import DevClientDebugInfo
    from .dot_net_metrics_snapshot_model import DotNetMetricsSnapshotModel
    from .endpoint_debug_info import EndpointDebugInfo
    from .filter_criteria import FilterCriteria
    from .filter_model import FilterModel
    from .filter_order_criteria import FilterOrderCriteria
    from .job_batch_completion_policy import JobBatchCompletionPolicy
    from .job_batch_dispatch_item import JobBatchDispatchItem
    from .job_batch_dispatch_request import JobBatchDispatchRequest
    from .job_batch_status import JobBatchStatus
    from .job_bulk_occurrence_request import JobBulkOccurrenceRequest
    from .job_dispatch_options import JobDispatchOptions
    from .job_dispatch_request import JobDispatchRequest
    from .job_execution_status import JobExecutionStatus
    from .job_maintenance_report import JobMaintenanceReport
    from .job_occurrence_status import JobOccurrenceStatus
    from .job_reason_request import JobReasonRequest
    from .job_scheduler_batch_model import JobSchedulerBatchModel
    from .job_scheduler_job_model import JobSchedulerJobModel
    from .job_scheduler_occurrence_model import JobSchedulerOccurrenceModel
    from .job_scheduler_recurring_trigger_model import JobSchedulerRecurringTriggerModel
    from .job_scheduler_trigger_model import JobSchedulerTriggerModel
    from .job_trigger_type import JobTriggerType
    from .metric_latency_model import MetricLatencyModel
    from .metric_value_model import MetricValueModel
    from .metrics_overview_feature_model import MetricsOverviewFeatureModel
    from .metrics_overview_snapshot_model import MetricsOverviewSnapshotModel
    from .metrics_snapshot_model import MetricsSnapshotModel
    from .o_auth2error import OAuth2Error
    from .oauth_scope import OauthScope
    from .open_id_configuration import OpenIdConfiguration
    from .order_direction import OrderDirection
    from .problem_details import ProblemDetails
    from .problem_error import ProblemError
    from .property_bag import PropertyBag
    from .result_of_job_batch_dispatch_result import ResultOfJobBatchDispatchResult
    from .result_of_job_bulk_operation_result import ResultOfJobBulkOperationResult
    from .result_of_job_dispatch_result import ResultOfJobDispatchResult
    from .result_of_job_scheduler_dashboard_navigation_model import ResultOfJobSchedulerDashboardNavigationModel
    from .result_of_job_scheduler_dashboard_overview_model import ResultOfJobSchedulerDashboardOverviewModel
    from .result_of_job_scheduler_dashboard_summary_model import ResultOfJobSchedulerDashboardSummaryModel
    from .result_of_job_scheduler_metrics_model import ResultOfJobSchedulerMetricsModel
    from .result_of_job_scheduler_timeline_model import ResultOfJobSchedulerTimelineModel
    from .result_paged_of_job_scheduler_batch_child_occurrence_model import (
        ResultPagedOfJobSchedulerBatchChildOccurrenceModel,
    )
    from .result_paged_of_job_scheduler_batch_history_model import ResultPagedOfJobSchedulerBatchHistoryModel
    from .result_paged_of_job_scheduler_batch_model import ResultPagedOfJobSchedulerBatchModel
    from .result_paged_of_job_scheduler_dependency_model import ResultPagedOfJobSchedulerDependencyModel
    from .result_paged_of_job_scheduler_execution_history_model import ResultPagedOfJobSchedulerExecutionHistoryModel
    from .result_paged_of_job_scheduler_execution_model import ResultPagedOfJobSchedulerExecutionModel
    from .result_paged_of_job_scheduler_job_model import ResultPagedOfJobSchedulerJobModel
    from .result_paged_of_job_scheduler_lease_model import ResultPagedOfJobSchedulerLeaseModel
    from .result_paged_of_job_scheduler_occurrence_model import ResultPagedOfJobSchedulerOccurrenceModel
    from .result_paged_of_job_scheduler_recurring_trigger_model import ResultPagedOfJobSchedulerRecurringTriggerModel
    from .result_paged_of_job_scheduler_retry_model import ResultPagedOfJobSchedulerRetryModel
    from .result_paged_of_job_scheduler_server_model import ResultPagedOfJobSchedulerServerModel
    from .result_paged_of_job_scheduler_trigger_model import ResultPagedOfJobSchedulerTriggerModel
    from .result_problem_data import ResultProblemData
    from .result_problem_details import ResultProblemDetails
    from .result_problem_error import ResultProblemError
    from .result_problem_result import ResultProblemResult
    from .specification_node import SpecificationNode
    from .system_info import SystemInfo
    from .system_module import SystemModule
    from .token_response import TokenResponse
    from .user_debug_info import UserDebugInfo
    from .user_info_response import UserInfoResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AspNetMetricsSnapshotModel": ".asp_net_metrics_snapshot_model",
    "AspNetRouteMetricsModel": ".asp_net_route_metrics_model",
    "AspNetRouteMetricsSnapshotModel": ".asp_net_route_metrics_snapshot_model",
    "BdkFeatureSnapshotModel": ".bdk_feature_snapshot_model",
    "BdkHistogramSnapshotModel": ".bdk_histogram_snapshot_model",
    "BdkMetricDescriptorModel": ".bdk_metric_descriptor_model",
    "CompositeSpecification": ".composite_specification",
    "CustomerAddressModel": ".customer_address_model",
    "CustomerModel": ".customer_model",
    "DebugInfoResponse": ".debug_info_response",
    "DevClientDebugInfo": ".dev_client_debug_info",
    "DotNetMetricsSnapshotModel": ".dot_net_metrics_snapshot_model",
    "EndpointDebugInfo": ".endpoint_debug_info",
    "FilterCriteria": ".filter_criteria",
    "FilterModel": ".filter_model",
    "FilterOrderCriteria": ".filter_order_criteria",
    "JobBatchCompletionPolicy": ".job_batch_completion_policy",
    "JobBatchDispatchItem": ".job_batch_dispatch_item",
    "JobBatchDispatchRequest": ".job_batch_dispatch_request",
    "JobBatchStatus": ".job_batch_status",
    "JobBulkOccurrenceRequest": ".job_bulk_occurrence_request",
    "JobDispatchOptions": ".job_dispatch_options",
    "JobDispatchRequest": ".job_dispatch_request",
    "JobExecutionStatus": ".job_execution_status",
    "JobMaintenanceReport": ".job_maintenance_report",
    "JobOccurrenceStatus": ".job_occurrence_status",
    "JobReasonRequest": ".job_reason_request",
    "JobSchedulerBatchModel": ".job_scheduler_batch_model",
    "JobSchedulerJobModel": ".job_scheduler_job_model",
    "JobSchedulerOccurrenceModel": ".job_scheduler_occurrence_model",
    "JobSchedulerRecurringTriggerModel": ".job_scheduler_recurring_trigger_model",
    "JobSchedulerTriggerModel": ".job_scheduler_trigger_model",
    "JobTriggerType": ".job_trigger_type",
    "MetricLatencyModel": ".metric_latency_model",
    "MetricValueModel": ".metric_value_model",
    "MetricsOverviewFeatureModel": ".metrics_overview_feature_model",
    "MetricsOverviewSnapshotModel": ".metrics_overview_snapshot_model",
    "MetricsSnapshotModel": ".metrics_snapshot_model",
    "OAuth2Error": ".o_auth2error",
    "OauthScope": ".oauth_scope",
    "OpenIdConfiguration": ".open_id_configuration",
    "OrderDirection": ".order_direction",
    "ProblemDetails": ".problem_details",
    "ProblemError": ".problem_error",
    "PropertyBag": ".property_bag",
    "ResultOfJobBatchDispatchResult": ".result_of_job_batch_dispatch_result",
    "ResultOfJobBulkOperationResult": ".result_of_job_bulk_operation_result",
    "ResultOfJobDispatchResult": ".result_of_job_dispatch_result",
    "ResultOfJobSchedulerDashboardNavigationModel": ".result_of_job_scheduler_dashboard_navigation_model",
    "ResultOfJobSchedulerDashboardOverviewModel": ".result_of_job_scheduler_dashboard_overview_model",
    "ResultOfJobSchedulerDashboardSummaryModel": ".result_of_job_scheduler_dashboard_summary_model",
    "ResultOfJobSchedulerMetricsModel": ".result_of_job_scheduler_metrics_model",
    "ResultOfJobSchedulerTimelineModel": ".result_of_job_scheduler_timeline_model",
    "ResultPagedOfJobSchedulerBatchChildOccurrenceModel": ".result_paged_of_job_scheduler_batch_child_occurrence_model",
    "ResultPagedOfJobSchedulerBatchHistoryModel": ".result_paged_of_job_scheduler_batch_history_model",
    "ResultPagedOfJobSchedulerBatchModel": ".result_paged_of_job_scheduler_batch_model",
    "ResultPagedOfJobSchedulerDependencyModel": ".result_paged_of_job_scheduler_dependency_model",
    "ResultPagedOfJobSchedulerExecutionHistoryModel": ".result_paged_of_job_scheduler_execution_history_model",
    "ResultPagedOfJobSchedulerExecutionModel": ".result_paged_of_job_scheduler_execution_model",
    "ResultPagedOfJobSchedulerJobModel": ".result_paged_of_job_scheduler_job_model",
    "ResultPagedOfJobSchedulerLeaseModel": ".result_paged_of_job_scheduler_lease_model",
    "ResultPagedOfJobSchedulerOccurrenceModel": ".result_paged_of_job_scheduler_occurrence_model",
    "ResultPagedOfJobSchedulerRecurringTriggerModel": ".result_paged_of_job_scheduler_recurring_trigger_model",
    "ResultPagedOfJobSchedulerRetryModel": ".result_paged_of_job_scheduler_retry_model",
    "ResultPagedOfJobSchedulerServerModel": ".result_paged_of_job_scheduler_server_model",
    "ResultPagedOfJobSchedulerTriggerModel": ".result_paged_of_job_scheduler_trigger_model",
    "ResultProblemData": ".result_problem_data",
    "ResultProblemDetails": ".result_problem_details",
    "ResultProblemError": ".result_problem_error",
    "ResultProblemResult": ".result_problem_result",
    "SpecificationNode": ".specification_node",
    "SystemInfo": ".system_info",
    "SystemModule": ".system_module",
    "TokenResponse": ".token_response",
    "UserDebugInfo": ".user_debug_info",
    "UserInfoResponse": ".user_info_response",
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
    "AspNetMetricsSnapshotModel",
    "AspNetRouteMetricsModel",
    "AspNetRouteMetricsSnapshotModel",
    "BdkFeatureSnapshotModel",
    "BdkHistogramSnapshotModel",
    "BdkMetricDescriptorModel",
    "CompositeSpecification",
    "CustomerAddressModel",
    "CustomerModel",
    "DebugInfoResponse",
    "DevClientDebugInfo",
    "DotNetMetricsSnapshotModel",
    "EndpointDebugInfo",
    "FilterCriteria",
    "FilterModel",
    "FilterOrderCriteria",
    "JobBatchCompletionPolicy",
    "JobBatchDispatchItem",
    "JobBatchDispatchRequest",
    "JobBatchStatus",
    "JobBulkOccurrenceRequest",
    "JobDispatchOptions",
    "JobDispatchRequest",
    "JobExecutionStatus",
    "JobMaintenanceReport",
    "JobOccurrenceStatus",
    "JobReasonRequest",
    "JobSchedulerBatchModel",
    "JobSchedulerJobModel",
    "JobSchedulerOccurrenceModel",
    "JobSchedulerRecurringTriggerModel",
    "JobSchedulerTriggerModel",
    "JobTriggerType",
    "MetricLatencyModel",
    "MetricValueModel",
    "MetricsOverviewFeatureModel",
    "MetricsOverviewSnapshotModel",
    "MetricsSnapshotModel",
    "OAuth2Error",
    "OauthScope",
    "OpenIdConfiguration",
    "OrderDirection",
    "ProblemDetails",
    "ProblemError",
    "PropertyBag",
    "ResultOfJobBatchDispatchResult",
    "ResultOfJobBulkOperationResult",
    "ResultOfJobDispatchResult",
    "ResultOfJobSchedulerDashboardNavigationModel",
    "ResultOfJobSchedulerDashboardOverviewModel",
    "ResultOfJobSchedulerDashboardSummaryModel",
    "ResultOfJobSchedulerMetricsModel",
    "ResultOfJobSchedulerTimelineModel",
    "ResultPagedOfJobSchedulerBatchChildOccurrenceModel",
    "ResultPagedOfJobSchedulerBatchHistoryModel",
    "ResultPagedOfJobSchedulerBatchModel",
    "ResultPagedOfJobSchedulerDependencyModel",
    "ResultPagedOfJobSchedulerExecutionHistoryModel",
    "ResultPagedOfJobSchedulerExecutionModel",
    "ResultPagedOfJobSchedulerJobModel",
    "ResultPagedOfJobSchedulerLeaseModel",
    "ResultPagedOfJobSchedulerOccurrenceModel",
    "ResultPagedOfJobSchedulerRecurringTriggerModel",
    "ResultPagedOfJobSchedulerRetryModel",
    "ResultPagedOfJobSchedulerServerModel",
    "ResultPagedOfJobSchedulerTriggerModel",
    "ResultProblemData",
    "ResultProblemDetails",
    "ResultProblemError",
    "ResultProblemResult",
    "SpecificationNode",
    "SystemInfo",
    "SystemModule",
    "TokenResponse",
    "UserDebugInfo",
    "UserInfoResponse",
]
