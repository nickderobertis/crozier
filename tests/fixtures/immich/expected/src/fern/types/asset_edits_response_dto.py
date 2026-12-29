

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_edit_action_item_response_dto import AssetEditActionItemResponseDto


class AssetEditsResponseDto(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="assetId"),
        pydantic.Field(alias="assetId", description="Asset ID these edits belong to"),
    ]
    """
    Asset ID these edits belong to
    """

    edits: typing.List[AssetEditActionItemResponseDto] = pydantic.Field()
    """
    List of edit actions applied to the asset
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
