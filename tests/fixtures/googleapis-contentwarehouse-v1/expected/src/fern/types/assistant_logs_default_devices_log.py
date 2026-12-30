

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_default_device_log import AssistantLogsDefaultDeviceLog


class AssistantLogsDefaultDevicesLog(UniversalBaseModel):
    local_default_devices: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDefaultDeviceLog],
        FieldMetadata(alias="localDefaultDevices"),
        pydantic.Field(alias="localDefaultDevices"),
    ] = None
    nearby_default_devices: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsDefaultDeviceLog]],
        FieldMetadata(alias="nearbyDefaultDevices"),
        pydantic.Field(alias="nearbyDefaultDevices", description="Default settings of nearby devices."),
    ] = None
    """
    Default settings of nearby devices.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
