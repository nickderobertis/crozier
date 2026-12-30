

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_manual_control_capability_properties_response_supported_movement_commands_item import (
    GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem,
)


class GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse(UniversalBaseModel):
    supported_movement_commands: typing_extensions.Annotated[
        typing.Optional[
            typing.List[GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem]
        ],
        FieldMetadata(alias="supportedMovementCommands"),
        pydantic.Field(alias="supportedMovementCommands", description="Supported movement commands"),
    ] = None
    """
    Supported movement commands
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
