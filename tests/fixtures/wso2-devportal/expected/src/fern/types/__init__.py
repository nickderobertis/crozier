



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .additional_subscription_info import AdditionalSubscriptionInfo
    from .additional_subscription_info_list import AdditionalSubscriptionInfoList
    from .additional_subscription_info_solace_deployed_environments_item import (
        AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItem,
    )
    from .additional_subscription_info_solace_deployed_environments_item_solace_topics_object import (
        AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceTopicsObject,
    )
    from .additional_subscription_info_solace_deployed_environments_item_solace_ur_ls_item import (
        AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceUrLsItem,
    )
    from .advertise_info import AdvertiseInfo
    from .advertise_info_vendor import AdvertiseInfoVendor
    from .api import Api
    from .api_additional_properties_item import ApiAdditionalPropertiesItem
    from .api_business_information import ApiBusinessInformation
    from .api_category import ApiCategory
    from .api_category_list import ApiCategoryList
    from .api_endpoint_ur_ls_item import ApiEndpointUrLsItem
    from .api_endpoint_ur_ls_item_default_version_ur_ls import ApiEndpointUrLsItemDefaultVersionUrLs
    from .api_endpoint_ur_ls_item_ur_ls import ApiEndpointUrLsItemUrLs
    from .api_info import ApiInfo
    from .api_info_additional_properties_item import ApiInfoAdditionalPropertiesItem
    from .api_info_list import ApiInfoList
    from .api_key import ApiKey
    from .api_key_managers import ApiKeyManagers
    from .api_list import ApiList
    from .api_monetization_info import ApiMonetizationInfo
    from .api_monetization_usage import ApiMonetizationUsage
    from .api_operations import ApiOperations
    from .api_search_result import ApiSearchResult
    from .api_tiers_item import ApiTiersItem
    from .api_tiers_item_monetization_attributes import ApiTiersItemMonetizationAttributes
    from .application import Application
    from .application_attribute import ApplicationAttribute
    from .application_attribute_list import ApplicationAttributeList
    from .application_info import ApplicationInfo
    from .application_info_attributes import ApplicationInfoAttributes
    from .application_key import ApplicationKey
    from .application_key_additional_properties import ApplicationKeyAdditionalProperties
    from .application_key_key_type import ApplicationKeyKeyType
    from .application_key_list import ApplicationKeyList
    from .application_key_mode import ApplicationKeyMode
    from .application_key_re_generate_response import ApplicationKeyReGenerateResponse
    from .application_list import ApplicationList
    from .application_token import ApplicationToken
    from .application_token_generate_request import ApplicationTokenGenerateRequest
    from .application_token_generate_request_additional_properties import (
        ApplicationTokenGenerateRequestAdditionalProperties,
    )
    from .application_token_generate_request_grant_type import ApplicationTokenGenerateRequestGrantType
    from .application_token_type import ApplicationTokenType
    from .comment import Comment
    from .comment_entry_point import CommentEntryPoint
    from .comment_list import CommentList
    from .commenter_info import CommenterInfo
    from .document import Document
    from .document_list import DocumentList
    from .document_search_result import DocumentSearchResult
    from .document_search_result_doc_type import DocumentSearchResultDocType
    from .document_search_result_source_type import DocumentSearchResultSourceType
    from .document_search_result_visibility import DocumentSearchResultVisibility
    from .document_source_type import DocumentSourceType
    from .document_type import DocumentType
    from .error import Error
    from .error_list_item import ErrorListItem
    from .graph_ql_custom_complexity_info import GraphQlCustomComplexityInfo
    from .graph_ql_query_complexity_info import GraphQlQueryComplexityInfo
    from .graph_ql_schema_type import GraphQlSchemaType
    from .graph_ql_schema_type_list import GraphQlSchemaTypeList
    from .key_manager_application_configuration import KeyManagerApplicationConfiguration
    from .key_manager_application_configuration_default import KeyManagerApplicationConfigurationDefault
    from .key_manager_application_configuration_values_item import KeyManagerApplicationConfigurationValuesItem
    from .key_manager_info import KeyManagerInfo
    from .key_manager_info_additional_properties import KeyManagerInfoAdditionalProperties
    from .key_manager_info_token_type import KeyManagerInfoTokenType
    from .key_manager_list import KeyManagerList
    from .monetization_info import MonetizationInfo
    from .monetization_info_billing_type import MonetizationInfoBillingType
    from .oauth_scope import OauthScope
    from .pagination import Pagination
    from .rating import Rating
    from .rating_list import RatingList
    from .recommendations import Recommendations
    from .recommended_api import RecommendedApi
    from .scope_info import ScopeInfo
    from .scope_list import ScopeList
    from .search_result import SearchResult
    from .search_result_list import SearchResultList
    from .search_result_type import SearchResultType
    from .settings import Settings
    from .settings_identity_provider import SettingsIdentityProvider
    from .solace_topics import SolaceTopics
    from .subscription import Subscription
    from .subscription_list import SubscriptionList
    from .subscription_status import SubscriptionStatus
    from .tag import Tag
    from .tag_list import TagList
    from .tenant import Tenant
    from .tenant_list import TenantList
    from .throttling_policy import ThrottlingPolicy
    from .throttling_policy_list import ThrottlingPolicyList
    from .throttling_policy_permission_info import ThrottlingPolicyPermissionInfo
    from .throttling_policy_permission_info_type import ThrottlingPolicyPermissionInfoType
    from .throttling_policy_policy_level import ThrottlingPolicyPolicyLevel
    from .throttling_policy_quota_policy_type import ThrottlingPolicyQuotaPolicyType
    from .throttling_policy_tier_plan import ThrottlingPolicyTierPlan
    from .topic import Topic
    from .topic_list import TopicList
    from .user import User
    from .webhook_subscription import WebhookSubscription
    from .webhook_subscription_list import WebhookSubscriptionList
    from .workflow_response import WorkflowResponse
    from .workflow_response_workflow_status import WorkflowResponseWorkflowStatus
_dynamic_imports: typing.Dict[str, str] = {
    "AdditionalSubscriptionInfo": ".additional_subscription_info",
    "AdditionalSubscriptionInfoList": ".additional_subscription_info_list",
    "AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItem": ".additional_subscription_info_solace_deployed_environments_item",
    "AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceTopicsObject": ".additional_subscription_info_solace_deployed_environments_item_solace_topics_object",
    "AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceUrLsItem": ".additional_subscription_info_solace_deployed_environments_item_solace_ur_ls_item",
    "AdvertiseInfo": ".advertise_info",
    "AdvertiseInfoVendor": ".advertise_info_vendor",
    "Api": ".api",
    "ApiAdditionalPropertiesItem": ".api_additional_properties_item",
    "ApiBusinessInformation": ".api_business_information",
    "ApiCategory": ".api_category",
    "ApiCategoryList": ".api_category_list",
    "ApiEndpointUrLsItem": ".api_endpoint_ur_ls_item",
    "ApiEndpointUrLsItemDefaultVersionUrLs": ".api_endpoint_ur_ls_item_default_version_ur_ls",
    "ApiEndpointUrLsItemUrLs": ".api_endpoint_ur_ls_item_ur_ls",
    "ApiInfo": ".api_info",
    "ApiInfoAdditionalPropertiesItem": ".api_info_additional_properties_item",
    "ApiInfoList": ".api_info_list",
    "ApiKey": ".api_key",
    "ApiKeyManagers": ".api_key_managers",
    "ApiList": ".api_list",
    "ApiMonetizationInfo": ".api_monetization_info",
    "ApiMonetizationUsage": ".api_monetization_usage",
    "ApiOperations": ".api_operations",
    "ApiSearchResult": ".api_search_result",
    "ApiTiersItem": ".api_tiers_item",
    "ApiTiersItemMonetizationAttributes": ".api_tiers_item_monetization_attributes",
    "Application": ".application",
    "ApplicationAttribute": ".application_attribute",
    "ApplicationAttributeList": ".application_attribute_list",
    "ApplicationInfo": ".application_info",
    "ApplicationInfoAttributes": ".application_info_attributes",
    "ApplicationKey": ".application_key",
    "ApplicationKeyAdditionalProperties": ".application_key_additional_properties",
    "ApplicationKeyKeyType": ".application_key_key_type",
    "ApplicationKeyList": ".application_key_list",
    "ApplicationKeyMode": ".application_key_mode",
    "ApplicationKeyReGenerateResponse": ".application_key_re_generate_response",
    "ApplicationList": ".application_list",
    "ApplicationToken": ".application_token",
    "ApplicationTokenGenerateRequest": ".application_token_generate_request",
    "ApplicationTokenGenerateRequestAdditionalProperties": ".application_token_generate_request_additional_properties",
    "ApplicationTokenGenerateRequestGrantType": ".application_token_generate_request_grant_type",
    "ApplicationTokenType": ".application_token_type",
    "Comment": ".comment",
    "CommentEntryPoint": ".comment_entry_point",
    "CommentList": ".comment_list",
    "CommenterInfo": ".commenter_info",
    "Document": ".document",
    "DocumentList": ".document_list",
    "DocumentSearchResult": ".document_search_result",
    "DocumentSearchResultDocType": ".document_search_result_doc_type",
    "DocumentSearchResultSourceType": ".document_search_result_source_type",
    "DocumentSearchResultVisibility": ".document_search_result_visibility",
    "DocumentSourceType": ".document_source_type",
    "DocumentType": ".document_type",
    "Error": ".error",
    "ErrorListItem": ".error_list_item",
    "GraphQlCustomComplexityInfo": ".graph_ql_custom_complexity_info",
    "GraphQlQueryComplexityInfo": ".graph_ql_query_complexity_info",
    "GraphQlSchemaType": ".graph_ql_schema_type",
    "GraphQlSchemaTypeList": ".graph_ql_schema_type_list",
    "KeyManagerApplicationConfiguration": ".key_manager_application_configuration",
    "KeyManagerApplicationConfigurationDefault": ".key_manager_application_configuration_default",
    "KeyManagerApplicationConfigurationValuesItem": ".key_manager_application_configuration_values_item",
    "KeyManagerInfo": ".key_manager_info",
    "KeyManagerInfoAdditionalProperties": ".key_manager_info_additional_properties",
    "KeyManagerInfoTokenType": ".key_manager_info_token_type",
    "KeyManagerList": ".key_manager_list",
    "MonetizationInfo": ".monetization_info",
    "MonetizationInfoBillingType": ".monetization_info_billing_type",
    "OauthScope": ".oauth_scope",
    "Pagination": ".pagination",
    "Rating": ".rating",
    "RatingList": ".rating_list",
    "Recommendations": ".recommendations",
    "RecommendedApi": ".recommended_api",
    "ScopeInfo": ".scope_info",
    "ScopeList": ".scope_list",
    "SearchResult": ".search_result",
    "SearchResultList": ".search_result_list",
    "SearchResultType": ".search_result_type",
    "Settings": ".settings",
    "SettingsIdentityProvider": ".settings_identity_provider",
    "SolaceTopics": ".solace_topics",
    "Subscription": ".subscription",
    "SubscriptionList": ".subscription_list",
    "SubscriptionStatus": ".subscription_status",
    "Tag": ".tag",
    "TagList": ".tag_list",
    "Tenant": ".tenant",
    "TenantList": ".tenant_list",
    "ThrottlingPolicy": ".throttling_policy",
    "ThrottlingPolicyList": ".throttling_policy_list",
    "ThrottlingPolicyPermissionInfo": ".throttling_policy_permission_info",
    "ThrottlingPolicyPermissionInfoType": ".throttling_policy_permission_info_type",
    "ThrottlingPolicyPolicyLevel": ".throttling_policy_policy_level",
    "ThrottlingPolicyQuotaPolicyType": ".throttling_policy_quota_policy_type",
    "ThrottlingPolicyTierPlan": ".throttling_policy_tier_plan",
    "Topic": ".topic",
    "TopicList": ".topic_list",
    "User": ".user",
    "WebhookSubscription": ".webhook_subscription",
    "WebhookSubscriptionList": ".webhook_subscription_list",
    "WorkflowResponse": ".workflow_response",
    "WorkflowResponseWorkflowStatus": ".workflow_response_workflow_status",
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
    "AdditionalSubscriptionInfo",
    "AdditionalSubscriptionInfoList",
    "AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItem",
    "AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceTopicsObject",
    "AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceUrLsItem",
    "AdvertiseInfo",
    "AdvertiseInfoVendor",
    "Api",
    "ApiAdditionalPropertiesItem",
    "ApiBusinessInformation",
    "ApiCategory",
    "ApiCategoryList",
    "ApiEndpointUrLsItem",
    "ApiEndpointUrLsItemDefaultVersionUrLs",
    "ApiEndpointUrLsItemUrLs",
    "ApiInfo",
    "ApiInfoAdditionalPropertiesItem",
    "ApiInfoList",
    "ApiKey",
    "ApiKeyManagers",
    "ApiList",
    "ApiMonetizationInfo",
    "ApiMonetizationUsage",
    "ApiOperations",
    "ApiSearchResult",
    "ApiTiersItem",
    "ApiTiersItemMonetizationAttributes",
    "Application",
    "ApplicationAttribute",
    "ApplicationAttributeList",
    "ApplicationInfo",
    "ApplicationInfoAttributes",
    "ApplicationKey",
    "ApplicationKeyAdditionalProperties",
    "ApplicationKeyKeyType",
    "ApplicationKeyList",
    "ApplicationKeyMode",
    "ApplicationKeyReGenerateResponse",
    "ApplicationList",
    "ApplicationToken",
    "ApplicationTokenGenerateRequest",
    "ApplicationTokenGenerateRequestAdditionalProperties",
    "ApplicationTokenGenerateRequestGrantType",
    "ApplicationTokenType",
    "Comment",
    "CommentEntryPoint",
    "CommentList",
    "CommenterInfo",
    "Document",
    "DocumentList",
    "DocumentSearchResult",
    "DocumentSearchResultDocType",
    "DocumentSearchResultSourceType",
    "DocumentSearchResultVisibility",
    "DocumentSourceType",
    "DocumentType",
    "Error",
    "ErrorListItem",
    "GraphQlCustomComplexityInfo",
    "GraphQlQueryComplexityInfo",
    "GraphQlSchemaType",
    "GraphQlSchemaTypeList",
    "KeyManagerApplicationConfiguration",
    "KeyManagerApplicationConfigurationDefault",
    "KeyManagerApplicationConfigurationValuesItem",
    "KeyManagerInfo",
    "KeyManagerInfoAdditionalProperties",
    "KeyManagerInfoTokenType",
    "KeyManagerList",
    "MonetizationInfo",
    "MonetizationInfoBillingType",
    "OauthScope",
    "Pagination",
    "Rating",
    "RatingList",
    "Recommendations",
    "RecommendedApi",
    "ScopeInfo",
    "ScopeList",
    "SearchResult",
    "SearchResultList",
    "SearchResultType",
    "Settings",
    "SettingsIdentityProvider",
    "SolaceTopics",
    "Subscription",
    "SubscriptionList",
    "SubscriptionStatus",
    "Tag",
    "TagList",
    "Tenant",
    "TenantList",
    "ThrottlingPolicy",
    "ThrottlingPolicyList",
    "ThrottlingPolicyPermissionInfo",
    "ThrottlingPolicyPermissionInfoType",
    "ThrottlingPolicyPolicyLevel",
    "ThrottlingPolicyQuotaPolicyType",
    "ThrottlingPolicyTierPlan",
    "Topic",
    "TopicList",
    "User",
    "WebhookSubscription",
    "WebhookSubscriptionList",
    "WorkflowResponse",
    "WorkflowResponseWorkflowStatus",
]
