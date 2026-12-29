

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_response_dto import AssetResponseDto


class DuplicateResponseDto(UniversalBaseModel):
    assets: typing.List[AssetResponseDto] = pydantic.Field()
    """
    Duplicate assets
    """

    duplicate_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="duplicateId"), pydantic.Field(alias="duplicateId", description="Duplicate group ID")
    ]
    """
    Duplicate group ID
    """

    suggested_keep_asset_ids: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="suggestedKeepAssetIds"),
        pydantic.Field(
            alias="suggestedKeepAssetIds", description="Suggested asset IDs to keep based on file size and EXIF data"
        ),
    ]
    """
    Suggested asset IDs to keep based on file size and EXIF data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
