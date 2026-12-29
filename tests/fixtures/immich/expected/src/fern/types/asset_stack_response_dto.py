

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssetStackResponseDto(UniversalBaseModel):
    asset_count: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="assetCount"),
        pydantic.Field(alias="assetCount", description="Number of assets in stack"),
    ]
    """
    Number of assets in stack
    """

    id: str = pydantic.Field()
    """
    Stack ID
    """

    primary_asset_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="primaryAssetId"),
        pydantic.Field(alias="primaryAssetId", description="Primary asset ID"),
    ]
    """
    Primary asset ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
