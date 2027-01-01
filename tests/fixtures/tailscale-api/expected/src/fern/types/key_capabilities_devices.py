

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .key_capabilities_devices_create import KeyCapabilitiesDevicesCreate


class KeyCapabilitiesDevices(UniversalBaseModel):
    """
    `devices` specifies the key's permissions over devices.
    This field is only populated for auth keys.
    """

    create: typing.Optional[KeyCapabilitiesDevicesCreate] = pydantic.Field(default=None)
    """
    `create` specifies the key's permissions when creating devices.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
