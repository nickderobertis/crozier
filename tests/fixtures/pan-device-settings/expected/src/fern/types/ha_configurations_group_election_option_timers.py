

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_election_option_timers_advanced import HaConfigurationsGroupElectionOptionTimersAdvanced


class HaConfigurationsGroupElectionOptionTimers(UniversalBaseModel):
    """
    HA timer settings (choose one)
    """

    aggressive: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Use aggressive (fast failover) timers
    """

    advanced: typing.Optional[HaConfigurationsGroupElectionOptionTimersAdvanced] = pydantic.Field(default=None)
    """
    Custom advanced timer settings
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
