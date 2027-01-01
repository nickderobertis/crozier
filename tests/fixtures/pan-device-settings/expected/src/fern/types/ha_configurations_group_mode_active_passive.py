

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_passive_passive_link_state import (
    HaConfigurationsGroupModeActivePassivePassiveLinkState,
)


class HaConfigurationsGroupModeActivePassive(UniversalBaseModel):
    """
    Active/Passive mode settings
    """

    passive_link_state: typing.Optional[HaConfigurationsGroupModeActivePassivePassiveLinkState] = pydantic.Field(
        default=None
    )
    """
    Passive link state
    """

    monitor_fail_hold_down_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    Monitor fail hold down time (milliseconds)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
