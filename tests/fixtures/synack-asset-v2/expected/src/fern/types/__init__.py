



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .application_asset import ApplicationAsset
    from .application_binary import ApplicationBinary
    from .array_of_asset_credentials import ArrayOfAssetCredentials
    from .array_of_asset_scripts import ArrayOfAssetScripts
    from .array_of_asset_summaries import ArrayOfAssetSummaries
    from .array_of_assets import ArrayOfAssets
    from .array_of_ip_ranges import ArrayOfIpRanges
    from .array_of_related_assets import ArrayOfRelatedAssets
    from .array_of_scope_rules import ArrayOfScopeRules
    from .array_of_user_role_credentials import ArrayOfUserRoleCredentials
    from .array_of_user_roles import ArrayOfUserRoles
    from .array_of_web_apps import ArrayOfWebApps
    from .asset import Asset
    from .asset_change_status import AssetChangeStatus
    from .asset_credential import AssetCredential
    from .asset_criticality import AssetCriticality
    from .asset_gateway import AssetGateway
    from .asset_lifecycle_state import AssetLifecycleState
    from .asset_listing import AssetListing
    from .asset_origin import AssetOrigin
    from .asset_relationship import AssetRelationship
    from .asset_relationship_type import AssetRelationshipType
    from .asset_relationship_uid import AssetRelationshipUid
    from .asset_relationship_update import AssetRelationshipUpdate
    from .asset_script import AssetScript
    from .asset_stat import AssetStat
    from .asset_summary import AssetSummary
    from .asset_type import AssetType
    from .asset_type_total import AssetTypeTotal
    from .asset_uid import AssetUid
    from .authentication_strategies import AuthenticationStrategies
    from .authentication_strategy import AuthenticationStrategy
    from .base64data import Base64Data
    from .checker_status import CheckerStatus
    from .cloud_account_asset import CloudAccountAsset
    from .cloud_account_properties import CloudAccountProperties
    from .cloud_credential_format import CloudCredentialFormat
    from .cloud_platform import CloudPlatform
    from .creatable import Creatable
    from .credential_counts import CredentialCounts
    from .credential_sharing import CredentialSharing
    from .credential_uid import CredentialUid
    from .criticality_update_count import CriticalityUpdateCount
    from .discovered_assets_page import DiscoveredAssetsPage
    from .discovered_assets_totals import DiscoveredAssetsTotals
    from .discovered_by_relationship import DiscoveredByRelationship
    from .discovered_by_relationship_asset_scanner import DiscoveredByRelationshipAssetScanner
    from .error_code import ErrorCode
    from .external_relationship import ExternalRelationship
    from .external_relationship_target_service import ExternalRelationshipTargetService
    from .external_relationship_type import ExternalRelationshipType
    from .external_uid import ExternalUid
    from .failed_validation import FailedValidation
    from .gateway_asset import GatewayAsset
    from .gateway_id import GatewayId
    from .host_asset import HostAsset
    from .host_properties import HostProperties
    from .host_type import HostType
    from .htt_ping_settings import HttPingSettings
    from .htt_ping_settings_headers import HttPingSettingsHeaders
    from .indexed_failed_validations import IndexedFailedValidations
    from .ip_range import IpRange
    from .lifecycle_update_count import LifecycleUpdateCount
    from .listing_asset import ListingAsset
    from .listing_uid import ListingUid
    from .mobile_application_asset import MobileApplicationAsset
    from .mobile_application_properties import MobileApplicationProperties
    from .mobile_operating_system import MobileOperatingSystem
    from .multi_user_role_credential_update import MultiUserRoleCredentialUpdate
    from .network_asset import NetworkAsset
    from .network_properties import NetworkProperties
    from .network_ref import NetworkRef
    from .oauth_scope import OauthScope
    from .operating_system import OperatingSystem
    from .operation_user_uid import OperationUserUid
    from .organization_uid import OrganizationUid
    from .pagination import Pagination
    from .port import Port
    from .port_number import PortNumber
    from .port_observed_state import PortObservedState
    from .port_protocol import PortProtocol
    from .problem_details import ProblemDetails
    from .related_asset import RelatedAsset
    from .scan_state import ScanState
    from .scope import Scope
    from .scope_rule import ScopeRule
    from .scope_rule_applicability import ScopeRuleApplicability
    from .scope_rule_inclusion import ScopeRuleInclusion
    from .scope_rule_summary import ScopeRuleSummary
    from .script_role import ScriptRole
    from .script_uid import ScriptUid
    from .scripts import Scripts
    from .seed_uid import SeedUid
    from .single_asset import (
        SingleAsset,
        SingleAsset_Cloudaccount,
        SingleAsset_Host,
        SingleAsset_Mobileapp,
        SingleAsset_Network,
        SingleAsset_Webapp,
    )
    from .single_asset_relationship import SingleAssetRelationship, SingleAssetRelationship_DiscoveredBy
    from .single_or_multi_asset import SingleOrMultiAsset
    from .single_or_multi_user_role_credential import SingleOrMultiUserRoleCredential
    from .uid import Uid
    from .updatable import Updatable
    from .user_role import UserRole
    from .user_role_credential import UserRoleCredential
    from .user_role_credential_summary import UserRoleCredentialSummary
    from .user_role_credential_update import UserRoleCredentialUpdate
    from .user_role_credential_update_multi_item import UserRoleCredentialUpdateMultiItem
    from .user_role_script import UserRoleScript
    from .user_role_script_update import UserRoleScriptUpdate
    from .user_role_uid import UserRoleUid
    from .user_uid import UserUid
    from .web_app import WebApp
    from .web_app_credential import WebAppCredential
    from .web_app_scope_rule import WebAppScopeRule
    from .web_app_script import WebAppScript
    from .web_app_script_role import WebAppScriptRole
    from .web_application_asset import WebApplicationAsset
    from .web_application_properties import WebApplicationProperties
    from .web_rule import WebRule
    from .whois import Whois
    from .whois_response import WhoisResponse
    from .writable_uid import WritableUid
_dynamic_imports: typing.Dict[str, str] = {
    "ApplicationAsset": ".application_asset",
    "ApplicationBinary": ".application_binary",
    "ArrayOfAssetCredentials": ".array_of_asset_credentials",
    "ArrayOfAssetScripts": ".array_of_asset_scripts",
    "ArrayOfAssetSummaries": ".array_of_asset_summaries",
    "ArrayOfAssets": ".array_of_assets",
    "ArrayOfIpRanges": ".array_of_ip_ranges",
    "ArrayOfRelatedAssets": ".array_of_related_assets",
    "ArrayOfScopeRules": ".array_of_scope_rules",
    "ArrayOfUserRoleCredentials": ".array_of_user_role_credentials",
    "ArrayOfUserRoles": ".array_of_user_roles",
    "ArrayOfWebApps": ".array_of_web_apps",
    "Asset": ".asset",
    "AssetChangeStatus": ".asset_change_status",
    "AssetCredential": ".asset_credential",
    "AssetCriticality": ".asset_criticality",
    "AssetGateway": ".asset_gateway",
    "AssetLifecycleState": ".asset_lifecycle_state",
    "AssetListing": ".asset_listing",
    "AssetOrigin": ".asset_origin",
    "AssetRelationship": ".asset_relationship",
    "AssetRelationshipType": ".asset_relationship_type",
    "AssetRelationshipUid": ".asset_relationship_uid",
    "AssetRelationshipUpdate": ".asset_relationship_update",
    "AssetScript": ".asset_script",
    "AssetStat": ".asset_stat",
    "AssetSummary": ".asset_summary",
    "AssetType": ".asset_type",
    "AssetTypeTotal": ".asset_type_total",
    "AssetUid": ".asset_uid",
    "AuthenticationStrategies": ".authentication_strategies",
    "AuthenticationStrategy": ".authentication_strategy",
    "Base64Data": ".base64data",
    "CheckerStatus": ".checker_status",
    "CloudAccountAsset": ".cloud_account_asset",
    "CloudAccountProperties": ".cloud_account_properties",
    "CloudCredentialFormat": ".cloud_credential_format",
    "CloudPlatform": ".cloud_platform",
    "Creatable": ".creatable",
    "CredentialCounts": ".credential_counts",
    "CredentialSharing": ".credential_sharing",
    "CredentialUid": ".credential_uid",
    "CriticalityUpdateCount": ".criticality_update_count",
    "DiscoveredAssetsPage": ".discovered_assets_page",
    "DiscoveredAssetsTotals": ".discovered_assets_totals",
    "DiscoveredByRelationship": ".discovered_by_relationship",
    "DiscoveredByRelationshipAssetScanner": ".discovered_by_relationship_asset_scanner",
    "ErrorCode": ".error_code",
    "ExternalRelationship": ".external_relationship",
    "ExternalRelationshipTargetService": ".external_relationship_target_service",
    "ExternalRelationshipType": ".external_relationship_type",
    "ExternalUid": ".external_uid",
    "FailedValidation": ".failed_validation",
    "GatewayAsset": ".gateway_asset",
    "GatewayId": ".gateway_id",
    "HostAsset": ".host_asset",
    "HostProperties": ".host_properties",
    "HostType": ".host_type",
    "HttPingSettings": ".htt_ping_settings",
    "HttPingSettingsHeaders": ".htt_ping_settings_headers",
    "IndexedFailedValidations": ".indexed_failed_validations",
    "IpRange": ".ip_range",
    "LifecycleUpdateCount": ".lifecycle_update_count",
    "ListingAsset": ".listing_asset",
    "ListingUid": ".listing_uid",
    "MobileApplicationAsset": ".mobile_application_asset",
    "MobileApplicationProperties": ".mobile_application_properties",
    "MobileOperatingSystem": ".mobile_operating_system",
    "MultiUserRoleCredentialUpdate": ".multi_user_role_credential_update",
    "NetworkAsset": ".network_asset",
    "NetworkProperties": ".network_properties",
    "NetworkRef": ".network_ref",
    "OauthScope": ".oauth_scope",
    "OperatingSystem": ".operating_system",
    "OperationUserUid": ".operation_user_uid",
    "OrganizationUid": ".organization_uid",
    "Pagination": ".pagination",
    "Port": ".port",
    "PortNumber": ".port_number",
    "PortObservedState": ".port_observed_state",
    "PortProtocol": ".port_protocol",
    "ProblemDetails": ".problem_details",
    "RelatedAsset": ".related_asset",
    "ScanState": ".scan_state",
    "Scope": ".scope",
    "ScopeRule": ".scope_rule",
    "ScopeRuleApplicability": ".scope_rule_applicability",
    "ScopeRuleInclusion": ".scope_rule_inclusion",
    "ScopeRuleSummary": ".scope_rule_summary",
    "ScriptRole": ".script_role",
    "ScriptUid": ".script_uid",
    "Scripts": ".scripts",
    "SeedUid": ".seed_uid",
    "SingleAsset": ".single_asset",
    "SingleAssetRelationship": ".single_asset_relationship",
    "SingleAssetRelationship_DiscoveredBy": ".single_asset_relationship",
    "SingleAsset_Cloudaccount": ".single_asset",
    "SingleAsset_Host": ".single_asset",
    "SingleAsset_Mobileapp": ".single_asset",
    "SingleAsset_Network": ".single_asset",
    "SingleAsset_Webapp": ".single_asset",
    "SingleOrMultiAsset": ".single_or_multi_asset",
    "SingleOrMultiUserRoleCredential": ".single_or_multi_user_role_credential",
    "Uid": ".uid",
    "Updatable": ".updatable",
    "UserRole": ".user_role",
    "UserRoleCredential": ".user_role_credential",
    "UserRoleCredentialSummary": ".user_role_credential_summary",
    "UserRoleCredentialUpdate": ".user_role_credential_update",
    "UserRoleCredentialUpdateMultiItem": ".user_role_credential_update_multi_item",
    "UserRoleScript": ".user_role_script",
    "UserRoleScriptUpdate": ".user_role_script_update",
    "UserRoleUid": ".user_role_uid",
    "UserUid": ".user_uid",
    "WebApp": ".web_app",
    "WebAppCredential": ".web_app_credential",
    "WebAppScopeRule": ".web_app_scope_rule",
    "WebAppScript": ".web_app_script",
    "WebAppScriptRole": ".web_app_script_role",
    "WebApplicationAsset": ".web_application_asset",
    "WebApplicationProperties": ".web_application_properties",
    "WebRule": ".web_rule",
    "Whois": ".whois",
    "WhoisResponse": ".whois_response",
    "WritableUid": ".writable_uid",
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
    "ApplicationAsset",
    "ApplicationBinary",
    "ArrayOfAssetCredentials",
    "ArrayOfAssetScripts",
    "ArrayOfAssetSummaries",
    "ArrayOfAssets",
    "ArrayOfIpRanges",
    "ArrayOfRelatedAssets",
    "ArrayOfScopeRules",
    "ArrayOfUserRoleCredentials",
    "ArrayOfUserRoles",
    "ArrayOfWebApps",
    "Asset",
    "AssetChangeStatus",
    "AssetCredential",
    "AssetCriticality",
    "AssetGateway",
    "AssetLifecycleState",
    "AssetListing",
    "AssetOrigin",
    "AssetRelationship",
    "AssetRelationshipType",
    "AssetRelationshipUid",
    "AssetRelationshipUpdate",
    "AssetScript",
    "AssetStat",
    "AssetSummary",
    "AssetType",
    "AssetTypeTotal",
    "AssetUid",
    "AuthenticationStrategies",
    "AuthenticationStrategy",
    "Base64Data",
    "CheckerStatus",
    "CloudAccountAsset",
    "CloudAccountProperties",
    "CloudCredentialFormat",
    "CloudPlatform",
    "Creatable",
    "CredentialCounts",
    "CredentialSharing",
    "CredentialUid",
    "CriticalityUpdateCount",
    "DiscoveredAssetsPage",
    "DiscoveredAssetsTotals",
    "DiscoveredByRelationship",
    "DiscoveredByRelationshipAssetScanner",
    "ErrorCode",
    "ExternalRelationship",
    "ExternalRelationshipTargetService",
    "ExternalRelationshipType",
    "ExternalUid",
    "FailedValidation",
    "GatewayAsset",
    "GatewayId",
    "HostAsset",
    "HostProperties",
    "HostType",
    "HttPingSettings",
    "HttPingSettingsHeaders",
    "IndexedFailedValidations",
    "IpRange",
    "LifecycleUpdateCount",
    "ListingAsset",
    "ListingUid",
    "MobileApplicationAsset",
    "MobileApplicationProperties",
    "MobileOperatingSystem",
    "MultiUserRoleCredentialUpdate",
    "NetworkAsset",
    "NetworkProperties",
    "NetworkRef",
    "OauthScope",
    "OperatingSystem",
    "OperationUserUid",
    "OrganizationUid",
    "Pagination",
    "Port",
    "PortNumber",
    "PortObservedState",
    "PortProtocol",
    "ProblemDetails",
    "RelatedAsset",
    "ScanState",
    "Scope",
    "ScopeRule",
    "ScopeRuleApplicability",
    "ScopeRuleInclusion",
    "ScopeRuleSummary",
    "ScriptRole",
    "ScriptUid",
    "Scripts",
    "SeedUid",
    "SingleAsset",
    "SingleAssetRelationship",
    "SingleAssetRelationship_DiscoveredBy",
    "SingleAsset_Cloudaccount",
    "SingleAsset_Host",
    "SingleAsset_Mobileapp",
    "SingleAsset_Network",
    "SingleAsset_Webapp",
    "SingleOrMultiAsset",
    "SingleOrMultiUserRoleCredential",
    "Uid",
    "Updatable",
    "UserRole",
    "UserRoleCredential",
    "UserRoleCredentialSummary",
    "UserRoleCredentialUpdate",
    "UserRoleCredentialUpdateMultiItem",
    "UserRoleScript",
    "UserRoleScriptUpdate",
    "UserRoleUid",
    "UserUid",
    "WebApp",
    "WebAppCredential",
    "WebAppScopeRule",
    "WebAppScript",
    "WebAppScriptRole",
    "WebApplicationAsset",
    "WebApplicationProperties",
    "WebRule",
    "Whois",
    "WhoisResponse",
    "WritableUid",
]
