

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset_relationship_uid import AssetRelationshipUid
from .asset_uid import AssetUid
from .external_relationship_target_service import ExternalRelationshipTargetService
from .external_relationship_type import ExternalRelationshipType
from .external_uid import ExternalUid
from .updatable import Updatable


class ExternalRelationship(Updatable):
    """
    A relationship between two assets. Source asset points to an asset in AssetService `assets` table while Target asset points to some external asset stored outside of AssetService. The target is fully identified by two fields: `targetUid` and `targetService`. Generally the relationship may be read as `source`-asset `type` `target`-asset. There cannot be multiple relationships between a pair of assets with the same `type`. Relationships have a `startsAt` date-time and an optional `endsAt` time; a relationship is considered `active` at a point-in-time if the `startsAt` date is prior-to/equal-to the time point, and the `endsAt` time is unset or is after/equal-to the time point. Furthermore, for any given `type` linking a pair of assets, there can only be one active relationship at any given time point. A new relationship cannot be created with a `startsAt` time after an existing relationship's `startsAt` when that relationship has an unset `endsAt` date-time, or the relationship has an `endsAt` after/equal-to the `startsAt` of the new relationship (such that these relationships active ranges would overlap).
    """

    uid: typing.Optional[AssetRelationshipUid] = None
    type: ExternalRelationshipType = pydantic.Field()
    """
    Type of relationship between assets. The direction of reading is `sourceAsset` -- `type` -- `targetAsset`.
    """

    source_asset_uid: typing_extensions.Annotated[
        AssetUid, FieldMetadata(alias="sourceAssetUid"), pydantic.Field(alias="sourceAssetUid")
    ]
    target_uid: typing_extensions.Annotated[
        ExternalUid, FieldMetadata(alias="targetUid"), pydantic.Field(alias="targetUid")
    ]
    target_service: typing_extensions.Annotated[
        ExternalRelationshipTargetService,
        FieldMetadata(alias="targetService"),
        pydantic.Field(
            alias="targetService", description='The type of the external service, holding the "target" entity.'
        ),
    ]
    """
    The type of the external service, holding the "target" entity.
    """

    starts_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="startsAt"),
        pydantic.Field(
            alias="startsAt",
            description="The date-time at which the relationship between the source and target assets was observed to begin.",
        ),
    ]
    """
    The date-time at which the relationship between the source and target assets was observed to begin.
    """

    ends_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="endsAt"),
        pydantic.Field(
            alias="endsAt",
            description="The date-time at which the relationship between the source and target assets was observed to end.",
        ),
    ] = None
    """
    The date-time at which the relationship between the source and target assets was observed to end.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
