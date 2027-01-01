

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssetRelationshipUpdate(UniversalBaseModel):
    """
    Updatable properties for all types of asset relationship.
    """

    starts_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="startsAt"),
        pydantic.Field(
            alias="startsAt",
            description="The date-time at which the relationship between the source and target asset is observed to first begin.",
        ),
    ] = None
    """
    The date-time at which the relationship between the source and target asset is observed to first begin.
    """

    ends_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="endsAt"),
        pydantic.Field(
            alias="endsAt",
            description="The date-time at which the relationship between the source and target asset was last observed.",
        ),
    ] = None
    """
    The date-time at which the relationship between the source and target asset was last observed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
