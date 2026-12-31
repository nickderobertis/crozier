

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .characteristic import Characteristic
from .device_creation_info import DeviceCreationInfo


class DeviceInfo(DeviceCreationInfo):
    """
    Device information
    """

    functions: typing.Optional[typing.List[Characteristic]] = pydantic.Field(default=None)
    """
    System functions (interaction). Class for the number characteristic derived from the base characteristic.
    """

    infos: typing.Optional[typing.List[Characteristic]] = pydantic.Field(default=None)
    """
    System information (read-only). Class for the number characteristic derived from the base characteristic.
    """

    settings: typing.Optional[typing.List[Characteristic]] = pydantic.Field(default=None)
    """
    System settings (configuration). Class for the number characteristic derived from the base characteristic.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
