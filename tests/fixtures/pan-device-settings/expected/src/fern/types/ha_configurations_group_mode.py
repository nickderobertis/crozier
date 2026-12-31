

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_active import HaConfigurationsGroupModeActiveActive
from .ha_configurations_group_mode_active_passive import HaConfigurationsGroupModeActivePassive


class HaConfigurationsGroupMode(UniversalBaseModel):
    """
    HA mode (active_passive or active_active, mutually exclusive)
    """

    active_passive: typing.Optional[HaConfigurationsGroupModeActivePassive] = pydantic.Field(default=None)
    """
    Active/Passive mode settings
    """

    active_active: typing.Optional[HaConfigurationsGroupModeActiveActive] = pydantic.Field(default=None)
    """
    Active/Active mode settings
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
