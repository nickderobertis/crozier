

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset_relationship_uid import AssetRelationshipUid
from .asset_uid import AssetUid
from .updatable import Updatable


class AssetRelationship(Updatable):
    """
    A relationship between two assets. Generally the relationship may be read as _source_-asset _relationship_-type _target_-asset. There cannot be multiple relationships between a pair of assets with the same relationship-type. Relationships have a starts-at date-time and an optional ends-at date-time; a relationship is considered _active_ at a point-in-time if the starts-at date is prior-to/equal-to the time-point, and the ends-at date-time is unset or is after/equal-to the time-point. Furthermore, for any given relationship-type linking a pair of assets, there can only be one active relationship at any give time point. A new relationship cannot be created with a start-at date-time after an existing relationship's starts-at when that relationship has an unset ends-at date-time, or the relationship has an ends-at after/equal-to the starts-at of the new relationship (such that these relationships active ranges would overlap).
    """

    uid: typing.Optional[AssetRelationshipUid] = None
    source_asset_uid: typing_extensions.Annotated[
        AssetUid, FieldMetadata(alias="sourceAssetUid"), pydantic.Field(alias="sourceAssetUid")
    ]
    target_asset_uid: typing_extensions.Annotated[
        AssetUid, FieldMetadata(alias="targetAssetUid"), pydantic.Field(alias="targetAssetUid")
    ]
    starts_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="startsAt"),
        pydantic.Field(
            alias="startsAt",
            description="The date-time at which the relationship between the source and target asset is observed to first begin.",
        ),
    ]
    """
    The date-time at which the relationship between the source and target asset is observed to first begin.
    """

    ends_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="endsAt"),
        pydantic.Field(
            alias="endsAt",
            description="The date-time at which the relationship between the source and target asset was observed to end.",
        ),
    ] = None
    """
    The date-time at which the relationship between the source and target asset was observed to end.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
