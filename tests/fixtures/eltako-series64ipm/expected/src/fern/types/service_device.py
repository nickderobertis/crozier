

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .device_guid import DeviceGuid
from .product_guid import ProductGuid
from .service_device_guid import ServiceDeviceGuid


class ServiceDevice(UniversalBaseModel):
    """
    Service device
    """

    device_guid: typing_extensions.Annotated[
        typing.Optional[DeviceGuid], FieldMetadata(alias="deviceGuid"), pydantic.Field(alias="deviceGuid")
    ] = None
    product_guid: typing_extensions.Annotated[
        ProductGuid, FieldMetadata(alias="productGuid"), pydantic.Field(alias="productGuid")
    ]
    service_device_guid: typing_extensions.Annotated[
        ServiceDeviceGuid, FieldMetadata(alias="serviceDeviceGuid"), pydantic.Field(alias="serviceDeviceGuid")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
