

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_state_map_sse_response_entities_item import GetApiV2RobotStateMapSseResponseEntitiesItem
from .get_api_v2robot_state_map_sse_response_layers_item import GetApiV2RobotStateMapSseResponseLayersItem
from .get_api_v2robot_state_map_sse_response_meta_data import GetApiV2RobotStateMapSseResponseMetaData
from .get_api_v2robot_state_map_sse_response_size import GetApiV2RobotStateMapSseResponseSize


class GetApiV2RobotStateMapSseResponse(UniversalBaseModel):
    size: typing.Optional[GetApiV2RobotStateMapSseResponseSize] = None
    pixel_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pixelSize"), pydantic.Field(alias="pixelSize")
    ] = None
    layers: typing.Optional[typing.List[GetApiV2RobotStateMapSseResponseLayersItem]] = None
    entities: typing.Optional[typing.List[GetApiV2RobotStateMapSseResponseEntitiesItem]] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[GetApiV2RobotStateMapSseResponseMetaData],
        FieldMetadata(alias="metaData"),
        pydantic.Field(alias="metaData"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
