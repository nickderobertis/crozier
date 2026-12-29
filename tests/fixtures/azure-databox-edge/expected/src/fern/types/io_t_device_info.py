

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .authentication import Authentication


class IoTDeviceInfo(UniversalBaseModel):
    """
    Metadata of IoT device/IoT Edge device to be configured.
    """

    authentication: typing.Optional[Authentication] = None
    device_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId", description="ID of the IoT device/edge device."),
    ]
    """
    ID of the IoT device/edge device.
    """

    io_t_host_hub: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="ioTHostHub"),
        pydantic.Field(alias="ioTHostHub", description="Host name for the IoT hub associated to the device."),
    ]
    """
    Host name for the IoT hub associated to the device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
