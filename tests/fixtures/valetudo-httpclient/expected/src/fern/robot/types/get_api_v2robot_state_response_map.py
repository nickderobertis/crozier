

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_state_response_map_entities_item import GetApiV2RobotStateResponseMapEntitiesItem
from .get_api_v2robot_state_response_map_layers_item import GetApiV2RobotStateResponseMapLayersItem
from .get_api_v2robot_state_response_map_meta_data import GetApiV2RobotStateResponseMapMetaData
from .get_api_v2robot_state_response_map_size import GetApiV2RobotStateResponseMapSize


class GetApiV2RobotStateResponseMap(UniversalBaseModel):
    size: typing.Optional[GetApiV2RobotStateResponseMapSize] = None
    pixel_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pixelSize"), pydantic.Field(alias="pixelSize")
    ] = None
    layers: typing.Optional[typing.List[GetApiV2RobotStateResponseMapLayersItem]] = None
    entities: typing.Optional[typing.List[GetApiV2RobotStateResponseMapEntitiesItem]] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[GetApiV2RobotStateResponseMapMetaData],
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
