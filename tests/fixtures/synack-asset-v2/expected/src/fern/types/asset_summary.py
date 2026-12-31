

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .array_of_related_assets import ArrayOfRelatedAssets
from .asset_change_status import AssetChangeStatus
from .asset_listing import AssetListing
from .asset_origin import AssetOrigin
from .asset_type import AssetType
from .checker_status import CheckerStatus
from .error_code import ErrorCode
from .organization_uid import OrganizationUid
from .uid import Uid
from .updatable import Updatable


class AssetSummary(Updatable):
    uid: typing.Optional[Uid] = None
    organization_uid: typing_extensions.Annotated[
        typing.Optional[OrganizationUid],
        FieldMetadata(alias="organizationUid"),
        pydantic.Field(alias="organizationUid"),
    ] = None
    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Derived human-readable text representation of the asset, based on assetType and other properties.
    """

    asset_type: typing_extensions.Annotated[
        typing.Optional[AssetType],
        FieldMetadata(alias="assetType"),
        pydantic.Field(alias="assetType", description="Derived from the properties associated with the asset."),
    ] = None
    """
    Derived from the properties associated with the asset.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional label for the asset. If present, label is part of the derived property of asset location, which enables creation of multiple assets with different labels under a single organization.
    """

    origin: typing.Optional[AssetOrigin] = None
    change_status: typing_extensions.Annotated[
        typing.Optional[AssetChangeStatus], FieldMetadata(alias="changeStatus"), pydantic.Field(alias="changeStatus")
    ] = None
    provider_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerName"),
        pydantic.Field(
            alias="providerName", description="Name of the cloud or hosting provider according to fingerprinting."
        ),
    ] = None
    """
    Name of the cloud or hosting provider according to fingerprinting.
    """

    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCheckedAt"),
        pydantic.Field(alias="lastCheckedAt", description="The last date time the credential was checked."),
    ] = None
    """
    The last date time the credential was checked.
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

    related_assets: typing_extensions.Annotated[
        typing.Optional[typing.List[ArrayOfRelatedAssets]],
        FieldMetadata(alias="relatedAssets"),
        pydantic.Field(
            alias="relatedAssets",
            description="Relationships which this asset participates in, either as a source or as a target.",
        ),
    ] = None
    """
    Relationships which this asset participates in, either as a source or as a target.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
