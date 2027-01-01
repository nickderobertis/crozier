

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset_change_status import AssetChangeStatus
from .asset_criticality import AssetCriticality
from .asset_gateway import AssetGateway
from .asset_lifecycle_state import AssetLifecycleState
from .asset_listing import AssetListing
from .asset_origin import AssetOrigin
from .checker_status import CheckerStatus
from .error_code import ErrorCode
from .external_relationship import ExternalRelationship
from .organization_uid import OrganizationUid
from .scope_rule_summary import ScopeRuleSummary
from .single_asset_relationship import SingleAssetRelationship
from .uid import Uid
from .updatable import Updatable


class Asset(Updatable):
    uid: typing.Optional[Uid] = None
    organization_uid: typing_extensions.Annotated[
        OrganizationUid, FieldMetadata(alias="organizationUid"), pydantic.Field(alias="organizationUid")
    ]
    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Derived human-readable text representation of the asset, based on assetType and other properties.
    """

    in_production: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inProduction"),
        pydantic.Field(
            alias="inProduction", description="Indicates whether the asset resides in a production environment."
        ),
    ] = None
    """
    Indicates whether the asset resides in a production environment.
    """

    active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Active assets may participate in listings. When inactive, the asset is essentially soft-deleted and may not be scanned or subject to new research by SRT.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional label for the asset. If present, label is part of the derived property of asset location, which enables creation of multiple assets with different labels under a single organization.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional description for the asset.
    """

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
        typing.Optional[bool],
        FieldMetadata(alias="anyListingActive"),
        pydantic.Field(
            alias="anyListingActive",
            description="This field is used for scheduling Fingerprinting scans. A calculated field based on if the asset has any listings in which it is active. This field is read only and relates only to assets created after Apr 1 2023.",
        ),
    ] = None
    """
    This field is used for scheduling Fingerprinting scans. A calculated field based on if the asset has any listings in which it is active. This field is read only and relates only to assets created after Apr 1 2023.
    """

    any_listing_active_within2years: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="anyListingActiveWithin2Years"),
        pydantic.Field(
            alias="anyListingActiveWithin2Years",
            description="This field is used for scheduling Fingerprinting scans. A calculated field based on if the asset has any active listings or listings deactivated less than 2 years ago. This field is read only and relates only to assets created prior to Apr 1 2023.",
        ),
    ] = None
    """
    This field is used for scheduling Fingerprinting scans. A calculated field based on if the asset has any active listings or listings deactivated less than 2 years ago. This field is read only and relates only to assets created prior to Apr 1 2023.
    """

    has_credentials: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCredentials"),
        pydantic.Field(
            alias="hasCredentials",
            description="Indicates whether any credentials are associated with this asset. Only webapp and mobileapp assets can have credentials; all other asset types will always be false.",
        ),
    ] = None
    """
    Indicates whether any credentials are associated with this asset. Only webapp and mobileapp assets can have credentials; all other asset types will always be false.
    """

    scan_state_updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="scanStateUpdatedAt"),
        pydantic.Field(alias="scanStateUpdatedAt", description="The date time the scan state was updated."),
    ] = None
    """
    The date time the scan state was updated.
    """

    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCheckedAt"),
        pydantic.Field(alias="lastCheckedAt", description="The last date time the asset was checked."),
    ] = None
    """
    The last date time the asset was checked.
    """

    last_reachable_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastReachableAt"),
        pydantic.Field(
            alias="lastReachableAt",
            description="The last date time the asset was successfully checked for reachability.",
        ),
    ] = None
    """
    The last date time the asset was successfully checked for reachability.
    """

    last_successful_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulScan"),
        pydantic.Field(alias="lastSuccessfulScan", description="The last date time the asset scan was successful."),
    ] = None
    """
    The last date time the asset scan was successful.
    """

    last_failed_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastFailedScan"),
        pydantic.Field(alias="lastFailedScan", description="The last date time the asset scan was failed."),
    ] = None
    """
    The last date time the asset scan was failed.
    """

    first_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="firstSeen"),
        pydantic.Field(
            alias="firstSeen",
            description="For assets with an origin of discovered. The date time when the asset was first discovered.",
        ),
    ] = None
    """
    For assets with an origin of discovered. The date time when the asset was first discovered.
    """

    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSeen"),
        pydantic.Field(
            alias="lastSeen",
            description="For assets with an origin of discovered. The date time when the asset was last discovered or fingerprinted.",
        ),
    ] = None
    """
    For assets with an origin of discovered. The date time when the asset was last discovered or fingerprinted.
    """

    status: typing.Optional[CheckerStatus] = None
    error_code: typing_extensions.Annotated[
        typing.Optional[ErrorCode], FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ] = None
    listings: typing.Optional[typing.List[AssetListing]] = pydantic.Field(default=None)
    """
    Array of listings the asset belongs to.
    """

    scope_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[ScopeRuleSummary]],
        FieldMetadata(alias="scopeRules"),
        pydantic.Field(
            alias="scopeRules", description="Rules that modify the scope of security research for this asset."
        ),
    ] = None
    """
    Rules that modify the scope of security research for this asset.
    """

    relationships: typing.Optional[typing.List[SingleAssetRelationship]] = pydantic.Field(default=None)
    """
    Relationships which this asset participates in, either as a source or as a target.
    """

    source_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[SingleAssetRelationship]],
        FieldMetadata(alias="sourceRelationships"),
        pydantic.Field(
            alias="sourceRelationships",
            description="Relationships which have this asset as a source (SourceAssetID and SourceAssetUID will be set automatically). This property is only available in the postAssetBulk request body and is not returned as part of any responses.",
        ),
    ] = None
    """
    Relationships which have this asset as a source (SourceAssetID and SourceAssetUID will be set automatically). This property is only available in the postAssetBulk request body and is not returned as part of any responses.
    """

    external_relationships: typing_extensions.Annotated[
        typing.Optional[typing.List[ExternalRelationship]],
        FieldMetadata(alias="externalRelationships"),
        pydantic.Field(
            alias="externalRelationships",
            description="External relationships which this asset participates in as a source. When used in postAssetBulk request, AssetID and AssetUID will be set automatically.",
        ),
    ] = None
    """
    External relationships which this asset participates in as a source. When used in postAssetBulk request, AssetID and AssetUID will be set automatically.
    """

    gateways: typing.Optional[typing.List[AssetGateway]] = pydantic.Field(default=None)
    """
    Array of Launchpoint-managed VPN gateways per listing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
