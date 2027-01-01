

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .key_capabilities_devices import KeyCapabilitiesDevices


class KeyCapabilities(UniversalBaseModel):
    """
    `capabilities` is a mapping of resources to permissible actions.
    """

    devices: typing.Optional[KeyCapabilitiesDevices] = pydantic.Field(default=None)
    """
    `devices` specifies the key's permissions over devices.
    This field is only populated for auth keys.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
