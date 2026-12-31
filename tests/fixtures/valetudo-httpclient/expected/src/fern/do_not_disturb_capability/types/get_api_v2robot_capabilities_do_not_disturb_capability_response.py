

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_do_not_disturb_capability_response_end import (
    GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponseEnd,
)
from .get_api_v2robot_capabilities_do_not_disturb_capability_response_start import (
    GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponseStart,
)


class GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    start: typing.Optional[GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponseStart] = None
    end: typing.Optional[GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponseEnd] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
