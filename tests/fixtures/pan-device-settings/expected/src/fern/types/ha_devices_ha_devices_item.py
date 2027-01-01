

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HaDevicesHaDevicesItem(UniversalBaseModel):
    primary_device_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Primary device name
    """

    primary_serial_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Primary device serial number
    """

    secondary_device_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Secondary device name
    """

    secondary_serial_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Secondary device serial number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
