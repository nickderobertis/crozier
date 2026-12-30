

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_response_model_details import GetApiV2RobotResponseModelDetails


class GetApiV2RobotResponse(UniversalBaseModel):
    manufacturer: typing.Optional[str] = None
    model_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="modelName"), pydantic.Field(alias="modelName")
    ] = None
    model_details: typing_extensions.Annotated[
        typing.Optional[GetApiV2RobotResponseModelDetails],
        FieldMetadata(alias="modelDetails"),
        pydantic.Field(alias="modelDetails"),
    ] = None
    implementation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Valetudo robot implementation in use
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
