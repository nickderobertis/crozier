

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_state_map_response_entities_item import GetApiV2RobotStateMapResponseEntitiesItem
from .get_api_v2robot_state_map_response_layers_item import GetApiV2RobotStateMapResponseLayersItem
from .get_api_v2robot_state_map_response_meta_data import GetApiV2RobotStateMapResponseMetaData
from .get_api_v2robot_state_map_response_size import GetApiV2RobotStateMapResponseSize


class GetApiV2RobotStateMapResponse(UniversalBaseModel):
    size: typing.Optional[GetApiV2RobotStateMapResponseSize] = None
    pixel_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pixelSize"), pydantic.Field(alias="pixelSize")
    ] = None
    layers: typing.Optional[typing.List[GetApiV2RobotStateMapResponseLayersItem]] = None
    entities: typing.Optional[typing.List[GetApiV2RobotStateMapResponseEntitiesItem]] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[GetApiV2RobotStateMapResponseMetaData],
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
