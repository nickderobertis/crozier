



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account import Account
    from .account_feature import AccountFeature
    from .account_feature_source import AccountFeatureSource
    from .action import Action
    from .attribute import Attribute
    from .attribute_condition_type import AttributeConditionType
    from .audience import Audience
    from .bucketing_information import BucketingInformation
    from .bucketing_information_item import BucketingInformationItem
    from .campaign import Campaign
    from .campaign_metric_results import CampaignMetricResults
    from .campaign_metric_results_aggregator import CampaignMetricResultsAggregator
    from .campaign_metric_results_field import CampaignMetricResultsField
    from .campaign_metric_results_scope import CampaignMetricResultsScope
    from .campaign_metric_results_winning_direction import CampaignMetricResultsWinningDirection
    from .campaign_results import CampaignResults
    from .campaign_status import CampaignStatus
    from .campaign_type import CampaignType
    from .change import Change
    from .change_attribute import ChangeAttribute
    from .change_config import ChangeConfig
    from .change_detail import ChangeDetail
    from .change_history_change import ChangeHistoryChange
    from .change_history_change_change_type import ChangeHistoryChangeChangeType
    from .change_history_change_source import ChangeHistoryChangeSource
    from .change_rearrange import ChangeRearrange
    from .change_revision import ChangeRevision
    from .change_type import ChangeType
    from .choices import Choices
    from .collaborator_entry import CollaboratorEntry
    from .credentials_item import CredentialsItem
    from .css_attribute import CssAttribute
    from .current_account import CurrentAccount
    from .custom_event import CustomEvent
    from .custom_event_event_type import CustomEventEventType
    from .datafile import Datafile
    from .datapoint import Datapoint
    from .datapoint_lift_status import DatapointLiftStatus
    from .e3credentials import E3Credentials
    from .entity import Entity
    from .environment import Environment
    from .error import Error
    from .error_messages import ErrorMessages
    from .event import Event
    from .event_categories import EventCategories
    from .event_event_type import EventEventType
    from .experiment import Experiment
    from .experiment_environment import ExperimentEnvironment
    from .experiment_environment_status import ExperimentEnvironmentStatus
    from .experiment_environment_update import ExperimentEnvironmentUpdate
    from .experiment_environment_update_status import ExperimentEnvironmentUpdateStatus
    from .experiment_metric_conclusion import ExperimentMetricConclusion
    from .experiment_metric_results import ExperimentMetricResults
    from .experiment_metric_results_aggregator import ExperimentMetricResultsAggregator
    from .experiment_metric_results_field import ExperimentMetricResultsField
    from .experiment_metric_results_scope import ExperimentMetricResultsScope
    from .experiment_metric_results_winning_direction import ExperimentMetricResultsWinningDirection
    from .experiment_metric_timeseries import ExperimentMetricTimeseries
    from .experiment_metric_timeseries_aggregator import ExperimentMetricTimeseriesAggregator
    from .experiment_metric_timeseries_field import ExperimentMetricTimeseriesField
    from .experiment_metric_timeseries_scope import ExperimentMetricTimeseriesScope
    from .experiment_metric_timeseries_winning_direction import ExperimentMetricTimeseriesWinningDirection
    from .experiment_multivariate_traffic_policy import ExperimentMultivariateTrafficPolicy
    from .experiment_results import ExperimentResults
    from .experiment_results_report import ExperimentResultsReport
    from .experiment_results_report_inferred_outcome import ExperimentResultsReportInferredOutcome
    from .experiment_status import ExperimentStatus
    from .experiment_summary import ExperimentSummary
    from .experiment_summary_type import ExperimentSummaryType
    from .experiment_timeseries import ExperimentTimeseries
    from .experiment_type import ExperimentType
    from .experiment_variation_reach import ExperimentVariationReach
    from .experiment_whitelist_item import ExperimentWhitelistItem
    from .extension import Extension
    from .feature import Feature
    from .feature_environment import FeatureEnvironment
    from .feature_variable import FeatureVariable
    from .feature_variable_type import FeatureVariableType
    from .feature_variable_update import FeatureVariableUpdate
    from .feature_variable_update_type import FeatureVariableUpdateType
    from .field import Field
    from .field_field_type import FieldFieldType
    from .group import Group
    from .group_entity import GroupEntity
    from .group_entity_kind import GroupEntityKind
    from .implementation import Implementation
    from .impressions_usage import ImpressionsUsage
    from .impressions_usage_summary import ImpressionsUsageSummary
    from .in_page_event import InPageEvent
    from .in_page_event_config import InPageEventConfig
    from .in_page_event_event_type import InPageEventEventType
    from .list_attribute import ListAttribute
    from .list_attribute_list_type import ListAttributeListType
    from .me import Me
    from .metric import Metric
    from .metric_aggregator import MetricAggregator
    from .metric_field import MetricField
    from .metric_scope import MetricScope
    from .metric_winning_direction import MetricWinningDirection
    from .oauth_scope import OauthScope
    from .options import Options
    from .page import Page
    from .page_activation_type import PageActivationType
    from .page_category import PageCategory
    from .page_page_type import PagePageType
    from .plan import Plan
    from .plan_status import PlanStatus
    from .plan_unit_of_measurement import PlanUnitOfMeasurement
    from .product_usage import ProductUsage
    from .product_usage_product_name import ProductUsageProductName
    from .project import Project
    from .project_platform import ProjectPlatform
    from .project_role import ProjectRole
    from .project_role_invitation_status import ProjectRoleInvitationStatus
    from .project_role_role import ProjectRoleRole
    from .project_sdks_item import ProjectSdksItem
    from .project_status import ProjectStatus
    from .project_third_party_platform import ProjectThirdPartyPlatform
    from .results_share_link import ResultsShareLink
    from .revision import Revision
    from .rollout_rule import RolloutRule
    from .schedule import Schedule
    from .schedule_update import ScheduleUpdate
    from .scheduled_job import ScheduledJob
    from .scheduled_job_frequency import ScheduledJobFrequency
    from .scheduled_job_job_type import ScheduledJobJobType
    from .scheduled_job_output_channels import ScheduledJobOutputChannels
    from .scheduled_job_update import ScheduledJobUpdate
    from .scheduled_job_update_frequency import ScheduledJobUpdateFrequency
    from .scheduled_job_update_job_type import ScheduledJobUpdateJobType
    from .scheduled_job_update_output_channels import ScheduledJobUpdateOutputChannels
    from .search_result import SearchResult
    from .search_result_type import SearchResultType
    from .section import Section
    from .shared_code_change import SharedCodeChange
    from .shared_code_change_type import SharedCodeChangeType
    from .stats_config import StatsConfig
    from .stats_config_difference_type import StatsConfigDifferenceType
    from .subject_access_request import SubjectAccessRequest
    from .subject_access_request_data_type import SubjectAccessRequestDataType
    from .subject_access_request_identifier_type import SubjectAccessRequestIdentifierType
    from .subject_access_request_internal import SubjectAccessRequestInternal
    from .subject_access_request_internal_data_source import SubjectAccessRequestInternalDataSource
    from .subject_access_request_internal_data_type import SubjectAccessRequestInternalDataType
    from .subject_access_request_internal_identifier_type import SubjectAccessRequestInternalIdentifierType
    from .subject_access_request_internal_request_type import SubjectAccessRequestInternalRequestType
    from .subject_access_request_internal_status import SubjectAccessRequestInternalStatus
    from .subject_access_request_request_type import SubjectAccessRequestRequestType
    from .subject_access_request_status import SubjectAccessRequestStatus
    from .subject_access_request_update import SubjectAccessRequestUpdate
    from .subject_access_request_update_status import SubjectAccessRequestUpdateStatus
    from .timeseries_datapoint import TimeseriesDatapoint
    from .url_targeting import UrlTargeting
    from .url_targeting_activation_type import UrlTargetingActivationType
    from .user import User
    from .user_profile import UserProfile
    from .user_proxy import UserProxy
    from .user_proxy_proxy_type import UserProxyProxyType
    from .variant_results import VariantResults
    from .variant_results_level import VariantResultsLevel
    from .variant_timeseries import VariantTimeseries
    from .variant_timeseries_level import VariantTimeseriesLevel
    from .variation import Variation
    from .variation_reach import VariationReach
    from .variation_status import VariationStatus
    from .variation_update import VariationUpdate
    from .variation_update_status import VariationUpdateStatus
    from .web_snippet import WebSnippet
    from .web_snippet_library import WebSnippetLibrary
    from .web_snippet_update import WebSnippetUpdate
    from .web_snippet_update_library import WebSnippetUpdateLibrary
    from .web_snippet_update_visitor_id_locator_type import WebSnippetUpdateVisitorIdLocatorType
    from .web_snippet_visitor_id_locator_type import WebSnippetVisitorIdLocatorType
_dynamic_imports: typing.Dict[str, str] = {
    "Account": ".account",
    "AccountFeature": ".account_feature",
    "AccountFeatureSource": ".account_feature_source",
    "Action": ".action",
    "Attribute": ".attribute",
    "AttributeConditionType": ".attribute_condition_type",
    "Audience": ".audience",
    "BucketingInformation": ".bucketing_information",
    "BucketingInformationItem": ".bucketing_information_item",
    "Campaign": ".campaign",
    "CampaignMetricResults": ".campaign_metric_results",
    "CampaignMetricResultsAggregator": ".campaign_metric_results_aggregator",
    "CampaignMetricResultsField": ".campaign_metric_results_field",
    "CampaignMetricResultsScope": ".campaign_metric_results_scope",
    "CampaignMetricResultsWinningDirection": ".campaign_metric_results_winning_direction",
    "CampaignResults": ".campaign_results",
    "CampaignStatus": ".campaign_status",
    "CampaignType": ".campaign_type",
    "Change": ".change",
    "ChangeAttribute": ".change_attribute",
    "ChangeConfig": ".change_config",
    "ChangeDetail": ".change_detail",
    "ChangeHistoryChange": ".change_history_change",
    "ChangeHistoryChangeChangeType": ".change_history_change_change_type",
    "ChangeHistoryChangeSource": ".change_history_change_source",
    "ChangeRearrange": ".change_rearrange",
    "ChangeRevision": ".change_revision",
    "ChangeType": ".change_type",
    "Choices": ".choices",
    "CollaboratorEntry": ".collaborator_entry",
    "CredentialsItem": ".credentials_item",
    "CssAttribute": ".css_attribute",
    "CurrentAccount": ".current_account",
    "CustomEvent": ".custom_event",
    "CustomEventEventType": ".custom_event_event_type",
    "Datafile": ".datafile",
    "Datapoint": ".datapoint",
    "DatapointLiftStatus": ".datapoint_lift_status",
    "E3Credentials": ".e3credentials",
    "Entity": ".entity",
    "Environment": ".environment",
    "Error": ".error",
    "ErrorMessages": ".error_messages",
    "Event": ".event",
    "EventCategories": ".event_categories",
    "EventEventType": ".event_event_type",
    "Experiment": ".experiment",
    "ExperimentEnvironment": ".experiment_environment",
    "ExperimentEnvironmentStatus": ".experiment_environment_status",
    "ExperimentEnvironmentUpdate": ".experiment_environment_update",
    "ExperimentEnvironmentUpdateStatus": ".experiment_environment_update_status",
    "ExperimentMetricConclusion": ".experiment_metric_conclusion",
    "ExperimentMetricResults": ".experiment_metric_results",
    "ExperimentMetricResultsAggregator": ".experiment_metric_results_aggregator",
    "ExperimentMetricResultsField": ".experiment_metric_results_field",
    "ExperimentMetricResultsScope": ".experiment_metric_results_scope",
    "ExperimentMetricResultsWinningDirection": ".experiment_metric_results_winning_direction",
    "ExperimentMetricTimeseries": ".experiment_metric_timeseries",
    "ExperimentMetricTimeseriesAggregator": ".experiment_metric_timeseries_aggregator",
    "ExperimentMetricTimeseriesField": ".experiment_metric_timeseries_field",
    "ExperimentMetricTimeseriesScope": ".experiment_metric_timeseries_scope",
    "ExperimentMetricTimeseriesWinningDirection": ".experiment_metric_timeseries_winning_direction",
    "ExperimentMultivariateTrafficPolicy": ".experiment_multivariate_traffic_policy",
    "ExperimentResults": ".experiment_results",
    "ExperimentResultsReport": ".experiment_results_report",
    "ExperimentResultsReportInferredOutcome": ".experiment_results_report_inferred_outcome",
    "ExperimentStatus": ".experiment_status",
    "ExperimentSummary": ".experiment_summary",
    "ExperimentSummaryType": ".experiment_summary_type",
    "ExperimentTimeseries": ".experiment_timeseries",
    "ExperimentType": ".experiment_type",
    "ExperimentVariationReach": ".experiment_variation_reach",
    "ExperimentWhitelistItem": ".experiment_whitelist_item",
    "Extension": ".extension",
    "Feature": ".feature",
    "FeatureEnvironment": ".feature_environment",
    "FeatureVariable": ".feature_variable",
    "FeatureVariableType": ".feature_variable_type",
    "FeatureVariableUpdate": ".feature_variable_update",
    "FeatureVariableUpdateType": ".feature_variable_update_type",
    "Field": ".field",
    "FieldFieldType": ".field_field_type",
    "Group": ".group",
    "GroupEntity": ".group_entity",
    "GroupEntityKind": ".group_entity_kind",
    "Implementation": ".implementation",
    "ImpressionsUsage": ".impressions_usage",
    "ImpressionsUsageSummary": ".impressions_usage_summary",
    "InPageEvent": ".in_page_event",
    "InPageEventConfig": ".in_page_event_config",
    "InPageEventEventType": ".in_page_event_event_type",
    "ListAttribute": ".list_attribute",
    "ListAttributeListType": ".list_attribute_list_type",
    "Me": ".me",
    "Metric": ".metric",
    "MetricAggregator": ".metric_aggregator",
    "MetricField": ".metric_field",
    "MetricScope": ".metric_scope",
    "MetricWinningDirection": ".metric_winning_direction",
    "OauthScope": ".oauth_scope",
    "Options": ".options",
    "Page": ".page",
    "PageActivationType": ".page_activation_type",
    "PageCategory": ".page_category",
    "PagePageType": ".page_page_type",
    "Plan": ".plan",
    "PlanStatus": ".plan_status",
    "PlanUnitOfMeasurement": ".plan_unit_of_measurement",
    "ProductUsage": ".product_usage",
    "ProductUsageProductName": ".product_usage_product_name",
    "Project": ".project",
    "ProjectPlatform": ".project_platform",
    "ProjectRole": ".project_role",
    "ProjectRoleInvitationStatus": ".project_role_invitation_status",
    "ProjectRoleRole": ".project_role_role",
    "ProjectSdksItem": ".project_sdks_item",
    "ProjectStatus": ".project_status",
    "ProjectThirdPartyPlatform": ".project_third_party_platform",
    "ResultsShareLink": ".results_share_link",
    "Revision": ".revision",
    "RolloutRule": ".rollout_rule",
    "Schedule": ".schedule",
    "ScheduleUpdate": ".schedule_update",
    "ScheduledJob": ".scheduled_job",
    "ScheduledJobFrequency": ".scheduled_job_frequency",
    "ScheduledJobJobType": ".scheduled_job_job_type",
    "ScheduledJobOutputChannels": ".scheduled_job_output_channels",
    "ScheduledJobUpdate": ".scheduled_job_update",
    "ScheduledJobUpdateFrequency": ".scheduled_job_update_frequency",
    "ScheduledJobUpdateJobType": ".scheduled_job_update_job_type",
    "ScheduledJobUpdateOutputChannels": ".scheduled_job_update_output_channels",
    "SearchResult": ".search_result",
    "SearchResultType": ".search_result_type",
    "Section": ".section",
    "SharedCodeChange": ".shared_code_change",
    "SharedCodeChangeType": ".shared_code_change_type",
    "StatsConfig": ".stats_config",
    "StatsConfigDifferenceType": ".stats_config_difference_type",
    "SubjectAccessRequest": ".subject_access_request",
    "SubjectAccessRequestDataType": ".subject_access_request_data_type",
    "SubjectAccessRequestIdentifierType": ".subject_access_request_identifier_type",
    "SubjectAccessRequestInternal": ".subject_access_request_internal",
    "SubjectAccessRequestInternalDataSource": ".subject_access_request_internal_data_source",
    "SubjectAccessRequestInternalDataType": ".subject_access_request_internal_data_type",
    "SubjectAccessRequestInternalIdentifierType": ".subject_access_request_internal_identifier_type",
    "SubjectAccessRequestInternalRequestType": ".subject_access_request_internal_request_type",
    "SubjectAccessRequestInternalStatus": ".subject_access_request_internal_status",
    "SubjectAccessRequestRequestType": ".subject_access_request_request_type",
    "SubjectAccessRequestStatus": ".subject_access_request_status",
    "SubjectAccessRequestUpdate": ".subject_access_request_update",
    "SubjectAccessRequestUpdateStatus": ".subject_access_request_update_status",
    "TimeseriesDatapoint": ".timeseries_datapoint",
    "UrlTargeting": ".url_targeting",
    "UrlTargetingActivationType": ".url_targeting_activation_type",
    "User": ".user",
    "UserProfile": ".user_profile",
    "UserProxy": ".user_proxy",
    "UserProxyProxyType": ".user_proxy_proxy_type",
    "VariantResults": ".variant_results",
    "VariantResultsLevel": ".variant_results_level",
    "VariantTimeseries": ".variant_timeseries",
    "VariantTimeseriesLevel": ".variant_timeseries_level",
    "Variation": ".variation",
    "VariationReach": ".variation_reach",
    "VariationStatus": ".variation_status",
    "VariationUpdate": ".variation_update",
    "VariationUpdateStatus": ".variation_update_status",
    "WebSnippet": ".web_snippet",
    "WebSnippetLibrary": ".web_snippet_library",
    "WebSnippetUpdate": ".web_snippet_update",
    "WebSnippetUpdateLibrary": ".web_snippet_update_library",
    "WebSnippetUpdateVisitorIdLocatorType": ".web_snippet_update_visitor_id_locator_type",
    "WebSnippetVisitorIdLocatorType": ".web_snippet_visitor_id_locator_type",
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
    "Account",
    "AccountFeature",
    "AccountFeatureSource",
    "Action",
    "Attribute",
    "AttributeConditionType",
    "Audience",
    "BucketingInformation",
    "BucketingInformationItem",
    "Campaign",
    "CampaignMetricResults",
    "CampaignMetricResultsAggregator",
    "CampaignMetricResultsField",
    "CampaignMetricResultsScope",
    "CampaignMetricResultsWinningDirection",
    "CampaignResults",
    "CampaignStatus",
    "CampaignType",
    "Change",
    "ChangeAttribute",
    "ChangeConfig",
    "ChangeDetail",
    "ChangeHistoryChange",
    "ChangeHistoryChangeChangeType",
    "ChangeHistoryChangeSource",
    "ChangeRearrange",
    "ChangeRevision",
    "ChangeType",
    "Choices",
    "CollaboratorEntry",
    "CredentialsItem",
    "CssAttribute",
    "CurrentAccount",
    "CustomEvent",
    "CustomEventEventType",
    "Datafile",
    "Datapoint",
    "DatapointLiftStatus",
    "E3Credentials",
    "Entity",
    "Environment",
    "Error",
    "ErrorMessages",
    "Event",
    "EventCategories",
    "EventEventType",
    "Experiment",
    "ExperimentEnvironment",
    "ExperimentEnvironmentStatus",
    "ExperimentEnvironmentUpdate",
    "ExperimentEnvironmentUpdateStatus",
    "ExperimentMetricConclusion",
    "ExperimentMetricResults",
    "ExperimentMetricResultsAggregator",
    "ExperimentMetricResultsField",
    "ExperimentMetricResultsScope",
    "ExperimentMetricResultsWinningDirection",
    "ExperimentMetricTimeseries",
    "ExperimentMetricTimeseriesAggregator",
    "ExperimentMetricTimeseriesField",
    "ExperimentMetricTimeseriesScope",
    "ExperimentMetricTimeseriesWinningDirection",
    "ExperimentMultivariateTrafficPolicy",
    "ExperimentResults",
    "ExperimentResultsReport",
    "ExperimentResultsReportInferredOutcome",
    "ExperimentStatus",
    "ExperimentSummary",
    "ExperimentSummaryType",
    "ExperimentTimeseries",
    "ExperimentType",
    "ExperimentVariationReach",
    "ExperimentWhitelistItem",
    "Extension",
    "Feature",
    "FeatureEnvironment",
    "FeatureVariable",
    "FeatureVariableType",
    "FeatureVariableUpdate",
    "FeatureVariableUpdateType",
    "Field",
    "FieldFieldType",
    "Group",
    "GroupEntity",
    "GroupEntityKind",
    "Implementation",
    "ImpressionsUsage",
    "ImpressionsUsageSummary",
    "InPageEvent",
    "InPageEventConfig",
    "InPageEventEventType",
    "ListAttribute",
    "ListAttributeListType",
    "Me",
    "Metric",
    "MetricAggregator",
    "MetricField",
    "MetricScope",
    "MetricWinningDirection",
    "OauthScope",
    "Options",
    "Page",
    "PageActivationType",
    "PageCategory",
    "PagePageType",
    "Plan",
    "PlanStatus",
    "PlanUnitOfMeasurement",
    "ProductUsage",
    "ProductUsageProductName",
    "Project",
    "ProjectPlatform",
    "ProjectRole",
    "ProjectRoleInvitationStatus",
    "ProjectRoleRole",
    "ProjectSdksItem",
    "ProjectStatus",
    "ProjectThirdPartyPlatform",
    "ResultsShareLink",
    "Revision",
    "RolloutRule",
    "Schedule",
    "ScheduleUpdate",
    "ScheduledJob",
    "ScheduledJobFrequency",
    "ScheduledJobJobType",
    "ScheduledJobOutputChannels",
    "ScheduledJobUpdate",
    "ScheduledJobUpdateFrequency",
    "ScheduledJobUpdateJobType",
    "ScheduledJobUpdateOutputChannels",
    "SearchResult",
    "SearchResultType",
    "Section",
    "SharedCodeChange",
    "SharedCodeChangeType",
    "StatsConfig",
    "StatsConfigDifferenceType",
    "SubjectAccessRequest",
    "SubjectAccessRequestDataType",
    "SubjectAccessRequestIdentifierType",
    "SubjectAccessRequestInternal",
    "SubjectAccessRequestInternalDataSource",
    "SubjectAccessRequestInternalDataType",
    "SubjectAccessRequestInternalIdentifierType",
    "SubjectAccessRequestInternalRequestType",
    "SubjectAccessRequestInternalStatus",
    "SubjectAccessRequestRequestType",
    "SubjectAccessRequestStatus",
    "SubjectAccessRequestUpdate",
    "SubjectAccessRequestUpdateStatus",
    "TimeseriesDatapoint",
    "UrlTargeting",
    "UrlTargetingActivationType",
    "User",
    "UserProfile",
    "UserProxy",
    "UserProxyProxyType",
    "VariantResults",
    "VariantResultsLevel",
    "VariantTimeseries",
    "VariantTimeseriesLevel",
    "Variation",
    "VariationReach",
    "VariationStatus",
    "VariationUpdate",
    "VariationUpdateStatus",
    "WebSnippet",
    "WebSnippetLibrary",
    "WebSnippetUpdate",
    "WebSnippetUpdateLibrary",
    "WebSnippetUpdateVisitorIdLocatorType",
    "WebSnippetVisitorIdLocatorType",
]
