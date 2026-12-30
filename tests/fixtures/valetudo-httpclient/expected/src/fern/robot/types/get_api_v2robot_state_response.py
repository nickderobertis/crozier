

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_state_response_attributes_item import GetApiV2RobotStateResponseAttributesItem
from .get_api_v2robot_state_response_map import GetApiV2RobotStateResponseMap


class GetApiV2RobotStateResponse(UniversalBaseModel):
    attributes: typing.Optional[typing.List[GetApiV2RobotStateResponseAttributesItem]] = None
    map_: typing_extensions.Annotated[
        typing.Optional[GetApiV2RobotStateResponseMap], FieldMetadata(alias="map"), pydantic.Field(alias="map")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
