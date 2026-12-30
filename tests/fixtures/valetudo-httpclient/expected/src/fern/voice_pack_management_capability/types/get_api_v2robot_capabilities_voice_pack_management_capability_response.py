

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_voice_pack_management_capability_response_operation_status import (
    GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatus,
)


class GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponse(UniversalBaseModel):
    current_language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="currentLanguage"), pydantic.Field(alias="currentLanguage")
    ] = None
    operation_status: typing_extensions.Annotated[
        typing.Optional[GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatus],
        FieldMetadata(alias="operationStatus"),
        pydantic.Field(alias="operationStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
