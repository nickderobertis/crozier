

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_state_attributes_response_item_three_type import GetApiV2RobotStateAttributesResponseItemThreeType
from .get_api_v2robot_state_attributes_response_item_three_value import (
    GetApiV2RobotStateAttributesResponseItemThreeValue,
)


class GetApiV2RobotStateAttributesResponseItemThree(UniversalBaseModel):
    class_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="__class"), pydantic.Field(alias="__class")
    ] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None
    type: typing.Optional[GetApiV2RobotStateAttributesResponseItemThreeType] = None
    sub_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subType"), pydantic.Field(alias="subType")
    ] = None
    value: typing.Optional[GetApiV2RobotStateAttributesResponseItemThreeValue] = None
    custom_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="customValue"), pydantic.Field(alias="customValue")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
