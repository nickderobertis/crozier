

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_wifi_configuration_capability_response_details import (
    GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetails,
)
from .get_api_v2robot_capabilities_wifi_configuration_capability_response_state import (
    GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState,
)


class GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse(UniversalBaseModel):
    state: typing.Optional[GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState] = None
    details: typing.Optional[GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetails] = None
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
