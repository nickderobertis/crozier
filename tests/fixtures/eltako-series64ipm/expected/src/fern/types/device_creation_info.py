

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .device_guid import DeviceGuid
from .display_name import DisplayName
from .product_guid import ProductGuid


class DeviceCreationInfo(UniversalBaseModel):
    """
    Device information for creation of a new device
    """

    device_guid: typing_extensions.Annotated[
        typing.Optional[DeviceGuid], FieldMetadata(alias="deviceGuid"), pydantic.Field(alias="deviceGuid")
    ] = None
    display_name: typing_extensions.Annotated[
        typing.Optional[DisplayName], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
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
