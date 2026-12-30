

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_info_log import AssistantLogsDeviceInfoLog
from .assistant_logs_target_device_log_low_confidence_reason import AssistantLogsTargetDeviceLogLowConfidenceReason
from .assistant_logs_target_device_log_result_confidence_level import AssistantLogsTargetDeviceLogResultConfidenceLevel


class AssistantLogsTargetDeviceLog(UniversalBaseModel):
    """
    Represents the case where the library successfully selects the target device. It could be one or multiple devices. Next ID: 4
    """

    devices: typing.Optional[typing.List[AssistantLogsDeviceInfoLog]] = None
    low_confidence_reason: typing_extensions.Annotated[
        typing.Optional[AssistantLogsTargetDeviceLogLowConfidenceReason],
        FieldMetadata(alias="lowConfidenceReason"),
        pydantic.Field(alias="lowConfidenceReason"),
    ] = None
    result_confidence_level: typing_extensions.Annotated[
        typing.Optional[AssistantLogsTargetDeviceLogResultConfidenceLevel],
        FieldMetadata(alias="resultConfidenceLevel"),
        pydantic.Field(alias="resultConfidenceLevel"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
