

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .arm_base_model import ArmBaseModel
from .data_box_edge_device_properties import DataBoxEdgeDeviceProperties
from .sku import Sku


class DataBoxEdgeDevice(ArmBaseModel):
    """
    The Data Box Edge/Gateway device.
    """

    etag: typing.Optional[str] = pydantic.Field(default=None)
    """
    The etag for the devices.
    """

    location: str = pydantic.Field()
    """
    The location of the device. This is a supported and registered Azure geographical region (for example, West US, East US, or Southeast Asia). The geographical region of a device cannot be changed once it is created, but if an identical geographical region is specified on update, the request will succeed.
    """

    properties: typing.Optional[DataBoxEdgeDeviceProperties] = None
    sku: typing.Optional[Sku] = None
    tags: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The list of tags that describe the device. These tags can be used to view and group this device (across resource groups).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
