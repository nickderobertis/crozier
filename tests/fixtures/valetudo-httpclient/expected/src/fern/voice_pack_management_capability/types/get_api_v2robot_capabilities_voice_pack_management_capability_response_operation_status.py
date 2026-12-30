

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_voice_pack_management_capability_response_operation_status_type import (
    GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatusType,
)


class GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatus(UniversalBaseModel):
    type: typing.Optional[GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatusType] = None
    progress: typing.Optional[float] = pydantic.Field(default=None)
    """
    Percentage
    """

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
