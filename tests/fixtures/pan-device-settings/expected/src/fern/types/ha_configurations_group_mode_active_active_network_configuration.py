

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_active_network_configuration_sync import (
    HaConfigurationsGroupModeActiveActiveNetworkConfigurationSync,
)


class HaConfigurationsGroupModeActiveActiveNetworkConfiguration(UniversalBaseModel):
    """
    Network configuration sync settings
    """

    sync: typing.Optional[HaConfigurationsGroupModeActiveActiveNetworkConfigurationSync] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
