

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_change_status import AssetChangeStatus
from .asset_criticality import AssetCriticality
from .asset_gateway import AssetGateway
from .asset_lifecycle_state import AssetLifecycleState
from .asset_listing import AssetListing
from .asset_origin import AssetOrigin
from .checker_status import CheckerStatus
from .cloud_account_properties import CloudAccountProperties
from .error_code import ErrorCode
from .external_relationship import ExternalRelationship
from .host_properties import HostProperties
from .mobile_application_properties import MobileApplicationProperties
from .network_properties import NetworkProperties
from .operation_user_uid import OperationUserUid
from .organization_uid import OrganizationUid
from .scope_rule_summary import ScopeRuleSummary
from .single_asset_relationship import SingleAssetRelationship
from .uid import Uid
from .web_application_properties import WebApplicationProperties


class SingleAsset_Cloudaccount(UniversalBaseModel):
    asset_type: typing_extensions.Annotated[
        typing.Literal["cloudaccount"], FieldMetadata(alias="assetType"), pydantic.Field(alias="assetType")
    ] = "cloudaccount"
    cloud_account: typing_extensions.Annotated[
        typing.Optional[CloudAccountProperties],
        FieldMetadata(alias="cloudAccount"),
        pydantic.Field(alias="cloudAccount"),
    ] = None
    uid: typing.Optional[Uid] = None
    organization_uid: typing_extensions.Annotated[
        OrganizationUid, FieldMetadata(alias="organizationUid"), pydantic.Field(alias="organizationUid")
    ]
    location: typing.Optional[str] = None
    in_production: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inProduction"), pydantic.Field(alias="inProduction")
    ] = None
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    description: typing.Optional[str] = None
    origin: AssetOrigin
    lifecycle_state: typing_extensions.Annotated[
        typing.Optional[AssetLifecycleState],
        FieldMetadata(alias="lifecycleState"),
        pydantic.Field(alias="lifecycleState"),
    ] = None
    criticality: typing.Optional[AssetCriticality] = None
    change_status: typing_extensions.Annotated[
        typing.Optional[AssetChangeStatus], FieldMetadata(alias="changeStatus"), pydantic.Field(alias="changeStatus")
    ] = None
    any_listing_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="anyListingActive"), pydantic.Field(alias="anyListingActive")
    ] = None
    any_listing_active_within2years: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="anyListingActiveWithin2Years"),
        pydantic.Field(alias="anyListingActiveWithin2Years"),
    ] = None
    has_credentials: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasCredentials"), pydantic.Field(alias="hasCredentials")
    ] = None
    scan_state_updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="scanStateUpdatedAt"),
        pydantic.Field(alias="scanStateUpdatedAt"),
    ] = None
    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastCheckedAt"), pydantic.Field(alias="lastCheckedAt")
    ] = None
    last_reachable_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastReachableAt"), pydantic.Field(alias="lastReachableAt")
    ] = None
    last_successful_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulScan"),
        pydantic.Field(alias="lastSuccessfulScan"),
    ] = None
    last_failed_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastFailedScan"), pydantic.Field(alias="lastFailedScan")
    ] = None
    first_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="firstSeen"), pydantic.Field(alias="firstSeen")
    ] = None
    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastSeen"), pydantic.Field(alias="lastSeen")
    ] = None
    status: typing.Optional[CheckerStatus] = None
    error_code: typing_extensions.Annotated[
        typing.Optional[ErrorCode], FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ] = None
    listings: typing.Optional[typing.List[AssetListing]] = None
    scope_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[ScopeRuleSummary]],
        FieldMetadata(alias="scopeRules"),
        pydantic.Field(alias="scopeRules"),
    ] = None
    relationships: typing.Optional[typing.List[SingleAssetRelationship]] = None
    source_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[SingleAssetRelationship]],
        FieldMetadata(alias="sourceRelationships"),
        pydantic.Field(alias="sourceRelationships"),
    ] = None
    external_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[ExternalRelationship]],
        FieldMetadata(alias="externalRelationships"),
        pydantic.Field(alias="externalRelationships"),
    ] = None
    gateways: typing.Optional[typing.List[AssetGateway]] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SingleAsset_Host(UniversalBaseModel):
    asset_type: typing_extensions.Annotated[
        typing.Literal["host"], FieldMetadata(alias="assetType"), pydantic.Field(alias="assetType")
    ] = "host"
    host: typing.Optional[HostProperties] = None
    uid: typing.Optional[Uid] = None
    organization_uid: typing_extensions.Annotated[
        OrganizationUid, FieldMetadata(alias="organizationUid"), pydantic.Field(alias="organizationUid")
    ]
    location: typing.Optional[str] = None
    in_production: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inProduction"), pydantic.Field(alias="inProduction")
    ] = None
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    description: typing.Optional[str] = None
    origin: AssetOrigin
    lifecycle_state: typing_extensions.Annotated[
        typing.Optional[AssetLifecycleState],
        FieldMetadata(alias="lifecycleState"),
        pydantic.Field(alias="lifecycleState"),
    ] = None
    criticality: typing.Optional[AssetCriticality] = None
    change_status: typing_extensions.Annotated[
        typing.Optional[AssetChangeStatus], FieldMetadata(alias="changeStatus"), pydantic.Field(alias="changeStatus")
    ] = None
    any_listing_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="anyListingActive"), pydantic.Field(alias="anyListingActive")
    ] = None
    any_listing_active_within2years: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="anyListingActiveWithin2Years"),
        pydantic.Field(alias="anyListingActiveWithin2Years"),
    ] = None
    has_credentials: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasCredentials"), pydantic.Field(alias="hasCredentials")
    ] = None
    scan_state_updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="scanStateUpdatedAt"),
        pydantic.Field(alias="scanStateUpdatedAt"),
    ] = None
    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastCheckedAt"), pydantic.Field(alias="lastCheckedAt")
    ] = None
    last_reachable_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastReachableAt"), pydantic.Field(alias="lastReachableAt")
    ] = None
    last_successful_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulScan"),
        pydantic.Field(alias="lastSuccessfulScan"),
    ] = None
    last_failed_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastFailedScan"), pydantic.Field(alias="lastFailedScan")
    ] = None
    first_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="firstSeen"), pydantic.Field(alias="firstSeen")
    ] = None
    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastSeen"), pydantic.Field(alias="lastSeen")
    ] = None
    status: typing.Optional[CheckerStatus] = None
    error_code: typing_extensions.Annotated[
        typing.Optional[ErrorCode], FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ] = None
    listings: typing.Optional[typing.List[AssetListing]] = None
    scope_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[ScopeRuleSummary]],
        FieldMetadata(alias="scopeRules"),
        pydantic.Field(alias="scopeRules"),
    ] = None
    relationships: typing.Optional[typing.List[SingleAssetRelationship]] = None
    source_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[SingleAssetRelationship]],
        FieldMetadata(alias="sourceRelationships"),
        pydantic.Field(alias="sourceRelationships"),
    ] = None
    external_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[ExternalRelationship]],
        FieldMetadata(alias="externalRelationships"),
        pydantic.Field(alias="externalRelationships"),
    ] = None
    gateways: typing.Optional[typing.List[AssetGateway]] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SingleAsset_Mobileapp(UniversalBaseModel):
    asset_type: typing_extensions.Annotated[
        typing.Literal["mobileapp"], FieldMetadata(alias="assetType"), pydantic.Field(alias="assetType")
    ] = "mobileapp"
    mobile_application: typing_extensions.Annotated[
        typing.Optional[MobileApplicationProperties],
        FieldMetadata(alias="mobileApplication"),
        pydantic.Field(alias="mobileApplication"),
    ] = None
    uid: typing.Optional[Uid] = None
    organization_uid: typing_extensions.Annotated[
        OrganizationUid, FieldMetadata(alias="organizationUid"), pydantic.Field(alias="organizationUid")
    ]
    location: typing.Optional[str] = None
    in_production: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inProduction"), pydantic.Field(alias="inProduction")
    ] = None
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    description: typing.Optional[str] = None
    origin: AssetOrigin
    lifecycle_state: typing_extensions.Annotated[
        typing.Optional[AssetLifecycleState],
        FieldMetadata(alias="lifecycleState"),
        pydantic.Field(alias="lifecycleState"),
    ] = None
    criticality: typing.Optional[AssetCriticality] = None
    change_status: typing_extensions.Annotated[
        typing.Optional[AssetChangeStatus], FieldMetadata(alias="changeStatus"), pydantic.Field(alias="changeStatus")
    ] = None
    any_listing_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="anyListingActive"), pydantic.Field(alias="anyListingActive")
    ] = None
    any_listing_active_within2years: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="anyListingActiveWithin2Years"),
        pydantic.Field(alias="anyListingActiveWithin2Years"),
    ] = None
    has_credentials: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasCredentials"), pydantic.Field(alias="hasCredentials")
    ] = None
    scan_state_updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="scanStateUpdatedAt"),
        pydantic.Field(alias="scanStateUpdatedAt"),
    ] = None
    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastCheckedAt"), pydantic.Field(alias="lastCheckedAt")
    ] = None
    last_reachable_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastReachableAt"), pydantic.Field(alias="lastReachableAt")
    ] = None
    last_successful_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulScan"),
        pydantic.Field(alias="lastSuccessfulScan"),
    ] = None
    last_failed_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastFailedScan"), pydantic.Field(alias="lastFailedScan")
    ] = None
    first_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="firstSeen"), pydantic.Field(alias="firstSeen")
    ] = None
    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastSeen"), pydantic.Field(alias="lastSeen")
    ] = None
    status: typing.Optional[CheckerStatus] = None
    error_code: typing_extensions.Annotated[
        typing.Optional[ErrorCode], FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ] = None
    listings: typing.Optional[typing.List[AssetListing]] = None
    scope_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[ScopeRuleSummary]],
        FieldMetadata(alias="scopeRules"),
        pydantic.Field(alias="scopeRules"),
    ] = None
    relationships: typing.Optional[typing.List[SingleAssetRelationship]] = None
    source_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[SingleAssetRelationship]],
        FieldMetadata(alias="sourceRelationships"),
        pydantic.Field(alias="sourceRelationships"),
    ] = None
    external_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[ExternalRelationship]],
        FieldMetadata(alias="externalRelationships"),
        pydantic.Field(alias="externalRelationships"),
    ] = None
    gateways: typing.Optional[typing.List[AssetGateway]] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SingleAsset_Network(UniversalBaseModel):
    asset_type: typing_extensions.Annotated[
        typing.Literal["network"], FieldMetadata(alias="assetType"), pydantic.Field(alias="assetType")
    ] = "network"
    network: typing.Optional[NetworkProperties] = None
    uid: typing.Optional[Uid] = None
    organization_uid: typing_extensions.Annotated[
        OrganizationUid, FieldMetadata(alias="organizationUid"), pydantic.Field(alias="organizationUid")
    ]
    location: typing.Optional[str] = None
    in_production: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inProduction"), pydantic.Field(alias="inProduction")
    ] = None
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    description: typing.Optional[str] = None
    origin: AssetOrigin
    lifecycle_state: typing_extensions.Annotated[
        typing.Optional[AssetLifecycleState],
        FieldMetadata(alias="lifecycleState"),
        pydantic.Field(alias="lifecycleState"),
    ] = None
    criticality: typing.Optional[AssetCriticality] = None
    change_status: typing_extensions.Annotated[
        typing.Optional[AssetChangeStatus], FieldMetadata(alias="changeStatus"), pydantic.Field(alias="changeStatus")
    ] = None
    any_listing_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="anyListingActive"), pydantic.Field(alias="anyListingActive")
    ] = None
    any_listing_active_within2years: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="anyListingActiveWithin2Years"),
        pydantic.Field(alias="anyListingActiveWithin2Years"),
    ] = None
    has_credentials: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasCredentials"), pydantic.Field(alias="hasCredentials")
    ] = None
    scan_state_updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="scanStateUpdatedAt"),
        pydantic.Field(alias="scanStateUpdatedAt"),
    ] = None
    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastCheckedAt"), pydantic.Field(alias="lastCheckedAt")
    ] = None
    last_reachable_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastReachableAt"), pydantic.Field(alias="lastReachableAt")
    ] = None
    last_successful_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulScan"),
        pydantic.Field(alias="lastSuccessfulScan"),
    ] = None
    last_failed_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastFailedScan"), pydantic.Field(alias="lastFailedScan")
    ] = None
    first_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="firstSeen"), pydantic.Field(alias="firstSeen")
    ] = None
    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastSeen"), pydantic.Field(alias="lastSeen")
    ] = None
    status: typing.Optional[CheckerStatus] = None
    error_code: typing_extensions.Annotated[
        typing.Optional[ErrorCode], FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ] = None
    listings: typing.Optional[typing.List[AssetListing]] = None
    scope_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[ScopeRuleSummary]],
        FieldMetadata(alias="scopeRules"),
        pydantic.Field(alias="scopeRules"),
    ] = None
    relationships: typing.Optional[typing.List[SingleAssetRelationship]] = None
    source_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[SingleAssetRelationship]],
        FieldMetadata(alias="sourceRelationships"),
        pydantic.Field(alias="sourceRelationships"),
    ] = None
    external_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[ExternalRelationship]],
        FieldMetadata(alias="externalRelationships"),
        pydantic.Field(alias="externalRelationships"),
    ] = None
    gateways: typing.Optional[typing.List[AssetGateway]] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SingleAsset_Webapp(UniversalBaseModel):
    asset_type: typing_extensions.Annotated[
        typing.Literal["webapp"], FieldMetadata(alias="assetType"), pydantic.Field(alias="assetType")
    ] = "webapp"
    web_application: typing_extensions.Annotated[
        typing.Optional[WebApplicationProperties],
        FieldMetadata(alias="webApplication"),
        pydantic.Field(alias="webApplication"),
    ] = None
    uid: typing.Optional[Uid] = None
    organization_uid: typing_extensions.Annotated[
        OrganizationUid, FieldMetadata(alias="organizationUid"), pydantic.Field(alias="organizationUid")
    ]
    location: typing.Optional[str] = None
    in_production: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inProduction"), pydantic.Field(alias="inProduction")
    ] = None
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    description: typing.Optional[str] = None
    origin: AssetOrigin
    lifecycle_state: typing_extensions.Annotated[
        typing.Optional[AssetLifecycleState],
        FieldMetadata(alias="lifecycleState"),
        pydantic.Field(alias="lifecycleState"),
    ] = None
    criticality: typing.Optional[AssetCriticality] = None
    change_status: typing_extensions.Annotated[
        typing.Optional[AssetChangeStatus], FieldMetadata(alias="changeStatus"), pydantic.Field(alias="changeStatus")
    ] = None
    any_listing_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="anyListingActive"), pydantic.Field(alias="anyListingActive")
    ] = None
    any_listing_active_within2years: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="anyListingActiveWithin2Years"),
        pydantic.Field(alias="anyListingActiveWithin2Years"),
    ] = None
    has_credentials: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasCredentials"), pydantic.Field(alias="hasCredentials")
    ] = None
    scan_state_updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="scanStateUpdatedAt"),
        pydantic.Field(alias="scanStateUpdatedAt"),
    ] = None
    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastCheckedAt"), pydantic.Field(alias="lastCheckedAt")
    ] = None
    last_reachable_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastReachableAt"), pydantic.Field(alias="lastReachableAt")
    ] = None
    last_successful_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulScan"),
        pydantic.Field(alias="lastSuccessfulScan"),
    ] = None
    last_failed_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastFailedScan"), pydantic.Field(alias="lastFailedScan")
    ] = None
    first_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="firstSeen"), pydantic.Field(alias="firstSeen")
    ] = None
    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastSeen"), pydantic.Field(alias="lastSeen")
    ] = None
    status: typing.Optional[CheckerStatus] = None
    error_code: typing_extensions.Annotated[
        typing.Optional[ErrorCode], FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ] = None
    listings: typing.Optional[typing.List[AssetListing]] = None
    scope_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[ScopeRuleSummary]],
        FieldMetadata(alias="scopeRules"),
        pydantic.Field(alias="scopeRules"),
    ] = None
    relationships: typing.Optional[typing.List[SingleAssetRelationship]] = None
    source_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[SingleAssetRelationship]],
        FieldMetadata(alias="sourceRelationships"),
        pydantic.Field(alias="sourceRelationships"),
    ] = None
    external_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[ExternalRelationship]],
        FieldMetadata(alias="externalRelationships"),
        pydantic.Field(alias="externalRelationships"),
    ] = None
    gateways: typing.Optional[typing.List[AssetGateway]] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SingleAsset = typing_extensions.Annotated[
    typing.Union[
        SingleAsset_Cloudaccount, SingleAsset_Host, SingleAsset_Mobileapp, SingleAsset_Network, SingleAsset_Webapp
    ],
    pydantic.Field(discriminator="asset_type"),
]
