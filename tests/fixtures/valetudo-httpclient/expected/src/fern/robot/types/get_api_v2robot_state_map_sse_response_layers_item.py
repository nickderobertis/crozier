

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_state_map_sse_response_layers_item_dimensions import (
    GetApiV2RobotStateMapSseResponseLayersItemDimensions,
)
from .get_api_v2robot_state_map_sse_response_layers_item_type import GetApiV2RobotStateMapSseResponseLayersItemType


class GetApiV2RobotStateMapSseResponseLayersItem(UniversalBaseModel):
    """
    A map layer is an array of pixels in a 2d space
    """

    class_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="__class"), pydantic.Field(alias="__class")
    ] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None
    type: typing.Optional[GetApiV2RobotStateMapSseResponseLayersItemType] = None
    pixels: typing.Optional[typing.List[float]] = None
    dimensions: typing.Optional[GetApiV2RobotStateMapSseResponseLayersItemDimensions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
