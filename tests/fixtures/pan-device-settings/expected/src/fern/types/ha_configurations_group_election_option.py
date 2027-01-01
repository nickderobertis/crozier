

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_election_option_ha_role import HaConfigurationsGroupElectionOptionHaRole
from .ha_configurations_group_election_option_timers import HaConfigurationsGroupElectionOptionTimers


class HaConfigurationsGroupElectionOption(UniversalBaseModel):
    device_priority: typing.Optional[str] = pydantic.Field(default=None)
    """
    Device priority (0-255, lower value = higher priority)
    """

    ha_role: HaConfigurationsGroupElectionOptionHaRole = pydantic.Field()
    """
    Device HA role
    """

    preemptive: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable preemption
    """

    heartbeat_backup: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable heartbeat backup
    """

    timers: typing.Optional[HaConfigurationsGroupElectionOptionTimers] = pydantic.Field(default=None)
    """
    HA timer settings (choose one)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
