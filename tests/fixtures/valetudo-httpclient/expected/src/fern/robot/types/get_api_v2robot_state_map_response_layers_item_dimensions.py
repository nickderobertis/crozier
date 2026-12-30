

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2robot_state_map_response_layers_item_dimensions_x import (
    GetApiV2RobotStateMapResponseLayersItemDimensionsX,
)
from .get_api_v2robot_state_map_response_layers_item_dimensions_y import (
    GetApiV2RobotStateMapResponseLayersItemDimensionsY,
)


class GetApiV2RobotStateMapResponseLayersItemDimensions(UniversalBaseModel):
    x: typing.Optional[GetApiV2RobotStateMapResponseLayersItemDimensionsX] = None
    y: typing.Optional[GetApiV2RobotStateMapResponseLayersItemDimensionsY] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
