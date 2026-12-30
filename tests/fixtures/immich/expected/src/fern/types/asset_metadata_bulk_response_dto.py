

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssetMetadataBulkResponseDto(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId", description="Asset ID")
    ]
    """
    Asset ID
    """

    key: str = pydantic.Field()
    """
    Metadata key
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Last update date")
    ]
    """
    Last update date
    """

    value: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Metadata value (object)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
