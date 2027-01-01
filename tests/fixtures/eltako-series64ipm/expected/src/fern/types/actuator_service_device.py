

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .device_guid import DeviceGuid
from .product_guid import ProductGuid
from .service_device_guid import ServiceDeviceGuid
from .uuid_ import Uuid


class ActuatorServiceDevice(UniversalBaseModel):
    """
    Actuator service device
    """

    available: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether the actuator configuration is available or not
    """

    blocked_by: typing_extensions.Annotated[
        typing.Optional[typing.List[ServiceDeviceGuid]],
        FieldMetadata(alias="blockedBy"),
        pydantic.Field(
            alias="blockedBy", description="List of hardware configurations that block this actuator configuration"
        ),
    ] = None
    """
    List of hardware configurations that block this actuator configuration
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the actuator hardware configuration
    """

    device_guid: typing_extensions.Annotated[
        typing.Optional[DeviceGuid], FieldMetadata(alias="deviceGuid"), pydantic.Field(alias="deviceGuid")
    ] = None
    hardware_configuration_guid: typing_extensions.Annotated[
        typing.Optional[Uuid],
        FieldMetadata(alias="hardwareConfigurationGuid"),
        pydantic.Field(alias="hardwareConfigurationGuid"),
    ] = None
    product_guid: typing_extensions.Annotated[
        ProductGuid, FieldMetadata(alias="productGuid"), pydantic.Field(alias="productGuid")
    ]
    service_device_guid: typing_extensions.Annotated[
        typing.Optional[ServiceDeviceGuid],
        FieldMetadata(alias="serviceDeviceGuid"),
        pydantic.Field(alias="serviceDeviceGuid"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
