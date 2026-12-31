

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .product_guid import ProductGuid
from .service_device_creation_info_device_guid import ServiceDeviceCreationInfoDeviceGuid


class ServiceDeviceCreationInfo(UniversalBaseModel):
    """
    Information to create a service device.
    An empty string for the deviceGuid field create a new device under /devices and the newly created service device is linked to the created device.
    A deviceGuid of type null does not link the service device.
    """

    device_guid: typing_extensions.Annotated[
        typing.Optional[ServiceDeviceCreationInfoDeviceGuid],
        FieldMetadata(alias="deviceGuid"),
        pydantic.Field(alias="deviceGuid"),
    ] = None
    product_guid: typing_extensions.Annotated[
        ProductGuid, FieldMetadata(alias="productGuid"), pydantic.Field(alias="productGuid")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
