

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .arm_base_model import ArmBaseModel
from .network_settings_properties import NetworkSettingsProperties


class NetworkSettings(ArmBaseModel):
    """
    The network settings of a device.
    """

    properties: typing.Optional[NetworkSettingsProperties] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
