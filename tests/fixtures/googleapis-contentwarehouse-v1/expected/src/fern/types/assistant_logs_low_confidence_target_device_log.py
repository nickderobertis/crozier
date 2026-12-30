

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_info_log import AssistantLogsDeviceInfoLog


class AssistantLogsLowConfidenceTargetDeviceLog(UniversalBaseModel):
    """
    Represents the case where there is a target device with low confidence so that the library didn't directly target it. Instead, the library returns the low confidence target device and the fallback device for the client to decide to either trigger a dialog to disambiguate or select one of them based on extra business logic. Next ID: 3
    """

    fallback_device_log: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog],
        FieldMetadata(alias="fallbackDeviceLog"),
        pydantic.Field(alias="fallbackDeviceLog", description="The fallback device."),
    ] = None
    """
    The fallback device.
    """

    low_conf_target_device_log: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog],
        FieldMetadata(alias="lowConfTargetDeviceLog"),
        pydantic.Field(alias="lowConfTargetDeviceLog", description="The selected low confidence focus device."),
    ] = None
    """
    The selected low confidence focus device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
