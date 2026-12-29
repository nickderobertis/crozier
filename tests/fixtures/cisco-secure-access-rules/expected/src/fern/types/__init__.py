



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .application_category_ids import ApplicationCategoryIds
    from .application_id import ApplicationId
    from .application_ids import ApplicationIds
    from .application_list import ApplicationList
    from .application_list_id import ApplicationListId
    from .application_list_name import ApplicationListName
    from .application_list_request import ApplicationListRequest
    from .application_lists import ApplicationLists
    from .application_lists_result_inner import ApplicationListsResultInner
    from .application_usage_response import ApplicationUsageResponse
    from .application_usage_response_inner import ApplicationUsageResponseInner
    from .application_usage_response_inner_used_by import ApplicationUsageResponseInnerUsedBy
    from .application_usage_response_inner_used_by_application_lists_inner import (
        ApplicationUsageResponseInnerUsedByApplicationListsInner,
    )
    from .attribute_name import AttributeName
    from .attribute_name_destination import AttributeNameDestination
    from .attribute_name_destination_composite import AttributeNameDestinationComposite
    from .attribute_name_in_query import AttributeNameInQuery
    from .attribute_name_source import AttributeNameSource
    from .attribute_name_source_composite import AttributeNameSourceComposite
    from .attribute_operator import AttributeOperator
    from .attribute_value import AttributeValue
    from .attribute_value_array_integers import AttributeValueArrayIntegers
    from .attribute_value_array_strings import AttributeValueArrayStrings
    from .attribute_value_in_query import AttributeValueInQuery
    from .created_at_application_list import CreatedAtApplicationList
    from .created_at_rule import CreatedAtRule
    from .created_at_rule_setting import CreatedAtRuleSetting
    from .created_at_setting import CreatedAtSetting
    from .get_application_lists400response import GetApplicationLists400Response
    from .get_application_lists401response import GetApplicationLists401Response
    from .get_application_lists403response import GetApplicationLists403Response
    from .get_application_lists404response import GetApplicationLists404Response
    from .get_application_lists500response import GetApplicationLists500Response
    from .is_default import IsDefault
    from .modified_at_application_list import ModifiedAtApplicationList
    from .modified_at_rule import ModifiedAtRule
    from .modified_at_rule_setting import ModifiedAtRuleSetting
    from .modified_at_setting import ModifiedAtSetting
    from .modified_by import ModifiedBy
    from .oauth_scope import OauthScope
    from .organization_id import OrganizationId
    from .put_rules_request_properties_inner import PutRulesRequestPropertiesInner
    from .regions import Regions
    from .regions_results_inner import RegionsResultsInner
    from .regions_results_inner_countries_inner import RegionsResultsInnerCountriesInner
    from .rule import Rule
    from .rule_action import RuleAction
    from .rule_conditions import RuleConditions
    from .rule_conditions_inner import RuleConditionsInner
    from .rule_description import RuleDescription
    from .rule_filter_destinations_example import RuleFilterDestinationsExample
    from .rule_filter_destinations_example_value import RuleFilterDestinationsExampleValue
    from .rule_filter_sources_example import RuleFilterSourcesExample
    from .rule_filter_sources_example_value import RuleFilterSourcesExampleValue
    from .rule_filters import RuleFilters
    from .rule_filters_value import RuleFiltersValue
    from .rule_id import RuleId
    from .rule_is_default import RuleIsDefault
    from .rule_is_enabled import RuleIsEnabled
    from .rule_name import RuleName
    from .rule_priority import RulePriority
    from .rule_settings import RuleSettings
    from .rule_settings_inner import RuleSettingsInner
    from .rule_source_dest_filters import RuleSourceDestFilters
    from .rules import Rules
    from .rules_response import RulesResponse
    from .rules_response_inner import RulesResponseInner
    from .setting_description import SettingDescription
    from .setting_name import SettingName
    from .setting_response import SettingResponse
    from .setting_response_inner import SettingResponseInner
    from .setting_types_response import SettingTypesResponse
    from .setting_types_response_inner import SettingTypesResponseInner
    from .setting_types_response_inner_type_description import SettingTypesResponseInnerTypeDescription
    from .setting_types_response_inner_type_name import SettingTypesResponseInnerTypeName
    from .setting_value import SettingValue
    from .settings_request import SettingsRequest
    from .settings_request_inner import SettingsRequestInner
    from .settings_response import SettingsResponse
    from .settings_response_inner import SettingsResponseInner
    from .settings_response_object import SettingsResponseObject
_dynamic_imports: typing.Dict[str, str] = {
    "ApplicationCategoryIds": ".application_category_ids",
    "ApplicationId": ".application_id",
    "ApplicationIds": ".application_ids",
    "ApplicationList": ".application_list",
    "ApplicationListId": ".application_list_id",
    "ApplicationListName": ".application_list_name",
    "ApplicationListRequest": ".application_list_request",
    "ApplicationLists": ".application_lists",
    "ApplicationListsResultInner": ".application_lists_result_inner",
    "ApplicationUsageResponse": ".application_usage_response",
    "ApplicationUsageResponseInner": ".application_usage_response_inner",
    "ApplicationUsageResponseInnerUsedBy": ".application_usage_response_inner_used_by",
    "ApplicationUsageResponseInnerUsedByApplicationListsInner": ".application_usage_response_inner_used_by_application_lists_inner",
    "AttributeName": ".attribute_name",
    "AttributeNameDestination": ".attribute_name_destination",
    "AttributeNameDestinationComposite": ".attribute_name_destination_composite",
    "AttributeNameInQuery": ".attribute_name_in_query",
    "AttributeNameSource": ".attribute_name_source",
    "AttributeNameSourceComposite": ".attribute_name_source_composite",
    "AttributeOperator": ".attribute_operator",
    "AttributeValue": ".attribute_value",
    "AttributeValueArrayIntegers": ".attribute_value_array_integers",
    "AttributeValueArrayStrings": ".attribute_value_array_strings",
    "AttributeValueInQuery": ".attribute_value_in_query",
    "CreatedAtApplicationList": ".created_at_application_list",
    "CreatedAtRule": ".created_at_rule",
    "CreatedAtRuleSetting": ".created_at_rule_setting",
    "CreatedAtSetting": ".created_at_setting",
    "GetApplicationLists400Response": ".get_application_lists400response",
    "GetApplicationLists401Response": ".get_application_lists401response",
    "GetApplicationLists403Response": ".get_application_lists403response",
    "GetApplicationLists404Response": ".get_application_lists404response",
    "GetApplicationLists500Response": ".get_application_lists500response",
    "IsDefault": ".is_default",
    "ModifiedAtApplicationList": ".modified_at_application_list",
    "ModifiedAtRule": ".modified_at_rule",
    "ModifiedAtRuleSetting": ".modified_at_rule_setting",
    "ModifiedAtSetting": ".modified_at_setting",
    "ModifiedBy": ".modified_by",
    "OauthScope": ".oauth_scope",
    "OrganizationId": ".organization_id",
    "PutRulesRequestPropertiesInner": ".put_rules_request_properties_inner",
    "Regions": ".regions",
    "RegionsResultsInner": ".regions_results_inner",
    "RegionsResultsInnerCountriesInner": ".regions_results_inner_countries_inner",
    "Rule": ".rule",
    "RuleAction": ".rule_action",
    "RuleConditions": ".rule_conditions",
    "RuleConditionsInner": ".rule_conditions_inner",
    "RuleDescription": ".rule_description",
    "RuleFilterDestinationsExample": ".rule_filter_destinations_example",
    "RuleFilterDestinationsExampleValue": ".rule_filter_destinations_example_value",
    "RuleFilterSourcesExample": ".rule_filter_sources_example",
    "RuleFilterSourcesExampleValue": ".rule_filter_sources_example_value",
    "RuleFilters": ".rule_filters",
    "RuleFiltersValue": ".rule_filters_value",
    "RuleId": ".rule_id",
    "RuleIsDefault": ".rule_is_default",
    "RuleIsEnabled": ".rule_is_enabled",
    "RuleName": ".rule_name",
    "RulePriority": ".rule_priority",
    "RuleSettings": ".rule_settings",
    "RuleSettingsInner": ".rule_settings_inner",
    "RuleSourceDestFilters": ".rule_source_dest_filters",
    "Rules": ".rules",
    "RulesResponse": ".rules_response",
    "RulesResponseInner": ".rules_response_inner",
    "SettingDescription": ".setting_description",
    "SettingName": ".setting_name",
    "SettingResponse": ".setting_response",
    "SettingResponseInner": ".setting_response_inner",
    "SettingTypesResponse": ".setting_types_response",
    "SettingTypesResponseInner": ".setting_types_response_inner",
    "SettingTypesResponseInnerTypeDescription": ".setting_types_response_inner_type_description",
    "SettingTypesResponseInnerTypeName": ".setting_types_response_inner_type_name",
    "SettingValue": ".setting_value",
    "SettingsRequest": ".settings_request",
    "SettingsRequestInner": ".settings_request_inner",
    "SettingsResponse": ".settings_response",
    "SettingsResponseInner": ".settings_response_inner",
    "SettingsResponseObject": ".settings_response_object",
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
    "ApplicationCategoryIds",
    "ApplicationId",
    "ApplicationIds",
    "ApplicationList",
    "ApplicationListId",
    "ApplicationListName",
    "ApplicationListRequest",
    "ApplicationLists",
    "ApplicationListsResultInner",
    "ApplicationUsageResponse",
    "ApplicationUsageResponseInner",
    "ApplicationUsageResponseInnerUsedBy",
    "ApplicationUsageResponseInnerUsedByApplicationListsInner",
    "AttributeName",
    "AttributeNameDestination",
    "AttributeNameDestinationComposite",
    "AttributeNameInQuery",
    "AttributeNameSource",
    "AttributeNameSourceComposite",
    "AttributeOperator",
    "AttributeValue",
    "AttributeValueArrayIntegers",
    "AttributeValueArrayStrings",
    "AttributeValueInQuery",
    "CreatedAtApplicationList",
    "CreatedAtRule",
    "CreatedAtRuleSetting",
    "CreatedAtSetting",
    "GetApplicationLists400Response",
    "GetApplicationLists401Response",
    "GetApplicationLists403Response",
    "GetApplicationLists404Response",
    "GetApplicationLists500Response",
    "IsDefault",
    "ModifiedAtApplicationList",
    "ModifiedAtRule",
    "ModifiedAtRuleSetting",
    "ModifiedAtSetting",
    "ModifiedBy",
    "OauthScope",
    "OrganizationId",
    "PutRulesRequestPropertiesInner",
    "Regions",
    "RegionsResultsInner",
    "RegionsResultsInnerCountriesInner",
    "Rule",
    "RuleAction",
    "RuleConditions",
    "RuleConditionsInner",
    "RuleDescription",
    "RuleFilterDestinationsExample",
    "RuleFilterDestinationsExampleValue",
    "RuleFilterSourcesExample",
    "RuleFilterSourcesExampleValue",
    "RuleFilters",
    "RuleFiltersValue",
    "RuleId",
    "RuleIsDefault",
    "RuleIsEnabled",
    "RuleName",
    "RulePriority",
    "RuleSettings",
    "RuleSettingsInner",
    "RuleSourceDestFilters",
    "Rules",
    "RulesResponse",
    "RulesResponseInner",
    "SettingDescription",
    "SettingName",
    "SettingResponse",
    "SettingResponseInner",
    "SettingTypesResponse",
    "SettingTypesResponseInner",
    "SettingTypesResponseInnerTypeDescription",
    "SettingTypesResponseInnerTypeName",
    "SettingValue",
    "SettingsRequest",
    "SettingsRequestInner",
    "SettingsResponse",
    "SettingsResponseInner",
    "SettingsResponseObject",
]
