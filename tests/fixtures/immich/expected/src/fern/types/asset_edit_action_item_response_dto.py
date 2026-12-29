

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .asset_edit_action import AssetEditAction
from .asset_edit_action_item_response_dto_parameters import AssetEditActionItemResponseDtoParameters


class AssetEditActionItemResponseDto(UniversalBaseModel):
    action: AssetEditAction
    id: str = pydantic.Field()
    """
    Asset edit ID
    """

    parameters: AssetEditActionItemResponseDtoParameters = pydantic.Field()
    """
    List of edit actions to apply (crop, rotate, or mirror)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
